"""Test a propagatable pointwise band envelope for the diagonal law.

For each output band, the least multiple of the fresh v^p profile that
dominates the exact transported law must be paid at every point in that
band. Its total mass has a rigorous simple lower estimate from v>=size^-5/4.
The resulting real-number evaluations are diagnostics, not certificates.
"""
from collections import defaultdict
from math import log2
import json
from progression import window, v3

def price(x):
    return 2.0 ** (1.4 * v3(x + 1) - 1.75 * log2(x + 1))

def step(e):
    f = defaultdict(float)
    for x, a in e.items():
        y, h, o = window(x)
        f[y] += a * 2.0 ** (0.35 * (o * log2(3) - h))
    return dict(f)

def test(K):
    e = {m: price(m) for m in range(1 << K, 2 << K)}
    initial = sum(e.values())
    for g in (1, 2):
        e = step(e)
        worst = {}
        for y, a in e.items():
            H = y.bit_length() - 1
            ratio = a / price(y)
            if H not in worst or ratio > worst[H][0]:
                worst[H] = (ratio, y, a)
        masses = {H: r * 2.0 ** (-0.75 * H - 1.75) for H, (r, y, a) in worst.items()}
        arg = max(masses, key=masses.get)
        print(json.dumps(dict(test='band_envelope', K=K, g=g, initial=initial, actual_mass=sum(e.values()), envelope_mass_lower=sum(masses.values()), lower_amplification=sum(masses.values()) / initial, worst_band=arg, worst_row=worst[arg], worst_band_lower=masses[arg])), flush=True)

def atoms():
    rows = []
    for K in (10, 12, 16, 20, 24, 32, 48, 64, 96):
        m = (1 << K + 1) - 1
        y = m
        a = price(m)
        for _ in range(2):
            y, h, o = window(y)
            a *= 2.0 ** (0.35 * (o * log2(3) - h))
        H = y.bit_length() - 1
        forced = a / price(y) * 2.0 ** (-0.75 * H - 1.75)
        rows.append(dict(K=K, source=str(m), image=str(y), H=H, v3=v3(y + 1), forced_band_mass_over_seed_scale=forced * 2.0 ** (0.75 * K)))
    print(json.dumps(dict(test='moving_atom_envelope', rows=rows)), flush=True)
if __name__ == '__main__':
    for K in (8, 10, 12, 16):
        test(K)
    atoms()
