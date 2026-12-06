#!/usr/bin/env python3
"""Geometry-only stair calculator. K targets, not a code compliance check."""
import argparse
import json
import math

def calculate(H, N, T, flights, W=1000, landing=1000, gap=100, headroom=None):
    if not all(math.isfinite(v) and v > 0 for v in (H, T, W, landing)):
        raise ValueError("H, T, W and landing must be positive and finite")
    if not math.isfinite(gap) or gap < 0:
        raise ValueError("gap must be nonnegative and finite")
    if not isinstance(N, int) or N < 2 or not flights or any(not isinstance(n, int) or n < 2 for n in flights) or sum(flights) != N:
        raise ValueError("integer risers per straight flight >= 2; sum must equal N")
    if headroom is not None and (not math.isfinite(headroom) or headroom <= 0):
        raise ValueError("headroom must be positive and finite")
    R = H / N
    runs = [(n-1)*T for n in flights]
    warnings = []
    for ok, message in [(160 <= R <= 180, "R outside K 160–180"), (250 <= T <= 300, "T outside K 250–300"), (600 <= 2*R+T <= 640, "2R+T outside K 600–640"), (W >= 900, "W below K 900"), (landing >= W, "landing below K flight width"), (headroom is None or headroom >= 2100, "headroom below K 2100")]:
        if not ok:
            warnings.append(message)
    result = {"H_mm": H, "N": N, "R_mm": R, "T_mm": T, "W_mm": W, "2R_plus_T_mm": 2*R+T, "slope_deg": math.degrees(math.atan(R/T)), "flights": flights, "independent_treads": [n-1 for n in flights], "runs_mm": runs, "sum_risers_mm": N*R, "headroom_mm": headroom, "K_warnings": warnings, "geometry_status": "PASS", "legal_status": "UNKNOWN", "limits": "Straight flights only; no proof of headroom along full route, structure, guardrail, flight riser limits, accessibility or fire safety."}
    if len(flights) == 2:
        result["U_core_if_parallel_mm"] = [2*W+gap, max(runs)+landing]
    return result

def self_test():
    rows = [(3000,18,[9,9],3240),(3300,19,[9,10],3520),(3600,21,[10,11],3800),(3900,23,[11,12],4080),(4200,24,[12,12],4080),(4500,26,[13,13],4360)]
    for h,n,f,L in rows:
        a = calculate(h,n,280,f)
        assert math.isclose(a["sum_risers_mm"],h)
        assert a["U_core_if_parallel_mm"] == [2100,L]
        assert not a["K_warnings"] and a["legal_status"] == "UNKNOWN"
    assert calculate(3600,21,280,[10,11],headroom=2000)["K_warnings"]
    assert calculate(3600,18,250,[9,9])["K_warnings"]
    try:
        calculate(3600,21,280,[10,10])
    except ValueError:
        pass
    else:
        raise AssertionError("inconsistent flight count accepted")
    print("PASS: 9 geometry scenarios; legal compliance not tested.")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    p.add_argument("--height",type=float)
    p.add_argument("--risers",type=int)
    p.add_argument("--tread",type=float,default=280)
    p.add_argument("--flights",type=int,nargs="+")
    p.add_argument("--width",type=float,default=1000)
    p.add_argument("--landing",type=float,default=1000)
    p.add_argument("--gap",type=float,default=100)
    p.add_argument("--headroom",type=float)
    args=p.parse_args()
    if args.self_test:
        self_test()
    else:
        if args.height is None or args.risers is None or args.flights is None:
            p.error("--height, --risers and --flights required")
        try:
            print(json.dumps(calculate(args.height,args.risers,args.tread,args.flights,args.width,args.landing,args.gap,args.headroom),ensure_ascii=False,indent=2))
        except ValueError as e:
            p.error(str(e))
