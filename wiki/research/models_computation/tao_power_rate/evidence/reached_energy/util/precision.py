"""High precision checks of a dyadic late-phase trap candidate.

Floating diagnostics only. All residues and the height truncation are exact;
mpmath precision does not supply certified intervals for roundoff.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
import mpmath as mp
OUT = Path(__file__).resolve().parents[1] / 'output' / 'precision.json'

def evaluate(n: int, r: int, k: int, digits: int=100) -> dict:
    mp.mp.dps = digits
    cutoff = 5 * n + 64
    modulus = 3 ** n
    x = pow(2, r, modulus)
    residues = []
    for _ in range(cutoff + 1):
        residues.append(x)
        x = (x + (modulus if x & 1 else 0)) // 2
    c = [mp.mpc(0) for _ in residues]
    c[0] = mp.mpc(1)
    q = modulus
    energy_before = mp.mpf(1)
    worst_identity = mp.mpf(0)
    for j in range(1, k + 1):
        z = [mp.mpc(0) for _ in residues]
        for a in range(1, cutoff + 1):
            z[a] = (z[a - 1] + c[a - 1]) / 2
        phase = [mp.mpf(x % q) / q for x in residues]
        c = [zz * mp.exp(-2j * mp.pi * t) for zz, t in zip(z, phase)]
        energy = mp.fsum((abs(v) ** 2 for v in c))
        derivative = mp.fsum((abs(z[a + 1] - z[a]) ** 2 for a in range(cutoff)))
        derivative += abs(z[-1]) ** 2
        worst_identity = max(worst_identity, abs(energy_before - energy - 2 * derivative))
        energy_before = energy
        q //= 3
    mass = [abs(v) ** 2 for v in c]
    white = mp.fsum((4 * mp.sin(mp.pi * t) ** 2 * m for t, m in zip(phase, mass)))
    mean = mp.fsum((a * m for a, m in enumerate(mass))) / energy
    variance = mp.fsum(((a - mean) ** 2 * m for a, m in enumerate(mass))) / energy
    tail = (mp.mpf(3) / 4) ** cutoff * 2 ** k
    return dict(n=n, r=r, k=k, digits=digits, cutoff=cutoff, energy=mp.nstr(energy, 30), phase_mass=mp.nstr(white, 30), ratio=mp.nstr(white / energy, 30), energy_mean_height=mp.nstr(mean, 30), energy_sd_height=mp.nstr(mp.sqrt(variance), 30), omitted_l1_upper=mp.nstr(tail, 8), max_absolute_dissipation_error=mp.nstr(worst_identity, 8))

def main() -> None:
    rows = []
    for n in [40, 80, 120, 160]:
        k = math.ceil(0.85 * n)
        d = n - k + 1
        for r in [math.floor(2 * k + 0.5 * math.log2(3) * d), math.floor(math.log2(3) * n)]:
            row = evaluate(n, r, k)
            rows.append(row)
            print(json.dumps(row), flush=True)
            OUT.write_text(json.dumps(dict(rows=rows), indent=2) + '\n')
    recheck = evaluate(160, 291, 136, digits=70)
    reference = next((row for row in rows if row['n'] == 160 and row['r'] == 291))
    comparison = {key: recheck[key] == reference[key] for key in ['energy', 'phase_mass', 'ratio', 'energy_mean_height', 'energy_sd_height']}
    check = dict(row=recheck, same_30_printed_digits_as_100_dps=comparison)
    OUT.with_name('press_energy_mp_recheck.json').write_text(json.dumps(check, indent=2) + '\n')
    print(json.dumps(check), flush=True)
if __name__ == '__main__':
    main()
