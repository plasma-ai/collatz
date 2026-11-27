"""Exact finite evidence for the quotient-volume and bank-duality identities.

Run from the repository root. All cases are rebuilt from retained helpers.
No quick mode or cached input. The written argument proves the identities;
these finite checks establish no asymptotic bound.
"""

from __future__ import annotations

import json
import sys
from math import gcd, log2
from pathlib import Path

from flint import fmpq, fmpq_mat, fmpz_mat

from tools import Checker, evidence_parser

BASE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(BASE / 'evidence/util'))
sys.path.insert(0, str(BASE / 'row_repairs/evidence/util'))
# Load this local cumulative module before boundary exposes a namesake helper.
# isort: off
from cumulative import controlled, coordinates, matrix_rows, metric  # noqa: E402
from boundary import conv, raw_kernel, setup, weighted_graph  # noqa: E402
from full_fiber import two_primary  # noqa: E402
# isort: on

CHECKER = Checker(quiet=True)
Prefix = tuple[int, int, int, list[int], int | None]


def ck(test: bool, label: str) -> None:
    """Record an exact predicate and stop immediately on failure."""
    if not CHECKER.check(label, bool(test)):
        raise ArithmeticError(label)


def lg(q: int | fmpq) -> float:
    """Compute a diagnostic logarithm without using it for acceptance."""
    q = fmpq(q)
    return log2(abs(int(q.numerator))) - log2(int(q.denominator))


def gram(M: fmpz_mat) -> fmpq_mat:
    """Return the exact rational Gram matrix of the rows."""
    return fmpq_mat(M * M.transpose())


def source(kind: str, D: int) -> tuple[list[int], Prefix, int]:
    """Reconstruct the retained source and its full original prefix."""
    count = 6 * D + 200
    if kind == 'control':
        return controlled(count)
    return setup(kind, count)


def graph(K: fmpz_mat, c: list[int], D: int, pre: Prefix, kind: str) -> fmpz_mat:
    """Build the complete weighted graph for the selected multiplier."""
    if kind != 'five_cycle':
        return weighted_graph(K, c, D, pre)
    n = D + pre[2]
    weights = [2**i * 5 ** (n - i) for i in range(n + 1)]
    return fmpz_mat(
        [
            [b[j] * weights[j] if j <= D else 0 for j in range(n + 1)]
            + [x * weights[j] for j, x in enumerate([0] * pre[2] + conv(b, c, D + 1))]
            for b in matrix_rows(K)
        ]
    )


