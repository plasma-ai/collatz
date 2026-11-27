"""Exact binary block lifts, complete primitive prices and root deletion.

The census uses every binary word of lengths 1..12 for GE and 1..6 for
the other two languages. Each finite word has its own positive realizer;
no common infinite source or cofinal useful-height estimate is inferred.
"""
from __future__ import annotations

import math
from fractions import Fraction as F
from itertools import product

from flint import fmpq, fmpq_poly, fmpz_mat

from .checks import require

ALPHABETS = (
    ("9/8", "110", "101", 5, 2, 1),
    ("243/128", "1110110", "1101110", 251, 36, 2),
    ("2187/2048", "11110111000", "11110110100", 2363, 128, 7),
)


def rat(x: object) -> F:
    """Convert an exact scalar without floating arithmetic."""
    return F(str(x))


def coefficient(x: object) -> fmpq:
    """Convert one exact coefficient to FLINT."""
    value = rat(x)
    return fmpq(value.numerator, value.denominator)


def Poly(values: list) -> fmpq_poly:
    """Build an exact polynomial from the stated coefficients."""
    return fmpq_poly([coefficient(x) for x in values])


def norm(a: fmpq_poly, x: int | F) -> F:
    """Compute the entire weighted coefficient norm."""
    return sum(abs(rat(v)) * x**i for i, v in enumerate(a.coeffs()))


def geometric(z: fmpq_poly, length: int) -> fmpq_poly:
    """Return the complete finite geometric polynomial."""
    out, power = Poly([0]), Poly([1])
    for _ in range(length):
        out += power
        power *= z
    return out


def substitute(a: fmpq_poly, ell: int, p: int) -> fmpq_poly:
    """Substitute X^ell/p without dropping any denominator."""
    out = [F(0)] * max(1, ell * max(0, a.degree()) + 1)
    for i, value in enumerate(a.coeffs()):
        out[ell * i] = rat(value) / p**i
    return Poly([str(x) for x in out])


def correction(word: list[int], multiplier: int = 3, increment: int = 1) -> fmpq_poly:
    """Rebuild each literal odd contribution."""
    odds = 0
    values = []
    for e in word:
        odds += e
        values.append(str(F(increment * e, multiplier**odds)))
    return Poly(values)


