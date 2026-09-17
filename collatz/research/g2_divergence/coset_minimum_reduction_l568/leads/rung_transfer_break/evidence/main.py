"""Evidence: the rung-transfer break and the circularity of its named repair.

Standard library only, exact integers, deterministic.  Exit 0 iff every
asserted identity and every asserted refutation holds.

Objects (pinned from L568's statement form; conventions cross-read against the
subject-5 convention ledger's primary_reading: chain head = odd y with 2y < D,
anchor = sigma * 3^0 * D_prev^{-1} mod D, offsets t in [0, 200000), <2>-side
only, nine-rung spine from (3,2)):

    D_k = |2^{A_k} - 3^{K_k}|,  y_t = [sigma 2^t D_{k-1}^{-1}]_{D_k},
    s_t = (y_t D_{k-1} - sigma 2^t)/D_k,  r_t = [s_t]_{D_{k-1}},
    s_t = r_t + lambda_t D_{k-1},  u = t mod ord_{D_{k-1}}(2).

Asserted here:

  (LIFT)   The period-reduced transfer  y_t D_p >= D B^tr - 2^u  is FALSE:
           exact witness (5,3)->(8,5), sigma=+1, t=9: 5 >= 11.
  (COLL)   The reduced coordinate (u,r) does not determine y: the fiber
           (u,r) = (1,1) on that cell carries y=3 (t=1) and y=1 (t=9).
  (CHAIN)  A current chain head need not transport to a previous chain head:
           sigma=-1, t=0 gives y=5 (head) with carry 2 (even).
  (VAC)    The pinned-window formula ceil((D - 2^199999)/D_p) is <= 0 at every
           non-base pair, so it carries no transport content.
  (CIRC-1) lambda_t D D_p = D_p y_t - D r_t - sigma 2^t exactly.  Hence the
           digit-difference partial sum S_t = sum_{j<t} 2^{t-1-j}(q_j - p_j)
           equals -lambda_t identically: the wrap-bit differences p_t - q_t
           have PINNED partial sums, so no theorem about their "biased runs"
           is available as an independent input.
  (CIRC-2) Omega(t) := D lambda_t D_p + sigma(2^t - 2^u) = D_p y_t - D r_t
           - sigma 2^u exactly.  Since r_t and u are functions of t alone,
           "Omega(t) >= -E" is logically equivalent to
           "y_t >= (D r_t + sigma 2^u - E)/D_p" -- a lower bound on the very
           minimum to be bounded.
  (XCHK)   Cross-check against the transport route's recorded brick:
           33363*7153 + 2^4 = 47*5077565, with 47 the exact transported carry
           at the (19,12)->(27,17), sigma=-1 minimizing offset of the guarded
           window.

Nothing here bounds any windowed coset minimum, and nothing here is a
divergence statement: (CIRC-1)/(CIRC-2) are obstruction facts about one
proposed route, not repulsion.
"""

from __future__ import annotations

import math
import sys

sys.set_int_max_str_digits(1000000)

SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
WINDOW = 200000
PINNED_T = 199999

FAILURES: list[str] = []


def check(tag: str, cond: bool, detail: str) -> None:
    print(f"[{'OK ' if cond else 'FAIL'}] {tag}: {detail}")
    if not cond:
        FAILURES.append(tag)


# ---------------------------------------------------------------- arithmetic

_SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _SMALL:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _split(n: int) -> int:
    for p in _SMALL:
        if n % p == 0:
            return p
    for c in range(1, 400):
        x = y = 2
        g = 1
        while g == 1:
            x = (x * x + c) % n
            y = (y * y + c) % n
            y = (y * y + c) % n
            g = math.gcd(abs(x - y), n)
        if g != n:
            return g
    raise RuntimeError(n)


