"""Exact two-signed-mode binary repair on the aligned singular family."""
from checks import require
from pathlib import Path
import json
from flint import fmpq, fmpq_mat, fmpz_mat
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)

def v2(f):
    f = fmpq(f)
    if not f:
        return 10 ** 9

    def val(n):
        n = abs(int(n))
        return (n & -n).bit_length() - 1
    return val(f.p) - val(f.q)
U = fmpq(2 ** 10, 3 ** 6)
c0 = fmpq(-51, 5)
c1 = fmpq(56, 5) * fmpq(32, 27) ** 5
eta = c1 / c0
out = []
for B in (4, 16, 64):
    a = 2 * B + 1
    d = 2 * B
    tau = U ** B
    m = B.bit_length() - 1
    t = lambda n: 1 - 2 * (n.bit_count() % 2)
    F = fmpz_mat([[t((1 + i + j) % B) * (-1 if (1 + i + j) // B % 2 else 1) for j in range(B)] for i in range(B)])
    Fi = fmpq_mat(F).inv()
    ac = fmpq(-1, 6)
    bc = -eta * U ** a / 6
    require(abs(F.det()) == 2 ** (B - 1), 'abs(F.det()) == 2 ** (B - 1)')
    require(min((v2(z) for row in Fi.tolist() for z in row)) >= -1, 'min((v2(z) for row in Fi.tolist() for z in row)) >= -1')
    xs = [U, fmpq(1)]
    fs = [x ** B + tau for x in xs]
    r = fmpq_mat(2, B, [x ** (B - 1 - i) for x in xs for i in range(B)])
    ru = fmpq_mat(2, B, [x ** (B - 1 - i) * U ** i for x in xs for i in range(B)])
    rr = [tau * (1 + x ** B) / f for x, f in zip(xs, fs)]
    J = r * Fi * r.transpose()
    hh = ru * Fi * ru.transpose()
    kappa = 2 ** (10 * a + 28) / bc / (1 - tau) ** 2
    gamma = [fmpq(3) ** (6 * (d - 1)), fmpq(1)]
    Cinv = [fmpq(6, 5) * 2 ** (10 * a + 28 + 20 * (d - 1)), fmpq(6, 5) * 2 ** (10 * a + 28) / (eta * U ** a)]
    for i in range(2):
        for j in range(2):
            J[i, j] += eta * U ** a * rr[i] * rr[j] * hh[i, j]
        J[i, i] += Cinv[i] / (kappa * gamma[i] ** 2 * fs[i] ** 2)
    V = fmpq_mat(2, B)
    V[0, B - 1] = 1
    for i in range(B):
        V[1, i] = 1
    R = V * Fi * V.transpose()
    R[1, 1] -= fmpq(1, 5)
    gap = min((v2(J[i, j] - R[i, j]) for i in range(2) for j in range(2)))
    require(gap >= 9 and v2(J.det()) == 0, 'gap >= 9 and v2(J.det()) == 0')
    require(v2(kappa) == 1 and v2(fs[0]) == 10 * B + 1 and (v2(fs[1]) == 0), 'v2(kappa) == 1 and v2(fs[0]) == 10 * B + 1 and (v2(fs[1]) == 0)')
    kvalue = 2 * v2(kappa) + 2 * sum((v2(f) for f in fs)) + v2(J.det())
    nvalue = 10 * a * B + 10 * B * B + 18 * B - 2
    cvalue = -10 * a - 40 * B - 10
    total = nvalue + cvalue + kvalue
    require(total == 30 * B * B - 12 * B - 18, 'total == 30 * B * B - 12 * B - 18')
    original = None
    if B <= 16:
        M = fmpq_mat(d, d, [fmpq(3 - (a + i + j).bit_count() % 2, 3) * (1 + eta * U ** (a + i + j)) for i in range(d) for j in range(d)])
        original = v2(M.det())
        require(original == total, 'original == total')
        if B == 4:
            MI = M.inv()
            loss = max((-v2(2 ** (10 * (a + i + j) + 28) * MI[i, j]) for i in range(d) for j in range(d)))
            require(loss <= 20 * B + 3, 'loss <= 20 * B + 3')
    row = dict(B=B, m=m, d=d, a=a, comparison_gap=gap, border_determinant_v2=v2(J.det()), normalized_K_v2=kvalue, source_residual_v2=total, direct_determinant_v2=original, inverse_bound=20 * B + 3, omitted_coefficient_floor=20 * B + 21)
    out.append(row)
    print(row, flush=True)
(OUTPUT / 'press_binary_repair.json').write_text(json.dumps(out, indent=2))
