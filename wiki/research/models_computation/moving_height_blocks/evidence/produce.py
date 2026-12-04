"""Reproduce bounded directed discovery searches, not interval censuses.

From the repository root:
  uv run --no-sync python wiki/research/models_computation/moving_height_blocks/evidence/produce.py predecessors
  uv run --no-sync python wiki/research/models_computation/moving_height_blocks/evidence/produce.py perturbations

Both use exact integer orbits and rational selection scores. Runtime is under
one minute each. Files go only to the ignored evidence/output/ directory;
they are discovery products, never substitutes for the accepted witness.
"""

import argparse
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

from util.blocks import require, step, trace, slow_check
from util.panels import SOURCES

ROOT = Path(__file__).resolve().parent / 'output'

def predecessors():
    seeds = SOURCES[:5] + [27]
    beam = [(x, x, ()) for x in seeds]
    seen = set(seeds)
    histogram = Counter()
    best = []
    max_depth, beam_width, max_a = 32, 1024, 10
    for depth in range(1, max_depth + 1):
        ranked = []
        for z, seed, history in beam:
            if z % 3 == 0:
                continue
            for a in range(1, max_a + 1):
                numerator = (z << a) - 1
                if numerator % 3:
                    continue
                x = numerator // 3
                if x <= 1 or x in seen:
                    continue
                seen.add(x)
                require(step(x) == (z, a), 'exact inverse edge')
                r = trace(x, stop_on_descent=True)
                delay = r['first_descent'] or 17
                histogram[delay] += 1
                # Prefer later descents and then large last predescent margins.
                surviving = [int(row['end']) for row in r['rows']
                             if not row['below_source']]
                margin = Fraction(min(surviving), x) if surviving else Fraction(0)
                score = (delay, margin, -x.bit_length(), -x)
                record = dict(seed=str(seed), reverse_word=history + (a,),
                              delay=delay, trace=r)
                ranked.append((score, x, seed, history + (a,)))
                if not best or delay >= best[0]['delay']:
                    best.append(record)
                    best.sort(key=lambda item: (-item['delay'],
                                              item['trace']['source_bits'],
                                              int(item['trace']['source'])))
                    best = best[:20]
                if delay == 17:
                    slow_check(r)
                    (ROOT / 'counterexample.json').write_text(
                        json.dumps(record, indent=2) + '\n')
                    print('COUNTEREXAMPLE', x, 'depth', depth, flush=True)
                    (ROOT / 'preimage_panel.json').write_text(json.dumps(dict(
                        max_depth=max_depth, beam_width=beam_width, max_a=max_a,
                        reached_depth=depth, histogram=dict(histogram),
                        top=best), indent=2) + '\n')
                    return
        ranked.sort(reverse=True)
        beam = [(x, seed, history) for score, x, seed, history
                in ranked[:beam_width]]
        print('depth', depth, 'tested', sum(histogram.values()), 'best',
              best[0]['delay'], 'source', best[0]['trace']['source'], flush=True)
        if not beam:
            break
    for record in best:
        r = trace(int(record['trace']['source']))
        slow_check(r)
        record['trace'] = r
    (ROOT / 'preimage_panel.json').write_text(json.dumps(dict(
        max_depth=max_depth, beam_width=beam_width, max_a=max_a,
        reached_depth=depth, histogram=dict(histogram), top=best), indent=2) + '\n')


def perturbations():
    seeds = SOURCES[:5] + [4934522710657]
    beam = [(x, i, ()) for i, x in enumerate(seeds)]
    seen = set(seeds)
    hist = Counter()
    top = []
    width, max_rounds = 128, 16
    for round_number in range(1, max_rounds + 1):
        candidates = []
        for n, i, path in beam:
            for bit in range(1, min(n.bit_length() + 5, 160)):
                for sign in [-1, 1]:
                    x = n + sign * (1 << bit)
                    if x <= 1 or x in seen:
                        continue
                    seen.add(x)
                    r = trace(x, stop_on_descent=True)
                    delay = r['first_descent'] or 17
                    hist[delay] += 1
                    # Exact rational comparison avoids using approximate logs.
                    surviving = [int(row['end']) for row in r['rows']
                                 if not row['below_source']]
                    margin = Fraction(min(surviving), x) if surviving else Fraction(0)
                    score = (delay, margin, -x.bit_length(), -x)
                    new_path = path + ((bit, sign),)
                    candidates.append((score, x, i, new_path))
                    if delay >= 12:
                        top.append(dict(source=str(x), seed=str(seeds[i]),
                                        path=new_path, delay=delay))
                    if delay == 17:
                        slow_check(r)
                        out = dict(seed=str(seeds[i]), path=new_path,
                                   delay=delay, trace=r)
                        (ROOT / 'counterexample.json').write_text(
                            json.dumps(out, indent=2) + '\n')
                        print('COUNTEREXAMPLE', x, flush=True)
                        (ROOT / 'dyadic_panel.json').write_text(json.dumps(dict(
                            width=width, max_rounds=max_rounds,
                            rounds=round_number, histogram=dict(hist), top=top,
                            counterexample=out), indent=2) + '\n')
                        return
        candidates.sort(reverse=True)
        beam = [(x, i, path) for score, x, i, path in candidates[:width]]
        print('round', round_number, 'count', sum(hist.values()), 'best',
              max(hist), 'front', beam[0][0] if beam else None, flush=True)
        if not beam:
            break
    top.sort(key=lambda row: (-row['delay'], int(row['source'])))
    top = top[:20]
    for row in top:
        row['trace'] = trace(int(row['source']))
        slow_check(row['trace'])
    (ROOT / 'dyadic_panel.json').write_text(json.dumps(dict(
        width=width, max_rounds=max_rounds, rounds=round_number,
        histogram=dict(hist), top=top), indent=2) + '\n')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('family', choices=['predecessors', 'perturbations'])
    args = parser.parse_args()
    ROOT.mkdir(parents=True, exist_ok=True)
    if args.family == 'predecessors':
        predecessors()
    else:
        perturbations()
