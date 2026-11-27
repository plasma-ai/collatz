"""Exact finite checks for the few-mode and clean-window source proofs."""

# ruff: noqa: E402
from __future__ import annotations

import importlib.util
import math
import sys
from collections.abc import Callable
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
UTIL = (
    ROOT
    / 'wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/evidence/util'
)
sys.path.insert(0, str(UTIL))
import stride_hankel as sh
from flint import fmpq, fmpq_mat
from source_checks import checker as checker, require


def defect(i: int, name: str) -> int:
    """Return the exact binary defect for a retained complete word."""
    if name == 'single8':
        return int(i == 8)
    if name == 'alt':
        return i % 2
    if name == 'pow4':
        return int(i > 0 and (i & (i - 1)) == 0 and (i.bit_length() - 1) % 2 == 0)
    if name == 'tm':
        return i.bit_count() % 2
    return 0


sh.defect = defect


def valuation(x: fmpq) -> int:
    """Return the two-adic order of a nonzero rational."""
    return sh.valuation(int(x.p), 2) - sh.valuation(int(x.q), 2)


def price(
    determinant: Callable[[fmpq], fmpq], degree: int, raw_order: int, name: str
) -> dict[str, object]:
    """Clear the complete original polynomial and check its source valuation."""
    polynomial = sh.interpolate([determinant(sh.Q(j)) for j in range(degree + 1)])
    require(
        polynomial(sh.Q(degree + 2)) == determinant(sh.Q(degree + 2)),
        'interpolation checked away from interpolation nodes',
    )
    pp, den, content = sh.primitive(polynomial)
    coefficients = [int(x) for x in pp]
    require(pp.degree() == degree, 'degree retained at original source')
    require(math.gcd(*coefficients) == 1, 'complete coefficient gcd divided')
    predicted = raw_order + sh.valuation(den, 2) - sh.valuation(content, 2)
    bits = max(8192, predicted + 1024)
    for precision in (bits, bits + 257):
        source = sh.source(precision, name)
        value = sh.evalmod(pp, source, 1 << precision)
        require(value != 0, 'source value resolved at independent word precision')
        require(
            sh.valuation(value, 2) == predicted, 'exact ordinary-word source valuation'
        )
    norm = sum(abs(x) for x in coefficients)
    return {
        'degree': degree,
        'H': predicted,
        'norm_bits': math.log2(norm),
        'gain_per_degree': (predicted - math.log2(norm)) / degree,
        'exact_positive_gain': norm < (1 << predicted),
        'coefficients': [str(x) for x in coefficients],
        'least_denominator': str(den),
        'full_gcd': str(content),
        'bits': bits,
    }


