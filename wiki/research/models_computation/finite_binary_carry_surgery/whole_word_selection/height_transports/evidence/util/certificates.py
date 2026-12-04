"""Retained exact inputs and checks; no discovery output is used as a premise."""

from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

from .arithmetic import (act, affine, basis, bounded_cycles, cycle, decode,
                         decode_vector, encode, exponent, labels, require,
                         solve, source, two_phase, vector)


def word_of(phases):
    return "".join(str(n % 2) for n in phases)


def representation():
    count = 0
    for p in range(2, 12):
        for bits in product("01", repeat=p):
            if "1" not in bits:
                continue
            word, height, data = encode("".join(bits))
            require(decode(height, data) == word)
            require(decode_vector(vector(height, data), data) is not None)
            _, k, g, p0, k0, u, v = data
            for m in (3, 5):
                a, numerator, denominator = affine(word, m)
                modulus = abs(denominator-a)
                if modulus == 1:
                    continue
                theta = pow(2, v, modulus)*pow(m, u, modulus) % modulus
                tau = pow(2, p0, modulus)*pow(m, -k0, modulus) % modulus
                require(pow(tau, g, modulus) == 1)
                require(pow(theta, k0, modulus) == 2*pow(tau, -u, modulus) % modulus)
                require(pow(theta, p0, modulus) == m*pow(tau, v, modulus) % modulus)
                evaluation = sum(c*pow(theta, h, modulus)*pow(tau, r, modulus)
                                 for (h, r), c in height.items()) % modulus
                prefactor = (pow(theta, p0*(k-1), modulus)
                             * pow(tau, -v*(k-1), modulus)) % modulus
                require(gcd(prefactor, modulus) == 1)
                require(numerator % modulus == prefactor*evaluation % modulus)
                count += 1
    require(count == 8157, "representation domain coverage")
    return dict(modular_words=count, lengths=[2, 11], multipliers=[3, 5])


def selectors():
    # (m, s, phase), then complete counts: directions, adjacent, candidates,
    # power failures, power vectors, native-divisor failures, native successes.
    fixtures = [
        ((3, 235, 893), (2, 0, 2, 0, 2, 0, 2)),
        ((3, 13, 131), (14, 14, 0, 0, 0, 0, 0)),
        ((3, 71, 3985), (16, 16, 0, 0, 0, 0, 0)),
        ((3, 149, 667), (25, 24, 1, 1, 0, 0, 0)),
        ((3, 991, 6481), (25, 25, 0, 0, 0, 0, 0)),
        ((3, 2617, 10339), (8, 8, 0, 0, 0, 0, 0)),
        ((3, 10289, 19615), (9, 9, 0, 0, 0, 0, 0)),
        ((3, -1, 5), (1, 1, 0, 0, 0, 0, 0)),
        ((3, -1, 17), (6, 3, 3, 3, 0, 0, 0)),
        ((5, 1, 13), (2, 0, 6, 0, 6, 4, 2)),
        ((5, 1, 17), (2, 0, 2, 0, 2, 2, 0)),
        ((3, 1, 1), (0, 0, 0, 0, 0, 0, 0)),
    ]
    keys = ["directions", "adjacent", "candidates", "power_failure",
            "powers", "divisor_failure", "native"]
    for (m, s, start), expected in fixtures:
        src = source(word_of(cycle(start, s, m)), s, m)
        stats, outputs = two_phase(src)
        require(tuple(stats[key] for key in keys) == expected, ((m, s, start), stats))
        if s == 235:
            require(any(x["t"] == Q(2, 3) and x["difference"] == -846
                        and x["maximum"] == 2726 for x in outputs))
        if m == 5 and start == 13:
            require(any(x["t"] == Q(4, 5) and x["difference"] == -50
                        and x["maximum"] == 108 for x in outputs))
    src = source("10001111", 13)
    _, outputs = two_phase(src)
    require(any(x["t"] == Q(6, 7) and x["difference"] == -378
                and x["maximum"] == 1202 for x in outputs))
    return dict(fixtures=len(fixtures), additional_weight="6/7")


