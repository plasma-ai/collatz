"""First test of unsectioned polynomial certificates and sum-of-squares norms.

All coefficient equations, lifts, primitive content, and integer-root tests
are exact. Displayed logarithms describe rational bounds, never certify them.
"""

from __future__ import annotations

import importlib
import itertools
import json
import math
import sys
import types
from fractions import Fraction as Q
from pathlib import Path

import flint

from .validation import ensure

ROOT = next(
    path
    for path in Path(__file__).resolve().parents
    if (path / 'pyproject.toml').is_file()
)
OWNER = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values'
pkg = types.ModuleType('full_coefficient_fibers')
pkg.__path__ = [str(OWNER / 'evaluation_fibers/evidence/util')]
sys.modules[pkg.__name__] = pkg
c = importlib.import_module(pkg.__name__ + '.common')
b = importlib.import_module(pkg.__name__ + '.sections')
OUT = Path(__file__).resolve().parents[1] / 'output'
OUT.mkdir(exist_ok=True)
flint.ctx.threads = 1


def lg(q):
    return math.log2(q.numerator) - math.log2(q.denominator)


def roots(poly):
    if not poly:
        return None
    out = []
    for factor, _ in poly.factor()[1]:
        if factor.degree() == 1:
            a, d = int(factor[0]), int(factor[1])
            if -a % d == 0 and -a // d > 0:
                out.append(-a // d)
    return sorted(out)


def evalq(poly, L, p):
    return sum(int(poly[i]) * 2**i * p ** (L - i) for i in range(L + 1))


def primitive_stat(poly, W, alpha, precision):
    coeffs = list(map(int, poly.coeffs()))
    content = math.gcd(*coeffs)
    z = [v // content for v in coeffs]
    value = sum(v * pow(alpha, i, 2**precision) for i, v in enumerate(z)) % 2**precision
    order = c.v2(value) if value else precision
    gain = Q(2**order * content, 1) / W
    return {
        'polynomial': coeffs,
        'primitive': z,
        'content': content,
        'order': order,
        'order_is_lower_bound': value == 0,
        'W': str(W),
        'gain': str(gain),
        'gain_bits': lg(gain),
        'positive_integer_roots': roots(flint.fmpz_poly(z)),
    }


def finite_sum(f, L, p):
    return sum(Q(f.get(n, 0) * 2**n, p**n) for n in range(L + 1))


def norm(coeff, L, F, p):
    return sum(
        sum(abs(int(A[i])) * 2**i * p ** (L - i) for i in range(L + 1)) * (1 + F) ** k
        for k, A in enumerate(coeff[1:], 1)
    )


def run_case(name, f, L, M, D, p=3, e=1, bank=None):
    precision = 2048
    mod = 2**precision
    alpha = (
        -e
        * sum(
            v * pow(2 * pow(p, -1, mod), n, mod) for n, v in f.items() if n < precision
        )
        % mod
    )
    ff = flint.fmpz_poly([f.get(n, 0) for n in range(2 * M + 2)])
    powers = [flint.fmpz_poly([1])]
    for _ in range(D):
        powers.append(powers[-1].mul_low(ff, 2 * M + 2))
    rows = [
        [int(powers[k][n - i]) for n in range(L + 1, M + 1)]
        for k in range(1, D + 1)
        for i in range(L + 1)
    ]
    for j in range(M - L):
        g = math.gcd(*(r[j] for r in rows))
        if g:
            for r in rows:
                r[j] //= g
    equations = flint.fmpz_mat(rows)
    K = b.integer_kernel(equations)
    F = finite_sum(f, L, p)
    weights = [
        Q(2**i * p ** (L - i)) * (1 + F) ** k
        for k in range(1, D + 1)
        for i in range(L + 1)
    ]
    denominator = math.lcm(*(w.denominator for w in weights))
    iw = [int(w * denominator) for w in weights]
    weighted = flint.fmpz_mat([[int(v) * w for v, w in zip(r, iw)] for r in K.tolist()])
    _, U = weighted.lll(transform=True)
    V = U * K
    ensure(
        not any((int(v) for r in (V * equations).tolist() for v in r)),
        'Exact obligation: not any((int(v) for r in (V * equations).tolist() for v in r))',
    )
    certs = []
    for vector in V.tolist():
        A = [
            flint.fmpz_poly(vector[(k - 1) * (L + 1) : k * (L + 1)])
            for k in range(1, D + 1)
        ]
        total = sum(
            (A[k - 1].mul_low(powers[k], 2 * M + 2) for k in range(1, D + 1)),
            flint.fmpz_poly(),
        )
        ensure(
            not any((total[n] for n in range(L + 1, M + 1))),
            'Exact obligation: not any((total[n] for n in range(L + 1, M + 1)))',
        )
        B = flint.fmpz_poly([total[n] for n in range(L + 1)])
        # Coefficients in the original bank variable Z, with C(q,-e f)=0
        # through the prescribed window.
        coeff = [-B] + [A[k - 1] * ((-e) ** k) for k in range(1, D + 1)]
        R = flint.fmpz_poly([evalq(v, L, p) for v in coeff])
        if not R:
            continue
        W = norm(coeff, L, F, p)
        stat = primitive_stat(R, W, alpha, precision)
        stat['coefficient_lift'] = list(map(int, vector))
        certs.append((stat, coeff, R))
        if bank is not None:
            ensure(alpha == bank % mod, 'Exact obligation: alpha == bank % mod')
            value = int(R(bank))
            if value:
                primitive_value = value // stat['content']
                ensure(
                    c.v2(primitive_value) == stat['order'],
                    "Exact obligation: c.v2(primitive_value) == stat['order']",
                )
                ensure(
                    2 ** stat['order'] <= abs(primitive_value),
                    "Exact obligation: 2 ** stat['order'] <= abs(primitive_value)",
                )
                if e == 1:
                    ensure(
                        abs(value) <= bank**D * W,
                        'Exact obligation: abs(value) <= bank ** D * W',
                    )
    image_rank = (
        flint.fmpz_mat([[int(R[i]) for i in range(D + 1)] for _, _, R in certs]).rank()
        if certs
        else 0
    )
    joint = flint.fmpz_poly()
    for _, _, R in certs:
        joint = joint.gcd(R)
    allowed = [s for s, _, _ in certs if s['positive_integer_roots'] == []]
    best = max(allowed, key=lambda s: Q(s['gain']), default=None)
    prefix_checks = 0
    if p == 3 and e == 1:
        E = c.even_counts(f, M + 1)
        for nu in [M + E[M] + 1, M + E[M] + 9]:
            ensure(nu < precision, 'Exact obligation: nu < precision')
            r = alpha % 2**nu or 2**nu
            ensure(r >= 2, 'Exact obligation: r >= 2')
            literal = orbit_f(r - 1, p, e, nu)
            ensure(
                all((literal.get(n, 0) == f.get(n, 0) for n in range(M + 1))),
                'Exact obligation: all((literal.get(n, 0) == f.get(n, 0) for n in range(M + 1)))',
            )
            for s, _, R in certs:
                if s['positive_integer_roots'] != []:
                    continue
                actual = int(R(r))
                g = s['content']
                kappa = min(nu, s['order'])
                ensure(
                    actual and actual % g == 0,
                    'Exact obligation: actual and actual % g == 0',
                )
                ensure(
                    actual // g % 2**kappa == 0,
                    'Exact obligation: actual // g % 2 ** kappa == 0',
                )
                ensure(
                    2**kappa <= abs(actual // g) <= Q(r**D) * Q(s['W']) / g,
                    "Exact obligation: 2 ** kappa <= abs(actual // g) <= Q(r ** D) * Q(s['W']) / g",
                )
                prefix_checks += 1
    # Pick the smallest-cost pair with no common positive integer root,
    # then check its entire squared residual and evaluation polynomial.
    pairs = []
    for i, j in itertools.combinations(range(len(certs)), 2):
        si, _, Ri = certs[i]
        sj, _, Rj = certs[j]
        if roots(Ri.gcd(Rj)) == []:
            pairs.append((min(Q(si['gain']), Q(sj['gain'])), i, j))
    square = None
    if pairs:
        _, i, j = max(pairs)
        _, Ci, Ri = certs[i]
        _, Cj, Rj = certs[j]
        Cnew = [flint.fmpz_poly() for _ in range(2 * D + 1)]
        for coeff in (Ci, Cj):
            for a in range(D + 1):
                for d in range(D + 1):
                    Cnew[a + d] += coeff[a] * coeff[d]
        Rnew = flint.fmpz_poly([evalq(v, 2 * L, p) for v in Cnew])
        ensure(Rnew == Ri**2 + Rj**2, 'Exact obligation: Rnew == Ri ** 2 + Rj ** 2')
        direct = flint.fmpz_poly()
        fp = flint.fmpz_poly([1])
        for k, A in enumerate(Cnew):
            direct += (A * ((-e) ** k)).mul_low(fp, 2 * M + 2)
            fp = fp.mul_low(ff, 2 * M + 2)
        ensure(not direct, 'Exact obligation: not direct')
        ensure(roots(Rnew) == [], 'Exact obligation: roots(Rnew) == []')
        Fnew = finite_sum(f, 2 * L, p)
        Wnew = norm(Cnew, 2 * L, Fnew, p)
        square = primitive_stat(Rnew, Wnew, alpha, precision)
        square['source_indices'] = [i, j]
        square['coefficient_polynomials'] = [list(map(int, A.coeffs())) for A in Cnew]
        square['degree'] = 2 * D
        square['normalized_bits_per_degree'] = square['gain_bits'] / (2 * D)
        if bank is not None:
            ensure(int(Rnew(bank)) > 0, 'Exact obligation: int(Rnew(bank)) > 0')
            if e == 1:
                ensure(
                    int(Rnew(bank)) <= bank ** (2 * D) * Wnew,
                    'Exact obligation: int(Rnew(bank)) <= bank ** (2 * D) * Wnew',
                )
    result = {
        'name': name,
        'L': L,
        'M': M,
        'D': D,
        'p': p,
        'e': e,
        'bank': bank,
        'kernel_rank': K.nrows(),
        'image_rank': image_rank,
        'finite_realizer_checks': prefix_checks,
        'F': str(F),
        'joint_gcd': list(map(int, joint.coeffs())),
        'joint_positive_integer_roots': roots(joint),
        'best_individual': best,
        'square': square,
        'certificates': [s for s, _, _ in certs],
    }
    print(
        {
            'name': name,
            'L': L,
            'M': M,
            'D': D,
            'rank': image_rank,
            'joint_roots': result['joint_positive_integer_roots'],
            'best_bits_per_D': None if best is None else best['gain_bits'] / D,
            'square_bits_per_D': None
            if square is None
            else square['normalized_bits_per_degree'],
        },
        flush=True,
    )
    return result


def orbit_f(seed, p, e, size):
    bits = []
    for _ in range(size):
        bits.append(seed % 2)
        seed = (p * seed + e) // 2 if seed % 2 else seed // 2
    return c.series_from_parities(bits)[0]


def main():
    bits = []
    for s in range(1, 45):
        ceil = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        bits += [1] * (4 * s) + [0] * (1 + 6 * s - 2 * ceil)
    allzero = c.series_from_parities(bits)[0]
    result = []
    for name, f in [
        ('strict_tm', c.word(2048, 'tm')),
        ('shallow', c.word(2048, 'shallow')),
        ('allzero', allzero),
    ]:
        for L, M, D in [(6, 15, 2), (10, 27, 2), (10, 37, 3), (8, 37, 4)]:
            result.append(run_case(name, f, L, M, D))
    for p, e, x in [
        (3, 1, 1),
        (3, 1, 6),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, -1, 1),
        (5, 1, 7),
    ]:
        result.append(
            run_case(
                f'control_{p}_{e}_{x}',
                orbit_f(x, p, e, 4200),
                6,
                15,
                2,
                p,
                e,
                (p - 2) * x + e,
            )
        )
    result.append(run_case('allzero', allzero, 63, 186, 2))
    (OUT / 'nonaffine_norms.json').write_text(json.dumps(result, indent=2) + '\n')
    print('PASS', len(result), flush=True)


if __name__ == '__main__':
    main()
