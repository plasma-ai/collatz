"""Broader continuation test after increasing margins exhaust a finite menu.

Use exact homogeneous floor certificates to screen words, and a single cheap
integer lift to obtain their carry state. Final witnesses are checked literally.
Positive carry during the growth phase is allowed in this repair.
"""
from fractions import Fraction as F
from pathlib import Path
from math import log2
import json
import sys
from common import ASSETS, OUTPUT, require
from model import next_state, guard_bits, zero_reset, B0
from core import A, T, d, D, seed, Jless
from families import lift

def fast_state(w, cut):
    n = seed(w) + 3 * 2 ** len(w)
    m = A * (n + 1) + B0 - 1
    require(m.denominator == 1 and m > 0, 'finite_menu.py: obligation 23')
    x, y = (n, int(m))
    es, hs = ([], [])
    for t in range(cut):
        es.append(x % 2)
        hs.append(y % 2)
        require(es[-1] == w[t], 'finite_menu.py: obligation 28')
        x, y = (T(x), T(y))
    de = sum(hs) - sum(es)
    b = y + 1 - A * F(3) ** de * (x + 1)
    return (es, hs, de, b)

def floor_test(es, de, b):
    w = es + guard_bits(de, b) + [0]
    deps = [0] * len(w)
    for t in range(len(w) - 2, -1, -1):
        deps[t] = 1 + deps[t + 1] if w[t] else 0
    require(deps[0] == 4, 'finite_menu.py: obligation 41')
    odds = 0
    for t in range(len(es) + 1):
        exponent = 9 * t + 8 * deps[t] - 32
        if exponent > 0 and 3 ** (9 * odds) < 2 ** exponent:
            return (False, dict(clock=t, depth=deps[t], odds=odds, exponent=exponent))
        if t < len(es):
            odds += es[t]
    return (True, None)

def excludes_literal_floor(es, de, b, failure):
    w = es + guard_bits(de, b)
    padding = ((5 * 3 ** sum(w) + 1) ** 3).bit_length() // 2 + 2
    ell = len(w) + padding
    t, odds, exponent = (failure['clock'], failure['odds'], failure['exponent'])
    H = ell - t
    require(H > 0, 'finite_menu.py: obligation 62')
    return 3 ** (9 * odds) * (2 ** H + 1) ** 9 < 2 ** (9 * H + exponent)

def checked_fixture(es, hs, de, b, mod3):
    n = lift(es + guard_bits(de, b), mod3)
    m = A * (n + 1) + B0 - 1
    require(m.denominator == 1 and m > 0 and Jless(int(m), n), 'finite_menu.py: obligation 69')
    x, y = (n, int(m))
    first_floor_fail = None
    for t in range(len(es) + 1):
        if first_floor_fail is None and Jless(x, n):
            first_floor_fail = t
        if t < len(es):
            require((x % 2, y % 2) == (es[t], hs[t]), 'finite_menu.py: obligation 76')
            x, y = (T(x), T(y))
    require(y + 1 == A * F(3) ** de * (x + 1) + b, 'finite_menu.py: obligation 78')
    return dict(mod3=mod3, n=str(n), source=str(m), n_bits=n.bit_length(), Dn=D(n), Dx=D(x), Dy=D(y), floor_fail=first_floor_fail)

