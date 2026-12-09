"""Evidence for L13608: global L13533 Base-2 moment ceiling."""

from __future__ import annotations

from fractions import Fraction

import flint

from tools import Checker, evidence_parser

flint.ctx.prec = 256


def h2_arb(p_val: flint.arb, ln2: flint.arb) -> flint.arb:
    """Return binary entropy H_2(p) in 256-bit arb."""
    return (-p_val * p_val.log() - (1 - p_val) * (1 - p_val).log()) / ln2


def exact_autocorr_int(b_len: int, z_val: Fraction) -> tuple[list[int], int]:
    """Return exact scaled integer cyclic autocorrelation and denominator q^(2b)."""
    n = 1 << b_len
    counts = [0] * n
    for x in range(n):
        cur = x
        ones = 0
        for _ in range(b_len):
            if cur & 1:
                ones += 1
                cur = (3 * cur + 1) >> 1
            else:
                cur >>= 1
        counts[x] = ones
    p_z, q_z = z_val.numerator, z_val.denominator
    weights = [(p_z**c) * (q_z ** (b_len - c)) for c in counts]
    corr = [sum(weights[x] * weights[(x + d) % n] for x in range(n)) for d in range(n)]
    return corr, q_z ** (2 * b_len)


def sk_b2_strict_arb(
    p_val: flint.arb, u_val: flint.arb, ln2: flint.arb
) -> flint.arb | None:
    """Evaluate min((1 - u/2) H_2(p), S^(2,lb)(p; u)) strictly in 256-bit arb."""
    hp = h2_arb(p_val, ln2)
    r_val = flint.arb(2) ** u_val
    rm1 = r_val - 1
    rad = 1 - rm1 * rm1
    if not bool(rad > 0):
        return None
    zk = (1 + rad.sqrt()) / rm1
    zf = p_val / (1 - p_val)
    zd = zf.sqrt()
    if bool(zf < zk):
        val = hp - u_val / 2
    elif bool(zd > zk):
        val = hp / 2
    elif bool(zf > zk) and bool(zd < zk):
        val = (1 + zk * zk).log() / (2 * ln2) - p_val * zk.log() / ln2
    else:
        return None
    triv = (1 - u_val / 2) * hp
    return val.min(triv)


def check_base2_lower_bounds(chk: Checker, quick: bool) -> None:
    """Verify Clause (a) directly against exact rational A_(k,b)(z)."""
    b_list = (1, 2, 4) if quick else (1, 2, 4, 6)
    z_list = (Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2), Fraction(3))
    ok = True
    for b_len in b_list:
        for z_val in z_list:
            corr, den_base = exact_autocorr_int(b_len, z_val)
            for k_ord in (2, 3, 4, 8):
                a_val = Fraction(sum(c**k_ord for c in corr), den_base**k_ord)
                lb_flat = Fraction(1, 1 << (b_len * (k_ord - 1))) * (
                    (1 + z_val) ** (2 * k_ord * b_len)
                )
                lb_diag = (1 + z_val * z_val) ** (k_ord * b_len)
                if a_val < lb_flat or a_val < lb_diag:
                    ok = False
    chk.check(
        f'Clause (a) exact Base-2 flat and diagonal lower bounds for b in {b_list}', ok
    )


