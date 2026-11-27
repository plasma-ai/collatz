"""Independent finite attacks on the frozen finite-prefix reciprocal argument.

Standard library only; run with python3 -I -S independent_check.py from a
standalone staging directory. No mathematical source file, authored checker, cache, or
repository module is read. All mathematical inputs are specified below.
The report supplies the proof for arbitrary parameters; this is finite evidence.
Failure raises an exception, including with Python optimization enabled.
"""

import sys

if not sys.flags.no_site or not sys.flags.isolated:
    raise RuntimeError("Run this independent checker with both -I and -S")

from pathlib import Path
import sysconfig


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def check_import_isolation():
    """Allow only the standalone checker directory and standard-library paths."""
    own = Path(__file__).resolve().parent
    roots = {
        Path(sysconfig.get_path("stdlib")).resolve(),
        Path(sysconfig.get_path("platstdlib")).resolve(),
    }
    zip_name = f"python{sys.version_info.major}{sys.version_info.minor}.zip"
    zips = {root.parent / zip_name for root in roots}
    for entry in sys.path:
        require(bool(entry), "Empty sys.path entry permits checkout imports")
        path = Path(entry).resolve()
        require(
            "site-packages" not in path.parts and "dist-packages" not in path.parts,
            "Third-party import path is forbidden",
        )
        permitted = path == own or path in zips or any(
            path == root or root in path.parents for root in roots
        )
        require(permitted, f"Non-stdlib, non-checker sys.path entry: {path}")


check_import_isolation()

from collections import Counter
from fractions import Fraction
from math import comb
from time import perf_counter
import json


STATS = Counter()
TAILS = {}
WORD_MAX = 16
SMALL_START_MAX = 128
SMALL_PREFIX_MAX = 48
STRESS_STATE_CAP = 256


def advance(x, multiplier=3, constant=1):
    if x % 2 == 0:
        return x // 2
    numerator = multiplier * x + constant
    require(numerator % 2 == 0, "Odd branch lost integrality")
    return numerator // 2


def evaluate(x, length, multiplier=3, constant=1):
    word = 0
    for j in range(length):
        word |= (x % 2) << j
        x = advance(x, multiplier, constant)
    return word, x


def affine_word(word, length, multiplier=3, constant=1):
    """Build the numerator from a prescribed word, before choosing a start."""
    p, b = 1, 0
    for j in range(length):
        if (word >> j) & 1:
            p *= multiplier
            b = multiplier * b + constant * (1 << j)
    return p, b


