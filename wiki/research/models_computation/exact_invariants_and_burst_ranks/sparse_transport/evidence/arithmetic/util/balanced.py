"""Exact evidence tests for arbitrary balanced A-return pairs.

Finite tests support only the displayed identities and certificates. They do
not assert a uniform nonvanishing theorem for all infinite binary words.
"""

from fractions import Fraction as F
import itertools
from math import gcd, lcm
import random
import sys

from sympy import Matrix, Poly, Symbol

import mixed as m

sys.set_int_max_str_digits(0)
A, B, D = 3**40, 2**63, 3**19
C = 8*D+2**33
Q = F(B, A)


def polynomial_value(coeffs, x):
    value = F(0)
    for c in reversed(coeffs):
        value = value*x+c
    return value


def source_test(bits, replay=False):
    # epsilon 0 is (10,9), epsilon 1 is (9,10).
    code = [r for bit in bits for r in ((9, 10) if bit else (10, 9))]
    rs = [9]+code+[9]
    src = m.make_source(rs, ["A"]*(len(rs)-1))
    m.require(m.iterate(src["n"], 81) == 16*src["v"]-1, "balanced original literal clock 81")
    m.require(m.iterate(src["m"], 78) == 24*src["u"]+1, "balanced companion literal clock 78")
    initial = 9*8**9*src["t0"]-5
    m.require(m.iterate(src["n"], 86) == initial, "balanced original literal clock 86")
    qq = m.canonical(src["n"])
    for _ in range(23):
        qq = m.qnext(qq)
    m.require(qq == initial, "balanced original Q clock 23")
    zs = [8**r*(t//3) for r, t in zip(rs[1:], src["ts"][1:])]
    ys = []
    for z in zs[::2]:
        y, rem = divmod(z, 2**27)
        m.require(rem == 0, "integral balanced pair section")
        ys.append(y)
    for y, yn, bit in zip(ys, ys[1:], bits):
        m.require(B*yn == A*y+C+D*bit, "both pair orders have the claimed multiplier")
    alpha = F(-A*((A-B)*ys[0]+C), D*(A-B))
    m.require(zs[0]+2 < src["n"]+8, "original-to-section height comparison")
    height = max(abs(alpha.numerator), alpha.denominator)
    m.require(height < 2**102*src["R"], "original controls the rational height")
    rheight = 1
    while src["R"] > 2**(60*rheight-46):
        rheight += 1
    m.require(height < 2**(60*rheight+56), "effective lifetime source-height hypothesis")
    m.require(len(bits) < 2*rheight*rheight+3*rheight+1, "effective balanced lifetime test")
    partial = polynomial_value(bits, Q)
    residual = F(A, D)*Q**len(bits)*(ys[-1]+F(C, A-B))
    m.require(partial-alpha == residual, "complete original finite binary-series identity")
    m.require(alpha < 0, "positive source has negative evaluated binary value")
    m.require(m.vp(residual.numerator, 2) >= 63*len(bits), "source-to-series precision")
    m.require(src["delta"] == 3*2**(146+63*len(bits)), "exact original progression modulus")
    if replay:
        row = m.replay(rs, ["A"]*(len(rs)-1))
        m.require(row["min_rank_ratio"] == "1", "every complete pair path stays unpaid")
    return {"pairs": len(bits), "original_bits": src["n"].bit_length(),
            "first_section_bits": ys[0].bit_length(), "series_precision": 63*len(bits),
            "original": str(src["n"]), "R": str(src["R"]), "companion": str(src["m"]),
            "alpha_numerator": str(alpha.numerator), "alpha_denominator": str(alpha.denominator)}


def integer_basis(matrix):
    rows = []
    for vector in Matrix(matrix).nullspace():
        denominator = lcm(*(int(x.q) for x in vector))
        row = [int(x*denominator) for x in vector]
        divisor = gcd(*row)
        rows.append([x//divisor for x in row])
    # This is a sublattice of the full integral kernel. Every output is checked;
    # no saturation or universal short-vector guarantee is claimed for this code.
    return [[int(x) for x in row] for row in Matrix(rows).lll().tolist()]


def bezout(a, b):
    old_r, remainder, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while remainder:
        quotient = old_r//remainder
        old_r, remainder = remainder, old_r-quotient*remainder
        old_s, s = s, old_s-quotient*s
        old_t, t = t, old_t-quotient*t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def full_integer_basis(matrix):
    width = len(matrix[0])
    rows = [[int(i == j) for i in range(width)] for j in range(width)]
    for equation in matrix:
        products = [sum(a*b for a, b in zip(equation, row)) for row in rows]
        for i in range(1, len(rows)):
            if products[i] == 0:
                continue
            a, b = products[0], products[i]
            g, s, t = bezout(a, b)
            first, other = rows[0], rows[i]
            rows[0] = [s*x+t*y for x, y in zip(first, other)]
            rows[i] = [-(b//g)*x+(a//g)*y for x, y in zip(first, other)]
            products[0], products[i] = g, 0
        if products[0]:
            rows = rows[1:]
        rows = [[int(x) for x in row] for row in Matrix(rows).lll().tolist()]
    m.require(len(rows) == width-Matrix(matrix).rank(), "full kernel dimension")
    for row in rows:
        m.require(all(sum(a*b for a, b in zip(equation, row)) == 0 for equation in matrix),
                  "every constructed full-lattice vector is in the kernel")
    return rows


def form_test(bits, r):
    degree = 2*r
    matrix = [[bits[j-k] for k in range(degree+1)] for j in range(degree+1, 3*r+1)]
    bound = (2*r+1)*(2*r+2)*(4*r+3)
    best = None
    for denominator in integer_basis(matrix):
        coeffs = [sum(denominator[k]*bits[j-k] for k in range(min(j, degree)+1))
                  for j in range(len(bits))]
        numerator = coeffs[:degree+1]
        m.require(all(x == 0 for x in coeffs[degree+1:3*r+1]), "exact short-form contact")
        norm = sum(map(abs, numerator))+sum(map(abs, denominator))
        m.require(any(denominator), "nonzero formal denominator")
        first = next((j for j in range(3*r+1, len(bits)) if coeffs[j]), None)
        if first is None or norm > bound:
            continue
        valuation = m.vp(coeffs[first], 2)
        if valuation >= 63:
            continue
        qval, pval = (polynomial_value(v, Q) for v in (denominator, numerator))
        m.require(qval != 0, "sampled primitive evaluation denominator is nonzero")
        prefix_remainder = qval*polynomial_value(bits, Q)-pval
        m.require(m.vp(prefix_remainder.numerator, 2) == 63*first+valuation,
                  "leading valuation is exact without knowledge of future bits")
        margin = 63*first+valuation-64*degree-(norm.bit_length())
        row = {"r": r, "degree": degree, "order": first,
               "coefficient_v2": valuation, "norm": norm, "norm_bound": bound,
               "conservative_margin_bits": margin}
        if best is None or row["conservative_margin_bits"] > best["conservative_margin_bits"]:
            best = row
            chosen = (denominator, numerator)
    if best is not None:
        original = source_test(bits[:best["order"]+1])
        alpha = F(int(original["alpha_numerator"]), int(original["alpha_denominator"]))
        qval, pval = (polynomial_value(v, Q) for v in chosen)
        integer_form = A**degree*(alpha.numerator*qval-alpha.denominator*pval)
        m.require(integer_form.denominator == 1 and integer_form != 0,
                  "nonzero integer form on the complete original construction")
        m.require(m.vp(integer_form.numerator, 2) == 63*best["order"]+best["coefficient_v2"],
                  "exact original-source nonvanishing certificate")
        source_bound = max(abs(alpha.numerator), alpha.denominator)*A**degree*best["norm"]
        m.require(abs(integer_form) <= source_bound, "original integer-form height bound")
        best["actual_original"] = original
    return best


def control_digits(count):
    # Same rational base, a larger alphabet. All positive integers have an
    # infinite integral orbit. This is an arithmetic control, not a Collatz orbit.
    y, bits = 1, []
    for _ in range(count):
        digit = (-A*y) % B
        yn = (A*y+digit)//B
        m.require(B*yn == A*y+digit and yn > y, "same-base positive expanding control")
        bits.append(digit)
        y = yn
    partial = polynomial_value(bits, Q)
    m.require(partial+A == A*Q**count*y, "negative rational digit-series value")
    return bits


def parity_obstruction():
    # Periodic 011 prefix, actual binary convolution matrix with d=6,r=3.
    bits = [int(i % 3 != 0) for i in range(20)]
    mat = Matrix([[bits[j-k] for k in range(7)] for j in range(7, 10)])
    vector = Matrix([1, 1, 1, 0, 0, 0, 0])
    m.require(all(int(x) % 2 == 0 for x in mat*vector), "binary kernel vector")
    # Columns have period three. Their first 3x3 determinant has absolute value 2,
    # so an integral kernel vector has all three residue-class coordinate sums 0.
    minor = mat[:, :3]
    m.require(abs(int(minor.det())) == 2, "rational rank three with binary rank two")
    m.require(mat.rank() == 3, "rational rank of the full convolution matrix")
    m.require(all(sum(int(vector[k]) for k in range(i, 7, 3)) % 2 for i in range(3)),
              "chosen parity class cannot lift to any integral kernel vector")
    return {"matrix": mat.tolist(), "mod_2_kernel_vector": list(vector),
            "minor_determinant": int(minor.det()),
            "reason": "each residue-class coordinate sum must be zero integrally, but is odd"}


def primitive_control(digits, r=8):
    degree = 2*r
    matrix = [[digits[j-k] for k in range(degree+1)] for j in range(degree+1, 3*r+1)]
    variable = Symbol("X")
    rows = []
    lattice_profile = []
    for denominator in full_integer_basis(matrix):
        coeffs = [sum(denominator[k]*digits[j-k] for k in range(min(j, degree)+1))
                  for j in range(len(digits))]
        numerator = coeffs[:degree+1]
        qval, pval = (polynomial_value(v, Q) for v in (denominator, numerator))
        m.require(all(c == 0 for c in coeffs[degree+1:3*r+1]), "control formal contact")
        norm = sum(map(abs, numerator))+sum(map(abs, denominator))
        margin = 63*(3*r+1)-64*degree-norm.bit_length()-A.bit_length()
        lattice_profile.append({"norm_bits": norm.bit_length(), "margin_bits": margin,
                                "evaluated_zero": -A*qval == pval})
        if margin <= 0:
            continue
        m.require(-A*qval == pval, "short control form evaluates to zero")
        if qval == 0:
            continue
        pp = Poly(sum(c*variable**k for k, c in enumerate(numerator)), variable)
        qq = Poly(sum(c*variable**k for k, c in enumerate(denominator)), variable)
        if pp.gcd(qq).degree() != 0:
            continue
        first = next(j for j in range(3*r+1, len(digits)) if coeffs[j])
        m.require(margin > 0, "primitive control has a strict order-height margin")
        m.require(m.vp(coeffs[first], 2) >= 63, "control failure is carry cancellation")
        rows.append({"r": r, "degree": degree, "order": first, "norm_bits": norm.bit_length(),
                     "margin_bits": margin, "first_coefficient_v2": m.vp(coeffs[first], 2),
                     "Q": [str(c) for c in denominator], "P": [str(c) for c in numerator]})
    m.require(rows, "at least one genuinely primitive same-base zero witness")
    return {"witness": rows[0], "full_kernel_basis_profile": lattice_profile}


def bounded_norm_first_test():
    degree, order, norm_cap = 16, 25, 3
    vectors = []

    def generate(prefix, room):
        if len(prefix) == degree+1:
            if any(prefix) and next(x for x in prefix if x) > 0 and gcd(*prefix) == 1:
                vectors.append(prefix)
            return
        for value in range(-room, room+1):
            generate(prefix+[value], room-abs(value))

    generate([], norm_cap)
    rng = random.Random(806043)
    for trial in range(10000):
        bits = [rng.randrange(2) for _ in range(order)]
        if all(any(sum(q[k]*bits[j-k] for k in range(degree+1))
                   for j in range(degree+1, order)) for q in vectors):
            return {"degree": degree, "order": order, "Q_l1_cap": norm_cap,
                    "all_primitive_denominators_checked": len(vectors), "word": bits,
                    "trial": trial, "actual_original": source_test(bits)}
    raise RuntimeError("bounded-norm counterexample search exhausted")


def recurrence_state_test():
    contacts = 0
    for degree in (1, 2, 3):
        length = degree*(degree+3)//2+1
        denominators = []
        for first in range(degree+1):
            single = [0]*(degree+1)
            single[first] = 1
            denominators.append(single)
            for second in range(first+1, degree+1):
                for sign in (-1, 1):
                    row = single.copy()
                    row[second] = sign
                    denominators.append(row)
        for bits in itertools.product((0, 1), repeat=length):
            for denominator in denominators:
                coeffs = [sum(denominator[k]*bits[j-k] for k in range(min(j, degree)+1))
                          for j in range(length)]
                if any(coeffs[degree+1:]):
                    continue
                contacts += 1
                qval = polynomial_value(denominator, Q)
                pval = polynomial_value(coeffs[:degree+1], Q)
                m.require(qval != 0 and pval/qval >= 0,
                          "long binary recurrence prefix cannot have negative rational value")
    return {"degrees": [1, 2, 3], "denominator_l1_cap": 2,
            "all_binary_prefixes_checked_at_length": [3, 6, 10], "exact_contacts": contacts}


def run():
    m.require(B < A < 2**64 and C > 0 and D > 0, "exact balanced parameters")
    source_rows = []
    for length in range(1, 7):
        for bits in itertools.product((0, 1), repeat=length):
            source_rows.append(source_test(bits, replay=True))
    rng = random.Random(126043)
    for length in (13, 32, 64):
        source_rows.append(source_test([rng.randrange(2) for _ in range(length)]))
    size = 260
    random_bits = [rng.randrange(2) for _ in range(size)]
    thue_bits = [i.bit_count() % 2 for i in range(size)]
    increasing = []
    k = 1
    while len(increasing) < size:
        increasing += [0]*k+[1]
        k += 1
    form_rows = {}
    for name, bits in (("random", random_bits), ("thue_morse", thue_bits),
                       ("increasing_runs", increasing[:size])):
        form_rows[name] = [form_test(bits, r) for r in (1, 2, 3, 4, 6, 8, 12, 16)]
    rstar = 2**30-1
    h = 4*rstar+3
    s = (2*rstar+1)*(2*rstar+2)*h
    m.require((2*rstar+1)*h < B, "uniform nonvanishing coefficient ceiling")
    m.require(s < 2**95, "explicit polynomial norm at the largest chosen order")
    # The comparison uses K=max(|numerator alpha|,denominator alpha).
    cap = 61*rstar-32
    m.require(61*rstar+63-95 == cap, "finite rational-height exclusion exponent")
    control = control_digits(80)
    control_witness = primitive_control(control)
    bounded_norm = bounded_norm_first_test()
    recurrence_test = recurrence_state_test()
    parity_word = [int(i % 3 != 0) for i in range(10)]
    parity_original = source_test(parity_word, replay=True)
    mismatch_rs = [9]+[9, 10]*4+[32]
    mismatch = m.replay(mismatch_rs, ["A"]*(len(mismatch_rs)-1))
    m.require(mismatch["min_rank_ratio"] == "1", "balanced grammar exit remains unpaid")
    mismatch_source = m.make_source(mismatch_rs, ["A"]*(len(mismatch_rs)-1))
    xx = mismatch_source["n"]
    for _ in range(87):
        m.require(m.canonical(xx)+1 >= mismatch_source["R"], "unchanged original prefix stays unpaid")
        xx = m.step(xx)
    for r in range(1, 101):
        sr = (2*r+1)*(2*r+2)*(4*r+3)
        m.require(sr < 2**(r+7), "small-order base checks for the lifetime simplification")
    m.require(60*rstar-46 == 64424509334, "simplified original-height cap")
    result = {
        "standing": "exact finite tests and bounded-height theorem; no all-height binary selector",
        "parameters": {"A": str(A), "B": str(B), "c": str(C), "d": str(D)},
        "complete_original_cases": len(source_rows),
        "largest_source_bits": max(row["original_bits"] for row in source_rows),
        "selected_originals": [source_rows[-1]],
        "short_forms": form_rows,
        "parity_lift_obstruction": parity_obstruction(),
        "parity_obstruction_original": parity_original,
        "bounded_norm_first_test": bounded_norm,
        "finite_recurrence_state_test": recurrence_test,
        "unpaid_pair_exit": mismatch,
        "bounded_height": {"r": rstar, "norm_upper_bits": 95,
                           "negative_rational_height_excluded_below_2_power": cap},
        "larger_alphabet_control": {"digits_checked": len(control),
                                    "minimum": str(min(control)), "maximum": str(max(control)),
                                    "first_digits": [str(x) for x in control[:8]]},
        "primitive_zero_control": control_witness,
        "checks": m.CHECKS,
    }
    return result
