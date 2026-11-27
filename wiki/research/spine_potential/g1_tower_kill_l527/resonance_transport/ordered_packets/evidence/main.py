"""Exact finite probes for ordered packets and the actual-chain loss sketch.

All identity and coverage checks use integers or Fraction and survive -O.
Printed logarithmic scores are descriptive floats, never proof inequalities.
No finite grid establishes a uniform loss bound or an infinite integer orbit.
"""

from fractions import Fraction
from itertools import combinations
from pathlib import Path
import json
import math
import sys

from tools import Checker, evidence_parser
from util.pade_probe import run as pade_probe


ROOT = Path(__file__).resolve().parent / 'output'
CHECKER = Checker(quiet=True)
ALPHA = math.log2(3)
EPS = 0.01


def check(condition, description):
    if not CHECKER.check(description, condition):
        CHECKER.finish()
        raise ValueError(description)


def v2(n):
    check(n != 0, "nonzero valuation argument")
    return (abs(n) & -abs(n)).bit_length() - 1


def nondegenerate_small(terms):
    for count in range(1, len(terms) + 1):
        for subset in combinations(terms, count):
            check(sum(subset) != 0, "nonzero subsum")


def bit_packet(exponent, positive=False):
    bank = 3**exponent
    top = bank.bit_length() - 1
    correction = (1 << (top + 1)) - bank if positive else bank - (1 << top)
    clocks = [j for j in range(correction.bit_length()) if correction >> j & 1]
    sign = 1 if positive else -1
    terms = [bank] + [sign * (1 << j) for j in clocks]
    total = sum(terms)
    V = top + 1 if positive else top
    check(total == 1 << V, "binary ordered identity")
    partial = bank
    for j in clocks:
        check(v2(partial) == j, "exact partial valuation")
        partial += sign * (1 << j)
    check(v2(partial) == V, "final valuation")
    if positive:
        check(all(t > 0 for t in terms), "positive nondegeneracy")
    else:
        check(sum(-t for t in terms[1:]) < bank, "signed nondegeneracy")
    if len(terms) <= 13:
        nondegenerate_small(terms)
    H = max(map(abs, terms))
    return dict(E=exponent, sign=sign, V=V, width=len(clocks),
                binary_ones=bank.bit_count(), Q=V-EPS*math.log2(H),
                Q_per_width=(V-EPS*math.log2(H))/len(clocks),
                first_clocks=clocks[:12])


def logarithm_test():
    precision = 16
    modulus = 1 << precision
    period = 1 << (precision - 2)
    table = {}
    x = 1
    for s in range(period):
        check(x not in table, "generator injective")
        table[x] = s
        x = x * (-3) % modulus
    check(x == 1 and len(table) == period, "generator period")
    checked = high = 0
    for M in range(1, 1024, 2):
        sign = int(M % 4 == 3)
        s = table[((-1)**sign * M) % modulus]
        for d in range(129):
            g = v2(3**d * M + 1)
            if (d + sign) % 2 == 0:
                check(g == 1, "wrong-sign exact valuation")
            else:
                residue = (d + s) % period
                if residue:
                    check(g == 2 + v2(residue), "logarithm exact valuation")
                else:
                    check(g >= precision, "finite-precision lower bound")
                    high += 1
            checked += 1
    return dict(precision=precision, pairs=checked, unresolved_high_precision=high)


def generic_chain(bank, increments):
    M = bank
    D = K = 0
    terms = [bank]
    stages = []
    for a in increments:
        q = 3**a * M + 1
        g = v2(q)
        Mnext = q >> g
        terms = [3**a * t for t in terms] + [1 << K]
        K += g
        D += a
        check(sum(terms) == (1 << K) * Mnext, "generic chain identity")
        stages.append(dict(M=M, a=a, g=g, next_M=Mnext))
        M = Mnext
    compatibility = [stages[j]["g"] == increments[j+1] + 1
                     for j in range(len(stages)-1)]
    return dict(bank=bank, increments=increments, stages=stages,
                terms=terms, V=K, D=D, compatible=compatibility)


