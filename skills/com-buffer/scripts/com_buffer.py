#!/usr/bin/env python3
"""COM Buffer 0.1.0: official APIs only; no dependencies, no mutation retries."""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import getpass
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import uuid

API = 'https://api.buffer.com'
UPLOAD = 'https://uploads.buffer.com/uploads'
HEADERS = ['operation_id', 'dedupe_key', 'action', 'claim_token', 'claimed_at',
           'source_file_id', 'content_sha256', 'platform', 'service_id',
           'channel_id', 'approval_ref', 'plan_sha256', 'status', 'buffer_post_id',
           'due_at', 'external_url', 'updated_at', 'detail']
POST_FIELDS = ('id text status dueAt sentAt externalLink schedulingType '
               'channelId allowedActions assets { id mimeType }')


class Blocked(RuntimeError):
    pass


class UnknownOutcome(Blocked):
    """A write may have succeeded. Reconcile, never repeat automatically."""


def utcnow():
    return dt.datetime.now(dt.timezone.utc)


def stamp():
    return utcnow().isoformat()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':')).encode('utf-8')


def plan_hash(plan):
    return hashlib.sha256(canonical({k: v for k, v in plan.items()
                                    if k not in ('approval', 'reconciliation')})).hexdigest()


def dedupe_key(checksum, platform, service_id):
    return hashlib.sha256(f'v1|{checksum}|{platform}|{service_id}'.encode()).hexdigest()


def aware_time(value, future=False):
    try:
        parsed = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
    except (ValueError, AttributeError):
        raise Blocked('Invalid ISO 8601 time') from None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise Blocked('UTC offset required; COM time is +07:00')
    if future and parsed <= utcnow():
        raise Blocked('Schedule must be in the future')
    return parsed


def outcome(post):
    state = post.get('status')
    if state == 'sent':
        return ('PUBLISHED' if post.get('schedulingType') == 'automatic'
                and post.get('externalLink') else 'UNVERIFIED')
    return {'scheduled': 'SCHEDULED', 'sending': 'SENDING', 'error': 'FAILED',
            'draft': 'DRAFT', 'needs_approval': 'APPROVAL'}.get(state, 'UNKNOWN')


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise Blocked('Unexpected redirect; authorization was not forwarded')


class Http:
    """TLS checked, no cross-host credential forwarding, no automatic retries."""
    def __init__(self):
        self.opener = urllib.request.build_opener(NoRedirect())

    def request(self, url, token, method='GET', data=None, headers=None, sink=None):
        if urllib.parse.urlsplit(url).hostname not in (
            'api.buffer.com', 'uploads.buffer.com', 'www.googleapis.com',
            'sheets.googleapis.com'):
            raise Blocked('Host not allowed')
        hdr = {'Authorization': 'Bearer ' + token, 'Accept': 'application/json'}
        hdr.update(headers or {})
        if isinstance(data, dict):
            data = canonical(data)
            hdr['Content-Type'] = 'application/json'
        req = urllib.request.Request(url, data=data, headers=hdr, method=method)
        try:
            with self.opener.open(req, timeout=60) as response:
                meta = dict(response.headers)
                if sink is not None:
                    if not response.headers.get('Content-Type', '').lower().startswith(
                            ('video/', 'application/octet-stream')):
                        raise Blocked('Drive response is not video bytes')
                    total = 0
                    while chunk := response.read(1024 * 1024):
                        total += len(chunk)
                        if total > 1024 ** 3:
                            raise Blocked('Video exceeds 1 GiB')
                        sink.write(chunk)
                    return {}, meta
                body = response.read()
                return (json.loads(body) if body else {}), meta
        except urllib.error.HTTPError as exc:
            # Deliberately do not print response bodies, request headers or tokens.
            msg = f'HTTP {exc.code}; Retry-After={exc.headers.get("Retry-After", "unknown")}'
            if method not in ('GET', 'HEAD') and exc.code >= 500:
                raise UnknownOutcome(msg) from None
            raise Blocked(msg) from None
        except (urllib.error.URLError, TimeoutError, OSError, ValueError):
            if method not in ('GET', 'HEAD'):
                raise UnknownOutcome('No definitive response; reconcile before any retry') from None
            raise Blocked('Read failed; verify connection/authentication') from None


