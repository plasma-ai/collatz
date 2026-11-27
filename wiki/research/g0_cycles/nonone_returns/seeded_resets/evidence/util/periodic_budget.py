"""Uniform period-length budget for a frozen seam, exact first tests.

The argument is in the owning shadow_limits.md page. This script tests its identities and parameters,
not the universal paired-order conjecture.
"""

import itertools
import json
from outputs import output_path

BLOCKS = ((2, 2), (1, 2, 2), (1, 1, 2, 2))


def require(ok, name):
    if not ok:
        raise RuntimeError(name)


def data(w):
    A = rho = 0
    for a in w:
        rho = 3 * rho + (1 << A)
        A += a
    return len(w), A, rho, (1 << A) - 3 ** len(w)


def exponent(z):
    require(z != 0, "zero valuation")
    return (abs(z) & -abs(z)).bit_length() - 1


def solve_parameter(target, precision):
    require(target % 64 == 1, "principal power class")
    m = 0
    for b in range(6, precision):
        modulus = 1 << (b + 1)
        if pow(3, 16 * m, modulus) != target % modulus:
            m += 1 << (b - 6)
        require(pow(3, 16 * m, modulus) == target % modulus, "bit lifting")
    if m == 0:
        m = 1 << (precision - 6)
    return m


def native_mod(w, residue, precision):
    for a in w:
        modulus = 1 << precision
        num = (3 * residue + 1) % modulus
        require(num != 0 and exponent(num) == a, "literal native prefix")
        residue = num >> a
        precision -= a


def cases():
    patterns = [(2, 2)]
    for n in range(4):
        for s in (1, 2):
            for tail in itertools.product(range(3), repeat=n):
                labels = (0, 0, s) + tail
                patterns.append(sum((BLOCKS[z] for z in labels), ()))
    result = []
    for w in patterns:
        k, a, rho, delta = data(w)
        require(3 * k <= 2 * a <= 4 * k, "period counts")
        require(0 < rho <= 4**k - 3**k, "rho height")
        prefix_costs = [0]
        cost = 0
        for b in w:
            cost += 2 * b - 3
            prefix_costs.append(cost)
        require(max(prefix_costs) == cost, "period prefix loss maximum")
        for N in (2, 3, 5, 8):
            precision = N * a  # coefficient 90 has valuation one
            modulus = 1 << precision
            numerator = 17 * rho + 73 * delta
            require(numerator % 2 == 0, "target parity")
            target = (numerator // 2) * pow(45 * delta, -1, modulus) % modulus
            m = solve_parameter(target, precision)
            require(m >= 4 and exponent(m) % 4 == 2, "interface I parameter")
            g = pow(3, 16 * m, 1 << (precision + 1))
            y0 = (
                (90 * g - 73)
                * pow(17, -1, 1 << (precision + 1))
                % (1 << (precision + 1))
            )
            require((delta * y0 - rho) % (1 << (N * a + 1)) == 0, "periodic divisor")
            native_mod(w * N, y0, precision + 1)
            # Integral inequalities used in the proof.
            Q = 26 * m + 2
            require(N * a < 2 * k + Q, "height bound in this constructed case")
            loss_twice = N * (2 * a - 3 * k)
            require(loss_twice <= Q, "maximum endpoint debt loss")
            require(N * k <= 2 * Q, "maximum tail rows")
            d_floor = 11 * m - 1
            T_bound = 68 * m + 6
            require(8 * d_floor > T_bound + 36, "uniform suffix consumer")
            # Choose j with enough fixed low bits. A complete left word
            # 2^j 1 22 ... has ordinary native lifts, and the mod-3 choice
            # required by the crossing seed is available by CRT.
            j = (N * a + 1) // 2
            require(2 * j + 2 >= N * a + 1, "frozen conductor precision")
            result.append(
                {
                    "word": "".join(map(str, w)),
                    "N": N,
                    "m": m,
                    "k": k,
                    "a": a,
                    "rho": rho,
                    "delta": delta,
                    "j": j,
                    "debt_floor": d_floor,
                    "rows_bound": T_bound,
                }
            )
    # Direct integer tests of the divisibility equivalence, without
    # assuming the huge modular constructions are the only source cases.
    direct = []
    for m in (4, 12, 20, 64):
        Y = (90 * 3 ** (16 * m) - 73) // 17
        require(17 * Y == 90 * 3 ** (16 * m) - 73, "ordinary shadow")
        for labels in itertools.product(range(3), repeat=4):
            w = sum((BLOCKS[z] for z in labels), ())
            k, a, rho, delta = data(w)
            D = delta * Y - rho
            require(D != 0, "no periodic shadow in finite direct scope")
            if D % (1 << (2 * a + 1)) == 0:
                native_mod(w * 2, Y % (1 << (2 * a + 1)), 2 * a + 1)
                require(2 * a + 1 <= exponent(D), "valuation implication")
            require(abs(D) < 4**k * (Y + 1), "archimedean divisor bound")
            direct.append([m, "".join(map(str, w)), exponent(D)])
    return result, direct


if __name__ == "__main__":
    constructed, direct = cases()
    output_path("periodic_budget.json").write_text(
        json.dumps({"constructed": constructed, "direct": direct}, indent=2) + "\n"
    )
    print("Constructed coupled ordinary cylinders:", len(constructed))
    print("Direct integer period tests:", len(direct))
    print("Uniform inequalities: 81^2 < 2^13, 8(11m-1) > 68m+42 for m>=3")
