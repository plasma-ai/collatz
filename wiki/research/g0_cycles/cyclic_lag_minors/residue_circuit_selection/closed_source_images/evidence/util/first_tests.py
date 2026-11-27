"""First tests of the prime, signed-sum and conditional height mechanisms, exact arithmetic.

No factoring oracle or unproved distribution model is a premise. The large
denominators are screened only at primes below 100000, with that limitation
explicit. The macro-bound leg is conditional on H and the published starting
range below 2^71; neither upstream assertion is re-audited here.
"""

from evidence_support import OUT, ASSETS, require
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import even_image as old
import sympy as sp

sys.set_int_max_str_digits(0)


def sum_word(w, modulus=None, mu=3, c=1):
    S, B = 0, 0
    for a in w:
        S = mu * S + c * (pow(2, B, modulus) if modulus else 2 ** B)
        if modulus:
            S %= modulus
        B += a
    return S


def checked_order(a, p):
    order = int(sp.n_order(a, p))
    require((pow(a, order, p) == 1), 'exact obligation at line 35')
    for ell in sp.factorint(order):
        require((pow(a, order // int(ell), p) != 1), 'exact obligation at line 37')
    return order


def prime_walk():
    data = json.loads(old.ASSET.read_text())
    rows = [(n, w) for n, w, mu, c in data["sources"] if len(w) == 306]
    rows += [("long " + str(r["trial"]), r["word"]) for r in data["long"]]
    primes = list(map(int, sp.primerange(5, 100000)))
    out = []
    for name, w in rows:
        A, K = sum(w), len(w)
        D = 2 ** A - 3 ** K
        S = sum_word(w)
        factors = [p for p in primes if pow(2, A, p) == pow(3, K, p)]
        rec = {"name": name, "A": A, "K": K, "D_bits": D.bit_length(),
               "conductor_bits": (D // math.gcd(D, S)).bit_length(), "small_prime_tests": []}
        for p in factors:
            require((D % p == 0), 'exact obligation at line 55')
            e, rest = 0, D
            while rest % p == 0:
                rest //= p
                e += 1
            modulus = p ** e
            r = sum_word(w, p)
            residue_power = sum_word(w, modulus)
            require((S % p == r and S % modulus == residue_power), 'exact obligation at line 63')
            rec["small_prime_tests"].append({"p": p, "valuation_D": e,
                                             "ord_2": checked_order(2, p),
                                             "ord_3": checked_order(3, p), "S_mod_p": r,
                                             "modulus": modulus, "S_mod_prime_power": residue_power,
                                             "ord_2_prime_power": checked_order(2, modulus),
                                             "ord_3_prime_power": checked_order(3, modulus)})
        require((any(row["S_mod_prime_power"] != 0 for row in rec["small_prime_tests"])), 'exact obligation at line 70')
        out.append(rec)
    family = []
    for k in range(1, 13):
        w = [2] * k + [3]
        D = 2 ** sum(w) - 3 ** len(w)
        S = sum_word(w)
        require((S == 4 ** (k + 1) - 3 ** (k + 1)), 'exact obligation at line 77')
        require((D - S == 4 ** (k + 1)), 'exact obligation at line 78')
        require((math.gcd(D, S) == 1), 'exact obligation at line 79')
        factors = {int(p): int(e) for p, e in sp.factorint(D).items()}
        family.append({"k": k, "D": D, "S": S, "factors": factors,
                       "orders": [[p, checked_order(2, p), checked_order(3, p), S % p]
                                  for p in factors]})
    # Fixed prime orders do not determine the defect of a moving ordered word.
    w0 = [1, 1, 1, 2, 2, 2, 1, 1, 1, 5, 1, 1, 2, 2]
    w1 = [1] * 13 + [10]
    require((sum(w0) == sum(w1) == 23 and len(w0) == len(w1) == 14), 'exact obligation at line 87')
    p = 45641
    require((2 ** 23 - 3 ** 14 == 79 * p), 'exact obligation at line 89')
    require((sum_word(w0) == 385 * p), 'exact obligation at line 90')
    require((sum_word(w1, p) != 0), 'exact obligation at line 91')
    output = {"large_sources_partial_factor_screen": out, "one_defect_family": family,
              "same_totals_and_orders_counterexample": {
                  "A": 23, "K": 14, "p": p,
                  "ord_2": checked_order(2, p), "ord_3": checked_order(3, p),
                  "zero_word": w0, "nonzero_word": w1,
                  "residues": [sum_word(w0, p), sum_word(w1, p)]}}
    (OUT / "prime_walk.json").write_text(json.dumps(output, indent=2) + "\n")
    print("prime walk", [(r["name"], r["small_prime_tests"]) for r in out], flush=True)


def distribution(A, K, mu=3, c=1):
    D = abs(2 ** A - mu ** K)
    require((D > 0), 'exact obligation at line 104')
    stages = {0: Counter({0: 1})}
    peak = 0
    for i in range(A):
        nxt = {}
        for k, hist in stages.items():
            if k + (A - i - 1) >= K:
                dest = nxt.setdefault(k, Counter())
                dest.update(hist)
            if k < K:
                dest = nxt.setdefault(k + 1, Counter())
                step = c * pow(2, i, D)
                for r, count in hist.items():
                    dest[(mu * r + step) % D] += count
        stages = nxt
        peak = max(peak, sum(map(len, stages.values())))
    hist = stages[K]
    N = math.comb(A, K)
    require((sum(hist.values()) == N), 'exact obligation at line 122')
    Z = hist[0]
    if math.gcd(A, K) == 1:
        require((Z % A == 0), 'exact obligation at line 125')
    return {"A": A, "K": K, "mu": mu, "c": c, "D": D,
            "N": N, "Z": Z, "signed_character_sum": D * Z,
            "collision_E": sum(v * v for v in hist.values()),
            "number_residues": len(hist), "peak_state_residues": peak}


def fourier():
    specs = [(3, 1, 3, 1), (5, 2, 3, 1), (7, 2, 3, 1),
             (13, 8, 3, 1), (16, 10, 3, 1), (18, 11, 3, 1),
             (20, 12, 3, 1), (21, 13, 3, 1),
             (3, 2, 3, -1), (11, 7, 3, -1), (3, 2, 3, 1), (11, 7, 3, 1),
             (7, 3, 5, 1), (5, 3, 3, 5), (4, 2, 3, 7)]
    output = [distribution(*spec) for spec in specs]
    require((all(r["Z"] == 0 for r in output[:8])), 'exact obligation at line 139')
    require(([r["Z"] for r in output[8:]] == [3, 11, 3, 11, 14, 10, 6]), 'exact obligation at line 140')
    # Exact character sums, rather than floating Fourier sums, are the
    # coefficients in Z[z]/(z^D-1). Orthogonality is an exact linear functional.
    (OUT / "signed_fourier.json").write_text(json.dumps(output, indent=2) + "\n")
    print("signed Fourier", [(r["A"], r["K"], r["mu"], r["c"], r["Z"]) for r in output], flush=True)


def floor_sum(n, m, a, b):
    """Sum floor((a*i+b)/m), 0 <= i < n, by the Euclidean recurrence."""
    out = 0
    while True:
        q, a = divmod(a, m)
        out += q * n * (n - 1) // 2
        q, b = divmod(b, m)
        out += q * n
        ymax = a * n + b
        if ymax < m:
            return out
        n, b = divmod(ymax, m)
        m, a = a, m


def log_bracket(x, terms=180):
    v = 2 * sum((x ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    return v, v + 2 * x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))


def near_upper_count(N, alpha, b):
    p, q = alpha.numerator, alpha.denominator
    base = floor_sum(N, q, p, p)
    shifted = floor_sum(N, q * 2 ** b, p * 2 ** b, p * 2 ** b + q)
    return shifted - base


def delta_power(N, lower, upper):
    # Both endpoint ceilings must agree for every denominator, not just at
    # the minimizer. Nonnegative floor differences sum to zero exactly.
    lsum = floor_sum(N, lower.denominator, lower.numerator, lower.numerator)
    usum = floor_sum(N, upper.denominator, upper.numerator, upper.numerator)
    require((N < min(lower.denominator, upper.denominator)), 'exact obligation at line 179')
    require((lsum == usum), 'exact obligation at line 180')
    a, b = 0, max(2, N.bit_length() * 2)
    while near_upper_count(N, upper, b):
        b *= 2
    while b - a > 1:
        middle = (a + b) // 2
        if near_upper_count(N, upper, middle):
            a = middle
        else:
            b = middle
    require((not near_upper_count(N, upper, b)), 'exact obligation at line 190')
    require((near_upper_count(N, upper, b - 1)), 'exact obligation at line 191')
    # All positive gaps A-K*log2(3) exceed 2^-b; concavity on [0,1]
    # gives 1-2^-g >= g/2, hence delta > 2^-(b+1).
    return b + 1


def ceil_log2(q):
    q = F(q)
    b = q.numerator.bit_length() - q.denominator.bit_length()
    while F(2) ** b < q:
        b += 1
    while F(2) ** (b - 1) >= q:
        b -= 1
    return b


def macro():
    for n in range(1, 14):
        for m in range(1, 12):
            for a in range(15):
                for b in (0, 3, 17):
                    require((floor_sum(n, m, a, b) == sum((a * i + b) // m for i in range(n))), 'exact obligation at line 212')
    l2, u2 = log_bracket(F(1, 3))
    l32, u32 = log_bracket(F(1, 5))
    lower, upper = (l2 + l32) / u2, (u2 + u32) / l2
    # Compact outward dyadics make the Euclidean computations cheap.
    Q = 2 ** 256
    p = math.floor(lower * Q)
    require((F(p, Q) < lower < upper < F(p + 1, Q)), 'exact obligation at line 219')
    lower, upper = F(p, Q), F(p + 1, Q)
    require((upper < F(158497, 100000)), 'exact obligation at line 221')
    # Validate the unbounded recurrence against all denominators in small domains.
    for N in (1, 3, 10, 100, 1000):
        power = delta_power(N, lower, upper)
        gap = min(math.ceil(k * upper) - k * upper for k in range(1, N + 1))
        require((F(2) ** (-(power - 1)) < gap <= F(2) ** (-(power - 2))), 'exact obligation at line 226')
    C = F(158497, 100000)
    D_r = F(0)
    Fbar = F(45198, 1909)
    X = 2 ** 71
    output = []
    for r in range(1, 97):
        D_r += C ** (r - 1)
        k = 1
        while not (2 ** k > 15 * D_r * (18441 + 6 * k) + 35 * r - 7 and
                   2 ** k > 135 * D_r):
            k += 1
        initial = 2 ** k - 1
        N = initial
        refinement = []
        while True:
            power = delta_power(N, lower, upper)
            height = r * Fbar * 2 ** power - 1
            log_bound = ceil_log2(r * Fbar / 2) + power
            next_N = min(N, math.ceil(15 * D_r * log_bound + 35 * r - 7) - 1)
            refinement.append([str(N), power, str(next_N)])
            if next_N == N:
                break
            N = next_N
        output.append({"r": r, "initial_K_bound": str(initial), "K_bound": str(N),
                       "delta_lower_exponent": power, "run_start_upper": str(height),
                       "upper_height_bits": ceil_log2(height), "below_published_range": height < X,
                       "refinement": refinement})
    (OUT / "macro_first_test.json").write_text(json.dumps({
        "conditional_premises": ["L2921 minimum H", "published coverage of 1 <= n < 2^71"],
        "log2_3_outward_numerator": str(p), "denominator_power": 256,
        "fixed_dictionary": "one exponent >=2 or seven exponents totaling twelve",
        "rows": output}, indent=2) + "\n")
    good = [r for r in output if r["below_published_range"]]
    print("macro maximum tested r with this certificate", good[-1], flush=True)
    print("macro next failed estimate", output[len(good)], flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 1 or "prime" in sys.argv:
        prime_walk()
    if len(sys.argv) == 1 or "fourier" in sys.argv:
        fourier()
    if len(sys.argv) == 1 or "macro" in sys.argv:
        macro()
