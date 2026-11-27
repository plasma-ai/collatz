"""Exact author evidence for L12455.

Replays the numerical donor family, 204 cycle-return mergers, four half-return words, all-clock one-wait cutoffs on five specified sources, finite prefixes of the positive guard, and the complete u=4 coupled-clock cutoffs at the unchanged source. The billion-trit guard is proved by an exact finite-level isometry, not materialized or inferred from its short prefixes.
Run from the repository root:
  uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12455_canonical_return_guard/evidence/main.py

All decisions use integer or rational arithmetic. Inputs are constants in this
file; no cache or external file is read. Default execution is the full stated
scope and normally takes under a minute. Failures remain active under -O.
No file is written; successful execution gives no review tier.
"""

from fractions import Fraction as F
import json
from tools import Checker, evidence_parser


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def step(x, a=3, c=1):
    odd = x.numerator % 2 if isinstance(x, F) else x % 2
    return (a * x + c) / 2 if isinstance(x, F) and odd else (
        x / 2 if isinstance(x, F) else ((a * x + c) // 2 if odd else x // 2)
    )


def coeff(word, a=3, c=1):
    p, b = 1, 0
    for i, letter in enumerate(word):
        if letter == "O":
            p *= a
            b = a * b + c * 2**i
    return p, b, 2 ** len(word)


def native(x, word, a=3, c=1):
    for letter in word:
        odd = x.numerator % 2 if isinstance(x, F) else x % 2
        need(odd == (letter == "O"), "literal parity mismatch")
        x = step(x, a, c)
    return x


def cycle(x, cap=20000):
    xs, seen, odds, word = [], {}, [], []
    count = 0
    while x not in seen and len(xs) < cap:
        seen[x] = len(xs)
        xs.append(x)
        odds.append(count)
        o = x.numerator % 2
        word.append("O" if o else "E")
        count += o
        x = step(x)
    need(x in seen, "cycle cap exhausted")
    mu = seen[x]
    return {"xs": xs, "odds": odds, "mu": mu, "word": "".join(word),
            "period": len(xs) - mu, "set": frozenset(xs[mu:])}

N0, P = 181549864782, 188286357654
JSTAR = 1459496671757834122103436258709470307111638647474261862182822545006511862668855

def clock_relation_lifts(a, b, u=4):
    """All q until the least root exceeds the proved ordinary clock ceiling.

    s=a*r+b; the two tested choices are fixed s=1 and balanced s=r.
    Modulo 3 the root is simple, so each exponent digit has exactly one lift.
    """
    N = N0 + P * JSTAR
    r, period, mod, rows = 0, 2, 3, []

    def residue(rr, mm):
        xx = (pow(2, N + 2, mm) - 5) % mm
        ss = a * rr + b
        return (pow(2, rr + ss + u, mm) * xx
                + (2**u - 3**u) * pow(2, ss, mm) + 3**u) % mm

    initial = [e for e in (0, 1) if residue(e, mod) == 0]
    need(len(initial) == 1, "one initial exponent branch")
    r = initial[0]
    price_candidates = []
    for q in range(1, 1000):
        if q > 1:
            mod *= 3
            choices = [r + k * period for k in range(3) if residue(r + k * period, mod) == 0]
            need(len(choices) == 1, "unique joint clock lift")
            r = choices[0]
            period *= 3
        s = a * r + b
        need(0 <= r < period and residue(r, mod) == 0, "least joint clock root")
        if q > u and s > 0:
            # Necessary original price: 5*2**(r+s+q) < 3**q.
            # If the exponent exceeds 2q, no huge integer is constructed.
            exponent = r + s + q
            pays_bound = exponent < 2 * q and 5 * 2**exponent < 3**q
            if pays_bound:
                price_candidates.append((q, r, s))
        if q in (u + 1, 10, 20, 40):
            rows.append({"q": q, "r": r, "s": s})
        if r + s >= 3 * N + 2:
            need(q > u and q - u < N, "cutoff reached inside admissible v range")
            need(not price_candidates, "all earlier least roots fail original price")
            return {"s_equals_a_r_plus_b": [a, b], "u": u, "q_cutoff": q,
                    "r_cutoff": r, "s_cutoff": s, "clock_ceiling": 3 * N + 2,
                    "price_candidates": price_candidates, "root_samples": rows}
    raise ArithmeticError("joint clock cutoff was not reached")


def run():
    out = {}
    # The existing R320/Q112 full numerical cancellation, then its parameter repair.
    need(native(319, "OO") == native(111, "O" * 4 + "EOOEOO") == 719,
         "original native numerical root")
    need(coeff("EOOEOO") == (81, 170, 64), "numerical suffix coefficients")
    # In z coordinates the donor is (7/9)z-1, and its suffix is (63z+89)/64.
    need(F(63 * 729 + 89, 64) == 729 - 10, "nonzero defect z-729")
    numerical = []
    for A in range(7, 81):
        u = 64 * 3 ** (A - 6) - 1
        Q = 4 * u
        need(Q % 2 == 0 and Q % 3 != 0, "canonical parameterized donor")
        need(native(Q - 1, "O" * 2 + "EOOEOO") == 3**A - 10,
             "parameterized numerical merger")
        if A in (7, 8, 10):
            numerical.append({"A": A, "Q": Q, "source_cut": 3**A - 10,
                              "source_tail_clock": 0, "donor_clock": 8})
    out["numerical_family_samples"] = numerical

    # Inverse (OOE)^m plus full final O normalization, tested symbolically and literally.
    family_checks = 0
    for A in range(8, 42, 2):
        for m in range(A // 2):
            H = 2 ** (3 * m) * 3 ** (A - 2 * m) - 9
            h, v = H, 0
            while h % 3 == 0:
                h //= 3
                v += 1
            Q = 2**v * h
            need(Q > 0 and Q % 2 == 0 and Q % 3 != 0, "normalized inverse donor")
            need(native(Q - 1, "O" * v + "EOO" * m) == 3**A - 10,
                 "inverse-cycle family complete clocks")
            family_checks += 1
    N0, P, D, C0 = 181549864782, 188286357654, 3**23, 452462283127
    need(N0 % 54 == 0 and (N0 // 54) % 3 != 0 and P % 162 == 0,
         "packet v3(N)=3 and N even")
    need(64 * D - 81 * 2**36 > 0 and 81 * (C0 - D) - 64 * D > 0,
         "best inverse-cycle donor remains above full original price")
    out["inverse_cycle_family_checks"] = family_checks
    out["inverse_cycle_best_price_numerator"] = {
        "coefficient_of_2_to_N": 64 * D - 81 * 2**36,
        "constant": 81 * (C0 - D) - 64 * D}
    half_samples = []
    for N in (54, 108, 216, 270):
        Q = 32 * (2**N - 1) // 81
        need(32 * (2**N - 1) % 81 == 0 and Q % 3 != 0,
             "half of the oversized donor is canonical")
        word = "O" * 5 + "EE" + "O" * (N - 2)
        endpoint = 3 ** (N - 1) - 1
        need(native(Q - 1, word) == endpoint,
             "priced half repair returns to the high power orbit")
        need(native(2 ** (N - 1) - 1, "O" * (N - 1)) == endpoint,
             "both full companion clocks")
        half_samples.append({"N": N, "donor_clock": N + 5,
                             "power_clock": N - 1})
    out["half_repair_samples"] = half_samples

    # Exact all-clock E^r O^q closure at the nearly affordable canonical return.
    # A payer must have r<q<N. Least unit-log representatives are nested;
    # their first value >=N therefore closes every remaining q and r.
    jstar = 1459496671757834122103436258709470307111638647474261862182822545006511862668855
    lifts = []
    for label, j in (("j0", 0), ("j25", 25), ("jstar", jstar),
                     ("jstar+2^256", jstar + 2**256),
                     ("jstar+2^1160", jstar + 2**1160)):
        N = N0 + P * j
        r, period, modulus = 1, 2, 3
        candidates, rows = [], []
        for q in range(1, 1001):
            H = (64 * ((pow(2, N, 81 * modulus) - 1) // 81)) % modulus
            need((pow(2, r, modulus) * (H - 1) + 1) % modulus == 0,
                 "least exponent is a full-divisor root")
            rows.append([q, r])
            if r < q:
                candidates.append([q, r])
            if r >= N:
                break
            next_modulus = modulus * 3
            Hnext = (64 * ((pow(2, N, 81 * next_modulus) - 1) // 81)) % next_modulus
            roots = [r + d * period for d in range(3)
                     if (pow(2, r + d * period, next_modulus) * (Hnext - 1) + 1) % next_modulus == 0]
            need(len(roots) == 1, "unique next ternary unit-log digit")
            r = roots[0]
            period *= 3
            modulus = next_modulus
        need(r >= N, "positive original-price cutoff reached")
        need(not candidates, "every earlier least representative fails necessary price")
        lifts.append({"fixture": label, "cutoff_q": q,
                      "cutoff_r": str(r), "N": str(N),
                      "r19": rows[18][1], "r20": rows[19][1],
                      "candidates_r_lt_q": candidates})
    out["near_price_one_wait_closure"] = lifts
    # The same language is inhabited on a deep ordinary cylinder. Its full
    # depth is handled by the proved isometry, not by a billion-trit integer.
    r0 = 2 * 3**18 - 1
    q0 = 2 * r0
    need(q0 < N0, "guard depth fits every original height")
    H20 = (64 * ((pow(2, N0, 81 * 3**20) - 1) // 81)) % 3**20
    need(H20 == 2324522933, "fixed twenty-trit residue of the canonical return")
    need((pow(2, r0, 3**20) * (H20 - 1) + 1) % 3**20 == 0,
         "first wait admits the entire fixed-trit cylinder")
    need(729 * 2**36 - 512 * D > 0, "uniform positive leading price")
    need((729 * 2**36 - 512 * D) * 2**64 + 729 * (D - C0) + 512 * D > 0,
         "full constant in the price, valid for all N>=64")
    j, guard_samples = 0, []
    for depth in range(21, 41):
        mod = 3**depth
        period = 3 ** (depth - 21)
        good = []
        for digit in range(3):
            candidate = j + digit * period
            N = N0 + P * candidate
            H = (64 * ((pow(2, N, 81 * mod) - 1) // 81)) % mod
            if (pow(2, r0, mod) * (H - 1) + 1) % mod == 0:
                good.append(candidate)
        need(len(good) == 1, "unique guard digit in the source parameter")
        j = good[0]
        if depth in (24, 28, 32, 40):
            guard_samples.append({"ternary_depth": depth,
                                  "parameter_modulus": 3 ** (depth - 20), "least_j": j})
    out["inhabited_deep_guard"] = {"first_wait": r0, "last_odd_count": q0,
                                    "parameter_trits": q0 - 20,
                                    "finite_lift_checks_only": guard_samples}

    return out



def main():
    evidence_parser(__doc__, quick=False).parse_args()
    result = run()
    result["coupled_clock_lifts"] = [clock_relation_lifts(0, 1), clock_relation_lifts(1, 0)]
    ck = Checker()
    ck.check("complete_cycle_sample", result["inverse_cycle_family_checks"] == 204)
    ck.check("all_clock_one_wait_cutoffs", [x["cutoff_q"] for x in result["near_price_one_wait_closure"]] == [25, 28, 189, 189, 756])
    ck.check("guard_first_tests", [x["least_j"] for x in result["inhabited_deep_guard"]["finite_lift_checks_only"]] == [20, 1154, 388253, 328818791])
    ck.check("complete_coupled_cutoffs", [x["q_cutoff"] for x in result["coupled_clock_lifts"]] == [189, 190])
    print(json.dumps(result, indent=2))
    return ck.finish()


if __name__ == "__main__":
    raise SystemExit(main())