def main():
    obj = json.loads((ASSETS / 'margins.json').read_text())
    es, hs = (list(map(int, obj['input_bits'])), list(map(int, obj['output_bits'])))
    row = obj['circuits'][-1]
    de, b = (row['delta'], F(row['carry']))
    require(fast_state(es + guard_bits(de, b) + [0], len(es)) == (es, hs, de, b), 'finite_menu.py: obligation 88')
    require(floor_test(es, de, b)[0], 'finite_menu.py: obligation 89')
    prev = row['return_time'] - row['reset']
    beam = [(es, hs, de, b, prev, row['margin'], [])]
    last = beam
    logs = []
    for gen in range(3):
        candidates = []
        tested = positive_growth_states = negative_end = floor_pass = 0
        floor_excluded = reset_fail = 0
        first_floor_exclusion = None
        for es, hs, de, b, prev, previous_margin, rows in beam:
            for dep in (2, 3, 4, 6, 8, 12, 16):
                for reps in (1, 2, 4, 8, 16, 32):
                    pre = es + guard_bits(de, b) + [0]
                    w = pre + ([1] * dep + [0]) * (reps + 2)
                    cut = len(pre) + (dep + 1) * reps
                    ge, gh, gd, gb = fast_state(w, cut)
                    require(gh[:len(hs)] == hs, 'finite_menu.py: obligation 106')
                    positive_growth_states += gb >= 0
                    for K in range(32, 641, 32):
                        margin = 3 * K - 2 * (len(ge) - prev)
                        if margin < previous_margin + 32:
                            continue
                        ee, hh, dd, bb = (ge.copy(), gh.copy(), gd, gb)
                        for _ in range(K):
                            e, dd, bb = next_state(dd, bb, 1)
                            ee.append(e)
                            hh.append(1)
                        end = len(ee)
                        tested += 1
                        if bb >= 0:
                            continue
                        negative_end += 1
                        reset, dd, bb = zero_reset(ee, hh, dd, bb, limit=800)
                        if reset is None or reset < 0:
                            reset_fail += 1
                            continue
                        good, failure = floor_test(ee, dd, bb)
                        if not good:
                            require(excludes_literal_floor(ee, dd, bb, failure), 'finite_menu.py: obligation 127')
                            floor_excluded += 1
                            if first_floor_exclusion is None:
                                first_floor_exclusion = dict(growth_depth=dep, reps=reps, K=K, reset=reset, return_time=len(ee), **failure)
                            continue
                        floor_pass += 1
                        score = sum(ee) * log2(3) - len(ee)
                        r = dict(depth=dep, reps=reps, K=K, reset=reset, positive_growth_carry=gb >= 0, margin=margin, delta=dd, carry=str(bb), return_time=len(ee), homogeneous_growth_bits=score)
                        candidates.append((score, margin, -len(ee), ee, hh, dd, bb, end, margin, rows + [r]))
        candidates.sort(key=lambda z: z[:3], reverse=True)
        beam, seen = ([], set())
        for z in candidates:
            key = (z[5], z[6])
            if key in seen:
                continue
            seen.add(key)
            beam.append(tuple(z[3:]))
            if len(beam) == 6:
                break
        item = dict(generation=gen, tested=tested, positive_growth_states=positive_growth_states, negative_end=negative_end, floor_pass=floor_pass, reset_fail=reset_fail, literal_floor_excluded=floor_excluded, first_floor_exclusion=first_floor_exclusion, leaders=[x[-1][-1] for x in beam])
        logs.append(item)
        print(item, flush=True)
        if not beam:
            break
        last = beam
    es, hs, de, b, prev, margin, rows = last[0]
    fixtures = [checked_fixture(es, hs, de, b, r) for r in (0, 1)]
    require(all((v['floor_fail'] is None and v['Dn'] == 12 for v in fixtures)), 'finite_menu.py: obligation 162')
    require(len(logs) == 1 and not rows, 'bounded menu has no successful continuation')
    require(tuple(logs[0][key] for key in ('tested', 'positive_growth_states', 'negative_end',
            'floor_pass', 'reset_fail', 'literal_floor_excluded')) == (611, 20, 509, 0, 27, 482),
            'complete partition of the declared finite continuation menu')
    result = dict(logs=logs, additional_circuits=rows, input_bits=''.join(map(str, es)), output_bits=''.join(map(str, hs)), final_delta=de, final_carry=str(b), fixtures=fixtures)
    (OUTPUT / 'finite_menu.json').write_text(json.dumps(result, indent=2) + '\n')
    print('final', len(rows), len(es), [(v['n_bits'], v['Dn'], v['Dy']) for v in fixtures], flush=True)
if __name__ == '__main__':
    main()
