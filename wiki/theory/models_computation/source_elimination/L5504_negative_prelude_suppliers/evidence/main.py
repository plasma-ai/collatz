"""Exact original-label tests for negative-prelude suppliers."""

from collections import Counter
from fractions import Fraction

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
X0 = 2845774708859980
C = 2**64 + 51079351815574102148
W = "OOE" * 12 + "EOEO" + "O" * 6 + "EOEOEOEEO"
ENTRY = W + "EOEO" + "OOO" + "EO"
SHORT = "OOEEOOOOEOEEEE"
MIXED = ("OOEEOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOEEEOOOOEOOOE"
         "OEOEEEOOOOOEEEEEOOEOE")


def check(ok, name):
    if not CHECKER.check(name, bool(ok)):
        raise RuntimeError(name)


def step(x, multiplier=3, offset=1):
    return (multiplier * x + offset) // 2 if x % 2 else x // 2


def rational_step(x):
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2


def rank(x):
    check(x > 0, "positive rank input")
    while x % 2 == 0:
        x //= 2
    x += 1
    while x % 3 == 0:
        x = x // 3 * 2
    return x


def walk(x, word):
    path = [x]
    for letter in word:
        check((x % 2 == 1) == (letter == "O"), "native positive word")
        x = step(x)
        check(x > 0, "positive path")
        path.append(x)
    return path


def rational_walk(x, word):
    path = [x]
    for letter in word:
        check(x.denominator % 2 == 1 and
              (x.numerator % 2 == 1) == (letter == "O"), "native rational word")
        x = rational_step(x)
        path.append(x)
    return path


def original_class(h):
    return (3**7 * X0 - 295) * pow(2, -h-9, 3**40) % 3**40


def original_from_vp(h, vp):
    num = 2**(h+9) * vp + 295 - 3**7 * X0
    check(num % 3**40 == 0 and num >= 0 and vp % 2 and vp % 3,
          "positive original congruence")
    j = num // 3**40
    n = 2**36 * (805175 + 3 * 2**19 * j) - 5
    check(rank(n) == n+1 and
          3**40 * (n+1) == 3 * 2**(h+64) * vp - C, "original threshold")
    check(walk(n, ENTRY)[-1] == 27 * 2**h * vp - 7, "original interface")
    return n


def lift_binary(h, beta, precision, lift=0):
    modulus = 2**(precision+1)
    b = (beta.numerator * pow(beta.denominator, -1, modulus) + 2**precision) % modulus
    a = original_class(h)
    vp = a + 3**40 * ((b-a) * pow(3**40, -1, modulus) % modulus)
    vp += lift * modulus * 3**40
    while vp <= beta:
        vp += modulus * 3**40
    delta = Fraction(vp) - beta
    check(delta > 0 and (delta / 2**precision).numerator % 2 == 1 and
          (delta / 2**precision).denominator % 2 == 1, "exact binary precision")
    return vp


def log_two(target, q):
    exponent = 0 if target % 3 == 1 else 1
    order = 2
    for level in range(2, q+1):
        choices = [exponent + j*order for j in range(3)
                   if pow(2, exponent+j*order, 3**level) == target % 3**level]
        check(len(choices) == 1, "unique ternary exponent lift")
        exponent = choices[0]
        order *= 3
    check(pow(2, exponent, 3**q) == target % 3**q, "lifted exponent")
    return exponent, order