class Buffer:
    def __init__(self, token, http=None):
        self.token, self.http = token, http or Http()

    def graphql(self, query, variables=None):
        data, _ = self.http.request(API, self.token, 'POST',
                                    {'query': query, 'variables': variables or {}})
        if data.get('errors'):
            # Resolver failures can accompany partially executed mutations.
            if query.lstrip().startswith('mutation'):
                raise UnknownOutcome('GraphQL mutation errors; inspect remote state')
            raise Blocked('GraphQL read errors; verify schema/scopes')
        if not isinstance(data.get('data'), dict):
            raise UnknownOutcome('Missing GraphQL data; reconcile')
        return data['data']

    def account(self):
        return self.graphql('query { account { timezone organizations { id name } } }')['account']

    def channels(self, organization_id):
        return self.graphql('query($input: ChannelsInput!) { channels(input:$input) '
                            '{ id name service serviceId type organizationId '
                            'isDisconnected isLocked isQueuePaused externalLink } }',
                            {'input': {'organizationId': organization_id}})['channels']

    def post(self, post_id):
        return self.graphql('query($input: PostInput!) { post(input:$input) {' +
                            POST_FIELDS + '} }', {'input': {'id': post_id}})['post']

    def posts(self, organization_id, channel_id, statuses=None):
        cursor, seen = None, set()
        while True:
            filt = {'channelIds': [channel_id]}
            if statuses:
                filt['status'] = statuses
            page = self.graphql('query($input: PostsInput!, $after:String) { '
                                'posts(input:$input, first:100, after:$after) { '
                                'edges { node {' + POST_FIELDS + '} } '
                                'pageInfo { hasNextPage endCursor } } }',
                                {'input': {'organizationId': organization_id, 'filter': filt},
                                 'after': cursor})['posts']
            yield from (edge['node'] for edge in page['edges'])
            if not page['pageInfo']['hasNextPage']:
                return
            cursor = page['pageInfo']['endCursor']
            if not cursor or cursor in seen or len(seen) >= 99:
                raise Blocked('Incomplete pagination; cannot establish absence of duplicates')
            seen.add(cursor)

    def mutate(self, action, payload):
        types = {'createPost': 'CreatePostInput', 'editPost': 'EditPostInput'}
        if action not in types:
            raise Blocked('Mutation not supported')
        result = self.graphql('mutation($input:' + types[action] + '!) { ' +
                              action + '(input:$input) { __typename '
                              '... on PostActionSuccess { post {' + POST_FIELDS + '} } '
                              '... on MutationError { message } } }', {'input': payload})[action]
        if result.get('__typename') != 'PostActionSuccess' or not result.get('post', {}).get('id'):
            raise Blocked('Buffer rejected mutation: ' + str(result.get('__typename', 'unknown')))
        return result['post']

    def upload(self, file, organization_id):
        size = file.stat().st_size
        metadata = ','.join(k + ' ' + base64.b64encode(v.encode()).decode()
                            for k, v in [('filename', file.name), ('organizationId', organization_id)])
        headers = {'Tus-Resumable': '1.0.0', 'Upload-Length': str(size),
                   'Upload-Metadata': metadata, 'Content-Type': 'application/offset+octet-stream'}
        with file.open('rb') as stream:
            if size <= 100 * 1024 ** 2:
                asset, _ = self.http.request(UPLOAD, self.token, 'POST', stream.read(), headers)
            else:
                _, reply = self.http.request(UPLOAD, self.token, 'POST', b'', headers)
                location = urllib.parse.urljoin(UPLOAD, reply.get('Location', reply.get('location', '')))
                if not location.startswith(UPLOAD + '/'):
                    raise Blocked('Invalid tus upload location')
                offset, asset = 0, {}
                while chunk := stream.read(48 * 1024 ** 2):
                    asset, _ = self.http.request(location, self.token, 'PATCH', chunk,
                                                {'Tus-Resumable': '1.0.0',
                                                 'Upload-Offset': str(offset),
                                                 'Content-Type': 'application/offset+octet-stream'})
                    offset += len(chunk)
        if asset.get('status') != 'ready' or asset.get('type') != 'video' or not asset.get('id'):
            raise Blocked('Buffer video upload is not ready; do not create a post')
        return asset['id']


