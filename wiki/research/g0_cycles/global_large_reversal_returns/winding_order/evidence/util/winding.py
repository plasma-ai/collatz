"""Two unbounded grouped winding counts and a cyclic-order first test.

The n>=5 cutoff consumes L328 with its disclosed published-source scope.
All other comparisons and affine identities below are integer arithmetic.
This is a non-unit forcing-31 control, not unit-forcing height coverage.
"""

from fractions import Fraction as F
from math import gcd
import json


def must(ok, message):
    if not ok:
        raise ArithmeticError(message)


p, q, r, s = 3**6, 2**9, 3**21, 2**34
u, B, forcing = 95, 2, 31
KQ = 3694656819565
J = KQ + (s - r) * u
must(J == 4333010837760, 'fixed return intercept')
must(p > q and r < s and p * r < q * s, 'mixed gain control')

Crows = [(1, False)] * 5 + [(4, False)]
Qrows = list(
    zip(
        [1, 1, 1, 1, 1, 4, 2, 2, 3, 3, 1, 1, 2, 1, 1, 2, 1, 1, 1, 2, 2],
        [False] * 5
        + [
            True,
            False,
            False,
            True,
            False,
            False,
            False,
            False,
            False,
            False,
            True,
            False,
            False,
            False,
            False,
            False,
        ],
    )
)


def derive_word(rows):
    """Derive the ordinary affine map from literal difference valuations."""
    uu, nn, qq, kk = u, 1, 1, 0
    for e, flip in rows:
        raw = 3 * uu - forcing
        must(
            raw != 0 and (raw & -raw).bit_length() - 1 == e,
            'literal difference exponent',
        )
        kappa = forcing
        if flip:
            must(e > 1 and (3 * uu + forcing) % B == 0, 'reversal branch')
            kappa = (3 * uu + forcing) // B
        must(kappa % 2 == 1, 'odd ordinary intercept')
        kk = 3 * kk + kappa * qq
        nn *= 3
        qq <<= e
        uu = (raw >> e) * (-1 if flip else 1)
    must(uu == u, 'word closes at the specified integer vertex')
    return nn, qq, kk


cn, cq, ck = derive_word(Crows)
qn, qq, qk = derive_word(Qrows)
must(
    (cn, cq) == (p, q) and ck + (q - p) * u == 0, 'normal word acts homogeneously on Z'
)
must((qn, qq, qk) == (r, s, KQ), 'contracting return numerator')


def T(n):
    out, rem = divmod(s**n - r**n, s - r)
    must(rem == 0, 'geometric quotient')
    return out


