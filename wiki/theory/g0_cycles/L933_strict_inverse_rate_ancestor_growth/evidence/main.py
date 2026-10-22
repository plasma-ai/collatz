"""Finite entry, exact path identities and constants for L933.

From the repository root run uv run --no-sync python followed by this path.
Default and --quick agree. Follow every odd start at most 199999 under the
odd map U to one, failing on a repeated value or the step cap (part (f)).
For every odd start at most 4001 and every prefix of its path to one, check
the exact telescoping identity (1) of the proof in rational arithmetic and
the product bound (2) through its sixth power against the rational lower
bound 7389/1000 for e^2. As a negative control, check that the periodic
root one violates (2). Check the normalization and the exponent identity
(4) of part (e), the threshold choices of part (d), and the cycle fence
(3), with 80-digit decimal arithmetic or exact rationals. No output files,
external data, cached success or floating point. Expected runtime: a few
seconds. The unbounded conclusions use the proof.
"""

from __future__ import annotations

from decimal import Decimal, getcontext
from fractions import Fraction

from tools import Checker, evidence_parser


E_SQUARED_LOWER = Fraction(7389, 1000)


def odd_step(n: int) -> tuple[int, int]:
    """Return the literal positive odd step and its full exponent."""
    if n < 1 or n % 2 != 1:
        raise ValueError('The input is not a positive odd integer')
    value = 3*n + 1
    exponent = (value & -value).bit_length() - 1
    return value >> exponent, exponent


def path_to_one(start: int, cap: int) -> list[tuple[int, int]]:
    """Return the odd path from start to one as (value, exponent) pairs."""
    path, seen, n = [], set(), start
    while n != 1:
        if len(path) >= cap or n in seen:
            raise ValueError('The start did not reach one within the cap')
        seen.add(n)
        parent, exponent = odd_step(n)
        path.append((n, exponent))
        n = parent
    return path


def finite_entry(limit: int, cap: int) -> int:
    """Count the odd starts at most limit that reach one."""
    reached = 0
    for start in range(1, limit + 1, 2):
        path_to_one(start, cap)
        reached += 1
    return reached


def identity_checks(limit: int, cap: int) -> tuple[int, int, int]:
    """Check (1) and (2) on every prefix of every path from starts at most limit."""
    prefixes = identity_failures = bound_failures = 0
    for start in range(1, limit + 1, 2):
        path = path_to_one(start, cap)
        weight, product = Fraction(1), Fraction(1)
        for m, (value, exponent) in enumerate(path, start=1):
            weight *= Fraction(3, 2**exponent)
            product *= 1 + Fraction(1, 3*value)
            root = path[m][0] if m < len(path) else 1
            prefixes += 1
            if weight != Fraction(root, start) / product:
                identity_failures += 1
            if product**6 > E_SQUARED_LOWER * (2*m + 1):
                bound_failures += 1
    return prefixes, identity_failures, bound_failures


def constants() -> dict[str, Decimal]:
    """Return the part (e) constants at 80 digits."""
    getcontext().prec = 80
    ln2, ln3 = Decimal(2).ln(), Decimal(3).ln()
    p = ln2 / (ln3 + Decimal(1) / 600000)
    b = 1 - p
    sigma = -b.ln() / ln2
    lam = 3 * p * (Decimal(2) / 3) ** sigma
    beta = lam.ln() / ln3
    alpha = 1 + (p * p.ln() + b * b.ln()) / (p * ln3)
    return {'ln2': ln2, 'ln3': ln3, 'p': p, 'b': b, 'sigma': sigma,
            'lam': lam, 'beta': beta, 'alpha': alpha}


def main() -> int:
    """Run the finite checks of L933."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    cap = 10000

    # part (f): finite entry through 200000
    checks.check('every odd start at most 199999 reaches one under U (100000 starts)',
                 finite_entry(199999, cap) == 100000)

    # part (a): exact telescoping identity and the distinct-value product bound
    prefixes, identity_failures, bound_failures = identity_checks(4001, cap)
    checks.check('identity (1) holds exactly on every prefix of every path from starts <= 4001',
                 prefixes > 0 and identity_failures == 0, f'{identity_failures} of {prefixes}')
    checks.check('product bound (2) holds on every such nonperiodic path prefix',
                 bound_failures == 0, f'{bound_failures} of {prefixes}')

    # negative control: the periodic root one violates (2)
    checks.check('the self-loop at one exceeds bound (2), so (a) needs a nonperiodic root',
                 all(Fraction(4, 3)**(6*m) > Fraction(739, 100) * (2*m + 1)
                     for m in range(3, 200))
                 and Fraction(4, 3)**12 < E_SQUARED_LOWER * 5)

    # part (e): normalization, sigma_*>1 and the exponent identity (4)
    c = constants()
    tolerance = Decimal(10) ** -70
    checks.check('P=Lambda_* T_sigma_*: 3p b^(a-1)=Lambda_*(3/2^a)^sigma_* for a=1..40',
                 all(abs(3*c['p']*c['b']**(a-1) - c['lam']*(Decimal(3)/2**a)**c['sigma'])
                     < tolerance for a in range(1, 41)))
    checks.check('p_*>1/2 and sigma_*>1',
                 c['p'] > Decimal('0.5') and c['sigma'] > 1)
    checks.check('identity (4): beta_*-alpha_*=sigma_*/(600000 ln 3)',
                 abs(c['beta'] - c['alpha'] - c['sigma'] / (600000*c['ln3'])) < tolerance)
    ratio = c['sigma'] / (c['sigma'] - 1)
    checks.check('the converse threshold factor sigma_*/(sigma_*-1) lies in (3.28,3.29)',
                 Decimal('3.28') < ratio < Decimal('3.29'), str(ratio))

    # part (d): the parameter choice and the cycle fence (3)
    eta = Fraction(1, 500000)
    u = eta / (eta - Fraction(1, 600000)) + 1
    checks.check('a sample eta_0 above 1/600000 yields u>1 and d=(u-1)eta_0>u/600000',
                 u > 1 and (u - 1)*eta > u / 600000)
    checks.check('cycle fence: 1/(3x)<=1/600003<1/600000 for every odd x>=200001',
                 Fraction(1, 3*200001) == Fraction(1, 600003)
                 and Fraction(1, 600003) < Fraction(1, 600000))
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
