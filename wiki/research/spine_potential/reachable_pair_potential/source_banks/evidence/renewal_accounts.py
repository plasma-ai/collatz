"""Exact tests of retained growing-run credit and its nonlinear repairs.

All branch coefficients use the original squared clocks. Finite subsets
give lower witnesses for the infinite positive operators; no truncated
operator is mistaken for the full operator.
"""

from fractions import Fraction as F
from functools import cache
from pathlib import Path
from collections import defaultdict
import json


def require(test, message):
    if not test:
        raise AssertionError(message)


def v2(n):
    require(n != 0, "finite valuation")
    n = abs(n)
    return (n & -n).bit_length()-1


def v3(n):
    require(n > 0, "positive ternary fuel")
    r = 0
    while n % 3 == 0:
        n //= 3
        r += 1
    return r


def follow(y, word, mult=3, sign=1):
    x, p, b, q = y, 1, 0, 1
    xs = [x]
    for a in word:
        z = mult*x+sign
        require(z > 0 and v2(z) == a, "whole actual valuation guard")
        x = z >> a
        p, b, q = mult*p, mult*b+sign*q, q*2**a
        require(q*x == p*y+b, "both affine coordinates")
        xs.append(x)
    return {"source": y, "word": word, "states": xs, "p": p,
            "b": b, "q": q, "clock": F(p, q)}


def A_bank(x):
    return sum((F(9, 4)**j for j in range(v3(x+1)+1)), F(0))


@cache
def growing_bank(x):
    """All words in the forward prefix code { (1), (2,1) }.

    Every inverse predecessor is a smaller positive odd integer, so this
    is the exact finite recursive value, with no history cutoff.
    """
    require(x >= 1 and x % 2 == 1, "positive odd bank input")
    result = F(1)
    if x % 3 == 2:
        z = (2*x-1)//3
        require(1 <= z < x and z % 2 == 1, "A positive smaller source")
        require(follow(z, (1,))["states"][-1] == x, "A branch guard")
        result += F(9, 4)*growing_bank(z)
    if x % 9 == 2:
        z = (8*x-7)//9
        require(1 <= z < x and z % 2 == 1, "U positive smaller source")
        require(follow(z, (2, 1))["states"][-1] == x, "U branch guard")
        result += F(81, 64)*growing_bank(z)
    return result


def pure_run_and_mixture():
    require(A_bank(17) == F(133, 16), "entire growing A-run bank")
    first = F(9, 16)*A_bank(17)
    require(first == F(1197, 256) and first > 1, "B_2 reset defeats A bank at 13")
    lower_rows = []
    t = F(81, 64)
    for r in (1, 2, 3, 5, 8, 12):
        endpoint = 2*9**r-5
        paths = []
        for j in range(1, r+1):
            y = 2**(3*j+1)*9**(r-j)-5
            row = follow(y, (1, 2)*j)
            require(row["states"][-1] == endpoint and row["clock"]**2 == t**j,
                    "actual positive path in the mixture defect")
            require(y < endpoint, "nonincreasing rewards retain the same lower witness")
            paths.append({"source": y, "B_events": j, "clock_squared": str(t**j),
                          "source_weight": str(F(1, y*y)),
                          "full_odd_conductor": 2*row["q"],
                          "endpoint": endpoint})
        debts = []
        for decay in (F(1, 4), F(1, 2)):
            lower = sum(((1-decay)*decay**m*t**(m+1) for m in range(r)), F(0))
            if r >= 2:
                require(lower > 1, "integrable positive mixture still fails")
            debts.append({"decay": str(decay), "defect_debt_lower": str(lower),
                          "fails_birth_one": lower > 1})
        lower_rows.append({"r": r, "endpoint": endpoint, "paths": paths,
                           "geometric_mixtures": debts})
    return {"A_bank_failure": {"endpoint": 13, "B2_source": 17,
                                "complete_A_bank": str(A_bank(17)),
                                "debt_lower": str(first)},
            "mixture_failures": lower_rows}


