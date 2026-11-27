"""Projection of the actual fine fluctuation onto dyadic Fourier packets.

Uses the actual coarse-law weight P mu, not unweighted global L2. Finite
float64 diagnostic only. The Gram solve is independently checked by its
residual and the energy cannot exceed the total conditional energy.
"""

import numpy as np

from .posterior import digit


def projection(mu, exponents):
    nmod = len(mu)
    low, _, _, _, energy = digit(mu)
    base = np.tile(low / 3, 3)
    freq = np.array([pow(2, s, nmod) for s in exponents], dtype=np.int64)
    freq = np.r_[freq, -freq % nmod]
    if not len(set(map(int, freq))) == len(freq):
        raise ArithmeticError(
            "Finite mathematical check failed: len(set(map(int, freq))) == len(freq)"
        )
    coeff = np.fft.fft(mu)[freq]
    base_fourier = np.fft.fft(base)
    gram = base_fourier[(freq[:, None] - freq[None, :]) % nmod]
    solution = np.linalg.solve(gram, coeff)
    residual = np.max(np.abs(gram @ solution - coeff))
    span_energy = float(np.vdot(coeff, solution).real)
    length = len(exponents)
    c = np.empty((2 * length, 2), dtype=complex)
    c[:, 0] = 1 / (2 * length)
    c[:length, 1] = -1j / (2 * length)
    c[length:, 1] = 1j / (2 * length)
    packet_gram = c.conj().T @ gram @ c
    packet_coeff = c.conj().T @ coeff
    packet_energy = float(
        np.vdot(packet_coeff, np.linalg.solve(packet_gram, packet_coeff)).real
    )
    total = 2 * energy
    if not residual < 1e-10:
        raise ArithmeticError("Finite mathematical check failed: residual < 1e-10")
    if not -1e-10 <= packet_energy <= span_energy + 1e-10 <= total + 1e-10:
        raise ArithmeticError(
            "Finite mathematical check failed: -1e-10 <= packet_energy <= span_energy + 1e-10 <= total + 1e-10"
        )
    return {
        "exponents": [int(exponents[0]), int(exponents[-1])],
        "normalized_energy_total": total,
        "dyadic_span_fraction": span_energy / total,
        "coherent_packet_fraction": packet_energy / total,
        "gram_min_eigenvalue": float(np.linalg.eigvalsh(gram).min()),
        "solve_residual": float(residual),
    }
