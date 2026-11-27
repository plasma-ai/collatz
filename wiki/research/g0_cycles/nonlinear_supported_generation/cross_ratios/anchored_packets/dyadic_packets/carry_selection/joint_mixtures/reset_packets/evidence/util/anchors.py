"""Source-first small-denominator anchors; trace only their actual trajectories.

No target words are supplied, and this is not a census of a boundary graph.
All cycles are reconstructed from the first successful anchor in a fixed order.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
from arithmetic import orbit, need
from reset_solver import solve, det


def compositions(n, r):
    if r == 1:
        yield (n,)
    else:
        for a in range(1, n-r+2):
            for tail in compositions(n-a, r-1):
                yield (a,) + tail


def slices(xs, w):
    ans = {}
    for b in range(min(w), max(w)+1):
        v = [F(x) for x, a in zip(xs, w) if a == b]
        for i, j in combinations(range(len(w)), 2):
            aa, bb = 2**w[i], 2**w[j]
            if min(aa, bb) < 2**b < max(aa, bb):
                t = F(2**b-bb, aa-bb)
                v.append(t*xs[i]+(1-t)*xs[j])
        if v:
            ans[b] = min(v), max(v)
    return ans


def step(x, q, k):
    y = q*x+k
    if y <= 0:
        return None, None
    b = (y & -y).bit_length()-1
    return y >> b, b


def represent(xs, w, z, b):
    cols = [[1, x, 2**a] for x, a in zip(xs, w)]
    for r in (2, 3):
        for ph in combinations(range(len(w)), r):
            # Use D=1: only positivity and exact moment, not coefficient payment.
            al = solve([cols[p] for p in ph], [1, z, 2**b], 1)
            if al is not None and min(al) > 0:
                return dict(phases=ph, weights=list(map(str, al)))
    return None


def search(w, k=1, q=3, require_slices=True):
    fs = orbit(w, k=k, q=q)
    need(all(x.denominator == 1 for x in fs), 'integer native source')
    xs = list(map(int, fs)); m, M = min(xs), max(xs)
    sl = slices(xs, w)
    seen_anchors = set(); failures = {}; count = 0
    # The order, fixed independently of targets, is part of this constructor.
    for den in (2, 3, 4, 6, 8, 12, 16):
        for r in (2, 3):
            for ph in combinations(range(len(w)), r):
                for nums in compositions(den, r):
                    value = sum(n*xs[p] for p, n in zip(ph, nums))
                    if value % den:
                        continue
                    z = value // den
                    if z % 2 == 0 or z in xs or z in seen_anchors:
                        continue
                    seen_anchors.add(z); count += 1
                    path = []; pos = {}; x = z; fail = None
                    while x not in pos:
                        if not (m if require_slices else 0) < x < M:
                            fail = 'hull'; break
                        y, b = step(x, q, k)
                        if y is None or b < 1:
                            fail = 'positivity'; break
                        if require_slices and (b not in sl or not sl[b][0] <= x <= sl[b][1]):
                            fail = 'slice'; break
                        pos[x] = len(path); path.append((x, b)); x = y
                    if fail:
                        failures[fail] = failures.get(fail, 0) + 1
                        continue
                    cyc = path[pos[x]:]
                    if max(z for z, b in cyc) <= m:
                        failures['cycle_below_hull'] = failures.get('cycle_below_hull', 0) + 1
                        continue
                    reps = []
                    if require_slices:
                        reps = [represent(xs, w, z, b) for z, b in cyc]
                        need(all(reps), 'slice-to-positive representation')
                    # If the anchor has a transient, integrality remains paid
                    # at a later state: iterate its original affine mixture.
                    # It need not remain a positive mixture before entry.
                    return dict(source=xs, w=w, k=k, q=q, require_slices=require_slices,
                                anchors_tested=count, anchor=dict(value=z, phases=ph, nums=nums, den=den),
                                transient=path[:pos[x]], cycle=cyc, representations=reps,
                                failures=failures, slices={str(b):list(map(str, x)) for b,x in sl.items()})
    return dict(source=xs, w=w, k=k, q=q, require_slices=require_slices,
                anchors_tested=count, cycle=None, failures=failures,
                slices={str(b):list(map(str, x)) for b,x in sl.items()})


def main():
    cases = [('H2', tuple(map(int, '1111312123')), 499, 3),
             ('native5_higher', tuple(map(int, '11113111122412122')), 5, 3),
             ('native5_terminal', tuple(map(int, '11111211212321115')), 5, 3),
             ('native13_terminal', (1,2,1,2,2), 13, 3),
             ('native29', (1,1,2,2,1,2,1,3,4), 29, 3),
             ('M5', (1,2), -1, 3), ('M17', (1,1,1,2,1,1,4), -1, 3),
             ('F13', (1,1,5), 1, 5), ('F17', (1,3,3), 1, 5),
             ('ordinary1', (2,), 1, 3)]
    out = {}
    for name, w, k, q in cases:
        modes = {}
        for mode in (True, False):
            r = search(w, k, q, mode); modes[str(mode)] = r
            print(name, mode, json.dumps(r), flush=True)
            if r['cycle']:
                break
        out[name] = modes
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
