import copy
import datetime as dt
import importlib.util
from pathlib import Path
import threading
import unittest

MODULE = Path(__file__).parents[1] / 'skills/com-buffer/scripts/com_buffer.py'
spec = importlib.util.spec_from_file_location('com_buffer', MODULE)
cb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cb)


def make_plan():
    p = {'source_file_id': 'fixture-file', 'content_sha256': 'a' * 64,
         'platform': 'facebook', 'service_id': 'fixture-page', 'channel_id': 'b' * 24,
         'text': 'Bài kiểm thử mô phỏng, không đăng thật.', 'mode': 'customScheduled',
         'due_at': (cb.utcnow() + dt.timedelta(hours=2)).isoformat(),
         'metadata': {'facebook': {'type': 'reel'}}}
    p['approval'] = {'reference': 'SIMULATED-APPROVAL', 'plan_sha256': cb.plan_hash(p)}
    p['reconciliation'] = {'checked_at': cb.stamp(), 'result': 'clear',
                           'metricool': True, 'buffer': True, 'control_center': True}
    return p


class MemoryGoogle:
    def __init__(self):
        self.data = [cb.HEADERS.copy()]
        self.lock = threading.Lock()
        self.barrier = None

    def call(self, url, method='GET', data=None):
        if method == 'POST':
            with self.lock:
                self.data += copy.deepcopy(data['values'])
            if self.barrier:
                self.barrier.wait(timeout=5)
            return {'updates': {'updatedRows': 1}}
        with self.lock:
            rows = copy.deepcopy(self.data)
        if self.barrier and len(rows) == 1:
            self.barrier.wait(timeout=5)
        return {'values': rows}


class FakeHttp:
    def __init__(self, reply=None, error=None):
        self.reply, self.error, self.calls = reply, error, []

    def request(self, *args, **kwargs):
        self.calls.append((args, kwargs))
        if self.error:
            raise self.error
        return self.reply, {}


