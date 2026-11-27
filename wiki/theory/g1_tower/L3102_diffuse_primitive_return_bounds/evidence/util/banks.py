"""Exact finite mathematical checks; see the owning evidence page."""

from checking import require
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys
from word import deposit, period_form, prefix, realizes

def primitive(u, v):
    g = gcd(u, v)
    return ((u // g, v // g), g)

def valuation(n):
    require(n, 'n')
    return (abs(n) & -abs(n)).bit_length() - 1

def finite_seed(word, a=3, eta=1):
    o, e = deposit(word, a)
    modulus = 1 << len(word)
    coefficient = a ** o * (a - 2)
    constant = eta * (a ** o + e)
    seed = -constant * pow(coefficient, -1, modulus) % modulus
    require(realizes(seed, word, a, eta), 'realizes(seed, word, a, eta)')
    return seed

def stage_word(counts):
    word, records = ([], [])
    for j, copies in enumerate(counts):
        d, r = (j + 8, j + 9)
        odd = copies * d + 2 * r
        base = copies * (d + 1) + 3 * r
        extra = (3 ** (odd + 1)).bit_length() - 1 - base - 2
        require(extra >= 1, 'extra >= 1')
        lam = Fraction(3 ** odd, 2 ** (base + extra))
        require(Fraction(4, 3) <= lam < Fraction(8, 3), 'Fraction(4, 3) <= lam < Fraction(8, 3)')
        records.append((len(word), d, copies, r, extra))
        word += ([1] * d + [0]) * copies + [1, 1, 0] * r + [0] * extra
    return (word, records)

def compare_stages():
    checks = 0
    schedules = [[k] * 8 for k in (1, 2, 3, 4)]
    schedules += [[1, 4, 2, 3, 4, 3, 2, 1], list(range(1, 9))]
    for counts in schedules:
        word, records = stage_word(counts)
        for a, eta in ((3, 1), (3, -1), (5, 1)):
            os, es = prefix(word, a)
            for t, d, copies, r, extra in records:
                delta = a ** d - 2 ** (d + 1)
                raw = (delta * a ** os[t] * (a - 2), eta * (delta * (a ** os[t] + es[t]) + 2 ** (t + d)))
                prim, g = primitive(*raw)
                precision = t + copies * (d + 1) + 2
                seed = finite_seed(word[:precision + 1], a, eta)
                require(valuation(prim[0] * seed + prim[1]) == precision, 'valuation(prim[0] * seed + prim[1]) == precision')
                full = period_form(word, t, copies * (d + 1), a, eta, (os, es))
                rep = (a ** (copies * d) - 2 ** (copies * (d + 1))) // delta
                require(full[:2] == (rep * raw[0], rep * raw[1]), 'full[:2] == (rep * raw[0], rep * raw[1])')
                require(primitive(*full[:2])[0] == prim, 'primitive(*full[:2])[0] == prim')
                for shift in range(copies * (d + 1) + 1):
                    complete, h = divmod(shift, d + 1)
                    rotated_deposit = a ** h * 2 ** (d - h)
                    cut = t + shift
                    other = (delta * a ** os[cut] * (a - 2), eta * (delta * (a ** os[cut] + es[cut]) + 2 ** cut * rotated_deposit))
                    scale = a ** (complete * d + h)
                    require(other == (scale * raw[0], scale * raw[1]), 'other == (scale * raw[0], scale * raw[1])')
                    require(primitive(*other) == (prim, scale * g), 'primitive(*other) == (prim, scale * g)')
                    checks += 1
                if a == 3 and eta == 1:
                    z_raw = (delta * 3 ** os[t], delta * es[t] + 2 ** (t + d))
                    require(raw == (z_raw[0], z_raw[0] + z_raw[1]), 'raw == (z_raw[0], z_raw[0] + z_raw[1])')
                    require(g == gcd(*z_raw), 'g == gcd(*z_raw)')
                    require(sum(raw) < 11 * 3 ** (os[t] + d), 'sum(raw) < 11 * 3 ** (os[t] + d)')
                    q = t + copies * (d + 1)
                    shallow = (3 ** os[q], 3 ** os[q] + es[q] + 4 * 2 ** q)
                    shallow_prim, shallow_g = primitive(*shallow)
                    require(shallow_g == 9, 'shallow_g == 9')
                    shallow_precision = q + 3 * r
                    seed = finite_seed(word[:shallow_precision + 1])
                    require(valuation(shallow_prim[0] * seed + shallow_prim[1]) == shallow_precision, 'valuation(shallow_prim[0] * seed + shallow_prim[1]) == shallow_precision')
                    require(sum(shallow) < 11 * 3 ** (os[t] + copies * d), 'sum(shallow) < 11 * 3 ** (os[t] + copies * d)')
    print('Three-control cyclic-cut identities and complete gcds:', checks)
    print('48 stages: exact original-seed deep/shallow precision and raw-height checks passed')

def ramp_banks():
    checks = 0
    for name, increments in (('linear', [1] * 64), ('aperiodic', [1 + i.bit_count() % 2 for i in range(64)])):
        d, t, odd, e, previous = (4, 0, 0, 0, None)
        rows = []
        for i, increase in enumerate(increments):
            delta = 3 ** d - 2 ** (d + 1)
            ones = (3 ** odd, 3 ** odd + e)
            deep = (delta * 3 ** odd, delta * (3 ** odd + e) + 2 ** (t + d))
            op, og = primitive(*ones)
            dp, dg = primitive(*deep)
            require(og == 1, 'og == 1')
            require(dg == (1 if i == 0 else 3 ** previous), 'dg == (1 if i == 0 else 3 ** previous)')
            ko, kd = (t + d, t + 2 * d + 1)
            require(Fraction(-op[1], op[0]) < 0, 'Fraction(-op[1], op[0]) < 0')
            require(Fraction(-dp[1], dp[0]) < 0, 'Fraction(-dp[1], dp[0]) < 0')
            if i < 8:
                local = [1] * d + [0] + [1] * (d + increase) + [0]
                pre = []
                dd = 4
                for prior in increments[:i]:
                    pre += [1] * dd + [0]
                    dd += prior
                for form, precision in ((op, ko), (dp, kd)):
                    seed = finite_seed((pre + local)[:precision + 1])
                    require(valuation(form[0] * seed + form[1]) == precision, 'valuation(form[0] * seed + form[1]) == precision')
            for h in range(d + 1):
                shifted_e, shifted_o = (3 ** h * e, odd + h)
                ones_h = (3 ** shifted_o, 3 ** shifted_o + shifted_e)
                deep_h = (delta * 3 ** shifted_o, delta * (3 ** shifted_o + shifted_e) + 2 ** (t + h) * 3 ** h * 2 ** (d - h))
                require(primitive(*ones_h) == (op, 3 ** h), 'primitive(*ones_h) == (op, 3 ** h)')
                require(primitive(*deep_h) == (dp, 3 ** h * dg), 'primitive(*deep_h) == (dp, 3 ** h * dg)')
                checks += 1
            rows.append((i, d, ko - sum(op).bit_length(), kd - sum(dp).bit_length()))
            e = 3 ** d * e + 2 ** (t + d)
            odd += d
            t += d + 1
            previous, d = (d, d + increase)
        print(name, '(stage,depth,ones_strict_lower,deep_strict_lower):', [rows[i] for i in (0, 12, 32, 63)])
    print('Strict-ramp complete primitive content and leading-cut checks:', checks)
