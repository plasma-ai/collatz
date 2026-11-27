"""Exact finite controls for nonlinear phase and evaluation auxiliaries.

Run from the repository root with uv run --no-sync python and this path.
Inputs are retained integer coefficient vectors, not cached success output.
Checks: phase windows, signed and quadratic value auxiliaries, certified dyadic
residuals, complete evaluated content, nonzero certificates, failed repeated
descent, and saturated lattice counterexamples. Arithmetic is exact; flint is
used only for integer matrix rank, determinants and Smith normal form.
Runtime: several seconds.
The finite fixtures assert no asymptotic supplier or integer realization.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import flint

from tools import Checker, evidence_parser

Poly = dict[int, int]
flint.ctx.threads = 1


def sparse(values: list[int]) -> Poly:
    """Convert a coefficient list to an integer sparse polynomial."""
    return {i: c for i, c in enumerate(values) if c}


def add(a: Poly, b: Poly) -> Poly:
    """Add integer polynomials and remove zero coefficients."""
    out = a.copy()
    for i, c in b.items():
        out[i] = out.get(i, 0) + c
    return {i: c for i, c in out.items() if c}


def shifted(a: Poly, degree: int, scale: int = 1) -> Poly:
    """Multiply a polynomial by a scalar monomial."""
    return {i + degree: scale * c for i, c in a.items() if scale * c}


def multiply(a: Poly, b: Poly, size: int | None = None) -> Poly:
    """Multiply exact sparse polynomials, optionally truncating."""
    out: Poly = {}
    for i, x in a.items():
        for j, y in b.items():
            if size is None or i + j < size:
                out[i + j] = out.get(i + j, 0) + x * y
    return {i: c for i, c in out.items() if c}


def evaluate(a: Poly, degree: int, p: int = 3) -> int:
    """Clear the degree denominator in evaluation at 2/p."""
    value, two = 0, 1
    for i in range(degree + 1):
        value = p * value + a.get(i, 0) * two
        two *= 2
    return value


def v2(x: int) -> int:
    """Return the valuation of a nonzero integer."""
    if not x:
        raise ValueError('zero has no finite valuation')
    return (abs(x) & -abs(x)).bit_length() - 1


def support(count: int, phase: int = 0) -> list[int]:
    """Generate the support of a literal phase ramp."""
    result, depth = [0], 2
    for n in range(count):
        result.append(result[-1] + depth)
        depth += 1 + (phase ^ (n.bit_count() % 2))
    return result


def word(size: int, family: str = 'tm', phase: int = 0) -> Poly:
    """Generate actual word coefficients for either retained formal tape."""
    if family == 'tm':
        return {s: 2**j for j, s in enumerate(support(size, phase)) if s < size}
    f: Poly = {}
    odd = even = 0
    s = 1
    while odd < size:
        ceilroot = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        bits = [1] * (4 * s) + [0] + [1, 0] * (3 * s - ceilroot)
        for bit in bits:
            if bit:
                odd += 1
            elif odd < size:
                f[odd] = f.get(odd, 0) + 2**even
                even += 1
        s += 1
    return f


def even_counts(f: Poly, size: int) -> list[int]:
    """Recover the exact power-of-two prefix rule, refusing other inputs."""
    counts, value = [], 1
    for n in range(size):
        value += f.get(n, 0)
        if value.bit_count() != 1:
            raise ValueError('coefficient prefix is not a dyadic word prefix')
        counts.append(value.bit_length() - 1)
    return counts


def sigma_two(counts: list[int], m: int) -> int:
    """Compute the exact two-part min-plus order."""
    return min(
        [counts[m]]
        + [counts[i] + (counts[m - i - 1] if i < m else 0) for i in range(m + 1)]
    )


def series_mod(kind: str, precision: int, e: int = 5) -> int:
    """Sum a full series modulo a power of two with a monotone tail bound."""
    total, n, depth, exponent = 0, 0, 2, 0
    modulus = 1 << precision
    while True:
        if kind == 'psi':
            exponent = 12 * n * n + e * n
            valuation = exponent + 4 * n
            sign = (-1) ** n.bit_count()
        else:
            valuation = exponent + n
            sign = 1
        if valuation >= precision:
            break
        total += sign * (pow(3, -exponent, 1 << (precision - valuation)) << valuation)
        if kind != 'psi':
            exponent += depth
            depth += 1 + n.bit_count() % 2
        n += 1
    return total % modulus


def exact_residual_order(
    kind: str, values: list[int], b: int, lower: int, e: int = 5
) -> int:
    """Find a certified finite valuation, refusing exhausted precision."""
    for extra in (16, 64, 256):
        precision = lower + extra
        modulus = 1 << precision
        f = series_mod(kind, precision, e)
        residual = (
            sum(a * pow(f, k, modulus) for k, a in enumerate(values, 1)) - b
        ) % modulus
        if residual:
            return v2(residual)
    raise RuntimeError('residual order unresolved at the advertised limit')


def no_positive_integer_root(c: list[int]) -> bool:
    """Decide the exact nonvanishing test for a quadratic integer polynomial."""
    if c[2]:
        disc = c[1] * c[1] - 4 * c[0] * c[2]
        if disc < 0 or math.isqrt(disc) ** 2 != disc:
            return True
        root = math.isqrt(disc)
        return not any(
            n % (2 * c[2]) == 0 and n // (2 * c[2]) >= 1
            for n in (-c[1] + root, -c[1] - root)
        )
    if c[1]:
        return not (-c[0] % c[1] == 0 and -c[0] // c[1] >= 1)
    return bool(c[0])


def section_pair(vector: list[int], L: int, M: int, f: Poly) -> tuple[bool, list[int]]:
    """Check a section vector and return its exact cleared evaluation pair."""
    a1, a2 = sparse(vector[: L + 1]), sparse(vector[L + 1 :])
    total = add(multiply(a1, f, M + 1), multiply(a2, multiply(f, f, M + 1), M + 1))
    ok = len(vector) == 2 * (L + 1) and evaluate(a2, L) == 0
    ok = ok and not any(n > L for n in total)
    return ok, [
        evaluate(a1, L),
        evaluate({n: c for n, c in total.items() if n <= L}, L),
    ]


def check_section_repairs(check: Checker) -> None:
    """Replay the counterexamples to free descent and a trivial even index."""
    fixtures = json.loads(
        (Path(__file__).parent / 'assets' / 'section_repairs.json').read_text()
    )
    check.check(
        'section repair fixture domains',
        [(fixture['kind'], fixture['L'], fixture['M']) for fixture in fixtures]
        == [('descent', 120, 349), ('projection', 200, 380)],
    )
    for fixture in fixtures:
        L, M = fixture['L'], fixture['M']
        f = word(M + 1)
        label = f'{fixture["kind"]}, L={L}, M={M}'
        if fixture['kind'] == 'descent':
            vector = fixture['vector']
            ok, pair = section_pair(vector, L, M, f)
            check.check(
                label + ': window and vanishing evaluations', ok and pair == [0, 0]
            )
            a1, a2 = sparse(vector[: L + 1]), sparse(vector[L + 1 :])
            b = add(multiply(a1, f, L + 1), multiply(a2, multiply(f, f, L + 1), L + 1))
            check.check(
                label + ': all three h-roots are simple',
                all(
                    evaluate({n - 1: n * c for n, c in a.items() if n}, L) != 0
                    for a in (a1, a2, b)
                ),
            )
            continue
        vectors = fixture['vectors']
        r = fixture['projection_dimension']
        check.check(
            label + ': coefficient domain',
            len(vectors) == r and all(len(v) == L + 1 for v in vectors),
        )
        check.check(
            label + ': exact linear windows',
            all(not any(n > L for n in multiply(sparse(v), f, M + 1)) for v in vectors),
        )
        equations = [
            [f.get(n - i, 0) for i in range(L + 1)] for n in range(L + 1, M + 1)
        ]
        rank = flint.fmpz_mat(equations).rank()
        smith = flint.fmpz_mat(vectors).snf()
        check.check(
            label + ': full saturated linear kernel',
            rank + r == L + 1 and all(int(smith[i, i]) == 1 for i in range(r)),
        )
        index = abs(int(flint.fmpz_mat([v[:r] for v in vectors]).det()))
        check.check(
            label + ': projected index has valuation three',
            bool(index) and v2(index) == 3,
        )


def main() -> int:
    """Replay all retained mathematical inputs, without running their searches."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker()
    check_section_repairs(check)
    fixtures = json.loads(
        (Path(__file__).parent / 'assets' / 'phase_auxiliaries.json').read_text()
    )
    check.check(
        'fixture domains',
        {
            kind: sum(f['kind'] == kind for f in fixtures)
            for kind in ('phase', 'psi', 'quadratic', 'section', 'quotient_control')
        }
        == {'phase': 6, 'psi': 5, 'quadratic': 4, 'section': 6, 'quotient_control': 1},
    )
    s0, s1 = support(257), support(257, 1)
    check.check(
        'complement support formula',
        all(
            s1[n] - s0[n] == (0 if n % 4 < 2 else (-1) ** (n // 4).bit_count())
            for n in range(258)
        ),
    )
    for fixture in fixtures:
        kind = fixture['kind']
        if kind in ('phase', 'section', 'quotient_control'):
            L, M = fixture['L'], fixture['M']
            family = fixture.get('family', 'tm')
            f = word(M + 1, family)
            counts = even_counts(f, M + 1)
            T = M + 1 + sigma_two(counts, M - L)
            label = f'{kind}, {family}, L={L}, M={M}'
            if kind == 'phase':
                a = sparse(fixture['A'])
                g = word(M + 1, phase=1)
                au = multiply(a, add(f, g), M + 1)
                av = multiply(a, multiply(f, g, M + 1), M + 1)
                check.check(
                    label + ': evaluation section and shared windows',
                    evaluate(a, L) == 0
                    and not any(n > L for n in au)
                    and not any(n > L for n in av),
                )
                pair = [-evaluate(au, L), -evaluate(av, L)]
                content = math.gcd(*pair)
                check.check(
                    label + ': advertised content ceiling',
                    bool(content) and v2(content) >= T - 1,
                )
                if content:
                    odd = content >> v2(content)
                    check.check(
                        label + ': primitive floor at most two',
                        (1 << T) * odd <= 2 * sum(map(abs, pair)),
                    )
                continue
            vectors = (
                fixture['vectors']
                if kind == 'quotient_control'
                else [fixture['vector']]
            )
            checked = [section_pair(v, L, M, f) for v in vectors]
            pairs = [pair for _, pair in checked]
            check.check(
                label + ': exact coefficient windows', all(ok for ok, _ in checked)
            )
            if kind == 'section':
                a, b = pairs[0]
                content = math.gcd(a, b)
                odd = content >> v2(content)
                check.check(
                    label + ': same-sign nonzero witness', bool(a or b) and a * b >= 0
                )
                check.check(
                    label + ': primitive gain', (1 << T) * odd > abs(a) + abs(b)
                )
                print(
                    f'{label}: floor bits {T + math.log2(odd) - math.log2(abs(a) + abs(b)):.6f}'
                )
                continue
            f2 = multiply(f, f, M + 1)
            equations = [
                [f.get(n - i, 0) for i in range(L + 1)]
                + [f2.get(n - i, 0) for i in range(L + 1)]
                for n in range(L + 1, M + 1)
            ]
            equations.append(
                [0] * (L + 1) + [2**i * 3 ** (L - i) for i in range(L + 1)]
            )
            rank = flint.fmpz_mat(equations).rank()
            smith = flint.fmpz_mat(vectors).snf()
            saturated = all(int(smith[i, i]) == 1 for i in range(len(vectors)))
            check.check(
                label + ': complete saturated integer kernel',
                rank + len(vectors) == 2 * (L + 1) and saturated,
            )
            index = math.gcd(
                *(
                    abs(a[0] * b[1] - a[1] * b[0])
                    for i, a in enumerate(pairs)
                    for b in pairs[i + 1 :]
                )
            )
            check.check(label + ': odd-index counterexample', index == 5 * 2**75)
            continue

        r, m = fixture['r'], fixture['m']
        coefficients = [sparse(a) for a in fixture['coefficients']]
        D = 1 if kind == 'psi' else 2
        end = r + D * (m + 1) - 1
        label = f'{kind}, r={r}, m={m}'
        check.check(
            label + ': coefficient domain',
            len(coefficients) == D * (m + 1) and all(coefficients),
        )
        supports = support(end + 5)
        powers = [[{0: 1}] + [{} for _ in range(end + 3)]]
        base = [
            {n * n: (-1) ** n.bit_count()} if kind == 'psi' else {supports[n]: 1}
            for n in range(end + 4)
        ]
        for _ in range(D):
            level = []
            for n in range(end + 4):
                c: Poly = {}
                for i in range(n + 1):
                    c = add(c, multiply(powers[-1][i], base[n - i]))
                level.append(c)
            powers.append(level)
        labels = [(k, j) for k in range(1, D + 1) for j in range(m + 1)]
        b_y: list[Poly] = []
        windows: list[Poly] = []
        for n in range(end + 2):
            c = {}
            for a, (k, j) in zip(coefficients, labels, strict=True):
                if j <= n:
                    c = add(c, multiply(a, powers[k][n - j]))
            if n <= r:
                b_y.append(c)
            elif n <= end:
                windows.append(c)
        check.check(
            label + ': complete Y-window', len(windows) == end - r and not any(windows)
        )
        aq = [{} for _ in range(D)]
        for a, (k, j) in zip(coefficients, labels, strict=True):
            term = (
                {12 * i + fixture.get('e', 5) * j: c * 16**j for i, c in a.items()}
                if kind == 'psi'
                else shifted(a, 0, 2**j)
            )
            aq[k - 1] = add(aq[k - 1], term)
        bq: Poly = {}
        for n, c in enumerate(b_y):
            term = (
                {12 * i + fixture.get('e', 5) * n: v * 16**n for i, v in c.items()}
                if kind == 'psi'
                else shifted(c, 0, 2**n)
            )
            bq = add(bq, term)
        degree = max(max(a) for a in [*aq, bq])
        values, bv = [evaluate(a, degree) for a in aq], evaluate(bq, degree)
        lower = min(
            min(a) + min(powers[k][end + 1 - j])
            for a, (k, j) in zip(coefficients, labels, strict=True)
        )
        lower = (
            12 * lower + (fixture['e'] + 4) * (end + 1)
            if kind == 'psi'
            else lower + end + 1
        )
        T = exact_residual_order(kind, values, bv, lower, fixture.get('e', 5))
        check.check(label + ': certified dyadic order', lower <= T)
        c = [-bv] + [(-1) ** k * a for k, a in enumerate(values, 1)]
        content = math.gcd(*c)
        odd = content >> v2(content)
        nonzero = (
            values[0] * bv >= 0 and bool(values[0] or bv)
            if D == 1
            else no_positive_integer_root(c)
        )
        check.check(label + ': no positive integer root', nonzero)
        floor = (T + math.log2(odd) - math.log2(sum(map(abs, c)))) / D
        gain = (1 << T) * odd > sum(map(abs, c))
        check.check(
            label + ': full primitive finite outcome',
            gain == (m == (2 if kind == 'psi' else 1)),
        )
        mutated: Poly = {}
        for i, (a, (k, j)) in enumerate(zip(coefficients, labels, strict=True)):
            changed = add(a, {0: 1}) if i == 0 else a
            mutated = add(mutated, multiply(changed, powers[k][r + 1 - j]))
        check.check(
            label + ': coefficient mutation rejected',
            bool(mutated) and mutated == base[r + 1],
        )
        print(
            f'{label}: q-degree {degree}, exact order {T}, primitive floor bits {floor:.6f}'
        )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