class Google:
    def __init__(self, token, http=None):
        self.token, self.http = token, http or Http()

    def call(self, url, method='GET', data=None, **kwargs):
        return self.http.request(url, self.token, method, data, **kwargs)[0]

    def video(self, file_id, folder_id, destination):
        fid = urllib.parse.quote(file_id, safe='')
        base = 'https://www.googleapis.com/drive/v3/files/' + fid
        meta = self.call(base + '?supportsAllDrives=true&fields=id,name,mimeType,size,md5Checksum,parents,trashed')
        if meta.get('trashed') or folder_id not in meta.get('parents', []):
            raise Blocked('Video must be a direct child of the configured edited-video folder')
        if not meta.get('mimeType', '').startswith('video/'):
            raise Blocked('Source is not a video')
        suffix = Path(meta['name']).suffix.lower()
        if suffix not in ('.mp4', '.mov', '.m4v', '.avi', '.webm'):
            raise Blocked('Unsupported video extension')
        size = int(meta.get('size', 0))
        if not 0 < size <= 1024 ** 3:
            raise Blocked('Video size outside supported range')
        target = destination / ('video' + suffix)
        with target.open('wb') as sink:
            self.call(base + '?alt=media&supportsAllDrives=true', sink=sink)
        if target.stat().st_size != size:
            raise Blocked('Incomplete video download')
        sha, md5 = hashlib.sha256(), hashlib.md5(usedforsecurity=False)
        with target.open('rb') as stream:
            while chunk := stream.read(1024 * 1024):
                sha.update(chunk)
                md5.update(chunk)
        if meta.get('md5Checksum') and md5.hexdigest() != meta['md5Checksum']:
            raise Blocked('Drive checksum mismatch')
        return target, sha.hexdigest()


class Ledger:
    def __init__(self, google, spreadsheet_id, sheet='COM_BUFFER_LEDGER'):
        self.google, self.sheet = google, sheet
        self.base = 'https://sheets.googleapis.com/v4/spreadsheets/' + urllib.parse.quote(spreadsheet_id, safe='')

    def range_url(self, cell_range):
        full = "'" + self.sheet.replace("'", "''") + "'!" + cell_range
        return self.base + '/values/' + urllib.parse.quote(full, safe='')

    def rows(self):
        rows = self.google.call(self.range_url('A1:R10001')).get('values', [])
        if not rows or rows[0] != HEADERS:
            raise Blocked('Ledger missing or header mismatch')
        if len(rows) >= 10001:
            raise Blocked('Ledger scan bound reached; expand before posting')
        return [dict(zip(HEADERS, row + [''] * (18 - len(row))), _row=i)
                for i, row in enumerate(rows[1:], 2) if row]

    def claim(self, plan):
        key = dedupe_key(plan['content_sha256'], plan['platform'], plan['service_id'])
        if any(row['dedupe_key'] == key for row in self.rows()):
            raise Blocked('Duplicate or unresolved claim already exists')
        token = str(uuid.uuid4())
        values = [str(uuid.uuid4()), key, 'CREATE', token, stamp(), plan['source_file_id'],
                  plan['content_sha256'], plan['platform'], plan['service_id'], plan['channel_id'],
                  plan['approval']['reference'], plan_hash(plan), 'CLAIMED', '',
                  plan.get('due_at', ''), '', stamp(), '']
        # Atomic append gives each contender an ordered row. Never overwrite a guessed empty row.
        self.google.call(self.range_url('A:R') + ':append?valueInputOption=RAW&insertDataOption=INSERT_ROWS',
                         'POST', {'values': [values]})
        matches = [r for r in self.rows() if r['dedupe_key'] == key]
        mine = next((r for r in matches if r['claim_token'] == token), None)
        if not mine or min(matches, key=lambda r: r['_row'])['claim_token'] != token:
            raise Blocked('Another executor won the claim; do not publish')
        return mine

    def assert_owner(self, claim):
        matches = [r for r in self.rows() if r['dedupe_key'] == claim['dedupe_key']]
        if not matches:
            raise Blocked('Claim missing')
        first = min(matches, key=lambda r: r['_row'])
        if first['claim_token'] != claim['claim_token'] or first['status'] != 'CLAIMED':
            raise Blocked('Claim is not safely reusable; reconcile')

    def record(self, claim, state, post=None, detail=''):
        post = post or {}
        row = claim['_row']
        values = [[state, post.get('id', claim.get('buffer_post_id', '')),
                   post.get('dueAt') or claim.get('due_at', ''),
                   post.get('externalLink') or '', stamp(), detail]]
        self.google.call(self.range_url(f'M{row}:R{row}') + '?valueInputOption=RAW',
                         'PUT', {'values': values})


