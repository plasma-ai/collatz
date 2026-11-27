"""Independent small checks for negacyclic formulas and modular precision."""
from checks import require
from pathlib import Path
import sys, json, random
from flint import fmpq, fmpq_mat, fmpz_mat, fmpz
from negacyclic_inverse import negacyclic, inv_scaled, inv_scaled_modular, matrix_mod
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)
sys.path.insert(0, str(next((p for p in HERE.parents if (p / 'pyproject.toml').is_file())) / 'wiki/theory/g1_tower/L3991_four_mode_coefficient_replacement/evidence/util'))
from inverse_bound import u, v, t, theta, D, h4, vq
from dyadic_states import initial, decimate, shift, hankel
rows = []
for B in (1, 2, 4, 8):
    b = 2 * B + 1
    d = 2 * B
    F = fmpq_mat(negacyclic(B))
    Ev = fmpq_mat(d, B, [v ** i if i % B == j and i < B else -v ** i if i % B == j else 0 for i in range(d) for j in range(B)])
    Ew = fmpq_mat(d, B, [(u * v) ** i if i % B == j and i < B else -(u * v) ** i if i % B == j else 0 for i in range(d) for j in range(B)])
    N = -t * v ** b / 2 * (Ev * F * Ev.transpose()) - t * theta * (u * v) ** b / 2 * (Ew * F * Ew.transpose())
    G = fmpq_mat(d, 4, [z ** i for i in range(d) for z in (fmpq(1), u, v, u * v)])
    C = fmpq_mat(4, 4)
    for i, c in enumerate((fmpq(1), D * u ** b, 5 * t * v ** b / 2, 5 * t * theta * (u * v) ** b / 2)):
        C[i, i] = c
    M = fmpq_mat(d, d, [h4(b + i + j) for i in range(d) for j in range(d)])
    require(N + G * C * G.transpose() == M, 'N + G * C * G.transpose() == M')
    tau = u ** B
    Fi = F.inv()
    P = fmpq_mat(d, d)
    aa = -2 ** (25 + 20 * b) * 3 ** (10 + 6 * b)
    bb = fmpq(7 * 2 ** (43 + 30 * b), 17)
    for i in range(d):
        a, ii = divmod(i, B)
        for j in range(d):
            c, jj = divmod(j, B)
            P[i, j] = 2 ** (30 * (i + j)) * Fi[ii, jj] * (aa * tau ** 2 * u ** (ii + jj) + bb * tau ** (a + c)) / (1 - tau) ** 2
    NI = N.inv()
    expected = fmpq_mat(d, d, [3 ** (22 * b + 24 + 22 * (i + j)) * NI[i, j] for i in range(d) for j in range(d)])
    require(P == expected and all((vq(P[i, j]) >= 0 for i in range(d) for j in range(d))), 'P == expected and all((vq(P[i, j]) >= 0 for i in range(d) for j in range(d)))')
    coeff = [fmpq(1)] + [fmpq(0)] * (B - 1)
    for j in range(B.bit_length() - 1):
        for _ in range(j + 1):
            new = coeff[:]
            for k, x in enumerate(coeff):
                q, r = divmod(k + 2 ** j, B)
                new[r] += (-1) ** q * x
            coeff = new
    coeff = [x / 2 ** (B.bit_length() - 1) for x in coeff]
    for i in range(B):
        for j in range(B):
            q, r = divmod(-(i + j), B)
            require(Fi[i, j] == (1 - 2 * (q % 2)) * coeff[r], 'Fi[i, j] == (1 - 2 * (q % 2)) * coeff[r]')
    rows.append(dict(B=B, literal_matrix=True, weighted_signed_inverse=True, polynomial_inverse=True))
rng = random.Random(527)
checks = 0
for n in range(1, 7):
    for z in range(3):
        A = fmpz_mat([[rng.randrange(-8, 9) * 3 ** (i + j) for j in range(n)] for i in range(n)])
        if not A.det():
            continue
        X, k, p, s = inv_scaled(A, 100)
        Y, k2, p2, s2 = inv_scaled_modular(A, 100)
        require(k == k2 and p == p2 and (s == s2) and (X == Y), 'k == k2 and p == p2 and (s == s2) and (X == Y)')
        checks += 1
state = initial(1)
EE = hankel(decimate(state, 0), 3)
OO = hankel(decimate(state, 1), 3)
SE = hankel(shift(decimate(state, 0)), 3)
C = SE - OO * EE.inv() * OO
diff = C[0, 2] - C[1, 1]
require(diff and vq(diff) == 89, 'diff and vq(diff) == 89')
out = dict(derivation_checks=rows, modular_inverse_crosschecks=checks, non_hankel_difference=str(diff), non_hankel_valuation=89)
(OUTPUT / 'check_derivations.json').write_text(json.dumps(out, indent=2))
print(dict(derivation_checks=rows, modular_inverse_crosschecks=checks, non_hankel_valuation=89))