def finite_B_horizons():
    rows = []
    for y in (1, 3, 27, 703, 2**20-1, 2**40-1):
        x, total, events = y, 0, 0
        checkpoints = []
        while events < 16:
            a = v2(3*x+1)
            x = (3*x+1) >> a
            total += 1
            if a >= 2:
                events += 1
                # A deliberately coarser integer check of the analytic
                # alpha=log_2(3) bound in the report.
                coarse = (2**events-1)*y.bit_length()
                require(total <= coarse, "all A-runs before a fixed B count are paid")
                if events in (1, 2, 4, 8, 16):
                    checkpoints.append({"B_events": events, "odd_time": total,
                                        "coarse_time_bound": coarse, "endpoint": x})
            require(total <= 10000, "finite chosen-fixture cap")
        rows.append({"source": y, "checkpoints": checkpoints})
    return rows


def parse_blocks(word):
    i, blocks = 0, []
    while i < len(word):
        a = word[i]
        if a == 1:
            blocks.append(("A", (a,)))
            i += 1
        elif a >= 3:
            blocks.append(("D", (a,)))
            i += 1
        else:
            require(i+1 < len(word), "complete two-step parse")
            b = word[i+1]
            blocks.append(("U" if b == 1 else "D", (a, b)))
            i += 2
    return blocks


def two_generator_bank():
    # An exact complete recursive bank at a modest endpoint, not a census.
    g = growing_bank(161)
    witness = follow(27, (1, 2, 1, 1, 1, 1, 2, 2))
    require(witness["states"][-1] == 91, "27 first descending block endpoint")
    require(parse_blocks(witness["word"])[-1] == ("D", (2, 2)), "first descent type")
    require(sum(kind == "D" for kind, _ in parse_blocks(witness["word"])) == 1,
            "complete growing history precedes first D")
    subset = F(9, 16)**2*g
    require(subset > witness["clock"]**2 > 1, "complete H-bank reset fails")
    rows = []
    for h in (3, 11, 19, 35, 67):
        y = (2**(h+2)-5)//3
        require(3*y == 2**(h+2)-5, "integral first-D family")
        word = (2,)+(1,)*(h-1)+(2, 3)
        row = follow(y, word)
        end = (3**(h+1)-1)//16
        require(row["states"][-1] == end, "first-D family endpoint")
        require(row["clock"] == F(3**(h+2), 2**(h+6)), "first-D family clock")
        blocks = parse_blocks(word)
        require(blocks[-1] == ("D", (2, 3)) and
                sum(kind == "D" for kind, _ in blocks) == 1,
                "arbitrarily many A/U steps, exactly one full D")
        if h >= 11:
            require(end > y and row["clock"] > 1, "unbounded renewed liability")
        rows.append({"h": h, "source": y, "source_weight": str(F(1, y*y)),
                     "endpoint": end, "clock": str(row["clock"]),
                     "debt_lower": str(row["clock"]**2),
                     "full_odd_conductor": 2*row["q"]})
    return {"exact_small_bank": {"endpoint": 161, "Gamma_H": str(g),
                                  "D_endpoint": 91, "D22_debt_lower": str(subset),
                                  "source_27_clock_squared": str(witness["clock"]**2)},
            "unbounded_first_D_family": rows}


def repeated_completed_episodes():
    rows = []
    for r in (1, 2, 4, 8, 12, 20):
        p, q = 81**r, 64**r
        b = 65*(p-q)//17
        require(17*b == 65*(p-q), "affine repeated-word carry")
        modulus = 2*q
        y = ((q-b)*pow(p, -1, modulus)) % modulus
        require(0 < y < modulus and y % 2 == 1, "complete singleton source guard")
        word = (1, 1, 1, 3)*r
        row = follow(y, word)
        require((row["p"], row["b"], row["q"]) == (p, b, q), "literal whole affine word")
        endpoints = row["states"][::4]
        require(all(endpoints[j+1] > endpoints[j] for j in range(r)),
                "every completed descending episode still ends higher")
        require((17*y+65) % q == 0, "finite actual periodic-word fuel")
        require(sum(kind == "D" for kind, _ in parse_blocks(word)) == r,
                "exact count of completed descending episodes")
        rows.append({"episodes": r, "source": y, "endpoint": endpoints[-1],
                     "clock": str(row["clock"]), "source_weight": str(F(1, y*y)),
                     "full_odd_conductor": modulus,
                     "centered_fuel": v2(17*y+65), "fuel_consumed": 6*r})
    return rows