def gap_one_fixture(depths):
    C = K = D = 0
    for d, following in zip(depths, depths[1:]):
        C = 3**d * C + (1 << K)
        D += d
        K += following + 1
    modulus = 1 << (K + 1)
    M0 = (((1 << K) - C) * pow(3**D, -1, modulus)) % modulus
    check(M0 > 0 and M0 % 2 == 1, "positive odd original bank")
    M = M0
    x = (M << depths[0]) - 1
    check(x > 0, "positive original state")
    terms = [M0]
    clocks = []
    exponents = []
    elapsed = total_d = 0
    for d, following in zip(depths, depths[1:]):
        check(v2(x+1) == d, "actual input depth")
        q = 3**d * M + 1
        check(v2(q) == following+1, "actual next depth and gap")
        out = 3**d * M - 1
        check(v2(out) == 1, "exactly one even step")
        x = out >> 1
        M = q >> (following+1)
        check(x+1 == M << following and M % 2 == 1, "same-orbit bank")
        terms = [3**d * t for t in terms] + [1 << elapsed]
        exponents = [a+d for a in exponents] + [0]
        clocks.append(elapsed)
        elapsed += following + 1
        total_d += d
    check(sum(terms) == M << K, "full actual identity")
    check(all(clocks[j]+exponents[j] == D-depths[0]+j
              for j in range(len(clocks))), "diagonal compatibility")
    H = max(terms)
    Q = K-math.log2(M0)-EPS*math.log2(H)
    return dict(depths=depths, M0_hex=hex(M0), terminal_bank_hex=hex(M),
                K=K, D=D, width=len(depths)-1, bank_bits=M0.bit_length(),
                Q=Q, Q_per_width=Q/(len(depths)-1),
                min_depth=min(depths), max_depth=max(depths))


def actual_blocks():
    # Every initial (M,d) names one ordinary integer. A block only continues
    # if the genuine orbit's next reset also has gap one.
    maxima = {}
    capped = 0
    pairs = 0
    for bank in range(1, 512, 2):
        for d0 in range(1, 17):
            M = bank
            d = d0
            H = bank
            K = D = 0
            depths = [d]
            seen = set()
            for width in range(1, 129):
                if (M, d) in seen:
                    break
                seen.add((M, d))
                exit_x = 3**d*M - 1
                if v2(exit_x) != 1:
                    break
                following_x = exit_x >> 1
                following = v2(following_x+1)
                Mnext = (following_x+1) >> following
                H = max(3**d * H, 1 << K)
                K += following + 1
                D += d
                depths.append(following)
                check((3**d*M+1) == Mnext << (following+1), "actual reset")
                Q = K-math.log2(bank)-EPS*math.log2(H)
                pairs += 1
                if width not in maxima or Q > maxima[width]["Q"]:
                    maxima[width] = dict(Q=Q, Q_per_width=Q/width, bank=bank,
                                         depths=depths[:], K=K, D=D,
                                         terminal_bank=Mnext)
                M, d = Mnext, following
            else:
                capped += 1
    return dict(initial_states=256*16, checked_resets=pairs,
                length_cap_hit=capped, max_by_width=maxima)


def transported_quality():
    # Actual reset: x=13 ->20 ->10 ->5; d=d'=1, g=2.
    M, Mnext, d, k, toll = 7, 3, 1, 3, 3
    local = [3, 1]
    ancestor = [21, 3, 8]
    check(3**d*M+toll == (1 << k)*Mnext, "transport reset")
    check(sum(ancestor) == (1 << k)*sum(local), "transport sum")
    nondegenerate_small(ancestor)
    local_Q = v2(sum(local))-math.log2(Mnext)-EPS*math.log2(max(local))
    pulled_Q = v2(sum(ancestor))-math.log2(M)-math.log2(toll)-EPS*math.log2(max(ancestor))
    corrected_delta = k+math.log2(Fraction(Mnext, M))-math.log2(toll)-EPS*math.log2(7)
    # Encode 100*Q multiplicatively for epsilon=1/100; no float check.
    local_score = Fraction(2**(100*v2(sum(local))), Mnext**100*max(local))
    pulled_score = Fraction(2**(100*v2(sum(ancestor))), (M*toll)**100*max(ancestor))
    expected_ratio = Fraction(2**(100*k)*Mnext**100*max(local), (M*toll)**100*max(ancestor))
    check(pulled_score/local_score == expected_ratio, "full exact charge identity")
    omitted_ratio = Fraction(2**(100*k)*max(local), toll**100*max(ancestor))
    check(expected_ratio/omitted_ratio == Fraction(Mnext, M)**100 and expected_ratio < omitted_ratio,
          "omitted bank charge is a strict error")
    return dict(local=local, ancestor=ancestor, local_Q=local_Q, pulled_Q=pulled_Q,
                correct_delta=corrected_delta,
                missing_bank_charge=math.log2(Fraction(Mnext, M)),
                advertised_delta=k-math.log2(toll)-EPS*math.log2(7))


