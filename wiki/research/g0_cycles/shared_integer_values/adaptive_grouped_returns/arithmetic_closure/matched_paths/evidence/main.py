"""Exact evidence for matched path images, run zeros and closure-height coverage.

Reconstructs six complete literal rational sources, exhausts all 86736
opposite-pair rectangles of the L8708 counterexample, checks all 33153 path
sections of the 39-return calibration, and replays the 1453-height cover.
Also checks ordinary finite cylinders, complete two-sided minima at depths
one through four, and eleven native coefficient controls. All comparisons
use integers or Fraction; gmpy2 accelerates large integer arithmetic.
No stochastic discovery, cached conclusions, or infinite supplier is used.

From the repository root:
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/main.py
Dependencies: standard library, gmpy2, tools.Checker. Expected runtime below
two minutes on the development host. Full check only; writes no files.
These author checks do not constitute independent mathematical review.
"""

from collections import Counter
from fractions import Fraction as F
import json
from math import gcd, prod
from pathlib import Path

from tools import Checker, evidence_parser
from util.sources import Table, physical, domain
from util.images import rectangle, section
from util.controls import lattice_enumeration, native
from util.returns import first_tests, exhaustive_two_sided, forward, backward


CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


def checked_source(word, size, padding_sum, minimum_floor):
    row = physical(word)
    require(domain(row), 'complete distinct positive source in the exact missing-43 branch')
    require((len(word), sum(word)) == (size, padding_sum), 'source return counts')
    require(minimum_floor*row['q'] < min(row['nums']) < (minimum_floor+1)*row['q'],
            'full physical minimum enclosure')
    return Table(row)


def coprime_counterexample(table):
    counts = Counter()
    for i in range(table.k):
        for j in range(i+1, table.k):
            result = rectangle(table, i, j)
            require(not result['inconsistent'], 'necessary endpoint lattice exists')
            require(gcd(int(table.q), prod(result['contents'])) == 1,
                    'all four contents prime to the same source denominator')
            counts['rectangles'] += 1
            if result['numerator'] == 0:
                require(result['image']['form'] == ('0', '0', '0'),
                        'every actual zero is an endpoint-plane identity')
                counts['zero'] += 1
    require(counts == {'rectangles': 86736, 'zero': 58115}, 'exhaustive rational supplier counterexample')
    print('L8708: all 86736 rectangles; 58115 exact zeros are plane identities.', flush=True)


def height_cover(table):
    shift = min(range(table.m), key=lambda i: table.ns[i])
    require(shift == 806, 'unique least phase of retained source')
    table.rotate(shift)
    bound = F(table.k*2**table.row['e'], 3*int(table.row['d']))
    require(2909 < bound < 2910, 'exact full-closure height bound')
    result = section(table, 0, 12)
    require(result['kind'] == 'line' and result['old']['contents'] == (5, 1, 1, 1),
            'height-cover path contents')
    require(result['base'] == ('554447', '4496107') and
            result['direction'] == ('1572864', '12754584') and
            result['image'] == ('-3153328', '-8945376'), 'exact height-cover lattice and image')
    power, two, constant = table.path(0, 12)
    require((power, two, constant) == (531441, 65536, 1000225), 'literal connecting path')
    gap, residue = int(result['gap']), int(result['residue'])
    checked = 0
    for minimum in range(5, 2910, 2):
        y = F(int(power)*minimum+int(constant), int(two))
        ax, bx = table.match[0]
        ay, by = table.match[12]
        endpoints = (F(minimum), y, ax*minimum+bx, ay*y+by)
        h = sum((endpoints[(r+1) % 4]-endpoints[r])/result['old']['contents'][r]
                for r in range(4))
        require(abs(h) < gap and (h != 0 or residue != 0), 'direct strict cover of every permitted odd height')
        checked += 1
    require(checked == 1453, 'complete height interval coverage')
    modulus = 2*int(two)
    ordinary_residue = ((int(two)-int(constant))*pow(int(power), -1, modulus)) % modulus
    require((ordinary_residue, modulus) == (30159, 131072) and ordinary_residue > bound,
            'ordinary prefix arithmetic also excludes this finite word')
    clear = section(table, 0, 12, forcing=int(table.q), cleared=True)
    require(not clear['strict'] and table.ns[0] < int(table.q)*bound,
            'correct full forcing and height bound preserve the integer clearing')
    print('Closure-height consumer: all 1453 allowed odd heights covered.', flush=True)