def exceptional_count(k):
    if k not in TAILS:
        TAILS[k] = sum(comb(k, a) for a in range(3 * k // 5 + 1, k + 1))
    return TAILS[k]


def word_attacks(multiplier, constant, maximum):
    total = 0
    for k in range(maximum + 1):
        modulus = 1 << k
        residues = set()
        histogram = Counter()
        for word in range(modulus):
            p, b = affine_word(word, k, multiplier, constant)
            residue = (-b * pow(p, -1, modulus)) % modulus
            require(residue not in residues, "Two words chose the same residue")
            residues.add(residue)
            n = residue if residue else modulus
            observed, endpoint = evaluate(n, k, multiplier, constant)
            lifted_word, lifted_endpoint = evaluate(n + modulus, k, multiplier, constant)
            require(observed == word == lifted_word, "Parity word failed realization")
            require(modulus * endpoint == p * n + b, "Affine numerator mismatch")
            require(lifted_endpoint - endpoint == p, "Residue lift endpoint mismatch")
            require((lifted_endpoint - endpoint) % 2 == 1, "Next parity did not flip")
            require(endpoint > 0, "Positive comparison orbit left the positive integers")
            a = word.bit_count()
            histogram[a] += 1
            if multiplier == 3 and constant == 1:
                require(
                    endpoint * (1 << a) <= (3**a - 1) * (1 << a) + 3**a,
                    "Injection-sum compression failed",
                )
                require(endpoint < 2 * 3**a, "Coarse compression failed")
            elif multiplier == 3 and constant == -1:
                require(endpoint <= 3**a, "Signed-map compression failed")
            total += 1
        require(residues == set(range(modulus)), "Residue census is incomplete")
        require(
            all(histogram[a] == comb(k, a) for a in range(k + 1)),
            "Parity histogram is not binomial",
        )
        require(
            sum(count for a, count in histogram.items() if 5 * a > 3 * k)
            == exceptional_count(k),
            "Strict exceptional threshold was rounded incorrectly",
        )
    STATS[f"word_realizations_{multiplier}_{constant}"] = total


def constant_attacks():
    require(5**40 < 2**55 * 3**24, "Exceptional-growth certificate failed")
    require(3**24 < 2**39, "Ordinary-growth certificate failed")
    require(3**40 < 2**79, "Terminal induction ratio failed")
    for k in range(1, 257):
        e = exceptional_count(k)
        require(
            e**40 * 2 ** (16 * k) * 3 ** (24 * k) <= 5 ** (40 * k),
            "Generating-function estimate failed",
        )
        require(e**40 < 2 ** (39 * k), "Exceptional count exceeds dyadic bound")
        require(k**40 <= 2 ** (39 * k), "Terminal correction exceeds dyadic bound")
    # q = 2^(-1/40): construct a rigorous dyadic bracket, with no logarithms.
    lo, hi = Fraction(0), Fraction(1)
    for _ in range(64):
        mid = (lo + hi) / 2
        if 2 * mid.numerator**40 <= mid.denominator**40:
            lo = mid
        else:
            hi = mid
    require(2 * lo.numerator**40 < lo.denominator**40, "Bad lower root bracket")
    require(2 * hi.numerator**40 > hi.denominator**40, "Bad upper root bracket")
    k_lower = 8 / (1 - lo)
    k_upper = 8 / (1 - hi)
    STATS["binomial_parameter_values"] = 256
    return k_lower, k_upper


def orbit_until_repeat(start, cap, multiplier=3, constant=1):
    xs, seen = [], set()
    x = start
    for _ in range(cap):
        if x in seen:
            break
        require(x > 0, "Sample left positive integers")
        seen.add(x)
        xs.append(x)
        x = advance(x, multiplier, constant)
    return xs


def segment_attack(xs, k_lower):
    require(bool(xs), "Empty segment is not a stated prefix")
    require(all(type(x) is int and x >= 1 for x in xs), "Nonpositive/noninteger state")
    require(len(set(xs)) == len(xs), "Repeated state admitted")
    require(all(advance(x) == y for x, y in zip(xs, xs[1:])), "Not one shortcut orbit")
    length = len(xs) - 1
    odd_prefix = [0]
    for x in xs:
        odd_prefix.append(odd_prefix[-1] + x % 2)
    ks = set(range(max(xs).bit_length() + 2))
    ks.update({max(0, length - 1), length, length + 1, length + 2})
    for k in sorted(ks):
        count = sum(x <= (1 << k) for x in xs)
        require(count**40 <= 4**40 * 2 ** (39 * k), "Dyadic census failed")
        if k == 0:
            require(count <= 1, "Distinct positive prefix visits 1 twice")
        elif k > length:
            require(count <= len(xs) <= k, "k > L terminal case failed")
        else:
            ordinary_endpoints, exceptional_starts = [], []
            for i in range(length - k + 1):
                if xs[i] <= (1 << k):
                    a = odd_prefix[i + k] - odd_prefix[i]
                    if 5 * a <= 3 * k:
                        endpoint = xs[i + k]
                        require(endpoint < 2 * 3 ** (3 * k // 5), "Interior compression failed")
                        ordinary_endpoints.append(endpoint)
                    else:
                        exceptional_starts.append(xs[i])
            terminal = sum(x <= (1 << k) for x in xs[length - k + 1 :])
            require(terminal <= k, "Too many terminal indices")
            require(len(set(ordinary_endpoints)) == len(ordinary_endpoints), "Endpoint collision")
            require(len(ordinary_endpoints) <= 2 * 3 ** (3 * k // 5) - 1, "Integer packing failed")
            require(len(exceptional_starts) <= exceptional_count(k), "Exceptional packing failed")
            require(count == len(ordinary_endpoints) + len(exceptional_starts) + terminal, "Partition failed")
            require(count <= k + 2 * 3 ** (3 * k // 5) + exceptional_count(k), "Finite census failed")
        STATS["segment_k_pairs"] += 1

    reciprocal = sum((Fraction(1, x) for x in xs), Fraction(0))
    minimum = min(xs)
    ratio = reciprocal / k_lower
    require(ratio.numerator**40 * minimum <= ratio.denominator**40, "Reciprocal bound failed")
    # M = min(xs) is the strongest admissible M; all smaller real M follow.
    shells = {}
    for x in xs:
        j = x.bit_length() - 1
        shells.setdefault(j, []).append(x)
    for j, shell in shells.items():
        shell_sum = sum((Fraction(1, x) for x in shell), Fraction(0))
        require(shell_sum <= Fraction(len(shell), 1 << j), "Shell denominator estimate failed")
        require(
            shell_sum.numerator**40 * 2**j <= 4**40 * 2**39 * shell_sum.denominator**40,
            "Shell coefficient or exponent failed",
        )

    product = Fraction(1)
    upper_log = Fraction(0)
    for x in xs[:-1]:
        if x % 2:
            u = Fraction(1, 3 * x)
            product *= 1 + u
            # For 0 <= u <= 1/3 the alternating cubic is an upper bound for ln(1+u).
            upper_log += u - u**2 / 2 + u**3 / 3
    a = odd_prefix[length]
    require(product == Fraction((1 << length) * xs[-1], 3**a * xs[0]), "Finite carry product failed")
    require(0 <= upper_log <= reciprocal / 3, "Natural-log carry majorant failed")
    STATS["segments"] += 1
    STATS["shells"] += len(shells)
    STATS["max_segment_states"] = max(STATS["max_segment_states"], len(xs))
    STATS["max_state_bits"] = max(STATS["max_state_bits"], max(xs).bit_length())


def shell_boundary_attacks():
    for j in (0, 1, 2, 20, 80, 160):
        lower, upper = Fraction(1 << j), Fraction(1 << (j + 1))
        for m in (lower, (lower + upper) / 2, upper - Fraction(1, 8), upper):
            actual_j = j + (m == upper)
            require(2**actual_j <= m < 2 ** (actual_j + 1), "Shell start index failed")
            require(m <= 2 ** (actual_j + 1), "Rounding factor exceeds 2^(1/40)")
            STATS["real_M_boundaries"] += 1
    # The symbolic exponents in 4*2^(39/40)*2^(1/40) add exactly to 1.
    require(Fraction(39, 40) + Fraction(1, 40) == 1, "Shell constants lost a factor")


def controls(k_upper):
    # Beyond the allowed endpoint, injectivity can fail even for a valid prefix.
    terminal_witness = [4, 2, 1]
    endpoints = [evaluate(x, 2)[1] for x in terminal_witness]
    require(endpoints == [1, 2, 1], "Terminal collision witness changed")
    require(len(set(endpoints)) < len(endpoints), "Future collision control missed")
    repeated = [1, 2] * 1000
    require(all(advance(x) == y for x, y in zip(repeated, repeated[1:])), "Native control is not an orbit")
    require(sum(x <= 1 for x in repeated) > 4, "Repeated-cycle census did not fail")
    require(sum((Fraction(1, x) for x in repeated), Fraction(0)) > k_upper, "Repeated-cycle reciprocal did not fail")
    cycles = ((3, -1, [1]), (3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2]))
    for multiplier, constant, cycle in cycles:
        require(all(advance(x, multiplier, constant) == cycle[(i + 1) % len(cycle)] for i, x in enumerate(cycle)), "Comparison cycle failed")
    # A quinary threshold p > 1/2 cannot also have 5^p < 2, since 5 > 2^2.
    require(5 > 2**2, "Quinary threshold obstruction failed")
    require(evaluate(1, 1)[1] == evaluate(4, 1)[1] == 2, "Global noninjectivity control failed")
    STATS["native_terminal_collision_witnesses"] = 1
    STATS["comparison_cycles"] = len(cycles)


def main():
    started = perf_counter()
    print("Checking exact constants and algebraic root brackets", flush=True)
    k_lower, k_upper = constant_attacks()
    print("Checking all native parity words through length 16 by modular inversion", flush=True)
    word_attacks(3, 1, WORD_MAX)
    word_attacks(3, -1, 10)
    word_attacks(5, 1, 10)
    print("Checking all initial truncations through 48 states from starts 1..128", flush=True)
    for start in range(1, SMALL_START_MAX + 1):
        xs = orbit_until_repeat(start, SMALL_PREFIX_MAX)
        for end in range(1, len(xs) + 1):
            segment_attack(xs[:end], k_lower)
    print("Checking power-of-two neighbors, long odd runs, and terminal controls", flush=True)
    starts = {27, 703}
    for exponent in (1, 2, 8, 20, 64, 128):
        starts.update({2**exponent - 1, 2**exponent, 2**exponent + 1})
    STATS["stress_starts"] = len(starts)
    for start in sorted(starts):
        xs = orbit_until_repeat(start, STRESS_STATE_CAP)
        ends = {n for n in (1, 2, 3, 4, 7, 16, 32, 64, 128, 256, len(xs)) if n <= len(xs)}
        for end in sorted(ends):
            segment_attack(xs[:end], k_lower)
        if len(xs) > 2:
            segment_attack(xs[len(xs) // 2 :], k_lower)
    shell_boundary_attacks()
    controls(k_upper)
    check_import_isolation()
    print(json.dumps({"result": "all finite attacks passed", "coverage": dict(sorted(STATS.items())), "seconds": round(perf_counter() - started, 3)}, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