def source_conditioned_discounts():
    """Two exact witnesses for the whole integrable power family.

    Reward r(y)=y^(-p), waiting scale H(y)=y^s, q=H/(1+H).
    p,s >= 0 and s-p < 1 ensure finite original inverse-square cost.
    The report proves the continuum bounds analytically; these tests
    check their exact integer endpoints and the tagged transfer identity.
    """
    short = follow(255, (1,)*7)
    require(short["states"][-1] == 4373, "small-power witness endpoint")
    c2 = short["clock"]**2
    small_lower = min(c2/F(2)**7, c2*F(255)**6/F(256)**7)
    require(small_lower > 1, "all waiting powers from zero to one fail")

    x, word = 27, []
    for _ in range(26):
        a = v2(3*x+1)
        x = (3*x+1) >> a
        word.append(a)
    high = follow(27, tuple(word))
    require(x == 1079 and x > 27**2, "large-power witness is beyond source squared")
    large_lower = F(3, 784)*high["clock"]**2
    require(large_lower > 1, "all s >= 1, p >= s-1 fail by Bernoulli lower bound")

    # This finite identity includes the exact horizon boundary: compare
    # V_{<=N} to P V_{<=N-1}, never to P V_{<=N}.
    identity_rows = []
    for power in (0, 1, 2, 4):
        N = 26
        bank, transferred, debt, birth = (defaultdict(F) for _ in range(4))
        for y in (1, 3, 7, 27, 255):
            reward, H = F(1, y**power), y**power
            discount = F(H, 1+H)
            x, clock = y, F(1)
            birth[y] += reward
            bank[y] += reward
            for n in range(1, N+1):
                a = v2(3*x+1)
                x = (3*x+1) >> a
                clock *= F(3, 2**a)
                incoming = clock**2*reward*discount**(n-1)
                bank[x] += incoming*discount
                transferred[x] += incoming
                debt[x] += incoming*(1-discount)
        keys = set(bank) | set(transferred) | set(debt) | set(birth)
        require(all(bank[x]-transferred[x] == birth[x]-debt[x] for x in keys),
                "source-tagged finite transfer identity with full boundary")
        identity_rows.append({"power": power, "sources": [1, 3, 7, 27, 255],
                              "odd_horizon": N, "distinct_endpoints": len(keys),
                              "exact_identity": True})
    return {"small_power_witness": {"source": 255, "endpoint": 4373,
                                      "word": short["word"],
                                      "clock": str(short["clock"]),
                                      "uniform_debt_ratio_lower": str(small_lower)},
            "large_power_witness": {"source": 27, "endpoint": 1079,
                                      "word": word, "clock": str(high["clock"]),
                                      "uniform_debt_ratio_lower": str(large_lower)},
            "finite_tagged_identities": identity_rows}


def controls():
    rows = []
    for y, word, mult, sign in ((5, (1, 2), 3, -1), (7, (2, 1), 3, -1),
                                 (1, (1, 4), 5, 1), (1, (2, 2), 3, 1)):
        row = follow(y, word, mult, sign)
        require(row["states"][-1] == y, "ordinary positive control cycle")
        rows.append({"multiplier": mult, "sign": sign, "source": y,
                     "word": word, "clock": str(row["clock"]),
                     "weight_multiplier": str(row["clock"]**2)})
    return {"cycles": rows, "five_squared_diagonal": str(F(1, 4)+F(25, 20))}


def main():
    result = {"run_credit": pure_run_and_mixture(), "finite_B_horizons": finite_B_horizons(),
              "two_generator": two_generator_bank(),
              "completed_episode_repair": repeated_completed_episodes(),
              "source_discount_repair": source_conditioned_discounts(), "controls": controls()}
    out = Path(__file__).resolve().parent/"output"/"renewal_accounts.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"output": str(out), "A_bank": result["run_credit"]["A_bank_failure"],
                      "two_generator": result["two_generator"]["exact_small_bank"],
                      "checks": "all exact tests passed; no asymptotic conclusion"}))


if __name__ == "__main__":
    main()