class Tests(unittest.TestCase):
    def test_approval_bound_to_caption_and_schedule(self):
        for field, value in [('text', 'Changed'), ('due_at', '2099-01-01T00:00:00+07:00'),
                             ('service_id', 'other')]:
            p = make_plan()
            p[field] = value
            with self.assertRaises(cb.Blocked):
                cb.validate_plan(p, {'free_plan_verified': True}, approval=True)

    def test_missing_and_stale_reconciliation(self):
        for patch in [{'metricool': False}, {'checked_at': '2020-01-01T00:00:00Z'},
                      {'result': 'duplicate'}]:
            p = make_plan()
            p['reconciliation'].update(patch)
            with self.assertRaises(cb.Blocked):
                cb.validate_plan(p, {'free_plan_verified': True}, approval=True)

    def test_valid_approved_plan(self):
        cb.validate_plan(make_plan(), {'free_plan_verified': True}, approval=True)

    def test_time_requires_timezone_and_future(self):
        for value in ['2099-01-01T19:00:00', '2020-01-01T19:00:00+07:00', 'bad']:
            with self.assertRaises(cb.Blocked):
                cb.aware_time(value, future=True)

    def test_vietnam_time_conversion(self):
        self.assertEqual(cb.aware_time('2099-01-01T19:00:00+07:00'),
                         cb.aware_time('2099-01-01T12:00:00Z'))

    def test_checksum_dedupe_survives_rename_and_caption(self):
        p, q = make_plan(), make_plan()
        q['source_file_id'], q['text'] = 'renamed-copy', 'New caption'
        self.assertEqual(cb.dedupe_key(p['content_sha256'], p['platform'], p['service_id']),
                         cb.dedupe_key(q['content_sha256'], q['platform'], q['service_id']))
        self.assertNotEqual(cb.dedupe_key('a' * 64, 'facebook', 'a'),
                            cb.dedupe_key('a' * 64, 'facebook', 'b'))

    def test_unknown_or_cancelled_claim_prevents_recreate(self):
        for status in ['UNKNOWN', 'CANCELLED', 'PUBLISHED', 'CLAIMED']:
            google = MemoryGoogle()
            ledger = cb.Ledger(google, 'fixture')
            ledger.claim(make_plan())
            google.data[1][12] = status
            with self.assertRaises(cb.Blocked):
                ledger.claim(make_plan())

    def test_two_executors_one_claim(self):
        google = MemoryGoogle()
        google.barrier = threading.Barrier(2)
        winners, losers = [], []
        def contender():
            try:
                winners.append(cb.Ledger(google, 'fixture').claim(make_plan()))
            except cb.Blocked as error:
                losers.append(str(error))
        threads = [threading.Thread(target=contender) for _ in range(2)]
        for t in threads:
            t.start()
        for t in threads:
            t.join(timeout=6)
        self.assertEqual(len(winners), 1)
        self.assertEqual(len(losers), 1)
        self.assertEqual(winners[0]['_row'], 2)

    def test_claim_cannot_resume_after_submitting(self):
        google = MemoryGoogle()
        ledger = cb.Ledger(google, 'fixture')
        claim = ledger.claim(make_plan())
        google.data[1][12] = 'SUBMITTING'
        with self.assertRaises(cb.Blocked):
            ledger.assert_owner(claim)

    def test_published_needs_automatic_and_external_url(self):
        post = {'status': 'sent', 'schedulingType': 'notification', 'externalLink': 'https://example.test/post'}
        self.assertEqual(cb.outcome(post), 'UNVERIFIED')
        post['schedulingType'] = 'automatic'
        self.assertEqual(cb.outcome(post), 'PUBLISHED')
        post.pop('externalLink')
        self.assertEqual(cb.outcome(post), 'UNVERIFIED')
        self.assertEqual(cb.outcome({'status': 'sending'}), 'SENDING')

    def test_graphql_http200_errors_not_success(self):
        http = FakeHttp({'errors': [{'message': 'fixture failure'}]})
        with self.assertRaises(cb.UnknownOutcome):
            cb.Buffer('fixture', http).mutate('createPost', {})
        self.assertEqual(len(http.calls), 1)

    def test_timeout_never_retries_mutation(self):
        http = FakeHttp(error=cb.UnknownOutcome('timeout'))
        with self.assertRaises(cb.UnknownOutcome):
            cb.Buffer('fixture', http).mutate('createPost', {})
        self.assertEqual(len(http.calls), 1)

    def test_typed_mutation_error_not_success(self):
        http = FakeHttp({'data': {'createPost': {'__typename': 'InvalidInputError', 'message': 'fixture'}}})
        with self.assertRaises(cb.Blocked):
            cb.Buffer('fixture', http).mutate('createPost', {})

    def test_pagination_reads_all_pages(self):
        class Pages(cb.Buffer):
            def __init__(self):
                self.calls = 0
            def graphql(self, query, variables=None):
                self.calls += 1
                return {'posts': {'edges': [{'node': {'id': str(self.calls)}}],
                                  'pageInfo': {'hasNextPage': self.calls < 2, 'endCursor': 'next'}}}
        api = Pages()
        self.assertEqual([p['id'] for p in api.posts('org', 'channel')], ['1', '2'])

    def test_reschedule_omits_media_and_caption(self):
        class Existing:
            def post(self, post_id):
                return {'id': post_id, 'status': 'scheduled', 'schedulingType': 'automatic',
                        'allowedActions': ['updatePostSchedule', 'movePostToDraft']}
        result = cb.change(Existing(), 'fixture', 'reschedule', '2099-01-01T19:00:00+07:00', None)
        self.assertEqual(set(result['preview']), {'id', 'mode', 'dueAt'})
        result = cb.change(Existing(), 'fixture', 'cancel', None, None)
        self.assertEqual(result['preview'], {'id': 'fixture', 'saveToDraft': True})

    def test_no_mutation_without_approval(self):
        class Existing:
            def post(self, post_id):
                return {'id': post_id, 'status': 'scheduled', 'schedulingType': 'automatic',
                        'allowedActions': ['movePostToDraft']}
        with self.assertRaises(cb.Blocked):
            cb.change(Existing(), 'fixture', 'cancel', None, None, execute=True)

    def test_cannot_cancel_sent_post(self):
        class Existing:
            def post(self, post_id):
                return {'id': post_id, 'status': 'sent', 'allowedActions': ['deletePost']}
        with self.assertRaises(cb.Blocked):
            cb.change(Existing(), 'fixture', 'cancel', None, 'fixture', execute=True)

    def test_unverified_plan_and_wrong_platform_rejected(self):
        with self.assertRaises(cb.Blocked):
            cb.validate_plan(make_plan(), {'free_plan_verified': False})
        p = make_plan()
        p['platform'] = 'instagram'
        with self.assertRaises(cb.Blocked):
            cb.validate_plan(p, {'free_plan_verified': True})

    def test_redirect_does_not_forward_credentials(self):
        with self.assertRaises(cb.Blocked):
            cb.NoRedirect().redirect_request(None, None, 302, '', {}, 'https://evil.invalid')

    def test_submit_failure_after_create_does_not_recreate(self):
        plan = make_plan()
        config = {'free_plan_verified': True, 'organization_id': 'org', 'source_folder_id': 'folder'}
        class Media:
            def video(self, *args):
                return Path('fixture.mp4'), 'a' * 64
        class FakeBuffer:
            calls = 0
            def channels(self, org):
                return [{'id': plan['channel_id'], 'service': 'facebook', 'serviceId': 'fixture-page',
                         'organizationId': 'org', 'type': 'page'}]
            def posts(self, *args):
                return []
            def upload(self, *args):
                return 'asset'
            def mutate(self, *args):
                self.calls += 1
                return {'id': 'post-created', 'status': 'scheduled', 'schedulingType': 'automatic'}
        class FailedReport:
            def claim(self, p):
                return {'_row': 2}
            def assert_owner(self, claim):
                pass
            def record(self, claim, state, *args, **kwargs):
                if state == 'SCHEDULED':
                    raise cb.UnknownOutcome('Sheets unavailable')
        api = FakeBuffer()
        with self.assertRaisesRegex(cb.UnknownOutcome, 'postId=post-created'):
            cb.submit(plan, config, api, Media(), FailedReport(), media_probe=lambda p: {})
        self.assertEqual(api.calls, 1)

    def test_source_changed_stops_before_upload_or_claim(self):
        plan = make_plan()
        class Api:
            def channels(self, org):
                return [{'id': plan['channel_id'], 'service': 'facebook', 'serviceId': 'fixture-page',
                         'organizationId': 'org', 'type': 'page'}]
            def posts(self, *args):
                return []
            def upload(self, *args):
                raise AssertionError('Must not upload')
        class Media:
            def video(self, *args):
                return Path('fixture'), 'c' * 64
        with self.assertRaisesRegex(cb.Blocked, 'content changed'):
            cb.submit(plan, {'free_plan_verified': True, 'organization_id': 'org',
                             'source_folder_id': 'folder'}, Api(), Media(), None)


if __name__ == '__main__':
    unittest.main()
