"""Exact first test of rational centers obtained from repeated complete blocks.

Each test keeps one finite integer source across its prefixes. It verifies
the joining-bank price, including the zero centers of signed controls.
"""
import json
import math
from fractions import Fraction

from checks import require
from chain import lg, v2
from fractional_carry import toll
from positive_compression import fixture


def check_period(theta, period, repetitions=12):
    if period == 1:
        depths = [theta] * (repetitions + 1)
    else:
        depths = [theta, theta + 1] * repetitions + [theta]
    stretches = [[0]] * (period * repetitions)
    ch = fixture(depths, stretches)
    D = sum(ch["Dl"][:period])
    K = sum(ch["Kl"][:period])
    A = toll(ch, 0, period)
    a, b = 3 ** D, 1 << K
    M = ch["banks"][0]
    require(a > b and A > 0, "positive expanding complete block")
    w0 = (a - b) * M + A
    require(w0 > 0, "positive toll excludes the admissible-zero exception here")
    for r in [1, 2, 4, 8, 12]:
        mr = ch["banks"][period * r]
        wr = (a - b) * mr + A
        require(b ** r * wr == a ** r * w0, "exact homogeneous transport on a repeated complete block")
        require(v2(w0) == r * K + v2(wr), "every repeated clock is paid by the same joining integer")
        require(v2(wr) >= 1 and 1 << (r * K + 1) <= w0,
                "an odd endpoint bank adds its exact parity bit")
    # This is not a zero-cost rational approximation from the original source.
    q = Fraction(A, a - b)
    require(M + q > 0 and q.denominator % 6 in [1, 5], "positive rational periodic center")
    print(json.dumps(dict(test="repeated_complete_block", depth=theta, period=period,
                          block_clock=K, repetitions=repetitions, source_log=lg(M),
                          initial_centered_integer_log=lg(w0),
                          initial_centered_integer_v2=v2(w0),
                          maximum_allowed_repetitions=(v2(w0)-1)//K,
                          center_height=lg(max(abs(q.numerator), q.denominator)))), flush=True)


def signed_controls():
    for label, a, b, A, M in [
        ("positive_1_cycle", 3, 4, 1, 1),
        ("negative_toll_cycle", 9, 8, -1, 1),
        ("multiplier_five_cycle", 25, 32, 7, 1),
    ]:
        require(b*M == a*M + A, "signed complete control row")
        require((a-b)*M + A == 0, "cyclic centered source is a zero, never a nonzero contradiction")
        for r in [1, 2, 8, 64]:
            E = A * sum(a ** (r-1-i) * b ** i for i in range(r))
            require(b ** r * M == a ** r * M + E, "all repeated signed controls remain admissible")
        print(json.dumps(dict(test="periodic_center_zero_control", name=label,
                              bank=M, repetitions=[1, 2, 8, 64])), flush=True)


if __name__ == "__main__":
    for theta in [2, 5, 10]:
        for period in [1, 2]:
            check_period(theta, period)
    signed_controls()
