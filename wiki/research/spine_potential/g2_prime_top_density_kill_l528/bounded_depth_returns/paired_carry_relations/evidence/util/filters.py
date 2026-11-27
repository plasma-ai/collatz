"""Exact deflation, moving-filter and accepted zero-line checks."""

from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import json

from .carry import affine, macro_prefix, require

P, Q, R = 243, 128, 115


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def multiply(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] += x * y
    return trim(c)


def source(a):
    d = len(a) - 1
    return sum(c * P**i * Q**(d-i) for i, c in enumerate(a))


def divide_source(a):
    """Exact Z[X] division by Q X-P, or None."""
    if len(a) < 2 or source(a):
        return None
    work = list(a)
    b = [0] * (len(a) - 1)
    for i in range(len(a) - 1, 0, -1):
        require(work[i] % Q == 0, "primitive rational factor divides over Z")
        b[i-1] = work[i] // Q
        work[i] -= Q * b[i-1]
        work[i-1] += P * b[i-1]
    require(work == [0] * len(work), "exact polynomial quotient")
    require(R * sum(map(abs, b)) <= sum(map(abs, a)), "quotient l1 contraction")
    return trim(b)


def columns(coeff, bits, count):
    require(len(bits) >= len(coeff) + count - 1, "enough columns")
    return [sum(c * bits[j+i] for i, c in enumerate(coeff)) for j in range(count)]


