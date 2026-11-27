"""Exact evidence for balanced stabilization and literal cyclic returns.

Checks two complete legal return schedules, all prime-power and physical
scaling identities, strict and failed norm witnesses, six bounded stabilized
orbits, complete surplus-nineteen orbits, canonical zero classes, and every
reduced-denominator-five cycle in two specified finite height windows.
Integer/Fraction arithmetic, python-flint and SymPy are repository dependencies.
Run: uv run --no-sync python
wiki/research/g0_cycles/shared_integer_values/balanced_returns/evidence/main.py
Expected runtime: under a minute. No files are written; no quick mode is needed.
Finite certificates do not prove the uniform suppliers or an independent tier.
"""

import json
from fractions import Fraction
from math import gcd
from pathlib import Path

import sympy as sp
from util.algebra import (
    balanced,
    core,
    forced_source,
    norm,
    normalize,
    prefixes,
    primitive,
    require,
    source,
    stabilize,
    valuation,
)
from util.returns import candidates

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
ASSETS = json.loads((HERE / 'assets' / 'witnesses.json').read_text())
PREVIOUS = json.loads((HERE.parents[1] / 'cyclic_norms' / 'evidence'
                       / 'assets' / 'witnesses.json').read_text())
X = sp.Symbol('X')


def polynomial(word, forcing=None):
    if forcing is None:
        forcing = [1] * len(word)
    return sum(f * 2**s * X**(len(word) - 1 - i)
               for i, (f, s) in enumerate(zip(forcing, prefixes(word))))


def literal_returns():
    for row in ASSETS['literal_returns']:
        word, target, eps = row['word'], row['target'], row['eps']
        u, moves = row['odometer'], row['moves']
        d, n, values = source(word)
        dd, nn, returned = source(target)
        require(primitive(word) and primitive(target), 'primitive return words')
        require(d == dd and min(values) >= 3 and min(returned) >= 3,
                'minimum-three domain and same counts')
        require(max(returned) < max(values), 'strict source maximum descent')
        require([str(min(values)), str(max(values)), str(min(returned)),
                 str(max(returned))] == row['ranges'], 'exact source ranges')
        require(eps == balanced(len(word), sum(word)), 'balanced matching')
        q = [a - b for a, b in zip(prefixes(word), prefixes(eps))][:-1]
        require(min(q) == 0 and min(u) > 0, 'normalization and global support')
        f = [2**a for a in q]
        old = [a * b for a, b in zip(f, values)]
        ff = [f[i] + 3*u[i] - 2**eps[i]*u[(i + 1) % len(eps)]
              for i in range(len(eps))]
        require(ff == row['forcing'], 'simultaneous forcing identity')
        require([a - b for a, b in zip(old, u)]
                == [a * b for a, b in zip(ff, returned)], 'same-source quotient')
        running, counts = f[:], [0] * len(f)
        for j, amount in moves:
            prev = (j - 1) % len(f)
            require(amount > 0 and running[prev] >= 2**eps[prev]*amount,
                    'legal retained firing')
            running[prev] -= 2**eps[prev]*amount
            running[j] += 3*amount
            counts[j] += amount
        require(counts == u and running == ff, 'complete legal schedule')
        require(ff[0]*nn == n - d*u[0], 'full numerator identity')
        require(gcd(d, n) == gcd(dd, nn) == row['g'], 'full closure divisor')
        first = X**len(word) - 2**sum(word)
        before = core(sp.resultant(first, polynomial(word), X))
        after = core(sp.resultant(first, polynomial(target), X))
        require([before, after] == row['neutral_cores'], 'independent resultants')
        require(before == core(norm([1]*len(word), word))
                and after == core(norm([1]*len(target), target)), 'library agreement')
        for ww in (word, target):
            cyclic_gcd = 0
            for j in range(len(ww)):
                phase = ww[j:] + ww[:j]
                cyclic_gcd = gcd(cyclic_gcd, core(norm([1]*len(phase), phase, added=True)))
            require(cyclic_gcd == row['g'], 'complete cyclic added-norm gcd of return pair')
        c = d // gcd(d, n)
        _, cn, physical = source(word, forcing=c)
        _, cnn, physical_target = source(target, forcing=c)
        require(all(v.denominator == 1 for v in physical + physical_target),
                'physical clearing preserves ordinary integers')
        require(gcd(d, cn) == gcd(d, cnn) == d, 'physical prime powers')
        physical_norm = core(norm([c]*len(target), target))
        require(physical_norm == after*c**len(target) and physical_norm % d == 0,
                'physical norm survives')
        if row['name'] == 'strict eight-state return':
            require(0 < after < d <= before, 'new strict certificate')
        else:
            require(after > before, 'height descent need not decrease norm')


