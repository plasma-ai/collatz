from .endpoint_join import (profile, replay, numerator, valuation2, prefixes, suffixes, prefix_cylinder, suffix_cylinder, middle_bounds, crt, ceil_fraction)
from .selection_support import need

"""Unique exact legal-middle extraction after endpoint CRT and range pruning."""
from fractions import Fraction as F
from math import gcd

def extract(p, start, end, left, right, needed):
    if end <= start:
        raise ValueError('middle endpoints must be ordered')
    if end == start + 1:
        if needed == 0 and p['alpha'][start] + right - left >= 1:
            return (), None
        return None, dict(reason='empty middle contribution or edge')
    first = start + 1
    common = 3 ** (p['t'] - end) * 2 ** sum(p['alpha'][:first])
    if needed <= 0 or needed % common:
        return (None, dict(reason='common factor', needed=needed, common=common))
    remaining = needed // common
    middle = []
    previous = left
    for i in range(first, end):
        if remaining <= 0:
            return (None, dict(reason='nonpositive residual', phase=i, residual=remaining))
        q = valuation2(remaining)
        if q > p['H'][i] or p['alpha'][i - 1] + q - previous < 1:
            return (None, dict(reason='height or incoming edge', phase=i, residual=remaining, forced_q=q, previous=previous))
        middle.append(q)
        previous = q
        rest = remaining - 3 ** (end - 1 - i) * 2 ** q
        if i == end - 1:
            if rest:
                return (None, dict(reason='last residual is not one power of two', phase=i, residual=remaining, forced_q=q))
        else:
            if rest % 2 ** p['alpha'][i]:
                return (None, dict(reason='nonintegral next residual', phase=i, residual=rest))
            remaining = rest // 2 ** p['alpha'][i]
    if p['alpha'][end - 1] + right - previous < 1:
        return (None, dict(reason='outgoing edge', last=previous, right=right))
    return (tuple(middle), None)

def solve(p, f, stop_first=False):
    t = p['t']
    if t < 3 or gcd(f, 6) != 1:
        raise ValueError('this endpoint split requires t >= 3 and forcing coprime to six')
    D = p['D']
    m = max(0, (t - 3) // 2)
    n = min(t - 1, m + 3)
    delta = f // gcd(f, D)
    P = f * (p['S'][0] + p['U'][0]) / 2
    Q = f * (p['S'][0] - p['U'][0]) / 2
    need(P.denominator == Q.denominator == 1, 'middle_extraction: P.denominator == Q.denominator == 1')
    accepted = set()
    failures = {}
    first_hole = None
    range_survivors = 0
    for q0 in range(p['H'][0] + 1):
        right_words = list(suffixes(p, n, q0))
        for left in prefixes(p, m, q0):
            rp, mp, lp, up = prefix_cylinder(p, left, f)
            for right in right_words:
                bounds = middle_bounds(p, m, n, left[-1], right[0])
                if bounds is None:
                    continue
                rs, ms, ls, us = suffix_cylinder(p, n, right, f)
                r, mod = crt(rp, mp, rs, ms)
                r, mod = crt(r, mod, 0, delta)
                low = max(lp, ls, F(0))
                high = min(up, us, f * p['S'][0])
                smallest = low.numerator // low.denominator + 1
                largest = ceil_fraction(high) - 1
                first = r + (smallest - r + mod - 1) // mod * mod
                known = sum((p['c'][j] * 2 ** q for j, q in enumerate(left)))
                known += sum((p['c'][n + j] * 2 ** q for j, q in enumerate(right)))
                for R in range(first, largest + 1, mod):
                    if R in (P, Q):
                        continue
                    needed = D * R // f - known
                    need(D * R % f == 0, 'middle_extraction: D * R % f == 0')
                    if not bounds[0] <= needed <= bounds[1]:
                        continue
                    range_survivors += 1
                    middle, error = extract(p, m, n, left[-1], right[0], needed)
                    if error:
                        failures[error['reason']] = failures.get(error['reason'], 0) + 1
                        if first_hole is None:
                            first_hole = dict(R=R, left=left, right=right, m=m, n=n, lower=str(low), upper=str(high), endpoint_modulus=mod, endpoint_residue=r, required_numerator=D * R // f, known=known, needed=needed, middle_bounds=bounds, error=error)
                        continue
                    q = left + middle + right
                    need(len(q) == t, 'middle_extraction: len(q) == t')
                    need(numerator(p['c'], q) * f == D * R, "middle_extraction: numerator(p['c'], q) * f == D * R")
                    need(all((p['alpha'][i] + q[(i + 1) % t] - q[i] >= 1 for i in range(t))), "middle_extraction: all((p['alpha'][i] + q[(i + 1) % t] - q[i] >= 1 for i in range(t)))")
                    path = replay(p, R, f)
                    need(path and path[-1] == R, 'middle_extraction: path and path[-1] == R')
                    need(tuple(map(valuation2, path[:-1])) == q, 'middle_extraction: tuple(map(valuation2, path[:-1])) == q')
                    accepted.add(R)
                    if stop_first:
                        return (accepted, dict(range_survivors=range_survivors, failures=failures, first_hole=first_hole, accepted=len(accepted)))
    return (accepted, dict(range_survivors=range_survivors, failures=failures, first_hole=first_hole, accepted=len(accepted)))
