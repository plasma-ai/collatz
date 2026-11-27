"""Exact finite author diagnostics for L1131 and its research controls.

Full domain: 1334 roots y<=2000 prime to three; balanced prefix lengths
4,8,16,32,64; six affine cycles; one integer observation-kernel witness.
Uses integers, Fraction and tools.Checker, writes nothing, and normally takes
seconds or less. There is no quick mode. The infinite statements rely on
written proofs. From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1131_finite_depth_cycle_quotient_obstruction/evidence/main.py
"""

from fractions import Fraction

from tools import Checker, evidence_parser

checker = Checker(quiet=True)


def t(n, multiplier=3, offset=1):
    return n // 2 if n % 2 == 0 else (multiplier * n + offset) // 2


def check(ok, message):
    if not checker.check(message, bool(ok)):
        raise ValueError(message)


def iterate(n, count):
    for _ in range(count):
        n = t(n)
    return n


def run():
    predecessors = {}
    checked = 0
    for y in range(1, 2001):
        if y % 3 == 0:
            continue
        choices = (1, 3) if y % 3 == 2 else (2, 4)
        a = next(a for a in choices if 2**a * y % 9 != 1)
        numerator = 2**a * y - 1
        check(numerator % 3 == 0, "nonintegral predecessor")
        x = numerator // 3
        p, q = 16 * y, 2 ** (4 - a) * x
        check(x % 2 == 1 and x % 3 != 0, "wrong odd predecessor")
        check(p != q and p > y and q > y, "invalid two-branch set")
        for z in (p, q):
            check(z % 3 != 0 and iterate(z, 4) == y, "wrong four-step image")
            check(z not in predecessors, "cross-root collision")
            predecessors[z] = y
        checked += 1

    check(checked == 1334, "complete declared root domain")

    for length in (4, 8, 16, 32, 64):
        counts = []
        count = 0
        for j in range(length + 1):
            while 3 ** (count + 1) <= 2**j:
                count += 1
            counts.append(count)
        word = [counts[j + 1] - counts[j] for j in range(length)]
        residue = 0
        for j, bit in enumerate(word):
            if iterate(residue, j) % 2 != bit:
                residue += 2**j
            check(iterate(residue, j) % 2 == bit, "parity lifting failed")
        start = residue + 2**length * (2 ** (2 * length) + 1)
        orbit = [start]
        for bit in word:
            check(orbit[-1] % 2 == bit, "literal parity failed")
            orbit.append(t(orbit[-1]))
        check(len(set(orbit)) == length + 1, "balanced path collision")
        check(all(start < 3 * n and n <= 2 * start for n in orbit),
              "balanced path escaped comparison interval")

    controls = ((3, -1, (1,)), (3, -1, (5, 7, 10)),
                (3, -1, (17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34)),
                (5, 1, (1, 3, 8, 4, 2)),
                (5, 1, (13, 33, 83, 208, 104, 52, 26)),
                (5, 1, (17, 43, 108, 54, 27, 68, 34)))
    for multiplier, offset, cycle in controls:
        check(all(t(n, multiplier, offset) == cycle[(i + 1) % len(cycle)]
                  for i, n in enumerate(cycle)), "affine control failed")
    mu = sum(Fraction(1, 2**n) for n in (5, 7, 10))
    check(mu == Fraction(41, 1024), "wrong cycle moment")
    check(512 * mu - 41 * Fraction(1, 2) == 0,
          "observation-kernel control failed")
    print(f"Coverage: {checked} inverse roots, five exact balanced prefixes, "
          "six affine cycles, and the integer observation-kernel control.")


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    try:
        run()
    except ValueError as error:
        checker.check("construction failed", False, str(error))
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