def orbit(word, cap, forcing=1):
    word, eps, initial = normalize(word)
    initial = [forcing*v for v in initial]
    d, n, _ = forced_source(initial, eps)
    common = core(norm(initial, eps, added=True))
    require(common > 0, 'nonzero anchor')
    original_g = gcd(d, n)
    current, seen, norms = initial, {}, []
    for step in range(cap + 1):
        stable, odometer = stabilize(current, eps)
        old_values = forced_source(current, eps)[2]
        _, new_n, new_values = forced_source(stable, eps)
        require(new_values == [a-b for a, b in zip(old_values, odometer)],
                'integer odometer quotient identity')
        require(gcd(d, new_n) == original_g, 'entire divisor under stabilization')
        key = tuple(stable)
        if key in seen:
            return common, seen[key], step-seen[key], norms
        if step == cap:
            return common, None, None, norms
        seen[key] = step
        value = core(norm(stable, eps))
        require(value % original_g == 0, 'true divisor divides neutral norm')
        common = gcd(common, value)
        norms.append(value)
        current = [2*v for v in stable]
    raise ArithmeticError('unreachable orbit exit')


def joint_and_zero_classes():
    expected = [(1, 23), (13, 166), (1015513, 4),
                (833521, None), (25, None), (1, None)]
    require(len(PREVIOUS['principal']) == 6, 'six principal domains')
    for row, (joint, period) in zip(PREVIOUS['principal'], expected):
        word = row['word']
        result, _, actual_period, norms = orbit(word, 200)
        require(result == joint and actual_period == period, 'bounded joint certificate')
        if period == 4:
            require(min(norms) == 279975918587 > row['D'], 'single-norm failure')
        _, eps, f = normalize(word)
        d = 2**sum(eps) - 3**len(eps)
        zero, _ = stabilize([d*(2**e-1) for e in eps], eps)
        require(all(v.denominator == 1 for v in forced_source(zero, eps)[2]),
                'zero class is integral')
        require(stabilize([2*v for v in zero], eps)[0] == zero, 'zero class fixed')
        require(stabilize([d*v for v in f], eps)[0] == zero,
                'fixture clearing reaches canonical zero state')
        require(core(norm(zero, eps)) % d == 0, 'zero class norm cannot exclude')
        if gcd(len(eps), sum(eps)) > 1:
            block = len(eps) // gcd(len(eps), sum(eps))
            require(zero == zero[block:] + zero[:block] and norm(zero, eps) == 0,
                    'repeated block forces neutral vanishing')


def bounded_cycles(cap):
    cycles, seeds = {}, 0
    for start in range(1, cap + 1, 2):
        if gcd(start, 5) != 1:
            continue
        seeds += 1
        current, values, word = start, [], []
        for _ in range(17):
            if current > cap or current in values:
                break
            values.append(current)
            numerator = 3*current + 5
            exponent = valuation(numerator, 2)
            require(exponent >= 1, 'positive unique exponent')
            current = numerator // 2**exponent
            word.append(exponent)
        else:
            if current == start and sum(word) == 27:
                cut = values.index(min(values))
                key = tuple(values[cut:] + values[:cut])
                ww = word[cut:] + word[:cut]
                require(source(ww)[2] == [Fraction(a, 5) for a in key],
                        'unit source of complete height enumeration')
                cycles[key] = ww
    return seeds, cycles


def complete_height_windows():
    count, cycles = bounded_cycles(3397)
    require(count == 1359 and len(cycles) == 2, 'complete upper height domain')
    require(sorted((min(v), max(v)) for v in cycles) == [(187, 2773), (347, 3397)],
            'exact two cycle ranges')
    count, cycles = bounded_cycles(2772)
    require(count == 1109 and not cycles, 'complete strict lower window')


def complete_return_windows():
    expected = [(1, 0, 1), (1, 0, 0), (1, 0, 0),
                (1, 0, 0), (1, 0, 0), (2, 3, 3), (1, 0, 0)]
    rows = [r['word'] for r in PREVIOUS['principal']] + [PREVIOUS['surplus_word']]
    for word, counts in zip(rows, expected):
        _, eps, f = normalize(word)
        d, n, bound = forced_source(f, eps)
        for divisor, count in enumerate(counts, 1):
            returns = candidates(bound, eps, divisor)
            require(len(returns) == count, 'complete componentwise return interval')
            for target, _ in returns:
                dd, nn, _ = source(target)
                require(dd == d and gcd(d, nn) == gcd(d, n),
                        'division repair retains every true prime power')
        if word == PREVIOUS['principal'][-1]['word']:
            changed = [ww for ww, xx in candidates(bound, eps) if xx != bound]
            require(len(changed) == 1
                    and max(source(changed[0])[2]) == Fraction(602378348059, 2978678759),
                    'exact alias return maximum')


