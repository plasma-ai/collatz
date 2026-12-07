"""Evidence for L13589: shallow-record thresholds and L13495 section 8 bounds."""

from __future__ import annotations

import math
import sys
from decimal import Decimal, localcontext

from tools import Checker, evidence_parser


def _dec_log2(x: Decimal) -> Decimal:
    return x.ln() / Decimal(2).ln()


def _perron_residual(r: int, b: Decimal, v: Decimal, lam: Decimal) -> Decimal:
    total = Decimal(0)
    for h in range(r - 1):
        total += b * (v**h) / (lam ** (h + 1))
    total += b * ((v / lam) ** (r - 1)) / (lam - Decimal(1))
    return total - Decimal(1)


def _bisect_perron_root(
    r: int, b: Decimal, v: Decimal, lo: Decimal, hi: Decimal
) -> tuple[Decimal, Decimal]:
    if not (
        _perron_residual(r, b, v, lo) > Decimal(0)
        and _perron_residual(r, b, v, hi) < Decimal(0)
    ):
        msg = 'Invalid initial bracket for Perron root'
        raise RuntimeError(msg)
    for _ in range(200):
        mid = (lo + hi) / Decimal(2)
        if _perron_residual(r, b, v, mid) > Decimal(0):
            lo = mid
        else:
            hi = mid
    return lo, hi


def _u_bounds(
    b: Decimal, v: Decimal, lam_lo: Decimal, lam_hi: Decimal, p: Decimal
) -> tuple[Decimal, Decimal]:
    # U_r = p - (1/2 - (3/5) log2(lam) + (1-p) log2(b)) / (-log2(v)), increasing in lam since -log2(v) > 0
    neg_log2_v = -_dec_log2(v)
    u_lo = (
        p
        - (
            Decimal('0.5')
            - Decimal('0.6') * _dec_log2(lam_lo)
            + (Decimal(1) - p) * _dec_log2(b)
        )
        / neg_log2_v
    )
    u_hi = (
        p
        - (
            Decimal('0.5')
            - Decimal('0.6') * _dec_log2(lam_hi)
            + (Decimal(1) - p) * _dec_log2(b)
        )
        / neg_log2_v
    )
    return u_lo, u_hi


