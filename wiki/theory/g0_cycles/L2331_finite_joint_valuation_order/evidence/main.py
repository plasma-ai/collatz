# evidence: manual
"""Height-modulus seed-orbit certificates for constant-height sources.

Checked clauses.
  orders    Complete denominator domain 5<=d<=100000 prime to six;
            Lambda(d)<=ord_d(2)<=h_prop(d), with named witness rows.
            Quick restricts the domain to d<=20000.
  scaling   For odd n and odd h, h*S(n) lies in S(hn) with valuations and the
            eligibility test preserved, on every pair with n,h odd, n>=5,
            h<=15 and hn<=6000; hence Lambda(n)<=Lambda(hn) there.
  python    Lambda(N'_H)<=H, with the exact listed values, for 1<=H<=24
            (quick: H<=18), N'_H the three-free part of 2^H-1, by complete
            closure of S(N'_H) in Python integers.
  controls  S(7)={1,5,11}; the local transition -67 -> 13 at H=3 is eligible
            but 67 is not in S(7); the height-31 reversal vertex
            715827883=(2^31+1)/3 has valuation 32 and output 1.
  size      The size-only bound max S(N'_H) < N'_H(2^(H+1)-3)/9 fails at H=13.
  compiled  Lambda(N'_H)<=H with the listed values for 25<=H<=38, and
            Lambda(616318177)=17, by the C helper assets/seed_orbit.c; the
            size-only bound also fails at H=33. Omitted under --quick.

Arithmetic: Python integers; the helper uses unsigned 128-bit integers with an
explicit overflow refusal, a bitmap of visited odd vertices prime to 3 below
2^bits and an excursion cap that fails without a conclusion. Termination of
every seed walk at a visited vertex certifies that S is finite and that every
vertex was tested. Requires a C compiler with __int128 for the compiled leg;
sequential, about fifteen minutes and at most 1.5 GiB through H=36 and
616318177, then about forty minutes and 3 GiB for H=37 and H=38. The finite certificate reaches the constant-height
exclusion only through the reduction theorem on the owning claim page.

Run: uv run --no-sync python -O <this path> [--quick]
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

checker = Checker()

ODD = {3: 3, 5: 4, 7: 5, 9: 7, 11: 7, 13: 9, 15: 10, 17: 10, 19: 10, 21: 13,
       23: 13, 25: 14, 27: 15, 29: 18, 31: 18, 33: 17, 35: 19, 37: 23}
EVEN = {4: -1, 6: 3, 8: 4, 10: 6, 12: 6, 14: 7, 16: 9, 18: 9, 20: 11, 22: 12,
        24: 12, 26: 13, 28: 15, 30: 17, 32: 16, 34: 18, 36: 17, 38: 20}
EXPECTED = {1: -1, 2: -1, **ODD, **EVEN}


def v2(n: int) -> int:
    """2-adic valuation of a positive integer."""
    return (n & -n).bit_length() - 1


def three_free(height: int) -> int:
    """Three-free part of 2^height-1."""
    n = (1 << height) - 1
    while n % 3 == 0:
        n //= 3
    return n


def seed_orbits(n: int) -> tuple[set[int], int, int]:
    """Closed S(n) with its Lambda and largest vertex; refuses an exhausted cap."""
    seen: set[int] = set()
    lam, top = -1, 0
    for v in range(1, (n - 1) // 3 + 1, 2):
        y = (n - 3 * v) >> v2(n - 3 * v)
        while y not in seen:
            seen.add(y)
            if len(seen) > 5 * 10**7:
                raise RuntimeError('vertex cap exhausted')
            top = max(top, y)
            num = 3 * y + n
            e = v2(num)
            if 3 * (num >> e) >= n:
                lam = max(lam, e)
            y = num >> e
    closed = all((3 * y + n) >> v2(3 * y + n) in seen for y in seen)
    if not closed:
        raise RuntimeError('closure failed')
    return seen, lam, top


def scaling() -> None:
    """Lemma S on every small pair."""
    cache: dict[int, tuple[set[int], int, int]] = {}

    def get(n: int) -> tuple[set[int], int, int]:
        if n not in cache:
            cache[n] = seed_orbits(n)
        return cache[n]

    pairs = 0
    for n in range(5, 6001, 2):
        for h in range(3, 16, 2):
            if h * n > 6000:
                break
            small, lam_small, _ = get(n)
            big, lam_big, _ = get(h * n)
            ok = all(h * y in big for y in small) and lam_small <= lam_big
            if not ok:
                checker.check(f'scaling n={n} h={h}', False)
                return
            pairs += 1
    checker.check(f'scaling: {pairs} pairs, inclusion and Lambda monotone', pairs > 0)


def python_heights(limit: int) -> None:
    """Exact Lambda of the height modulus for small heights."""
    for height in range(1, limit + 1):
        _, lam, _ = seed_orbits(three_free(height))
        checker.check(f'H={height}: Lambda(N\'_H)={lam} <= H', lam == EXPECTED[height] and lam <= height)


def controls() -> None:
    """Local and difference-only controls."""
    seen, lam, _ = seed_orbits(7)
    checker.check('S(7) = {1,5,11}, Lambda(7) = 3', seen == {1, 5, 11} and lam == 3)
    num = 3 * 67 + 7
    checker.check('-67 -> 13 eligible at H=3 but not seed-reachable',
                  v2(num) == 4 and num >> 4 == 13 and 3 * 13 >= 7 and 67 not in seen)
    n = (1 << 31) - 1
    r = ((1 << 31) + 1) // 3
    checker.check('H31 reversal vertex (2^31+1)/3: valuation 32, output 1',
                  r == 715827883 and 3 * r + n == 1 << 32)


def size_only() -> None:
    """The size-only replacement fails at height 13."""
    n = three_free(13)
    _, _, top = seed_orbits(n)
    checker.check('H=13: max S exceeds the eligible size', top == 1477515887 and 9 * top > n * ((1 << 14) - 3))


def compiled() -> None:
    """C helper for heights 25-36 and the H37 bucket denominator."""
    local = Path(__file__).resolve().parent
    output = local / 'output'
    output.mkdir(exist_ok=True)
    jobs = [(h, three_free(h), EXPECTED[h]) for h in range(25, 37)]
    jobs.append((37, 616318177, 17))
    jobs += [(h, three_free(h), EXPECTED[h]) for h in (37, 38)]
    with TemporaryDirectory(dir=output) as folder:
        binary = Path(folder) / 'seed_orbit'
        subprocess.run(['cc', '-O2', str(local / 'assets' / 'seed_orbit.c'), '-o', str(binary)], check=True)
        for height, n, lam in jobs:
            bits = min(36 if n.bit_length() > 35 else 35, max(20, n.bit_length() + 2))
            result = subprocess.run([str(binary), str(n), str(bits)], check=True,
                                    capture_output=True, text=True)
            print(result.stdout, end='', flush=True)
            match = re.search(r'Lambda=(-?\d+) .* ymax=(\d+)', result.stdout)
            got = int(match.group(1)) if match else None
            checker.check(f'H={height} d={n}: Lambda={got} <= {height}', got == lam and lam <= height)
            if n == 616318177 and match:
                checker.check('guarded denominator maximum vertex', int(match.group(2)) == 813986008598510213)
            if height in (37, 38) and n == three_free(height) and match:
                checker.check('large height maximum vertex', int(match.group(2)) == {37: 31678083673404717725819, 38: 1574533614806688931553}[height])
            if height == 33 and match:
                top = int(match.group(2))
                checker.check('H=33: max S exceeds the eligible size', 9 * top > n * ((1 << 34) - 3))


def order2(d: int) -> int:
    """Exact multiplicative order for an odd denominator."""
    x, order = 2 % d, 1
    while x != 1:
        x = 2 * x % d
        order += 1
    return order


def orders(quick: bool) -> None:
    """Recompute all seed sets and compare the order on the declared domain."""
    limit = 20000 if quick else 100000
    count, max_lambda, first = 0, -1, None
    named = {}
    for d in range(5, limit + 1, 2):
        if d % 3 == 0:
            continue
        seen, lam, top = seed_orbits(d)
        order = order2(d)
        proper = 2 * order if (1 << order) - 1 == d else order
        if not lam <= order <= proper:
            raise RuntimeError(f'order comparison failed at d={d}, Lambda={lam}')
        count += 1
        if lam > max_lambda:
            max_lambda, first = lam, d
        if d in (3949, 4933, 26777):
            named[d] = (lam, order, top)
        if count % 5000 == 0:
            print(f'closed denominators: {count}, through {d}', flush=True)
    checker.check('complete denominator domain', count == (6666 if quick else 33332))
    checker.check('domain maximum and first witness',
                  (max_lambda, first) == ((13, 4933) if quick else (16, 26777)))
    expected = {3949: (10, 1790, 6372904817), 4933: (13, 4932, 9225173),
                26777: (16, 3347, 1229580169)}
    checker.check('named denominator rows', all(named[d] == row for d, row in expected.items() if d <= limit))
    checker.check('guarded denominator has order 37',
                  pow(2, 37, 616318177) == 1 and 2 % 616318177 != 1)


def main() -> int:
    """Run the selected legs."""
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('Reduced coverage: denominators through 20000; Python heights through 18; no compiled leg', flush=True)
    orders(args.quick)
    scaling()
    python_heights(18 if args.quick else 24)
    controls()
    size_only()
    if not args.quick:
        compiled()
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