def check_run(table, i, length):
    result = rectangle(table, i, i+length)
    g = 3**length-2**length
    b = 3**length-2**(length+1)
    c = 3**length-2**(length-1)
    require(table.es[i:i+length] == [1]*length and
            table.match[i] == table.match[i+length] == (F(2), F(1)), 'actual forward matched one-run')
    require(result['contents'][0] == result['contents'][2] == g, 'two direct contents')
    u, v = result['contents'][1], result['contents'][3]
    require(gcd(u, v) == 1, 'actual cross contents are coprime')
    x = F(int(table.ns[i]), int(table.q))
    predicted = (x+1)/2**length*(3-F(b, u)-F(2*c, v))
    require(predicted == F(int(result['numerator']), int(table.q)), 'exact run expression')
    require((predicted == 0) == ((u, v) == (b, c)), 'run-zero classification')
    if predicted == 0:
        require(table.row['d'] % (b*c) == 0, 'closure divisor forced by a run zero')
    return predicted


def run_calibrations(words):
    table = checked_source(words['run_zero_105'], 105, 294, 39)
    require(check_run(table, 0, 2) == 0, 'closed run-two zero')
    result = section(table, 0, 2)
    require(result['image'] == ('0', '0') and result['old']['image']['modulus'] == 36,
            'nonconstant plane image becomes the zero path identity')
    section(table, 0, 2, forcing=int(table.q), cleared=True)
    table = checked_source(words['run_zeros_39'], 39, 102, 5)
    require(check_run(table, 0, 3) == 0, 'closed run-three zero')
    counts = Counter()
    for i in range(table.k):
        for j in range(i+1, table.k):
            result = section(table, i, j)
            counts[result['kind']] += 1
            if result['kind'] != 'line':
                continue
            if result['old']['modulus'] == 0:
                counts['plane_identity'] += 1
            elif result['image'] == ('0', '0'):
                counts['extra_path_identity'] += 1
            elif result['strict']:
                counts['strict_nonempty'] += 1
            else:
                counts['remaining_nonzero'] += 1
    require(counts == {'line': 31032, 'empty_path': 2121, 'plane_identity': 21869,
                       'extra_path_identity': 87, 'strict_nonempty': 9008,
                       'remaining_nonzero': 68}, 'all 33153 path sections on the run-zero source')
    total = start = 0
    for a in table.row['w']:
        for i in range(start, start+a):
            for j in range(i+2, start+a+1):
                result = section(table, i, j)
                require(result['image'] == ('0', '0') and result['old']['modulus'] > 0,
                        'every eligible subrun mask is a nonconstant plane zero on its path')
                section(table, i, j, forcing=int(table.q), cleared=True)
                total += 1
        start += a+4
    require(total == 87, 'all run subintervals in both matching directions')
    section(table, 0, 3, forcing=int(table.q), cleared=True)
    compact = []
    for group in range(135):
        compact += [3]*(6 if group in (45, 88, 95) else 5)+[2]
    require(compact == words['run_zero_813'], 'compact high-minimum source construction')
    table = checked_source(compact, 813, 2304, 490)
    require(8353*table.q < max(table.ns) < 8354*table.q, 'full high-source maximum enclosure')
    require(check_run(table, 0, 2) == 0, 'run zero above stronger ordinary necessary minimum bounds')
    section(table, 0, 2, forcing=int(table.q), cleared=True)
    start = nonzero = 0
    for block, a in enumerate(table.row['w']):
        if block % 2 == 0:
            for length in range(2, a+1):
                nonzero += check_run(table, start, length) != 0
        start += a+4
    require(nonzero == 35, 'high-minimum example is not an all-run-mask counterexample')
    print('Run zeros: complete 39-return coverage and 105/813-return calibrations.', flush=True)