def probe(file):
    try:
        result = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format',
                                 '-of', 'json', str(file)], capture_output=True, check=True,
                                timeout=60)
        data = json.loads(result.stdout)
        video = next(s for s in data['streams'] if s.get('codec_type') == 'video')
        width, height = int(video['width']), int(video['height'])
        if any(abs(float(x.get('rotation', 0))) % 180 == 90 for x in video.get('side_data_list', [])):
            width, height = height, width
        duration = float(data['format']['duration'])
        if not 0 < duration <= 180 or width <= 0 or height < width:
            raise Blocked('Video must be vertical/square and at most 180 seconds for this workflow')
        return {'width': width, 'height': height, 'duration': duration}
    except (OSError, subprocess.SubprocessError, KeyError, StopIteration, ValueError):
        raise Blocked('ffprobe unavailable or media unreadable') from None


def validate_plan(plan, config, approval=False):
    if config.get('free_plan_verified') is not True:
        raise Blocked('Verify the live Buffer Free plan before proceeding')
    required = ['source_file_id', 'content_sha256', 'platform', 'service_id', 'channel_id', 'text', 'mode']
    if any(not isinstance(plan.get(k), str) or not plan[k] for k in required):
        raise Blocked('Plan fields missing')
    if not re.fullmatch('[0-9a-f]{64}', plan['content_sha256']):
        raise Blocked('SHA-256 required')
    if plan['platform'] not in ('facebook', 'tiktok', 'youtube'):
        raise Blocked('Unsupported platform')
    if plan['mode'] == 'customScheduled':
        aware_time(plan.get('due_at'), future=True)
    elif plan['mode'] != 'shareNow' or plan.get('due_at'):
        raise Blocked('Use shareNow or customScheduled with an explicit time')
    meta = plan.get('metadata', {})
    if set(meta) - {plan['platform']}:
        raise Blocked('Metadata must belong to the selected platform')
    if plan['platform'] == 'facebook' and meta.get('facebook', {}).get('type') != 'reel':
        raise Blocked('Facebook reel type required')
    if plan['platform'] == 'youtube':
        yt = meta.get('youtube', {})
        if (yt.get('type') != 'short' or not yt.get('title') or not yt.get('categoryId')
                or not isinstance(yt.get('madeForKids'), bool)
                or yt.get('privacy') not in ('public', 'private', 'unlisted')):
            raise Blocked('YouTube title/category/short/privacy/madeForKids required')
    if approval:
        auth = plan.get('approval', {})
        if not auth.get('reference') or auth.get('plan_sha256') != plan_hash(plan):
            raise Blocked('Approval must reference the exact plan SHA-256')
        rec = plan.get('reconciliation', {})
        age = (utcnow() - aware_time(rec.get('checked_at'))).total_seconds()
        if (age < 0 or age > 900 or rec.get('result') != 'clear'
                or not all(rec.get(k) is True for k in ('metricool', 'buffer', 'control_center'))):
            raise Blocked('Fresh complete cross-provider reconciliation required (15 minutes)')


