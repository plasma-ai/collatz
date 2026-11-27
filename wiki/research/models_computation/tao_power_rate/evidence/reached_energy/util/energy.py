"""Reachable-energy tests of late two-step observability.

The residue phases are exact integers before conversion to floating point.
This is a diagnostic, not a certificate of a uniform inequality. No result
below the explicit energy floor is used as a phase observation.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
OUT = Path(__file__).resolve().parents[1] / 'output' / 'energy.json'

def dyadic(n, u, R, steps):
    H = 5 * n + 64
    indices = R - np.arange(R + 1)[:, None] + np.arange(H + 1)[None, :]
    residues = []
    q0 = 3 ** n
    x = u * pow(2, R, q0) % q0
    for _ in range(R + H + 1):
        residues.append(x)
        x = (x + (q0 if x & 1 else 0)) // 2
    c = np.zeros((R + 1, H + 1), dtype=np.complex128)
    c[:, 0] = 1
    previous = np.ones(R + 1)
    pending = {}
    result = []
    q = q0
    for j in range(1, max(steps) + 2):
        z = lfilter([0, 0.5], [1, -0.5], c, axis=1)
        grad = np.diff(np.pad(z, ((0, 0), (0, 1))), axis=1)
        E = (abs(z) ** 2).sum(axis=1)
        derivative = (abs(grad) ** 2).sum(axis=1)
        identity = float(np.max(abs(previous - E - 2 * derivative)))
        if not identity < 5e-14:
            raise ArithmeticError('Finite obligation failed: identity < 5e-14')
        phases = np.array([a % q / q for a in residues])
        angle = phases[indices]
        c = z * np.exp(-2j * np.pi * angle)
        white = (4 * np.sin(np.pi * angle) ** 2 * abs(c) ** 2).sum(axis=1)
        if j - 1 in pending:
            stored = pending.pop(j - 1)
            violation = float(np.max(stored['white'] / 5 - (stored['before'] - E)))
            if not violation < 5e-14:
                raise ArithmeticError('Finite obligation failed: violation < 5e-14')
        if j in steps:
            pending[j] = dict(before=previous.copy(), white=white.copy())
            eligible = E > 1e-24
            ratios = np.where(eligible, white / np.maximum(E, 1e-300), np.inf)
            imin = int(ratios.argmin())
            imax = int(E.argmax())
            for label, i in [('min_ratio', imin), ('max_energy', imax)]:
                result.append(dict(n=n, u=u, k=j, r=i, statistic=label, energy=float(E[i]), phase_mass=float(white[i]), ratio=float(white[i] / max(E[i], 1e-300)), l1=float(abs(c[i]).sum()), phi0=float(abs(c[i].sum())), identity_error=identity))
            print(n, u, j, 'min phase fraction', float(ratios[imin]), 'at r', imin, 'energy', float(E[imin]), 'max energy', float(E[imax]), 'r', imax, flush=True)
        previous = E
        q //= 3
    return result

def main():
    rows = []
    for n in [40, 80, 120, 160, 200]:
        steps = sorted(set([int(0.8 * n), int(0.85 * n), int(0.9 * n), int(0.95 * n)]))
        for u in [1, 5, 13]:
            rows += dyadic(n, u, 3 * n, steps)
            OUT.write_text(json.dumps(dict(energy_floor=1e-24, rows=rows), indent=2) + '\n')
if __name__ == '__main__':
    main()
