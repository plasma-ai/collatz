"""Exact finite renewal boundaries and native arithmetic controls."""

import json
from fractions import Fraction as Q

from arithmetic import renewal, step, v3


def renewal_prefix(m, horizon, multiplier=3, sign=1):
    x, coefficient = m, Q(1)
    out = []
    for _ in range(horizon+1):
        out.append((x, coefficient))
        x, o, t = renewal(x, multiplier, sign)
        coefficient *= Q(multiplier**o, 2**t)
    return out


def ordinary_partition():
    """Compare individual coefficients, retaining the truncated last segment."""
    for m in (1, 2, 13, 20, 27, 31, 63728127, 2**129-1):
        for horizon in (0, 1, 2, 4, 12, 22, 55, 100, 375):
            direct = []
            x, coefficient = m, Q(1)
            for _ in range(horizon+1):
                direct.append(coefficient)
                coefficient *= Q(3 if x & 1 else 1, 2)
                x = step(x)
            split = []
            x, coefficient = m, Q(1)
            while len(split) <= horizon:
                length = max(1, x.bit_length()-1)
                for _ in range(min(length, horizon-len(split)+1)):
                    split.append(coefficient)
                    coefficient *= Q(3 if x & 1 else 1, 2)
                    x = step(x)
            if split != direct:
                raise AssertionError("finite ordinary renewal partition")


def run():
    ordinary_partition()
    checked = 0
    for z in range(2, 256):
        y, o, k = renewal(z)
        for j in range(9):
            yy, oo, kk = renewal(z * 2**j)
            if not ((yy, oo, kk) == (y, o, k+j)):
                raise AssertionError('Failed obligation: (yy, oo, kk) == (y, o, k + j)')
            lhs = Q(1, 2**j) * Q(z+1, 2**j*z+1)**5
            rhs = Q(1, 2**(6*j)) * Q(2**j*(z+1), 2**j*z+1)**5
            if not (lhs == rhs):
                raise AssertionError('Failed obligation: lhs == rhs')
            checked += 1
        x = z
        for _ in range(k):
            nxt = step(x)
            if x & 1:
                if not (nxt % 3 == 2 and (2*nxt-1)//3 == x):
                    raise AssertionError('Failed obligation: nxt % 3 == 2 and (2 * nxt - 1) // 3 == x')
            else:
                if not (2*nxt == x):
                    raise AssertionError('Failed obligation: 2 * nxt == x')
            x = nxt
    print(json.dumps(dict(test="guards_even_conjugation", comparisons=checked)))

    # Finite-horizon core decomposition, checked at s=1 exactly. The
    # coefficient product identity is the same for s=1/4.
    samples = [1, 2, 13, 20, 27, 31, 63728127]
    samples += [2**(j+1)-1 for j in (3, 8, 16, 32, 64, 128)]
    for m in samples:
        path = renewal_prefix(m, 96)
        first = next((i for i, (x, _) in enumerate(path) if x in (1, 2)), None)
        if not (first is not None):
            raise AssertionError((m, "finite core entry guard"))
        for J in (0, 1, 4, 12, 20, 50, 96):
            direct = sum((lam for _, lam in path[:J+1]), Q(0))
            if first > J:
                split = direct
            else:
                xh, lh = path[first]
                tail = renewal_prefix(xh, J-first)
                split = sum((lam for _, lam in path[:first]), Q(0)) + lh*sum(
                    (lam for _, lam in tail), Q(0)
                )
            if not (direct == split):
                raise AssertionError('Failed obligation: direct == split')
        h = next((i for i, (_, lam) in enumerate(path) if i and 16*lam < 1), None)
        if not (h is not None):
            raise AssertionError((m, "half-factor reset finite test guard"))
        print(json.dumps(dict(test="adaptive_reset", source=str(m), core_entry=first,
                              first_quarter_coefficient_below_half=h)))

    # Native minus control: a fixed R state is outside the positive core.
    if not (renewal(10, 3, -1) == (10, 2, 3)):
        raise AssertionError('Failed obligation: renewal(10, 3, -1) == (10, 2, 3)')
    if not (Q(9, 8)**16 > 1):
        raise AssertionError('Failed obligation: Q(9, 8) ** 16 > 1')
    # Native five arithmetic losses; exact fourth-root comparisons.
    if not (Q(5,2) > Q(5,4)**4 and Q(1,2) > Q(4,5)**4):
        raise AssertionError('Failed obligation: Q(5, 2) > Q(5, 4) ** 4 and Q(1, 2) > Q(4, 5) ** 4')
    if not (Q(5,4)+Q(4,5)>2 and Q(5,4)>1):
        raise AssertionError('Failed obligation: Q(5, 4) + Q(4, 5) > 2 and Q(5, 4) > 1')
    print(json.dumps(dict(test="native_controls", minus_R10_fixed=True,
                          minus_block_16_ratio_fourth=str(Q(9,8)**16),
                          five_fair_quarter_moment_gt_one=True,
                          five_large_source_ratio_fourth="5/4")))


if __name__ == "__main__":
    run()
