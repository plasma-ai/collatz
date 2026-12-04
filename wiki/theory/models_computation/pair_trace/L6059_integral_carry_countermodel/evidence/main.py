"""Check the finite identities and first actual-source failure of the carry model.

Run uv run --no-sync python -O evidence/main.py from the claim directory.
Full and quick modes coincide; runtime below one second, memory below 1 GiB.
The infinite construction is proved on the owning page.
"""

from fractions import Fraction as F
from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    previous, partial = 27, F(0)
    corrections, carries, failures = [], [], []
    z = F(2, 3)
    for j in range(512):
        correction = 1 if previous % 2 else 2
        if correction != previous & -previous:
            failures.append(j)
        numerator = 3 * previous + correction
        require(numerator % 2 == 0, 'positive integral carry')
        carry = numerator // 2
        require(carry > 0, 'positive carry')
        partial += correction * z**j
        require(partial + 81 == 2 * carry * z**j, 'exact finite telescope')
        require(3 - 3 * z ** (j + 1) <= partial <= 5, 'real geometric bounds')
        corrections.append(correction)
        carries.append(carry)
        previous = carry
    checker.check(
        'explicit initial corrections',
        corrections[:16] == [1, 1, 2, 2, 2, 2, 2, 2, 1, 1, 1, 2, 1, 2, 1, 2],
    )
    checker.check(
        'explicit initial integral carries',
        carries[:16]
        == [
            41,
            62,
            94,
            142,
            214,
            322,
            484,
            727,
            1091,
            1637,
            2456,
            3685,
            5528,
            8293,
            12440,
            18661,
        ],
    )
    checker.check(
        'first maximal dyadic divisor failure',
        failures[0] == 7
        and carries[6] == 484
        and corrections[7] == 2
        and (484 & -484) == 4,
    )
    positions = [j + c.bit_length() - 1 for j, c in enumerate(corrections)]
    checker.check('repeated apparent odd position', positions[7] == positions[8] == 8)
    checker.check(
        'finite 2-adic residual tends to its tested precision',
        (partial + 81).numerator % 2**512 == 0,
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