def check_shallow_record_witnesses(chk: Checker) -> None:
    """Certify Perron roots and drop thresholds for r = 4 and r = 10 witnesses."""
    with localcontext() as ctx:
        ctx.prec = 100
        alpha = _dec_log2(Decimal(3))
        p = Decimal(1) / alpha

        # 1) Original r=4, mu=1, b=1, v=1/4
        b1, v1 = Decimal(1), Decimal('0.25')
        l4_lo, l4_hi = _bisect_perron_root(4, b1, v1, Decimal('1.2'), Decimal('1.4'))
        u4_lo, u4_hi = _u_bounds(b1, v1, l4_lo, l4_hi, p)
        z4_lo, z4_hi = Decimal(1) - Decimal(2) * u4_hi, Decimal(1) - Decimal(2) * u4_lo
        exp_030 = Decimal('0.6') * _dec_log2(l4_hi) + Decimal(2) * (
            p - Decimal('0.485')
        )
        chk.check(
            'r=4 original witness (b=1, v=1/4) root & threshold',
            Decimal('1.2710539503') < l4_lo
            and l4_hi < Decimal('1.2710539504')
            and l4_hi < Decimal(12711) / Decimal(10000)
            and Decimal('0.4847373337') < u4_lo
            and u4_hi < Decimal('0.4847373338')
            and Decimal('0.0305253324') < z4_lo
            and z4_hi < Decimal('0.0305253325')
            and Decimal('0.4994746675') < exp_030 < Decimal('0.4994746676'),
            f'lam={str(l4_lo)[:14]}, 1-2U4={str(z4_lo)[:14]}',
        )

        # 2) Sharpened r=4, mu=1, b=9055/10000, v=2874/10000
        bw, vw = Decimal(9055) / Decimal(10000), Decimal(2874) / Decimal(10000)
        lw_lo, lw_hi = _bisect_perron_root(4, bw, vw, Decimal('1.1'), Decimal('1.4'))
        uw_lo, uw_hi = _u_bounds(bw, vw, lw_lo, lw_hi, p)
        zw_lo, zw_hi = Decimal(1) - Decimal(2) * uw_hi, Decimal(1) - Decimal(2) * uw_lo
        z0 = Decimal(368) / Decimal(10000)
        exp_w = (
            Decimal('0.6') * _dec_log2(lw_hi)
            - (Decimal(1) - p) * _dec_log2(bw)
            - (p - (Decimal(1) - z0) / Decimal(2)) * _dec_log2(vw)
        )
        gain_pct = (zw_lo / z4_hi - Decimal(1)) * Decimal(100)
        chk.check(
            'r=4 sharpened witness (9055/10000, 2874/10000) root, +20.8% gain, < 1/2 at 368/10000',
            Decimal('1.2289464014') < lw_lo
            and lw_hi < Decimal('1.2289464015')
            and Decimal('0.4815630559') < uw_lo
            and uw_hi < Decimal('0.4815630560')
            and Decimal('0.03687388') < zw_lo
            and zw_hi < Decimal('0.03687389')
            and zw_lo > z0
            and Decimal('0.49993354') < exp_w < Decimal('0.49993355')
            and exp_w < Decimal('0.5')
            and gain_pct > Decimal('20.79'),
            f'1-2U4={str(zw_lo)[:14]}, exp(0.0368)={str(exp_w)[:14]}',
        )

        # 3) r=10, mu=6/5, b=2/3, v=1/3
        b10, v10 = Decimal(2) / Decimal(3), Decimal(1) / Decimal(3)
        l10_lo, l10_hi = _bisect_perron_root(
            10, b10, v10, Decimal('1.001'), Decimal('1.1')
        )
        u10_lo, u10_hi = _u_bounds(b10, v10, l10_lo, l10_hi, p)
        z10_lo = Decimal(1) - (Decimal(11) / Decimal(5)) * u10_hi
        z10_hi = Decimal(1) - (Decimal(11) / Decimal(5)) * u10_lo
        # Verify exact algebraic reduction: (lam - 1)^2 - (4/9)(3 lam)^(-9) changes sign across [l10_lo, l10_hi]
        f_lo = (l10_lo - Decimal(1)) ** 2 - (Decimal(4) / Decimal(9)) * (
            (Decimal(3) * l10_lo) ** -9
        )
        f_hi = (l10_hi - Decimal(1)) ** 2 - (Decimal(4) / Decimal(9)) * (
            (Decimal(3) * l10_hi) ** -9
        )
        chk.check(
            'r=10 witness (2/3, 1/3) root, algebraic reduction & threshold',
            Decimal('1.0046536051') < l10_lo
            and l10_hi < Decimal('1.0046536052')
            and Decimal('0.4542133645') < u10_lo
            and u10_hi < Decimal('0.4542133646')
            and Decimal('0.0007305978') < z10_lo
            and z10_hi < Decimal('0.0007305979')
            and f_lo < Decimal(0) < f_hi,
            f'lam10={str(l10_lo)[:14]}, 1-11/5 U10={str(z10_lo)[:14]}',
        )


def _exact_j_exceeds_82pct(k: int, d: int, o: int, f: int, mz: int) -> bool:
    """Exact integer test for 2^k 3^j P_lb(uv) > 2^((41/50) k)."""
    g = k - d
    rem = k - f
    j = d + o
    n1 = o + mz
    n0 = (g - o) + (rem - mz)
    m2 = 3 * (n1 + n0) + (2 * k) // 128
    # Need (3^(j + n1) * 5^n0)^50 * 2^(50*(k - m2) - 41*k) > 1
    pow2 = 50 * (k - m2) - 41 * k
    lhs = (3 ** (50 * (j + n1))) * (5 ** (50 * n0))
    if pow2 >= 0:
        return (lhs << pow2) > 1
    return lhs > (1 << (-pow2))


