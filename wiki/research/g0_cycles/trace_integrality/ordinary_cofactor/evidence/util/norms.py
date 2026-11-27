"""Test the norm-shortfall supplier on the exact least mechanical controls."""
import json, math
from pathlib import Path
from sympy import symbols, Poly, resultant
P = Path(__file__).resolve().parents[1] / 'output'
rows = [json.loads((P / 'least_first.json').read_text())['source']] + json.loads((P / 'least_others.json').read_text())
x = symbols('x')
out = []
for row in rows:
    xs = row['xs']
    K = len(xs)
    M = max(xs)
    b = row['b']
    A = sum(row['word'])
    D = 2 ** A - 3 ** K
    h = [(M // v).bit_length() - 1 for v in xs]
    z = [v << r for v, r in zip(xs, h)]
    order = sorted(range(K), key=lambda i: z[i])
    hs = [h[i] for i in order]
    H = sum((2 ** hs[j] * x ** (K - 1 - j) for j in range(K)))
    N = abs(int(resultant(x ** K - 2, H, x)))
    alpha = pow(A, -1, K)
    beta = (1 - alpha * A) // K
    g = pow(2, beta, D) * pow(3, alpha, D) % D
    if not (pow(g, K, D) == 2 and pow(g, A, D) == 3):
        raise ArithmeticError('Failed obligation: pow(g, K, D) == 2 and pow(g, A, D) == 3')
    Hg = sum((2 ** hs[j] * pow(g, K - 1 - j, D) for j in range(K))) % D
    if not D // math.gcd(D, Hg) == b:
        raise ArithmeticError('Failed obligation: D // math.gcd(D, Hg) == b')
    if not N % (D // b) == 0:
        raise ArithmeticError('Failed obligation: N % (D // b) == 0')
    r = dict(K=K, A=A, b=b, D=D, norm=N, norm_over_D_floor=N // D, norm_gcd_D=math.gcd(N, D), H_mod_D=Hg, g=g, height_by_rank=hs)
    print(r, flush=True)
    out.append(r)
(P / 'norms.json').write_text(json.dumps(out, indent=2) + '\n')
