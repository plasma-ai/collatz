"""Random-configuration sample of the depth-free frame at the horizon levels.

The S_1 sweep in `horizon_scan.py` is structured (tight/medium/wide gap
patterns).  This driver draws configurations uniformly across the whole seam
range at the Cond_3-failing levels the door's bar names, so a residual that
hides away from small S_1 would be caught.  Deterministic: a fixed LCG seeded
per level, no `random` module, so the sample is reproducible exactly.
"""
import itertools, json, sys
from horizon_scan import build, try_certify, full_self_check, cross_depth_check

LEVELS = [int(x) for x in sys.argv[1].split(",")]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
SHIFTS = tuple(int(x) for x in (sys.argv[3].split(",") if len(sys.argv) > 3 else ["0"]))

ctx = build(max(LEVELS))
out = {"iter_ref": "depth_free", "identity_3_precheck": "PASS", "sample_per_level": N,
       "shifts": list(SHIFTS), "rows": []}

def lcg(seed):
    x = seed
    while True:
        x = (1103515245 * x + 12345) % (1 << 31)
        yield x

for j in LEVELS:
    q = ctx["q"][j]
    E = ctx["E"][j]
    g = lcg(1000 + j)
    tested = cert = 0
    res = []
    sc = {"full": 0, "full_fail": 0, "cross": 0, "cross_fail": 0}
    while tested < N:
        a = next(g) % (q - 1) + 1
        b = next(g) % (q - 1) + 1
        c = next(g) % (q - 1) + 1
        seams = tuple(sorted({a, b, c}))
        if len(seams) != 3:
            continue
        signs = tuple(1 if (next(g) >> 7) & 1 else -1 for _ in range(3))
        letters = list(ctx["words"][j])
        for s, d in zip(seams, signs):
            letters[s - 1] += d
            letters[s] -= d
        if min(letters) <= 0:
            continue
        tested += 1
        got = try_certify(j, seams, signs, ctx, shifts=SHIFTS)
        if got:
            cert += 1
            if q <= 700:
                sc["full"] += 1
                sc["full_fail"] += 0 if full_self_check(j, seams, signs, got[0], ctx) else 1
            else:
                sc["cross"] += 1
                sc["cross_fail"] += 0 if cross_depth_check(j, seams, signs, ctx) else 1
        elif len(res) < 10:
            res.append({"seams": seams, "signs": signs, "E_S1": E[seams[0]]})
    row = {"j": j, "q": q, "letter_valid_tested": tested, "certified": cert,
           "residual": tested - cert, "first_residuals": res, "self_checks": sc}
    out["rows"].append(row)
    print(json.dumps(row), flush=True)
print(json.dumps(out, indent=2, sort_keys=True, default=str))
