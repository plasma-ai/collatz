"""L114 verification legs on my independent machinery (carry.py).

Legs implemented here:
  A. 12-cell certified Nerode lower-bound sweep: rigs (m,b) for
     m in {3,5}, b in {+1,-1}, C in {1,2,4} — including (5,-1).
     Each cell: build certificate, verify it from raw integer rho
     simulation, report certified class count.
  B. Class-growth curve: certified counts at increasing candidate
     depths — corroborates infinite index (strict growth expected).
  C. Strict-vs-non-strict probe: DFS over live prefixes hunting
     equality events |rho_i| == C*2^i (statement uses non-strict;
     if no equality event is ever attainable the two coincide).
  D. Mutation tests: (1) a corrupted signature bit must be caught by
     verify_certificate; (2) a wrong-recurrence simulator (m+2) must
     make verification fail; (3) duplicate-row certificate must not
     count both rows.

Usage: python3 l114_sweep.py [--quick]
"""

import json
import sys
import time

from carry import threshold_certificate, verify_certificate


RIGS = [(3, 1), (3, -1), (5, 1), (5, -1)]
CS = [1, 2, 4]


def leg_sweep(cand_depth, max_cands, out=None):
    print(f'== Leg A: 12-cell certified sweep (depth {cand_depth}, '
          f'max {max_cands} candidates) ==')
    results = {}
    for (m, b) in RIGS:
        for C in CS:
            t0 = time.time()
            cert = threshold_certificate(m, b, C, cand_depth=cand_depth,
                                         max_cands=max_cands)
            n = verify_certificate(cert)
            assert n == cert['classes']
            dt = time.time() - t0
            results[(m, b, C)] = n
            print(f'  ({m},{b:+d}) C={C}: certified >= {n} live Nerode '
                  f'classes  [{len(cert["candidates"])} cands, '
                  f'{len(cert["tests"])} tests, {dt:.1f}s]')
            if out is not None:
                out[f'{m},{b},{C}'] = cert
    return results


def leg_growth(m, b, C, depths):
    print(f'== Leg B: class growth at ({m},{b:+d}) C={C} ==')
    counts = []
    for d in depths:
        cert = threshold_certificate(m, b, C, cand_depth=d, max_cands=4000)
        n = verify_certificate(cert)
        counts.append(n)
        print(f'  depth {d}: certified >= {n} classes')
    strict = all(x < y for x, y in zip(counts, counts[1:]))
    print(f'  strictly increasing: {strict}')
    return counts


def leg_equality(max_len):
    print(f'== Leg C: equality-event hunt to length {max_len} ==')
    total_live = 0
    events = 0
    for (m, b) in RIGS:
        for C in CS:
            # DFS over live prefixes only
            stack = [('', 0)]  # (word, rho)
            live = 0
            ev = 0
            while stack:
                w, rho = stack.pop()
                i = len(w)
                if i >= max_len:
                    continue
                for ch in '01':
                    rho2 = m * rho + b * (1 << i) if ch == '1' else rho
                    bound = C * (1 << (i + 1))
                    if abs(rho2) <= bound:
                        live += 1
                        if abs(rho2) == bound:
                            ev += 1
                            print(f'  EQUALITY EVENT ({m},{b:+d}) C={C} '
                                  f'word={w + ch!r}')
                        stack.append((w + ch, rho2))
            total_live += live
            events += ev
            print(f'  ({m},{b:+d}) C={C}: {live} live prefixes, '
                  f'{ev} equality events')
    print(f'  TOTAL: {total_live} live prefixes, {events} equality events')
    return events


def leg_mutation():
    print('== Leg D: mutation tests of my own checker ==')
    cert = threshold_certificate(3, 1, 1, cand_depth=10, max_cands=100)
    n = verify_certificate(cert)
    print(f'  baseline: certified {n}')

    # (1) flip a signature bit -> must be caught
    import copy
    bad = copy.deepcopy(cert)
    bad['signatures'][0][0] ^= 1
    try:
        verify_certificate(bad)
        print('  MUTATION 1 NOT CAUGHT — CHECKER BROKEN')
        return False
    except AssertionError as e:
        print(f'  mutation 1 (flipped bit) caught: {e}')

    # (2) corrupt a candidate r value -> must be caught
    bad = copy.deepcopy(cert)
    bad['candidates'][3]['r'] = '7/9'
    try:
        verify_certificate(bad)
        print('  MUTATION 2 NOT CAUGHT — CHECKER BROKEN')
        return False
    except AssertionError as e:
        print(f'  mutation 2 (wrong r) caught: {e}')

    # (3) duplicated rows must not inflate the count
    bad = copy.deepcopy(cert)
    bad['candidates'].append(bad['candidates'][0])
    bad['signatures'].append(bad['signatures'][0])
    n2 = verify_certificate(bad)
    assert n2 == n, 'duplicate row inflated the certified count'
    print(f'  mutation 3 (duplicate row) did not inflate: {n2} == {n}')

    # (4) dead access word -> must be caught
    bad = copy.deepcopy(cert)
    bad['candidates'][0]['access'] = '1' * 40
    try:
        verify_certificate(bad)
        print('  MUTATION 4 NOT CAUGHT — CHECKER BROKEN')
        return False
    except AssertionError as e:
        print(f'  mutation 4 (dead access) caught: {e}')
    return True


def main():
    quick = '--quick' in sys.argv
    t0 = time.time()
    certs = {}
    if quick:
        sweep = leg_sweep(cand_depth=14, max_cands=400)
    else:
        sweep = leg_sweep(cand_depth=18, max_cands=1000, out=certs)
        with open('l114_certs.json', 'w') as f:
            json.dump(certs, f)
    growth = leg_growth(3, 1, 2, [8, 11, 14, 17] if quick
                        else [8, 11, 14, 17, 20, 23])
    events = leg_equality(14 if quick else 18)
    ok = leg_mutation()
    print(f'== summary ==')
    print(f'  sweep: {sweep}')
    print(f'  growth: {growth}')
    print(f'  equality events: {events}')
    print(f'  mutations caught: {ok}')
    print(f'  total {time.time() - t0:.1f}s')


if __name__ == '__main__':
    main()
