"""Height-conditioned ceiling transport (HCT): pi_L(x,m) bounds by exact integer DP.
Fair continuation from actual height x with floor m: survive iff every
rational height y_i=(3^a x+b_i)/2^i >= m (3x+1) or (3^a x-b_i)/2^i >= m (3x-1).
Lower/upper bounds: replace the carry by 0 or by the extreme ratio."""

def pi_bounds(x, m, L, sign=+1):
    """Return (count_lo, count_hi) out of 2^L continuations, exact ints.
    sign=+1: 3x+1. lo: 3^a x >= m 2^i; hi: (3m+1)^a x >= m^(a+1) 2^i.
    sign=-1: 3x-1. lo: (3m-1)^a x >= m^(a+1) 2^i; hi: 3^a x >= m 2^i."""
    def ok_factory(kind):
        if (kind == 'lo') == (sign == +1):
            return lambda a, i: 3**a * x >= m * 2**i
        else:
            f = 3*m + sign
            return lambda a, i: f**a * x >= m**(a+1) * 2**i
    res = []
    for kind in ('lo', 'hi'):
        ok = ok_factory(kind)
        cnt = {0: 1}
        for i in range(1, L+1):
            new = {}
            for a, c in cnt.items():
                for a2 in (a, a+1):
                    if ok(a2, i):
                        new[a2] = new.get(a2, 0) + c
            cnt = new
        res.append(sum(cnt.values()))
    return tuple(res)

def fairP(t):
    """count of words of length t with 3^A_i > 2^i all i<=t (out of 2^t)"""
    cnt = {0: 1}
    for i in range(1, t+1):
        new = {}
        for a, c in cnt.items():
            for a2 in (a, a+1):
                if 3**a2 > 2**i:
                    new[a2] = new.get(a2, 0) + c
        cnt = new
    return sum(cnt.values())
