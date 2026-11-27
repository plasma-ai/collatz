"""Reconstruct native quotient coordinates and verify retained selections.

All arithmetic is exact. Resultants are taken after exact division by the
native uniformizer to avoid unnecessarily large coefficients. No discovery
optimizer, floating spectrum, or cached result is an input to these checks.
"""

from fractions import Fraction
from math import gcd

from depth_audit import depths, sp, z
from full_resultants import strip_native
from support import ASSETS, controls, floor_log2, label_numerators, read, require, unit_word


def multiply_gamma(values, shift, coefficient, constant, p):
    n = len(values)
    result = [-constant * v for v in values]
    for i, value in enumerate(values):
        j = i + shift
        result[j % n] += coefficient * value * p ** (j // n)
    return result


def field(word, mu=3, c=1, p=2):
    word, exponents = depths(tuple(word))
    k, a = len(word), sum(word)
    require(gcd(k, a) == 1, "coprime field scope")
    require(gcd(c, 2 * mu) == 1, "native-unit forcing")
    d, labels = label_numerators(word, mu, c)
    if p == 2:
        n, shift, factor, constant = k, a % k, 2 ** (a // k), mu
        terms = [(e, j, labels[j]) for j, e in enumerate(exponents)]
        omega = max(2 ** (e // k) for e in exponents)
    else:
        require(p == mu, "actual native multiplier")
        n, shift, factor, constant = a, k, 1, 2
        terms = [(exponents[j] + k * (aj - 1 - r), j, -(2**r) * labels[(j + 1) % k])
                 for j, aj in enumerate(word) for r in range(aj)]
        omega = max(2**r * mu ** ((exponents[j] + k * (aj - 1 - r)) // a)
                    for j, aj in enumerate(word) for r in range(aj))
    require(len(terms) == n and len({e % n for e, _, _ in terms}) == n, "complete power basis")
    require(all(value % p for _, _, value in terms), "actual native-unit labels")
    f = [0] * n
    theta_numerator = [0] * n
    for e in exponents:
        f[e % n] += c * p ** (e // n)
    for e, _, value in terms:
        theta_numerator[e % n] = p ** (e // n) * value
    product = multiply_gamma(theta_numerator, shift, factor, constant, p)
    require(product == [d * value for value in f], "actual quotient identity including closure")
    return dict(word=word, n=n, p=p, D=d, terms=sorted(terms), f=f,
                shift=shift, factor=factor, constant=constant, omega=omega,
                theta_numerator=theta_numerator)


def remainder(data, q):
    require(len(q) == data["n"] and all(type(x) is int for x in q), "integer coefficient vector")
    product = multiply_gamma(q, data["shift"], data["factor"], data["constant"], data["p"])
    f = [a - b for a, b in zip(data["f"], product)]
    require(any(f), "nonzero Eisenstein remainder")
    return f


def valuation(value, p):
    require(value != 0, "finite valuation")
    value = abs(value)
    if p == 2:
        return (value & -value).bit_length() - 1
    e = 0
    while value % p == 0:
        value //= p
        e += 1
    return e


def precision(data, values):
    n, p = data["n"], data["p"]
    return min(n * valuation(value, p) + i for i, value in enumerate(values) if value)


def check_congruences(data, q, e):
    n, p, d = data["n"], data["p"], data["D"]
    for i, value in enumerate(data["theta_numerator"]):
        modulus = p ** max(0, (e - i + n - 1) // n)
        require((value - d * q[i]) % modulus == 0, "paid native precision")


def exact_norm(data, values):
    n, p = data["n"], data["p"]
    e = precision(data, values)
    divided = [0] * n
    for i, value in enumerate(values):
        power, j = divmod(i - e, n)
        if power < 0:
            denominator = p ** -power
            require(value % denominator == 0, "exact uniformizer division")
            divided[j] = value // denominator
        else:
            divided[j] = value * p**power
    polynomial = sum(value * z**i for i, value in enumerate(divided) if value)
    norm = abs(int(sp.resultant(z**n - p, polynomial, z)))
    require(norm != 0 and norm % p != 0, "exact norm valuation and nonvanishing")
    return e, norm, Fraction(norm, data["D"])


def held_out(data, rank, centered=True):
    n, p, d = data["n"], data["p"], data["D"]
    terms = data["terms"]
    require(0 <= rank < n, "held-out rank")
    e = terms[rank][0]
    q = [0] * n
    for weight, _, value in terms[:rank]:
        modulus = p ** ((e - weight + n - 1) // n)
        representative = value * pow(d, -1, modulus) % modulus
        if centered and 2 * representative > modulus:
            representative -= modulus
        q[weight % n] = p ** (weight // n) * representative
    check_congruences(data, q, e)
    f = remainder(data, q)
    require(precision(data, f) == e, "untouched coefficient gives exact valuation")
    return e, q, f


def full_basis(data, e):
    n, p, d = data["n"], data["p"], data["D"]
    q = []
    for i, value in enumerate(data["theta_numerator"]):
        modulus = p ** max(0, (e - i + n - 1) // n)
        v = value * pow(d, -1, modulus) % modulus if modulus > 1 else 0
        if 2 * v > modulus:
            v -= modulus
        q.append(v)
    product = multiply_gamma(q, data["shift"], data["factor"], data["constant"], p)
    if product == data["f"]:
        q[0] += p ** ((e + n - 1) // n)
    check_congruences(data, q, e)
    return q, remainder(data, q)


def main():
    choices = read(ASSETS / "selected_jets.json")
    expected_bins = [(-3, -3), (11, 217), (709, 1445), (675, 1476), (696, 1434)]
    expected_gcds = [1, 7, 1, 1, 1]
    require([r["name"] for r in choices] == ["19/5", "bounded range 94", "original 306", "modified 306", "third 306"], "selected source coverage")
    for record, bins, expected_gcd in zip(choices, expected_bins, expected_gcds):
        native_free = []
        cleared = []
        for item, expected_bin in zip(record["fields"], bins):
            data = field(item["word"], p=item["p"])
            require(list(data["word"]) == item["word"], "retained source rotation")
            q = item["Q"]
            check_congruences(data, q, item["precision"])
            f = remainder(data, q)
            e, norm, ratio = exact_norm(data, f)
            require(e >= item["precision"], "full-basis precision is a lower bound")
            require(floor_log2(ratio) == expected_bin, "exact displayed norm bin")
            nn = strip_native(norm, 3)
            native_free.append(nn)
            d, labels = label_numerators(data["word"])
            clearing = d // gcd(d, labels[0])
            cdata = field(data["word"], c=clearing, p=item["p"])
            cf = remainder(cdata, [clearing * v for v in q])
            require(cf == [clearing * v for v in f], "literal cleared remainder")
            require(precision(cdata, cf) == e, "native valuation unchanged by nonnative clearing")
            # Homogeneity of the multiplication determinant has degree n.
            cleared_norm = clearing ** data["n"] * nn
            require(cleared_norm % d == 0, "cleared norm retains ordinary divisibility")
            cleared.append(cleared_norm)
            coefficient_bound = data["p"] * (data["omega"] + 4 * max(map(abs, q)))
            require(coefficient_bound > 0, "native label weights and coefficient charge")
        require(gcd(*native_free) == expected_gcd < d, "paired strict bound")
        require(gcd(*cleared) % d == 0, "paired clearing cost")
        print("selected pair", record["name"], "gcd", expected_gcd, flush=True)

    long_count = 0
    require(3**306 < 2**485, "rational logarithm bound")
    for record in read(ASSETS / "held_out_choices.json"):
        for item in record["fields"]:
            data = field(unit_word(record["name"]), p=item["p"])
            e, _, f = held_out(data, item["rank"], item["centered"])
            if not record["name"].startswith("long"):
                _, _, ratio = exact_norm(data, f)
                require(ratio >= 1, "declared selected held-out choice is not strict")
                continue
            u = data["p"] ** 2 * sum(v * v for v in f)
            lhs = data["n"] * (u.bit_length() - 1)
            rhs = 2 * data["D"].bit_length() + (2 * e if data["p"] == 2 else Fraction(970 * e, 306))
            require(lhs > rhs, "stated long Hadamard upper bound is not strict")
            long_count += 1
    require(long_count == 4, "both fields on both long sources")

    held_count = full_count = eligible = 0
    for _, word, mu, c in controls():
        if gcd(len(word), sum(word)) != 1:
            continue
        eligible += 1
        for p in (2, mu):
            data = field(word, mu, c, p)
            for rank in sorted({0, min(1, data["n"] - 1), data["n"] // 2, data["n"] - 1}):
                _, _, f = held_out(data, rank)
                _, _, ratio = exact_norm(data, f)
                require(ratio.denominator == 1 and ratio >= 1, "ordinary held-out norm floor")
                held_count += 1
            for e in (data["terms"][-1][0], data["terms"][-1][0] + data["n"]):
                _, f = full_basis(data, e)
                _, _, ratio = exact_norm(data, f)
                require(ratio.denominator == 1 and ratio >= 1, "ordinary full-basis norm floor")
                full_count += 1
    require((eligible, held_count, full_count) == (17, 121, 68), "native control coverage")
    cubic = field((3, 1, 1))
    e, q, _ = held_out(cubic, 2)
    require(e == 4 and q == [1, 0, 1], "cubic box is an actual held-out source family")
    xi = [Fraction(n, 5) for n in (19, 13, 11)]
    require(multiply_gamma(xi, 1, 2, 0, 2)
            == [Fraction(n, cubic["D"]) - v for n, v in zip(cubic["theta_numerator"], q)],
            "beta^4 times the displayed cubic quotient is Theta-Q")
    best = min(abs(Fraction(19, 5)**3 + 2*(Fraction(13, 5)-u)**3
                   + 4*(Fraction(11, 5)-v)**3 - 6*Fraction(19, 5)*(Fraction(13, 5)-u)*(Fraction(11, 5)-v))
               for u in range(-32, 33) for v in range(-32, 33))
    require(best == Fraction(11, 5), "4225-point cubic box, not an infinite-family claim")
    print("native jets: 5 paired certificates, 4 long bounds, 121 held-out and 68 full-basis controls", flush=True)


if __name__ == "__main__":
    main()
