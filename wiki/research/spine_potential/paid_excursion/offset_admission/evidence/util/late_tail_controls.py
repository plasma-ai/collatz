"""Compressed exact tests of arbitrarily late native long-run controls."""

from fractions import Fraction as F


def need(ok, why):
    if not ok:
        raise RuntimeError(why)


def v2(n):
    return (n & -n).bit_length() - 1


def select(h):
    L = h + 7
    rbase = 89 * (1 << h)
    mod = 1 << (h + 15)
    base = pow(243, rbase, mod)
    need(v2(base - 1) == h + 2, 'base exact valuation')
    target = 319 * pow(pow(3, L, 8192), -1, 8192) % 8192
    inv179 = pow(179, -1, 8192)
    choices = []
    q = base
    step = base * base % mod
    for s in range(1, 8192, 2):
        quotient = ((q - 1) >> (h + 2)) * inv179 % 8192
        if quotient == target:
            choices.append(s)
        q = q * step % mod
    need(len(choices) == 1, 'unique odd exponent from 2-adic isometry')
    s = choices[0]
    r = rbase * s
    numerator = (pow(243, r, mod) - 1) >> (h + 2)
    Vmod = numerator * inv179 % 8192
    need((pow(3, L, 8192) * Vmod + 1) % 8192 == 320, 'two following five blocks')
    need(
        pow(64, r, 179) == 1 and pow(243, r, 179) == 1, 'integer original and endpoint'
    )
    return dict(
        h=h,
        L=L,
        s=s,
        r=r,
        original_bits=6 * r - 2,
        actual_long_block_time=6 * r,
        following_V_mod8192=Vmod,
        two_following_five_runs=True,
    )


def tail_target(ks):
    modulus = 2
    residue = 1
    for i in range(len(ks) - 2, -1, -1):
        d = ks[i + 1] + 1
        modulus <<= d
        residue = (
            ((1 << d) * residue - 1)
            * pow(pow(3, ks[i], modulus), -1, modulus)
            % modulus
        )
    return residue, modulus.bit_length() - 1


def general_tail(h, tail):
    L = h + 7
    ks = [L] + tail
    target, q = tail_target(ks)
    rbase = 89 * (1 << h)

    def quotient(s, bits):
        mod = 1 << (h + 2 + bits)
        return (
            ((pow(243, rbase * s, mod) - 1) >> (h + 2))
            * pow(179, -1, 1 << bits)
            % (1 << bits)
        )

    s = 1
    for i in range(1, q):
        if (quotient(s, i + 1) - target) % (1 << (i + 1)):
            s += 1 << i
        need(
            (quotient(s, i + 1) - target) % (1 << (i + 1)) == 0, 'one-bit exponent lift'
        )
    need(s % 2 == 1 and quotient(s, q) == target, 'complete odd exponent lift')
    r = rbase * s
    # Verify all actual valuation constraints using precisely enough native
    # binary digits. The all-j prefix proof remains the same affine identity.
    cur = target
    bits = q
    for k, knext in zip(ks, ks[1:]):
        mod = 1 << bits
        num = (pow(3, k, mod) * cur + 1) % mod
        need(v2(num) == knext + 1, 'prescribed exact next run')
        bits -= knext + 1
        cur = (num >> (knext + 1)) % (1 << bits)
    # Choose the periodic-five offset after the final prescribed block and
    # pull it through every actual block. All k>=5 branches are full.
    t = F(32, 179)
    for k in reversed(ks):
        t = F(2, 3) ** k * (1 + 2 * t)
        need(0 < t < F(1, 4), 'complete real branch')
    tlong = t
    tstar = F(32, 179)
    need(tlong < tstar, 'coasting prefix real admission')
    need(
        F(32, 243) < tstar + F(64, 243) * (tlong - tstar) < tstar,
        'five-block prefix interval',
    )
    return dict(
        h=h,
        ks=ks,
        s=s,
        r=r,
        precision=q,
        original_bits=6 * r - 2,
        actual_tail_time=6 * r,
        real_long_start=str(tlong),
        all_native_tail_valuations_checked=True,
    )


