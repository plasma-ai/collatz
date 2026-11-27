"""Exact character matrices, cyclic denominator orders, antiperiodic normality and distinct-factor checks."""
from kernel_common import require
import math
from flint import fmpz_mat

def prime(n):
    return n > 1 and all((n % d for d in range(2, math.isqrt(n) + 1)))

def construct(P):
    require(prime(P) and P % 4 == 1 and (P > 9), 'prime(P) and P % 4 == 1 and (P > 9)')
    chi = [0] + [1 if pow(x, (P - 1) // 2, P) == 1 else -1 for x in range(1, P)]
    a = next((i for i in range(1, P) if chi[i] == -1))
    ell = [chi[i] + int(i == 0) + 2 * int(i == a) for i in range(P)]
    require(set(ell) == {-1, 1}, 'set(ell) == {-1, 1}')
    tape = [(1 + (-1) ** n * ell[n % P]) // 2 for n in range(3 * P - 1)]
    L = fmpz_mat([[chi[(i - j) % P] for j in range(P)] for i in range(P)])
    E = fmpz_mat([[int(i == j) for j in range(P)] for i in range(P)])
    J = fmpz_mat([[1] * P for i in range(P)])
    Q = fmpz_mat([[int((i - j) % P == a) for j in range(P)] for i in range(P)])
    U = L + E + 2 * Q
    C = fmpz_mat([[(1 + int(U[i, j])) // 2 for j in range(P)] for i in range(P)])
    Cbar = fmpz_mat([[(1 - int(L[i, j]) + int(E[i, j]) + 2 * int(Q[i, j])) // 2 for j in range(P)] for i in range(P)])
    require(L * L == P * E - J, 'L * L == P * E - J')
    require(2 * C == J + U, '2 * C == J + U')
    require(C * Cbar == Q * Q + Q - (P - 1) // 4 * E + (P + 7) // 4 * J, 'C * Cbar == Q * Q + Q - (P - 1) // 4 * E + (P + 7) // 4 * J')
    k = (P + 3) // 2
    require(C * J == k * J, 'C * J == k * J')
    require(k * U == C * (2 * k * E - J), 'k * U == C * (2 * k * E - J)')
    detC = abs(int(C.det()))
    detU = abs(int(U.det()))
    require(detC and detU, 'detC and detU')
    e0 = fmpz_mat([[int(i == 0)] for i in range(P)])
    csol = C.solve(e0)
    usol = U.solve(e0)
    Dc = math.lcm(*(int(csol[i, 0].denominator) for i in range(P)))
    Du = math.lcm(*(int(usol[i, 0].denominator) for i in range(P)))
    require(Dc ** 3 >= detC and k * Du % Dc == 0, 'Dc ** 3 >= detC and k * Du % Dc == 0')
    ss = fmpz_mat([[(-1) ** i] for i in range(P)])
    zsol = U.solve(ss)
    T = math.lcm(*(int(zsol[i, 0].denominator) for i in range(P)))
    require(2 * T % Du == 0, '2 * T % Du == 0')
    z0 = [int(T * zsol[i, 0]) for i in range(P)]
    require(math.gcd(*z0) == 1, 'math.gcd(*z0) == 1')
    actual_lower = max(((abs(z) + 1) // 2 for z in z0))
    H = fmpz_mat([[tape[i + j] for j in range(P + 1)] for i in range(P + 1)])
    detH = int(H.det())
    require(detH and abs(detH) * 2 ** (P - 1) == detU, 'detH and abs(detH) * 2 ** (P - 1) == detU')
    cols = {tuple((tape[i + j] for i in range(P))) for j in range(2 * P)}
    require(len(cols) == 2 * P, 'len(cols) == 2 * P')
    for i in range(1, P):
        require(all((tape[j + i] + tape[j + P + i] - tape[j] - tape[j + P] == 0 for j in range(P))), 'all((tape[j + i] + tape[j + P + i] - tape[j] - tape[j + P] == 0 for j in range(P)))')
    return {'P': P, 'nonresidue': a, 'M': P, 'J': 2 * P, 'normal': True, 'distinct_factors': 2 * P, 'detC_bits': detC.bit_length(), 'Dc_bits': Dc.bit_length(), 'Du_bits': Du.bit_length(), 't_bits': T.bit_length(), 'actual_lower': str(actual_lower), 'log_lower_per_M': math.log(actual_lower) / P, 'word': ''.join(map(str, tape))}

def run():
    return [construct(p) for p in [13, 17, 29, 41, 61, 101, 149, 257, 389, 509]]
