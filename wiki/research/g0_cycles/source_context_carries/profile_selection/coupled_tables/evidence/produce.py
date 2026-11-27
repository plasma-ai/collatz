"""Source-graph synthesis with a prescribed divisor seed, no target input."""
from pathlib import Path
import json
from time import monotonic
import z3

BASE = Path(__file__).resolve().parent
OUTPUT=BASE/"output"; OUTPUT.mkdir(exist_ok=True)
# Five symbolic source contexts; only their exponent transitions are input.
GRAPH = [(0, 1, 0), (0, 2, 1), (1, 1, 2), (2, 1, 3),
         (3, 3, 4), (4, 2, 3), (4, 5, 0)]

def need(v, msg):
    if not v:
        raise RuntimeError(msg)

def solve(q, merge, cap):
    rr = [(-1) % q]
    for e in (2, 1, 1, 3):
        rr.append((3 * rr[-1] + 1) * pow(2**e, -1, q) % q)
    need(all((2**e * rr[j] - 3 * rr[i] - 1) % q == 0
             for i, e, j in GRAPH), 'source graph congruence')
    classes = rr if merge else list(range(5))
    keys = sorted(set(classes))
    # Seed Y=((q-2)X-2c)/q at height 3 and paired low height 1.
    a = 14*q - 32
    b = {r: z3.Int(f'b_{r}') for r in keys}
    t = {r: z3.Int(f't_{r}') for r in keys}
    h = [z3.Int(f'h_{i}') for i in range(7)]
    l = [z3.Int(f'l_{i}') for i in range(7)]
    hp = [z3.Int(f'hp_{i}') for i in range(7)]
    lp = [z3.Int(f'lp_{i}') for i in range(7)]
    sign = [z3.Int(f'sign_{i}') for i in range(7)]
    s = z3.Solver()
    s.set(timeout=12000, random_seed=0)
    s.add(h[0] == 3, l[0] == 1, sign[0] == 1)
    s.add(b[classes[0]] == 6*q-32, t[classes[0]] == 6)
    for i, r in enumerate(rr):
        s.add((a*r+b[classes[i]]) % q == 0)
        s.add((a+b[classes[i]]-t[classes[i]]) % 2 == 0)
    for k, (i, e, j) in enumerate(GRAPH):
        s.add(z3.Or([z3.And(l[k] == lo, h[k] == hi,
                           lp[k] == 2**lo, hp[k] == 2**hi)
                     for hi in range(1, cap+1) for lo in range(hi)]))
        s.add(z3.Or(sign[k] == 1, sign[k] == -1))
        s.add(a + 2**e*b[classes[j]] - 3*b[classes[i]]
              == q*(lp[k]+hp[k]-2))
        s.add(2**e*z3.If(sign[k] == 1, t[classes[j]], -t[classes[j]])
              - 3*t[classes[i]] == lp[k]-hp[k])
        for n, (ii, ee, jj) in enumerate(GRAPH):
            if ii == j:
                s.add(e+z3.If(sign[k] == 1, h[n], l[n])-h[k] >= 1)
                s.add(e+z3.If(sign[k] == 1, l[n], h[n])-l[k] >= 1)
    started = monotonic()
    answer = s.check()
    out = dict(q=q, merge_residues=merge, cap=cap, residues=rr,
               status=str(answer), seconds=monotonic()-started)
    if answer == z3.sat:
        m = s.model()
        bb = [m[b[cl]].as_long() for cl in classes]
        tt = [m[t[cl]].as_long() for cl in classes]
        hh = [m[v].as_long() for v in h]
        ll = [m[v].as_long() for v in l]
        ss = [m[v].as_long() for v in sign]
        for k, (i, e, j) in enumerate(GRAPH):
            need(a + 2**e*bb[j] - 3*bb[i] == q*(2**ll[k]+2**hh[k]-2), 'mean')
            need(2**e*ss[k]*tt[j]-3*tt[i] == 2**ll[k]-2**hh[k], 'difference')
            need((a*rr[i]+bb[i]) % q == 0 and (a+bb[i]-tt[i]) % 2 == 0, 'integrality')
            for n, (ii, ee, jj) in enumerate(GRAPH):
                if ii != j:
                    continue
                for sg in (-1, 1):
                    hi = hh[k] if sg == 1 else ll[k]
                    hn = hh[n] if sg*ss[k] == 1 else ll[n]
                    need(e+hn-hi >= 1, 'literal clocks')
        need(2*q+a == 16*(q-2) and bb[0]-q*tt[0] == -32, 'strict seed')
        out.update(a=a, b=bb, t=tt, high=hh, low=ll, signs=ss,
                   direct_checks_passed=True)
    elif answer == z3.unknown:
        out['reason'] = s.reason_unknown()
    print(json.dumps(out), flush=True)
    return out

results = []
for args in [(65, True, 7), (65, True, 8), (13, True, 8), (5, True, 8),
             (5, False, 8), (13, True, 10), (5, False, 10)]:
    results.append(solve(*args))
(OUTPUT/'signed_table_compiler.json').write_text(json.dumps(results, indent=2)+'\n')
