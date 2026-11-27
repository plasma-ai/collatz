"""Exact dilation-chain tests and exploratory charged source transport.

The finite Fourier identities are exact.  Every sampled torus integral is
only a diagnostic; neither a Haar bound nor a cofinal source claim is made.
"""
import os
for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'NUMEXPR_NUM_THREADS'):
    os.environ[name] = '1'
import json
from collections import Counter
from fractions import Fraction as Q
import numpy as np

def orbit(n, count, a=3, c=1):
    states = []
    for _ in range(count):
        if n <= 0:
            raise ValueError('positive orbit required')
        states.append(n)
        n = (a * n + c) // 2 if n % 2 else n // 2
    return states

def chain(length):
    return {2 ** (length - 1 - j) * 3 ** j: Q(1, length) for j in range(length)}

def cosine_norm(coeff):
    return sum((v * v / 2 for v in coeff.values()), Q(0))

def mix(coeff, width, a=3):
    result = Counter()
    for j in range(width + 1):
        dilation = 2 ** (width - j) * a ** j
        for freq, value in coeff.items():
            result[freq * dilation] += value / (width + 1)
    return dict(result)

def exact_chains():
    rows = []
    for length in (1, 2, 3, 8, 16, 32):
        coeff = chain(length)
        norm = cosine_norm(coeff)
        if not norm == Q(1, 2 * length):
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        diff = Counter({2 * f: v for f, v in coeff.items()})
        for f, v in coeff.items():
            diff[3 * f] -= v
        diff = {f: v for f, v in diff.items() if v}
        if not len(diff) == 2:
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        if not cosine_norm(diff) == Q(1, length * length):
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        if not cosine_norm(mix(coeff, 1)) / norm == 1 - Q(1, 2 * length):
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        width = 5 * length - 1
        batch_ratio = cosine_norm(mix(coeff, width)) / norm
        if not batch_ratio <= Q(length, width + 1):
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        if not Q(5, 4) * batch_ratio <= Q(1, 4):
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        rows.append(dict(length=length, norm=str(norm), difference_norm=str(cosine_norm(diff)), binary_variance_ratio=str(1 - Q(1, 2 * length)), batch_width=width, batch_variance_ratio=str(batch_ratio)))
    return rows

def return_cuts(n, a, c, maximum):
    """Complete odd run plus its whole following even return, same source."""
    xs = orbit(n, maximum + 200, a, c)
    cuts = [0]
    t = 0
    while t < maximum:
        while t < len(xs) and xs[t] & 1:
            t += 1
        while t < len(xs) and (not xs[t] & 1):
            t += 1
        if t > maximum or t == cuts[-1]:
            break
        cuts.append(t)
    if not len(cuts) > 1:
        raise ArithmeticError('finite-grid identity or exact Fourier check failed')
    return (xs, cuts)

def prefix_weights(xs, cuts, times, residues, modulus):
    out = {0: np.ones((len(times), len(residues)))}
    value = np.zeros_like(out[0], dtype=complex)
    power = np.ones((len(times), 1), dtype=complex)
    for t, x in enumerate(xs[:max(cuts)]):
        phase = np.array([np.exp(2j * np.pi * (int(r) * x % modulus) / modulus) for r in residues])
        value += power * phase[None, :]
        power *= times[:, None]
        if t + 1 in cuts:
            out[t + 1] = 1 + abs(value) ** 2
    return out

