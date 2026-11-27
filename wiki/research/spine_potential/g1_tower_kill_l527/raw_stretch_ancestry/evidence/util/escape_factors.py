"""Exact finite tests: lossless prefixes and paid removal of evaluation factors.

These are finite identities and countercontrols, not a proof of L527.
Every check remains active with Python -O. No sampled five orbit is called
divergent. All polynomial and lattice identities are checked exactly.
"""

import json
from fractions import Fraction
from itertools import product
from math import comb, gcd
from pathlib import Path

from flint import fmpz_mat

from util.escape_rank import gauss, v2
from util.checks import require
from util.source_kernels import coefficients, raw_terms

EVIDENCE = Path(__file__).resolve().parents[1]


def trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def mul(a, b):
    ans = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            ans[i + j] += x * y
    return trim(ans)


def eval_scaled(a, p=3):
    n = len(a) - 1
    return sum(x * 2**j * p ** (n - j) for j, x in enumerate(a))


def divide_point_factor(a, p=3):
    """Return the exact integer quotient by p*z-2, or None."""
    a = trim(list(a))
    if len(a) <= 1 or eval_scaled(a, p):
        return None
    out = [0] * (len(a) - 1)
    carry = 0
    for j in range(len(a) - 1, 0, -1):
        value = a[j] + 2 * carry
        require(value % p == 0, 'primitive linear factor has integer quotient')
        carry = value // p
        out[j - 1] = carry
    require(a[0] == -2 * out[0], 'constant coefficient of quotient')
    require(mul([-2, p], out) == a, 'full linear division identity')
    return trim(out)


def prefix_reconstruction():
    checks = 0
    for d0 in (1, 4, 7):
        for size in range(1, 11):
            seen = set()
            for word in product((0, 1), repeat=size):
                odd = U = 0
                for t, bit in enumerate(word):
                    if bit:
                        odd += 1
                        U *= 3
                    else:
                        U += 1 << t
                mod = 1 << size
                residue = -U * pow(3, -(d0 + odd), mod) % mod
                require(residue not in seen, 'one residue per complete word')
                seen.add(residue)
                M = residue + mod
                y = 3**d0 * M
                reconstructed = []
                for _ in range(size):
                    bit = 1 - y % 2
                    reconstructed.append(bit)
                    y = 3 * y // 2 if bit else (y + 1) // 2
                require(
                    tuple(reconstructed) == word, 'residue reconstructs every letter'
                )
                require(mod * y == 3 ** (d0 + odd) * M + U, 'full numerator retained')
                checks += 1
            require(len(seen) == mod, 'finite prefix bijection')
    print(
        json.dumps(
            {
                'mode': 'prefix_bijection',
                'complete_words': checks,
                'lengths': [1, 10],
                'initial_depths': [1, 4, 7],
            }
        ),
        flush=True,
    )


def records(M, d0=2, limit=600):
    y, odd, even, clock, U = 3**d0 * M, 0, 0, 0, 0
    ans = []
    for _ in range(limit):
        if y % 2:
            nxtdepth = v2(y + 1) - 1
            ans.append(
                {'v': clock, 'O': odd, 'j': even, 'U': U, 'X': y, 'd_next': nxtdepth}
            )
            require(
                (3 ** (d0 + odd) * M + U) == (1 << clock) * y,
                'fixed original integer in the full prefix',
            )
            U += 1 << clock
            y = (y + 1) // 2
            even += 1
        else:
            U *= 3
            y = 3 * y // 2
            odd += 1
        clock += 1
        if y == 3 and len(ans) > 3:
            break
    for a, b in zip(ans, ans[1:]):
        d = b['O'] - a['O']
        require(d == a['d_next'], 'literal next odd-run depth')
        require(b['v'] - a['v'] == d + 1, 'literal complete clock')
        require(b['U'] == 3**d * (a['U'] + (1 << a['v'])), 'full numerator update')
        require(
            (1 << (d + 1)) * b['X'] == 3**d * (a['X'] + 1),
            'persistent-root integer quotient recurrence',
        )
    return ans


