"""Test the explicit limiting 4 by 4 border by negacyclic coefficients.

Finite residues test e_B<6, not a cofinality proof.
"""
from checks import require
from pathlib import Path
import json
import numpy as np
from flint import fmpz_mat
from negacyclic_inverse import negacyclic, smith_values
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)

def residual(m, precision=12):
    B = 2 ** m
    q = 3 ** precision
    a = np.zeros(B, dtype=np.int64)
    a[0] = 1
    for j in range(m):
        n = 2 ** j
        for _ in range(j + 1):
            shift = np.concatenate((-a[-n:], a[:-n]))
            a = (a + shift) % q
    a = a * pow(2 ** m, -1, q) % q
    S = int(a.sum()) % q
    derivative = int(np.dot(np.arange(B, dtype=np.int64), a)) % q
    js = [(S - 2 * int(a[:r + 2].sum())) % q for r in range(3)]
    jsum = (4 * int(a[0]) - (B + 2) * S + 2 * derivative) % q
    R = [[int(a[2 + i + j]) for j in range(3)] + [js[i]] for i in range(3)]
    R.append(js + [(jsum - pow(5, -1, q)) % q])
    R = fmpz_mat(R)
    if m <= 7:
        from flint import fmpq_mat
        Fi = fmpq_mat(negacyclic(B)).inv()
        for i in range(3):
            for j in range(3):
                x = Fi[B - 1 - i, B - 1 - j]
                require(int(x.p) * pow(int(x.q), -1, q) % q == R[i, j], 'int(x.p) * pow(int(x.q), -1, q) % q == R[i, j]')
            x = sum((Fi[B - 1 - i, j] for j in range(B)))
            require(int(x.p) * pow(int(x.q), -1, q) % q == R[i, 3], 'int(x.p) * pow(int(x.q), -1, q) % q == R[i, 3]')
        x = sum((Fi[i, j] for i in range(B) for j in range(B)))
        require(int(x.p) * pow(int(x.q), -1, q) % q == jsum, 'int(x.p) * pow(int(x.q), -1, q) % q == jsum')
    piv, ok = smith_values(R.tolist(), precision)
    out = dict(m=m, B=B, precision=precision, coefficients_0_to_6=[int(x) for x in a[:7]], coefficient_sum=S, coefficient_derivative=derivative, border=R.tolist(), smith=piv, complete=ok, loss=piv[-1] if ok else None, low_loss=ok and piv[-1] < 6)
    return out
out = []
for m in range(3, 21):
    row = residual(m)
    out.append(row)
    print('m', m, 'smith', row['smith'], 'loss', row['loss'], 'low_loss', row['low_loss'], flush=True)
    (OUTPUT / 'border_selection.json').write_text(json.dumps(out, indent=2, default=int))