def primitive(values: tuple[F, F]) -> tuple | None:
    """Clear both evaluated coordinates and refund their entire gcd."""
    den = math.lcm(*(x.denominator for x in values))
    raw = [int(den * x) for x in values]
    content = math.gcd(*raw)
    if not content:
        return None
    return tuple(x // content for x in raw), F(den, content)


def original(word: list[int], p: int, q: int, c0: int, delta: int) -> tuple[int, int]:
    """Choose a positive ordinary realizer in the required native chart."""
    c = p - q
    modulus = q ** len(word)
    residue = -c * sum(e * q**i * pow(p, -i - 1, modulus)
                       for i, e in enumerate(word)) % modulus
    target = c0 * pow(delta, -1, c) % c if c > 1 else 0
    y = residue + ((target - residue) * pow(modulus, -1, c) % c) * modulus if c > 1 else residue
    while delta * y <= c0:
        y += c * modulus
    n = (delta * y - c0) // c
    require("positive unchanged chart original", n > 0 and c * n + c0 == delta * y)
    return n, y


def contacts(word: list[int]) -> list[tuple[fmpq_poly, fmpq_poly]]:
    """Construct the saturated finite integer macro contact module."""
    k, d = len(word), len(word) // 2
    width = k - d - 1
    if width:
        matrix = fmpz_mat([[word[j - i] if j >= i else 0
                            for j in range(d + 1, k)] for i in range(d + 1)])
        h, u = matrix.hnf(transform=True)
        require("saturated finite kernel", h == u * matrix and abs(int(u.det())) == 1)
        heads = [[int(u[i, j]) for j in range(d + 1)]
                 for i in range(d + 1) if all(h[i, j] == 0 for j in range(width))]
    else:
        heads = [[int(i == j) for j in range(d + 1)] for i in range(d + 1)]
    series = Poly(word)
    out = []
    for head in heads:
        a = Poly(head)
        ap = a * series
        pp = Poly(ap.coeffs()[:d + 1])
        require("macro polynomial contact", all((ap - pp)[i] == 0 for i in range(k)))
        out.append((a, pp))
    return out


def check_lift(n: int, word: list[int], alphabet: tuple, a: fmpq_poly,
               pp: fmpq_poly, height: int, length: int, check_native: bool = True) -> dict:
    """Check one complete literal lift, primitive bill and root repair."""
    _, w0, w1, c0, delta, shift = alphabet
    ell, p, q = len(w0), 3 ** w0.count("1"), 2 ** len(w0)
    c, beta = p - q, F(q, p)
    z = substitute(Poly([0, 1]), ell, p)
    u = correction([int(e) for e in w0])
    v = correction([int(e) for e in w1]) - u
    series = Poly(word)
    native_word = [int(e) for digit in word for e in (w1 if digit else w0)]
    native = correction(native_word)
    require("exact block substitution", native == u * geometric(z, len(word)) + v * substitute(series, ell, p))
    require("positive block and adjacent swap", rat(u(2)) == F(c0, p)
            and rat(v(2)) == F(delta, p)
            and v == Poly([0] * shift + [str(-F(delta, p * 2**shift)), str(F(delta, p * 2**shift))]))
    if check_native:
        x = n
        for e in native_word:
            require("literal source and every parity", x > 0 and x % 2 == e)
            x = (3 * x + 1) // 2 if e else x // 2
        require("whole ordinary endpoint", n + rat(native(2)) == F(2 ** len(native_word) * x, 3 ** sum(native_word)))

    aa, psub = substitute(a, ell, p), substitute(pp, ell, p)
    ss, tt = geometric(z, height), geometric(Poly([0, 1]), length)
    head = tt * (1 - z**height) * aa
    low = tt * u * ss * aa + tt * (1 - z**height) * v * psub
    error = tt * ((1 - z**height) * v * substitute(a * series - pp, ell, p)
                  - u * ss * aa * z ** len(word))
    require("complete finite remainder", head * native - low == error)
    precision = ell * len(word)
    require("native high contact", all(error[i] == 0 for i in range(precision)))
    degree_bound = ell * (max(a.degree(), pp.degree(), 0) + height) + length + shift
    require("full degree cost", max(head.degree(), low.degree()) <= degree_bound)

    av, pv = rat(substitute(a, ell, p)(2)), rat(psub(2))
    pair = (c * av, c0 * av + F(delta * c, p) * pv)
    scale = rat(tt(2)) * rat(ss(2)) / p
    image = (rat(head(2)), rat(low(2)))
    require("entire original affine image", image == tuple(scale * x for x in pair))
    macro = (c * n + c0) * norm(a, beta) + F(delta * c, p) * norm(pp, beta)
    native_bill = n * norm(head, 2) + norm(low, 2)
    inflation = (1 + beta**height) / (1 - beta**height) * F(2**length + 1, 2**length - 1)
    require("uniform complete coefficient price", native_bill <= scale * inflation * macro)
    primitive_macro, primitive_native = primitive(pair), primitive(image)
    require("same zero image", (primitive_macro is None) == (primitive_native is None))
    if primitive_macro is None:
        return {"zero_image": True}
    primitive_pair, refund = primitive_macro
    require("same primitive affine pair", primitive_native[0] == primitive_pair)
    require("same fully refunded bill inequality",
            primitive_native[1] * native_bill <= inflation * refund * macro)
    value = primitive_pair[0] * n + primitive_pair[1]
    result = {"source": str(n), "precision": precision, "degree": max(head.degree(), low.degree()),
              "primitive_pair": list(map(str, primitive_pair)), "value": str(value),
              "inflation_bound": str(inflation), "paid_macro": str(refund * macro),
              "paid_native": str(primitive_native[1] * native_bill)}
    all_coeffs = [rat(vv) for vv in head.coeffs() + low.coeffs()]
    clearing = math.lcm(*(vv.denominator for vv in all_coeffs))
    rawpair = [int(clearing * x) for x in image]
    gcd = math.gcd(*rawpair)
    require("full coefficient clearing and content", clearing % 2 == 1
            and tuple(x // gcd for x in rawpair) == primitive_pair)
    rawvalue = n * rawpair[0] + rawpair[1]
    require("literal raw conductor", rawvalue % 2**precision == 0)
    if value:
        conductor = (abs(value) & -abs(value)).bit_length() - 1
        odd = abs(value) // 2**conductor
        require("full odd endpoint and price", odd % 2 == 1
                and primitive_native[1] * native_bill >= abs(value))
        result.update(K=conductor, odd_endpoint=str(odd), clearing=str(clearing), content=str(gcd))

    require("surviving positive-root factor", divmod(head, 1 - z)[1] == 0)
    hv = abs(rat(head(2)))
    if hv:
        blocks = (head.degree() + ell - 1) // ell
        upper_root_power = F(p, q) ** blocks
        require("exact rational consequence of root barrier",
                norm(head, 2) * (upper_root_power - 1) >= hv * (upper_root_power + 1))
    polynomial_content = head.gcd(low)
    reduced_head = head // polynomial_content
    require("complete polynomial division still retains the root", divmod(reduced_head, 1 - z)[1] == 0)
    reduced_value = abs(rat(reduced_head(2)))
    if reduced_value:
        blocks = (reduced_head.degree() + ell - 1) // ell
        upper_root_power = F(p, q) ** blocks
        require("root barrier after full polynomial content",
                norm(reduced_head, 2) * (upper_root_power - 1)
                >= reduced_value * (upper_root_power + 1))

    # Best literal finite repair of the rational background, without 1-z.
    quotient, remainder = divmod(a, Poly([1, -1]))
    require("background division", remainder == Poly([rat(a(1))]))
    repaired_head = aa
    repaired_low = u * substitute(quotient, ell, p) + v * psub + a(1) * u * geometric(z, len(word))
    repaired_error = v * substitute(a * series - pp, ell, p) - u * substitute(quotient, ell, p) * z ** len(word)
    require("root deletion complete remainder", repaired_head * native - repaired_low == repaired_error)
    expected_value = F(delta, c) * (F(c * n + c0, delta) * av + F(c, p) * pv) - F(c0, c) * rat(a(1)) * beta ** len(word)
    require("root deletion retains terminal bank", n * rat(repaired_head(2)) + rat(repaired_low(2)) == expected_value)
    result["root_deleted_degree"] = max(repaired_head.degree(), repaired_low.degree())
    result["terminal_bank"] = str(F(c0, c) * rat(a(1)) * beta ** len(word))
    if a(1) != 0:
        extended = correction(native_word + [int(e) for e in w0])
        extended_error = repaired_head * extended - repaired_low
        require("next native coefficient prevents extra precision",
                extended_error[precision] == a(1) * u[0] / p ** len(word)
                and extended_error[precision] != 0)
        if len(word) >= max(a.degree(), pp.degree()) + 2:
            actual_degree = ell * (len(word) - 1) + u.degree()
            width = precision - actual_degree - 1
            require("root deletion fills almost the entire degree", repaired_low.degree() == actual_degree)
            require("root deletion loses the actual nonzero-window guard",
                    width > 0 and any(not any(native_word[s:s + width])
                                      for s in range(1, actual_degree + 2)))
            result["repair_guard_fails"] = True
    return result


def cycle_controls() -> list[dict]:
    """Retain all four exact cycle endpoints and the failing hypotheses."""
    rows = []
    for n, multiplier, increment in ((5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1)):
        x, word = n, []
        while not word or x != n:
            require("bounded named cycle replay", len(word) < 32)
            e = x % 2
            word.append(e)
            x = (multiplier * x + increment) // 2 if e else x // 2
        p, q = multiplier ** sum(word), 2 ** len(word)
        e = correction(word, multiplier, increment)
        require("cycle zero with its actual sign and ratio", n * (1 - F(q, p)) + rat(e(2)) == 0)
        require("specific failed positive-growth hypothesis", (increment < 0 and p > q) or (increment > 0 and p < q))
        rows.append({"source": n, "multiplier": multiplier, "increment": increment,
                     "word": word, "p": p, "q": q})
    return rows


def pole_mix(n: int, word: list[int], alphabet: tuple,
             pairs: list[tuple[fmpq_poly, fmpq_poly]]) -> dict | None:
    """Test two-contact pole cancellation with its entire division price."""
    if len(word) % 2 or len(pairs) != 2:
        return None
    (a0, p0), (a1, p1) = pairs
    determinant = a0 * p1 - a1 * p0
    kappa = determinant[len(word)]
    if not kappa or int(kappa) % 2 == 0:
        return None
    require("complete odd normal determinant", determinant == Poly([0] * len(word) + [kappa]))
    _, w0, w1, _, _, _ = alphabet
    ell, p, q = len(w0), 3 ** w0.count("1"), 2 ** len(w0)
    z = substitute(Poly([0, 1]), ell, p)
    qq = 1 - z
    u = correction([int(e) for e in w0])
    v = correction([int(e) for e in w1]) - u
    k = len(word)

    def residue(a: fmpq_poly, pp: fmpq_poly) -> fmpq_poly:
        row = (u * a(1) + qq * (u * (k * a(1) - a.derivative()(1)) + v * pp(1))) / kappa
        ceiling = (rat(u(2)) * abs(rat(a(1)))
                   + (1 + F(q, p)) * (rat(u(2)) * (k * abs(rat(a(1))) + abs(rat(a.derivative()(1))))
                                      + norm(v, 2) * abs(rat(pp(1))))) / abs(rat(kappa))
        require("entire pole-value and derivative ceiling", norm(row, 2) <= ceiling)
        return row

    r0, r1 = residue(a1, p1), -residue(a0, p0)
    aa0, aa1 = substitute(a0, ell, p), substitute(a1, ell, p)
    b0, b1 = qq * aa0, qq * aa1
    c0 = u * aa0 + qq * v * substitute(p0, ell, p)
    c1 = u * aa1 + qq * v * substitute(p1, ell, p)
    combined_head, combined_low = r0 * b0 + r1 * b1, r0 * c0 + r1 * c1
    head, head_rem = divmod(combined_head, qq**2)
    low, low_rem = divmod(combined_low, qq**2)
    require("two-contact cancellation divides both complete polynomials", head_rem == low_rem == 0)
    require("mixed head escapes the positive root", divmod(head - v, qq)[1] == 0 and divmod(head, qq)[1] != 0)
    native_word = [int(e) for digit in word for e in (w1 if digit else w0)]
    native = correction(native_word)
    error = head * native - low
    require("root-free contact retains every high equation", all(error[i] == 0 for i in range(ell * k)))
    selection = 0
    if n * rat(head(2)) + rat(low(2)) == 0:
        for index, (base_head, base_low) in enumerate(((b0, c0), (b1, c1)), 1):
            if n * rat(base_head(2)) + rat(base_low(2)) != 0:
                head += base_head
                low += base_low
                selection = index
                break
        require("actual-source nonzero selection from the full pair", selection != 0)
    require("useful selection keeps the pole removed", divmod(head - v, qq)[1] == 0
            and all((head * native - low)[i] == 0 for i in range(ell * k)))
    degree = max(head.degree(), low.degree())
    require("root-free full degree cost", degree <= ell * (k // 2 + 1) + alphabet[-1] + 1)
    bill = n * norm(head, 2) + norm(low, 2)
    wb0, wb1 = n * norm(b0, 2) + norm(c0, 2), n * norm(b1, 2) + norm(c1, 2)
    upper = (norm(r0, 2) * wb0 + norm(r1, 2) * wb1) / (1 - F(q, p))**2
    if selection:
        upper += (wb0, wb1)[selection - 1]
    require("complete weighted division bound", bill <= upper)
    width = ell * k - degree - 1
    guarded = width > 0 and all(any(native_word[s:s + width]) for s in range(1, degree + 2))
    image = (rat(head(2)), rat(low(2)))
    prim = primitive(image)
    require("mixed original pair exists", prim is not None)
    pair, refund = prim
    value = pair[0] * n + pair[1]
    require("root-free selected form is nonzero at the unchanged source", value != 0)
    clearing = math.lcm(*(rat(x).denominator for x in head.coeffs() + low.coeffs()))
    raw_pair = [int(clearing * x) for x in image]
    content = math.gcd(*raw_pair)
    require("mixed contact keeps odd clearing and full original content",
            clearing % 2 == 1 and tuple(x // content for x in raw_pair) == pair
            and (n * raw_pair[0] + raw_pair[1]) % 2**(ell * k) == 0)
    result = {"N": str(n), "macro_length": k, "kappa": str(kappa),
              "degree": degree, "M": ell * k, "guarded": guarded,
              "selection": selection,
              "pair": list(map(str, pair)), "value": str(value),
              "paid": str(refund * bill), "upper": str(refund * upper),
              "pole_values": [[str(a(1)), str(a.derivative()(1)), str(pp(1))] for a, pp in pairs]}
    if value:
        valuation = (abs(value) & -abs(value)).bit_length() - 1
        require("mixed full price pays its actual value", refund * bill >= abs(value))
        result.update(K=valuation, odd=str(abs(value) // 2**valuation),
                      divisor_price=str(refund * bill / 2**valuation),
                      real_price=str(refund * bill / abs(value)))
    if head(2):
        result["head_ratio"] = str(norm(head, 2) / abs(rat(head(2))))
    return result


def positive_zero_controls() -> dict:
    """Retain all three positive zero fixtures and their full original charts."""
    alphabet = ALPHABETS[1]
    y = 173654016
    n = (36 * y - 251) // 115
    first = check_lift(n, [0, 0], alphabet, Poly([128, -243]), Poly([0]), 2, 3)
    require("first positive zero and its next residual", first.get("zero_image") and -243 * 0 + 128 * 1 == 128)
    gamma = [-21884509439, -10950369203, -1940841847, 12838803096,
             46344884148, 8292690286, 26805459550, 9230180655,
             -39356694626, -23297673840, 103093708, 36239570644, -14015085231]
    word = [int(e) for e in "111100000010110001"]
    v0 = 389961010600340513669297705657816
    n = 36 * v0 - 5
    z0 = n + 1
    p, q, c, teps = 243, 128, 115, -35848908916
    require("six exact constant carry moments",
            all(sum(gamma[i] * word[i + j] for i in range(13)) == teps for j in range(6)))
    src = sum(gamma[i] * p**i * q**(12 - i) for i in range(13))
    carry_v, carry_z = [0], [0]
    for i in range(12):
        carry_v.append(p * carry_v[-1] + q**i * (word[i] - 9))
        carry_z.append(p * carry_z[-1] + q**i * (136 + 36 * word[i]))
    aa = c * src
    bv = c * sum(gamma[i] * carry_v[i] * q**(12 - i) for i in range(13)) + (teps - 9 * sum(gamma)) * q**12
    bz = c * sum(gamma[i] * carry_z[i] * q**(12 - i) for i in range(13)) + (136 * sum(gamma) + 36 * teps) * q**12
    require("two original positive zero forms", aa != 0 and aa * v0 + bv == aa * z0 + bz == 0)
    pv = primitive((F(aa), F(5 * aa + 36 * bv)))
    pz = primitive((F(aa), F(aa + bz)))
    require("both full charts and contents give the same native zero", pv[0] == pz[0]
            and pv[0][0] * n + pv[0][1] == 0)
    differenced = Poly(gamma) * Poly([1, -1])
    a = Poly(list(reversed(differenced.coeffs())))
    product_poly = a * Poly(word)
    pp = Poly(product_poly.coeffs()[:13])
    require("constant-moment difference gives complete macro contact",
            all((product_poly - pp)[i] == 0 for i in range(18)))
    second = check_lift(n, word, alphabet, a, pp, 3, 6)
    require("smoothing preserves actual positive source zero", second["value"] == "0"
            and tuple(map(int, second["primitive_pair"])) == tuple(-x for x in pv[0]))
    return {"universal_image_zero": first, "two_chart_zero": second,
            "V0": str(v0), "zeta0": str(z0), "full_gcd_V": str(math.gcd(aa, bv)),
            "full_gcd_zeta": str(math.gcd(aa, bz))}


def run() -> dict:
    """Run the complete declared finite census and controls."""
    counts, samples, mixes, mixed_counts = {}, [], [], {}
    for alphabet in ALPHABETS:
        label, w0, _, c0, delta, _ = alphabet
        ell, p, q = len(w0), 3 ** w0.count("1"), 2 ** len(w0)
        count, maximum, nmix, nguard, nzero, nselected = 0, 12 if label == "243/128" else 6, 0, 0, 0, 0
        for k in range(1, maximum + 1):
            for word_tuple in product((0, 1), repeat=k):
                word = list(word_tuple)
                n, _ = original(word, p, q, c0, delta)
                pairs = contacts(word)
                require("nonempty finite contact module", bool(pairs))
                a, pp = next(((a, pp) for a, pp in pairs
                              if rat(substitute(a, ell, p)(2)) != 0), pairs[0])
                row = check_lift(n, word, alphabet, a, pp, 1, 1)
                require("census selected nonzero head image", not row.get("zero_image"))
                count += 1
                mixed = pole_mix(n, word, alphabet, pairs)
                if mixed is not None:
                    nmix += 1
                    nguard += mixed["guarded"]
                    nzero += mixed["value"] == "0"
                    nselected += mixed["selection"] != 0
                    if nmix <= 2 or (mixed["guarded"] and not any(r["alphabet"] == label and r["guarded"] for r in mixes)):
                        mixed.update(alphabet=label, word=word)
                        mixes.append(mixed)
                if k <= 2 or (k == maximum and word.count(1) in (0, 1, k)):
                    for height, length in ((2, 3), (3, 6)):
                        sample = check_lift(n, word, alphabet, a, pp, height, length, False)
                        sample.update(alphabet=label, word=word, H=height, t=length)
                        samples.append(sample)
        expected = 8190 if maximum == 12 else 126
        require("complete alphabet domain", count == expected)
        counts[label] = count
        expected_mix = {"9/8": (42, 35), "243/128": (2730, 2728), "2187/2048": (42, 40)}[label]
        require("complete odd-normal mixed domain", (nmix, nguard) == expected_mix and nzero == nselected == 0)
        mixed_counts[label] = {"odd_normal": nmix, "guarded": nguard, "zero_value": nzero,
                               "source_selection_additions": nselected}
        print(f"Block lifts: {label}, all {count} finite words and complete original bills.", flush=True)
    require("complete additional smoothing domain", len(samples) == 96)
    controls = cycle_controls()
    require("all four named cycle controls", len(controls) == 4)
    zeros = positive_zero_controls()
    fixed_word = [int(e) for e in "111100000010110001"]
    fixed_n = 36 * 389961010600340513669297705657816 - 5
    fixed_mixes = [row for k in range(2, 19, 2)
                   if (row := pole_mix(fixed_n, fixed_word[:k], ALPHABETS[1], contacts(fixed_word[:k]))) is not None]
    require("fixed positive original mixed orders", [r["macro_length"] for r in fixed_mixes] == [2, 6, 14, 18])
    last = fixed_mixes[-1]
    require("full fixed-original witness", last["M"] == 126 and last["degree"] == 71
            and last["guarded"] and last["K"] == 127
            and last["odd"] == "36165756221815513473499" and 2 < F(last["real_price"]) < 3)
    return {"counts": counts, "smooth_samples": samples, "cycles": controls, "positive_zeros": zeros,
            "mixed_counts": mixed_counts, "mixed_samples": mixes, "fixed_source_mixes": fixed_mixes}
