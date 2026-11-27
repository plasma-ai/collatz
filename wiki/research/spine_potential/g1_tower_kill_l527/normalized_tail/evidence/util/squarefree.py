"""First test of bounded squarefree pencils and the late aligned-lattice input."""

from __future__ import annotations

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from flint import fmpq_poly, fmpz_mat

from .harness import CHECKER, check

REPO = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
CORE = REPO / 'wiki/theory/g1_tower/L3000_aligned_hankel_lattice/evidence/util/core.py'
SPEC = spec_from_file_location('aligned_coefficient_core', CORE)
ALIGNED = module_from_spec(SPEC)
SPEC.loader.exec_module(ALIGNED)
ALIGNED.CHECKER = CHECKER
ALIGNED.ck = lambda ok, label: check(ok, 'aligned core: ' + label)
coefficients, raw_value, v2 = ALIGNED.coefficients, ALIGNED.raw_value, ALIGNED.v2


def squarefree(p):
    return bool(p) and p.gcd(p.derivative()).degree() == 0


def norm(p):
    return sum(abs(int(c)) for c in p)


def one_pair(p, q, n):
    common = p.gcd(q)
    check(squarefree(common), 'squarefree common divisor')
    candidates = [(t, p + t * q) for t in range(2 * n - 1)]
    valid = [(t, value) for t, value in candidates if squarefree(value)]
    check(bool(valid), 'bounded pencil has a squarefree member')
    t, value = valid[0]
    check(
        norm(value) <= (2 * n - 1) * max(norm(p), norm(q)), 'bounded selection height'
    )
    return {
        't': t,
        'gcd_degree': common.degree(),
        'height_bits': norm(value).bit_length(),
    }


def run():
    X = fmpq_poly([0, 1])
    for a in range(1, 5):
        for b in range(1, 5):
            if a == b:
                continue
            p, q = (X - a) ** 2 * (X - b), (X - a) * (X - b) ** 2
            check(
                not squarefree(p) and not squarefree(q),
                'neither generator is squarefree',
            )
            one_pair(p, q, 3)
    p, q = (X - 1) ** 2, X * (X - 1) ** 2
    check(not squarefree(p.gcd(q)), 'repeated common-factor countermodel')
    for t in range(9):
        check(not squarefree(p + t * q), 'pencil cannot remove a common double root')
    rows = []
    for n in (7, 14):
        inputs, values = [], []
        for shift in range(n + 1):
            cs, den, content = coefficients(n, shift)
            inputs.append(cs + [0] * (n + 1 - len(cs)))
            values.append(raw_value(n, shift) + v2(den) - v2(content))
        V = max(values)
        B = fmpz_mat([[c << (V - v) for c in row] for row, v in zip(inputs, values)])
        check(B.det() != 0, 'finite full rank')
        reduced, transform = B.lll(transform=True)
        check(
            transform * B == reduced and abs(transform.det()) == 1,
            'exact lattice basis',
        )
        polys = [
            fmpq_poly([int(reduced[i, j]) for j in range(n + 1)]) for i in range(n + 1)
        ]
        polys.sort(key=norm)
        result = one_pair(polys[0], polys[1], n)
        result.update(
            n=n,
            V=V,
            two_height_bits=[norm(p).bit_length() for p in polys[:2]],
            first_jet_loss=89 * (n // 7) ** 2 + 45 * (n // 7) - 4,
        )
        rows.append(result)
    return rows