def compile_center(h, beta):
    d = beta.denominator
    q0 = 0
    while d % 3 == 0:
        q0 += 1
        d //= 3
    q = max(1, q0)
    k = (d-1).bit_length()
    j = beta.numerator * pow(3, -q0, 2**k) % 2**k if k else 0
    alpha = 2**h * (d*beta-j) / 2**k
    a = int(alpha * 3**q)
    check(alpha * 3**q == a, "cleared odd denominator")
    c = next(c for c in (1, 2) if (1-c*a*pow(2, -q, 3)) % 3)
    target = (1-c*a*pow(2, -q, 3**q)) % 3**q
    e, order = log_two(target, q)
    if e < q+2:
        e += ((q+2-e+order-1)//order)*order
    w_class = (d*original_class(h)-j)*pow(2, -k, 3) % 3
    while True:
        xi = Fraction(2**q*(1-2**e), 3**q)-1
        b = c*alpha-xi
        check(b.denominator == 1, "integral label offset")
        b = int(b)
        if b >= 1 and b % 3 != (c*pow(2, h, 3)*w_class+1) % 3:
            return d, q, k, j, c, e, b, xi
        e += order


def construction_panel():
    h = 72
    count = 0
    for d in (1, 5, 17, 37, 2**75+5):
        for q0 in range(0, 7):
            for p in (1, 7):
                beta = Fraction(p, d*3**q0)
                dd, q, k, j, c, e, b, xi = compile_center(h, beta)
                precision = max(k+1, k+q+e+1-h)
                vp = lift_binary(h, beta, precision)
                n = original_from_vp(h, vp)
                numerator = dd*vp-j
                check(numerator % 2**k == 0, "binary cofactor integrality")
                m = c*2**h*(numerator//2**k)-b
                word = "O"*q + "E"*e
                check(rational_walk(xi, word)[-1] == -1, "negative preimage endpoint")
                y = walk(m, word)[-1]
                expected = Fraction(c*dd*3**q*2**h, 2**(k+q+e))*(vp-beta)
                check(y+1 == expected and y % 2 == 1, "positive endpoint formula")
                check(rank(m) == m+1 < n+1 and 2*rank(y) < rank(m),
                      "original eligibility and strict rank contraction")
                count += 1
    check(count == 70, "complete constructor panel")


def packet_original(r, height, lift):
    h = 3*r
    g = 2*r+6
    modulus = 3**(g+40)
    k = ((3**g*original_class(h)-71)*pow(2, -3*height-4, modulus)) % modulus
    k += modulus*((1-k)*pow(modulus, -1, 8) % 8) + 8*modulus*lift
    vp = (2**(3*height+4)*k+71)//3**g
    check(3**g*vp == 2**(3*height+4)*k+71 and k % 8 == 1 and k % 3,
          "exact one-block guard")
    return original_from_vp(h, vp), vp, k


def signed_boundary(source, companion, n, m):
    occupation = Counter(source[:-1])
    occupation.subtract(companion[:-1])
    boundary = Counter(occupation)
    for x, coefficient in occupation.items():
        boundary[step(x)] -= coefficient
    expected = Counter({n: 1})
    expected[m] -= 1
    expected[source[-1]] -= 1
    expected[companion[-1]] += 1
    check({x: c for x, c in boundary.items() if c} ==
          {x: c for x, c in expected.items() if c}, "uncancelled signed terminal flux")
    check(sum(map(abs, occupation.values())) <= len(source)+len(companion)-2,
          "occupation cost without deleting original mass")


def one_block_panel():
    count = 0
    for r in (24, 25, 40, 64):
        h = 3*r
        for height in (8, 9, 12, 13, 16, 24, 32, 64, 128):
            for lift in (0, 1):
                n, vp, k = packet_original(r, height, lift)
                z = 3**(2*r+3)*vp
                m = 2**(h+1)*vp-7
                m9 = 3*2**h*vp-9
                source = walk(n, ENTRY + "OEO"*r + "EOOO" + "OOE"*height + "EE")
                comp = walk(m, "OEO"*r + "O" + SHORT + "O"*(3*height-10))
                comp9 = walk(m9, "OOOEEOE" + "OOE"*(r-3) + "OO" + SHORT)
                check(comp[h+15] == comp9[-1] == 9*2**(3*height-10)*k-1,
                      "same-phase companion relay at unequal clocks")
                check(rank(m) < rank(m9) < n+1 and rank(m) == m+1,
                      "strictly smaller relay label")
                check(source[64+h] == z-7 and source[64+h+28]+4 == comp[h+29],
                      "start of protected comparison")
                check(all(source[64+h+t] <= comp[h+t+1] for t in range(28, 3*height+5)),
                      "complete protected interval with actual clock lag")
                check(source[-3] == 9**height*k-5 and comp[-1] == 3**(3*height-8)*k-1,
                      "complete outward interface")
                check(min(map(rank, source)) == n+1, "all source ranks remain unpaid")
                signed_boundary(source[:-2], comp, n, m)
                check(len(source[:-2])+len(comp)-2 == 73+2*h+6*height,
                      "exact unweighted occupation length")
                count += 1
    check(count == 72, "complete one-block panel")


def mixed_panel():
    h = 72
    beta = Fraction(317, 17*3**53)
    sigma = 27*2**h*beta-7
    source_center = rational_walk(sigma, "OEO"*24 + "EOOO")[-1]
    check(source_center == Fraction(-101, 17) and
          rational_walk(source_center, "OOEOEO")[-1] == source_center,
          "mixed rational cycle")
    check(len(MIXED) == 88 and MIXED.count("O") == 53 and
          rational_walk(17*2**67*beta-45, MIXED)[-1] == -1,
          "efficient denominator-clearing negative prelude")
    count = 0
    for precision in (51, 52, 64, 96, 128, 192, 256):
        for lift in (0, 1):
            vp = lift_binary(h, beta, precision, lift)
            n = original_from_vp(h, vp)
            m = 17*2**67*vp-45
            horizon = 67+precision
            src = walk(n, ENTRY)
            cp = [m]
            for _ in range(horizon):
                src.append(step(src[-1]))
                cp.append(step(cp[-1]))
            check(cp[88]+1 == (17*3**53*vp-317)//2**21,
                  "mixed endpoint formula")
            check(rank(m) == m+1 < n+1 and 2*rank(cp[88]) < rank(m),
                  "mixed original and current rank comparison")
            check(all(src[64+t] <= cp[t] for t in range(118, horizon+1)),
                  "mixed protected interval")
            check(min(map(rank, src)) == n+1, "mixed source remains unpaid")
            count += 1
    check(count == 14, "complete mixed panel")


def until_one(n):
    out = [n]
    while out[-1] != 1 and len(out) < 2000:
        out.append(step(out[-1]))
    check(out[-1] == 1, "finite witness companion orbit")
    return out


def failure_witnesses():
    vp = 1620954786024387130579
    n = original_from_vp(72, vp)
    u = 3*2**72*vp-1
    comp = until_one(u-4)
    src = [n]
    for _ in range(158):
        src.append(step(src[-1]))
    check(n == 34843468249264925165531586458147249583030267 and
          len(comp)-1 == 764 and
          max(comp) == 775786786017590012627911676572315500928896104,
          "all-clock fixed-companion maximum")
    check(src[137] == 1745520268539577528412801272287709877090016253 and
          src[137] % 2 and src[137] > max(comp) and
          min(map(rank, src[:-1])) == n+1 and rank(src[-1]) < n+1,
          "unpaid failure at every companion clock")
    vp = 112956565492503541415
    n = original_from_vp(75, vp)
    u = 3*2**75*vp-1
    comps = [until_one(u-4), until_one(3*u+2)]
    src = [n]
    for _ in range(285):
        src.append(step(src[-1]))
    for lag, t in ((0, 250), (2, 253), (8, 268)):
        ceiling = max(cp[t-64+j] for cp in comps for j in range(-lag, lag+1))
        check(src[t] % 2 and src[t] > ceiling, "two-companion clock-window failure")
    check(min(map(rank, src[:-1])) == n+1 and rank(src[-1]) < n+1,
          "clock-window failures precede original rank payment")


def controls():
    cycles = [(3, -1, [5, 7, 10]),
              (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
              (5, 1, [13, 33, 83, 208, 104, 52, 26]),
              (5, 1, [17, 43, 108, 54, 27, 68, 34])]
    n = original_from_vp(72, 1620954786024387130579)
    for multiplier, offset, cycle in cycles:
        check([step(x, multiplier, offset) for x in cycle] == cycle[1:]+cycle[:1],
              "complete native control cycle")
        mass = {x: Fraction(1, (x+1)**2) for x in cycle}
        moved = {step(x, multiplier, offset): a for x, a in mass.items()}
        check(set(moved) == set(cycle) and sum(moved.values()) == sum(mass.values()) > 0,
              "positive control mass preserved")
        check(n % 4 == 3 and step(n, multiplier, offset) % 2 == 0,
              "control fails literal original OO entry")


def bounded_compiler_panel():
    # A diagnostic for a proposed stronger compiler, not an all-q premise.
    for q in range(1, 11):
        modulus, base = 3**(q+1), 3**q
        numerators = {-(2**(e+1)+1) % modulus for e in (3, 5, 7)}
        for j in range(1, q):
            numerators = {(2**(a+1)*p-3**j) % modulus
                          for p in numerators for a in range(1, 6)}
        lifts = Counter(p % base for p in numerators)
        failures = [p for p in range(base) if p % 3 and
                    max(lifts[p], lifts[2*p % base]) < 2]
        check(failures == ([2] if q == 2 else []), "finite bounded-word lift criterion")
    numerators = {-5 % 81}
    for j in range(1, 4):
        numerators = {(2**(a+1)*p-3**j) % 81
                      for p in numerators for a in range(4)}
    covered = numerators | {2*p % 81 for p in numerators}
    check([p for p in range(81) if p % 3 and p not in covered] == [5, 10, 43, 68],
          "narrow compiler counterexample")
    check(rank(21) == 22 and rank(85) == 86 and
          walk(21, "O" + "E"*5)[-1] == walk(85, "O" + "E"*7)[-1] == 1,
          "within-word contraction is not across-switch decrease")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check(24*(2**64-3**40) > C and 3**90 > 2**142, "universal original bounds")
    check(17*(2**88-2*3**53) > 44*2**21-634, "mixed rank contraction base")
    construction_panel()
    one_block_panel()
    mixed_panel()
    failure_witnesses()
    controls()
    bounded_compiler_panel()
    return CHECKER.finish()


if __name__ == "__main__":
    raise SystemExit(main())
