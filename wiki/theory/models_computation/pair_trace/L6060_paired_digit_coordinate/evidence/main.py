"""Replay paired conjugacy, exact rectangular witnesses and unchanged source guards.

Run uv run --no-sync python -O evidence/main.py from the claim directory.
Both modes use the same finite certificates, normally below one second and 1 GiB.
The infinite conditional statement relies on the owning proof.
"""

from fractions import Fraction as F
from itertools import product
import json
from math import gcd
from pathlib import Path
from tools import Checker, evidence_parser

Z = F(128, 243)


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def ev(a, z=Z):
    out = F(0)
    for c in reversed(a):
        out = out * z + c
    return out


def affine(word, multiplier=3, intercept=1):
    a, b, d = 1, 0, 1
    for ch in word:
        if ch == '1':
            a, b = multiplier * a, multiplier * b + intercept * d
        d *= 2
    return a, b, d


def actual(n, word, multiplier=3, intercept=1):
    for ch in word:
        require(n % 2 == int(ch), 'actual whole parity word')
        n = (multiplier * n + intercept) // 2 if n % 2 else n // 2
    return n


def realization(word):
    a, b, d = affine(word)
    return -b * pow(a, -1, d) % d


def conjugacy():
    out = []
    for label, word, c, digit in [
        ('AB', '1101110', 287, 43),
        ('BA', '1110110', 251, 34),
    ]:
        require(affine(word) == (243, c, 128), 'pair affine row')
        require(c + 128 - 243 == 4 * digit, 'y=(x+1)/4 conjugacy')
        residue = -digit * pow(243, -1, 128) % 128
        x = 4 * residue - 1
        endpoint = actual(x, word)
        y1 = (243 * residue + digit) // 128
        require(
            endpoint == 4 * y1 - 1 and y1 == (243 * residue + 127) // 128,
            'minimal rounding and full original source',
        )
        out.append(
            dict(
                label=label,
                digit=digit,
                source_y=residue,
                source_x=x,
                endpoint_x=endpoint,
            )
        )
    squared = sorted({243 * a + 128 * b for a in (34, 43) for b in (34, 43)})
    require(squared == [12614, 13766, 14801, 15953], 'squared digits')
    require(
        max(squared) < 128**2 and 243**2 >= 2 * 128**2 - 1,
        'squared map is an AFS minimal extension',
    )
    two_pairs = []
    for letters in product(('AB', 'BA'), repeat=2):
        word = ''.join('1101110' if c == 'AB' else '1110110' for c in letters)
        # Include the next entrance's two odd symbols. No terminal guard lost.
        x = realization(word + '11')
        y = (x + 1) // 4
        a0, a1 = [43 if c == 'AB' else 34 for c in letters]
        y2 = (243**2 * y + 243 * a0 + 128 * a1) // 128**2
        require(actual(x, word) == 4 * y2 - 1, 'squared whole guard')
        require(y2 == (243**2 * y + 128**2 - 1) // 128**2, 'squared ceil')
        two_pairs.append(dict(letters=letters, x=x, y=y, terminal=4 * y2 - 1))
    return dict(one_pair=out, squared_digits=squared, two_pair=two_pairs)


def controls():
    # The original 27 guard remains whole; no unit-only replacement.
    x, word = 27, ''
    values = [x]
    for _ in range(59):
        word += str(x % 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
        values.append(x)
    require(
        [values[t] for t in (3, 4, 27, 59)] == [31, 47, 251, 23], '27 actual visits'
    )
    require(word.count('1') == 37 and min(values[:59]) >= 27, 'unchanged 27 prefix')
    require(2 * x - 1 == 3 * 15 and F(2**58, 3**36) > 1, 'nonunit donor full guard')
    require(actual(5, '110', 3, -1) == 5, 'minus-map cycle survives')
    require(affine('110', 3, -1) == (9, -5, 8), 'minus periodic intercept')
    require(
        affine('1101110', 5, 1) != (243, 287, 128), 'five-map fails same source row'
    )
    # Original 27 three-row vanishing, with the retained same-landing prices.
    cs, powers, counts, carries = (
        [-160, -28, 27],
        [15, 16, 18],
        [6, 7, 8],
        [925, 2903, 9221],
    )
    require(sum(c * 2**k for c, k in zip(cs, powers)) == 0, 'same-landing cancellation')
    aa = sum(c * 3**s for c, s in zip(cs, counts))
    bb = sum(c * b for c, b in zip(cs, carries))
    require(
        (aa, bb) == (-729, 19683) and aa * 27 + bb == 0,
        'three-row actual counterexample',
    )
    return dict(
        join_27=dict(
            time=59, original_odds=37, donor=15, endpoint=23, gamma=str(F(2**58, 3**36))
        ),
        minus_cycle=[5, 7, 10],
        actual_three_row=[aa, bb],
    )


def replay_rectangles(data):
    for row in data['forms']:
        eps, d, m = row['epsilon_prefix'], row['d'], row['m']
        H, q, p = d + m + 1, row['q'], row['p']
        require(len(eps) >= H and all(c in (0, 1) for c in eps), 'binary inputs')
        require(len(q) == len(p) == d + 1, 'declared degrees')
        require(
            p == [sum(q[j] * eps[k - j] for j in range(k + 1)) for k in range(d + 1)],
            'exact numerator',
        )
        require(
            all(
                sum(q[j] * eps[k - j] for j in range(d + 1)) == 0
                for k in range(d + 1, H)
            ),
            'exact formal order',
        )
        pz, qz = ev(p), ev(q)
        tail_bound = sum(map(abs, q)) * Z**H / (1 - Z)
        require(tail_bound < 20 * abs(qz), 'real escape certificate')
        raw_u, raw_v = pz * 243**d, qz * 243**d
        require(raw_u.denominator == raw_v.denominator == 1, 'whole denominator')
        raw_u, raw_v = int(raw_u), int(raw_v)
        content = gcd(raw_u, raw_v)
        require(content > 0, 'nonzero pair')
        u, v = raw_u // content, raw_v // content
        theta = 7 * H - ((content & -content).bit_length() - 1)
        height_bits = max(abs(u), abs(v)).bit_length()
        require(
            (str(u), str(v), theta, height_bits, theta - height_bits)
            == (
                row['U'],
                row['V'],
                row['theta'],
                row['height_bits'],
                row['conservative_margin'],
            ),
            'full primitive price',
        )
        require(max(map(abs, q)) == row['max_coefficient'], 'coefficient height')
    # The last row for the isolated digit is literally q_0=0.
    eps = [int(j == 32) for j in range(33)]
    cols = [0] + list(range(8, 25))
    require(
        [eps[32 - j] for j in cols] == [1] + [0] * len(cols[1:]),
        'distinguished coefficient forced to zero',
    )
    require(Z**8 > Z**33 / (20 * (1 - Z)), 'leading monomial repair')
    for s, m, K in [(18, 8, 100), (42, 16, 100)]:
        require((K + 1) ** s > (s * K + 1) ** m, 'pigeonhole finite calibration')
    return len(data['forms'])


def fixed_source(data):
    row = next(
        r for r in data['forms'] if r['name'] == 'paired_fixed_seed_11' and r['d'] == 24
    )
    eps = row['epsilon_prefix']
    H = row['d'] + row['m'] + 1
    word = ''.join('1110110' if a else '1101110' for a in eps[:H]) + '11'
    x = realization(word)
    expected = data['fixed_actual_prefix']
    require(str(x) == expected['x'], 'complete positive prefix realizer')
    require(
        str(actual(x, word)) == expected['full_word_endpoint'], 'entire parity guard'
    )
    alpha = F(27 * (115 * x + 287), 460)
    error = int(row['V']) * alpha - int(row['U'])
    require(error != 0, 'actual positive source error')
    a, b = abs(error.numerator), error.denominator
    precision = (a & -a).bit_length() - (b & -b).bit_length()
    require(precision == expected['error_precision'] == 231, 'exact finite precision')
    require(
        max(abs(alpha.numerator), alpha.denominator).bit_length()
        == expected['source_height_bits']
        == 240,
        'whole source height',
    )
    require(actual(39, '1110110') == 76, 'terminal entrance guard cannot be omitted')
    low, high = F(8, 115), F(9, 115)
    pieces = [(Z * low + F(d, 243), Z * high + F(d, 243)) for d in (8, 9)]
    require(
        pieces == [(F(1944, 27945), F(2072, 27945)), (F(2059, 27945), F(2187, 27945))],
        'exact shadow pieces',
    )
    require(
        pieces[0][0] == low and pieces[1][1] == high and pieces[1][0] <= pieces[0][1],
        'overlapping interval cover',
    )
    return True


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    data = json.loads(
        (Path(__file__).resolve().parent / 'assets' / 'witnesses.json').read_text()
    )
    checker.check(
        'exact pair affine and ceiling guards',
        json.loads(json.dumps(conjugacy())) == data['conjugacy'],
    )
    checker.check(
        'original source and signed-map controls', controls() == data['controls']
    )
    checker.check(
        'rectangular forms and distinguished-coordinate repair',
        replay_rectangles(data) == 7,
    )
    checker.check(
        'unchanged finite positive source and shadow interval', fixed_source(data)
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
