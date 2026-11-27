"""Full primitive-frequency census of the late reachable phase energy.

Floating diagnostics with exact integer phase residues. Finite coverage is
explicit; this does not establish an asymptotic observability inequality.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np
from scipy.signal import lfilter
OUT = Path(__file__).resolve().parents[1] / 'output' / 'census.json'

def scan(n):
    q = 3 ** n
    H = 5 * n + 64
    steps = sorted(set([math.ceil(0.8 * n), math.ceil(0.85 * n), math.ceil(0.9 * n)]))
    stats = {j: dict(min_ratio=float('inf'), max_energy=0.0, frequencies=0) for j in steps}
    inv = np.array([pow(2, -a, q) for a in range(H + 1)], dtype=np.int64)
    candidates = np.array([v for v in range(1, q) if v % 3], dtype=np.int64)
    for start in range(0, len(candidates), 512):
        xi = candidates[start:start + 512]
        residues = xi[:, None] * inv[None, :] % q
        c = np.zeros(residues.shape, dtype=complex)
        c[:, 0] = 1
        qj = q
        for j in range(1, max(steps) + 1):
            c = lfilter([0, 0.5], [1, -0.5], c, axis=1)
            phase = residues % qj / qj
            c *= np.exp(-2j * np.pi * phase)
            if j in steps:
                e = (abs(c) ** 2).sum(axis=1)
                w = (4 * np.sin(np.pi * phase) ** 2 * abs(c) ** 2).sum(axis=1)
                ratio = w / e
                a = int(ratio.argmin())
                b = int(e.argmax())
                st = stats[j]
                st['frequencies'] += len(xi)
                if ratio[a] < st['min_ratio']:
                    st.update(min_ratio=float(ratio[a]), min_xi=int(xi[a]), min_energy=float(e[a]), min_phase_mass=float(w[a]))
                if e[b] > st['max_energy']:
                    st.update(max_energy=float(e[b]), max_xi=int(xi[b]), ratio_at_max=float(ratio[b]))
            qj //= 3
    return [dict(n=n, k=j, height_cutoff=H, **stats[j]) for j in steps]
if __name__ == '__main__':
    rows = []
    for n in [6, 8, 10, 12]:
        new = scan(n)
        rows += new
        print(json.dumps(new), flush=True)
        OUT.write_text(json.dumps(rows, indent=2) + '\n')
