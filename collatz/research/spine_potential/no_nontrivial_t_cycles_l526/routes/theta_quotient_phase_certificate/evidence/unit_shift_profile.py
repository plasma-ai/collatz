#!/usr/bin/env python3
"""Exact witnesses comprising the norm-one pair mass at the exemplar."""
from pathlib import Path
import importlib.util, json

P, W = 44_835_377_399, 203_490
src = Path.cwd()/"collatz/research/spine_potential/no_nontrivial_t_cycles_l526/leads/certificate_admission_price/evidence/main.py"
sp = importlib.util.spec_from_file_location("cap", src)
cap = importlib.util.module_from_spec(sp)
sp.loader.exec_module(cap)
cell = cap.census(7, 5)
by_residue = {}
for configuration, residue in cell["pins"].items():
    by_residue.setdefault(residue % P, []).append(configuration)

conv = cap.convergents()
pr, qr = conv[5]
p, q = conv[7]
aa = pow(qr, -1, pr)
bb = (qr*aa-1)//pr
G = pow(2, aa, P)*pow(3, -bb, P) % P
delta = qr*p-pr*q
beta = pow(3, -1, P)*pow((pow(G, delta, P)-1) % P, -1, P) % P

rows = []
for z in range(-22, 24):
    a = beta*pow(G, z, P) % P
    for sign in (1, -1):
        shift = sign*a % P
        for residue, configurations in by_residue.items():
            target = (residue-shift) % P
            if 1 <= target <= W:
                rows.append({"z": z, "sign": sign, "source_residue": residue,
                             "target": target,
                             "realizing_configurations": configurations})

out = {
    "arithmetic": "exact integers",
    "signed_shifts": 92,
    "nonempty_signed_shifts": len({(r["z"], r["sign"]) for r in rows}),
    "total_source_target_pairs": len(rows),
    "maximum_overlap_at_one_signed_shift": max(
        sum((s["z"],s["sign"]) == (r["z"],r["sign"]) for s in rows)
        for r in rows
    ),
    "rows": rows,
}
assert out["total_source_target_pairs"] == 12
assert out["nonempty_signed_shifts"] == 12
assert out["maximum_overlap_at_one_signed_shift"] == 1
print(json.dumps(out, indent=2, sort_keys=True))