def check_global_ceilings(chk: Checker) -> None:
    """Certify Clause (c.1) flat ceiling and Clause (c.2) tilt-kink ceiling in 256-bit arb."""
    ln2 = flint.arb(2).log()
    alpha = flint.arb(3).log() / ln2
    theta = flint.arb(1) / alpha

    # Clause (c.1): closed-form flat ceiling at p1 = 23/40, p2 = 679/1000.
    p1 = flint.arb(23) / flint.arb(40)
    p2 = flint.arb(679) / flint.arb(1000)
    m1 = (p2 - theta) / (p2 - p1)
    m2 = (theta - p1) / (p2 - p1)
    h1 = h2_arb(p1, ln2)
    h2v = h2_arb(p2, ln2)
    lam_star = (
        (flint.arb(1) / 2)
        * (m1 * h1 + m2 * h2v)
        / (2 - m1 * h1 - m2 * alpha * p2 * h2v)
    )
    chk.check(
        'Clause (c.1) profile ordering and lambda^* alpha p_2 < 1/2',
        bool(
            2 * alpha * p1 > 1
            and p1 < theta
            and theta < p2
            and p2 < 1
            and lam_star * alpha * p2 < flint.arb(1) / 2
        ),
    )
    chk.check(
        'Clause (c.1) 2 lambda^* > 922019/1000000',
        bool(2 * lam_star > flint.arb(922019) / flint.arb(1000000)),
    )

    # Clause (c.2): tilt-kink ceiling at p1 = 289/500, p2 = 337/500, lambda_0 = 46145/100000.
    p1b = flint.arb(289) / flint.arb(500)
    p2b = flint.arb(337) / flint.arb(500)
    m1b = (p2b - theta) / (p2b - p1b)
    m2b = (theta - p1b) / (p2b - p1b)
    lam0 = flint.arb(46145) / flint.arb(100000)
    n_sub = 4000
    brackets = [
        (p1b, flint.arb(965) / flint.arb(1000), flint.arb(992) / flint.arb(1000)),
        (p2b, flint.arb(835) / flint.arb(1000), flint.arb(955) / flint.arb(1000)),
    ]
    psis: list[flint.arb] = []
    branches_ok = bool(2 * alpha * p1b > 1 and p1b < theta and theta < p2b and p2b < 1)
    for p_val, a_r, b_r in brackets:
        hp = h2_arb(p_val, ln2)
        if bool(alpha * p_val < 1):
            cp = flint.arb(1)
        elif bool(alpha * p_val > 1):
            cp = alpha * p_val
        else:
            branches_ok = False
            cp = flint.arb(1)
        u_flat = (
            1 + 2 * p_val * (1 - p_val) / (p_val * p_val + (1 - p_val) * (1 - p_val))
        ).log() / ln2
        u_diag = (1 + 2 * (p_val * (1 - p_val)).sqrt()).log() / ln2
        if not bool(a_r < u_flat and u_diag < b_r and b_r < 1):
            branches_ok = False
        if bool(lam0 * cp > flint.arb(1) / 2):
            min_left = hp
        elif bool(lam0 * cp < flint.arb(1) / 2):
            min_left = hp - a_r / 2 + lam0 * cp * a_r
        else:
            branches_ok = False
            min_left = hp
        min_right = hp / 2 + lam0 * cp * b_r
        min_lb = min_left.min(min_right)
        for idx in range(n_sub):
            u_lo = a_r + (b_r - a_r) * idx / n_sub
            u_hi = a_r + (b_r - a_r) * (idx + 1) / n_sub
            s_hi = sk_b2_strict_arb(p_val, u_hi, ln2)
            if s_hi is None:
                branches_ok = False
                break
            cand = s_hi + lam0 * cp * u_lo
            min_lb = min_lb.min(cand)
        psis.append(min_lb)

    phi = m1b * psis[0] + m2b * psis[1]
    margin = phi - 2 * lam0
    chk.check(
        'Clause (c.2) all arb bracket and branch comparisons strictly decidable',
        branches_ok,
    )
    chk.check(
        'Clause (c.2) psi_(lambda_0)(p_1) > 0.9450666709',
        bool(psis[0] > flint.arb('0.9450666709')),
    )
    chk.check(
        'Clause (c.2) psi_(lambda_0)(p_2) > 0.9048737534',
        bool(psis[1] > flint.arb('0.9048737534')),
    )
    chk.check(
        'Clause (c.2) margin > 6.24159e-6', bool(margin > flint.arb('6.24159e-6'))
    )


def main() -> int:
    """Run all L13608 verification checks."""
    args = evidence_parser('L13608 global L13533 Base-2 moment ceiling').parse_args()
    chk = Checker()
    check_base2_lower_bounds(chk, args.quick)
    check_global_ceilings(chk)
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