def grid_iteration(n, a, c, maximum, width, size=509):
    xs, cuts = return_cuts(n, a, c, maximum)
    if len(cuts) > 14:
        positions = sorted(set(np.linspace(0, len(cuts) - 1, 14, dtype=int)))
        cuts = [cuts[j] for j in positions]
    times = np.exp(2j * np.pi * (np.arange(size) + 0.271828) / size)
    residues = np.arange(size)
    weights = prefix_weights(xs, cuts, times, residues, size)
    dilation = 1
    log_h = np.zeros_like(weights[0])
    centered = np.zeros_like(log_h)
    old_energy = 1.0
    records = []
    for old, new in zip(cuts, cuts[1:]):
        old_f = np.log(weights[old][:, dilation * residues % size])
        new_f = np.log(weights[new][:, dilation * residues % size])
        forced = log_h + new_f
        forced_energy = float(np.mean(np.exp(forced)))
        mixed = np.zeros_like(forced)
        propagated = np.zeros_like(forced)
        increment = new_f - old_f
        centered_increment = increment - np.mean(increment, axis=1)[:, None]
        for j in range(width + 1):
            d = pow(2, width - j, size) * pow(a, j, size) % size
            mixed += forced[:, d * residues % size] / (width + 1)
            propagated += (centered + centered_increment)[:, d * residues % size] / (width + 1)
        temporal_weight = np.mean(np.exp(mixed), axis=1)
        log_energy = float(np.mean(np.log(temporal_weight)))
        energy = float(np.exp(log_energy))
        final = mixed + log_energy - np.log(temporal_weight)[:, None]
        centered = final - np.mean(final, axis=1)[:, None]
        if not np.max(abs(centered - propagated)) < 1e-11:
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        dilation = dilation * pow(2, width, size) % size
        target_f = np.log(weights[new][:, dilation * residues % size])
        log_h = final - target_f
        mass = float(np.mean(target_f))
        gap = float(np.mean(np.log(np.mean(np.exp(centered), axis=1))))
        if not abs(np.mean(log_h)) < 1e-11:
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        if not abs(log_energy - mass - gap) < 1e-11:
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        spatial = forced_energy - float(np.mean(np.exp(mixed)))
        time_saving = float(np.mean(np.exp(mixed))) - energy
        if not (spatial > -1e-09 and time_saving > -1e-09):
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        if not abs(old_energy + (forced_energy - old_energy) - spatial - time_saving - energy) < 1e-08:
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        records.append(dict(cuts=[old, new], complete_forcing=forced_energy - old_energy, spatial_saving=spatial, time_saving=time_saving, energy=energy, mass=mass, excess_log_energy=gap))
        old_energy = energy
    return dict(source=n, a=a, c=c, width=width, grid=size, cuts=cuts, warning='finite root diagnostic, not Haar evidence; no restart used', records=records)

def random_batch(n, a, c, cuts, width=32, size=257):
    """Independent finite-circle sample, with exact integer phase reduction."""
    xs = orbit(n, max(cuts), a, c)
    modulus = (1 << 61) - 1
    rng = np.random.default_rng(202610280324)
    residues = rng.integers(0, modulus, size=size, dtype=np.int64)
    times = np.exp(2j * np.pi * (np.arange(size) + 0.271828) / size)
    mixed = {cut: np.zeros((size, size)) for cut in cuts}
    mean_log = {cut: 0.0 for cut in cuts}
    marginal_masses = {cut: [] for cut in cuts}
    for j in range(width + 1):
        d = pow(2, width - j) * pow(a, j)
        mapped = [int(r) * d % modulus for r in residues]
        weights = prefix_weights(xs, cuts, times, mapped, modulus)
        for cut in cuts:
            log_w = np.log(weights[cut])
            mixed[cut] += log_w / (width + 1)
            marginal_masses[cut].append(float(np.mean(log_w)))
    rows = []
    for cut in cuts:
        temporal = np.mean(np.exp(mixed[cut]), axis=1)
        log_energy = float(np.mean(np.log(temporal)))
        center = mixed[cut] - np.mean(mixed[cut], axis=1)[:, None]
        gap = float(np.mean(np.log(np.mean(np.exp(center), axis=1))))
        mean_mass = float(np.mean(marginal_masses[cut]))
        if not abs(log_energy - mean_mass - gap) < 1e-11:
            raise ArithmeticError('finite-grid identity or exact Fourier check failed')
        rows.append(dict(cut=cut, energy=float(np.exp(log_energy)), mean_marginal_mass=mean_mass, excess_log_energy=gap, marginal_mass_range=[min(marginal_masses[cut]), max(marginal_masses[cut])]))
    return dict(source=n, a=a, c=c, width=width, sample=size, modulus=modulus, warning='random finite circle, not Haar certification', records=rows)
