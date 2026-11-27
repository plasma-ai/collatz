"""Extract the full endpoint bank through one exactly paid rational center.

The remaining pair is (3^D, b*2^K-3^D), so the test does not mistake
successful bank extraction for an actual-word remainder estimate.
"""
import json
import math
from fractions import Fraction

from mixed_centers import height, primitive
from checks import require
from chain import lg, out, v2, v3
from positive_compression import actual, fixture


def test(name, ch):
    D, K = ch["D"], ch["K"]
    M, m = ch["banks"][0], ch["banks"][-1]
    quotient = Fraction(3 ** D, 1 << K)
    floor = quotient.numerator // quotient.denominator
    candidates = {max(1, floor + offset) for offset in [-2, -1, 0, 1, 2, 3]}
    best = None
    for b in candidates:
        q0 = Fraction(m, b) - M
        row = primitive(ch, q0, Fraction(0))
        require(row is not None, "an odd power of three is never an integer multiple of 2^K")
        e = (b << K) - 3 ** D
        g0 = math.gcd(3 ** D, e)
        P, Q = 3 ** D // g0, e // g0
        L = q0.denominator
        source = L * (M + q0)
        require(source.denominator == 1, "source clearing is exact")
        A, Z = 3 ** D * source.numerator, (L * m) << K
        g = math.gcd(A, Z - A)
        require((A // g, (Z - A) // g) == (P, Q), "the whole joining-bank factor really cancels")
        require(out(P) == 1 and row["ratio"] == Fraction(1 << v2(P + Q), out(Q)),
                "the remaining output cost is the power remainder, not a missing bank")
        if quotient >= 1 and abs(Fraction(b) - quotient) <= 1:
            require(height(q0) <= 2 * m, "nearest multiplier center pays at most the joining-bank height plus one")
        row["b"] = b
        row["primitive_height"] = lg(max(abs(P), abs(Q)))
        if best is None or row["ratio"] > best["ratio"]:
            best = row
    ratio = best.pop("ratio")
    phi = lg(ratio.numerator) - lg(ratio.denominator)
    # Omit long exact centers from the diagnostic; inputs and their formulas
    # regenerate them, and the asserted identities used the full integers.
    best.pop("q0")
    best.pop("qk")
    best["b_bits"] = best.pop("b").bit_length()
    best["phi"] = phi
    best["epsilon_001_margin"] = phi - best["primitive_height"] / 100
    print(json.dumps(dict(test="full_bank_extraction", name=name, clock=K,
                          source_log=lg(M), endpoint_log=lg(m), best=best)), flush=True)


if __name__ == "__main__":
    for k in [8, 16, 32]:
        test("regular_" + str(k), fixture(list(range(5, 6 + k)), [[0]] * k))
        test("pd_burst_" + str(k), fixture([7 + 6 * i for i in range(k + 1)],
             [[0] + [1, 1, 0] * ((7 + 6 * i + 8) // 3) for i in range(k)]))
    test("seed7", actual(7, 1, 12))
    test("seed27", actual(27, 1, 12))
    test("positive_1_cycle_128", fixture([1] * 129, [[0]] * 128, 1))
