"""Targeted exact refutation search for 16*m^2 >= 2^N on forced cylinders.

Enumerate cylinders only to the source bit ceiling, then follow each unchanged
positive source. This covers all m<2^K without scanning that whole interval.
No empirical success is an asymptotic assertion.
"""

from fractions import Fraction


def child(n, p, c, r, x, lo, hi, e, fixed=False):
    bit = 0 if fixed else (e - x) % 2
    rr = r + (bit << n)
    xx = x + bit * p
    xp = (3 * xx + 1) // 2 if e else xx // 2
    pp, cp = (3 * p, 3 * c) if e else (p, c + (1 << n))
    ln, ld = (cp, pp)
    hn, hd = (cp + 3 * (1 << n), pp)
    lp = (ln, ld) if ln * lo[1] > lo[0] * ld else lo
    hp = (hn, hd) if hn * hi[1] < hi[0] * hd else hi
    if lp[0] * hp[1] >= hp[0] * lp[1]:
        return None
    return (n + 1, pp, cp, rr, xp, lp, hp)


def run(ceiling):
    stack = [(0, 1, 0, 0, 0, (0, 1), (3, 2))]
    count = 0
    nodes = 0
    violations = []
    top = []
    longest = []
    min_by_length = {}
    while stack:
        state = stack.pop()
        n, p, c, r, x, lo, hi = state
        nodes += 1
        if r and 16 * r * r < 1 << n:
            violations.append({'m': r, 'length': n, 'scope': 'prefix'})
            if len(violations) >= 10:
                break
        if n < ceiling:
            for e in (0, 1):
                new = child(*state, e)
                if new is not None:
                    stack.append(new)
            continue
        count += 1
        if not r:
            raise RuntimeError('zero cannot survive two forced letters')
        final = state
        while final[0] < 2 * ceiling + 16:
            nxt = child(*final, final[4] % 2, fixed=True)
            if nxt is None:
                break
            final = nxt
        length = final[0]
        if 16 * r * r < 1 << length:
            violations.append({'m': r, 'length': length, 'scope': 'fixed source'})
        if length == 2 * ceiling + 16 and (not violations):
            raise RuntimeError('cap reached without detecting required violation')
        if len(top) < 16 or (1 << length) * top[-1][1] ** 2 > (1 << top[-1][0]) * r * r:
            top.append((length, r))
            top.sort(key=lambda v: Fraction(1 << v[0], v[1] ** 2), reverse=True)
            top = top[:16]
        if len(longest) < 16 or length > longest[-1][0]:
            longest.append((length, r))
            longest.sort(reverse=True)
            longest = longest[:16]
        for d in range(ceiling, length + 1):
            if r < min_by_length.get(d, 1 << ceiling):
                min_by_length[d] = r
    if violations:
        raise RuntimeError('QS fails on a retained finite ordinary-source witness')
    return {
        'bits': ceiling,
        'cylinder_nodes': nodes,
        'fixed_sources_followed': count,
        'violations': violations,
        'largest_QS_ratios': top,
        'longest': longest,
        'min_by_length_below_ceiling': min_by_length,
    }
