"""Finite exact controls for run-end reconstruction; no divergent witnesses.

Run from the repository root with ``uv run --no-sync python <this path>``.
Full and quick modes have the same small domain, use stdlib and tools,
take a few seconds, and write no files. Checks cover actual carries,
compression and denominators, finite odd-denominator height minima,
and the specified convergent pd controls. Infinite preservation is open.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser


def step(x: int) -> int:
    """Execute one positive shortcut step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x: int) -> int:
    """Return the exact two-adic depth of x+1."""
    u = x + 1
    return (u & -u).bit_length() - 1


def residue(n: int, m: int) -> int:
    """Compute the marker residue from literal iteration, including lookahead."""
    x, carry, count = n, 0, 0
    for t in range(m):
        nx = step(x)
        b = (x % 2) * (1 - nx % 2)
        carry = 3**b * carry + b * 2**t
        count += b
        x = nx
    modulus = 2**m
    return -carry * pow(3**count, -1, modulus) % modulus


def rational_residue(z: Fraction, m: int) -> int:
    """Reduce a fraction with odd denominator at the requested precision."""
    return z.numerator * pow(z.denominator, -1, 2**m) % 2**m


def marker_value(n: int) -> tuple[Fraction, list[int]]:
    """Evaluate only after an actual path reaches 1; exhausted limits fail."""
    xs = [n]
    while xs[-1] != 1 and len(xs) < 10000:
        xs.append(step(xs[-1]))
    if xs[-1] != 1:
        raise RuntimeError('convergent control did not reach 1 within its limit')
    z = Fraction(1)
    for x, nx in reversed(list(pairwise(xs))):
        b = (x % 2) * (1 - nx % 2)
        z = (2 * z - b) / 3**b
    return z, xs


def shortest_odd(h: int, m: int) -> tuple[int, int, int]:
    """Exact infinity-norm minimum: q above the incumbent cannot improve it."""
    modulus = 2**m
    best = (modulus, h, 1)
    q = 1
    while q <= best[0]:
        a = h * q % modulus
        if 2 * a > modulus:
            a -= modulus
        height = max(abs(a), q)
        if height < best[0]:
            best = (height, a, q)
        q += 2
    return best


def check_carries(checks: Checker) -> None:
    """Compare both carries and the lattice update with literal orbits."""
    affine = defect = denominator = lattice = True
    for n in range(1, 128):
        x = n
        c = marked = odds = runs = 0
        h = 0
        for t in range(49):
            modulus = 2**t
            e = odds - runs
            d = c - 3**e * marked
            p = Fraction(modulus * x - 3**e * marked, 3**odds)
            affine &= modulus * x == 3**odds * n + c and c >= marked
            affine &= p == n + Fraction(d, 3**odds)
            lattice &= rational_residue(p, t) == h
            if e > 0 and x % 3:
                denominator &= p.denominator == 3**odds
            if runs:
                denominator &= marked % 3 != 0
            nx = step(x)
            w, b = x % 2, (x % 2) * (1 - nx % 2)
            nc = 3**w * c + w * modulus
            nm = 3**b * marked + b * modulus
            no, nr = odds + w, runs + b
            nd = nc - 3**(no - nr) * nm
            expected = (d if not w else 3 * d + modulus if not b
                        else 3 * d + (1 - 3**e) * modulus)
            defect &= nd == expected
            nh = -nm * pow(3**nr, -1, 2 * modulus) % (2 * modulus)
            epsilon = (nh - h) // modulus
            lattice &= nh % modulus == h and epsilon in (0, 1)
            for q in range(1, 8, 2):
                for k in range(-2, 3):
                    a = h * q + k * modulus
                    lattice &= ((a - nh * q) % (2 * modulus) == 0) == (
                        (k - epsilon * q) % 2 == 0)
            c, marked, odds, runs, x, h = nc, nm, no, nr, nx, nh
    checks.check('actual paired carries and their rational reconstructions', affine)
    checks.check('full accumulated defect, including run-end subtraction', defect)
    checks.check('uncancelled original denominator under its exact guard', denominator)
    checks.check('compatible residues and index-two lattice update', lattice)


def check_compression(checks: Checker) -> None:
    """Check the run formula against literal steps and marker residues."""
    compression = splice = True
    for n in range(1, 512, 2):
        d = depth(n)
        x = n
        for _ in range(d):
            compression &= x % 2 == 1
            x = step(x)
        compression &= x % 2 == 0
        g = 0
        while x % 2 == 0:
            x = step(x)
            g += 1
        u = (n + 1) // 2**d
        compression &= 2**g * x == 3**d * u - 1
        p = Fraction(2**(d + g) * x - 2**(d - 1), 3)
        splice &= p == 3**(d - 1) * (n + 1) - 2**(d - 1)
        for m in (1, 4, 8, 16, 24):
            compression &= (
                3 * residue(n, m) - 2**(d + g) * residue(x, m)
                + 2**(d - 1)) % 2**m == 0
    checks.check('literal maximal run and following even gap compression', compression)
    checks.check('one-block integer splice retains its tripling factor', splice)


