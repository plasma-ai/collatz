"""Exact local implementation; all obligations use the shared checker."""

from .common import T, rank, fwd, check

VN = "OEEOEOOEO"
VP = "OEOEEOOEE"


def source(l, r, j=0):
    check(l >= 2 and r >= 1, "reset_family predicate l >= 2 and r >= 1")
    H = 3 * r + 2
    M = 3 ** (2 * l + 1)
    wc = 249 * pow(3, -(2 * r + 1), 256) % 256
    wt = (1 + 3 ** (2 * l) * (-1) ** l) * pow(2, -H, M) % M
    w = wc + 256 * ((wt - wc) * pow(256, -1, M) % M) + j * 256 * M
    U = 2**H * w - 1
    check(U % 9**l == 0, "reset_family: U % 9 ** l == 0")
    C = U // 9**l
    n = 2 ** (3 * l + 1) * C - 5
    return (n, C, w)


def one(l, r, n, C, w):
    check(
        n == 2 ** (3 * l + 1) * C - 5 and n > 0 and (n % 3 == 0),
        "reset_family: n == 2 ** (3 * l + 1) * C - 5 and n > 0 and (n % 3 == 0)",
    )
    check(C % 2 and C % 3 and w % 2, "reset_family: C % 2 and C % 3 and w % 2")
    U = 9**l * C
    H = 3 * r + 2
    A = 3 ** (2 * r + 1) * w
    check(
        U + 1 == 2**H * w and A % 256 == 249,
        "reset_family: U + 1 == 2 ** H * w and A % 256 == 249",
    )
    p = 2 ** (2 * l + 2) * C - 1
    wn = "OOE" * l + "OE" + "OOE" * r + VN
    wp = "O" * (2 * l + 2) + "E" + "OOE" * r + VP
    zn = fwd(n, wn)
    zp = fwd(p, wp)
    check(
        zn == zp == (243 * A - 91) // 256,
        "reset_family: zn == zp == (243 * A - 91) // 256",
    )
    check((243 * A - 91) % 256 == 0, "reset_family: (243 * A - 91) % 256 == 0")
    check(
        len(wn) == 3 * l + 3 * r + 11 and len(wp) == 2 * l + 3 * r + 12,
        "reset_family: len(wn) == 3 * l + 3 * r + 11 and len(wp) == 2 * l + 3 * r + 12",
    )
    check(
        wn.count("O") == wp.count("O") == 2 * l + 2 * r + 6,
        "reset_family: wn.count('O') == wp.count('O') == 2 * l + 2 * r + 6",
    )
    check(
        rank(p) == p + 1 and 9 * rank(p) < 8 * (n + 1),
        "reset_family: rank(p) == p + 1 and 9 * rank(p) < 8 * (n + 1)",
    )
    x = n
    prior = []
    for t in range(len(wn) + 1):
        if x % 2 and rank(x) < n + 1:
            prior.append(t)
        x = T(x)
    native = []
    for a, c in [(3, -1), (5, 1)]:
        x = n
        first_mismatch = None
        for t, ch in enumerate(wn):
            if (x % 2 == 1) != (ch == "O"):
                first_mismatch = t
                break
            x = T(x, a, c)
        check(first_mismatch == 1, "reset_family: first_mismatch == 1")
        x = n
        y = p
        for _ in wn:
            x = T(x, a, c)
        for _ in wp:
            y = T(y, a, c)
        native.append(
            dict(
                a=a,
                c=c,
                first_word_mismatch=first_mismatch,
                equal=x == y,
                n_endpoint=x,
                p_endpoint=y,
            )
        )
    return dict(
        l=l,
        r=r,
        n=n,
        C=C,
        w=w,
        p=p,
        rank=p + 1,
        n_clock=len(wn),
        p_clock=len(wp),
        meeting=zn,
        prior_rank_payments=prior,
        native=native,
    )
