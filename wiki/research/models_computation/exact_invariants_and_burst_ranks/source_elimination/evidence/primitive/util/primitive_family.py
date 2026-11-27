"""Exact local implementation; all obligations use the shared checker."""

from .common import T, rank, val, check, fwd

W = "OOOOOEOOEEOOEOOOOOEOOOOEOEOOEOOEOEEOOOOOEEOOOOEEEEEOOOEE"
DEN = 3**33
NUM = 31225341618187427


def pi(n):
    while n % 2 == 0:
        n //= 2
    z = n + 1
    i = val(z, 2)
    b = val(z, 3)
    return (i + b, z // (2**i * 3**b))


def Q(x):
    j, v = x
    return pi(3**j * v - 1)


def one(l, C):
    B = 3 * l + 1
    check(C > 0 and C % 2 == 1, "primitive_family: C > 0 and C % 2 == 1")
    n = 2**B * C - 5
    raw = 2 ** (B + 52) * C - NUM
    check(raw % DEN == 0, "primitive_family: raw % DEN == 0")
    p = raw // DEN
    check(
        n > 0 and n % 3 == 0 and (p > 0) and (p % 2 == 1),
        "primitive_family: n > 0 and n % 3 == 0 and (p > 0) and (p % 2 == 1)",
    )
    meeting = fwd(n, "OOEO")
    check(fwd(p, W) == meeting, "primitive_family: fwd(p, W) == meeting")
    check(9 * rank(p) < 8 * (n + 1), "primitive_family: 9 * rank(p) < 8 * (n + 1)")
    check(9 * (p + 1) < 8 * (n + 1), "primitive_family: 9 * (p + 1) < 8 * (n + 1)")
    x = n
    prior = []
    for t in range(5):
        if rank(x) < n + 1:
            prior.append(t)
        x = T(x)
    if l >= 2:
        check(not prior, "primitive_family: not prior")
        xp = pi(p)
        for _ in range(12):
            xp = Q(xp)
        check(xp == Q(pi(n)), "primitive_family: xp == Q(pi(n))")
    for a, c in [(3, -1), (5, 1)]:
        x = T(n, a, c)
        check(x % 2 == 0, "primitive_family: x % 2 == 0")
    return dict(
        l=l,
        C=C,
        n=n,
        p=p,
        rank=rank(p),
        meeting=meeting,
        n_clock=4,
        p_clock=56,
        odd_excess=33,
        incoming_excess=B + 52,
        prior_rank_payments=prior,
    )
