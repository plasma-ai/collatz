"""Bounded primitive masking discovery; no nonexistence claim from no hits.

Run from the repository root with uv run --no-sync python and this path,
then --mode prime or --mode broad. Writes exploratory data only to output/.
Each forcing uses at most 500000 trajectory steps below 160 bits; the
start windows and forcing ranges are explicit below. Runtime can be minutes.
"""

import argparse
import json
from math import gcd, isqrt
from pathlib import Path

from util.arithmetic import checker, data, require


def cycles(forcing, starts, step_limit=500000):
    known, found = set(), {}
    steps = 0
    for start in range(1, starts, 2):
        if start in known:
            continue
        seen, path, word = {}, [], []
        value = start
        while value not in known and value not in seen and value.bit_length() < 160:
            seen[value] = len(path)
            path.append(value)
            t = 3 * value + forcing
            exponent = (t & -t).bit_length() - 1
            word.append(exponent)
            value = t >> exponent
            steps += 1
            if steps >= step_limit:
                return found
        if value in seen:
            cut = seen[value]
            xs, ws = path[cut:], word[cut:]
            j = xs.index(min(xs))
            xs, ws = xs[j:] + xs[:j], ws[j:] + ws[:j]
            found[xs[0]] = (xs, ws)
        known.update(path)
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--mode', choices=['prime', 'broad'], default='prime')
    mode = parser.parse_args().mode
    if mode == 'prime':
        forcings = [
            p for p in range(5, 200) if all(p % d for d in range(2, isqrt(p) + 1))
        ]
        starts = 10001
    else:
        forcings = [q for q in range(5, 3000, 2) if q % 3]
        starts = 5001
    hits, count = [], 0
    for forcing in forcings:
        for xs, word in cycles(forcing, starts).values():
            rho, delta = data(word)
            require(forcing * rho == xs[0] * delta, 'detected cycle exact closure')
            q = delta // gcd(rho, delta)
            if q == 1:
                continue
            count += 1
            hit = len(word) % q == 0
            if mode == 'prime':
                hit = hit and q == forcing and delta % (q * q) == 0
            if hit:
                hits.append({'forcing': forcing, 'q': q, 'word': word, 'values': xs})
    output = Path(__file__).resolve().parent / 'output'
    output.mkdir(exist_ok=True)
    result = {
        'mode': mode,
        'start_upper_exclusive': starts,
        'bits_upper_exclusive': 160,
        'steps_per_forcing': 500000,
        'detected_nonintegral_cycles_with_duplicates': count,
        'hits': hits,
    }
    (output / f'masking_{mode}.json').write_text(json.dumps(result, indent=2) + '\n')
    print(
        f'{count} detected nonintegral cycles, {len(hits)} hits; no completeness claim'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
