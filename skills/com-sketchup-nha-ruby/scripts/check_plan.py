#!/usr/bin/env python3
"""Numerical preflight, all dimensions millimetres; requires only Python stdlib."""
import json, math, sys
def validate(plan):
    errors=[]; warnings=[]
    for wall in plan.get('walls',[]):
        name=wall.get('name','?')
        p,q=wall['start'],wall['end']
        length=math.hypot(q[0]-p[0],q[1]-p[1])
        h=wall['height']; thickness=wall['thickness']
        if min(length,h,thickness)<=0: errors.append(f'{name}: kích thước tường không hợp lệ')
        spans=[]
        for o in wall.get('openings',[]):
            mid,w,b,hole=o['center'],o['width'],o.get('sill',0),o['height']
            lo,hi=mid-w/2,mid+w/2
            if w<=0 or hole<=0 or lo<0 or hi>length or b<0 or b+hole>h:
                errors.append(f'{name}: ô cửa vượt phạm vi tường ({o})')
            elif min(lo,length-hi)<50: warnings.append(f'{name}: mép ô cửa cách đầu tường dưới 50 mm')
            for a,c,base,top in spans:
                if min(c,hi)>max(a,lo) and min(top,b+hole)>max(base,b):
                    errors.append(f'{name}: hai ô mở chồng nhau')
            spans.append((lo,hi,b,b+hole))
    # Axis-aligned furniture bounding boxes in the same floor; ignore rugs/decor by type.
    items=[x for x in plan.get('furniture',[]) if x.get('collision',True)]
    for i,a in enumerate(items):
        ab=a['bbox']
        if ab[2]<=ab[0] or ab[3]<=ab[1]: errors.append(f"{a['name']}: bbox sai")
        for b in items[i+1:]:
            if a.get('floor',1)!=b.get('floor',1): continue
            bb=b['bbox']
            if min(ab[2],bb[2])>max(ab[0],bb[0]) and min(ab[3],bb[3])>max(ab[1],bb[1]):
                warnings.append(f"{a['name']} / {b['name']}: chiếu bằng giao nhau, kiểm tra 3D")
    return {'ok':not errors,'errors':errors,'warnings':warnings}
if __name__=='__main__':
    if len(sys.argv)!=2: raise SystemExit('Usage: python check_plan.py plan.json')
    result=validate(json.load(open(sys.argv[1],encoding='utf-8')))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result['ok'] else 2)
