from .model import profile, valuation2
from .selection_support import need

"""Bidirectional ordinary lifts with exact U, and their nonzero S seam.

The two lifted paths are not asserted to be opposite halves of one orbit.
Their precise failure is measured, rather than hidden by local compatibility.
"""
from fractions import Fraction as F
from math import gcd, lcm

def joint_interval(p, forcing, left, right, check_samples=False):
    """Exact all-phase lattice at fixed U, with S_new < 2*S_reference.

    The reference S is used only as a stated test envelope. It is not assumed
    ordinary. The inverse ternary requirements and both dyadic valuations
    enter before the interval is tested.
    """
    t, a = (p['t'], p['a'])
    S = [forcing * s for s in p['S']]
    U = [forcing * u for u in p['U']]
    if not all((u.denominator == 1 for u in U)):
        return dict(admitted=False, U_denominators=sorted({u.denominator for u in U}))
    P = [(s + u) / 2 for s, u in zip(S, U)]
    Q = [(s - u) / 2 for s, u in zip(S, U)]
    d = lcm(*(x.denominator for x in P + Q))
    n = int(d * P[0])
    need(gcd(n, d) == 1 and p['D'] % d == 0, "joint_lattice: gcd(n, d) == 1 and p['D'] % d == 0")
    coefficients = []
    B = 0
    lower, upper = (None, None)
    for j in range(-left, right + 1):
        whole, rem = divmod(j, t)
        A = whole * a + sum(p['alpha'][:rem])
        index = j % (2 * t)
        fac = F(3) ** j / F(2) ** A
        B = max(B, A + p['H'][index] + 1)
        lo = -min(P[index], Q[index]) / fac
        hi = S[index] / (2 * fac)
        lower = lo if lower is None else max(lower, lo)
        upper = hi if upper is None else min(upper, hi)
        coefficients.append((index, fac))
    modulus = 2 ** B * 3 ** left
    residue = n * pow(d, -1, modulus) % modulus
    lo = P[0] + lower
    hi = P[0] + upper
    floor_lo = lo.numerator // lo.denominator
    ceil_hi = -(-hi.numerator // hi.denominator)
    first = residue + (floor_lo + 1 - residue + modulus - 1) // modulus * modulus
    candidate_count = max(0, (ceil_hi - 1 - first) // modulus + 1)
    candidates = [first + i * modulus for i in range(min(candidate_count, 4))]
    for R in candidates:
        delta = F(R) - P[0]
        for index, fac in coefficients:
            pp = P[index] + fac * delta
            qq = Q[index] + fac * delta
            need(pp.denominator == qq.denominator == 1, 'joint_lattice: pp.denominator == qq.denominator == 1')
            need(pp > 0 and qq > 0 and (pp + qq < 2 * S[index]), 'joint_lattice: pp > 0 and qq > 0 and (pp + qq < 2 * S[index])')
            need(valuation2(int(pp)) == p['ell'][index], "joint_lattice: valuation2(int(pp)) == p['ell'][index]")
            need(valuation2(int(qq)) == p['rr'][index], "joint_lattice: valuation2(int(qq)) == p['rr'][index]")
    isolation = None
    if left >= t and right >= t:
        H = p['H'][0]
        need(S[0] <= F(forcing * (1 + 2 ** H) * 2 ** (a - t) * (3 ** t - 2 ** t), p['D']), "joint_lattice: S[0] <= F(forcing * (1 + 2 ** H) * 2 ** (a - t) * (3 ** t - 2 ** t), p['D'])")
        isolation = forcing * d * (1 + 2 ** H) * (3 ** t - 2 ** t) < p['D'] * 2 ** (t + H + 2) * 3 ** t
        if isolation:
            expected = [int(P[0])] if d == 1 else []
            need(candidate_count == len(expected) and candidates == expected, 'joint_lattice: candidate_count == len(expected) and candidates == expected')
        if forcing == 1:
            need(isolation, 'joint_lattice: isolation')
    checked = 0
    if check_samples:
        middle = P[0].numerator // P[0].denominator
        radius = min(modulus, 512)
        for R in range(max(1, middle - radius), middle + radius + 1):
            delta = F(R) - P[0]
            observed = True
            for index, fac in coefficients:
                pp = P[index] + fac * delta
                qq = Q[index] + fac * delta
                if pp.denominator != 1 or qq.denominator != 1 or pp <= 0 or (qq <= 0) or (pp + qq >= 2 * S[index]) or (valuation2(int(pp)) != p['ell'][index]) or (valuation2(int(qq)) != p['rr'][index]):
                    observed = False
                    break
            predicted = lower < delta < upper and R % modulus == residue
            need(observed == predicted, 'joint_lattice: observed == predicted')
            checked += 1
    return dict(admitted=True, denominator=d, B=B, inverse_depth=left, forward_depth=right, modulus_bits=modulus.bit_length(), lower=str(lo), upper=str(hi), candidates=candidates, candidate_count=candidate_count, listed_all=candidate_count <= 4, reference_P=str(P[0]), nonzero_delta_min=str(F(modulus, d)), isolation_sufficient=isolation, sample_checks=checked)

def lift(p, forcing, turns, multiplier=3):
    t, a = (p['t'], p['a'])
    S = [forcing * s for s in p['S']]
    U = [forcing * u for u in p['U']]
    if not all((u.denominator == 1 for u in U)):
        return dict(admitted=False, reason='U is not an integer difference', U_denominators=sorted({u.denominator for u in U}))
    P = [(s + u) / 2 for s, u in zip(S, U)]
    Q = [(s - u) / 2 for s, u in zip(S, U)]
    d = lcm(*(z.denominator for z in P + Q))
    need(gcd(d, 2 * multiplier) == 1, 'joint_lattice: gcd(d, 2 * multiplier) == 1')
    n = int(d * P[0])
    need(F(n, d) == P[0], 'joint_lattice: F(n, d) == P[0]')
    need((2 ** a - multiplier ** t) % d == 0, 'joint_lattice: (2 ** a - multiplier ** t) % d == 0')
    span = turns * t

    def cumulative(j):
        whole, remainder = divmod(j, t)
        return whole * a + sum(p['alpha'][:remainder])
    B = max((cumulative(j) + p['H'][j % (2 * t)] + 1 for j in range(-span, span + 1)))
    lattice = 2 ** B * multiplier ** span
    z = -n * pow(lattice, -1, d) % d if d > 1 else 0
    if z == 0:
        z = d
    m = lattice * z
    delta = F(m, d)
    rows = []
    for j in range(-span, span + 1):
        index = j % (2 * t)
        change = F(multiplier) ** j / F(2) ** cumulative(j) * delta
        pp, qq = (P[index] + change, Q[index] + change)
        need(pp.denominator == qq.denominator == 1, 'joint_lattice: pp.denominator == qq.denominator == 1')
        pp, qq = (int(pp), int(qq))
        need(pp > 0 and qq > 0, 'joint_lattice: pp > 0 and qq > 0')
        need(valuation2(pp) == p['ell'][index], "joint_lattice: valuation2(pp) == p['ell'][index]")
        need(valuation2(qq) == p['rr'][index], "joint_lattice: valuation2(qq) == p['rr'][index]")
        need(pp - qq == U[index], 'joint_lattice: pp - qq == U[index]')
        xx, yy = (pp >> p['ell'][index], qq >> p['rr'][index])
        need(xx % 2 == yy % 2 == 1, 'joint_lattice: xx % 2 == yy % 2 == 1')
        rows.append((j, pp, qq, xx, yy))
    for left, right in zip(rows, rows[1:]):
        j, pp, qq, xx, yy = left
        jp, pn, qn, xn, yn = right
        index = j % (2 * t)
        need(jp == j + 1, 'joint_lattice: jp == j + 1')
        need(multiplier * pp + forcing * 2 ** p['ell'][index] == 2 ** p['alpha'][j % t] * pn, "joint_lattice: multiplier * pp + forcing * 2 ** p['ell'][index] == 2 ** p['alpha'][j % t] * pn")
        need(multiplier * qq + forcing * 2 ** p['rr'][index] == 2 ** p['alpha'][j % t] * qn, "joint_lattice: multiplier * qq + forcing * 2 ** p['rr'][index] == 2 ** p['alpha'][j % t] * qn")
        ee = p['w'][index]
        ff = p['w'][(index + t) % (2 * t)]
        need(multiplier * xx + forcing == 2 ** ee * xn, 'joint_lattice: multiplier * xx + forcing == 2 ** ee * xn')
        need(multiplier * yy + forcing == 2 ** ff * yn, 'joint_lattice: multiplier * yy + forcing == 2 ** ff * yn')
        need(valuation2(multiplier * xx + forcing) == ee, 'joint_lattice: valuation2(multiplier * xx + forcing) == ee')
        need(valuation2(multiplier * yy + forcing) == ff, 'joint_lattice: valuation2(multiplier * yy + forcing) == ff')
    origin = rows[span]
    end = rows[span + t]
    defect = end[1] - origin[2]
    need(end[2] - origin[1] == defect, 'joint_lattice: end[2] - origin[1] == defect')
    D = 2 ** a - multiplier ** t
    need(defect == -F(D * m, d * 2 ** a), 'joint_lattice: defect == -F(D * m, d * 2 ** a)')
    need(defect != 0, 'joint_lattice: defect != 0')
    need(abs(defect) >= abs(D) // d * 2 ** (B - a) * multiplier ** span, 'joint_lattice: abs(defect) >= abs(D) // d * 2 ** (B - a) * multiplier ** span')
    need(end[1] + end[2] - (origin[1] + origin[2]) == 2 * defect, 'joint_lattice: end[1] + end[2] - (origin[1] + origin[2]) == 2 * defect')
    result = dict(admitted=True, forcing=forcing, multiplier=multiplier, turns=turns, t=t, a=a, denominator=d, B=B, ternary_depth=span, checked_steps=2 * span, max_H=max(p['H']), max_abs_U=str(max(map(abs, U))), initial_P_bits=origin[1].bit_length(), seam_defect_bits=abs(defect).bit_length(), seam_defect_nonzero=True, one_closed_source=False)
    if turns == 1 and t <= 10:
        result.update(initial_P=origin[1], initial_Q=origin[2], after_half_P=end[1], after_half_Q=end[2], seam_defect=defect)
    return result

def cycle_profile(values, multiplier, forcing):
    exponents = []
    for i, x in enumerate(values):
        value = multiplier * x + forcing
        e = valuation2(value)
        need(value >> e == values[(i + 1) % len(values)], 'joint_lattice: value >> e == values[(i + 1) % len(values)]')
        exponents.append(e)
    word = exponents * 2
    t = len(values)
    a = sum(exponents)
    return dict(t=t, a=a, w=word, H=[0] * (2 * t), ell=[0] * (2 * t), rr=[0] * (2 * t), alpha=exponents, S=[F(2 * x, forcing) for x in values * 2], U=[F(0)] * (2 * t))
