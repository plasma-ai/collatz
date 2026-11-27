"""Exact first tests for a common-multiplier repair of the A/B price.

Only finite words and specified real intervals are checked.  No finite
enumeration here asserts the existence or absence of an infinite integer path.
"""

from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


P, Q = 27, 16
LEFT, RIGHT = F(2, 11), F(3, 11)
LABEL = {2: "AB", 3: "BA"}


def affine(carries):
    p, q, c = 1, 1, 0
    for d in carries:
        p, q, c = P * p, Q * q, P * c + d * q
    return p, q, c


def pair_step(t, carry):
    start = t
    native = 4 * t - 1
    lp, lq = 1, 1
    for letter in LABEL[carry]:
        if letter == "A":
            require(t % 2 == 0, "A admission")
            t = 3 * t // 2
            word = "1"
        else:
            require(t % 8 == 7, "B admission")
            t = (9 * t + 1) // 8
            word = "110"
        for bit in word:
            require(native % 2 == int(bit), "native parity")
            if bit == "1":
                native = (3 * native + 1) // 2
                lp *= 3
            else:
                native //= 2
            lq *= 2
            require(lp > lq, "native live prefix")
        require(native == 4 * t - 1, "native endpoint")
    require(Q * t == P * start + carry, "pair affine map")
    require(t == (P * start + Q - 1) // Q, "ceiling map")
    return t


# The two inverse real branches cover the whole interval, with overlap.
inverse_intervals = [((Q * LEFT + c) / P, (Q * RIGHT + c) / P)
                     for c in (2, 3)]
require(inverse_intervals[0][0] == LEFT, "left invariant endpoint")
require(inverse_intervals[1][1] == RIGHT, "right invariant endpoint")
require(inverse_intervals[1][0] < inverse_intervals[0][1], "real overlap")

# In the interval alone the integer carry may be 1, 2, 3, or 4.
carry_lower, carry_upper = P * LEFT - Q * RIGHT, P * RIGHT - Q * LEFT
require((carry_lower, carry_upper) == (F(6, 11), F(49, 11)), "carry range")
band_examples = []
for t, delta in ((13, F(3, 16)), (4, F(4, 15))):
    xi = t + delta
    after = F(P, Q) * xi
    endpoint = after.numerator // after.denominator
    next_delta = after - endpoint
    carry = Q * endpoint - P * t
    require(LEFT <= delta <= RIGHT and LEFT <= next_delta <= RIGHT,
            "one-step band example")
    require(carry in (1, 4), "extra one-step carry")
    require(t % Q not in (7, 10), "outside native pair admission")
    band_examples.append({"source": t, "delta": str(delta),
                          "endpoint": endpoint, "next_delta": str(next_delta),
                          "carry": carry})

words = floor_checks = 0
first_abelian_toll_failure = None
smallest_sources = []
for n in range(1, 12):
    least = None
    for carries in product((2, 3), repeat=n):
        p, q, c = affine(carries)
        require(p == P**n and q == Q**n, "common multiplier")
        residue = (-c * pow(p, -1, q)) % q
        source = residue if residue else q
        endpoint = (p * source + c) // q
        require(p * source + c == q * endpoint, "whole-word integrality")
        require(LEFT * (p - q) <= c <= RIGHT * (p - q), "total carry bounds")
        native = [source]
        for d in carries:
            native.append(pair_step(native[-1], d))
        require(native[-1] == endpoint, "literal pair endpoint")
        # Choose an arbitrary terminal real tail in the invariant band.
        # Back substitution proves all finite intermediate floors exactly.
        for terminal_delta in (LEFT, F(5, 22), RIGHT):
            xi = F(q, p) * (endpoint + terminal_delta)
            lifted = xi
            for t in native:
                delta = lifted - t
                require(LEFT <= delta <= RIGHT, "every finite real tail in band")
                require(lifted.numerator // lifted.denominator == t, "exact floor")
                lifted *= F(P, Q)
                floor_checks += 1
        # This is the repeated-word toll with equality of maps incorrectly
        # replaced by equality of letter counts.  A witness refutes only
        # this direct extension, not any unspecified constant or rank price.
        if first_abelian_toll_failure is None and (source + 1) * (P - Q) < q:
            first_abelian_toll_failure = {
                "pair_labels": [LABEL[d] for d in carries],
                "carries": list(carries), "pair_count": n,
                "source": source, "endpoint": endpoint, "states": native,
                "total_P": p, "total_Q": q, "total_C": c,
                "claimed_bound": str(F(q, P - Q)),
                "actual_source_plus_one": source + 1,
                "native_original": 4 * source - 1,
                "native_endpoint": 4 * endpoint - 1}
        item = (source, list(carries), endpoint)
        if least is None or item < least:
            least = item
        words += 1
    smallest_sources.append({"pairs": n, "source": least[0],
                             "carries": least[1], "endpoint": least[2]})

require(first_abelian_toll_failure is not None, "test must retain a failure")
require(LEFT * (P - Q) == 2 and RIGHT * (P - Q) == 3, "constant-carry centers")
require(RIGHT - LEFT > F(1, P), "spread threshold is insufficient")
require(RIGHT - LEFT > F(1, Q), "full decoupling width fails")
require(Q * (RIGHT - LEFT) - 1 <= (P - Q) * LEFT <= Q - P * (RIGHT - LEFT),
        "partial-decoupling hypotheses")

out = {"pair_maps": {"AB": {"P": P, "Q": Q, "C": 2, "residue": 10},
                     "BA": {"P": P, "Q": Q, "C": 3, "residue": 7}},
       "tail_interval": [str(LEFT), str(RIGHT)],
       "inverse_tail_intervals": [[str(x) for x in pair] for pair in inverse_intervals],
       "one_step_interval_extra_carries": band_examples,
       "words_checked": words, "floor_checks": floor_checks,
       "maximum_pair_count": 11,
       "false_abelian_repetition_toll": first_abelian_toll_failure,
       "least_sources_finite_only": smallest_sources}
(Path(__file__).resolve().parents[1] / "output" / "pairs.json").write_text(json.dumps(out, indent=2) + "\n")
