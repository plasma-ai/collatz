"""Exact checks of the odd-jump kernel, fixed-clock obstruction, and carry.

The long-excursion integers were selected from the five displayed headings at
https://ericr.nl/wondrous/ (read 2026-10-28); no record or convergence claim
from that page is a premise. All coefficients and trajectories used here are
recomputed. The other families are defined by exact formulas below.
"""

import json
from fractions import Fraction

from arithmetic import renewal, ratio_fourth, step, v3


def odd_step(x):
    top = 3*x+1
    e = (top & -top).bit_length()-1
    return top >> e, e


def kernel_checks():
    inputs = list(range(3, 4097)) + [63728127]
    inputs += [2**j-1 for j in (16, 32, 64, 128, 256)]
    inputs += [(3**j-1)//2 for j in (3, 5, 9, 17, 33, 65)]
    for m in inputs:
        y, o, k = renewal(m)
        # The source 1 exception is excluded from this statement.
        if not (6*y*2**k <= 7*3**o*m):
            raise AssertionError('Failed obligation: 6 * y * 2 ** k <= 7 * 3 ** o * m')
        if not ((Fraction(3, 2)**o-1)/3**o <= Fraction(1, 6)):
            raise AssertionError('Failed obligation: (Fraction(3, 2) ** o - 1) / 3 ** o <= Fraction(1, 6)')
        j = (m & -m).bit_length()-1
        z = m >> j
        if z == 1:
            continue
        yy, oo, kk = renewal(z)
        if not ((yy, oo, kk+j) == (y, o, k)):
            raise AssertionError('Failed obligation: (yy, oo, kk + j) == (y, o, k)')
        x, positions = z, []
        for t in range(kk):
            if x & 1:
                positions.append(t)
            x = step(x)
        if not (x == y and len(positions) == o and positions[0] == 0):
            raise AssertionError('Failed obligation: x == y and len(positions) == o and (positions[0] == 0)')
        ends = [*positions[1:], kk]
        jumps = [b-a for a, b in reversed(list(zip(positions, ends, strict=True)))]
        u, depth, correction = y, 0, Fraction(0)
        for index, e in enumerate(jumps):
            top = 2**e*u-1
            if not (top % 3 == 0):
                raise AssertionError('Failed obligation: top % 3 == 0')
            u = top//3
            depth += e
            correction += Fraction(3**index, 2**depth)
            if index+1 < o:
                if not (u % 3 != 0):
                    raise AssertionError('Failed obligation: u % 3 != 0')
        if not (u == z and depth == kk):
            raise AssertionError('Failed obligation: u == z and depth == kk')
        if not (Fraction(z, 2**kk) == (y-correction)/3**o):
            raise AssertionError('Failed obligation: Fraction(z, 2 ** kk) == (y - correction) / 3 ** o')
    if not (Fraction(6, 7)**4 > Fraction(1, 2)):
        raise AssertionError('Failed obligation: Fraction(6, 7) ** 4 > Fraction(1, 2)')
    print(json.dumps(dict(test="odd_kernel_and_carry", sources=len(inputs),
                          cycle_threshold_numerator=6**4,
                          cycle_threshold_denominator=7**4)))


def fixed_clock_obstruction():
    for n in (1, 2, 3, 4, 8, 16, 32, 64):
        x, E = 17, 0
        for _ in range(n):
            x, e = odd_step(x)
            E += e
        if not (E == (2 if n == 1 else 5 if n == 2 else 2*n+3)):
            raise AssertionError('Failed obligation: E == (2 if n == 1 else 5 if n == 2 else 2 * n + 3)')
        J = 2 + 2**max(1, E-2)
        C = 2**E*(x+1)-18*3**n
        if not (C > 0):
            raise AssertionError('Failed obligation: C > 0')
        c = v3(C)
        if not (c == (1 if n == 2 else 0)):
            raise AssertionError('Failed obligation: c == (1 if n == 2 else 0)')
        if not ((2*pow(3, J, 2**(E+1))-1) % 2**(E+1) == 17 % 2**(E+1)):
            raise AssertionError('Failed obligation: (2 * pow(3, J, 2 ** (E + 1)) - 1) % 2 ** (E + 1) == 17 % 2 ** (E + 1)')
        if not (n+J > c and 2*(J-c) > 3*E):
            raise AssertionError('Failed obligation: n + J > c and 2 * (J - c) > 3 * E')
        if n <= 8:
            m = 2*3**J-1
            u, actual_E = m, 0
            for _ in range(n):
                u, e = odd_step(u)
                actual_E += e
            if not (actual_E == E):
                raise AssertionError('Failed obligation: actual_E == E')
            if not (2**E*(u-x) == 3**n*(m-17)):
                raise AssertionError('Failed obligation: 2 ** E * (u - x) == 3 ** n * (m - 17)')
            if not (v3(u+1) == c and u > 2):
                raise AssertionError('Failed obligation: v3(u + 1) == c and u > 2')
        print(json.dumps(dict(test="fixed_odd_clock_counterexample", n=n,
                              E=E, J=str(J), terminal_v3=c,
                              source_formula="2*3^J-1", exact_lower_exceeds_one=True,
                              direct_integer_replay=n <= 8)))
    for t in (1, 2, 3, 4, 8, 16, 32, 64):
        x, o = 8, 0
        for _ in range(t):
            o += x & 1
            x = step(x)
        J = 2 + 2*2**max(1, t-1)
        C = 2**t*(x+1)-9*3**o
        if not (C > 0):
            raise AssertionError('Failed obligation: C > 0')
        c = v3(C)
        if not (pow(3, J, 2**(t+1)) == 9 % 2**(t+1)):
            raise AssertionError('Failed obligation: pow(3, J, 2 ** (t + 1)) == 9 % 2 ** (t + 1)')
        if not (o+J > c and 2*(J-c) > 3*t):
            raise AssertionError('Failed obligation: o + J > c and 2 * (J - c) > 3 * t')
        if t <= 8:
            m = 3**J-1
            u, actual_o = m, 0
            for _ in range(t):
                actual_o += u & 1
                u = step(u)
            if not (actual_o == o and 2**t*(u-x) == 3**o*(m-8)):
                raise AssertionError('Failed obligation: actual_o == o and 2 ** t * (u - x) == 3 ** o * (m - 8)')
            if not (v3(u+1) == c and u > 2):
                raise AssertionError('Failed obligation: v3(u + 1) == c and u > 2')
        print(json.dumps(dict(test="fixed_ordinary_clock_counterexample", t=t,
                              o=o, J=str(J), terminal_v3=c,
                              source_formula="3^J-1", exact_lower_exceeds_one=True,
                              direct_integer_replay=t <= 8)))


def selected_excursions():
    origins = (180352746940718527, 104899295810901231, 28019077177231758495,
               1980976057694848447, 2358909599867980429759,
               93571393692802302, 63728127)
    for origin in origins:
        m = origin
        tested, best = 0, None
        for phase in range(1600):
            if m <= 2:
                break
            y, o, t = m, 0, 0
            for _ in range(16):
                y, oi, ti = renewal(y)
                o += oi
                t += ti
            tested += 1
            if y > 2:
                rr = ratio_fourth(m, y, o, t)
                if best is None or rr > best[0]:
                    best = (rr, dict(m=m, y=y, o=o, t=t, phase=phase))
                if not (16*rr < 1):
                    raise AssertionError('Failed obligation: 16 * rr < 1')
            m = step(m)
        if not (best is not None):
            raise AssertionError('Failed obligation: best is not None')
        if not (m <= 2):
            raise AssertionError("phase panel exhausted its finite limit")
        rr, row = best
        print(json.dumps(dict(test="selected_excursion_phases", origin=origin,
                              tested=tested, capped=m > 2, all_single_terms_below_half=True,
                              maximal_source=row, ratio4_num=str(rr.numerator),
                              ratio4_den=str(rr.denominator))))


if __name__ == "__main__":
    kernel_checks()
    fixed_clock_obstruction()
    selected_excursions()
