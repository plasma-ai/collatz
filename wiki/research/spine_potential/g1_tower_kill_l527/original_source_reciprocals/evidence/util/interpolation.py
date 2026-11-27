"""Divided differences, denominators, and the original two-row calculation."""

from fractions import Fraction as F
from math import gcd, lcm, prod
from .arithmetic import egcd, minimize_one_parameter, outside, val
from .checking import require

def lattice_test(fixture):
    a = fixture["multiplier"]
    raw = fixture["banks"][:3]
    valuations = [val(m, a) for m in raw]
    n = [m // a**w for m, w in zip(raw, valuations)]
    e = [s - w for s, w in zip(fixture["S"][:3], valuations)]
    require(e[0] == 0 and e[0] <= e[1] <= e[2], 'interpolation.lattice_test: e[0] == 0 and e[0] <= e[1] <= e[2]')
    p, q = (2**k for k in fixture["K"][:2])
    aa, bb = a**(e[1] - e[0]), a**(e[2] - e[1])
    c0, c1 = p * n[1] - aa * n[0], q * n[2] - bb * n[1]
    require(c0 > 0 and c1 > 0 and (gcd(c0 * c1, 2 * a) == 1), 'interpolation.lattice_test: c0 > 0 and c1 > 0 and (gcd(c0 * c1, 2 * a) == 1)')
    c02 = bb * c0 + p * c1
    t, g = gcd(c0, c1), gcd(*n)
    divisor = t // g
    require(gcd(q * c0, c02) == t, 'interpolation.lattice_test: gcd(q * c0, c02) == t')
    gg, u, v = egcd(q * c0 // t, c02 // t)
    require(gg == 1, 'interpolation.lattice_test: gg == 1')
    b1, b2 = -(n[0] // g) * u, -(n[0] // g) * v
    top = divisor - aa * q * b1 - aa * bb * b2
    require(top % (p * q) == 0, 'interpolation.lattice_test: top % (p * q) == 0')
    base = [top // (p * q), b1, b2]
    zero = [-aa * c1 // t, c02 // t, -q * c0 // t]
    b = minimize_one_parameter(base, zero, [abs(x) for x in n])
    c = [x * y for x, y in zip(n, b)]
    lam = [F(a**ee, 2**nn) for ee, nn in zip(e, fixture["N"][:3])]
    image = sum((x * y for x, y in zip(b, lam)), F(0))
    require(sum(c) == 0, 'interpolation.lattice_test: sum(c) == 0')
    require(image == F(divisor, p * q), 'interpolation.lattice_test: image == F(divisor, p * q)')
    require(sum((x * y for x, y in zip(zero, lam)), F(0)) == 0, 'interpolation.lattice_test: sum((x * y for x, y in zip(zero, lam)), F(0)) == 0')
    require(sum((x * y for x, y in zip(zero, n))) == 0, 'interpolation.lattice_test: sum((x * y for x, y in zip(zero, n))) == 0')
    require(p * q * n[0] * image == -(q * c0 * b[1] + c02 * b[2]), 'interpolation.lattice_test: p * q * n[0] * image == -(q * c0 * b[1] + c02 * b[2])')
    require(outside(image.denominator, a) == 1, 'interpolation.lattice_test: outside(image.denominator, a) == 1')
    return dict(n=n, P=p, Q=q, A=aa, B=bb, C0=c0, C1=c1, C02=c02,
                t=t, g=g, b=b, residues=c, primitive_zero=zero,
                image=str(image), b_max_bits=max(abs(x).bit_length() for x in b),
                residue_max_bits=max(abs(x).bit_length() for x in c))


def test(f):
    qs, m = f["Q"], f["M"]
    k = len(qs) - 1
    h = lcm(*(q.denominator for q in qs))
    av = [int(h * q) for q in qs]
    pp = [prod(av[i] - av[j] for j in range(k + 1) if j != i) for i in range(k + 1)]
    v = lcm(*(abs(p) for p in pp))
    cc = [v // p for p in pp]
    require(gcd(*(abs(c) for c in cc)) == 1, 'interpolation.test: gcd(*(abs(c) for c in cc)) == 1')
    for r in range(k):
        require(sum((F(c) * q ** r for c, q in zip(cc, qs))) == 0, 'interpolation.test: sum((F(c) * q ** r for c, q in zip(cc, qs))) == 0')
    rr = [1 / (m + q) for q in qs]
    value = sum((c * r for c, r in zip(cc, rr)), F(0))
    exact = F((-1)**k * v, h**k) / prod(m + q for q in qs)
    require(value == exact and value != 0, 'interpolation.test: value == exact and value != 0')
    require(val(cc[0], 2) == sum(f['N'][1:-1]), "interpolation.test: val(cc[0], 2) == sum(f['N'][1:-1])")
    require(val(value.denominator, 2) == f['N'][-1], "interpolation.test: val(value.denominator, 2) == f['N'][-1]")
    for i in range(k + 1):
        for j in range(i + 1, k + 1):
            diff = qs[j] - qs[i]
            require(val(diff.numerator, 2) == f['N'][i], "interpolation.test: val(diff.numerator, 2) == f['N'][i]")
    normalized_banks = [abs(x) // f["multiplier"]**val(x, f["multiplier"]) for x in f["banks"]]
    bank_product = prod(normalized_banks)
    dout = outside(value.denominator, f["multiplier"])
    require(dout == bank_product // gcd(bank_product, v), 'interpolation.test: dout == bank_product // gcd(bank_product, v)')
    guard_coefficients = [c * (a + h) for c, a in zip(cc, av)]
    guard_value = sum((c * r for c, r in zip(guard_coefficients, rr)), F(0))
    require(guard_value == h * (1 - m) * value, 'interpolation.test: guard_value == h * (1 - m) * value')
    # The divided-difference Loewner matrix has rank one, exactly.
    kernel = [[(rr[i] - rr[j]) / (qs[j] - qs[i]) for j in (2, 3)] for i in (0, 1)]
    require(kernel[0][0] * kernel[1][1] - kernel[0][1] * kernel[1][0] == 0, 'interpolation.test: kernel[0][0] * kernel[1][1] - kernel[0][1] * kernel[1][0] == 0')
    if m > 0:
        ratio = qs[1] / (m + qs[1])
        lower = F(2**sum(f["N"][1:-1]), m) * ratio**k
        require(abs(value) >= lower > 0, 'interpolation.test: abs(value) >= lower > 0')
        det = 1 / ((m + qs[0]) * (m + 1 + qs[1])) - 1 / ((m + qs[1]) * (m + 1 + qs[0]))
        require(det == (qs[1] - qs[0]) / prod((m + shift + q for shift in (0, 1) for q in qs[:2])), 'interpolation.test: det == (qs[1] - qs[0]) / prod((m + shift + q for shift in (0, 1) for q in qs[:2]))')
        require(det > 0, 'interpolation.test: det > 0')
    record = dict(name=f["name"], M=m, N=f["N"], S=f["S"],
                  coefficient_bits=[abs(c).bit_length() for c in cc],
                  coefficient0_v2=val(cc[0], 2), value_numerator_bits=abs(value.numerator).bit_length(),
                  value_denominator_bits=value.denominator.bit_length(),
                  outside_denominator_bits=dout.bit_length(), bank_lcm_bits=lcm(*normalized_banks).bit_length(),
                  outside_equals_lcm=dout == lcm(*normalized_banks),
                  source_one_guard_zero=guard_value == 0,
                  lattice=lattice_test(f))
    if f["name"] in ("unit", "seed_seven", "minus_cycle", "five_cycle"):
        record.update(coefficients=cc, barycentric_value=str(value))
    return record


def run(fixtures):
    # Match the commissioned core word literally: 0=E, 1=O.
    expected_core = "0010011001001000000".translate(str.maketrans("01", "EO"))
    require(expected_core == 'EEOEEOOEEOEEOEEEEEE', "interpolation.run: expected_core == 'EEOEEOOEEOEEOEEEEEE'")
    require(fixtures[0]['M'] == 497502103, "interpolation.run: fixtures[0]['M'] == 497502103")
    require(fixtures[2]['M'] == 162657483236542321863490658886224282742037, "interpolation.run: fixtures[2]['M'] == 162657483236542321863490658886224282742037")
    require(fixtures[1]['A'] == [26269505, 170706760005817, 910983925888773026417], "interpolation.run: fixtures[1]['A'] == [26269505, 170706760005817, 910983925888773026417]")
    require(fixtures[2]['A'] == [3 ** 12] * 3, "interpolation.run: fixtures[2]['A'] == [3 ** 12] * 3")
    require(F(9 * (8 * fixtures[3]['M'] - 1 - 7), 4096) == 0, "interpolation.run: F(9 * (8 * fixtures[3]['M'] - 1 - 7), 4096) == 0")
    x = 5
    for expected in (7, 10, 5):
        x = (3 * x - 1) // 2 if x % 2 else x // 2
        require(x == expected, 'interpolation.run: x == expected')
    return [test(f) for f in fixtures]