def factorize(n: int) -> dict[int, int]:
    out: dict[int, int] = {}
    st = [n]
    while st:
        m = st.pop()
        if m == 1:
            continue
        if is_prime(m):
            out[m] = out.get(m, 0) + 1
            continue
        d = _split(m)
        st += [d, m // d]
    return dict(sorted(out.items()))


def order2(n: int) -> int:
    lam = 1
    for p, e in factorize(n).items():
        t = (p - 1) * p ** (e - 1)
        lam = lam * t // math.gcd(lam, t)
    o = lam
    for p in factorize(lam):
        while o % p == 0 and pow(2, o // p, n) == 1:
            o //= p
    return o


def head(y: int, d: int) -> bool:
    return y % 2 == 1 and 2 * y < d


def main() -> int:
    Ds = [abs((1 << A) - 3 ** K) for A, K in SPINE]

    print("=" * 74)
    print("EVIDENCE: rung-transfer break + circularity of the named repair")
    print("=" * 74)

    # ---- (LIFT), (COLL), (CHAIN) on the minimal cell
    dp, d = 5, 13
    inv = pow(dp, -1, d)
    check("setup", inv == 8 and Ds[1] == 5 and Ds[2] == 13,
          f"D_2=5, D_3=13, 5^-1 = {inv} mod 13")

    t, sg = 9, 1
    y = sg * pow(2, t, d) * inv % d
    s = (y * dp - sg * (1 << t)) // d
    r, o_p = s % dp, order2(dp)
    lam, u = (s - r) // dp, t % o_p
    check("LIFT", (y, s, r, lam, u) == (1, -39, 1, -8, 1)
          and head(y, d) and head(r, dp) and y * dp == 5
          and d * 1 - (1 << u) == 11 and not (y * dp >= d * 1 - (1 << u)),
          f"y={y} (head), s={s}, r={r} (previous head), lambda={lam}, u={u}; "
          f"period-reduced transfer asserts {y*dp} >= {d*1-(1<<u)} -- FALSE")

    fibers: dict[tuple[int, int], set[tuple[int, int]]] = {}
    yy = sg * inv % d
    for tt in range(o_p * order2(d)):
        if head(yy, d):
            ss = (yy * dp - sg * (1 << tt)) // d
            fibers.setdefault((tt % o_p, ss % dp), set()).add((tt, yy))
        yy = 2 * yy % d
    fib = fibers.get((1, 1), set())
    check("COLL", (1, 3) in fib and (9, 1) in fib,
          f"fiber (u,r)=(1,1) carries (t,y) = {sorted(fib)[:4]}: distinct "
          "representatives at one reduced coordinate")

    y0 = -inv % d
    s0 = (y0 * dp + 1) // d
    check("CHAIN", y0 == 5 and head(y0, d) and s0 == 2 and not head(s0 % dp, dp),
          f"sigma=-1, t=0: y={y0} is a current head, carry {s0} is even so not "
          "a previous head")

    # ---- (VAC)
    vac = []
    for i in range(1, len(SPINE)):
        if Ds[i - 1] == 1:
            continue
        num = Ds[i] - (1 << PINNED_T)
        vac.append(-((-num) // Ds[i - 1]))
    check("VAC", all(v <= 0 for v in vac),
          f"{len(vac)} non-base pairs, every ceil((D - 2^199999)/D_p) <= 0 "
          f"(all conductors below 2^149)")

    # ---- (CIRC-1) and (CIRC-2), every non-base pair, both signs
    bad1: list[tuple] = []
    bad2: list[tuple] = []
    badS: list[tuple] = []
    for i in range(1, len(SPINE)):
        dp, d = Ds[i - 1], Ds[i]
        if dp == 1:
            continue
        o_p = order2(dp)
        invD = pow(d % dp, -1, dp)
        for sg in (+1, -1):
            y = sg * pow(dp, -1, d) % d
            S = 0
            for t in range(300):
                r = -sg * pow(2, t, dp) * invD % dp
                num = y * dp - sg * (1 << t)
                if num % d:
                    bad1.append(("div", i, sg, t))
                    break
                s = num // d
                if s % dp != r:
                    bad1.append(("res", i, sg, t))
                lam = (s - r) // dp
                if lam * d * dp != dp * y - d * r - sg * (1 << t):
                    bad1.append(("A1", i, sg, t))
                if S != -lam:
                    badS.append((i, sg, t))
                uu = t % o_p
                omega = d * lam * dp + sg * ((1 << t) - (1 << uu))
                if omega != dp * y - d * r - sg * (1 << uu):
                    bad2.append((i, sg, t))
                if y * dp != d * r + sg * (1 << uu) + omega:
                    bad2.append(("12", i, sg, t))
                q = 1 if 2 * y >= d else 0
                p = 1 if 2 * r >= dp else 0
                S = 2 * S + (q - p)
                y = 2 * y % d
    check("CIRC-1.identity", not bad1,
          f"lambda_t D D_p = D_p y_t - D r_t - sigma 2^t exact at 14 cells x "
          f"300 offsets; violations={bad1[:3]}")
    check("CIRC-1.pinned", not badS,
          f"S_t = sum_(j<t) 2^(t-1-j)(q_j - p_j) = -lambda_t at 14 cells x 300 "
          f"offsets; violations={badS[:3]}")
    check("CIRC-2", not bad2,
          f"Omega(t) = D_p y_t - D r_t - sigma 2^u and the reconstruction "
          f"(12) is an identity, at 14 cells x 300 offsets; "
          f"violations={bad2[:3]}")

    # the bounded fluctuation: |D_p y_t - D r_t| < D D_p, so
    # lambda_t = -sigma 2^t/(D D_p) + theta_t with |theta_t| < 1
    badB = []
    for i in range(1, len(SPINE)):
        dp, d = Ds[i - 1], Ds[i]
        if dp == 1:
            continue
        invD = pow(d % dp, -1, dp)
        for sg in (+1, -1):
            y = sg * pow(dp, -1, d) % d
            for t in range(300):
                r = -sg * pow(2, t, dp) * invD % dp
                if abs(dp * y - d * r) >= d * dp:
                    badB.append((i, sg, t))
                y = 2 * y % d
    check("CIRC-1.bounded", not badB,
          "|D_p y_t - D r_t| < D D_p at every checked offset, so the lift is a "
          "deterministic exponential plus a fluctuation of absolute value < 1")

    # ---- (XCHK) against the transport route's recorded brick
    dp, d, sg = 7153, 5077565, -1
    T = d.bit_length() - 1
    y = sg * pow(dp, -1, d) % d
    mn, wt = None, None
    carries = {}
    for t in range(T + 1):
        if head(y, d):
            s = (y * dp - sg * (1 << t)) // d
            carries[t] = s
            if mn is None or y < mn:
                mn, wt = y, t
        y = 2 * y % d
    check("XCHK", mn == 33363 and carries[wt] == 47
          and 33363 * 7153 + (1 << 4) == 47 * 5077565 and wt == 4,
          f"guarded minimum {mn} at t={wt} with exact carry {carries[wt]}; "
          f"33363*7153 + 2^4 = {33363*7153 + 16} = 47*5077565 = "
          f"{47*5077565} -- reproduces the transport route's recorded brick")

    print("=" * 74)
    if FAILURES:
        print(f"EVIDENCE FAIL: {FAILURES}")
        return 1
    print("EVIDENCE PASS: every asserted identity and refutation holds")
    print("=" * 74)
    return 0


if __name__ == "__main__":
    sys.exit(main())
