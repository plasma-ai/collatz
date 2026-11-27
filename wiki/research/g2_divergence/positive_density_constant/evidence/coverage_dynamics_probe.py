#!/usr/bin/env python3
# evidence: entry
"""Exploratory probe of the target-side coverage dynamics and its pre-image graphs.

From the repository root: uv run --no-sync python <this path> [--quick].
The default run uses source precision K = 4 and graph levels M <= 9; --quick
uses K = 3 and M <= 6. Measured cost: about 5 s and under 1 GB for the
default run, about 1 s for --quick.

Objects. Alive classes are w mod 3^M with w = 1 (mod 3), w != 1 (mod 9). The
pre-image graph joins an alive class tau mod 3^(M+1) to its two live
pre-images sigma mod 3^M, tau = 1 + 3 2^(-a) sigma with a <= 6. Its partner
graph on level M joins the two live pre-images of each tau: z ~ 4z and
z ~ z/16 for z = 4 (mod 9), with multiplicities 4 and 2.

Checked clauses (for every level M in range): the partner graph is a single
cycle through all 2 3^(M-2) alive classes; the one-step operator's second
singular value equals sqrt((6 + sqrt(20 + 16 cos(2 pi / 3^(M-2))))/12), the
closed form for a cycle with alternating weights 4 and 2 (dense SVD,
M <= 7).

Arithmetic: the partner-cycle check is exact, on int64 numpy arrays and
Python integers; the singular-value check compares a dense float64 SVD with
the closed form to within 1e-9. tools.Checker for the exit protocol.

Printed observations (exploratory, finite levels, no asymptotic claim): the
two-step operator's second singular value for each M; for every unit source
class b mod 3^K, the ratio of the actual one-step growth of C_L(b) to the
independent model 6(1 - f/2), of u_L to u_(L-1)^2 while u < 1/2, and the
Fourier energy of the uncovered target set in two bands of frequencies prime
to 3, relative to a random subset of the units of the same size: the low band
1..30, and the small dyadic chains +-2^j h < N/2 for h in {1, 5, 7, 11, 13};
and, for the dilated-interval set V = union over j <= m of 2^(-j)[-R, R] in
Z/3^m with R = floor(3^m/(2m)), its density, the probabilities that 2z and
32z - 14 lie in V given z in V, and the same two energies, relative to a
random subset of Z/3^m.
"""

from __future__ import annotations

import math

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sla

from tools import Checker, evidence_parser


def alive(M: int) -> np.ndarray:
    """Return the alive classes mod 3^M in increasing order."""
    w = np.arange(3**M, dtype=np.int64)
    return w[((w % 3) == 1) & ((w % 9) != 1)]


def preimage_graph(M: int) -> sp.csr_matrix:
    """Return the 0/1 incidence matrix from alive classes mod 3^M to alive classes mod 3^(M+1)."""
    left, right = alive(M), alive(M + 1)
    position = -np.ones(3 ** (M + 1), dtype=np.int64)
    position[right] = np.arange(len(right))
    rows = np.concatenate([position[(1 + 3 * pow(2, -a, 3 ** (M + 1)) * left) % 3 ** (M + 1)] for a in range(1, 7)])
    cols = np.tile(np.arange(len(left)), 6)
    return sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(right), len(left)))


def partner_cycle_length(M: int) -> int:
    """Follow z -> 4z (z = 4 mod 9), y -> 16y (y = 7 mod 9) from the first alive class; return the cycle length."""
    modulus = 3**M
    start = int(alive(M)[0])
    x, steps = start, 0
    while True:
        x = (4 * x) % modulus if x % 9 == 4 else (16 * x) % modulus
        steps += 1
        if x == start:
            return steps


def second_singular(A: sp.csr_matrix, dense: bool) -> float:
    """Return the second singular value of A normalized by sqrt(max row sum * max column sum)."""
    scale = math.sqrt(A.sum(axis=1).max() * A.sum(axis=0).max())
    if dense:
        values = np.linalg.svd(A.toarray(), compute_uv=False)
    else:
        values = sla.svds(A.astype(float), k=3, return_singular_vectors=False, maxiter=20000)
    return float(np.sort(values)[::-1][1] / scale)


LOW_BAND = np.array([h for h in range(1, 31) if h % 3])


