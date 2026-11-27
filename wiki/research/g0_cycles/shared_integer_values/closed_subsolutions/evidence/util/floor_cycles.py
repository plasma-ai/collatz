"""Exact first tests of valuation-constrained closed subsolutions."""
from .common import ASSETS, OUTPUT, require
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
HERE = Path(__file__).resolve().parent

def source(e, a=3, c=1):
    q, n = (1, 0)
    for v in e:
        n = a * n + c * q
        q <<= v
    d = q - a ** len(e)
    nums = []
    for v in e:
        nums.append(n)
        require((a * n + c * d) % (1 << v) == 0, 'failed exact check: (a * n + c * d) % (1 << v) == 0')
        n = a * n + c * d >> v
    require(n == nums[0], 'failed exact check: n == nums[0]')
    return (d, nums)

def floors(e, a=3, c=1, mode='ordinary', cutoff=0):
    d, nums = source(e, a, c)
    require(d > 0 and min(nums) > 0, 'failed exact check: d > 0 and min(nums) > 0')
    mods = [1 if mode == 'ordinary' else 2 if mode == 'odd' else 2 << v for v in e]
    residues = [0 if mode == 'ordinary' else 1 if mode == 'odd' else ((1 << v) - c) * pow(a, -1, 2 << v) % (2 << v) for v in e]

    def project(i, t):
        return t - (t - residues[i]) % mods[i]
    z = [project(i, n // d) for i, n in enumerate(nums)]
    if min(z) < cutoff:
        return (None, 0)
    sweeps = 0
    while True:
        changed = False
        sweeps += 1
        require(sweeps < 1000000, 'failed exact check: sweeps < 1000000')
        for i, v in enumerate(e):
            j = (i + 1) % len(e)
            upper = project(j, a * z[i] + c >> v)
            if upper < z[j]:
                z[j] = upper
                changed = True
                if upper < cutoff:
                    return (None, sweeps)
        if not changed:
            break
    losses = [a * z[i] + c - (z[(i + 1) % len(e)] << v) for i, v in enumerate(e)]
    require(min(losses) >= 0, 'failed exact check: min(losses) >= 0')
    if mode == 'ordinary':
        require(all((r < 1 << v for r, v in zip(losses, e))), 'failed exact check: all((r < 1 << v for r, v in zip(losses, e)))')
    if mode == 'valuation':
        require(all(((a * z[i] + c) % (2 << v) == 1 << v for i, v in enumerate(e))), 'failed exact check: all(((a * z[i] + c) % (2 << v) == 1 << v for i, v in enumerate(e)))')
        require(all((r % (2 << v) == 0 for r, v in zip(losses, e))), 'failed exact check: all((r % (2 << v) == 0 for r, v in zip(losses, e)))')
    weighted = 0
    power = 1
    for r, v in zip(losses, e):
        weighted = a * weighted + r * power
        power <<= v
    require(nums[0] - d * z[0] == weighted, 'failed exact check: nums[0] - d * z[0] == weighted')
    return (dict(z=z, losses=losses, deficit=weighted, gap=min((n // d for n in nums))), sweeps)

def primitive(e):
    return all((e != e[j:] + e[:j] for j in range(1, len(e)) if len(e) % j == 0))

def cycle(seed, a, c):
    seen = {}
    vals, word = ([], [])
    n = seed
    while n not in seen:
        require(n > 0 and n % 2, 'failed exact check: n > 0 and n % 2')
        seen[n] = len(vals)
        vals.append(n)
        m = a * n + c
        v = (m & -m).bit_length() - 1
        require(v >= 1, 'failed exact check: v >= 1')
        word.append(v)
        n = m >> v
        require(len(vals) < 2000, 'failed exact check: len(vals) < 2000')
    start = seen[n]
    return (vals[start:], word[start:])

def main(quick=False):
    counts = Counter()
    ordinary_counts = Counter()
    odd_nonintegral = 0
    witnesses = []
    for k in (() if quick else range(1, 12)):
        base = (3 ** k).bit_length()
        for total in (base, base + 1):
            for cuts in combinations(range(1, total), k - 1):
                b = (0,) + cuts + (total,)
                e = [b[i + 1] - b[i] for i in range(k)]
                if not primitive(e):
                    continue
                ans, steps = floors(e, mode='valuation', cutoff=3)
                counts['words'] += 1
                counts['positive_valuation_subsolution'] += ans is not None
                if ans and len(witnesses) < 5:
                    witnesses.append(dict(e=e, **ans))
                ordinary, _ = floors(e)
                d, nums = source(e)
                integral = nums[0] % d == 0
                ordinary_counts['integral' if integral else
                                'nonintegral_nonzero' if any(ordinary['z']) else
                                'nonintegral_zero'] += 1
                odd, _ = floors(e, mode='odd', cutoff=1)
                odd_nonintegral += not integral and odd is not None
    if not quick:
        require(counts == {'words': 93474, 'positive_valuation_subsolution': 0},
                'the complete stated primitive-word scan')
        require(ordinary_counts == {'integral':1, 'nonintegral_nonzero':29420,
                                    'nonintegral_zero':64053} and odd_nonintegral == 1535,
                'the ordinary and odd finite scans on the same 93474 words')
    controls = []
    for a, c, seeds in [(3, -1, [5, 17]), (5, 1, [13, 17]), (3, 5, [187]), (3, 59, [217])]:
        for seed in seeds:
            vals, e = cycle(seed, a, c)
            d, nums = source(e, a, c)
            require(nums == [d * x for x in vals], 'failed exact check: nums == [d * x for x in vals]')
            if d > 0:
                ans, _ = floors(e, a, c, mode='valuation', cutoff=1)
                require(ans['z'] == vals and (not any(ans['losses'])), "failed exact check: ans['z'] == vals and (not any(ans['losses']))")
            else:
                require(c < 0 and all((a * vals[i] - (vals[(i + 1) % len(vals)] << v) == -c for i, v in enumerate(e))), 'failed exact check: c < 0 and all((a * vals[i] - (vals[(i + 1) % len(vals)] << v) == -c for i, v in enumerate(e)))')
            controls.append(dict(a=a, c=c, seed=seed, e=e, values=vals, D=d))
    result = dict(counts=counts, ordinary_counts=ordinary_counts,
                  odd_nonintegral=odd_nonintegral, witnesses=witnesses, controls=controls)
    (OUTPUT / 'attack_floor.json').write_text(json.dumps(result, indent=2) + '\n')
    print('VALUATION SCAN', dict(counts), 'PHYSICAL CONTROLS', len(controls), flush=True)
    if not quick:
        print('ORDINARY SCAN', dict(ordinary_counts), 'ODD NONINTEGRAL', odd_nonintegral, flush=True)
if __name__ == '__main__':
    main()
