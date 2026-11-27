"""Exact primitive BM counterexample and finite native band replay.

Run from the repository root with uv run --no-sync python <this file>.
Checks the specified rational BM algorithm, 119-sign minimum-order witness,
two explicit replacement rows, six full finite native paths and 700 prefix
band inequalities. Uses exact integers, Fraction and python-flint ranks;
expected runtime a few seconds, single-threaded, modest memory. No quick
mode. Finite fixtures give no cofinal height estimate or infinite source.
"""

from fractions import Fraction as F
import json
from math import gcd, lcm
from pathlib import Path

from flint import fmpz_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
P, Q, R = 243, 128, 115
LAM = F(P, Q)
BAD_NORM = 3239347386781075149195592111205180510471763554875990940


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def bm_prefixes(signs):
    """Yield n, L and primitive forward W for the stated rational recursion."""
    c, backup, order, shift, previous_discrepancy = [F(1)], [F(1)], 0, 1, F(1)
    for index, sign in enumerate(signs):
        d = F(sign) + sum(c[i] * signs[index - i] for i in range(1, order + 1))
        if d:
            old = c[:]
            factor = d / previous_discrepancy
            c += [F(0)] * max(0, len(backup) + shift - len(c))
            for j, value in enumerate(backup):
                c[j + shift] -= factor * value
            if 2 * order <= index:
                order = index + 1 - order
                backup, previous_discrepancy, shift = old, d, 1
            else:
                shift += 1
        else:
            shift += 1
        coeffs = (c + [F(0)] * (order + 1 - len(c)))[:order + 1][::-1]
        denominator = lcm(*(z.denominator for z in coeffs))
        row = [int(z * denominator) for z in coeffs]
        content = gcd(*row)
        need(content > 0, 'nonzero primitive recurrence')
        yield index + 1, order, [z // content for z in row]


def native_path(signs):
    length = len(signs)
    modulus = Q**length
    offset = sum(((17 - h) // 2) * P**(length - 1 - j) * Q**j
                 for j, h in enumerate(signs))
    source = offset * pow(P, -length, modulus) % modulus
    if source == 0:
        source += modulus
    endpoints = [230 * source - 17]
    for sign in signs:
        need(sign in (-1, 1), 'binary sign alphabet')
        numerator = P * endpoints[-1] + R * sign
        need(numerator % Q == 0, 'literal native integer transition')
        endpoints.append(numerator // Q)
    need(all(b > 1 and b % 230 == 213 for b in endpoints),
         'every positive ordinary endpoint in the native chart')
    return source, endpoints


def check_band(signs, endpoints):
    counts = dict(rows=0, lower=0, upper=0, zero=0)
    bad = None
    for n, degree, row in bm_prefixes(signs[:128]):
        contact = n - degree
        if contact <= 0:
            continue
        need(len(row) == degree + 1 and row[-1] != 0 and gcd(*row) == 1,
             'actual degree and complete primitive content')
        need(all(sum(row[i] * signs[s + i] for i in range(degree + 1)) == 0
                 for s in range(contact)), 'every forward contact window')
        height = sum(map(abs, row))
        value = sum(row[i] * endpoints[i] for i in range(degree + 1))
        need(value % (2 * Q**contact) == 0, 'full even contact conductor')
        evaluation = sum(F(row[i]) * LAM**i for i in range(degree + 1))
        center = endpoints[n] / LAM**n
        error_bound = LAM**(-contact) * sum(
            abs(row[i]) * (1 - LAM**(-(degree - i))) for i in range(degree + 1))
        need(abs(value - center * evaluation) <= error_bound, 'finite terminal-tail bound')
        need(endpoints[0] - 1 + LAM**(-n) <= center <= endpoints[0] + 1 - LAM**(-n),
             'finite positive center bounds')
        lower = (endpoints[0] - 1) * abs(evaluation) > height / LAM**contact
        upper = ((endpoints[0] + 1) * abs(evaluation) + height / LAM**contact
                 < Q**contact)
        need(not (lower and upper), 'no contradictory band on an actual finite path')
        counts['rows'] += 1
        counts['lower'] += int(lower)
        counts['upper'] += int(upper)
        counts['zero'] += int(value == 0)
        if n == 119:
            bad = dict(n=n, L=degree, K=contact, norm=height, w=row)
    return counts, bad


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    fixtures = json.loads((HERE / 'assets/native_words.json').read_text())
    witness = json.loads((HERE / 'assets/counterexample.json').read_text())
    need([(r['K'], r['family'], len(r['h'])) for r in fixtures] == [
        (k, label, 3 * k + 1) for k in (32, 64, 128)
        for label in ('binary_random', 'binary_toy')], 'entire six-word fixture domain')
    total = 0
    selected = None
    for fixture in fixtures:
        source, endpoints = native_path(fixture['h'])
        counts, bad = check_band(fixture['h'], endpoints)
        expected = min(128, len(fixture['h'])) - 1
        need(counts == dict(rows=expected, lower=expected, upper=0, zero=0),
             'complete finite prefix coverage and exact band outcomes')
        total += expected
        if fixture['K'] == 64 and fixture['family'] == 'binary_toy':
            selected = bad
            need(str(source) == witness['native_source_t0'], 'unchanged native witness source')
            need(fixture['h'][:119] == witness['signs'], 'counterexample belongs to full native word')
    check.check('six full native paths and 700 exact finite-tail rows', total == 700)
    need(selected == witness['bm'], 'full primitive BM coefficients recomputed')
    need((selected['n'], selected['L'], selected['K'], selected['norm']) ==
         (119, 60, 59, BAD_NORM), 'precise failed-bound parameters')
    check.check('claimed BM height inequality is false', BAD_NORM**2 > 61**61)

    signs, state = [], 1
    for _ in range(119):
        bit = state % 2
        signs.append(2 * bit - 1)
        state = (3 * state + bit) // 2
    need(signs == witness['signs'], 'explicit sign generator')
    smaller = fmpz_mat([[signs[s + i] for i in range(60)] for s in range(60)])
    check.check('no smaller forward recurrence', int(smaller.rank()) == 60)
    need(witness['rank_for_order_59'] == 60, 'retained minimum-order certificate')
    repairs = witness['repair']
    need(len(repairs) == 2, 'two explicit replacement rows')
    for row, norm in zip(repairs, (509310636989818, 909400966472774), strict=True):
        w = row['w']
        need(len(w) == 61 and w[-1] != 0 and row['degree'] == 60,
             'replacement actual degree')
        need(gcd(*w) == 1 and sum(map(abs, w)) == row['norm'] == norm,
             'replacement full primitive height')
        need(all(sum(w[i] * signs[s + i] for i in range(61)) == 0 for s in range(59)),
             'replacement all contact windows')
    check.check('two independent smaller degree-60 rows',
                int(fmpz_mat([r['w'] for r in repairs]).rank()) == 2)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