def case(kind: str, D: int, L: int) -> dict[str, object]:
    """Check one finite source using exact volume and duality identities."""
    c, pre, sign = source(kind, D)
    K = raw_kernel(c, D, L)
    G = graph(K, c, D, pre, kind)
    half = G.ncols() // 2
    image = fmpz_mat(
        [
            [
                sum(int(G[i, j]) for j in range(half)),
                sign * sum(int(G[i, j]) for j in range(half, 2 * half)),
            ]
            for i in range(G.nrows())
        ]
    )
    IH, U = image.hnf(transform=True)
    ck(U * image == IH and abs(int(U.det())) == 1, 'image HNF')
    nz = [i for i in range(IH.nrows()) if any(IH[i, j] for j in range(2))]
    zero = [i for i in range(IH.nrows()) if i not in nz]
    out: dict[str, object] = {
        'kind': kind,
        'D': D,
        'L': L,
        'source_rank': K.nrows(),
        'image_rank': len(nz),
    }
    if L > 2 * D:
        ck(len(nz) <= 1, 'contact rank ceiling')
    if len(nz) != 2:
        if pre[-1]:
            vals = image * fmpz_mat([[pre[-1]], [1]])
            out['every_image_root'] = not any(vals)
            ck(not any(vals), 'rank-one control retains its exact bank root')
        return out
    IE = fmpz_mat([matrix_rows(IH)[i] for i in nz])
    H, _, bits = two_primary(IE)
    odd = abs(int(IE.det())) // 2**bits
    Q = gram(G)
    S = (fmpq_mat(image.transpose()) * Q.inv() * fmpq_mat(image)).inv()
    qm = fmpq_mat(H) * S * fmpq_mat(H.transpose())
    if zero:
        K0 = fmpz_mat([matrix_rows(U * K)[i] for i in zero])
        G0 = fmpz_mat([matrix_rows(U * G)[i] for i in zero])
        kernel_det = gram(G0).det()
    else:
        K0 = fmpz_mat(0, D + 1)
        G0 = fmpz_mat(0, G.ncols())
        kernel_det = fmpq(1)
    ck(qm.det() * odd**2 == Q.det() / kernel_det, 'odd-corrected volume identity')
    # Primitive polynomial division preserves the integer coefficient kernel.
    # Degree reduction must keep L fixed, not replace it by L-2.
    Km = raw_kernel(c, D - 1, L)
    ck(Km.nrows() == K0.nrows(), 'kernel degree-drop rank')
    if Km.nrows():
        mult = 5 if kind == 'five_cycle' else 3
        lifted = fmpz_mat([conv(b, [-2, mult], D + 1) for b in matrix_rows(Km)])
        V = coordinates(lifted, K0)
        ck(abs(int(V.det())) == 1, 'exact integral factor kernel, no correction')
        ck(graph(lifted, c, D, pre, kind) == V * G0, 'kernel graph equality')
        gm = graph(Km, c, D - 1, pre, kind)
        n = gm.ncols() // 2
        factor = 2 * mult
        diff = []
        for row in matrix_rows(gm):
            nr = []
            for block in (row[:n], row[n:]):
                nr += (
                    [-factor * block[0]]
                    + [factor * (block[j - 1] - block[j]) for j in range(1, n)]
                    + [factor * block[-1]]
                )
            diff.append(nr)
        ck(fmpz_mat(diff) == V * G0, 'weighted finite-difference transport')
    V0 = L + sum(pre[:3])
    r = metric(G, image, V0, pre[-1])
    a = fmpq(r['gauss_gram'][0][0])
    b = fmpq(r['gauss_gram'][1][1])
    cross = fmpq(r['gauss_gram'][0][1])
    det = qm.det()
    Mvol = V0 - lg(G.ncols()) / 2 - lg(det) / 4
    beta = lg(det) / 2 - lg(a)
    ck(a <= b and 2 * abs(cross) <= a, 'exact Gauss reduction')
    ck(3 * a * b <= 4 * det <= 4 * a * b, 'exact split error bound')
    if kind == 'thue' and D == 16 and L == 32:
        ck(odd == 3, 'literal odd-index counterexample')
    out.update(
        two_index=bits,
        odd_index_bits=lg(odd),
        kernel_rank=len(zero),
        Mvol=Mvol,
        beta=beta,
        margin=r['margin'],
        roots=r['roots'],
        log2detS=lg(S.det()),
        log2detQ=lg(det),
        N=G.ncols(),
        V0=V0,
    )
    if pre[-1]:
        Y = pre[-1]
        w = fmpq_mat([[Y, 1]])
        root = fmpq_mat([[1, -Y]])
        dual2 = (w * S.inv() * w.transpose())[0, 0]
        root2 = (root * S * root.transpose())[0, 0]
        ck(root2 == S.det() * dual2, 'exact dual/root identity')
        vals = H * fmpz_mat([[Y], [1]])
        content = gcd(*(int(x) for x in vals))
        ck(
            content > 0 and content & (content - 1) == 0,
            'bank functional content is dyadic',
        )
        v = content.bit_length() - 1
        t = 2**bits // content
        ck(
            all(
                x.denominator == 1 for x in fmpq_mat([[t, -t * Y]]) * fmpq_mat(H).inv()
            ),
            'root step membership',
        )
        ck(t * t * root2 == det * dual2 / content**2, 'root-step volume/dual identity')
        ck(dual2 <= max(1, Y) ** 2 * G.ncols(), 'universal dual upper bound')
        if kind == 'control' and D == 16:
            ck(
                t * t * root2 != 2 ** (2 * V0) * dual2,
                'incorrect proposed dual normalization fails',
            )
        out.update(
            bank=Y,
            functional_v2=v,
            root_step_bits=bits - v,
            dual_log2=lg(dual2) / 2,
            proposed_dual_scale_error=lg(t * t * root2) / 2 - V0 - lg(dual2) / 2,
            root_cost_log2=lg(t * t * root2) / 2,
        )
    return out


def main() -> int:
    """Run every retained finite case without a quick or cached mode."""
    evidence_parser(__doc__, quick=False).parse_args()
    cases = [('thue', D, L) for D in (16, 32) for L in (2 * D, 2 * D - 8, 2 * D + 1)]
    cases += [('control', D, 2 * D) for D in (8, 16, 32)]
    cases += [('seed7', D, 2 * D) for D in (2, 3, 4, 8, 16)]
    cases += [('seed27', 8, 14), ('minuscycle', 4, 8), ('five_cycle', 4, 8)]
    for args in cases:
        print(json.dumps(case(*args)), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