def certificate(coeff, target, bits):
    """Entire prefix at the original normalized v0, with no discarded content."""
    d = len(coeff) - 1
    rows = affine(bits[:d])
    den = Q**d
    aa = R * sum(c * a * (den // q) for c, (a, b, q) in zip(coeff, rows))
    bb = R * sum(c * b * (den // q) for c, (a, b, q) in zip(coeff, rows))
    bb += (target - 9 * sum(coeff)) * den
    return aa, bb


def balanced_bezout(d):
    """Sum gamma=0 and Q^d gamma(P/Q)=P-Q, uniformly bounded coefficients."""
    require(d >= 1, "positive degree")
    base_degree = d - 1
    carry = 1
    psi = []
    for i in range(base_degree):
        power = Q ** (base_degree - i)
        digit = (carry * pow(power, -1, P)) % P
        if digit > P // 2:
            digit -= P
        psi.append(digit)
        require((carry - digit * power) % P == 0, "balanced Bezout division")
        carry = (carry - digit * power) // P
    psi.append(carry)
    require(source(psi) == 1, "unit source Bezout polynomial")
    require(max(map(abs, psi)) <= 135, "uniform Bezout coefficient bound")
    gamma = multiply(psi, [-1, 1])
    require(sum(gamma) == 0 and source(gamma) == R, "balanced minimal source")
    require(max(map(abs, gamma)) <= 270, "uniform balanced coefficient bound")
    return gamma


def check():
    # Exhaust all small eta and binary words, not merely words chosen to make
    # the quotient constant. The supplied height hypothesis is checked first.
    tested = admitted = 0
    for eta_degree in range(3):
        for eta in product((-1, 0, 1), repeat=eta_degree + 1):
            if not eta[-1]:
                continue
            gamma = multiply([-P, Q], eta)
            for m in (2, 3):
                height = sum(map(abs, gamma))
                require(Q**m > 2 * height, "deflation height margin")
                for bits in product((0, 1), repeat=len(gamma)+m-1):
                    tested += 1
                    old = columns(gamma, bits, m)
                    if len(set(old)) != 1:
                        continue
                    admitted += 1
                    quotient = divide_source(gamma)
                    require(list(eta) == quotient, "same exact quotient")
                    new = columns(quotient, bits, m+1)
                    require(len(set(new)) == 1, "one more constant column")
                    require(old[0] == -R * new[0], "constant scales exactly")
                    require(certificate(gamma, old[0], bits) == (0, 0), "old image is zero")

    # Without the height hypothesis a central isolated bit defeats deflation.
    tall = []
    for m in range(1, 6):
        gamma = [-P**(m+1)] + [0]*m + [Q**(m+1)]
        eta = divide_source(gamma)
        bits = [0]*m + [1] + [0]*m
        require(columns(gamma, bits, m) == [0]*m, "tall relation has constant columns")
        vals = columns(eta, bits, m+1)
        require(vals == [P**j * Q**(m-j) for j in range(m+1)], "tall quotient escapes")
        require(len(set(vals)) > 1, "height condition is necessary")
        tall.append({"m": m, "l1": sum(map(abs, gamma)), "q_power": Q**m})

    # Iterated deflation preserves the ORIGINAL total prefix precision and
    # ends at a positive repeated-window certificate, not merely a formal row.
    repeated = []
    for k in (1, 2, 3, 4):
        eta = [-1, 0, 1]
        gamma = list(eta)
        for _ in range(k):
            gamma = multiply([-P, Q], gamma)
        m = k + 3
        while Q**m <= 2 * sum(map(abs, gamma)):
            m += 1
        d = len(gamma)-1
        bits = [j % 2 for j in range(d+m)]
        vals, literal = macro_prefix(bits[:-1], bits[-1])
        require(columns(gamma, bits, m) == [0]*m, "iterated starting relation")
        require(certificate(gamma, 0, bits) == (0, 0), "iterated source annihilation")
        work, window = gamma, m
        for _ in range(k):
            work = divide_source(work)
            window += 1
            require(columns(work, bits, window) == [0]*window, "iterated columns")
        require(work == eta and source(work) != 0, "restored source dependence")
        require(window + len(work)-1 == m+d, "full precision unchanged")
        aa, bb = certificate(work, 0, bits)
        value = aa * vals[0] + bb
        require(value > 0 and value % Q**(m+d) == 0, "positive full-prefix certificate")
        content = gcd(aa, bb)
        require(content % 2 == 1, "repetition content is odd")
        require(value//content % Q**(m+d) == 0, "primitive precision retained")
        repeated.append({"root_multiplicity": k, "total_macros": m+d,
                         "old_l1": sum(map(abs, gamma)), "new_l1": sum(map(abs, work)),
                         "source_A": aa, "content": content,
                         "original_x0": literal[0]})

    # A growing-width repair really can keep a nonzero source coefficient;
    # actual positive finite lifts show that its raw constant pays precision.
    bezout_coefficients = []
    for d in (1, 2, 3, 4, 8, 16, 32, 64, 128):
        gamma = balanced_bezout(d)
        bezout_coefficients.append({"degree": d, "l1": sum(map(abs, gamma)),
                                   "max_coefficient": max(map(abs, gamma))})
    finite = zero = 0
    max_abs_carry = 0
    examples = []
    for d in range(1, 10):
        gamma = balanced_bezout(d)
        for bits in product((0, 1), repeat=d):
            vals, literal = macro_prefix(bits[:-1], bits[-1])
            u = sum(c*v for c, v in zip(gamma, vals))
            aa, bb = 0, 0
            rows = affine(bits)
            den = Q**d
            for c, (a, b, q) in zip(gamma, rows):
                aa += c*a*(den//q)
                bb += c*b*(den//q)
            require(aa == R and aa*vals[0]+bb == den*u, "moving filter complete pullback")
            content = gcd(aa, bb)
            require(R % content == 0 and content % 2 == 1, "bounded odd content")
            require(abs(u) <= R + Fraction(9, R)*sum(map(abs, gamma)), "bounded finite carry")
            if u == 0:
                zero += 1
            else:
                require(abs(bb) >= den*abs(u)-R*vals[0], "exact raw height cost")
            finite += 1
            max_abs_carry = max(max_abs_carry, abs(u))
            if bits == tuple(j % 2 for j in range(d)):
                examples.append({"degree": d, "v0": vals[0], "u": u, "A": aa,
                                 "B": bb, "odd_content": content, "raw_precision": 7*d})

    # Independent direct replay of the decisive search witness: no LLL call
    # or trust in a cached success is needed to verify these exact integers.
    asset = Path(__file__).resolve().parents[1] / "assets/zero_line.json"
    fixed = json.loads(asset.read_text())
    bad_bits, bad_gamma = fixed["bits"], fixed["coefficients"]
    bad_m, bad_t, bad_v0 = fixed["m"], fixed["t"], fixed["v0"]
    require(bad_m == 6 and len(bad_gamma) == 13 and len(bad_bits) == 18,
            "stated witness dimensions")
    values, literal = macro_prefix(bad_bits[:-1], bad_bits[-1])
    require(values[0] == bad_v0, "fixed positive source is exact")
    require(columns(bad_gamma, bad_bits, bad_m) == [bad_t]*bad_m,
            "six constant columns on the literal integer history")
    require(source(bad_gamma) == 1, "source polynomial has no qX-p factor")
    bad_height = sum(map(abs, bad_gamma))
    require(2*bad_height < Q**bad_m, "short-relation deflation margin holds")
    require(len(set(tuple(bad_bits[i:i+bad_m]) for i in range(13))) == 13,
            "no repeated length-six window among the thirteen starts")
    aa, bb = certificate(bad_gamma, bad_t, bad_bits)
    require((aa, bb) == (R, -R*bad_v0), "complete symbolic image is nonzero")
    require(aa*bad_v0+bb == 0, "same fixed positive seed gives zero evaluation")
    content = gcd(aa, bb)
    require(content == R and aa//content == 1 and bb//content == -bad_v0,
            "odd content leaves the integer zero line")
    require(2**108 < bad_v0+1 < 2**109, "primitive height lies strictly between the stated powers")
    theta = sum(Fraction(abs(c), abs(bad_gamma[-1]))*Fraction(Q, P)**(12-i)
                for i, c in enumerate(bad_gamma[:-1]))
    require(theta > 1, "does not refute the strict weighted-dominance criterion")
    x, steps, largest_bits = literal[0], 0, literal[0].bit_length()
    while x != 1 and steps < 100000:
        x = (3*x+1)//2 if x % 2 else x//2
        steps += 1
        largest_bits = max(largest_bits, x.bit_length())
    require(x == 1, "witness is an exactly replayed convergent positive orbit")
    require(steps == 887, "stated complete shortcut stopping time")
    precision = 7 * (len(bad_gamma)-1 + bad_m)
    require(content % 2 == 1 and precision == 126, "full primitive dyadic precision")
    bad_witness = {"bits": bad_bits, "coefficients": bad_gamma, "m": bad_m,
                   "t": bad_t, "v0": bad_v0, "x0": literal[0], "l1": bad_height,
                   "A": aa, "B": bb, "content": content, "primitive_precision": precision,
                   "primitive_height_bits": (bad_v0+1).bit_length(), "theta_over_c": str(theta),
                   "shortcut_steps_to_one": steps, "largest_orbit_bits": largest_bits}
    require(bad_witness == fixed, "every retained witness value agrees with direct replay")
    require((tested, admitted, finite) == (2064, 224, 1022), "stated finite coverage")

    output = {"division_cases": tested, "admitted_relations": admitted,
              "tall_height_failures": tall, "iterated_actual_repetitions": repeated,
              "bezout_filters": bezout_coefficients, "actual_finite_lifts": finite,
              "zero_evaluations": zero, "maximum_absolute_carry": max_abs_carry,
              "moving_filter_examples": examples,
              "source_preserving_zero_evaluation": bad_witness,
              "standing": "exact finite first tests; no infinite integer realization or L528 proof"}
    return output
