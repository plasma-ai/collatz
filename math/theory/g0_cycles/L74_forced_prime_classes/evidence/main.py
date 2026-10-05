#!/usr/bin/env python3
"""Evidence for L74 (forced prime classes of 2^n - 3^k, n >= 3).

What this checks
----------------
Over the grid 3 <= n <= N, 1 <= k <= K (full: N = 40, K = 25; quick:
N = 24, K = 15), with complete factorizations of every |D|,
D = 2^n - 3^k:

1. (i)   D = 5/7 (mod 8) by parity of k and D = (-1)^n (mod 3), every
         pair.
2. (ii)  D > 0 is never a perfect square (exact isqrt).
3. (iii) positive side: some p != 1 (mod 8) always; k odd: some
         p = +-3 (mod 8); k even: some p = 3 (mod 4); n odd: some
         p = 2 (mod 3).
4. (iv)  cousin side (D < 0, |D| > 1): |D| = 3/1 (mod 8) by parity of
         k; k odd: some p = +-3 (mod 8); n even: some p = 2 (mod 3) —
         i.e. every guaranteed cell of the sign x parity forcing table
         holds at every grid pair it covers.
5. Witnesses: 3^4 - 2^3 = 73 is prime and = 1 (mod 24) — the total
   escape cell (k even, n odd) is realized; 3^4 - 2^4 = 65 = 5 * 13
   with 5 = 2 (mod 3) — the cousin mod-3 forcing at n even fires.
6. Negative-cycle fixtures: (n, k) = (3, 2) gives D = -1 (vacuous);
   (11, 7) gives |D| = 139, prime, = 3 (mod 8) (k-odd forced class
   present); (1, 1) is below the n >= 3 scope (D = -1 there anyway).

Failures are counted per part and reported as one named check per part
(a failing check names the first offending (n, k)).

Exact arithmetic only (integers throughout). Deterministic.
Runtime: well under a second in both modes (--quick ~0.1 s, full ~0.2 s).
"""

import sys
from math import isqrt
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from ntheory import factorize, is_prime  # noqa: E402


def main() -> int:
    arguments = evidence_parser(
        'Verify L74: residue profile, non-squareness, and the full '
        'sign x parity prime-class forcing table of 2^n - 3^k, n >= 3.',
    ).parse_args()
    nmax, kmax = (24, 15) if arguments.quick else (40, 25)
    checker = Checker()

    parts = ('i', 'ii', 'iii', 'iv')
    fails: dict[str, tuple | None] = dict.fromkeys(parts)
    counts: dict[str, int] = dict.fromkeys(parts, 0)

    def record(part: str, ok: bool, where: tuple) -> None:
        counts[part] += 1
        if not ok and fails[part] is None:
            fails[part] = where

    for n in range(3, nmax + 1):
        for k in range(1, kmax + 1):
            D = 2**n - 3**k
            ok_i = (D % 8 == (5 if k % 2 else 7)
                    and D % 3 == (2 if n % 2 else 1))
            record('i', ok_i, (n, k))
            if abs(D) == 1:
                continue
            primes = list(factorize(abs(D)))
            if D > 0:
                record('ii', isqrt(D) ** 2 != D, (n, k))
                ok_iii = any(p % 8 != 1 for p in primes)
                if k % 2 == 1:
                    ok_iii = ok_iii and any(p % 8 in (3, 5) for p in primes)
                else:
                    ok_iii = ok_iii and any(p % 4 == 3 for p in primes)
                if n % 2 == 1:
                    ok_iii = ok_iii and any(p % 3 == 2 for p in primes)
                record('iii', ok_iii, (n, k))
            else:
                ok_iv = abs(D) % 8 == (3 if k % 2 else 1)
                if k % 2 == 1:
                    ok_iv = ok_iv and any(p % 8 in (3, 5) for p in primes)
                if n % 2 == 0:
                    ok_iv = ok_iv and any(p % 3 == 2 for p in primes)
                record('iv', ok_iv, (n, k))

    names = {
        'i': '(i) D = 5/7 (mod 8) by k-parity and (-1)^n (mod 3)',
        'ii': '(ii) positive D is never a perfect square',
        'iii': '(iii) positive-side forced classes (all table cells)',
        'iv': '(iv) cousin-side forced classes (all guaranteed cells)',
    }
    for part, name in names.items():
        checker.check(
            f'{name} [{counts[part]} instances]',
            fails[part] is None,
            f'first failure at (n, k) = {fails[part]}',
        )

    # witness legs: the total escape cell and the cousin mod-3 firing.
    checker.check(
        'witness 73 = 3^4 - 2^3: prime, = 1 (mod 24) — total escape '
        'cell (k even, n odd) realized',
        3**4 - 2**3 == 73 and is_prime(73) and 73 % 24 == 1,
    )
    checker.check(
        'witness 65 = 3^4 - 2^4 = 5 * 13 with 5 = 2 (mod 3) — cousin '
        'mod-3 forcing at n even fires',
        3**4 - 2**4 == 65 and factorize(65) == {5: 1, 13: 1}
        and 5 % 3 == 2,
    )

    # negative-cycle fixtures (instance data, no inference).
    checker.check(
        'fixture -5 cycle (n, k) = (3, 2): D = -1, vacuous',
        2**3 - 3**2 == -1,
    )
    checker.check(
        'fixture -17 cycle (n, k) = (11, 7): |D| = 139, prime, '
        '= 3 (mod 8)',
        3**7 - 2**11 == 139 and is_prime(139) and 139 % 8 == 3,
    )
    checker.check(
        'fixture -1 cycle (n, k) = (1, 1): below n >= 3 scope '
        '(D = -1 there)',
        2**1 - 3**1 == -1,
    )

    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