def submit(plan, config, buffer, google, ledger, media_probe=probe):
    validate_plan(plan, config, approval=True)
    channels = buffer.channels(config['organization_id'])
    if len(channels) > 3:
        raise Blocked('More than three channels; verify Free plan')
    channel = next((c for c in channels if c['id'] == plan['channel_id']), None)
    if (not channel or channel['service'] != plan['platform']
            or channel['serviceId'] != plan['service_id']
            or channel['organizationId'] != config['organization_id']):
        raise Blocked('Channel identity mismatch')
    if any(channel.get(k) for k in ('isDisconnected', 'isLocked', 'isQueuePaused')):
        raise Blocked('Channel disconnected, locked or paused')
    if channel['service'] == 'facebook' and channel.get('type') != 'page':
        raise Blocked('Automatic Facebook publishing requires a Page')
    queued = list(buffer.posts(config['organization_id'], plan['channel_id'], ['scheduled', 'sending']))
    if len(queued) >= 10:
        raise Blocked('Free queue is full')
    with tempfile.TemporaryDirectory(prefix='com-buffer-') as tmp:
        file, checksum = google.video(plan['source_file_id'], config['source_folder_id'], Path(tmp))
        if checksum != plan['content_sha256']:
            raise Blocked('Source content changed since approval')
        media_probe(file)
        claim = ledger.claim(plan)
        try:
            asset_id = buffer.upload(file, config['organization_id'])
            ledger.assert_owner(claim)
            validate_plan(plan, config, approval=True)
            ledger.record(claim, 'SUBMITTING')
            payload = {'channelId': plan['channel_id'], 'text': plan['text'],
                       'schedulingType': 'automatic', 'mode': plan['mode'],
                       'metadata': plan.get('metadata', {}), 'assets': [{'video': {'id': asset_id}}]}
            if plan.get('due_at'):
                payload['dueAt'] = plan['due_at']
            post = buffer.mutate('createPost', payload)
        except Exception:
            try:
                ledger.record(claim, 'UNKNOWN', detail='Stopped; reconcile before any new create')
            except Exception:
                pass
            raise
        try:
            ledger.record(claim, outcome(post), post)
        except Exception:
            raise UnknownOutcome('Post created but report failed; recover postId=' + post['id']) from None
        return post


def change(buffer, post_id, action, due_at, approval_ref, execute=False):
    post = buffer.post(post_id)
    if post.get('status') != 'scheduled' or post.get('schedulingType') != 'automatic':
        raise Blocked('Only an automatic scheduled post can be changed by this command')
    allowed = post.get('allowedActions', [])
    if action == 'reschedule':
        aware_time(due_at, future=True)
        if 'updatePostSchedule' not in allowed:
            raise Blocked('Buffer does not allow schedule changes')
        payload = {'id': post_id, 'mode': 'customScheduled', 'dueAt': due_at}
    else:
        if 'movePostToDraft' not in allowed:
            raise Blocked('Buffer does not allow moving this post to draft')
        payload = {'id': post_id, 'saveToDraft': True}
    if not execute:
        return {'preview': payload, 'existing': post}
    if not approval_ref:
        raise Blocked('Explicit approval reference required')
    changed = buffer.mutate('editPost', payload)
    if action == 'cancel' and changed.get('status') != 'draft':
        raise UnknownOutcome('Cancellation not confirmed; inspect exact postId')
    if action == 'reschedule' and (changed.get('status') != 'scheduled' or
            aware_time(changed.get('dueAt')) != aware_time(due_at)):
        raise UnknownOutcome('Schedule change not confirmed; inspect exact postId')
    return changed