def grouped(m, n):
    D = q**m * s**n - p**m * r**n
    if D <= 0:
        return None
    Z = F(J * q**m * T(n), D)
    z = Z
    for _ in range(m):
        z = F(p, q) * z
    for _ in range(n):
        z = (r * z + J) / s
    must(z == Z, 'grouped rational fixed point')
    must(gcd(D, 6) == 1, 'odd three-free return denominator')
    if Z.denominator == 1:
        must((J * T(n)) % D == 0, 'initial power of two cancels')
        must((J * (p**m - q**m)) % D == 0, 'second divisor')
        must(
            gcd(T(n), p**m - q**m) % (D // gcd(D, J)) == 0, 'simultaneous gcd condition'
        )
    return D, Z


# Positivity implies m < 3n/2, using log2(3)>19/12.
must(3**12 > 2**19, 'elementary slope bound')
# L328 + ln2>1/2 + t<30n gives 3^(21n)<720 J (30n)^13.3.
must(3 ** (210 * 5) > (720 * J) ** 10 * (30 * 5) ** 133, 'n=5 EIM contradiction')
must(3**210 > 2**133, 'cutoff grows strictly after n=5')
tested = []
for n in range(1, 5):
    for m in range(1, (3 * n + 1) // 2):
        result = grouped(m, n)
        if result is None:
            continue
        D, Z = result
        must((J * T(n)) % D != 0, 'finite remaining pair excluded')
        tested.append([m, n])
must(len(tested) == 12, 'finite remainder size')
must(F(J, s - r).denominator > 1, 'm=0, all Q repetitions excluded')
print(
    json.dumps(
        dict(
            kind='grouped_all_count_certificate',
            p=p,
            q=q,
            r=r,
            s=s,
            J=J,
            n_upper=4,
            finite_pairs=tested,
            survives=[],
            infinite_tail_dependency='L328 with its published-source provenance',
            unit_forcing=False,
        )
    )
)

# The old positive rational large-height witness is rejected by an exact
# necessary divisor-size inequality, before invoking any logarithm bound.
D, Z = grouped(139, 99)
must(D > J * (p**139 - q**139), 'large rational witness fails integer bound')
must(Z.denominator > 1, 'large rational witness not integral')
print(
    json.dumps(
        dict(
            kind='large_rational_witness',
            m=139,
            n=99,
            denominator_bits=D.bit_length(),
            upper_divisor_bits=(J * (p**139 - q**139)).bit_length(),
            second_divisor_size_fails=True,
        )
    )
)


def interleaved(m, n):
    # C^m Q^n C^m Q^(n+1), an odd-reversal word.
    DD = q ** (2 * m) * s ** (2 * n + 1) - p ** (2 * m) * r ** (2 * n + 1)
    theta = p**m * r ** (n + 1) * T(n) + q**m * s**n * T(n + 1)
    correction = (p**m - q**m) * r ** (n + 1) * T(n)
    must(theta - q**m * T(2 * n + 1) == correction > 0, 'cyclic order correction')
    if DD <= 0:
        return None
    ZZ = F(J * q**m * theta, DD)
    z = ZZ
    for mm, nn in [(m, n), (m, n + 1)]:
        for _ in range(mm):
            z = F(p, q) * z
        for _ in range(nn):
            z = (r * z + J) / s
    must(z == ZZ, 'interleaved fixed point')
    return DD, ZZ, theta


for m, n in [(1, 1), (2, 2), (3, 3), (10, 10), (4, 3)]:
    result = interleaved(m, n)
    if result is not None:
        DD, ZZ, theta = result
        must(ZZ > F(J, s - r), "source exceeds Q's fixed point")
        print(
            json.dumps(
                dict(
                    kind='interleaved_order_test',
                    m=m,
                    n=n,
                    ordinary_Y=str(ZZ - u) if m <= 2 else None,
                    same_totals_grouped_value_differs=True,
                    integral_Z=ZZ.denominator == 1,
                )
            )
        )

# Cover the entire diagonal first-test family, not merely its sample rows.
# D > q^(2n)s^(2n+1)(1-r/s), while
# theta < q^n s^(2n+1)(1+r/s)/(s-r).
# Thus integrality requires q^n < J(s+r)/(s-r)^2.
must(q * (s - r) ** 2 < J * (s + r), 'diagonal n=1 remains for an exact check')
must(q * q * (s - r) ** 2 > J * (s + r), 'all diagonal n>=2 excluded')
DD, ZZ, theta = interleaved(1, 1)
must((J * theta) % DD != 0, 'diagonal n=1 exact divisor excludes')
print(
    json.dumps(
        dict(
            kind='interleaved_diagonal_all_count_certificate',
            threshold=str(F(J * (s + r), (s - r) ** 2)),
            q=q,
            n_ge_2_excluded_by_size=True,
            n_one_excluded_by_divisor=True,
            L328_consumed=False,
            arbitrary_interleavings_covered=False,
        )
    )
)

# An exact cyclic-order elimination covers ALL m,n of this same two-run shape.
for m, n in [(1, 1), (2, 2), (4, 3), (10, 10)]:
    P, QQ, R, S = p**m, q**m, r**n, s**n
    DD = QQ * QQ * S * S * s - P * P * R * R * r
    theta = P * R * r * T(n) + QQ * S * T(n + 1)
    E = QQ * s * S + P * r * R
    must(P * (s - r) * theta - DD == (P - QQ) * S * E, 'first order elimination')
    must(
        E * (QQ * s * S - P * r * R) == s * DD + (s - r) * P * P * r * R * R,
        'conjugate order elimination',
    )

# Integrality implies D | J(s-r)(p^m-q^m), so the same L328 calculation with
# k=2n+1 gives r^k < 720 J(s-r) (30k)^13.3. Every k>=6 is impossible.
must(
    3 ** (210 * 6) > (720 * J * (s - r)) ** 10 * (30 * 6) ** 133,
    'symmetric two-run EIM cutoff',
)
sym_pairs = []
for n in (1, 2):
    for m in range(1, (3 * (2 * n + 1) + 3) // 4):
        result = interleaved(m, n)
        if result is None:
            continue
        DD, ZZ, theta = result
        must((J * theta) % DD != 0, 'symmetric two-run finite remainder')
        sym_pairs.append([m, n])
must(sym_pairs == [[1, 1], [2, 1], [1, 2], [2, 2], [3, 2]], 'five pairs')
print(
    json.dumps(
        dict(
            kind='symmetric_two_run_all_count_certificate',
            necessary_divisor='D divides J*(s-r)*(p^m-q^m)',
            n_upper=2,
            finite_pairs=sym_pairs,
            survives=[],
            infinite_tail_dependency='L328 with its published-source provenance',
            unequal_normal_counts_covered=False,
        )
    )
)

# First test of the unequal-count complement: a real modular cancellation,
# then an integer source obtained by clearing its ordinary denominator.
m1, n1, m2, n2 = 4, 2, 1, 19
P1, Q1, P2, Q2 = p**m1, q**m1, p**m2, q**m2
DD = Q1 * Q2 * s ** (n1 + n2) - P1 * P2 * r ** (n1 + n2)
theta = P2 * r**n2 * T(n1) + Q2 * s**n1 * T(n2)
must(DD > 0 and DD % 19 == 0 and theta % 19 == 0, 'modular cancellation')
candidate = J * (s - r) * (P1 - Q1) * (P2 - Q2)
must(candidate % 19 != 0, 'the proposed order-free divisor misses 19')
Z = F(J * Q1 * theta, DD)
scale = Z.denominator
must(scale % 2 == 1 and scale % 19 != 0, 'odd scale preserves cancellation at 19')
must((scale * J * theta) % DD == 0, 'scaled genuine source divisor')
must((scale * candidate) % DD != 0, 'order-free divisor false after integer scaling')

rows = Crows * m1 + Qrows * n1 + Crows * m2 + Qrows * n2
must(
    (len(rows), sum(e for e, _ in rows), sum(flip for _, flip in rows))
    == (471, 759, 63),
    'exact unequal-run word totals',
)
dd, uu = forcing * scale, u * scale
yy = (Z - u) * scale
must(yy.denominator == 1, 'integral scaled ordinary minimum coordinate')
yy = int(yy)
xx = B * yy + uu
initial = xx, yy, uu


def v2(value):
    must(value != 0, 'nonzero valuation')
    return (value & -value).bit_length() - 1


for e, flip in rows:
    must(1 <= yy < xx < B * B * yy and xx % 2 and yy % 2, 'actual integer source cone')
    ax, ay = 3 * xx + dd, 3 * yy + dd
    if flip:
        must((v2(ax), v2(ay)) == (e + 1, e - 1), 'actual source reversal')
        xx, yy = ay >> (e - 1), ax >> (e + 1)
    else:
        must((v2(ax), v2(ay)) == (e, e), 'actual source normal')
        xx, yy = ax >> e, ay >> e
    uu = ((3 * uu - dd) >> e) * (-1 if flip else 1)
    must(xx - B * yy == uu, 'scaled integer difference remains exact')
must((xx, yy, uu) == initial, 'exact closed ordinary pair')
must(sum(flip for _, flip in rows) % 2 == 1, 'odd reversal parity')

# Independently check that both labels really lie on one closed ordinary orbit.
ordinary = initial[1]
for i in range(2 * len(rows)):
    numerator = 3 * ordinary + dd
    ordinary = numerator >> v2(numerator)
    if i + 1 == len(rows):
        must(ordinary == initial[0], 'one-orbit half-return')
must(ordinary == initial[1], 'one-orbit complete return')
print(
    json.dumps(
        dict(
            kind='unequal_count_order_free_divisor_refutation',
            m1=m1,
            n1=n1,
            m2=m2,
            n2=n2,
            distinguishing_prime=19,
            scale=str(scale),
            forcing=str(dd),
            ordinary_start_Y=str(initial[1]),
            pair_length=len(rows),
            complete_orbit_check_length=2 * len(rows),
            actual_positive_odd_integer_source=True,
            unit_forcing=False,
            height_divisibility=False,
            proposed_divisor_holds=False,
        )
    )
)

print(
    'Grouped counts and the symmetric two-run family are excluded on the forcing-31 control. A genuine non-unit integer source refutes the tested order-free extension; unit forcing and arbitrary cyclic order remain open.'
)
