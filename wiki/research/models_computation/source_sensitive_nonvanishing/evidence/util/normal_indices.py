"""Deterministic normal indices checks; see the evidence index for scope."""
from checks import require
import json
from pathlib import Path
import random
import flint
from recurrences import bm
from rigidity import binary_prefix, X
BASE = Path(__file__).resolve().parents[1] / 'output'

def one(bits, name):
    h, C = bm(bits)
    ext = -sum((C[i] * bits[-i] for i in range(1, h + 1)))
    require(ext not in (0, 1), 'normal_indices: ext not in (0, 1)')
    N = len(bits)
    new = N - h + 1
    k = N - 2 * h
    require(k >= 0, 'normal_indices: k >= 0')
    rng = random.Random(10903)
    word = bits + [0] + [rng.randrange(2) for _ in range(2 * new - N - 2)]
    delta = -ext

    def det(n):
        return int(flint.fmpz_mat([[word[i + j] for j in range(n)] for i in range(n)]).det())
    dh = det(h)
    dn = det(new)
    require(dh and dn, 'normal_indices: dh and dn')
    require(dn == (-1) ** ((k + 1) * k // 2) * dh * delta ** (k + 1), 'normal_indices: dn == (-1) ** ((k + 1) * k // 2) * dh * delta ** (k + 1)')
    middle = list(range(h + 1, new)) if new <= 60 else sorted({h + 1, (h + new) // 2, new - 1})
    require(all((det(n) == 0 for n in middle)), 'normal_indices: all((det(n) == 0 for n in middle))')
    return dict(name=name, h=h, binary_length=N, next_normal_order=new, delta=str(delta), det_h=str(dh), det_next=str(dn), checked_zero_orders=middle)

def main():
    rows = [one([int(v) for v in '010001001010110'], 'noncyclotomic')]
    for a, b in ((8, 9), (21, 22)):
        bits, bad, _, _ = binary_prefix(flint.fmpz_poly([1]), (1 - X ** a) * (1 - X ** b), a * b + 1)
        require(bad == 2, 'normal_indices: bad == 2')
        rows.append(one(bits, f'semigroup_{a}_{b}'))
    for r in rows:
        print(r, flush=True)
    (BASE / 'normal_indices.json').write_text(json.dumps(rows, indent=2) + '\n')