def exact_seed(rec):
    h, L, r = rec['h'], rec['L'], rec['r']
    power64 = 1 << (6 * r)
    power243 = 243**r
    V0 = (power64 - 1) // 179
    m = 32 * V0 - 1
    W = 32 * (power243 - 1) // 179
    V = W >> L
    V2 = (3**L * V + 1) // 64
    V3 = (243 * V2 + 1) // 64
    need(
        (power64 - 1) % 179 == 0 and (power243 - 1) % 179 == 0,
        'exact integer divisions',
    )
    need(
        v2(W) == L and v2(3**L * V + 1) == 6 and v2(243 * V2 + 1) == 6,
        'exact native run lengths',
    )
    need(
        m.bit_length() == 6 * r - 2 and m < (1 << (6 * r)),
        'actual original-time exhaustion',
    )
    # Whole repeated prefix is verified algebraically, not by millions of
    # redundant per-letter fractions. At 0<=j<r, W_j is a multiple of32 with
    # odd quotient; the telescoping recurrence is an identity in j.
    tested = sorted({0, 1, 2, r // 2, r - 2, r - 1, r})
    for j in tested:
        Wj = 32 * (243**j * (1 << (6 * (r - j))) - 1) // 179
        if j < r:
            need(v2(Wj) == 5, 'constant-five prefix')
            Wnext = 32 * (243 ** (j + 1) * (1 << (6 * (r - j - 1))) - 1) // 179
            need(64 * Wnext == 243 * Wj + 32, 'compressed forward block recurrence')
        else:
            need(Wj == W, 'long-run endpoint')
    # Phase at the long block, then two periodic five blocks. For earlier
    # blocks t_j=tstar+(64/243)^(r-j)*(tlong-tstar), hence t_j in
    # (32/243,32/179) for j<r; this inequality avoids enormous rationals.
    tstar = F(32, 179)
    tlong = F(2, 3) ** L * (1 + 2 * tstar)
    need(0 < tlong < tstar, 'phase contraction bounds')
    tprevious = tstar + F(64, 243) * (tlong - tstar)
    need(F(32, 243) < tprevious < tstar, 'all preceding five windows')
    need(F(3, 2) ** L * tlong - 1 == F(64, 179), 'long phase')
    need(F(3, 2) ** 5 * tstar - 1 == F(64, 179), 'following phase')
    # Avoid conversion of the large original into decimal or a tracked asset.
    return dict(
        h=h,
        L=L,
        r=r,
        original_bits=m.bit_length(),
        sampled_block_indices=tested,
        exact_integer_and_real_checks=True,
        V_bits=V.bit_length(),
        potential_drift_lower_formula=f'{L}*log2(3)-6+6*kappa',
    )


def full_short_witness():
    r, L = 178, 8
    m = (32 * (1 << (6 * r)) - 211) // 179
    tstar = F(32, 179)
    tlong = F(2, 3) ** L * (1 + 2 * tstar)
    t0 = tstar + F(64, 243) ** r * (tlong - tstar)
    word = ([1] * 5 + [0]) * r + [1] * L + [0] + [1] * 5 + [0]
    x, t, lam = m, t0, F(1)
    seen = set()
    records = {}
    for n, e in enumerate(word):
        need(x % 2 == e, 'full unchanged-source parity')
        need(0 < t < F(3, 2), 'full real offset corridor')
        need(x not in seen, 'distinct native states')
        seen.add(x)
        if n in [6 * r, 6 * r + L + 1]:
            k = v2(x + 1)
            records[n] = dict(k=k, V=(x + 1) >> k, a=F(3, 2) ** k * t - 1)
        x = (3 * x + 1) // 2 if e else x // 2
        t = F(3, 2) * t if e else (t - 1) / 2
        lam *= F(3 if e else 1, 2)
        need(lam >= 1, 'original stays coefficient-live')
    need(t == tstar and 0 < t < F(3, 2), 'terminal endpoint')
    b, bnext = records[6 * r], records[6 * r + L + 1]
    need(b['k'] == 8 and bnext['k'] == 5, 'late native blocks')
    need(b['a'] == bnext['a'] == F(64, 179), 'phase cancellation')
    need(bnext['V'] > 64 * b['V'], 'strict increase for kappa minus one')
    need(m.bit_length() == 1066 and 6 * r == 1068, 'true original-time cutoff')
    # At the last completed block, the corrected Phi still has a positive
    # elementary lower bound. The finite failure is not a floor refutation.
    phi_lower = 4 * r - 2 * 1 - 6
    need(phi_lower > 0, 'amortized floor remains compatible on witness')
    return dict(
        r=r,
        L=L,
        original_formula='(2^1073-211)/179',
        original_bits=m.bit_length(),
        long_time=6 * r,
        horizon=len(word),
        all_states_distinct=True,
        all_coefficients_live=True,
        exact_exp_drift_lower='6561/4096',
        phi_terminal_lower=phi_lower,
        same_original_and_terminal_checked=True,
    )


def run():
    rows = [select(h) for h in range(1, 17)]
    tails = [
        general_tail(h, tail)
        for h, tail in [
            (1, [5]),
            (1, [5, 5]),
            (2, [5, 5, 5, 5]),
            (3, [5, 13, 5]),
            (4, [10, 6, 9]),
            (8, [5] * 6),
        ]
    ]
    need(tails[1]['s'] == rows[0]['s'], 'lifting agrees with exhaustive exponent check')
    seed = min(rows, key=lambda a: a['r'])
    exact = exact_seed(seed)
    short = full_short_witness()
    result = dict(
        modular_cases=rows,
        arbitrary_tail_tests=tails,
        exact_seed=exact,
        full_short_witness=short,
    )
    return result
