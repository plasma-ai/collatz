#!/usr/bin/env python3
# evidence: entry
"""Exploratory table of the offset law mu_n: Fourier decay and pointwise minima.

From the repository root: uv run --no-sync python <this path> [--quick].
The default run tabulates levels n <= 15; --quick stops at n = 12. Measured
cost: under ten seconds and under 3 GB of memory for the default run.

Objects. W is a random word with independent letters, P(a) = 2^{-a}, and
mu_n is the law of off(W_{<=n}) mod 3^n, off(w) = sum_i 3^{i-1} 2^{-deg_i(w)},
computed exactly in floating point from the prepend identity
mu_n(y) = sum_a 2^{-a} mu_{n-1}((2^a y - 1)/3 mod 3^{n-1}) over the letters
with 2^a y = 1 mod 3, letters truncated at a <= 70 (each level loses at most
2^{-70} of mass). rho_n = 3^n mu_n is the residue density.

Checked clauses (sanity of the computed laws, not of any conjecture): mass
1 up to truncation and rounding (1e-12); mu_n vanishes on multiples of 3;
projectivity, mu_n reduced mod 3^{n-1} equals mu_{n-1}; every unit class has
positive density.

Printed observations (exploratory, finite levels only, no asymptotic claim):
M_n = max |mu_n^(xi)| over xi prime to 3 and n^2 M_n; the minimum of rho_n
over unit residues and rho_n(1); the one-level mixing mean |rho_n - rho_{n-1}|.
"""

from __future__ import annotations

import numpy as np

from tools import Checker, evidence_parser


LETTERS = 70


def next_law(previous: np.ndarray, n: int) -> np.ndarray:
    """Return mu_n from mu_{n-1} by the prepend identity off(a w) = 2^{-a}(1 + 3 off(w))."""
    modulus = 3**n
    base = (1 + 3 * np.arange(3 ** (n - 1), dtype=np.int64)) % modulus
    inverse = pow(2, -1, modulus)
    law = np.zeros(modulus)
    factor = 1
    for a in range(1, LETTERS + 1):
        factor = (factor * inverse) % modulus
        law += np.bincount((factor * base) % modulus, weights=previous * 2.0 ** (-a), minlength=modulus)
    return law


def main() -> int:
    """Tabulate the observations and run the sanity checks."""
    args = evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    top = 12 if args.quick else 15
    law = np.array([1.0])
    print(' n   M_n       n^2 M_n   min rho_n   rho_n(1)   mean|rho_n - rho_(n-1)|')
    for n in range(1, top + 1):
        previous, law = law, next_law(law, n)
        modulus = 3**n
        residues = np.arange(modulus)
        units = (residues % 3) != 0
        rho = modulus * law
        projected = np.bincount(residues % 3 ** (n - 1), weights=law, minlength=3 ** (n - 1))
        checker.check(f'n={n}: total mass 1 up to truncation and rounding', abs(law.sum() - 1) < 1e-12)
        checker.check(f'n={n}: no mass on multiples of 3', not law[~units].any())
        checker.check(f'n={n}: projectivity mod 3^(n-1)', np.abs(projected - previous).max() < 1e-12)
        checker.check(f'n={n}: every unit class has positive density', bool((rho[units] > 0).all()))
        spectrum = np.abs(np.fft.fft(law))
        spectrum[::3] = 0
        top_coefficient = spectrum.max()
        mixing = np.abs(rho - 3 ** (n - 1) * previous[residues % 3 ** (n - 1)]).mean()
        print(f'{n:2d}  {top_coefficient:.5f}  {n * n * top_coefficient:8.3f}  '
              f'{rho[units].min():.4f}      {rho[1 % modulus]:.4f}     {mixing:.4f}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