def small_chains(N: int) -> np.ndarray:
    """Return the frequencies 2^j h and N - 2^j h below N/2, for h in {1, 5, 7, 11, 13} and j >= 0."""
    band = {r for h in (1, 5, 7, 11, 13) for j in range(N.bit_length()) if (h << j) < N // 2 for r in (h << j, N - (h << j))}
    return np.array(sorted(band))


def band_energies(indicator: np.ndarray, units_only: bool) -> tuple[float, float]:
    """Return the mean Fourier energy of a subset of Z/N on LOW_BAND and on small_chains(N), each divided by that
    of a random subset of the same size of the units (units_only) or of Z/N."""
    N = len(indicator)
    population = 2 * N // 3 if units_only else N
    p = indicator.sum() / population
    spectrum = np.abs(np.fft.fft(indicator.astype(np.float64))) ** 2 / (population * p * (1 - p))
    return float(spectrum[LOW_BAND].mean()), float(spectrum[small_chains(N)].mean())


def coverage_ratios(K: int) -> dict[int, tuple[float, ...]]:
    """Return, per depth L, the extreme growth/model and u_L/u_(L-1)^2 ratios and the largest band energies over
    all unit source classes."""
    table: dict[int, list[list[float]]] = {}
    for y in range(3**K):
        if y % 3 == 0:
            continue
        level = K + 1
        covered = np.zeros(3**level, dtype=bool)
        covered[(3 * y + 1) % 3**level] = True
        depth = 0
        while True:
            members = np.nonzero(covered)[0].astype(np.int64)
            f = len(members) / (2 * 3 ** (level - 2))
            nxt = np.zeros(3 ** (level + 1), dtype=bool)
            for a in range(1, 7):
                nxt[(1 + 3 * pow(2, -a, 3 ** (level + 1)) * members) % 3 ** (level + 1)] = True
            depth += 1
            level += 1
            f2 = int(nxt.sum()) / (2 * 3 ** (level - 2))
            growth, squaring, energies = (int(nxt.sum()) / len(members)) / (6 * (1 - f / 2)), [], []
            if 0 < 1 - f < 0.5:
                squaring = [(1 - f2) / (1 - f) ** 2]
            if 0.001 < 1 - f2 < 0.999:
                w = np.arange(3**level, dtype=np.int64)
                uncovered = ((w % 3) == 1) & ((w % 9) != 1) & ~nxt
                targets = np.zeros(3 ** (level - 1), dtype=bool)
                targets[(w[uncovered] - 1) // 3] = True
                energies = [band_energies(targets, units_only=True)]
            row = table.setdefault(depth, [[], [], []])
            row[0].append(growth)
            row[1].extend(squaring)
            row[2].extend(energies)
            covered = nxt
            if f2 == 1.0:
                break
    return {L: (min(g), max(g), min(s) if s else math.nan, max(s) if s else math.nan,
                max(e[0] for e in E) if E else math.nan, max(e[1] for e in E) if E else math.nan)
            for L, (g, s, E) in table.items()}


def dilated_intervals(m: int) -> np.ndarray:
    """Return the indicator of the union over 0 <= j <= m of 2^(-j)[-R, R] in Z/3^m, with R = floor(3^m/(2m))."""
    N, R = 3**m, 3**m // (2 * m)
    base = np.arange(-R, R + 1, dtype=np.int64)
    V = np.zeros(N, dtype=bool)
    for j in range(m + 1):
        V[(pow(2, -j, N) * base) % N] = True
    return V


def main() -> int:
    """Run the checks and print the observations."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    top_level, K = (6, 3) if args.quick else (9, 4)
    print('Pre-image graphs: partner cycle, one-step and two-step second singular values')
    for M in range(3, top_level + 1):
        length = partner_cycle_length(M)
        checker.check(f'M={M}: partner graph is one cycle through all alive classes', length == 2 * 3 ** (M - 2))
        A = preimage_graph(M)
        if M <= 7:
            closed = math.sqrt((6 + math.sqrt(20 + 16 * math.cos(2 * math.pi / 3 ** (M - 2)))) / 12)
            checker.check(f'M={M}: one-step second singular value matches the closed form',
                          abs(second_singular(A, dense=True) - closed) < 1e-9)
        two_step = preimage_graph(M + 1) @ A
        print(f'  M={M}: two-step second singular value {second_singular(two_step, dense=M <= 5):.4f}')
    print(f'Coverage dynamics over every unit source class at K={K}')
    for L, (g_min, g_max, s_min, s_max, low_max, chain_max) in coverage_ratios(K).items():
        print(f'  L={L:2d}: growth/model in [{g_min:.3f}, {g_max:.3f}]   u_L/u_(L-1)^2 in [{s_min:.3f}, {s_max:.3f}]'
              f'   energy at most {low_max:.2f} (low band), {chain_max:.2f} (small chains)')
    print('Dilated-interval sets in Z/3^m')
    for m in ((8, 10) if args.quick else (10, 12, 14)):
        V, N = dilated_intervals(m), 3**m
        z = np.arange(N, dtype=np.int64)
        doubling = (V & V[(2 * z) % N]).sum() / V.sum()
        twisted = (V & V[(32 * z - 14) % N]).sum() / V.sum()
        low, chain = band_energies(V, units_only=False)
        print(f'  m={m}: density {V.mean():.3f}   P(2z in V | z in V) {doubling:.4f}'
              f'   P(32z - 14 in V | z in V) {twisted:.4f}   energy {low:.1f} (low band), {chain:.1f} (small chains)')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