def exact_failures_and_addition():
    word = [2, 2, 1, 2, 1, 6] + [1]*7
    d, _, values = source(word)
    require(d == 502829 and values[0] == max(values) and min(values) > 3,
            'maximal phase counterexample domain')
    require(prefixes(word)[5] - (21*5+12)//13 == -1, 'maximal phase negative height')
    word = balanced(17, 27)
    for j in (2, 9, 15):
        word[j], word[j+1] = word[j+1], word[j]
    d, _, values = source(word)
    require(min(values) == Fraction(475044587, 5077565), 'three-swap domain')
    require(core(norm([1]*17, word)) == 8885731 > d, 'three-swap size failure')
    word, eps, f = [3, 1, 1, 2, 1], [2, 2, 1, 2, 1], [1, 2, 1, 1, 1]
    d, _, values = source(word)
    require(min(values) == Fraction(251, 13) and core(norm([1]*5, word)) == 35 > d,
            'stable literal size failure')
    require(stabilize(f, eps)[0] == f, 'literal forcing is already stable')
    require(all(0 <= a+2**e-3 < 2**e for a, e in zip(f, eps)),
            'stable literal vector is not greatest in its coset')
    allowed = set()
    for e in (1, 2):
        for a in (-1, 1):
            for b in (-1, 1):
                value = (1-2**e*b+3*a)//2
                if value > 0 and value & (value-1) == 0:
                    allowed.add((e, a, b))
    require(allowed == {(1, 1, 1), (2, 1, -1), (2, -1, -1)},
            'nearest-halving exact boundary table')
    psi = sum(a*X**i for i, a in enumerate([1, 2, 2, 2, 2, 1, 2, 2]))
    t = sum(a*X**i for i, a in enumerate([6, 5, 5, 4, 4, 4, 3, 3]))
    r = sum(a*X**i for i, a in enumerate([3, 1, 1, 2, 2, 1, 1, 1]))
    require(sp.rem(psi - (X**13-3)*t-r, X**8-2, X) == 0, 'additive coset identity')
    require(int(sp.resultant(X**8-2, psi, X)) == -1631
            and int(sp.resultant(X**8-2, r, X)) == 263, 'strict additive norm repair')
    word = [3, 2, 1, 2, 2, 1, 1, 1]
    heights = [8*s-13*i for i, s in enumerate(prefixes(word)[:-1])]
    require(sp.rem(sum(X**h for h in heights)-psi, X**8-2, X) == 0
            and min(source(word)[2]) == Fraction(12881, 1631), 'additive witness source')


def surplus_and_controls():
    word = PREVIOUS['surplus_word']
    d, n, values = source(word)
    require((d, n, min(values)) == (7427673125, 8497258055, Fraction(143, 125)),
            'surplus exact domain')
    common, norms = 0, []
    derivatives = []
    for i in range(len(word)):
        ww = word[i:] + word[:i]
        value = core(norm([1]*len(ww), ww, added=True))
        common = gcd(common, value)
        norms.append(valuation(value, 5))
        derivatives.append(int(sp.diff(polynomial(ww), X).subs(X, 3)))
    require(norms == [2, 4, 2, 2, 6, 3, 5, 6, 2, 6, 2, 4, 5, 4, 4, 2, 2, 9, 5],
            'all surplus prime-power valuations')
    require(common == 297106925 and gcd(d, n) == 59421385,
            'surplus is distinct from true divisor')
    require(derivatives[0] % 5 == 3, 'simple derivative does not remove surplus')
    for c in (1, 125):
        for i, e in enumerate(word):
            phase_n = source(word[i:] + word[:i], forcing=c)[1]
            require(2**e*c*derivatives[(i+1) % len(word)]
                    == phase_n+3*c*derivatives[i]-c*len(word)*3**(len(word)-1),
                    'full literal derivative forcing')
        result, preperiod, period, _ = orbit(word, 110, forcing=c)
        require((result, preperiod, period)
                == ((59421385, 0, 100) if c == 1 else (d, 0, 1)),
                'complete surplus joint repair with physical scale')
    for row in PREVIOUS['controls']:
        denominator, numerator, values = source(row['word'], row['m'], row['c'])
        require(values == list(map(Fraction, row['values']))
                and all(v > 0 and v.denominator == 1 for v in values),
                'signed, multiplier-five and offset controls remain integral')
        require(numerator % denominator == 0, 'physical closed source identity')
    require(source([1, 1, 1, 4], forcing=47)[2] == list(map(Fraction, [65, 121, 205, 331])),
            'offset-47 control retains its literal forcing')
    current, word = 27, []
    for _ in range(17):
        n = 3*current+1
        e = valuation(n, 2)
        current = n // 2**e
        word.append(e)
    denominator, numerator, _ = source(word)
    require(current == 445 and numerator != 27*denominator, 'transient is not closed')
    packet = [2, 1, 1, 2, 1, 1, 2, 3]
    denominator, numerator, _ = source(packet)
    require(numerator == 13015 != 65*denominator, 'packet lacks endpoint at 65')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, run in [
        ('legal source returns, true divisors, resultants and physical scale', literal_returns),
        ('six stabilized certificates and canonical integer classes', joint_and_zero_classes),
        ('complete denominator-five height windows', complete_height_windows),
        ('complete componentwise return and division-repair intervals', complete_return_windows),
        ('exact normalization, size and halving failures; additive repair', exact_failures_and_addition),
        ('surplus prime powers, derivative forcing and literal controls', surplus_and_controls),
    ]:
        try:
            run()
            checker.check(name, True)
        except (ValueError, ArithmeticError, OSError) as error:
            checker.check(name, False, str(error))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
