"""Exact constants for L11233's bounded-source binary-GE exclusion.

Run from the repository root with uv run --no-sync python and this path.
Domain: p=243, q=128, A=150, B=1000, centered source ceiling 10^100.
Arithmetic: Python integers. Dependency: the shared tools package.
Runtime: a few seconds or less. No external data or private paths.
The proof supplies the interval concavity and all-source implication;
these checks certify the exact comparisons it consumes, not an orbit census.
"""

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker()
    p, q, a, b = 243, 128, 150, 1000
    ceiling = 10**100
    check.check("geometric endpoint norm factor", 3*p*p > 4*q*q)
    for j in (a, b):
        check.check(
            f"row-space forcing at J={j}",
            q**(4*j+2) > 4*(ceiling+1)**2*p**(2*j+2)*(j+2)**j,
        )
    check.check(
        "endpoint representation contradicts positive growth",
        106*p**(b-2*a) > 107*q**(b-2*a)*a**(1+a//2),
    )
    check.check("324-bit roots lie below the centered ceiling", 230*2**324 < ceiling)
    return check.finish()


if __name__ == "__main__":
    raise SystemExit(main())
