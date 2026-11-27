"""Exact finite checks of stateful guarded descent and its failed suppliers.

Command from the repository root:
  uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/evidence/main.py

Checks 10000 odd reflection cases, fifty section normalizations, all named
policy fixtures and four complete native control basins; packet parameters
through 80; 1600 CRT policy starts; exact closed height windows and attaining
paths; delayed odd-run cylinders; and earliest unrestricted smaller-orbit
merges through 200000. Arithmetic is integer or Fraction throughout.
Requires only Python's standard library and the repository tools harness.
Expected runtime is seconds to a minute. Every cap or guard failure raises
normally, including under python -O. These finite tests do not prove global
termination, a finite section span, or an unrestricted uniform run bound.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction

from tools import Checker, evidence_parser


def require(ok: bool, message: str) -> None:
    """Reject an invalid guard or unresolved finite computation."""
    if not ok:
        raise ValueError(message)


def step(n: int) -> int:
    """The faithful return map S on nonnegative integers."""
    if n % 2:
        return (3 * n + 1) // 2
    return 3 * n // 4 if n % 4 == 0 else (n - 2) // 4


def valuation(n: int, p: int) -> int:
    """Return the exact p-adic valuation of a positive integer."""
    require(n > 0, 'Valuation requires a positive integer')
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def incoming(n: int | None) -> str | None:
    """Name the forward branch at the preceding vertex, when present."""
    if n is None:
        return None
    return 'o' if n % 2 else ('U' if n % 4 == 0 else 'P')


def inverse(n: int, letter: str) -> int:
    """Apply one guarded inverse and check that its forward edge returns."""
    if letter == 'P':
        result = 4 * n + 2
    elif letter == 'U':
        require(n % 3 == 0, f'Invalid U guard at {n}')
        result = 4 * n // 3
    elif letter == 'V':
        require(n % 3 == 2, f'Invalid V guard at {n}')
        result = (2 * n - 1) // 3
    else:
        raise ValueError(f'Unknown inverse letter {letter}')
    require(result >= 0 and step(result) == n, 'Inverse is not an integer S-edge')
    return result


def path(n: int, forward: int, word: str) -> list[int]:
    """Replay a forward prefix followed by a guarded inverse word."""
    values = [n]
    for _ in range(forward):
        values.append(step(values[-1]))
    for letter in word:
        values.append(inverse(values[-1], letter))
    return values


def probes(x: int, how: str | None) -> list[tuple[str, int, str]]:
    """Enumerate exactly the permitted V, R, and B probes at a state."""
    result = []
    if x % 3 == 2 and how != 'o':
        result.append(('V', 0, 'V'))
    if x % 2:
        h = valuation(x + 1, 2)
        peak = 3**h * ((x + 1) // 2**h) - 1
        if peak % 4 == 2:
            result.append(('R', h + 1, 'U' + 'V' * (h - 1)))
    if x > 0 and x % 3 == 0 and how != 'U':
        k = valuation(x, 3)
        r = valuation(4**k * (x // 3**k) + 1, 3)
        result.append(('B', 0, 'U' * k + 'V' * r))
    return result


@dataclass(frozen=True)
class Certificate:
    """A policy output retaining its common-future path."""

    time: int
    kind: str
    forward: int
    word: str
    endpoint: int


def policy(n: int, cap: int = 20000) -> Certificate:
    """Run the specified policy, refusing an unresolved spine at the cap."""
    x, previous = n, None
    for time in range(cap):
        if time > 0 and x < n:
            return Certificate(time, 'F', time, '', x)
        candidates = []
        for kind, forward, word in probes(x, incoming(previous)):
            endpoint = path(x, forward, word)[-1]
            if endpoint < n:
                candidates.append((endpoint, kind, forward, word))
        if candidates:
            endpoint, kind, forward, word = min(candidates)
            return Certificate(time, kind, time + forward, word, endpoint)
        previous, x = x, step(x)
    raise ValueError(f'Unresolved policy start at cap {cap}: {n}')


def valid_certificate(n: int, cert: Certificate) -> bool:
    """Check the path, smaller endpoint, and independently replayed future."""
    values = path(n, cert.forward, cert.word)
    merge = values[cert.forward]
    x = cert.endpoint
    for _ in cert.word:
        x = step(x)
    return 0 <= cert.endpoint < n and values[-1] == cert.endpoint and x == merge


def psi(n: int) -> Fraction:
    """Return the exact first-odd-run peak plus one."""
    h = valuation(n + 1, 2)
    return Fraction((n + 1) * 3**h, 2**h)


def xi(n: int) -> Fraction:
    """Price the repeated Q packet from the current binary valuation."""
    ell = valuation(n + 3, 2) // 3
    return Fraction((n + 3) * 9**ell, 8**ell)


def no_early_probe(n: int, length: int) -> int:
    """Reject every possible early acceptance along a prescribed prefix."""
    x, previous = n, None
    for time in range(length):
        require(x >= n, f'Early forward descent: {n}, {time}')
        for kind, forward, word in probes(x, incoming(previous)):
            require(path(x, forward, word)[-1] >= n, f'Early {kind} probe: {n}, {time}')
        previous, x = x, step(x)
    return x


def normalized(a: int, offset: int) -> tuple[int, int]:
    """Normalize an affine section with the exact shortcut identities."""
    while a % 2 == 0:
        if offset % 2 == 0:
            a, offset = a // 2, offset // 2
        else:
            a, offset = 3 * a // 2, (3 * offset + 1) // 2
    return a, offset


def shortcut(x: int, a: int = 3, c: int = 1) -> int:
    """Apply a native affine shortcut map."""
    return x // 2 if x % 2 == 0 else (a * x + c) // 2


def cycle_minimum(n: int, a: int, c: int) -> int:
    """Certify a complete native trajectory and return its cycle minimum."""
    seen = {}
    values = []
    while n not in seen:
        require(
            len(values) < 1000 and n.bit_length() < 512,
            'Unresolved native orbit; no basin label assigned',
        )
        seen[n] = len(values)
        values.append(n)
        n = shortcut(n, a, c)
    return min(values[seen[n] :])


def interfaces(checker: Checker) -> None:
    """Check reflection, section, required policy, and native-control inputs."""
    expected = (
        (1, 'R', 0, 0),
        (3, 'F', 4, 1),
        (4, 'F', 1, 3),
        (6, 'B', 0, 3),
        (15, 'B', 0, 13),
        (24, 'B', 0, 21),
        (27, 'R', 0, 13),
        (135, 'R', 0, 67),
        (1215, 'R', 0, 607),
        (79743, 'R', 51, 44344),
    )
    for n, kind, time, endpoint in expected:
        cert = policy(n)
        checker.check(
            f'policy fixture {n}',
            (cert.kind, cert.time, cert.endpoint) == (kind, time, endpoint)
            and valid_certificate(n, cert),
        )
    for n, k, r, expected_endpoint in ((135, 3, 1, 213), (1215, 5, 2, 2275)):
        checker.check(
            f'rejected increasing block {n}',
            path(n, 0, 'U' * k + 'V' * r)[-1] == expected_endpoint > n,
        )
    for n in range(6, 10000, 9):
        checker.check(
            f'6 mod 9 block at {n}', path(n, 0, 'UV')[-1] == (8 * n - 3) // 9 < n
        )
    for n in range(1, 20000, 2):
        h = valuation(n + 1, 2)
        peak = 3**h * ((n + 1) // 2**h) - 1
        if peak % 4 == 2:
            values = path(n, h + 1, 'U' + 'V' * (h - 1))
            checker.check(
                f'downward reflection {n}',
                values[-1] == (n - 1) // 2 and max(values) == peak,
            )
        else:
            checker.check(
                f'upward reflection {n}',
                path(n, h + 1, 'P' + 'V' * (h + 1))[-1] == 2 * n + 1,
            )
        checker.check(
            f'peak potential {n}',
            psi(step(n)) == psi(n) and psi((n - 1) // 2) == psi(n) / 3,
        )
    for h in range(1, 51):
        q = 1 if h % 2 else 3
        left = normalized(3 * 2 ** (h + 2), 3 * 2**h * q - 1)
        right = normalized(3 * 2 ** (h + 1), 3 * 2 ** (h - 1) * q - 1)
        checker.check(
            f'no new reflection section at h={h}',
            left == right == (3 ** (h + 1), (3 ** (h + 1) * q - 1) // 4),
        )
    for a, c, basin, x, left, right in (
        (3, -1, 5, 2, 1, 5),
        (3, -1, 17, 10, 5, 17),
        (5, 1, 13, 2, 1, 13),
        (5, 1, 17, 137, 1, 17),
    ):
        peak = x
        for _ in range(valuation(x + 1, 2)):
            peak = shortcut(peak)
        checker.check(
            f'native control {a},{c},{basin}',
            peak % 4 == 2
            and cycle_minimum(1, a, c) != basin
            and cycle_minimum(basin, a, c) == basin
            and cycle_minimum(x, a, c) == left
            and cycle_minimum(2 * x + 1, a, c) == right
            and (left == basin) != (right == basin),
        )


def packet_tests(checker: Checker) -> None:
    """Replay both packet families and every rejected prefix probe."""
    for r in (1, 2, 3, 5, 6, 9, 10, 20, 40, 80):
        q = 12 if r % 2 else 60
        n = 8**r * q - 3
        end = no_early_probe(n, 2 * r)
        endpoint = (9**r * q - 4) // 2
        checker.check(
            f'packet formula and compensation at r={r}',
            n % 9 == 3
            and valuation(n + 1, 2) == 1
            and end == 9**r * q - 3
            and end % 8 == 1
            and path(end, 2, 'U')[-1] == endpoint
            and ((endpoint < n) == (r <= 5))
            and ((psi(endpoint) < psi(n)) == (r <= 9))
            and psi(n) / n < Fraction(38, 25),
        )
        for j in range(r + 1):
            x = 9**j * 8 ** (r - j) * q - 3
            checker.check(f'packet charge r={r},j={j}', xi(x) == 9**r * q)
        cert = policy(n)
        checker.check(
            f'eventual finite packet certificate r={r}',
            cert.time >= 2 * r and valid_certificate(n, cert),
        )
    for r in (1, 2, 4, 10, 20, 40, 80):
        q0 = (210 * pow(8, -r, 243)) % 243
        q = q0 + 243 * ((4 - q0) * pow(243, -1, 8) % 8)
        y = 8**r * q - 3
        u = y // 9
        n = (64 * u - 5) // 9
        end = no_early_probe(n, 4 + 2 * r)
        rho = max(psi(n), xi(n))
        checker.check(
            f'delayed packet at r={r}',
            q % 8 == 4
            and y % 243 == 207
            and 9 * n == 64 * u - 5
            and (valuation(n + 1, 2), valuation(n, 3), valuation(n + 3, 2)) == (2, 0, 1)
            and path(n, 4, '')[-1] == y
            and end == 9**r * q - 3
            and rho == 16 * u + 1
            and xi(y) == 9**r * q
            and xi(y) / rho > Fraction(9, 16) * Fraction(9, 8) ** r,
        )
        cert = policy(n)
        checker.check(
            f'eventual delayed certificate r={r}',
            cert.time >= 4 + 2 * r and valid_certificate(n, cert),
        )


def crt_start(h: int, k: int, case_a: bool = False) -> int:
    """Construct the specified positive exact-binary-valuation CRT start."""
    modulus = 2 ** (h + 2 if case_a else h + 1)
    q = (1 if h % 2 else 3) if case_a else 1
    residue = 2**h * q - 1
    n = 3**k * ((residue * pow(3**k, -1, modulus)) % modulus)
    require(
        n > 0 and valuation(n + 1, 2) == h and valuation(n, 3) >= k,
        'Invalid CRT construction',
    )
    return n


def neighbors(n: int) -> list[int]:
    """List all forward and integer inverse neighbors of n."""
    values = [step(n), 4 * n + 2]
    if n % 3 == 0:
        values.append(4 * n // 3)
    if n % 3 == 2:
        values.append((2 * n - 1) // 3)
    return values


def closed_window(n: int, threshold: int | Fraction, cap: int = 200000) -> bool:
    """Exhaust and check a closed sublevel component without smaller indices."""
    require(n < threshold, 'Window must contain its start')
    seen, todo = {n}, [n]
    while todo:
        x = todo.pop()
        for y in neighbors(x):
            if y < threshold and y not in seen:
                require(y >= n, f'Descent below the claimed barrier at {n}')
                require(len(seen) < cap, 'Unresolved sublevel search at vertex cap')
                seen.add(y)
                todo.append(y)
    return all(y >= threshold or y in seen for x in seen for y in neighbors(x))


def height_tests(checker: Checker) -> None:
    """Check budget updates, false thresholds, closed windows, and sharp paths."""
    for a in (Fraction(1), Fraction(3, 2), Fraction(27, 8), Fraction(81, 64)):
        for c in (Fraction(0), Fraction(1, 2), Fraction(19, 8), Fraction(2)):
            theta = (c + Fraction(2, 3)) / a
            for letter, aa, cc in (
                ('P', 4 * a, 4 * c + 2),
                ('U', 4 * a / 3, 4 * c / 3),
                ('V', 2 * a / 3, (2 * c - 1) / 3),
            ):
                checker.check(
                    f'theta update {a},{c},{letter}',
                    theta - (cc + Fraction(2, 3)) / aa
                    == (0 if letter == 'P' else 1 / (6 * a)),
                )
    for h in (5, 6, 8, 12):
        k, r = h + 2, 1
        while 2**r * 4**k >= 3 ** (r + k):
            r += 1
        a = (-pow(4**k, -1, 3**r)) % 3**r
        b = ((2**h - 1) * pow(3**k, -1, 2 ** (h + 1))) % 2 ** (h + 1)
        u = a + 3**r * ((b - a) * pow(3**r, -1, 2 ** (h + 1)) % 2 ** (h + 1))
        n = 3**k * u
        values = path(n, 0, 'U' * k + 'V' * r)
        peak = 3**h * ((n + 1) // 2**h) - 1
        checker.check(
            f'false linear threshold at h={h}',
            valuation(n + 1, 2) == h
            and valuation(n, 3) == k
            and values[-1] < n
            and max(values) == 4**k * u < peak,
        )
        if h == 5:
            checker.check(
                'named linear-threshold witness',
                (n, values[-1], max(values), peak)
                == (14550111, 14354271, 109002752, 110489912),
            )
    for h in range(1, 9):
        bound = Fraction(6 * (3**h - 1), 2**h - 1)
        k = -(-bound.numerator // bound.denominator)
        for case_a in (False, True):
            n = crt_start(h, k, case_a)
            peak = 3**h * ((n + 1) // 2**h) - 1
            checker.check(f'closed peak window {h},{case_a}', closed_window(n, peak))
            if case_a:
                values = path(n, h + 1, 'U' + 'V' * (h - 1))
                checker.check(
                    f'attaining peak certificate h={h}',
                    peak % 4 == 2
                    and values[-1] == (n - 1) // 2
                    and max(values) == peak,
                )
    for h in (5, 6, 8, 12):
        n = crt_start(h, h)
        checker.check(f'closed fourfold window H={h}', closed_window(n, 4 * n))
    for h in (12, 18, 24, 40, 60, 80, 120, 180):
        n = crt_start(h, h)
        checker.check(
            f'closed diagonal window H={h}', closed_window(n, Fraction(h * n, 6))
        )


def prefix_tests(checker: Checker) -> None:
    """Realize delayed integer cylinders and the 1600 diagonal CRT starts."""
    for repeats in range(4):
        for length in (5, 10, 20, 40):
            word = 'oP' * repeats + 'o' * length
            modulus = 2 ** (3 * len(word) + 8)
            n = 0
            for letter in reversed(word):
                n = (
                    (2 * n - 1) * pow(3, -1, modulus) if letter == 'o' else 4 * n + 2
                ) % modulus
            if n == 0:
                n += modulus
            x = n
            observed = ''
            for _ in word:
                observed += incoming(x) or ''
                x = step(x)
            checker.check(
                f'integer branch cylinder {repeats},{length}', observed == word
            )
            if repeats == 1:
                checker.check(
                    f'delayed peak domination length={length}',
                    valuation(n + 1, 2) == 1
                    and x + 1 == Fraction(3, 2) ** length * Fraction(3 * n + 5, 8)
                    and (x + 1) / psi(n) > Fraction(3, 2) ** length / 4,
                )
    for h in range(1, 81):
        modulus = 2**h
        seed = 3**h * ((-pow(3**h, -1, modulus)) % modulus)
        for offset in range(20):
            n = seed + offset * 6**h
            cert = policy(n)
            checker.check(
                f'CRT policy certificate {h},{offset}',
                n % 2**h == 2**h - 1 and n % 3**h == 0 and valid_certificate(n, cert),
            )


def merge_test(checker: Checker) -> None:
    """Compute the complete smaller-orbit union and named earliest merges."""
    expected = {
        13: (9, 41, 7, 0),
        351: (13, 59, 61, 3),
        3763: (15, 51, 1177, 0),
        17827: (23, 96, 9801, 0),
        135135: (28, 117, 84717, 3),
    }
    owner = {0: 0}
    maximum_runs = 0
    for n in range(1, 200001):
        values, seen = [], set()
        x = n
        while x not in owner:
            require(x not in seen, f'New cycle at {n}')
            require(len(values) < 100000, f'Unresolved merge at {n}')
            seen.add(x)
            values.append(x)
            x = step(x)
        runs = sum(
            y % 2 and (i == 0 or values[i - 1] % 2 == 0) for i, y in enumerate(values)
        )
        maximum_runs = max(maximum_runs, runs)
        m = owner[x]
        require(m < n, 'Owner is not a smaller index')
        z, inverse_depth = m, 0
        while z != x:
            z = step(z)
            inverse_depth += 1
            require(inverse_depth < 100000, 'Owner path did not reach its vertex')
        if n in expected:
            checker.check(
                f'exact unrestricted merge at {n}',
                (runs, len(values), m, inverse_depth) == expected[n],
            )
        if n == 135135:
            checker.check('named unrestricted merge vertex', x == 142961)
        for y in values:
            owner[y] = n
    checker.check(
        'complete smaller-orbit union through 200000',
        len(owner) == 322968 and maximum_runs == 28,
    )


def main() -> int:
    """Run all stated finite checks and return their failure status."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    interfaces(checker)
    packet_tests(checker)
    height_tests(checker)
    prefix_tests(checker)
    merge_test(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
