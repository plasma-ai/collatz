"""Exact finite weighted-kernel evidence, with every original and endpoint.

From the repository root:
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/weighted_kernels/evidence/main.py

Default and --quick check the same retained assets using integer/Fraction,
SymPy and python-flint arithmetic. Expected runtime: under a few minutes.
No outputs are written. This checks finite witnesses, not an asymptotic rate.
"""

from fractions import Fraction as F
from functools import reduce
from itertools import product
import json
from math import gcd
from pathlib import Path
import sys

from flint import fmpz_mat
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))
from sparse_pade import cofactor, mul, pade, sparse


def need(condition, label):
    if not condition:
        raise RuntimeError(label)


def asset(name):
    return json.loads((HERE / "assets" / name).read_text())


def orbit(m, blocks, a=3):
    x, powers, carries, odds = [m], [], [], [0]
    current = m
    for _ in range(blocks):
        power, carry, denominator, count = 1, 0, 1, 0
        for _ in range(4):
            if current % 2:
                current = (a*current+1)//2
                power *= a
                carry = a*carry+denominator
                count += 1
            else:
                current //= 2
            denominator *= 2
        need(16*current == power*x[-1]+carry, "literal four-step equation")
        x.append(current)
        powers.append(power)
        carries.append(carry)
        odds.append(odds[-1]+count)
    return x, powers, carries, odds


