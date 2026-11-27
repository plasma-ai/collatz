# evidence: entry
"""Exact source-content characters, primitive images and curved-clock budgets.

The default tests fourteen band banks on four formal words, two source-content
repairs, five actual integer controls, dyadic curved-clock count bounds and
three fully priced levels of the repeated rigid clock.
--quick uses the two smaller orders on each formal word. All checks remain
active under Python -O. Basis witnesses are not claimed to minimize height.
"""

import importlib.util
import json
from fractions import Fraction as Q
from math import ceil, gcd, log2
from pathlib import Path

from tools import evidence_parser

SOURCE = Path(__file__).resolve().parents[5] / "theory/g1_tower/L3345_sheared_carry_image/evidence/main.py"
SPEC = importlib.util.spec_from_file_location("character_band_evidence", SOURCE)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load the retained band implementation")
BAND = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BAND)
check = BAND.check


def vp(value, p):
    check(bool(value), "finite prime valuation input")
    order = 0
    while value % p == 0:
        value //= p
        order += 1
    return order


def curve_word(count):
    word, d = [], 3
    while len(word) < count:
        scale = 2**(d.bit_length() - 1)
        filler = d*d // (4*scale)
        word += [1]*d + [0] + [1, 0]*filler
        d += 1
    return word[:count]


