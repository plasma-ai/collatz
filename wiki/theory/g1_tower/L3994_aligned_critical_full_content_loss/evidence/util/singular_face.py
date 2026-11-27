"""Exact binary face tests on the new aligned ternary selection."""
from checks import require
from pathlib import Path
import json
from flint import fmpz_mat
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)

def valuation(n, p):
    if not n:
        return None
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e
out = []
for B in (2, 4, 8, 16, 32, 64, 128):
    d = 2 * B
    a = d + 1
    W = fmpz_mat([[3 - (a + i + j).bit_count() % 2 for j in range(d)] for i in range(d)])
    determinant = W.det()
    omega = valuation(determinant, 2)
    row = dict(B=B, m=B.bit_length() - 1, d=d, a=a, determinant=str(determinant), binary_valuation=omega, rank=W.rank(), binary_face=omega is not None and omega < 28 + 10 * a)
    out.append(row)
    print(row, flush=True)
(OUTPUT / 'press_binary_face.json').write_text(json.dumps(out, indent=2))
