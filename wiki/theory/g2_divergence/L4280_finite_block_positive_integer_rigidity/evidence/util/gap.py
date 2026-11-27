"""Finite stress tests of the uniform gap argument; not its proof."""

import itertools
from fractions import Fraction

from util.exact import affine, image, projection, require, windows


def word(n, length):
    return tuple((n >> (length - 1 - i)) & 1 for i in range(length))


def mapped(code, width, source):
    padded = tuple(source) + (0,) * (width - 1)
    result = []
    for i in range(len(source)):
        pattern = 0
        for bit in padded[i:i + width]:
            pattern = 2 * pattern + bit
        result.append((code >> pattern) & 1)
    return tuple(result)


def sc(source):
    _, carry, _ = affine(source)
    return sum(source), carry


def exponent(carry, s, lower):
    modulus = 3**s
    period = 2 * 3**(s - 1)
    value = 1
    for e in range(period):
        if value == carry % modulus:
            return e + max(0, (lower - e + period - 1) // period) * period
        value = (2 * value) % modulus
    raise RuntimeError("primitive root existence")


def rational_residue(value, modulus):
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def source_witness(code, width, source, c):
    s, carry = sc(source)
    output = mapped(code, width, source)
    r, d = sc(output)
    require(s > 0, "nonzero source word")
    lower = max(len(source) + width - 1, carry.bit_length() + 1)
    length = exponent(carry, s, lower)
    n = (2**length - carry) // 3**s
    require(n > 0 and (2**length - carry) % 3**s == 0, "positive source integrality")
    x = n
    for bit in source:
        require(x % 2 == bit, "constructed source actual parity")
        x = (3 * x + 1) // 2 if bit else x // 2
    require(x == 2 ** (length - len(source)), "constructed source reaches a power of two")
    y = (c * 2**length - d) / 3**r
    # Independently evaluate the complete source orbit, including its actual
    # eventual cycle, rather than accepting the suffix-splice expression.
    actual = image(code, windows(n, width))
    require(y == actual, "gap formula agrees with complete rational image")
    require(y.denominator != 1 or y <= 0, "actual violating image")
    return {"width": width, "code": code, "word": "".join(map(str, source)),
            "s": s, "r": r, "carry": carry, "output_carry": d,
            "L": length, "n_formula": "(2^L-carry)/3^s",
            "image_numerator": str(y.numerator), "image_denominator": str(y.denominator),
            "source_numerator_bits": n.bit_length()}


def probe_rule(code, width):
    require(code % 2 == 0, "tested rules have zero quiescent state")
    h = image(code, windows(2 ** (width - 1), width))
    require(h > 0 and h.denominator == 1, "test reaches the uniform gap step")
    c = h / 2 ** (width - 1)
    for length in range(1, width + 3):
        for p in range(2**length):
            b = (0,) * (width - 1) + word(p, length)
            sb, cb = sc(b)
            rb, db = sc(mapped(code, width, b))
            defect = c * cb - db
            if not defect:
                continue
            for repetitions in range(1, 20):
                a = (1, 0) * repetitions
                sa, _ = sc(a)
                ra, _ = sc(mapped(code, width, a))
                q = min(sa + sb, ra + rb)
                if rational_residue(defect, 3**q) == 0:
                    continue
                witnesses = []
                for gap in (width - 1, width):
                    source = a + (0,) * gap + b
                    s, carry = sc(source)
                    r, d = sc(mapped(code, width, source))
                    if rational_residue(c * carry - d, 3**min(s, r)):
                        witnesses.append(source_witness(code, width, source, c))
                require(witnesses, "adjacent-gap subtraction forces a violation")
                return {"suffix": "".join(map(str, b)), "c": str(c),
                        "defect": str(defect), "prefix_repetitions": repetitions,
                        "witnesses": witnesses}
    raise RuntimeError("expected a carry-defect witness")


def check_gap():
    separation_cases = 0
    for width in range(1, 5):
        # All widths 1--3 rules, and selected width-4 rules; no enlarged census.
        rules = list(range(0, 2 ** (2**width), 2)) if width <= 3 else [
            projection(width, j) for j in range(width)
        ] + [0x8000, 0x8888, 0x4444, 0x1110, 0xAAAA ^ 0x8000]
        for code in rules:
            for a_size, b_size in ((0, 1), (1, 2), (3, 3)):
                for a_raw, b_raw in itertools.product(range(2**a_size), range(2**b_size)):
                    a = word(a_raw, a_size)
                    b = (0,) * (width - 1) + word(b_raw, b_size)
                    ua, ub = mapped(code, width, a), mapped(code, width, b)
                    for gap in (width - 1, width):
                        source = a + (0,) * gap + b
                        expected = ua + (0,) * gap + ub
                        actual = mapped(code, width, source)
                        require(actual == expected, "exact local separation, including boundaries")
                        sa, ca = sc(a)
                        sb, cb = sc(b)
                        ra, da = sc(ua)
                        rb, db = sc(ub)
                        s, carry = sc(source)
                        r, d = sc(actual)
                        require((s, carry) == (sa + sb, 3**sb * ca + 2**(len(a) + gap) * cb),
                                "input separated carry")
                        require((r, d) == (ra + rb, 3**rb * da + 2**(len(a) + gap) * db),
                                "output separated carry")
                        separation_cases += 1
    projection_cases = 0
    for width in range(1, 9):
        for j in range(width):
            code = projection(width, j)
            c = Fraction(1, 2**j)
            for raw in range(2**width):
                b = (0,) * (width - 1) + word(raw, width)
                s, carry = sc(b)
                r, d = sc(mapped(code, width, b))
                require(r == s and d == c * carry, "projection exact suffix identity")
                projection_cases += 1
    selected = [
        ("run_end_marker", 2, 4),
        ("width_five_altered_projection", 5, projection(5, 2) ^ (1 << 31)),
        ("width_six_altered_projection", 6, projection(6, 4) ^ (1 << 63)),
    ]
    report = {"separation_cases": separation_cases, "projection_cases": projection_cases,
              "constructed_violations": [
                  {"rule": name, **probe_rule(code, width)} for name, width, code in selected
              ]}
    return report