def persistent_direction():
    witness = None
    checked = 0
    for M in range(1, 2000, 2):
        rs = records(M)
        checked += len(rs)
        for a, b in zip(rs, rs[1:]):
            if a['d_next'] < 8 or (1 << a['v']) <= 9 * (M * M + 1):
                continue
            for row in (a, b):
                prec = row['v']
                residue = -row['U'] * pow(3, -(2 + row['O']), 1 << prec) % (1 << prec)
                require(residue == M, 'source residue has already stabilized')
                u, vv = gauss([1 << prec, 0], [-9 * residue, 9])
                content = gcd(u[0], u[1])
                primitive = [x // content for x in u]
                if primitive[1] < 0:
                    primitive = [-x for x in primitive]
                require(primitive == [-M, 1], 'same shortest primitive direction')
            witness = {'M': M, 'd0': 2, 'before': a, 'after': b}
            break
        if witness is not None:
            break
    require(
        witness is not None, 'finite deep step with persistent integer direction found'
    )
    print(
        json.dumps(
            {
                'mode': 'persistent_direction',
                'even_visits_checked': checked,
                'counterexample_to_local_turn': witness,
            }
        ),
        flush=True,
    )


def weighted_height(a, beta):
    return max(
        Fraction(abs(x), 1 << (beta.numerator * j // beta.denominator))
        for j, x in enumerate(a)
    )


def divisibility_and_height():
    count = 0
    # Force exact integer column weights; the quotient must retain the
    # stronger shifted grid, including floor changes.
    for p in (3, 5):
        for beta in map(Fraction, ('0', '1/3', '1/2', '2/3', '1', '3/2')):
            for initial_zeros in (0, 3, 11):
                for r in (1, 2, 4, 7):
                    raw = [0] * initial_zeros + [7, -2, 5, 9, -11]
                    q = raw
                    for _ in range(r):
                        q = mul(q, [-2, p])
                    scale = 1 << (beta.numerator * (len(q) - 1) // beta.denominator)
                    q = [scale * x for x in q]
                    current = q
                    for removed in range(1, r + 1):
                        current = divide_point_factor(current, p)
                        require(current is not None, 'every declared factor removed')
                        for j, x in enumerate(current):
                            weight = 1 << (
                                beta.numerator * (j + removed) // beta.denominator
                            )
                            require(
                                x % weight == 0, 'strong shifted dyadic column grid'
                            )
                    e = next(i for i, x in enumerate(current) if x)
                    lower = Fraction(
                        1 << (r + beta.numerator * (e + r) // beta.denominator),
                        1 << (beta.numerator * e // beta.denominator),
                    )
                    require(
                        weighted_height(q, beta) >= lower,
                        'multiplicity charged to original weighted coefficient height',
                    )
                    count += 1
    print(
        json.dumps(
            {'mode': 'factor_grid', 'exact_cases': count, 'odd_multipliers': [3, 5]}
        ),
        flush=True,
    )


def integer_kernel(c, cut, final, weights=None):
    weights = weights or [1] * (cut + 1)
    rows = [
        [c[k - j] * weights[j] for j in range(cut + 1)]
        for k in range(cut + 1, final + 1)
    ]
    for i, row in enumerate(rows):
        content = 0
        for x in row:
            content = gcd(content, x)
        if content:
            rows[i] = [x // content for x in row]
    embed = 1 << 256
    mat = fmpz_mat(
        [
            [int(i == j) for j in range(cut + 1)] + [embed * row[i] for row in rows]
            for i in range(cut + 1)
        ]
    )
    reduced = mat.lll()
    out = []
    for i in range(cut + 1):
        if any(reduced[i, j] for j in range(cut + 1, mat.ncols())):
            continue
        q = [int(reduced[i, j]) for j in range(cut + 1)]
        require(any(q), 'nonzero retained kernel vector')
        require(
            all(sum(x * y for x, y in zip(row, q)) == 0 for row in rows),
            'full exact kernel check',
        )
        out.append([x * weight for x, weight in zip(q, weights)])
    require(out, 'at least one exact kernel vector found')
    return out


def convolution(c, q, final):
    return [
        sum(q[j] * c[k - j] for j in range(min(k, len(q) - 1) + 1))
        for k in range(final + 1)
    ]


def strip(c, q, cut, final, d0=4):
    """Keep every coefficient while lowering the numerator cut."""
    q = trim(q)
    count = 0
    while not eval_scaled(q):
        require(len(q) > 1, 'nonzero constant cannot vanish at 2/3')
        q = divide_point_factor(q)
        cut -= 1
        count += 1
        conv = convolution(c, q, final)
        require(
            all(x == 0 for x in conv[cut + 1 :]), 'full improved gap after division'
        )
    conv = convolution(c, q, final)
    require(all(x == 0 for x in conv[cut + 1 :]), 'final exact gap')
    p = conv[: cut + 1]
    a = sum(x * 2**j * 3 ** (cut - j) for j, x in enumerate(p))
    b = 3**d0 * sum(x * 2**j * 3 ** (cut - j) for j, x in enumerate(q))
    require(b != 0, 'nonzero evaluated denominator after saturation')
    content = gcd(a, b)
    return {
        'factors_removed': count,
        'cut': cut,
        'Q_bits': max(map(abs, q)).bit_length(),
        'A': a // content,
        'B': b // content,
        'root_at_one': a + b == 0,
    }


def factor_removal():
    report = []
    for family in ('unit', 'sparse_rational'):
        for n in (64, 128):
            final = n + 4 * n // 5
            c = coefficients(family, final)
            kernel = integer_kernel(c, n - 3, final)
            used = 0
            for base in kernel[:4]:
                q = base
                for _ in range(3):
                    q = mul(q, [-2, 3])
                conv = convolution(c, q, final)
                require(all(x == 0 for x in conv[n + 1 :]), 'original multiplied gap')
                require(
                    eval_scaled(q) == 0 and eval_scaled(conv[: n + 1]) == 0,
                    'two original evaluations vanish',
                )
                ans = strip(c, q, n, final)
                require(
                    ans['factors_removed'] >= 3, 'injected factors retained and removed'
                )
                report.append({'family': family, 'n': n, **ans})
                used += 1
            require(used, 'nonempty saturation test')
    # A native positive cycle is an exact counterexample to interpreting
    # nonzero image as arithmetic escape.
    c = [2**k for k in range(100)]
    q = [1, -2]
    for _ in range(7):
        q = mul(q, [-2, 3])
    ans = strip(c, q, 40, 72, d0=1)
    require(ans['factors_removed'] == 7, 'all cycle factors stripped')
    require(
        ans['A'] == 1 and ans['B'] == -1 and ans['root_at_one'],
        'native unchanged source one survives with nonzero image',
    )
    report.append({'family': 'native_cycle', 'n': 40, **ans})
    print(json.dumps({'mode': 'saturation', 'results': report}), flush=True)


def weighted_saturation():
    data = []
    for family, filename, beta in (
        ('even_half', 'weighted_even_half_3_128.json', Fraction(1, 2)),
        ('shallow_tm', 'weighted_shallow_tm_3_128.json', Fraction(1, 3)),
    ):
        asset = json.loads((EVIDENCE / 'assets' / filename).read_text())
        cut = asset['n']
        final = cut + asset['constraints']
        c = coefficients(family, final)
        r = 4
        scale = 1 << ((beta.numerator * r + beta.denominator - 1) // beta.denominator)
        for vector in asset['vectors'][:3]:
            q = [scale * x for x in vector['Q']]
            for _ in range(r):
                q = mul(q, [-2, 3])
            require(
                all(
                    x % (1 << (beta.numerator * j // beta.denominator)) == 0
                    for j, x in enumerate(q)
                ),
                'injected weighted kernel grid',
            )
            conv = convolution(c, q, final)
            require(
                all(x == 0 for x in conv[cut + r + 1 :]), 'weighted injected kernel'
            )
            ans = strip(c, q, cut + r, final)
            require(ans['factors_removed'] >= r, 'weighted factors removed')
            data.append({'family': family, **ans})
    # The critical weight beta=log_2(3/2) is exact: 2^beta=3/2.
    # No floating-point logarithm decides a dyadic column exponent.
    n, r = 64, 4
    final = n + 4 * n // 5
    weights = [1 << ((3**j).bit_length() - 1 - j) for j in range(final + 1)]
    c = weights[:]
    kernel = integer_kernel(c, n - r, final, weights[: n - r + 1])
    for base in kernel[:3]:
        scale = 1 << ((3**r).bit_length() - r)
        q = [scale * x for x in base]
        for _ in range(r):
            q = mul(q, [-2, 3])
        require(
            all(x % weights[j] == 0 for j, x in enumerate(q)),
            'critical weighted column grid',
        )
        original = q[:]
        for _ in range(r):
            q = divide_point_factor(q)
        norm_before = max(abs(x) * Fraction(2, 3) ** j for j, x in enumerate(original))
        norm_after = max(abs(x) * Fraction(2, 3) ** j for j, x in enumerate(q))
        require(
            norm_after <= Fraction(comb(n + r, r), 2**r) * norm_before,
            'critical repeated-division binomial norm bound',
        )
        ans = strip(c, original, n, final)
        data.append({'family': 'critical_dense_profile', **ans})
    # The vanishing of Q at the evaluation point alone does not give
    # algebraic division of P. The shortness/profile hypothesis is needed.
    c = [3**k * 2 ** (20 - k) for k in range(21)]
    conv = convolution(c, [-2, 3], 20)
    require(all(x == 0 for x in conv[1:]), 'large geometric cancellation')
    require(conv[0] == -(1 << 21), 'nonzero numerator at the evaluation point')
    require(c[10] != 0, 'division of Q alone does not improve the gap')
    print(
        json.dumps(
            {
                'mode': 'weighted_saturation',
                'results': data,
                'unpriced_division_counterexample': {
                    'n': 10,
                    'N': 20,
                    'Q': [-2, 3],
                    'P': [-(1 << 21)],
                },
            }
        ),
        flush=True,
    )


def sheared_series():
    """First test only: a complete coordinate shear is not a new source."""
    data = []
    for family in ('unit', 'even_half', 'shallow_tm'):
        prec = 240
        modulus = 1 << prec
        old = new = 0
        count = 0
        for odd, even in raw_terms(family):
            clock = odd + even
            if clock >= prec:
                break
            old += (1 << clock) * pow(3, -odd, modulus)
            new += 3**even * (1 << clock) * pow(3, -clock, modulus)
            require(
                old % modulus == new % modulus, 'literal shear agrees at every prefix'
            )
            count += 1
        g = [0] * 300
        support = []
        for odd, even in raw_terms(family):
            clock = odd + even
            if clock >= len(g):
                break
            g[clock] = 3**even
            support.append(clock)
        first = support[1]
        forced = []
        for n in (32, 64, 128):
            require(
                first <= 4 * n // 5, 'first positive support lies in the gap window'
            )
            row = [g[n + first - j] for j in range(n + 1)]
            content = 0
            for x in row:
                content = gcd(content, x)
            require(
                content == 3, 'full row content is exactly the first ternary weight'
            )
            require(
                [x // content % 3 for x in row] == [0] * n + [1],
                'the cleared row forces the leading coefficient divisible by three',
            )
            forced.append(n)
        data.append(
            {
                'family': family,
                'precision': prec,
                'even_letters': count,
                'first_positive_support': first,
                'forced_3_divides_qn': forced,
            }
        )
    print(json.dumps({'mode': 'complete_shear', 'prefixes': data}), flush=True)


def run_factor_prefix_tests():
    """Reconstruct all finite factor, literal-prefix and shear controls."""
    for run in (
        prefix_reconstruction,
        persistent_direction,
        divisibility_and_height,
        factor_removal,
        weighted_saturation,
        sheared_series,
    ):
        run()