def secret(name, prompt):
    value = os.environ.get(name)
    if not value and prompt:
        if not sys.stdin.isatty():
            raise Blocked('Secure prompt requires an interactive terminal')
        value = getpass.getpass(name + ' (hidden, memory only): ')
    if not value:
        raise Blocked(name + ' missing; use host secret input/OAuth, never paste into chat')
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['doctor', 'account', 'channels', 'plan', 'submit', 'status', 'reschedule', 'cancel'])
    parser.add_argument('--config', default=os.environ.get('COM_BUFFER_CONFIG'))
    parser.add_argument('--plan', type=Path)
    parser.add_argument('--post-id')
    parser.add_argument('--due-at')
    parser.add_argument('--approval-ref')
    parser.add_argument('--execute', action='store_true')
    parser.add_argument('--prompt-secrets', action='store_true')
    args = parser.parse_args()
    if args.command == 'doctor':
        print(json.dumps({'python': sys.version.split()[0], 'api': API,
                          'mcp': 'https://mcp.buffer.com/mcp',
                          'buffer_secret_configured': bool(os.environ.get('BUFFER_API_KEY')),
                          'google_secret_configured': bool(os.environ.get('GOOGLE_ACCESS_TOKEN')),
                          'live_verified': False}))
        return
    config = json.loads(Path(args.config).read_text('utf-8')) if args.config else {}
    if args.command == 'plan':
        plan = json.loads(args.plan.read_text('utf-8'))
        validate_plan(plan, config)
        print(json.dumps({'plan_sha256': plan_hash(plan), 'dedupe_key': dedupe_key(
            plan['content_sha256'], plan['platform'], plan['service_id']), 'validated': True}))
        return
    buffer = Buffer(secret('BUFFER_API_KEY', args.prompt_secrets))
    report_ledger, report_row = None, None
    if args.command in ('status', 'cancel', 'reschedule') and (args.command == 'status' or args.execute):
        if not config.get('spreadsheet_id'):
            raise Blocked('CONTROL CENTER configuration required before execution')
        report_ledger = Ledger(Google(secret('GOOGLE_ACCESS_TOKEN', args.prompt_secrets)),
                               config['spreadsheet_id'], config.get('ledger_sheet', 'COM_BUFFER_LEDGER'))
        matches = [r for r in report_ledger.rows() if r['buffer_post_id'] == args.post_id]
        if len(matches) != 1:
            raise Blocked('Expected one existing ledger row; reconcile before changing a post')
        report_row = matches[0]
    if args.command == 'account':
        result = buffer.account()
    elif args.command == 'channels':
        result = buffer.channels(config['organization_id'])
    elif args.command == 'status':
        result = buffer.post(args.post_id)
    elif args.command in ('cancel', 'reschedule'):
        result = change(buffer, args.post_id, args.command, args.due_at, args.approval_ref, args.execute)
    else:
        plan = json.loads(args.plan.read_text('utf-8'))
        if not args.execute:
            raise Blocked('Preview with plan command; submit requires --execute after approval')
        google = Google(secret('GOOGLE_ACCESS_TOKEN', args.prompt_secrets))
        ledger = Ledger(google, config['spreadsheet_id'], config.get('ledger_sheet', 'COM_BUFFER_LEDGER'))
        result = submit(plan, config, buffer, google, ledger)
    # Status/control commands update a known ledger row; never claim a new video.
    if args.command in ('status', 'cancel', 'reschedule') and (args.command == 'status' or args.execute):
        try:
            report_ledger.record(report_row, 'CANCELLED' if args.command == 'cancel' else outcome(result),
                                 result, args.approval_ref or '')
        except Exception:
            raise UnknownOutcome('Report not updated; reconcile postId=' + result['id']) from None
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (Blocked, KeyError, TypeError, OSError, ValueError) as exc:
        # Avoid traceback/config/token disclosure. Known errors have sanitized messages.
        print(str(exc) if isinstance(exc, Blocked) else 'Invalid configuration or input', file=sys.stderr)
        sys.exit(2)