def test_bank(name, word, n, N, D, lam, a=3, eta=1, Y=None):
    all_terms = BAND.source_terms(word)
    terms = [(j, s) for j, s in all_terms if s < N]
    fc = [0]*N
    for j, s in terms:
        fc[s] += eta*2**j
    e = min(vp(c, a) for c in fc if c)
    check(e < n, "released degree is nonnegative")
    sup = BAND.support(n-e-1, lam, D)
    M, _, _ = BAND.matrix(sup, terms, n, N)
    K = BAND.kernel(M)
    realized = BAND.bank(word, len(word), a, eta) if Y is None else Y
    q = Q(2, a)
    Sn = sum(Q(2**j)*q**s for j, s in terms if s <= n)
    records = []
    for index in range(K.nrows()):
        row = [int(K[index, j]) for j in range(K.ncols())]
        row, _ = BAND.x_deflate(row, sup)
        P, C = BAND.pair(row, sup, terms, n, eta)
        check(all(c % a**e == 0 for c in C), "complete specialized source content")
        chi = (C[n]//a**e) % a if len(C) > n else 0
        if not chi:
            continue
        alpha = a**n * BAND.peval(P, q)
        beta = a**n * BAND.peval(C, q)
        check(alpha.denominator == beta.denominator == 1, "integral evaluated image")
        alpha, beta = int(alpha), int(beta)
        check(alpha % a**(e+1) == 0 and vp(beta, a) == e, "character valuation split")
        g = gcd(alpha, beta)
        al, be = alpha//g, beta//g
        check(vp(g, a) == e and al % a == 0 and be % a != 0, "full content root test")
        check(gcd(al, be) == 1, "full primitive pair")
        weighted = sum(abs(c)*Q(2**i)*q**l for c, (i, l) in zip(row, sup))
        L = sum(map(abs, row))
        check(weighted <= 2**(2*D)*L, "band weighted height")
        raw_cost = a**n * sum(abs(c)*q**l for l, c in enumerate(P))
        check(raw_cost <= a**n*weighted, "explicit complete-kernel lift cost")
        check(abs(alpha)+abs(beta) <= raw_cost*(1+Sn), "forward image cost")
        # All intermediate source coefficients are retained in the exact kernel.
        product = [0]*(N+n)
        for j, s in terms:
            for l, coeff in enumerate(P):
                product[s+l] += eta*2**j*coeff
        check(not any(product[n+1:N]), "specialized cancellation window")
        weights = []
        for c, (i, l) in zip(row, sup):
            if c:
                future = [j+s for j, s in all_terms if s >= N-l]
                check(bool(future), "retained prefix reaches every tail minimum")
                weights.append(BAND.v2(c)+i+l+min(future))
        mu = min(weights)
        check(mu < len(word), "finite prefix certifies the precision")
        check((alpha*realized+beta) % 2**mu == 0, "weighted tail congruence")
        value = al*realized+be
        check(value != 0, "integer-root exclusion")
        precision = mu-BAND.v2(g)
        check(precision >= 0, "primitive precision for tested character")
        check(value % 2**precision == 0, "complete-content precision")
        if Y is not None:
            check(2**precision <= Y*(abs(al)+abs(be)), "same positive integer ceiling")
        records.append({"pair": [al, be], "precision": precision, "coefficient_norm": L,
                        "margin": precision-log2(abs(al)+abs(be)), "character": chi})
    best = max(records, key=lambda rec: rec["margin"]) if records else None
    fixtures = {
        ("curve", 12): ((38313, 47992), 26),
        ("curve", 16): ((2075823, 1827784), 36),
        ("curve", 24): ((-119297390037555, -149356831605416), 53),
        ("integer_3_1_27", 12): ((4785453, 225044), 27),
    }
    if (name, n) in fixtures:
        target, target_precision = fixtures[name, n]
        check(any(tuple(rec["pair"]) in (target, tuple(-x for x in target))
                  and rec["precision"] >= target_precision for rec in records),
              "displayed finite witness reconstructed")
    if Y is None:
        check(best is not None, "formal-bank first character witness")
        check(2**best["precision"] > sum(map(abs, best["pair"])), "positive finite margin")
    elif (a, eta, Y) in ((3, 1, 8), (3, -1, 4), (3, -1, 16), (5, 1, 4)):
        check(best is None, "no false cyclic character escape")
    print(json.dumps({"name": name, "n": n, "N": N, "D": D, "source_order": e,
                      "kernel_rank": K.nrows(), "character_witnesses": len(records),
                      "best_basis_witness": best}), flush=True)


def curved_counts():
    odd = even = 0
    low = high = Q(0)
    budgets = 0
    for d in range(3, 65537):
        if d & (d-1) == 0 and d >= 16:
            n = ceil(Q(4*odd, 7))
            N = 7*n//4
            D = ceil(Q(n, 25))
            delta = high-low
            gamma = min(Q(0), low, Q(even)-Q(7, 25)*N)
            V = ceil(Q(32, 25)*N+gamma)
            v_lower = 2*D*n
            m_upper = ceil((N-n-1)*(2*D+delta+2))
            check(N-Q(8, 5)*n-2*D > 0, "positive conditional wider-band leading budget")
            if v_lower > m_upper:
                exponent = ceil(Q(m_upper, v_lower-m_upper))
                upper_v = (2*D+1)*n
                norm_bits = upper_v.bit_length()+exponent*(even+1).bit_length()
                full_gain = Q(V)-Q(11, 6)*n-2*D-norm_bits-5
                check(full_gain > 0, "unconditional finite first-image budget with all charges")
                budgets += 1
                print(json.dumps({"depth_end": d, "n": n, "N": N,
                                  "global_oscillation": str(delta),
                                  "pigeonhole_exponent": exponent,
                                  "weighted_precision": V,
                                  "unconditional_margin_lower": str(full_gain),
                                  "conditional_gain_lower": str(N-Q(8, 5)*n-2*D)}), flush=True)
                if d == 65536:
                    check(exponent <= 18, "finite first test of the asymptotic dimension budget")
        scale = 2**(d.bit_length()-1)
        filler = d*d//(4*scale)
        clearance = 3*d+1-4*filler
        check(clearance >= d+1, "curved-clock H1 clearance")
        check(3*d-4*filler > 0, "shallow anchors are not pd")
        check(1+filler <= Q(d+filler, 2), "source j<=s/2 block increment")
        first_s, first_j = odd+d, even
        last_s, last_j = first_s+filler, first_j+filler
        for s, j in ((first_s, first_j), (last_s, last_j)):
            check(2*j <= s, "source point geometric bound")
            deviation = Q(j)-Q(7, 25)*s
            low, high = min(low, deviation), max(high, deviation)
        # Check the interior pd formula in a bounded domain independently.
        if d < 128:
            next_score_difference = 1-2*d-4*filler
            for k in range(d):
                pd_from_scores = -5*k >= next_score_difference
                check(pd_from_scores == (5*(d-k) >= clearance), "interior pd points retained")
        odd += d+filler
        even += 1+filler
    check(budgets > 0, "finite curved dimension-budget first tests")
    check(8*20**2 < 9*19**2, "source geometric ratio below 19/20")
    check(3**5 < 2**8, "three-specific rational height comparison")
    check(7**6 < 2**17, "all-multiplicity derivative clearing comparison")
    x = Q(14, 9)
    check((3*x**3-7*x**2+4)/50 == -Q(8, 243), "exact curved deviation minimum")
    check(Q(3, 4)*(Q(2, 25)+Q(14, 675)) == Q(17, 225), "dimension leading constants")
    check(Q(32, 25)-Q(8, 675) == Q(856, 675), "weighted source precision constant")
    check(Q(1498, 675)-Q(11, 6)-Q(2, 25) == Q(413, 1350), "positive first-image gain")


def rigid_repetition():
    for level in range(1, 4):
        odd = even = carry = 0
        for j in range(3**level-1):
            power = 1
            while 3*power <= j+1:
                power *= 3
            g = 2*power
            d = 4*g
            carry = 3**d*carry + 2**d*(2**g-1)*2**(odd+even)
            odd += d
            even += g
        check(odd == 2*(9**level-1), "rigid original odd count")
        check(even == (9**level-1)//2, "rigid original even count")
        g = 2*3**level
        d, h = 4*g, 2*3**level
        a, b, c = 3**d, 2**(d+g), 2**d*(2**g-1)
        D = a-b
        check(D > 0 and c > 0, "rigid positive original-bank form")
        start = Q(3**odd*7+carry, 2**(odd+even))
        end = start
        for _ in range(h):
            end = (a*end+c)/b
        check(a**h*(D*start+c) == b**h*(D*end+c), "rigid repeated-block identity")
        form = D*(3**odd*7+carry)+c*2**(odd+even)
        check(form == 2**(odd+even)*(D*start+c), "rigid full-prefix pullback")
        precision = odd+even+h*(d+g)
        check(2*precision == 45*9**level-5, "rigid full-prefix precision count")
        check(2**(odd+even) <= 3**odd, "rigid prefix height comparison")
        print(json.dumps({"rigid_level": level, "odd_prefix": odd,
                          "even_prefix": even, "repetitions": h,
                          "conditional_precision": precision}), flush=True)


def main():
    args = evidence_parser(__doc__).parse_args()
    configs = ((12, 21, 6), (16, 28, 8)) if args.quick else ((12, 21, 6), (16, 28, 8), (24, 42, 10))
    for name in ("thue", "filler", "kink", "curve"):
        word = curve_word(1600) if name == "curve" else BAND.formal_word(1600, name)
        for params in configs:
            test_bank(name, word, *params, Q(7, 25) if name == "curve" else Q(2, 5))
        if name == "curve" and not args.quick:
            for params in ((32, 56, 12), (48, 84, 6)):
                test_bank(name, word, *params, Q(7, 25))
    for gap in (2, 6):
        word = []
        for d in range(3, 80):
            word += [1]*d+[0]*gap
        test_bank(f"constant_gap_{gap}", word, 16, 28, 8, Q(1, 5))
    for a, eta, seed in ((3, 1, 7), (3, 1, 27), (3, -1, 5), (3, -1, 17), (5, 1, 1)):
        test_bank(f"integer_{a}_{eta}_{seed}", BAND.word_integer(seed, 1600, a, eta),
                  12, 21, 8, Q(2, 5), a, eta, (a-2)*seed+eta)
    curved_counts()
    rigid_repetition()
    return BAND.CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