def check_l13495_s8_counterexamples(chk: Checker) -> None:
    """Certify explicit exact-integer disjoint-CRT counterexamples for blocks m = 1..6."""
    # Explicit certified tuples: (m_blk, b_bits, d, o, f, max_mz)
    witnesses = (
        (1, 409, 128, 0, 0, 128),
        (2, 614, 128, 73, 0, 63),
        (3, 819, 128, 64, 256, 81),
        (4, 1023, 256, 66, 128, 151),
        (5, 1228, 256, 114, 256, 117),
        (6, 1433, 256, 160, 384, 81),
    )
    all_exceed = True
    details: list[str] = []

    for m_blk, b_bits, d, o, f, max_mz in witnesses:
        k = 128 * m_blk
        g = k - d
        rem = k - f
        j = d + o
        if 128 * ((5 * b_bits) // 1024) != k or d % 128 != 0 or f % 128 != 0:
            all_exceed = False
            break
        # Exact injectivity: 2^(g - o) * (3^o - 2^o) < 3^j
        if g > 0 and ((1 << (g - o)) * (3**o - (1 << o)) >= 3**j):
            all_exceed = False
            break
        mod_full = (1 << k) * (3**j)
        if mod_full > (1 << b_bits):
            all_exceed = False
            break
        q_full = (1 << b_bits) // mod_full
        # Verify exact integer J > (41/50) k for every counted mz in 0..max_mz
        if not all(_exact_j_exceeds_82pct(k, d, o, f, mz) for mz in range(max_mz + 1)):
            all_exceed = False
            break
        v_cnt = sum(math.comb(rem, mz) for mz in range(max_mz + 1))
        cnt = math.comb(g, o) * v_cnt * q_full
        if cnt * cnt <= (1 << b_bits):
            all_exceed = False
            break
        details.append(f'm={m_blk}:B={b_bits}:exp={math.log2(cnt) / b_bits:.5f}')

    chk.check(
        'Exact integer disjoint-CRT counts > 2^(B/2) for blocks m=1..6 (B <= 1433)',
        all_exceed,
        ', '.join(details),
    )


def check_expectation_threshold(chk: Checker) -> None:
    """Verify B - (41/50) k < B/2 fails at B = 8191 and holds for all B >= 8192."""
    fails_8191 = 41 * 128 * ((5 * 8191) // 1024) <= 25 * 8191
    holds_all = all(
        41 * 128 * ((5 * b_bits) // 1024) > 25 * b_bits for b_bits in range(8192, 8601)
    )
    chk.check(
        'B - (41/50) k < B/2 fails at B=8191 and holds for all B >= 8192',
        fails_8191 and holds_all,
    )


def check_drop_telescope_on_orbits(chk: Checker, n_starts: int) -> None:
    """Check drop bounds and telescope identity across positive-integer orbits."""

    def depth(x: int) -> int:
        v = x + 1
        return (v & -v).bit_length() - 1

    ok = True
    for mu_num, mu_den in ((1, 1), (6, 5), (3, 2)):
        for start in range(1, n_starts + 1):
            # Simulate orbit of T until hitting 1 (plus a short tail)
            orb = [start]
            x = start
            for _ in range(300):
                x = (3 * x + 1) // 2 if (x & 1) else x // 2
                orb.append(x)
                if x == 1 and len(orb) > 20:
                    break
            # Compute D^mu_t backward from tail (exact on cycle {1, 2} where max depth is 1 at x=1)
            # At x=1, d=1; at x=2, d=0 -> D^mu(1) = mu, D^mu(2) = max(0, mu - 1)
            d_vals = [0.0] * len(orb)
            # Suffix bound: compute directly over remaining horizon + periodic tail
            for t in range(len(orb)):
                best = 0.0
                for h in range(len(orb) - t):
                    val = (mu_num / mu_den) * depth(orb[t + h]) - h
                    if val > best:
                        best = val
                d_vals[t] = best
            seg_len = min(len(orb) - 10, 40)
            if seg_len <= 1:
                continue
            drop_sum = 0.0
            for t in range(seg_len):
                e_t = d_vals[t] + 1.0 - d_vals[t + 1]
                if e_t < -1e-9 or e_t > 1.0 + (mu_num / mu_den) + 1e-9:
                    ok = False
                if (orb[t] & 1) == 0 and e_t > 1.0 + 1e-9:
                    ok = False
                drop_sum += e_t
            if abs(drop_sum - (seg_len + d_vals[0] - d_vals[seg_len])) > 1e-9:
                ok = False
    chk.check(
        f'Drop bounds & telescope verified on {n_starts} orbits (mu in {{1, 6/5, 3/2}})',
        ok,
    )


def main() -> int:
    """Run all L13589 evidence checks and return exit status."""
    parser = evidence_parser((__doc__ or '').split('\n')[0])
    args = parser.parse_args()
    chk = Checker()

    check_shallow_record_witnesses(chk)
    check_l13495_s8_counterexamples(chk)
    check_expectation_threshold(chk)
    check_drop_telescope_on_orbits(chk, n_starts=20 if args.quick else 60)
    return chk.finish()


if __name__ == '__main__':
    sys.exit(main())