def carry_prefix(seed):
    x = seed
    O = 0
    Y = Fraction(seed+1)
    product = Fraction(1)
    product_x = Fraction(1)
    seen = set()
    reciprocal = Fraction(0)
    maximum = Fraction(1)
    for t in range(1000):
        if x in seen:
            break
        seen.add(x)
        reciprocal += Fraction(1, x)
        if x % 2:
            product_x *= Fraction(3*x+1, 3*x)
            x = (3*x+1)//2
            O += 1
        else:
            Y += Fraction(1 << t, 3**O)
            product *= Fraction(x+2, x+1)
            x //= 2
        check(Y == Fraction((1 << (t+1))*(x+1), 3**O), "finite y telescope")
        check(Y == (seed+1)*product, "finite even-step product")
        check(Fraction((1 << (t+1))*x, 3**O) == seed*product_x, "finite odd-step product")
        maximum = max(maximum, Y/(seed+1))
    else:
        raise ValueError("carry fixture exceeded disclosed finite cap")
    return dict(seed=seed, distinct_states=len(seen), omega_max=float(maximum),
                reciprocal_sum=float(reciprocal))


def local_log_obstruction():
    records = []
    for d in (2, 3, 4):
        period = 2 * 3**(d-1)
        for t in (1, 2, 4, 8):
            N = period*t
            M, remainder = divmod((1 << N)-1, 3**d)
            check(remainder == 0 and M % 2 == 1, "integer pole bank")
            check(v2(3**d*M+1) == N, "arbitrarily tall local resonance")
            check(v2(3**d*M-1) == 1, "genuine gap one")
            xnext = (3**d*M-1)//2
            check(xnext == (1 << (N-1))-1, "same-orbit next depth")
            records.append(dict(d=d, N=N, next_depth=N-1, M_hex=hex(M),
                                bank_bits=M.bit_length(),
                                local_quality=N-math.log2(M)-EPS*d*ALPHA))
    return records


def ramp_complexity(n):
    # Every later gap is >= n, so later n-factors contain at most one zero.
    # Those factors already occur in this exact finite prefix. This counts
    # the full infinite word 1^2 0 1^3 0 1^4 0 ... at the specified n.
    word = ''.join('1'*d+'0' for d in range(2, n+3)) + '1'*n
    factors = set()
    mask = (1 << n)-1
    value = 0
    for j, symbol in enumerate(word):
        value = (value*2+int(symbol)) & mask
        if j+1 >= n:
            factors.add(value)
    # A concrete quadratic lower family: two zeros with a ones before the
    # first and h ones between them; neighbors have h-1 and h+1 ones.
    explicit = set()
    for h in range(2, n):
        for a in range(max(0, n-2*h-3), min(h-1, n-h-2)+1):
            tail = n-a-h-2
            if 0 <= tail <= h+1:
                pattern = '1'*a+'0'+'1'*h+'0'+'1'*tail
                check(len(pattern) == n and pattern in word, "two-zero ramp factor")
                explicit.add(int(pattern, 2))
    check(explicit <= factors, "quadratic subfamily retained")
    return dict(n=n, complexity=len(factors), two_zero_subfamily=len(explicit),
                slope=len(factors)/n)


