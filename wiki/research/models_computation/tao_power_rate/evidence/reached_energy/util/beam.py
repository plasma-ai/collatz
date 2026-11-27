"""Adversarial actual-frequency lift search for low late phase energy.

This is a discovery beam, not an exhaustive statement. It retains a complete
frequency at each conductor; no unrelated residues are joined between columns.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
OUT = Path(__file__).resolve().parents[1] / 'output' / 'beam.json'

def evaluate(n, xis, alpha=0.85):
    k = math.ceil(alpha * n)
    H = 5 * n + 64
    q = 3 ** n
    rows = []
    for xi in xis:
        line = []
        r = xi % q
        for A in range(H + 1):
            line.append(r)
            r = (r + (q if r & 1 else 0)) // 2
        rows.append(line)
    residues = np.array(rows, dtype=object)
    c = np.zeros(residues.shape, dtype=complex)
    c[:, 0] = 1
    qj = q
    for j in range(1, k + 1):
        c = lfilter([0, 0.5], [1, -0.5], c, axis=1)
        phase = (residues % qj).astype(float) / float(qj)
        c *= np.exp(-2j * np.pi * phase)
        qj //= 3
    energy = (abs(c) ** 2).sum(axis=1)
    phase_mass = (4 * np.sin(np.pi * phase) ** 2 * abs(c) ** 2).sum(axis=1)
    return [dict(n=n, k=k, xi=str(xi), energy=float(e), phase_mass=float(w), ratio=float(w / e)) for xi, e, w in zip(xis, energy, phase_mass)]

def main():
    n = 8
    mod = 3 ** n
    values = evaluate(n, [x for x in range(1, (mod + 1) // 2) if x % 3])
    beam = sorted(values, key=lambda v: v['ratio'])[:24]
    result = []
    while n <= 100:
        eligible = [v for v in beam if v['energy'] > 1e-28]
        if not eligible:
            raise ArithmeticError('Finite obligation failed: eligible')
        winner = min(eligible, key=lambda v: v['ratio'])
        result.append(winner)
        print(json.dumps(winner), flush=True)
        OUT.write_text(json.dumps(dict(width=24, energy_floor=1e-28, rows=result), indent=2) + '\n')
        if n == 100:
            break
        newmod = 9 * mod
        xs = {min(int(v['xi']) + a * mod, newmod - (int(v['xi']) + a * mod)) for v in beam for a in range(9)}
        xs.update((min(pow(2, r, newmod), newmod - pow(2, r, newmod)) for r in range(3 * (n + 2) + 1)))
        n += 2
        mod = newmod
        values = evaluate(n, sorted(xs))
        eligible = [v for v in values if v['energy'] > 1e-28]
        beam = sorted(eligible, key=lambda v: v['ratio'])[:24]
if __name__ == '__main__':
    main()