def rows(b, O, h, K, a):
    matrix, row_gcds, spreads = [], [], []
    for i in range(h):
        exponents = [O[i+K+1]+O[j]-O[i+j+1] for j in range(K+1)]
        need(min(exponents) >= 0, "complete integer row clearing")
        raw = [b[i+j]*a**exponents[j] for j in range(K+1)]
        d = reduce(gcd, raw)
        matrix.append([v//d if d else v for v in raw])
        row_gcds.append(d)
        used = [exponents[j] for j in range(K+1) if b[i+j]]
        spreads.append(max(used)-min(used) if used else 0)
    return matrix, row_gcds, spreads


def killed(A, c):
    return all(sum(t*u for t, u in zip(c, row)) == 0 for row in A)


def source_relation(X, p, b, O, h, K, a, c):
    need(len(c) == K+1 and any(c), "nonempty complete vector")
    values = []
    for i in range(h+1):
        value = sum(F(c[j])*F(a)**(O[i]+O[j]-O[i+j])*X[i+j]
                    for j in range(K+1))
        values.append(value)
    for i in range(h):
        residue = sum(F(c[j])*F(a)**(O[i+1]+O[j]-O[i+j+1])*b[i+j]
                      for j in range(K+1))
        need(residue == 0 and 16*values[i+1] == p[i]*values[i],
             "every weighted row and full transport")
    S = values[0]
    need(S.denominator == 1 and S.numerator % 16**h == 0,
         "ordinary original-source divisibility")
    M = max(map(abs, c))
    upper = F((K+1)*M*(abs(X[0])+1))*F(a, 2)**(4*K)
    need(abs(S) < upper and not (S and upper < 16**h),
         "complete signed-source price")
    return S.numerator, upper, M


def saturated_basis(A, B):
    n = len(A[0])
    rank = int(fmpz_mat(A).rank())
    need(len(B) == n-rank and int(fmpz_mat(B).rank()) == len(B),
         "full rational kernel dimension")
    need(all(killed(A, c) for c in B), "all integral basis rows")
    smith = smith_normal_form(Matrix(B), domain=ZZ)
    need(all(abs(int(smith[i, i])) == 1 for i in range(len(B))),
         "integer row lattice is saturated")


def changing_kernels():
    data, bases = asset("changing_core.json"), asset("changing_core_lll.json")
    originals = json.loads((HERE.parents[1]/"evidence/assets/inputs.json").read_text())
    need(len(data) == len(bases) == 14, "eleven originals and three cycle controls")
    need([(r["m"], r["H"]) for r in data[:11]] ==
         [(r["m"], r["H"]) for r in originals["finite_optima"]],
         "the exact retained finite-optimum inputs")
    for row, bank in zip(data, bases):
        h, K, a = row["h"], row["K"], row["a"]
        X, p, b, O = orbit(row["m"], h+K, a)
        need((X, p, b, O) == (row["x"], row["p"], row["b"], row["O"]),
             "literal original and full endpoint trace")
        need(row["endpoint"] == 4*(h+K), "exact paid endpoint time")
        A, _, _ = rows(b, O, h, K, a)
        need(A == row["rows"], "recomputed primitive original rows")
        for v in row["vectors"]:
            need(killed(A, v["c"]), "selected rational-kernel vector")
            S, upper, M = source_relation(X, p, b, O, h, K, a, v["c"])
            need(F(v["S0"]) == S and F(v["upper"]) == upper and
                 v["height_bits"] == M.bit_length() and
                 v["within_price"] == (upper < 16**h), "retained selected-vector data")
        need(all(row[k] == bank[k] for k in ("m", "H", "a", "h", "K")),
             "basis retains the same original matrix")
        saturated_basis(A, [v["c"] for v in bank["vectors"]])
        for v in bank["vectors"]:
            S, upper, M = source_relation(X, p, b, O, h, K, a, v["c"])
            need(v["S0"] == S and v["height"] == M and
                 F(v["price"]) == upper/16**h and v["within"] == (upper < 16**h),
                 "complete integer-basis source payment")
    return True


def branch_controls():
    data = asset("changing_core_rationality.json")
    need(len(data["branches"]) == 2 and len(data["cycles"]) == 4,
         "both multipliers and all four rational cycles")
    for item in data["branches"]:
        a, fresh = item["a"], []
        for bits in product((0, 1), repeat=4):
            A, B, den = 1, 0, 1
            for bit in bits:
                if bit:
                    A *= a
                    B = a*B+den
                den *= 2
            need(B == 0 or B % a, "nonzero carry is an odd-prime unit")
            fresh.append(dict(bits=list(bits), A=A, B=B))
        need(fresh == item["table"] and len({r["B"] for r in fresh}) == 16,
             "all parity carries are distinct")
    for item in data["cycles"]:
        L, a = item["block_period"], item["a"]
        X, p, b, O = orbit(item["m"], 3*L+2, a)
        need(X[L] == X[0] and O[L] == item["odd_count"] and b[:L] == item["B"],
             "literal cycle period and carry word")
        g = [F(b[n], a**O[n+1]) for n in range(len(b))]
        Y = [F(x, a**o) for x, o in zip(X, O)]
        for n in range(2*L):
            need(g[n+L] == F(1, a**O[L])*g[n] and
                 Y[n+L] == F(1, a**O[L])*Y[n], "rational normalized cycle recurrence")
        need([F(t) for t in item["g"]] == g[:L] and
             F(item["coefficient_period"]) == F(a**O[L], 16**L), "cycle retained data")
    return True


def normal_widths():
    data = asset("normal_width.json")
    originals = json.loads((HERE.parents[1]/"evidence/assets/inputs.json").read_text())
    need([(r["m"], r["H"], r["cap"]) for r in data["requests"][:11]] ==
         [(r["m"], r["H"], min(r["H"]//8, 16)) for r in originals["finite_optima"]],
         "normal-width tests preserve each finite-optimum horizon")
    lookup = {}
    for item in data["sources"]:
        m, a, cap = item["m"], item["a"], item["cap"]
        X, p, b, O = orbit(m, 2*cap, a)
        need((X, p, b, O) == (item["X"], item["p"], item["b"], item["O"]),
             "normal-width original trace")
        need([r["h"] for r in item["results"]] == list(range(1, cap+1)),
             "all requested normal and singular indices")
        lookup[(m, a)] = item
        for r in item["results"]:
            h = r["h"]
            B = [[X[i+j]*a**(O[i+h]-O[i+j]) for j in range(h+1)]
                 for i in range(h+1)]
            det_B = int(fmpz_mat(B).det())
            need(bool(det_B) == r["normal"], "normal-index determinant")
            if not det_B:
                continue
            A, gs, spread = rows(b, O, h, h, a)
            c = r["c"]
            need(A == r["A"] and gs == r["row_gcds"] and spread == r["odd_spreads"],
                 "normal primitive rows and nonzero-carry spreads")
            need(killed(A, c) and reduce(gcd, c) == 1 and int(fmpz_mat(A).rank()) == h,
                 "unique primitive direction")
            S, upper, M = source_relation(X, p, b, O, h, h, a, c)
            need(S != 0 and S == r["S0"] and S//16**h == r["source_quotient"],
                 "normal direction has its exact nonzero source value")
            j = next(j for j, t in enumerate(c) if t)
            v = (-1)**j*int(fmpz_mat([row[:j]+row[j+1:] for row in A]).det())
            need(v % c[j] == 0, "integral cofactor content")
            factor = v//c[j]
            need(abs(factor) == r["cofactor_content"] and factor != 0,
                 "full signed cofactor multiplier")
            if h <= 8:
                for j in range(h+1):
                    v = (-1)**j*int(fmpz_mat([row[:j]+row[j+1:] for row in A]).det())
                    need(v == factor*c[j], "every small-window cofactor")
            product_gcds = 1
            for g in gs:
                product_gcds *= g
            need(S*factor*product_gcds == 16**h*a**sum(O[:h])*det_B,
                 "complete augmented determinant identity")
            need(det_B == r["det_B"] and M == r["M"] and
                 M.bit_length() == r["height_bits"] and r["K"] == h and
                 r["endpoint_time"] == 8*h and F(r["price"]) == upper/16**h,
                 "canonical height and complete price")
            need(r["constant_one_height_target_fails"] == (M*81**h >= 256**h),
                 "finite constant-one comparison only")
    for request in data["requests"]:
        need(request["cap"] <= lookup[(request["m"], request["a"])]["cap"],
             "each request has its complete retained trace")
    syn = data["synthetic"]
    x = syn["m"]
    need(x > 0 and len(syn["bits"]) == 192, "fixed positive synthetic original")
    for bit in syn["bits"]:
        need(x % 2 == bit, "every retained synthetic parity bit")
        x = (3*x+1)//2 if bit else x//2
    row = lookup[(syn["m"], 3)]
    need(all(t == 27 for t in row["p"]) and all(t in (19, 23) for t in row["b"]),
         "constant-count complete carry dictionary")
    need(all(not any(r["odd_spreads"]) for r in row["results"] if r["normal"]),
         "zero actual overlap spread")
    h2 = row["results"][1]
    need(h2["c"] == [19, 0, -23] and h2["M"]*81**2 > 256**2,
         "stated finite zero-spread counterexample")
    gap = data["normal_gap_check"]
    delayed = lookup[(gap["m"], 3)]
    Y = [F(x, 3**o) for x, o in zip(delayed["X"], delayed["O"])]
    residual = [Y[i+2]-F(97, 1296)*Y[i+1]+F(1, 1296)*Y[i]
                for i in range(len(Y)-2)]
    s = next(i for i, t in enumerate(residual) if t)
    r, k = gap["r"], s-1
    Dr = Y[0]*Y[2]-Y[1]**2
    entry = next(t for t in delayed["results"] if t["h"] == s)
    Ds = F(entry["det_B"], 3**sum(delayed["O"][s:2*s+1]))
    need(r == 2 and s == gap["first_nonzero_residual_index"] == 12 and
         gap["next_normal_size"] == s+1 and F(gap["residual"]) == residual[s],
         "delayed normal-index boundary")
    need(Ds == (-1)**(k*(k-1)//2)*Dr*residual[s]**k and
         Dr == F(gap["det_Hr"]) and Ds == F(gap["det_H_next"]),
         "normal-index extension identity across a gap")
    return True


def scalar_states(z, carries, p, q):
    X = [z]
    for a in carries:
        numerator = p*X[-1]+a
        need(numerator % q == 0, "every scalar carry is admitted")
        X.append(numerator//q)
    return X


def scalar_vector(a, Z, p, q, h, K, c):
    need(len(c) == K+1 and all(sum(c[j]*a[i+j] for j in range(K+1)) == 0
                              for i in range(h)), "complete scalar rows")
    ct, P = pade(a, c, h, K)
    N = sum(c[j]*p**j*q**(K-j) for j in range(K+1))
    Q = sum(P[j]*q**j*p**(K-1-j) for j in range(K))
    S = sum(c[j]*Z[j] for j in range(K+1))
    need(S % q**h == 0 and q**K*S == Z[0]*N+Q, "scalar source and Pade identities")
    B = F(max(a), p-q)
    need(B > 0, "nonempty bounded carry alphabet")
    upper = (K+1)*max(map(abs, c))*(abs(Z[0])+B)*F(p, q)**K
    need(abs(S) < upper and not (S and upper < q**h), "actual full-alphabet source price")
    return S//q**h, N, upper/q**h


def scalar_controls():
    records = asset("scalar_pade.json")
    need(len(records) == 10, "all ten scalar original controls")
    for row in records:
        p, q, h, K, a = (row[k] for k in ("p", "q", "h", "K", "carries"))
        Z = scalar_states(row["Z0"], a, p, q)
        need(Z == row["states"] and len(a) >= h+K, "literal scalar original and endpoint")
        cs = row["vectors"]
        A = [[a[i+j] for j in range(K+1)] for i in range(h)]
        saturated_basis(A, cs)
        values = [scalar_vector(a, Z, p, q, h, K, c) for c in cs]
        for j in range(1, len(cs)):
            D = cofactor(a, cs[0], cs[j], h, K)
            evaluation = sum(F(t)*F(q, p)**i for i, t in enumerate(D))
            need(p**(K-h-1)*evaluation == values[0][0]*values[j][1]-values[j][0]*values[0][1],
                 "signed Pade cofactor identity")
    need(F(3) > 2*F(9, 8)**2, "binary envelope fails on the full ceiling alphabet")
    return True


def sparse_controls():
    data = asset("sparse_pade.json")
    need(len(data) == 11, "all sparse, dense and padding inputs")
    for name, row in data.items():
        if name in ("dense_word_lll", "padding_counterexample"):
            continue
        fresh = sparse(row["digits"], row["h"], row["K"])
        need(fresh == row, "exact first-representative sparse search and every retained pair")
    for name in ("fibonacci_sturmian", "thue_morse", "period_doubling", "paperfolding"):
        need(data[name+"_24"]["Z0"] == data[name+"_32"]["Z0"],
             "same structured original at both horizons")
    dense = data["dense_word_lll"]
    e, cs, h, K = dense["digits"], dense["vectors"], dense["h"], dense["K"]
    base = data["dense_word_sparse_search"]
    need(e == base["digits"] and base["unique_relations"] == 0,
         "the dense repair uses the literal sparse counterexample")
    need(len(cs) == int(fmpz_mat(cs).rank()) == 33 and
         max(max(map(abs, c)) for c in cs) == dense["max_height"] == 3,
         "all independent dense repair vectors and heights")
    Z = scalar_states(base["Z0"], e, 9, 8)
    values = [scalar_vector(e, Z, 9, 8, h, K, c) for c in cs]
    need(len(dense["pairs"]) == len(cs)-1, "all selected dense pairs")
    for row in dense["pairs"]:
        j = row["j"]
        D = cofactor(e, cs[0], cs[j], h, K)
        value = sum(F(x)*F(8, 9)**i for i, x in enumerate(D))
        need(D == row["D"] and row["height"] == max(map(abs, D), default=0)
             and row["beta_zero"] == (value == 0), "dense cofactor at the actual rational point")
        need(9**(K-h-1)*value == values[0][0]*values[j][1]-values[j][0]*values[0][1],
             "dense repair still pays the original-source identity")
    row = data["padding_counterexample"]
    need(cofactor(row["e"], row["c1"], row["c2"], 2, 4) == [] and
         pade(row["e"], row["c1"], 2, 4)[1] == [0]*4 and
         pade(row["e"], row["c2"], 2, 4)[1] == [0]*4 and row["e"][3] == 1,
         "padded zero forms do not give length K+h agreement")
    return True


def small_controls():
    data = asset("sanity_controls.json")
    wanted = {r["N"]: r for r in data["rationality_control"]}
    z, E = 1, F(0)
    for n in range(1, max(wanted)+1):
        e = z % 2
        E += e*F(2, 3)**(n-1)
        z = (3*z+e)//2
        need(z > 0 and (E+3).numerator % 2**n == 0, "positive rationality-control congruence")
        if n in wanted:
            need(z == wanted[n]["terminal"] and E == F(wanted[n]["partial_E"]),
                 "retained rationality-control endpoints")
    for r in data["admission_counterexamples"]:
        n, digit = r["N"], r["digit"]
        Q = 8**n
        A = sum(digit*9**(n-1-t)*8**t for t in range(n))
        source = (-A*pow(9, -n, Q)) % Q or Q
        need(source == r["source"] == Q-digit, "all-zero/all-one positive admission price")
    r = data["padded_recurrence_admission"]
    need(2*r["Z0"]-5 == r["original_m"] > 0, "literal original for padding counterexample")
    scalar_states(r["Z0"], r["digits"], 9, 8)
    return True


def mahler_controls():
    data = asset("mahler_auxiliary.json")
    need([r["D"] for r in data["auxiliaries"]] == [1, 2, 3, 5], "all auxiliary degrees")
    n = 256
    f = [(-1)**i.bit_count() for i in range(n)]
    for k in range(n):
        need(f[k] == (f[k//2] if k % 2 == 0 else -f[(k-1)//2]),
             "finite Mahler functional equation")
    for row in data["auxiliaries"]:
        D = row["D"]
        monomials = [(i, j) for j in range(D+1) for i in range(D+1)]
        need([tuple(t) for t in row["monomials"]] == monomials, "complete bidegree monomials")
        powers = [[1]+[0]*(n-1)]
        for _ in range(D):
            powers.append(mul(powers[-1], f)[:n])
        c = row["coefficients"]
        need(any(c) and reduce(gcd, c) == 1 and len(c) == len(monomials),
             "primitive nonzero auxiliary polynomial")
        coeff = [sum(x*powers[j][k-i] for x, (i, j) in zip(c, monomials) if k >= i)
                 for k in range(n)]
        order = next(k for k, v in enumerate(coeff) if v)
        need(order >= (D+1)**2-1 == row["target"] and order == row["order"] and
             coeff[order] == row["leading"] and coeff[:order+12] == row["coefficient_window"],
             "exact auxiliary vanishing order and leading coefficient")
    need(len(data["rates"]) == 24 and len(data["products"]) == 16, "all rates and product controls")
    for r in data["rates"]:
        left, right = r["q"]**r["order"], r["p"]**(2*r["D"])
        need(left == r["q_to_order"] and right == r["p_to_denominator_rate"] and
             r["strict_margin"] == (left > right), "complete rational-height exponent")
    for r in data["products"]:
        p, q, count = r["p"], r["q"], r["r"]
        U, direct = 1, F(1)
        for j in range(count):
            U *= p**(2**j)-q**(2**j)
            direct *= 1-F(q, p)**(2**j)
        need(U == r["U"] and 0 < U < p**(2**count-1) and U % 2 == 1 and
             direct == F(U, p**(2**count-1)), "full odd denominator product")
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for label, operation in (
        ("literal changing-core sources and complete saturated integer kernels", changing_kernels),
        ("all four-step branches and signed rational-cycle controls", branch_controls),
        ("normal widths, primitive minima and complete determinant identities", normal_widths),
        ("ten scalar Pade controls with the actual carry-alphabet cost", scalar_controls),
        ("sparse search, dense repair and padded approximation counterexample", sparse_controls),
        ("positive rationality control and exact finite admission prices", small_controls),
        ("Mahler auxiliary polynomials and complete denominator rates", mahler_controls),
    ):
        try:
            checker.check(label, operation())
        except Exception as exc:
            checker.check(label, False, f"{type(exc).__name__}: {exc}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
