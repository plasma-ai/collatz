"""Exact tests of a uniform integer-height bound for repeated contracting words."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)

def coefficients(aa, m=3, sign=1):
    r, A, C = (len(aa), 0, 0)
    for a in aa:
        C = m * C + sign * 2 ** A
        A += a
    D = 2 ** A - m ** r
    return (A, C, D)

def check(aa, repetitions, m=3):
    r = len(aa)
    A, C, D = coefficients(aa, m)
    require(D > 0, 'failed check at source line 23')
    require(C * (m - 2) <= 2 ** (A - r) * (m ** r - 2 ** r), 'failed check at source line 25')
    require(C < 2 ** (2 * A - r) and D < 2 ** A, 'failed check at source line 26')
    x = F(C, D)
    M = 2 ** (A * repetitions + 1)
    require(M > x.numerator, 'failed check at source line 29')
    residue = x.numerator * pow(x.denominator, -1, M) % M
    witnesses = []
    for n in (residue, residue + M):
        require(n > 0 and n % 2, 'failed check at source line 34')
        source = n
        lap_values = [n]
        for j, a in enumerate(aa * repetitions, start=1):
            t = m * n + 1
            require(t % 2 ** (a + 1) == 2 ** a, 'failed check at source line 39')
            n = t >> a
            if j % r == 0:
                lap_values.append(n)
        require(n == x + F(m ** (r * repetitions), 2 ** (A * repetitions)) * (source - x), 'failed check at source line 43')
        differences = [lap_values[j] - lap_values[j + 1] for j in range(repetitions)]
        require(differences[0] % 2 ** (A * (repetitions - 1) + 1) == 0, 'failed check at source line 45')
        require(all((2 ** A * differences[j + 1] == m ** r * differences[j] for j in range(repetitions - 1))), 'failed check at source line 46')
        if source == x:
            require(x.denominator == 1 and n == source, 'failed check at source line 49')
            kind = 'integral fixed point'
        else:
            require(x.denominator * source - x.numerator >= M, 'failed check at source line 52')
            require(source > 2 ** (A * (repetitions - 1) + 1), 'failed check at source line 53')
            kind = 'height forced'
        witnesses.append(dict(source=str(source), endpoint=str(n), kind=kind, first_lap_drop=str(differences[0])))
    return dict(m=m, word=aa, r=r, A=A, repetitions=repetitions, fixed_point=str(x), denominator=x.denominator, witnesses=witnesses)
counts = []
for r in range(1, 8):
    tested, integers, failures = (0, 0, 0)
    for aa in product(range(1, 5), repeat=r):
        A, C, D = coefficients(aa)
        if D <= 0:
            continue
        for J in (2, 3):
            row = check(aa, J)
            tested += 1
            integers += row['denominator'] == 1
    counts.append(dict(length=r, repeated_word_tests=tested, integral_fixed_point_tests=integers, failures=failures))
    print('length', r, 'tests', tested, 'integral fixed-point tests', integers, flush=True)
controls = []
for label, aa, m in (('terminal', (2,), 3), ('rational19_5', (1, 1, 3), 3), ('rational5_7', (1, 3), 3), ('plus5_13', (1, 1, 5), 5), ('plus5_17', (1, 3, 3), 5)):
    row = check(aa, 4, m)
    row['name'] = label
    controls.append(row)
    print(label, 'fixed point', row['fixed_point'], 'classifications', [v['kind'] for v in row['witnesses']], flush=True)
minus = []
for aa in ((1, 2), (1, 1, 1, 2, 1, 1, 4)):
    A, C, D = coefficients(aa, 3, -1)
    require(D < 0 and C < 0 and (F(C, D) > 0), 'failed check at source line 93')
    minus.append(dict(word=aa, A=A, D=D, fixed_point=str(F(C, D)), contracting_hypothesis=False))
(BASE / 'repetition.json').write_text(json.dumps(dict(exhaustive_small_words=counts, controls=controls, minus=minus), indent=2))