def check_rational_controls(checks: Checker) -> None:
    """Evaluate convergent controls and their distinct-seed denominator tower."""
    rational = intertwining = True
    values: dict[int, Fraction] = {}
    for n in (1, 3, 5, 7, 9, 27, 31, 37, 63, 127, 255):
        z, _ = marker_value(n)
        values[n] = z
        for m in (1, 2, 4, 8, 16, 32, 64):
            rational &= rational_residue(z, m) == residue(n, m)
        nx = step(n)
        nz, _ = marker_value(nx)
        b = (n % 2) * (1 - nx % 2)
        intertwining &= nz == (3**b * z + b) / 2
    rational &= [values[n] for n in (3, 7, 9, 37)] == [
        Fraction(10), Fraction(68), Fraction(271, 3), Fraction(1087, 3)]
    checks.check('specified convergent marker values and actual residues', rational)
    checks.check('exact intertwining on the convergent controls', intertwining)

    tower = True
    n, z = 37, Fraction(1087, 3)
    for j in range(1, 8):
        tower &= z.denominator == 3**j and marker_value(n)[0] == z
        choices = [k for k in range(1, 7)
                   if (2**(k + 1) * n - 1) % 3 == 0
                   and ((2**(k + 1) * n - 1) // 3) % 3 != 0]
        if not choices:
            raise RuntimeError('denominator-tower predecessor is missing')
        k = choices[0]
        new_n = (2**(k + 1) * n - 1) // 3
        new_z = (2**(k + 1) * z - 1) / 3
        tower &= new_n > n and marker_value(new_n)[0] == new_z
        n, z = new_n, new_z
    checks.check('distinct convergent seeds with increasing marked denominators', tower)


def check_lattice_controls(checks: Checker) -> None:
    """Enumerate odd-denominator minima and verify the convergent pd guards."""
    run = True
    for d in range(2, 17):
        n = 2**d - 1
        h = residue(n, d)
        height, a, q = shortest_odd(h, d)
        run &= h == 2**(d - 1) and height == 2**(d - 1)
        run &= q % 2 == 1 and (a - q * h) % 2**d == 0
        run &= (-2 * h) % 2**d == 0
    checks.check('exact odd-denominator minimum at a deep run, d=2..16', run)

    prefix = pd = minima = True
    for k in range(1, 9):
        n = 12 * 8**k - 5
        x = n
        observed = []
        for _ in range(3 * k + 4):
            observed.append(x % 2)
            x = step(x)
        prefix &= observed == [1, 1, 0] * k + [1, 1, 1, 0]
        _, xs = marker_value(n)
        pd &= all(3 * depth(x) <= 6 + 2 * t for t, x in enumerate(xs))
        # After the checked endpoint 1, depths alternate between 1 and 0.
        pd &= xs[-1] == 1 and 6 + 2 * (len(xs) - 1) >= 3
        m = 3 * k + 2
        h = residue(n, m)
        prefix &= (5 * h - 2) % 2**m == 2**(m - 1)
        prefix &= (4 - 10 * h) % 2**m == 0
        if k <= 5:
            height, a, q = shortest_odd(h, m)
            minima &= 7 * height >= 2**(m - 1)
            minima &= (a - h * q) % 2**m == 0 and q % 2 == 1
    checks.check('positive rational-prefix controls and invalid short even vector', prefix)
    checks.check('all eight controls reach 1 and have a globally pd initial time', pd)
    checks.check('enumerated odd-denominator spikes for k=1..5', minima)


def check_endpoint_controls(checks: Checker) -> None:
    """Test the two explicit actual power families at their stated scopes."""
    endpoints = denominators = increments = True
    for r in range(1, 9):
        q = next(q for q in range(2, 46, 4) if (16**r * q - 19) % 11 == 0)
        n = (16**r * q - 19) // 11
        x, marked, count = n, 0, 0
        previous = Fraction(n)
        previous_x = n
        for t in range(4 * r + 1):
            if t % 4 == 0:
                i = t // 4
                endpoints &= x == (16**(r - i) * 27**i * q - 19) // 11
                a = Fraction(2**t * x - marked, 3**count)
                if i:
                    denominators &= a.denominator == 3**(i - 1)
                    denominators &= a.numerator >= 3**(3 * i - 1) * n
                    increments &= a - previous == Fraction(
                        16**(i - 1) * (8 * previous_x + 5), 3**(i - 1))
                previous, previous_x = a, x
            if t < 4 * r:
                endpoints &= x % 2 == (1, 1, 1, 0)[t % 4]
                nx = step(x)
                b = (x % 2) * (1 - nx % 2)
                marked = 3**b * marked + b * 2**t
                count += b
                x = nx
        endpoints &= x % 2 == 1 and step(x) % 2 == 0
    checks.check('actual positive 1110 powers and explicit endpoints', endpoints)
    checks.check('reduced endpoint-splice denominators and numerator growth', denominators)
    checks.check('positive accumulated splice increment', increments)

    maximal = True
    for r in range(1, 7):
        q0 = next(q for q in (1, 3, 5, 7, 9) if (23 + 32**r * q) % 5 == 0)
        for shift in (0, 1, 17, 1000):
            q = q0 + 10 * shift
            n = (23 + 32**r * q) // 5
            x, bits = n, []
            for _ in range(5 * r + 1):
                bits.append(x % 2)
                x = step(x)
            maximal &= bits == [1, 1, 0, 1, 0] * r + [0]
            for m in (5 * r, 5 * r + 1):
                h = residue(n, m)
                maximal &= residue(n, m + 1) % 2**m == h
    checks.check('retained 11010 maximal-power family and marker precision', maximal)


def main() -> int:
    """Run every finite control and propagate any failed obligation."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_carries(checks)
    check_compression(checks)
    check_rational_controls(checks)
    check_lattice_controls(checks)
    check_endpoint_controls(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
