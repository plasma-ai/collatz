"""Look for a literal counterexample to positive normal Pade values.

This is finite word calibration, never an infinite ordinary source claim.
"""

from paths import OUTPUT

from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pairing import hankel, convolution, poly_at
from flint import fmpz_mat, fmpz_poly
from util.boundary import require


def row(code, h):
    H = hankel(code, 2 * h + 1, h)
    N, nullity = H.nullspace()
    if nullity != 1:
        return None
    B = [int(N[i, 0]) for i in range(h + 1)]
    content = gcd(*B)
    B = [v // content for v in B]
    A = [convolution(B, code, j) for j in range(h + 1)]
    if fmpz_poly(A).gcd(fmpz_poly(B)).degree() != 0:
        return None
    return A, B


def main():
    counts = []
    bad = []
    parameters = [(243, 128), (9, 8), (2187, 2048), (3, 2), (3125, 128)]
    for h in range(1, 9):
        normals = 0
        local = {str((a, b)): 0 for a, b in parameters}
        for word in range(1 << (2 * h + 1)):
            code = [(word >> j) & 1 for j in range(2 * h + 1)]
            pair = row(code, h)
            if pair is None:
                continue
            normals += 1
            A, B = pair
            for a, b in parameters:
                p = int(a**h * poly_at(A, F(b, a)))
                q = int(a**h * poly_at(B, F(b, a)))
                if p * q < 0:
                    local[str((a, b))] += 1
                    if not any(r['a'] == a and r['b'] == b for r in bad):
                        rec = dict(h=h, code=code, A=A, B=B, a=a, b=b, p=p, q=q)
                        bad.append(rec)
                        print('first negative normal value', rec, flush=True)
        counts.append(dict(h=h, normal_rows=normals, negative_counts=local))
        print(counts[-1], flush=True)
        if any(r['a'] == 243 and r['b'] == 128 for r in bad):
            break
    (OUTPUT / 'positive_values.json').write_text(
        json.dumps(dict(counts=counts, bad=bad), indent=1) + '\n'
    )
    print('ALL FINITE NORMAL POSITIVITY CHECKS COMPLETE', flush=True)


if __name__ == '__main__':
    main()
