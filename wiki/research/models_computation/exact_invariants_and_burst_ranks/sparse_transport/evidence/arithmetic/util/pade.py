"""Direct Padé construction for the increasing-run A-return code.

All arithmetic is exact. The infinite irrationality argument is written in
the owning claim proof; finite partial sums here check its coefficient and valuation algebra.
"""

from fractions import Fraction as F
import sys

sys.set_int_max_str_digits(0)
import mixed as m

Q = F(2**30, 3**19)
T = F(8, 9)*Q*Q


def val2(x):
    m.require(x != 0, "nonzero rational valuation")
    return m.vp(x.numerator, 2)-m.vp(x.denominator, 2)


def pade(n):
    # e_j are the elementary symmetric functions of q^n,...,q^(2n-1).
    elementary = [F(1)]+[F(0)]*n
    for i in range(n, 2*n):
        for j in range(n, 0, -1):
            elementary[j] += Q**i*elementary[j-1]
    den = [(-1)**j*elementary[j]*Q**(-j*(j+1)//2) for j in range(n+1)]
    coeff = []
    for k in range(2*n+9):
        c = sum((den[j]*Q**((k-j)*(k-j-1)//2)
                 for j in range(min(k, n)+1)), F(0))
        if k >= n:
            formula = Q**(k*(k-1)//2)
            for i in range(n, 2*n):
                formula *= 1-Q**(i-k)
            m.require(c == formula, "exact Padé product coefficient")
        if n <= k < 2*n:
            m.require(c == 0, "Padé cancellation window")
        coeff.append(c)
    qval = sum((a*T**j for j, a in enumerate(den)), F(0))
    pval = sum((coeff[k]*T**k for k in range(n)), F(0))
    common = 3**(19*n*n+21*n)
    m.require((common*qval).denominator == 1 and (common*pval).denominator == 1,
              "claimed odd common denominator")
    m.require(val2(qval) == 0, "Padé denominator is a 2-adic unit")
    leading = coeff[2*n]*T**(2*n)
    expected = 45*n*n+81*n
    m.require(val2(leading) == expected, "first nonzero error valuation")
    previous = expected
    for k in range(2*n+1, 2*n+9):
        current = val2(coeff[k]*T**k)
        m.require(current-previous == 30*(k-1-n)+63,
                  "strictly increasing tail valuations")
        previous = current
    partial_error = sum((coeff[k]*T**k for k in range(2*n, 2*n+9)), F(0))
    m.require(val2(partial_error) == expected, "no cancellation of first error")
    m.require(abs(qval) <= 2**n and abs(pval) <= F(2**n, 1-T),
              "archimedean bounds for the integer linear form")
    return {"degree": n, "common_3_exponent": 19*n*n+21*n,
            "error_v2": expected,
            "coarse_archimedean_bit_exponent": 31*n*n+35*n,
            "quadratic_margin_bits": expected-(31*n*n+35*n)}


def source_series_test(blocks):
    code = []
    for k in range(1, blocks+1):
        code += [9]*k+[10]
    # Append the next section reserve, to retain the last actual endpoint.
    rs = [9]+code+[9]
    src = m.make_source(rs, ["A"]*(len(rs)-1))
    zs = [8**r*(t//3) for r, t in zip(rs[1:], src["ts"][1:])]
    z0, zend = zs[0], zs[-1]
    m.require(m.iterate(src["n"], 81) == 16*src["v"]-1, "quadratic-series original clock")
    m.require(m.iterate(src["m"], 78) == 24*src["u"]+1, "quadratic-series companion clock")
    inv, partial = F(1), F(0)
    for r in code:
        inv *= F(2**(3*r+3), 3**(2*r+1))
        partial += inv
    ulast = F(8, 9)**blocks*Q**(blocks*(blocks+3)//2)
    theta = sum((F(8, 9)**k*Q**(k*(k+3)//2) for k in range(1, blocks+1)), F(0))
    m.require(inv == ulast, "quadratic inverse multiplier")
    m.require(partial == (Q-theta/8-Q*ulast)/(1-Q), "finite grouped series identity")
    m.require(theta == 64*(1-Q)*z0+8*Q-ulast*(64*(1-Q)*zend+8*Q),
              "exact series-to-original boundary identity")
    shifted = sum((Q**(k*(k-1)//2)*T**k for k in range(blocks+1)), F(0))
    m.require(theta+1 == shifted, "Tschakaloff parameter identity")
    precision = 15*blocks*blocks+48*blocks+6
    m.require(val2(theta-(64*(1-Q)*z0+8*Q)) >= precision,
              "uniform source-to-series precision")
    index = 1
    while 2**(14*index*index+46*index) <= 2**40*src["R"]:
        index += 1
    m.require(2**(14*index*index+46*index) > 2**37*(z0+1),
              "original-height budget dominates the section height")
    m.require(blocks < 2*index, "effective original-source template cutoff")
    return {"blocks": blocks, "return_length": len(code), "original_bits": src["n"].bit_length(),
            "inverse_multiplier_v2": val2(ulast),
            "theta_minus_rational_v2": val2(theta-(64*(1-Q)*z0+8*Q)),
            "Pade_index_for_original_height": index,
            "forbidden_completed_block_count": 2*index,
            "stopped_Q_length_upper_bound": 22*index*index+33*index+10}


def run():
    m.require(0 < Q < 1 and 0 < T < 1, "both real series converge")
    m.require(val2(Q) == 30 and val2(T) == 63, "both 2-adic series converge")
    m.require(3**19 < 2**31 and 3**21 < 2**34, "exact height-cost comparisons")
    m.require(T < F(4, 5), "uniform real prefactor for the effective cutoff")
    result = {"standing": "author exact checks for a direct irrationality proof; no general code theorem",
              "pade": [pade(n) for n in range(1, 13)],
              "original_series": [source_series_test(k) for k in (1, 2, 4, 8, 16)],
              "checks": m.CHECKS}
    code = []
    for k in range(1, 5):
        code += [9]*k+[10]
    rs = [9]+code+[32]
    witness = m.replay(rs, ["A"]*(len(rs)-1))
    src = m.make_source(rs, ["A"]*(len(rs)-1))
    zexit = 8**32*(src["ts"][-1]//3)
    m.require(27*zexit-4 > src["R"], "template mismatch does not pay the original")
    m.require(witness["min_rank_ratio"] == "1", "full retained mismatch itinerary is unpaid")
    result["unpaid_template_exit"] = {
        "completed_blocks": 4, "next_expected_reserve": 9, "actual_next_reserve": 32,
        "original": str(src["n"]), "R": str(src["R"]), "companion": str(src["m"]),
        "exit_rank": str(27*zexit-4), "source_bits": src["n"].bit_length(),
        "full_Q_states_replayed": witness["states"],
    }
    result["checks"] = m.CHECKS
    return result