def signed_cycle(q, sigma, seed):
    x = seed
    states = []
    while x not in states:
        states.append(x)
        x = (q*x+sigma)//2 if x % 2 else x//2
        check(x > 0 and len(states) <= 50, "positive cycle control")
    check(x == seed, "cycle returns to original integer")
    anchor_indices = [i for i, x in enumerate(states) if x % 2 and states[i-1] % 2 == 0]
    resets = []
    for index in anchor_indices:
        start = states[index]
        y = (q-2)*start+sigma
        d = v2(y)
        bank = y >> d
        exit_x = start
        for _ in range(d):
            check(exit_x % 2 == 1, "maximal odd run")
            exit_x = (q*exit_x+sigma)//2
        check(exit_x % 2 == 0, "even exit")
        g = v2(exit_x)
        next_x = exit_x >> g
        next_y = (q-2)*next_x+sigma
        next_d = v2(next_y)
        next_bank = next_y >> next_d
        toll = sigma*((1 << g)-1)
        check((next_bank << (g+next_d)) == q**d*bank+toll, "signed reset control")
        if q == 5:
            check(y % 3 == 1 and next_y % 3 == 1, "5x+1 chart congruence")
        resets.append(dict(x=start, d=d, M=bank, g=g, next_d=next_d,
                           next_M=next_bank, toll=toll))
    return dict(q=q, sigma=sigma, seed=seed, states=states, resets=resets)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    ROOT.mkdir(exist_ok=True)
    check(5**40 < 2**55*3**24 and 3**24 < 2**39 and 3**40 < 2**79,
          "exact reciprocal-bound constants")
    data = {"pade_first_test": pade_probe()}
    data["transport"] = transported_quality()
    data["binary_packets"] = [bit_packet(e, positive) for e in (8, 16, 32, 64, 128, 256, 512, 1024)
                                for positive in (False, True)]
    data["logarithm"] = logarithm_test()
    data["generic_mismatch"] = generic_chain(1, [1, 3])
    data["actual_blocks"] = actual_blocks()
    fixtures = []
    for r in (4, 8, 16, 32, 64):
        for label, depths in (
            ("constant", [3]*(r+1)),
            ("ramp", list(range(2, r+3))),
            ("slow", [2+int(math.isqrt(i)) for i in range(r+1)]),
            ("alternating", [2+i//4+(i%2) for i in range(r+1)]),
        ):
            item = gap_one_fixture(depths)
            item["family"] = label
            fixtures.append(item)
    data["actual_fixtures"] = fixtures
    data["real_carry"] = [carry_prefix(n) for n in (1, 7, 27, 871)]
    data["local_log_obstruction"] = local_log_obstruction()
    data["ramp_complexity"] = [ramp_complexity(n) for n in (16, 32, 64, 128)]
    data["signed_controls"] = [signed_cycle(3, -1, 5), signed_cycle(3, -1, 17),
                                signed_cycle(5, 1, 1)]
    check(data["logarithm"]["pairs"] == 66048, "full logarithm grid")
    actual = data["actual_blocks"]
    check(actual["initial_states"] == 4096 and actual["checked_resets"] == 4027
          and actual["length_cap_hit"] == 0 and max(actual["max_by_width"]) == 10,
          "actual-reset grid and termination coverage")
    check(len(fixtures) == 20 and len(data["binary_packets"]) == 16, "fixture coverage")
    check(data["generic_mismatch"]["compatible"] == [False], "generic chain is not actual")
    check([x["complexity"] for x in data["ramp_complexity"]] == [70,270,1054,4158],
          "full infinite-word finite-length complexities")
    check([x["two_zero_subfamily"] for x in data["ramp_complexity"]] == [42,170,682,2730],
          "two-zero subfamily sizes")
    (ROOT / "probes.json").write_text(json.dumps(data, indent=2)+"\n")
    for key in ("transport", "logarithm", "generic_mismatch", "real_carry"):
        print(key, data[key])
    print("binary packets", [(x["E"], x["sign"], x["width"], round(x["Q_per_width"], 3))
                              for x in data["binary_packets"]])
    actual = data["actual_blocks"]
    print("actual block coverage", {k:v for k,v in actual.items() if k != "max_by_width"})
    print("actual block maxima", [(k, round(v["Q_per_width"], 5), v["bank"], v["depths"])
                                  for k,v in actual["max_by_width"].items()])
    print("actual fixtures", [(x["family"], x["width"], x["bank_bits"], round(x["Q_per_width"], 3))
                              for x in fixtures])
    print("local log obstruction", [(x["d"], x["N"], x["bank_bits"], round(x["local_quality"], 3))
                                    for x in data["local_log_obstruction"]])
    print("ramp complexity", data["ramp_complexity"])
    print("signed controls", data["signed_controls"])
    print("Pade first test", [(r["family"], r["n"], r["V"], r["height_bits"]) for r in data["pade_first_test"]])
    return CHECKER.finish()


if __name__ == "__main__":
    sys.exit(main())