def resonance_calibrations(words):
    table = checked_source(words['resonance_179'], 179, 508, 1158)
    result = section(table, 294, 834)
    require(result['kind'] == 'empty_path' and result['old']['contents'] == (1, 17, 1, 1),
            'literal path resonance produces an empty integer lattice')
    power, two, constant = table.path(294, 834)
    alpha, beta = table.match[294]
    coefficient = alpha*int(two)-int(power)
    rhs = int(constant)-beta*int(two)
    require(coefficient.denominator == rhs.denominator == 1 and
            coefficient.numerator % 17 == 0 and rhs.numerator % 17 == 5,
            'displayed zero equals five modulo seventeen obstruction')
    section(table, 294, 834, forcing=int(table.q), cleared=True)
    result = rectangle(table, 711, 731)
    require(result['strict'] and result['modulus'] == 4365012852, 'matched homogeneous strict witness')
    section(table, 711, 731, forcing=int(table.q), cleared=True)
    table = checked_source(words['sparse_certificates_179'], 179, 508, 1024)
    require(rectangle(table, 217, 235)['strict'], 'second adversarial source retains a strict witness')
    section(table, 217, 235, forcing=int(table.q), cleared=True)


def ordinary_returns():
    tests = first_tests()
    require(tests['prefixes'] == 105 and len(tests['two_sided_prescribed']) == 18,
            'finite cylinder and two-sided physical first tests')
    for depth, upper in [(5, 50764710749572179718886684111),
                         (6, 7299494521210975525131529314399695)]:
        require(min(row['least_prescribed_start'] for row in tests['two_sided_prescribed']
                    if row['depth'] == depth) == upper,
                'qualifying upper bound only at the two unresolved depths')
    minima = [60249551, 352913453951, 1581039426497855, 4595536053813903359]
    expected = [((3,), (0,)), ((6, 1), (0, 0)), ((5, 4, 0), (0, 0, 0)),
                ((17, 6, 0, 0), (0, 5, 2, 0))]
    for depth, (bound, words) in enumerate(zip(minima, expected), 1):
        result = exhaustive_two_sided(depth, bound, seconds=None)
        require(result['complete'] and result['minimum'] == bound and result['words'] == words,
                'complete bounded two-sided minimum with no padding cutoff')
    first = None
    for n in range(131, minima[0]+1, 486):
        if (n+1) % 16:
            continue
        future, past = forward(n), backward(n)
        if future is not None and past is not None and future[0] >= n and past[0] >= n:
            first = n
            break
    require(first == minima[0], 'independent direct depth-one minimum')
    print('Finite ordinary cylinders and all four two-sided minima checked.', flush=True)


def controls():
    require(lattice_enumeration() == 61096, 'complete direct residue comparison for 200 small lattices')
    for a, c, n in [(3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17),
                    (3, 5, 19), (3, 5, 23), (3, 5, 187), (3, 59, 133),
                    (3, 59, 217), (3, 47, 65), (3, 1, 1)]:
        row = native(n, a, c)
        k, e = len(row['values']), sum(row['exponents'])
        delta = 2**e-a**k
        if c > 0:
            require(delta > 0 and min(row['values']) < F(k*2**e*c, a*delta),
                    'native positive-forcing product bound')
        else:
            require(delta < 0, 'signed control outside positive-forcing height hypothesis')
    print('All eleven native controls and direct lattice enumeration pass.', flush=True)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    words = json.loads((Path(__file__).resolve().parent/'assets/words.json').read_text())
    table = checked_source(words['coprime_contents_61'], 61, 173, 160)
    coprime_counterexample(table)
    height_cover(table)
    run_calibrations(words)
    resonance_calibrations(words)
    ordinary_returns()
    controls()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
