"""Uniform constructions and finite selector tests on complete words."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt

from core import compositions, need, numerator, ordinary_source, period


def prime(p):
    return p > 1 and all(p % q for q in range(2, isqrt(p) + 1))


def families():
    need(64 * 9**2 - 27 * 28**2 == -2**4 * 3**3 * 37, "three-letter sum resultant")
    need(4096 * 9**4 + 729 * 28**4 == 2**8 * 3**6 * 5 * 509,
         "three-letter difference resultant")
    need(prime(37) and prime(509), "three-letter residual primes")
    need(pow(2, 36, 37) == 1 and all(pow(2, k, 37) != 1 for k in (18, 12)),
         "order modulo 37")
    need(pow(2, 508, 509) == 1 and all(pow(2, k, 509) != 1 for k in (254, 4)),
         "order modulo 509")
    need(pow(2, 201, 509) * 28 % 509 == 9, "exceptional height class")
    need(512 * 27**2 - 81 * 212**2 == -2**4 * 3**4 * 2521,
         "four-letter sum resultant")
    need(512**2 * 27**4 + 81**2 * 212**4 == 2**8 * 3**8 * 25 * 17 * 73 * 257,
         "four-letter difference resultant")
    for p, power, sign in ((2521, 1260, -1), (17, 8, 1), (73, 9, 1), (257, 16, 1)):
        target = sign * 27 * pow(212, -1, p) % p
        need(prime(p) and pow(2, power, p) == 1 and pow(target, power, p) != 1,
             "incompatible power-of-two residue")

    counts = [0, 0]
    exceptional = []
    residual25 = []
    for H in range(3, 1025):
        B = 1 << H
        old = ordinary_source(H, [H + 2, 2, H + 2], {0, 3, 5})
        sd, md, f = old['qD'], old['qM'], old['f']
        need(37 % sd == 0 and 2545 % md == 0, "whole three-letter residuals")
        newgamma = [32, 40, 2 * H - 66] if md % 509 == 0 else [4, 3, 2 * H - 1]
        if md % 509 == 0:
            exceptional.append(H)
            need(H % 508 == 201 and sd == 1 and md == 509, "exceptional source class")
        new = ordinary_source(H, newgamma, {2}, f)
        need(new is not None, "same forcing clears both complete conductors")
        need(old['period'] == new['period'] == 12 and old['maximum'] > new['maximum'],
             "strict original rank decrease in three-letter family")
        need(old['S'][0] == f * (B + 1) * (28 * B + 9) // old['D'],
             "three-letter ordinary sum formula")
        need(F(old['W'][0], f * (B - 1)) == F(old['D'] * (28 * B - 9), old['M']),
             "three-letter signed formula")
        if H >= 4:
            need(min(new['literal']) >= 3 and new['maximum'] * 5 <= f < 4 * old['maximum'],
                 "three-letter maximum separation")
        else:
            need((f, old['maximum'], new['maximum']) == (13653891641, 6398489837, 4966082909),
                 "height-three exact comparison")
        counts[0] += 1

    heights = list(range(3, 201)) + [201, 257, 509, 1024]
    for H in heights:
        B = 1 << H
        old = ordinary_source(H, [H + 2, 2, 3, H + 2], {0, 4, 7})
        f, md = old['f'], old['qM']
        need(old['qD'] == 1 and 25 % md == 0, "whole four-letter residuals")
        if md == 25:
            residual25.append(H)
        newgamma = [3, 3, 3, 2 * H] if H <= 6 else [3, 4, 6, 2 * H - 4]
        new = ordinary_source(H, newgamma, {3}, f)
        need(new is not None and old['period'] == new['period'] == 16,
             "same-forcing four-letter original periods")
        need(5 * new['maximum'] <= f < 4 * old['maximum'], "four-letter maximum separation")
        means = [F(old['W'][j] + old['W'][j + 4], 2 * f * (B - 1)) for j in range(4)]
        V = 212 * B - 27
        seed = F(65536 * B**3 + 12879, old['M'])
        need(means[0] == F(-81 * V, old['M']) and means[1] == seed,
             "actual common reset")
        need(0 < 3 * seed < 1 and seed.denominator > 3 * B, "failed actual-height denominator")
        need(means[2] == (3 * seed - 1) / 4 and means[3] == (9 * seed - 7) / 32,
             "genuine two-defect mean prefix")
        need(3 * means[3] - 1 == F(-2048 * B**3 * V, old['M']), "doubled mean terminal")
        counts[1] += 1
    need(exceptional == [201, 709] and residual25 == [72, 172], "exceptional sample heights")

    # Natural changed-multiplier identities: integrality alone does not separate p=5.
    changed = 0
    for p in (3, 5):
        for H in range(3, 13):
            B = 1 << H
            old = ordinary_source(H, [H + 2, 2, 3, H + 2], {0, 4, 7}, p=p)
            coefficient = 4 * p**2 + 16 * p + 128
            need(old['P'] == coefficient * B + p**3, "changed multiplier sum")
            need(F(old['W'][0], old['f'] * (B - 1)) ==
                 F(old['D'] * (coefficient * B - p**3), old['M']),
                 "changed multiplier difference")
            changed += 1
    return dict(equal_outer=counts[0], two_defect=counts[1], multiplier_identities=changed)


def selector_counterexample():
    H, total, n, f = 3, 16, 4, 254414039647
    gamma, flags = [1, 2, 5, 8], {2, 3, 6}
    old = ordinary_source(H, gamma, flags, f)
    need(old['minimal_forcing'] == f and period(gamma) == 4, "primitive original sum and forcing")
    need((old['period'], old['maximum']) == (16, 183727936651), "retained original rank")
    admissible = integral = 0
    for candidate in compositions(total, n):
        high = [j for j, a in enumerate(candidate * 2) if a > H]
        for count in range(1, len(high) + 1, 2):
            for flag_tuple in combinations(high, count):
                admissible += 1
                new = ordinary_source(H, candidate, set(flag_tuple), f)
                if new is None:
                    continue
                integral += 1
                need((new['period'], new['maximum']) >= (old['period'], old['maximum']),
                     "no strict decrease in complete declared replacement class")
    x = F(f * numerator(gamma), (1 << total) - 3**n)
    phases = []
    for a in gamma:
        need(x.denominator == 1 and int(x) % 2 == 1 and x > 0, "ordinary sum fold")
        phases.append(int(x))
        x = (3 * x + f) / (1 << a)
    need(phases == [1263227605, 129101861231, 160429905835, 22990742411]
         and x == phases[0], "explicit shorter sum cycle")
    return dict(candidates=admissible, ordinary=integral, folded_period=4)


def rigidity():
    words = contexts = 0
    for p in (3, 5):
        for m in range(1, 6):
            for total in range(m, m + 9):
                seen = set()
                for word in compositions(total, m):
                    value = numerator(word, p)
                    need(value not in seen, "unsigned fixed-clock injectivity")
                    seen.add(value)
                    words += 1
                    if p == 3:
                        head, tail = [2, 1, 4], [1, 3]
                        base = [1] * (m - 1) + [total - m + 1]
                        need(numerator(head + word + tail) - numerator(head + base + tail) ==
                             3**len(tail) * 2**sum(head) * (value - numerator(base)),
                             "whole-context ordinary numerator")
                        contexts += 1
                lo = (p**m - 2**m) // (p - 2)
                width = ((1 << (total - m)) - 1) * (2 * p**(m - 1) - 2**m) // (p - 2)
                need(min(seen) == lo and max(seen) == lo + width, "sharp unsigned interval")
    permitted = [w for w in compositions(7, 2) if (numerator(w) - numerator([5, 2])) % 959 == 0]
    need(permitted == [[5, 2]], "protected short interval")
    return dict(words=words, contexts=contexts)
