"""Check finite positive-contact kernels, primitive images, and fibre witnesses.

The default checks all 38 retained full integer kernels and 50 integral
fibre lifts, plus finite parameter and signed/quinary controls. Arithmetic
is exact (Python integers/Fraction and python-flint HNF); no optimizer is
needed. Inputs resolve beside this file. Run from the repository root:

    uv run --no-sync python wiki/research/spine_potential/\
g1_tower_kill_l527/positive_contact/evidence/main.py

This checks witnesses, not optimality, an asymptotic height estimate, or
an infinite positive-integer realization. See the owning evidence page.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction as Q
from math import gcd, log2
from pathlib import Path
from typing import TypedDict

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
ASSETS = Path(__file__).resolve().parent / 'assets'
Q0 = Q(2, 3)


class Parameters(TypedDict):
    """Identify one finite coefficient kernel."""

    kind: str
    n: int
    N: int
    r: int


class KernelInput(Parameters):
    """Retain an integral basis, with its low-degree B coordinates."""

    sections: list[list[int]]


class LiftInput(Parameters):
    """Retain a reconstructed integral section and its original row."""

    index: int
    weighted: bool
    denominator: int
    section: list[int]


class RowStats(TypedDict):
    """Store freshly computed exact comparisons for one image."""

    lower: Q
    directional: bool
    gain: Q


class KernelData(TypedDict):
    """Store the verified source, coefficient kernel, and evaluations."""

    f: list[int]
    sources: list[list[int]]
    sections: list[list[int]]
    residuals: list[list[int]]
    images: list[tuple[int, int]]
    stats: dict[int, RowStats]
    y: int


def check(ok: bool, label: str) -> None:
    """Fail on a false obligation even under optimized Python."""
    if not CHECKER.check(label, bool(ok)):
        raise AssertionError(label)


def product(a: list[int], b: list[int]) -> list[int]:
    """Multiply dense integer polynomials."""
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    result[i + j] += x * y
    return result


def add(a: list[int], b: list[int]) -> list[int]:
    """Add dense integer polynomials."""
    result = [0] * max(len(a), len(b))
    for i, x in enumerate(a):
        result[i] += x
    for i, x in enumerate(b):
        result[i] += x
    return result


def value(a: list[int], q: Q = Q0) -> Q:
    """Evaluate a polynomial exactly by Horner's rule."""
    result = Q(0)
    for x in reversed(a):
        result = q * result + x
    return result


