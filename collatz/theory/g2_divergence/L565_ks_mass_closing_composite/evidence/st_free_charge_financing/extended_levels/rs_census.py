#!/usr/bin/env python3
"""Independent census of the registered st_free_charge_financing
convention (FORMULATION.md) -- written from the registered text, not from
probe.py, as a cross-implementation. Streaming (no row storage), tracks the
global interior minimum per level to decide dip-filter vacuity empirically.

Registered convention implemented:
- level j, exits = odd x in (2^j, 2^(j+1)); Syracuse step y -> (3y+1)/2^v2.
- window: first image drops below 2^j; walk until return above 2^j (window)
  or reach 1 (absorbed; not a window). gap g = steps, E = total valuation.
- vals = the g post-exit odd points (interior + first-return point,
  excluding the exit); chain c(W) = 1 + #{adjacent level changes} over vals
  (levels = bit_length-1), the registered maximal constant-dyadic-block count.
- non-dipping: every strict-interior point >= 2^m, m = j - ceil(log2 j^4);
  vacuous when m < 0.
- proxies: slope_A 10000*g > 6637*j ; ceiling_B g > ceil(6637*j/10000).
- display: chain <= 0.66*j + 1, tested as 100*c > 66*j + 100 (violation).

A STOP file named by --stop-file ends the run at the next polled exit (every
65536 exits); the record is then status incomplete and the exit code is 2.
"""
import argparse, json, sys, time
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--levels', nargs='+', type=int, required=True)
ap.add_argument('--step-cap', type=int, default=100_000)
ap.add_argument('--stop-file', type=Path, default=None)
ap.add_argument('--output-json', type=Path, required=True)
a = ap.parse_args()

def census(j):
    lo = 1 << j
    hi = lo << 1
    m = j - (j**4 - 1).bit_length()
    dip_floor = None if m < 0 else 1 << m
    n_windows = 0
    absorbed = 0
    min_interior_global = None   # min over ALL windows' interiors (unfiltered class)
    stats = {}
    for name in ('slope_A', 'ceiling_B'):
        stats[name] = {'qual': 0, 'S': 0, 'max_chain': 0, 'plus1': 0,
                       'qual_unfiltered': 0, 'S_unfiltered': 0,
                       'plus1_unfiltered': 0, 'max_chain_unfiltered': 0,
                       'first_plus1_witness': None}
    thr_B = (6637 * j + 9999) // 10000   # ceil(6637 j/10000)
    for x in range(lo + 1, hi, 2):
        if a.stop_file is not None and (x & 0xffff) == 1 and a.stop_file.exists():
            raise RuntimeError(f'stop-file seen inside j={j} at exit {x}')
        t = 3 * x + 1
        y = t >> ((t & -t).bit_length() - 1)
        if y >= lo:
            continue
        g = 1
        E = (t & -t).bit_length() - 1
        prev_level = y.bit_length() - 1
        chain = 1
        interior_min = None
        steps = 0
        while True:
            if y == 1:
                absorbed += 1
                y = None
                break
            if y >= lo:
                break
            # y is a strict-interior point of the excursion (odd, >= 3)
            interior_min = y if interior_min is None or y < interior_min else interior_min
            t = 3 * y + 1
            v = (t & -t).bit_length() - 1
            y = t >> v
            g += 1
            E += v
            lev = y.bit_length() - 1
            if lev != prev_level:
                chain += 1
                prev_level = lev
            steps += 1
            if steps > a.step_cap:
                raise RuntimeError(f'step cap hit j={j} exit={x}')
        if y is None:
            continue
        # window: returned above threshold
        assert lo <= y < hi, (j, x, y)
        assert (1 << (E + 1)) > 3**g, (j, x, g, E)
        assert chain <= g
        n_windows += 1
        if interior_min is not None and (min_interior_global is None
                                         or interior_min < min_interior_global):
            min_interior_global = interior_min
        nondip = dip_floor is None or interior_min is None or interior_min >= dip_floor
        viol = 100 * chain > 66 * j + 100
        for name, beyond in (('slope_A', 10000 * g > 6637 * j),
                             ('ceiling_B', g > thr_B)):
            if not beyond:
                continue
            st = stats[name]
            st['qual_unfiltered'] += 1
            st['S_unfiltered'] += g
            if chain > st['max_chain_unfiltered']:
                st['max_chain_unfiltered'] = chain
            if viol:
                st['plus1_unfiltered'] += 1
            if nondip:
                st['qual'] += 1
                st['S'] += g
                if chain > st['max_chain']:
                    st['max_chain'] = chain
                if viol:
                    st['plus1'] += 1
                    if st['first_plus1_witness'] is None:
                        st['first_plus1_witness'] = {
                            'exit': x, 'return': y, 'gap': g, 'E': E,
                            'chain_runs': chain, 'min_interior': interior_min}
    out = {'j': j, 'm': m, 'dip_floor': dip_floor, 'windows': n_windows,
           'absorbed': absorbed, 'min_interior_over_all_windows': min_interior_global,
           'filter_excludes_nothing': (dip_floor is None or min_interior_global is None
                                       or min_interior_global >= dip_floor),
           'display_bound_0.66j_plus_1': (66 * j + 100) / 100.0}
    for name in ('slope_A', 'ceiling_B'):
        st = stats[name]
        out[name] = {'qualifying_nondip': st['qual'], 'S_nondip': st['S'],
                     'max_chain_nondip': st['max_chain'], 'plus1_nondip': st['plus1'],
                     'qualifying_unfiltered': st['qual_unfiltered'],
                     'S_unfiltered': st['S_unfiltered'],
                     'max_chain_unfiltered': st['max_chain_unfiltered'],
                     'plus1_unfiltered': st['plus1_unfiltered'],
                     'first_plus1_witness': st['first_plus1_witness'],
                     'Q_times_2j': st['S'] * j**3}   # S*j^3; compare to 2^j externally
    return out

results = []
status = 'complete'
err = None
try:
    for j in a.levels:
        t0 = time.monotonic()
        r = census(j)
        r['seconds'] = round(time.monotonic() - t0, 1)
        results.append(r)
        print(json.dumps(r), flush=True)
except Exception as e:
    status = 'incomplete'
    err = f'{type(e).__name__}: {e}'
a.output_json.write_text(json.dumps({'status': status, 'error': err,
                                     'results': results}, indent=2) + '\n')
print(f'RS_CENSUS status={status} levels_done={[r["j"] for r in results]} err={err}')
sys.exit(0 if status == 'complete' else 2)
