"""Exact cyclic primitive, spectral ingredients and actual reset counterexamples."""

from fractions import Fraction as Q
from functools import lru_cache

from util import digit_blocks as db
from util.checks import need
from util.log_bounds import log_bounds, sub, scale, isum, binary_eval


def mean(r, n):
    return 1 + r / 2 + ((n >> 2) & 1) * r * r + r**3 / (2 * (1 - r))


def norm(r):
    return r / 4 + r**3 / (2 * (1 - 2 * r))


def norm_tail(r, depth):
    return (2 * r) ** (depth + 1) / (16 * (1 - 2 * r))


@lru_cache(None)
def bit_primitive_table(d):
    """A_d(3n)-A_d(n)=bit_d(n)-1/2, on the complete finite cycles."""
    need(d == 1 or d >= 3, 'nonconstant bit')
    mod = 2 ** (d + 1)
    period = 2 if d == 1 else 2 ** (d - 1)
    seeds = [1] if d == 1 else [1, 5]
    table = {}
    for seed in seeds:
        cycle = []
        seen = set()
        x = seed
        for _ in range(period):
            need(x not in table and x not in seen, 'distinct orbit residues')
            cycle.append(x)
            seen.add(x)
            x = 3 * x % mod
        need(x == seed, 'exact complete period')
        values = [Q((x >> d) & 1) - Q(1, 2) for x in cycle]
        need(sum(values) == 0, 'balanced high bit')
        a = sum(j * f for j, f in enumerate(values)) / period
        for x, f in zip(cycle, values):
            table[x] = a
            need(abs(a) <= Q(period, 8), 'finite primitive norm')
            a += f
        for x in cycle:
            need(
                table[3 * x % mod] - table[x] == Q((x >> d) & 1) - Q(1, 2),
                'exact cyclic coboundary',
            )
    need(len(table) == mod // 2, 'all ordinary odd residues covered')
    return table


@lru_cache(None)
def primitive(n, r=Q(1, 3), depth=10):
    need(
        n > 0 and n % 2 == 1 and 0 < r <= Q(1, 2) and depth >= 3,
        'positive odd core and finite primitive',
    )
    return r * bit_primitive_table(1)[n % 4] + sum(
        r**d * bit_primitive_table(d)[n % 2 ** (d + 1)] for d in range(3, depth + 1)
    )


def p_interval(x, r=Q(1, 3), depth=10):
    k, n, _, _ = db.core(x)
    p = k * mean(r, n) - primitive(n, r, depth)
    tail = norm_tail(r, depth)
    return p - tail, p + tail


def run_tests():
    r = Q(1, 3)
    rows = []
    for n in [1, 3, 5, 7, 69, 135, 243, 669, 15932032 * 2 + 1, 2**55 - 1]:
        for k in [1, 2, 7, 31, 100, 200]:
            total = Q(0)
            z = n
            for _ in range(k):
                total += binary_eval(z, r) - mean(r, n)
                z *= 3
            need(abs(total) <= 2 * norm(r), 'uniform exact ordered odd-run discrepancy')
            approx = primitive(z, r) - primitive(n, r)
            need(
                abs(total - approx) <= 2 * norm_tail(r, 10),
                'retained terminal primitive tail',
            )
            rows.append(
                dict(
                    core=n,
                    odd_run=k,
                    discrepancy=str(total),
                    discrepancy_display=float(total),
                    primitive_error_display=float(total - approx),
                )
            )
    # Every actual odd/even transition retains its own original state.
    cases = []
    logstep = sub(log_bounds(3), log_bounds(2))
    for m, h in [
        (27, 22),
        (27, 55),
        (31, 22),
        (31, 55),
        (63728127, 100),
        (63728127, 375),
        (2**22 - 1, 21),
        (2**55 - 1, 54),
    ]:
        xs = db.live_states(m, h)
        maximum = (-1, None)
        for u, (x, y) in enumerate(zip(xs, xs[1:])):
            k, n, _, _ = db.core(x)
            kk, nn, _, _ = db.core(y)
            dp = sub(p_interval(y), p_interval(x))
            if x & 1:
                need(kk == k - 1 and nn == 3 * n, 'actual odd core multiplier')
                value = -binary_eval(n, r)
                need(dp[0] <= value <= dp[1], 'odd primitive cancellation')
            else:
                need(
                    k == 0 and n + 1 == 2 ** (kk + 1) * nn,
                    'full even-reset integer identity',
                )
                e = kk * mean(r, nn) + primitive(n, r) - primitive(nn, r)
                need((dp[0] + dp[1]) / 2 == e, 'actual even primitive reset')
                lower = sub(scale(dp[0], logstep), log_bounds(2))[0]
                if float(lower) > maximum[0]:
                    maximum = (float(lower), u)
        cases.append(
            dict(
                source=m,
                horizon=h,
                live_edges=len(xs) - 1,
                largest_certified_even_residual=maximum,
            )
        )
    # Source-family refutation of the primitive as a complete local supplier.
    family = []
    for k in [5, 11, 17, 23, 47]:
        m = (2 ** (k + 3) - 13) // 9
        xs = db.live_states(m, 4)
        need(
            len(xs) == 5 and xs[2] == 2 ** (k + 1) - 2 and xs[3] == 2**k - 1,
            'one fixed ordinary source realizes the live burst',
        )
        need(xs[4] == 3 * 2 ** (k - 1) - 1, 'unaltered four-step endpoint')
        dp = sub(p_interval(xs[4]), p_interval(m))
        # s4 + (log(3/2))Delta P - log5 is positive for the displayed family.
        residual = isum(
            [
                scale(3, log_bounds(3)),
                scale(-4, log_bounds(2)),
                scale(dp[0], logstep),
                scale(-1, log_bounds(5)),
            ]
        )
        if k >= 11:
            need(residual[0] > Q(27, 10), 'exact live four-block primitive failure')
        family.append(
            dict(k=k, source=m, end=xs[4], four_block_residual_lower=float(residual[0]))
        )
    return dict(
        radius='1/3',
        uniform_discrepancy_bound=str(2 * norm(r)),
        primitive_depth=10,
        uniform_tail=str(norm_tail(r, 10)),
        run_tests=rows,
        actual_reset_tests=cases,
        live_burst_family=family,
    )


def square_tail(q, d):
    # sum_{j>d}(j*j-1)*q**j, exactly.
    n = d + 1
    return q**n * (
        (n * n - 1) / (1 - q) + 2 * n * q / (1 - q) ** 2 + q * (1 + q) / (1 - q) ** 3
    )


def spectral_tests():
    # The proof uses |A_d| <= min(2**(d-4),
    # 2**((d-1)/2)*(1+d log2)*(1+(d-2)log2)).
    # At r=1/2, d>32, log2<1 and 1/sqrt2<3/4 give this rational majorant.
    upper = Q(1, 8) + Q(30, 16) + square_tail(Q(3, 4), 32)
    need(upper < Q(5, 2), 'uniform physical-radius primitive norm below 5/2')
    rows = []
    for d in [1, *range(3, 16)]:
        table = bit_primitive_table(d)
        largest = max(abs(v) for v in table.values())
        rows.append(
            dict(
                bit=d,
                orbit_period=2 if d == 1 else 2 ** (d - 1),
                maximum_cyclic_primitive=str(largest),
            )
        )
    runs = []
    r = Q(1, 2)
    for n in [1, 3, 5, 7, 69, 135, 243, 669, 31864065, 2**55 - 1]:
        z = n
        s = Q(0)
        for k in range(1, 501):
            s += binary_eval(z, r) - mean(r, n)
            z *= 3
            need(abs(s) < 5, 'physical-radius uniform odd-run discrepancy')
            if k in [1, 2, 7, 31, 100, 200, 500]:
                runs.append(
                    dict(
                        core=n,
                        odd_run=k,
                        discrepancy_display=float(s),
                        discrepancy=str(s),
                    )
                )
    data = dict(
        proved_primitive_norm_bound='5/2',
        rational_norm_majorant=str(upper),
        proved_run_discrepancy_bound=5,
        cyclic_tests=rows,
        run_tests=runs,
    )
    return data


def gauss_tests():
    rows = []
    for q in [8, 16, 32, 64]:
        order = q // 4
        powers = []
        x = 1
        for j in range(order):
            powers.append(x)
            x = 5 * x % q
        need(x == 1 and len(set(powers)) == order, 'complete powers of 5 for the check')
        units = {}
        for t in [0, 1]:
            for j, x in enumerate(powers):
                units[(-1) ** t * x % q] = (t, j)
        need(len(units) == q // 2, 'all character inputs represented once')
        count = 0
        for a in [0, 1]:
            for b in range(order):
                chi = {
                    x: (a * t * (q // 2) + b * j * (q // order)) % q
                    for x, (t, j) in units.items()
                }
                need(
                    all(
                        (chi[x] + chi[y] - chi[x * y % q]) % q == 0
                        for x in units
                        for y in units
                    ),
                    'actual multiplicative character',
                )
                sign = chi[1 + q // 2]
                need(sign in [0, q // 2], 'involution character sign')
                expected = 0 if sign == 0 else q
                for ell in range(1, q, 2):
                    terms = [(chi[x] + ell * x) % q for x in units]
                    product = [0] * (q // 2)
                    for u in terms:
                        for v in terms:
                            exponent = (u - v) % q
                            product[exponent % (q // 2)] += (
                                1 if exponent < q // 2 else -1
                            )
                    need(
                        product == [expected] + [0] * (q // 2 - 1),
                        'exact squared Gauss sum equals 0 or Q',
                    )
                    count += 1
        rows.append(
            dict(
                modulus=q,
                characters=q // 2,
                odd_frequencies=q // 2,
                exact_squared_gauss_identities=count,
            )
        )
    return rows


def run():
    run_tests()
    spectral_tests()
    gauss_tests()
    for k in [11, 17, 23, 47]:
        residual = isum(
            [
                scale(3, log_bounds(3)),
                scale(-4, log_bounds(2)),
                scale(Q(11 * k - 77, 8), sub(log_bounds(3), log_bounds(2))),
                scale(-1, log_bounds(5)),
            ]
        )
        need(residual[0] > 1, 'physical-radius local supplier counterexample')
    print('Binary primitive: cyclic, Gauss, ordered-run and reset checks passed')