def nonword_source(cutoff: int) -> list[int]:
    """Construct the positive sparse control with dyadic value minus two."""
    g, f = [1] + [0] * (cutoff - 1), [0] * cutoff
    for j in range(1, cutoff):
        s = j * (j + 1) // 2
        if s >= cutoff:
            break
        g[s] = (1 << j) * (3 * g[s - 1] // (1 << (j + 1)) + 1)
        for k in range(s + 1, min(s + j + 1, cutoff)):
            check(3 * g[k - 1] % 2 == 0, 'nonword interpolation is integral')
            g[k] = 3 * g[k - 1] // 2
    for k in range(1, cutoff):
        f[k] = 2 * g[k] - 3 * g[k - 1]
    check(all(x >= 0 for x in f), 'nonword coefficients are nonnegative')
    check(
        (value(f) + 2).numerator % (1 << cutoff) == 0,
        'nonword has the fixed dyadic value to the cutoff',
    )
    return f


def word_source(cutoff: int, kind: str) -> list[int]:
    """Construct a truncated source with the actual word coefficient rule."""
    f, s, j = [0] * cutoff, 0, 0
    while True:
        if kind == 'ramp':
            d = 1 + j
        elif kind == 'three_phase':
            d = 1 + j // 3
        elif kind == 'binary':
            d = 1 + j + (j.bit_count() % 2)
        else:
            raise ValueError(kind)
        s += d
        if s >= cutoff:
            return f
        f[s] = 1 << j
        j += 1


def finite_realizer(f: list[int]) -> int:
    """Return and verify one positive finite realizer, never an infinite one."""
    letters, previous = [], 0
    for j, s in enumerate(k for k, x in enumerate(f) if x):
        check(f[s] == 1 << j, 'actual word coefficient rule')
        letters.extend([1] * (s - previous) + [0])
        previous = s
    letters.extend([1] * (len(f) - previous))
    qf, modulus = value(f), 1 << len(letters)
    y = (-qf.numerator * pow(qf.denominator, -1, modulus)) % modulus
    if y == 0:
        y = modulus
    x = y - 1
    check(x > 0, 'finite realizer is a positive integer')
    for bit in letters:
        check(x % 2 == bit, 'finite realizer follows the entire parity word')
        x = (3 * x + 1) // 2 if bit else x // 2
    return y


def evaluate(
    section: list[int], n: int, sources: list[list[int]]
) -> tuple[list[int], tuple[int, int]]:
    """Return the exact residual polynomial and the cleared affine image."""
    width, r = n + 1, len(sources)
    bpoly = section[r * width :]
    residual = [-x for x in bpoly]
    for j, source in enumerate(sources):
        residual = add(residual, product(section[j * width : (j + 1) * width], source))
    a, b = 3**n * value(section[:width]), 3**n * value(bpoly)
    check(a.denominator == b.denominator == 1, 'evaluation image is integral')
    return residual, (int(a), int(b))


def v2(x: int) -> int:
    """Compute the valuation of a positive integer."""
    check(x > 0, 'content is positive')
    return (x & -x).bit_length() - 1


def gain(ncut: int, a: int, b: int) -> Q:
    """Pay the full image content in the primitive dyadic gain."""
    g = gcd(a, b)
    t = ncut - v2(g)
    return Q(2 ** max(t, 0), 2 ** max(-t, 0) * ((abs(a) + abs(b)) // g))


def row_stats(
    h: list[int], a: int, b: int, n: int, ncut: int, qf: Q, y: int
) -> RowStats:
    """Check the root consumer at the same finite integer throughout."""
    g = gcd(a, b)
    alpha, beta = a // g, b // g
    lower = abs(alpha * qf - beta)
    weighted = 3**n * value([abs(x) for x in h]) / g
    crude = 3**n * Q0**ncut * sum(abs(x) for x in h) / g
    check(lower <= weighted <= crude, 'exact primitive residual inequalities')
    root = Q(-beta, alpha) if alpha else None
    positive_root = root is not None and root > 0 and root.denominator == 1
    if positive_root:
        check(lower == abs(alpha) * (qf + root), 'positive root pays its exact cost')
        check(weighted >= abs(alpha) * (qf + 1), 'positive root fails directional test')
    directional = alpha == 0 or weighted < abs(alpha) * (qf + 1)
    check(
        not directional or not positive_root, 'directional certificate excludes roots'
    )
    check(weighted >= 1 or not positive_root, 'unit-radius certificate excludes roots')
    check((a * y + b) % (1 << ncut) == 0, 'same realizer supplies image congruence')
    primitive_gain = gain(ncut, a, b)
    if not positive_root:
        check(
            a * y + b != 0 and primitive_gain <= y,
            'root-free primitive gain is bounded at the same realizer',
        )
    return {'lower': lower, 'directional': directional, 'gain': primitive_gain}


def key(item: Parameters) -> tuple[str, int, int, int]:
    """Identify the input independently of cached scores."""
    return item['kind'], item['n'], item['N'], item['r']


def check_kernel(trial: KernelInput) -> KernelData:
    """Reconstruct and check the complete integer coefficient kernel."""
    kind, n, ncut, r = key(trial)
    f = nonword_source(ncut) if kind == 'nonword' else word_source(ncut, kind)
    qf = value(f)
    y = 2 if kind == 'nonword' else finite_realizer(f)
    check((qf + y).numerator % (1 << ncut) == 0, 'source congruence')
    powers = [f]
    for _ in range(1, r):
        powers.append(product(powers[-1], f))
    sources = [f] + [product([-2, 3], p) for p in powers[1:]]
    sections = trial['sections']
    check(bool(sections), 'retained kernel is nonempty')
    for section in sections:
        check(len(section) == (r + 1) * (n + 1), 'complete section width')
        check(all(type(x) is int for x in section), 'integral section coordinates')
    columns = [[0] * i + source for source in sources for i in range(n + 1)]
    matrix = fmpz_mat(
        [[col[k] if k < len(col) else 0 for col in columns] for k in range(n + 1, ncut)]
    )
    hnf, transform = matrix.transpose().hnf(transform=True)
    check(hnf == transform * matrix.transpose(), 'fresh HNF transformation identity')
    check(abs(int(transform.det())) == 1, 'fresh HNF transformation is unimodular')
    basis = [
        [int(transform[i, j]) for j in range(transform.ncols())]
        for i in range(hnf.nrows())
        if all(hnf[i, j] == 0 for j in range(hnf.ncols()))
    ]
    retained = [section[: r * (n + 1)] for section in sections]
    check(
        len(basis) == len(sections) == r * (n + 1) - matrix.rank(),
        'full coefficient kernel rank',
    )
    check(
        fmpz_mat(basis).hnf() == fmpz_mat(retained).hnf(),
        'retained rows span the full integer kernel, not a sublattice',
    )
    residuals, images, stats = [], [], {}
    for index, section in enumerate(sections):
        h, (a, b) = evaluate(section, n, sources)
        check(not any(h[:ncut]), 'retained section has exact contact')
        check(3**n * value(h) == a * qf - b, 'exact residual evaluation identity')
        residuals.append(h)
        images.append((a, b))
        if a or b:
            stats[index] = row_stats(h, a, b, n, ncut, qf, y)
    check(
        all(s['lower'] >= 1 for s in stats.values()),
        'every displayed nonzero direction blocks the unit-radius test on its fibre',
    )
    print(
        f'kernel {kind} n={n} N={ncut} r={r}: '
        f'rank {len(sections)}, nonzero images {len(stats)}',
        flush=True,
    )
    return {
        'f': f,
        'sources': sources,
        'sections': sections,
        'residuals': residuals,
        'images': images,
        'stats': stats,
        'y': y,
    }


def check_lift(lift: LiftInput, data: KernelData) -> tuple[bool, float]:
    """Verify one integral fibre witness without running its search."""
    _, n, ncut, _ = key(lift)
    index, weighted, d = lift['index'], lift['weighted'], lift['denominator']
    check(
        type(index) is int and index in data['stats'], 'lift starts at a nonzero image'
    )
    check(type(weighted) is bool, 'lift norm selector')
    check(type(d) is int and d > 0 and d % 2 == 1, 'positive odd clearing denominator')
    section, base = lift['section'], data['sections'][index]
    check(
        len(section) == len(base) and all(type(x) is int for x in section),
        'lift is a complete integral section',
    )
    h, image = evaluate(section, n, data['sources'])
    a, b = data['images'][index]
    check(not any(h[:ncut]), 'lift preserves exact contact')
    check(image == (d * a, d * b), 'lift has exactly the scaled original image')
    g, gg = gcd(a, b), gcd(*image)
    check(gg == d * g and v2(gg) == v2(g), 'full content and dyadic loss preserved')
    check(gain(ncut, *image) == gain(ncut, a, b), 'primitive gain unchanged')
    old_h = data['residuals'][index]
    old_norm = (
        value([abs(x) for x in old_h]) if weighted else sum(abs(x) for x in old_h)
    )
    norm = value([abs(x) for x in h]) if weighted else Q(sum(abs(x) for x in h))
    norm /= d
    check(0 < norm < old_norm, 'exact reconstructed strict norm improvement')
    lower = abs(value(old_h))
    if not weighted:
        lower /= Q0**ncut
    check(norm >= lower, 'evaluation gives an exact dual lower bound')
    factor = 3**n if weighted else 3**n * Q0**ncut
    radius = factor * norm / g
    lower_radius = factor * lower / g
    check(
        lower_radius == data['stats'][index]['lower'] >= 1,
        'fixed-fibre obstruction survives the reconstruction',
    )
    directional = a == 0 or radius < abs(a // g) * (value(data['f']) + 1)
    if directional:
        root = Q(-b, a) if a else None
        check(
            root is None or root <= 0 or root.denominator != 1,
            'reconstructed directional root certificate',
        )
    return directional, log2(old_norm / norm)


def parameter_and_cycle_checks() -> None:
    """Check declared parameter instances and actual cycle controls."""
    for n in (8, 16, 32, 64, 128, 256, 512, 1024):
        for j in (0, 1, 2, 4, 8, 16):
            for r in (2, 3, 4, 6):
                ncut, d, exponent = (
                    (14 * n // 5, 40 * (j + 1), 20)
                    if r == 2
                    else ((2 * r + 1) * n // 2, 4 * r * r * (j + 1), 8 * r)
                )
                v = r * (n + 1) * (d + 1)
                m = (ncut - n - 1) * (d + r * j + 1)
                check(
                    v > m and exponent * (v - m) >= m,
                    'finite instances of projected counting inequality',
                )
    check(3**9 > 2**14, 'quadratic contact exceeds the real root threshold')
    check(
        5**9 > 2**14 and 2**14 > 5**5,
        'scalar margins alone do not distinguish the quinary map',
    )
    for multiplier, stride, ratio, coefficient, root in (
        (3, 1, 2, 1, 2),
        (5, 2, 8, 7, 4),
    ):
        q = Q(2, multiplier)
        for ncut in (8, 16, 32, 64):
            f = [0] * ncut
            for j in range(1, (ncut - 1) // stride + 1):
                f[stride * j] = coefficient * ratio ** (j - 1)
            p = [1] + [0] * (stride - 1) + [-ratio]
            b = [0] * stride + [coefficient]
            h = add(product(p, f), [-x for x in b])
            check(not any(h[:ncut]), 'positive cycle has high contact')
            check(
                -value(b, q) / value(p, q) == root, 'positive cycle retains actual root'
            )
            check(
                multiplier**stride * q**ncut * sum(abs(x) for x in h) >= root,
                'positive cyclic root pays the residual cost',
            )
    ncut = 64
    f = [0] * ncut
    for j in range(1, ncut // 2):
        f[2 * j] = -(1 << (j - 1))
    p, b = [1, 0, -2], [0, 0, -1]
    h = add(product(p, f), [-x for x in b])
    check(
        not any(h[:ncut]) and -value(b) / value(p) == 4,
        'signed cycle retains root four',
    )
    check(
        value(f) < 0 and 3**2 * Q0**ncut * sum(abs(x) for x in h) < 1,
        'dropping positivity invalidates the unit-radius root test',
    )
    x = 5
    for expected in (7, 10, 5):
        x = (3 * x - 1) // 2 if x % 2 else x // 2
        check(x == expected, 'signed control is an actual cycle')


def main() -> int:
    """Check all retained kernels and lifts, with exact domain coverage."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    parameter_and_cycle_checks()
    trials = json.loads((ASSETS / 'kernels.json').read_text())
    expected = {
        (kind, n, 14 * n // 5, 2)
        for kind in ('ramp', 'three_phase', 'binary', 'nonword')
        for n in (8, 16, 24, 40, 64)
    }
    expected |= {
        (kind, n, (2 * r + 1) * n // 2, r)
        for kind in ('ramp', 'binary', 'nonword')
        for n in (12, 24)
        for r in (3, 4, 6)
    }
    check(
        len(trials) == len(expected) and {key(t) for t in trials} == expected,
        'complete declared 38-kernel input coverage',
    )
    data = {key(trial): check_kernel(trial) for trial in trials}
    counts = Counter()
    for (kind, _, _, _), trial in data.items():
        for row in trial['stats'].values():
            counts['nonzero_images'] += 1
            counts['directional'] += row['directional']
            counts['word_images'] += kind != 'nonword'
            counts['word_positive_directional'] += (
                kind != 'nonword' and row['directional'] and row['gain'] > 1
            )
            if kind == 'nonword':
                check(
                    not row['directional'] or row['gain'] <= 1,
                    'nonword control supplies no certified positive logarithmic gain',
                )
    check(
        dict(counts)
        == {
            'nonzero_images': 202,
            'directional': 198,
            'word_images': 69,
            'word_positive_directional': 65,
        },
        'finite primitive-image table',
    )
    lifts = json.loads((ASSETS / 'fibre_lifts.json').read_text())
    selected = {
        k
        for k in expected
        if (
            k[3] == 2 and k[0] in ('ramp', 'binary', 'nonword') and k[1] in (16, 24, 64)
        )
        or (k[0] == 'binary' and k[1] == 24 and k[3] in (3, 4, 6))
    }
    lift_keys = set()
    for k in selected:
        indices = list(data[k]['stats'])
        if k[0] == 'nonword':
            indices = indices[:2]
        lift_keys |= {(k, i, w) for i in indices for w in (False, True)}
    check(
        len(lifts) == len(lift_keys) == 50
        and {(key(t), t['index'], t['weighted']) for t in lifts} == lift_keys,
        'complete declared 50-lift input coverage',
    )
    certificates, improvements = Counter(), []
    for lift in lifts:
        directional, improvement = check_lift(lift, data[key(lift)])
        certificates['weighted' if lift['weighted'] else 'unweighted'] += directional
        improvements.append(improvement)
    check(
        certificates == {'weighted': 25, 'unweighted': 24}, 'fibre certificate counts'
    )
    print(f'primitive images: {dict(counts)}')
    print(f'fibre directional certificates: {dict(certificates)}')
    print(
        f'norm improvements in bits (display only): {min(improvements):.4f} to '
        f'{max(improvements):.4f}'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