def carry_word(p0, k0, selected):
    heights = [(-p0*j) % k0 for j in range(k0)]
    base_gaps = [(heights[(j+1) % k0]+p0-heights[j])//k0 for j in range(k0)]
    powers = [1]*(3*k0)
    for j, choice in selected.items():
        require(base_gaps[j-1] == base_gaps[j] == 2 and choice in (1, 2, 3))
        for r in range(3):
            powers[j+r*k0] = 2 if r == choice-1 else 0
    gaps = [base_gaps[j % k0]+powers[(j+1) % (3*k0)]-powers[j]
            for j in range(3*k0)]
    require(min(gaps) >= 1 and sum(gaps) == 3*p0)
    return "".join("1"+"0"*(gap-1) for gap in gaps)


def trace(values, data):
    return [sum(row) for row in zip(*(act(values, 0, j, data)
                                     for j in range(data[2])))]


def carries():
    fixtures = [
        (5, 3, {1: 3}, 1, 240364, 151786),
        (46, 29, {1: 1, 6: 2, 11: 3, 18: 2, 23: 3}, 157,
         199016709366209101122752185414299380403212,
         132629728828383359292173125889833867126370),
    ]
    results = []
    for p0, k0, choices, common, maximum, target_maximum in fixtures:
        word = carry_word(p0, k0, choices)
        a, numerator, denominator = affine(word)
        divisor = denominator-a
        require(gcd(divisor, numerator) == common)
        offset = divisor//common
        src = source(word, offset)
        require(max(src["phases"]) == maximum)
        if p0 == 5:
            require(word == "110011100110011" and divisor == 13085 and numerator == 99559)
        cprime = [x/3 for x in trace(src["c"], src["data"])]
        uprime = [x/3 for x in trace(src["U"], src["data"])]
        require(all(exponent(x) is not None for x in cprime))
        require(all(x.denominator == 1 for x in uprime))
        require(all(0 < a/b < max(src["odds"]) for a, b in zip(uprime, cprime)))
        target_word = decode_vector(cprime, src["data"])
        require(target_word is not None)
        target, native = labels(target_word, offset)
        require(native and 0 < min(target) <= max(target) == target_maximum < maximum)
        primitive = cycle(int(target[0]), offset)
        require((len(primitive), sum(n % 2 for n in primitive)) == (p0, k0))
        if common == 157:
            require(divisor == 25191233797866452294221617288770376677557)
            require(numerator == 13880151649108576383065730937673518751864993)
            require(offset == 160453718457748103784851065533569278201)
            require(min(src["phases"]) == 30106598300793496803492053475460297504367)
            require(min(src["phases"]) > 5*offset and gcd(offset, 157) == 1)
        results.append(dict(base=(p0, k0), source_word=word, offset=offset,
                            target_cycle=primitive))
    src = source(word_of(cycle(131, 13)), 13)
    require(any(exponent(x/3) is None for x in trace(src["c"], src["data"])))
    return results


def signed_certificate(offset, start, coefficients, denominator, expected):
    src = source(word_of(cycle(start, offset)), offset)
    tc, tu = trace(src["c"], src["data"]), trace(src["U"], src["data"])
    def apply(values):
        terms = [act(values, d, 0, src["data"]) for d in range(len(coefficients))]
        return [sum(a*row[j] for a, row in zip(coefficients, terms))
                for j in range(src["data"][1])]
    fc, fu = apply(tc), apply(tu)
    require(all(x.denominator == 1 and x % denominator == 0 for x in fc+fu))
    target = [x/denominator for x in fc]
    require(all(exponent(x) is not None for x in target))
    cap = max(src["odds"])
    require(all(0 < a < denominator*b*cap for a, b in zip(fu, target)))
    decoded = decode_vector(target, src["data"])
    require(decoded is not None)
    phases, native = labels(decoded, offset)
    require(native and min(phases) > 0 and max(phases) < max(src["phases"]))
    first, maximum, divisor_gcd, slack = expected
    require(fu[0] == first and max(phases) == maximum)
    require(gcd(denominator, src["D"]) == divisor_gcd)
    require(min(cap-a/(denominator*b) for a, b in zip(fu, target)) == slack)
    return decoded


def cone_and_signed():
    expected_minima = {
        13: [319, 283, 251, 287, 227, 259, 211],
        10289: [28811, 21259, 23431, 23831, 26887, 25355, 14591, 19063,
                21239, 20587, 22135, 25991, 24715, 20359, 26747, 22123,
                23159, 22283, 24695, 16535, 17911, 16895, 18935, 14143],
    }
    for offset, start, expected_det in (
            (13, 131, 55857397656440329), (10289, 19615, -155575)):
        src = source(word_of(cycle(start, offset)), offset)
        p, k, _, p0, k0, _, _ = src["data"]
        heights, torsions = basis(src["data"])
        columns = [act(src["c"], h, r, src["data"]) for h, r in zip(heights, torsions)]
        _, det = solve(columns, src["c"])
        require(det == expected_det)
        all_cycles = bounded_cycles(offset, 3, int(max(src["phases"])))
        targets = [orb for orb in all_cycles
                   if p % len(orb) == 0 and p*sum(n % 2 for n in orb) == k*len(orb)]
        require([min(orb) for orb in targets] == expected_minima[offset])
        for orb in targets:
            require((len(orb), sum(n % 2 for n in orb)) == (p0, k0))
            target = source(word_of(orb)*(p//len(orb)), offset)
            quotient, _ = solve(columns, target["c"])
            require(any(x < 0 for x in quotient), "positive-cone exclusion failed")
            image_u = [sum(a*act(src["U"], h, r, src["data"])[j]
                           for a, h, r in zip(quotient, heights, torsions))
                       for j in range(k)]
            require(image_u == target["U"], "full signed phase identity")
            q = lcm(*(x.denominator for x in quotient))
            require(all((q*x).denominator == 1 and (q*x) % q == 0 for x in image_u))
            require(all(0 < x/y < max(src["odds"]) for x, y in zip(image_u, target["c"])))
    signed_certificate(13, 131, [57151, 2706, -15645, -2127, 19419], 713737,
                       (397551509, 842, 1, 1296))
    signed_certificate(10289, 19615,
                       [671, -144, 68, 363, 199, 474, 517, 472, 271, -449], 4445,
                       (281853005, 100258, 7, 27228))
    smaller = bounded_cycles(71, 3, 52174)
    require(sorted((min(x), len(x), sum(n % 2 for n in x)) for x in smaller)
            == [(29, 10, 5), (31, 10, 5), (71, 2, 1)])
    return dict(smaller_same_type_counts=[7, 24], offset71_cycles=3)


def factor_and_cofactor():
    word = "10011011001100111"
    src = source(word, 10289)
    _, _, _, p, k, u, v = src["data"]
    core = [0, 2, 6, 8, 14]
    expected = {(h+j, 0): 1 for h in core for j in (0, 7)}
    require(src["height"] == expected)
    theta = pow(2, v, src["D"])*pow(3, u, src["D"]) % src["D"]
    require(theta == 6753 and gcd(1+pow(theta, 7, src["D"]), src["D"]) == 1)
    replacement = {(h+j, 0): 1 for h in core for j in (0, 1)}
    target = decode(replacement, src["data"])
    require(target == "10101011001110011")
    phases, native = labels(target, 10289)
    require(native and max(phases) == 111778 < max(src["phases"]) == 141100)
    require(gcd(affine(target)[1], src["D"]) == gcd(src["S"], src["D"]) == 7)
    a, s, q = affine("11100")
    divisor, sigma = q-a, (q**5-a**5)//(q-a)
    rows = "11100"*4+"11001"
    total = affine(rows)[1]
    require((divisor, sigma, total) == (5, 3841105, 85563907))
    require(sigma*total % divisor == sigma*total % sigma == 0)
    require(sigma*total % (divisor*sigma) != 0)
    return dict(factor_target=target, shared_prime_fixed_point=str(Q(total, 5)))
