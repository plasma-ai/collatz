#!/usr/bin/env python3
"""Evidence for L73 (divisor-lattice structure of {2^n - 3^k}).

What this checks
----------------
Over the grid 1 <= n <= N, 1 <= k <= K (full: N = 40, K = 25; quick:
N = 24, K = 15), for EVERY prime p of EVERY |D| with D = 2^n - 3^k
(complete factorizations, exact arithmetic only):

1. (i)   p is coprime to 6.
2. (ii)  2^n = 3^k (mod p).
3. (iii) lattice index: the fundamental-domain point count
         #{(u, v) in [0, ord_p 2) x [0, ord_p 3) : 2^u 3^v = 1 (mod p)}
         equals gcd(ord_p 2, ord_p 3) — equivalent to
         [Z^2 : L_p] = lcm(ord_p 2, ord_p 3), since the count times
         the index is ord_p(2) * ord_p(3). Run wherever
         ord_p(2) * ord_p(3) <= 2 * 10^5.
4. (iv)  lattice membership both ways on a 3 x 3 exponent patch: for
         0 <= da, db <= 2, p | 2^(n+da) - 3^(k+db) iff
         2^(n+da) * 3^(-(k+db)) = 1 (mod p).
5. (v)   ord-link: ord_p(2)/gcd(n, ord_p 2) = ord_p(3)/gcd(k, ord_p 3).
6. (vi)  Legendre constraint (2|p)^n = (3|p)^k, and the parity case
         table: n even & k odd => p = +-1 (mod 12); n odd & k even =>
         p = +-1 (mod 8); n odd & k odd => p = +-1, +-5 (mod 24).

Failures are counted per part and reported as one named check per part
(a failing check names the first offending (n, k, p)). A witness leg
pins the smallest nontrivial case (p = 5 | 2^3 - 3^1: both orders 4,
domain count 4 = gcd, index lcm = 4 = |<2,3>| = |F_5^*|).

Exact arithmetic only (integers throughout). Deterministic.
Runtime: well under a second in both modes (--quick ~0.1 s, full ~0.2 s).
"""

import sys
from math import gcd
from pathlib import Path

from tools import Checker, evidence_parser

sys.path.insert(0, str(Path(__file__).resolve().parent / 'util'))
from ntheory import factorize, legendre, mult_order  # noqa: E402

INDEX_COUNT_CAP = 200_000


def domain_count(p: int, a: int, b: int) -> int:
    """#{(u, v) in [0, a) x [0, b) : 2^u 3^v = 1 (mod p)}, meet-in-middle."""
    seen = set()
    t = 1
    for _ in range(b):
        seen.add(t)
        t = t * 3 % p
    inv2 = pow(2, p - 2, p)
    cnt = 0
    t = 1
    for _ in range(a):
        # 2^u 3^v = 1 (mod p)  <=>  3^v = 2^(-u) (mod p)
        if t in seen:
            cnt += 1
        t = t * inv2 % p
    return cnt


def main() -> int:
    arguments = evidence_parser(
        'Verify L73: lattice, order, and quadratic-residue structure of '
        'the primes of 2^n - 3^k over a full factorization grid.',
    ).parse_args()
    nmax, kmax = (24, 15) if arguments.quick else (40, 25)
    checker = Checker()

    parts = ('i', 'ii', 'iii', 'iv', 'v', 'vi')
    fails: dict[str, tuple | None] = dict.fromkeys(parts)
    counts: dict[str, int] = dict.fromkeys(parts, 0)

    def record(part: str, ok: bool, where: tuple) -> None:
        counts[part] += 1
        if not ok and fails[part] is None:
            fails[part] = where

    for n in range(1, nmax + 1):
        for k in range(1, kmax + 1):
            D = 2**n - 3**k
            if abs(D) == 1:
                continue
            for p in factorize(abs(D)):
                record('i', p not in (2, 3), (n, k, p))
                record('ii', pow(2, n, p) == pow(3, k, p), (n, k, p))
                fp1 = factorize(p - 1)
                a = mult_order(2, p, fp1)
                b = mult_order(3, p, fp1)
                record('v', a // gcd(n, a) == b // gcd(k, b), (n, k, p))
                if a * b <= INDEX_COUNT_CAP:
                    record('iii', domain_count(p, a, b) == gcd(a, b),
                           (n, k, p))
                ok_iv = True
                for da in range(3):
                    for db in range(3):
                        lhs = (2**(n + da) - 3**(k + db)) % p == 0
                        rhs = pow(2, n + da, p) * pow(
                            pow(3, k + db, p), p - 2, p) % p == 1
                        ok_iv = ok_iv and (lhs == rhs)
                record('iv', ok_iv, (n, k, p))
                l2, l3 = legendre(2, p), legendre(3, p)
                ok_vi = l2**n == l3**k
                if n % 2 == 0 and k % 2 == 1:
                    ok_vi = ok_vi and l3 == 1 and p % 12 in (1, 11)
                if n % 2 == 1 and k % 2 == 0:
                    ok_vi = ok_vi and l2 == 1 and p % 8 in (1, 7)
                if n % 2 == 1 and k % 2 == 1:
                    ok_vi = ok_vi and l2 == l3 and p % 24 in (1, 5, 19, 23)
                record('vi', ok_vi, (n, k, p))

    names = {
        'i': '(i) every prime of every D is coprime to 6',
        'ii': '(ii) 2^n = 3^k (mod p) at every prime',
        'iii': '(iii) lattice index = lcm of orders '
               '(fundamental-domain count)',
        'iv': '(iv) p | 2^a - 3^b iff (a, -b) in L_p (3x3 patches)',
        'v': '(v) ord-link at every prime',
        'vi': '(vi) Legendre constraint + parity case table',
    }
    for part, name in names.items():
        checker.check(
            f'{name} [{counts[part]} instances]',
            fails[part] is None,
            f'first failure at (n, k, p) = {fails[part]}',
        )

    # witness leg: p = 5 divides 2^3 - 3 = 5; ord_5(2) = ord_5(3) = 4,
    # so the domain count must be gcd = 4 and the index lcm = 4 = p - 1.
    fp1 = factorize(4)
    checker.check(
        'witness p = 5: orders (4, 4), domain count 4, index 4 = |F_5^*|',
        mult_order(2, 5, fp1) == 4 and mult_order(3, 5, fp1) == 4
        and domain_count(5, 4, 4) == 4,
    )

    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