def alternating(N: int) -> dict[str, object]:
    """Rebuild a four-mode determinant for the alternating defect."""
    q, r = sh.csk.q, sh.csk.R
    z0, z1 = sh.csk.zs
    c0, c1 = sh.csk.cs
    qb = q**4
    nodes = [r * q * z0 * z0, r * q * z1 * z1, r * q**3 * z0 * z0, r * q**3 * z1 * z1]
    weights = [c0, c1, r * c0 * z0, r * c1 * z1]
    require([valuation(x) for x in nodes] == [87, 97, 107, 117], 'four node valuations')
    require(
        [valuation(x) for x in weights] == [0, 28, 39, 72], 'four weight valuations'
    )
    ordinary, E = [], 0
    for i in range(4 * N):
        E += i % 2
        ordinary.append(r**E * q ** (i * (i - 1) // 2) * (c0 * z0**i + c1 * z1**i))
    heads = [sh.Q(0)]
    for k in range(2 * N):
        f = qb ** (k * (k - 1) // 2) * sum(d * a**k for d, a in zip(weights, nodes))
        require(
            f == ordinary[2 * k] + ordinary[2 * k + 1],
            'grouped complete deposit identity',
        )
        heads.append(heads[-1] + f)

    def determinant(x: fmpq) -> fmpq:
        return fmpq_mat(
            N,
            N,
            [
                qb ** (-(i + j) * (i + j - 1) // 2)
                * (27 * x + 35 + 16 * sh.csk.C7 * heads[i + j])
                for i in range(N)
                for j in range(N)
            ],
        ).det()

    raw = 0
    for j in range(N):
        ell, u = divmod(j, 4)
        av = valuation(nodes[u]) + 40 * ell
        wv = valuation(weights[u]) + ell * valuation(nodes[u]) + 20 * ell * (ell - 1)
        raw += wv + 2 * (N - 1 - j) * av
    if N % 4 == 0:
        n = N // 4
        require(
            raw == 240 * n**3 + 1356 * n * n - 333 * n,
            'exact four-mode order polynomial',
        )
    row = price(determinant, N, N * 11 + raw, 'alt')
    row.update(N=N, raw_moment_order=raw)
    return row


def moment_order(N: int, c: int) -> int:
    """Sum the unique least two-mode moment term."""
    total = 0
    for j in range(N):
        ell, u = divmod(j, 2)
        av = 38 + 5 * j
        wv = 5 * ell * ell + 33 * ell + (28 + 5 * ell if u else 0)
        total += wv + (c + 2 * (N - 1 - j)) * av
    return total


def clean_window(N: int, c: int, m: int) -> dict[str, object]:
    """Check a powers-of-four clean window at the complete source."""
    maxk = c + 2 * N - 2
    require(maxk < m, 'head fits strictly inside the clean interval')
    require(all(defect(k, 'pow4') == 0 for k in range(c, m)), 'actual clean interval')
    heads, E = [sh.Q(0)], 0
    for k in range(maxk + 1):
        E += defect(k, 'pow4')
        f = (
            sh.csk.R**E
            * sh.csk.q ** (k * (k - 1) // 2)
            * sum(d * a**k for d, a in zip(sh.csk.cs, sh.csk.zs))
        )
        heads.append(heads[-1] + f)

    def determinant(x: fmpq) -> fmpq:
        return fmpq_mat(
            N,
            N,
            [
                sh.csk.q ** (-(c + i + j) * (c + i + j - 1) // 2)
                * (27 * x + 35 + 16 * sh.csk.C7 * heads[c + i + j])
                for i in range(N)
                for j in range(N)
            ],
        ).det()

    raw = moment_order(N, c)
    threshold = 10 * maxk * (maxk - 1) // 2 + raw - moment_order(N - 1, c)
    require(
        5 * m * m + 33 * m > threshold, 'future defect beyond exact stability threshold'
    )
    if N % 2 == 0:
        require(
            24 * raw == 50 * N**3 + 975 * N * N - 902 * N + c * (60 * N * N + 852 * N),
            'exact shifted two-mode order polynomial',
        )
    row = price(determinant, N, N * (11 + E) + raw, 'pow4')
    row.update(
        N=N,
        c=c,
        m=m,
        E=E,
        stability_threshold=threshold,
        perturbation_order=5 * m * m + 33 * m,
    )
    return row


def operator_check(s: int, c: int) -> dict[str, int]:
    """Test every shifted operator boundary in the declared finite grid."""
    variable = sh.Poly([0, 1])
    nodes = (2, 5, 7, 11)[:s]
    stop = 40
    forcing = [sum(a ** (c + n) for a in nodes) for n in range(stop + 1)]
    values = [sh.Poly([11, 3, 0, 7])]
    for n in range(1, stop + 1):
        values.append(variable ** (c + n - 1) * (values[-1] - forcing[n - 1]))
    for level in range(1, 5):
        transformed = values[:]
        for h in range(level):
            for a in nodes:
                transformed = [
                    transformed[n] - a * variable**h * transformed[n - 1]
                    if n
                    else transformed[0]
                    for n in range(len(transformed))
                ]
        for n in range(s * level, stop + 1):
            bound = level * n - (s + 1) * level * (level + 1) // 2
            polynomial = transformed[n]
            require(
                all(polynomial[j] == 0 for j in range(max(0, bound))),
                ('finite-forcing shifted boundary', s, c, level, n),
            )
    return {'s': s, 'c': c, 'levels': 4, 'last_relative_index': stop}


def controls() -> None:
    """Preserve actual cycle roots and the signed multiplier identity."""
    path = (
        ROOT
        / 'wiki/theory/g1_tower/L3968_mixed_gap_hankel_certificates/evidence/util/hankel.py'
    )
    spec = importlib.util.spec_from_file_location(
        'retained_mixed_hankel_controls', path
    )
    if spec is None or spec.loader is None:
        raise ImportError('Cannot load retained mixed Hankel controls')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.controls()
    for multiplier, eta, cycle in ((3, -1, (5, 7, 10)), (5, 1, (1, 3, 8, 4, 2))):
        for i, x in enumerate(cycle):
            y = (multiplier - 2) * x + eta
            nxt = (multiplier * x + eta) // 2 if x % 2 else x // 2
            require(
                nxt == cycle[(i + 1) % len(cycle)], 'actual generalized shortcut cycle'
            )
            transported = (multiplier - 2) * nxt + eta
            require(
                2 * transported == (multiplier * y if x % 2 else y + eta),
                'signed deposit and multiplier transported together',
            )
    require(3**5 < 2**8, 'rational upper bound for log base two of three')
    require(5**5696 > 2**9125, 'four-mode leading estimate fails at multiplier five')
    require(5**1760 > 2**2835, 'clean-window leading estimate fails at multiplier five')


def stability_counterexample() -> dict[str, object]:
    """Check that equal matrix heads need not have equal source valuations."""
    pure = sh.construct(4, 1, name='zero', offset=1)
    changed = sh.construct(4, 1, name='single8', offset=1)
    require(
        pure['primitive_coefficients'] == changed['primitive_coefficients'],
        'same complete polynomial before the later defect',
    )
    require(
        (pure['H'], changed['H']) == (1199, 1191),
        'later defect changes exact valuation despite identical head',
    )
    return {'pure': pure, 'changed': changed}
