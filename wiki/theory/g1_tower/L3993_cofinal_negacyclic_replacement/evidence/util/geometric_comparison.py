"""Check the exact divided-difference comparison against the small jet."""
from checks import require
from pathlib import Path
import json
from flint import fmpq, fmpq_mat
from negacyclic_inverse import negacyclic
from inverse_bound import u, v, t, theta, D, vq
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
jets = {r['m']: r for r in json.loads((OUTPUT / 'border_jets.json').read_text())}
out = []
for B in (8, 16, 64):
    d = 2 * B
    b = d + 1
    tau = u ** B
    w = u * v
    F = fmpq_mat(negacyclic(B)).inv()
    xs = [w, v, u, fmpq(1)]
    R = fmpq_mat(4, B, [x ** (B - 1 - i) for x in xs for i in range(B)])
    RU = fmpq_mat(4, B, [x ** (B - 1 - i) * u ** i for x in xs for i in range(B)])
    Z = R * F * R.transpose()
    H = RU * F * RU.transpose()
    aa = -2 ** (25 + 20 * b) * 3 ** (6 * b + 10)
    cc = fmpq(7 * 2 ** (43 + 30 * b), 17)
    fs = [x ** B + tau for x in xs]
    rr = [tau * (1 + x ** B) / f for x, f in zip(xs, fs)]
    cs = [fmpq(1), D * u ** b, 5 * t * v ** b / 2, 5 * t * theta * w ** b / 2]
    for i in range(4):
        for j in range(4):
            Z[i, j] += aa / cc * rr[i] * rr[j] * H[i, j]
        Z[i, i] += 3 ** (22 * b + 24) / cs[i] * xs[i] ** (2 * (d - 1)) * (1 - tau) ** 2 / (cc * fs[i] ** 2)
    T = fmpq_mat(4, 4)
    T[0, 0] = T[3, 3] = 1
    T[1, 0] = -1 / (xs[1] - xs[0])
    T[1, 1] = 1 / (xs[1] - xs[0])
    for i in range(3):
        den = fmpq(1)
        for j in range(3):
            if i != j:
                den *= xs[i] - xs[j]
        T[2, i] = 1 / den
    J = T * Z * T.transpose()
    V = fmpq_mat(4, B)
    for i in range(3):
        V[i, B - 1 - i] = 1
    for i in range(B):
        V[3, i] = 1
    LIMIT = V * F * V.transpose()
    LIMIT[3, 3] -= fmpq(1, 5)
    gap = min((vq(J[i, j] - LIMIT[i, j]) for i in range(4) for j in range(4)))
    require(gap >= 6, 'gap >= 6')
    expected = jets[B.bit_length() - 1]['coupled_border']
    q = 3 ** 12
    for i in range(4):
        for j in range(4):
            z = J[i, j]
            require(z.q % 3, 'z.q % 3')
            require(int(z.p) * pow(int(z.q), -1, q) % q == expected[i][j], 'int(z.p) * pow(int(z.q), -1, q) % q == expected[i][j]')
    JI = J.inv()
    loss = max((-vq(JI[i, j]) for i in range(4) for j in range(4) if JI[i, j]))
    require(loss == jets[B.bit_length() - 1]['coupled_loss'], "loss == jets[B.bit_length() - 1]['coupled_loss']")
    row = dict(B=B, exact_comparison_gap=int(gap), coupled_inverse_loss=int(loss), matches_jet=True)
    out.append(row)
    print(row, flush=True)
(OUTPUT / 'border_comparison.json').write_text(json.dumps(out, indent=2))
