"""The drift is a 3-power twist on the same low 2-window -- route checker.

D_p = |2^{A_p} - 3^{K_p}|  ==>  2^{A_p} === 3^{K_p} (mod D_p).
Straight (u = r + n v, Delta = (n+1) A_p):
    2^{-Delta} === 3^{-(n+1) K_p}   ==>  s_t = [sigma' 3^{-(n+1)K_p} D_pp^{-1} 2^t]_{D_p}
    -- the 2-offset is UNSHIFTED.
Turn (u + r = m v, Delta = A_p + a, and a + R = m A_p, c + S = m K_p):
    2^{-Delta} = 2^{-A_p - a} === 3^{-K_p} 2^{R - m A_p} === 3^{-K_p-m K_p} 2^{R}
    ==>  s_t = [sigma' 3^{S - K_p - m K_p} D_pp^{-1} 2^{t+R}]_{D_p}
    -- a SHORT positive shift by R = A_{pp}, no period-deep offset.

Every check is exit-determining.
"""

from __future__ import annotations

import sys


FAILURES: list[str] = []
CHECKS = 0


def check(ok: bool, label: str, detail: str = "") -> None:
    global CHECKS
    CHECKS += 1
    print(("PASS " if ok else "FAIL ") + label + (f" :: {detail}" if detail else ""))
    if not ok:
        FAILURES.append(label)


SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
PAIRS = [(SPINE[i - 2], SPINE[i - 1], SPINE[i]) for i in range(2, len(SPINE))]


def Ez(z):
    return (1 << z[0]) - 3 ** z[1]


def cond(z):
    return abs(Ez(z))


def sgn(n):
    return 1 if n > 0 else (-1 if n < 0 else 0)


def carry(v, cur, sigma, t):
    Dp, D = cond(v), cond(cur)
    y = sigma * pow(Dp, -1, D) * pow(2, t, D) % D
    num = y * Dp - sigma * (1 << t)
    assert num % D == 0
    return y, num // D


# the conductor congruence itself
cc_ok = all(pow(2, z[0], cond(z)) == pow(3, z[1], cond(z))
            for z in SPINE if cond(z) > 1)
check(cc_ok, "N2(i) conductor congruence 2^{A} === 3^{K} (mod D) at every rung",
      f"checked at {sum(1 for z in SPINE if cond(z) > 1)} rungs with D > 1")

# the SEPARATE drift equality at the three turns (the display on
# the route page): 2^{-Delta} === 3^{-(m+1)K_p} 2^{R} (mod D_p).
# Multiplied through it is 3^{(m+1)K_p} === 2^{(m+1)A_p}, the
# conductor congruence raised to the (m+1)-st power, since
# Delta + R = (m+1)A_p at a turn.
sep_rows = []
sep_ok = True
for (r, v, cur) in PAIRS:
    u = (cur[0] - v[0], cur[1] - v[1])
    du = (u[0] - r[0], u[1] - r[1])
    if du[0] % v[0] == 0 and du[1] * v[0] == du[0] * v[1]:
        continue                                  # straight
    tot = (u[0] + r[0], u[1] + r[1])
    m = tot[0] // v[0]
    Dp = cond(v)
    delta = v[0] + u[0]
    lhs = pow(pow(2, delta, Dp), -1, Dp)
    rhs = pow(pow(3, (m + 1) * v[1], Dp), -1, Dp) * pow(2, r[0], Dp) % Dp
    sep_ok = sep_ok and lhs == rhs and delta + r[0] == (m + 1) * v[0]
    sep_rows.append(f"{v}->{cur}: 2^-{delta}={lhs}, "
                    f"3^-({m + 1}*K_p)*2^{r[0]}={rhs}")
check(sep_ok and len(sep_rows) == 3,
      "N2(i-b) SEPARATE turn drift equality 2^{-Delta} === 3^{-(m+1)K_p} 2^{R} "
      "(mod D_p) at every turn, residues printed",
      "; ".join(sep_rows))

bad = None
cells = 0
forms = []
for (r, v, cur) in PAIRS:
    Dp, Dpp, D = cond(v), cond(r), cond(cur)
    eps, eta = sgn(Ez(cur)), sgn(Ez(r))
    u = (cur[0] - v[0], cur[1] - v[1])
    du = (u[0] - r[0], u[1] - r[1])
    straight = du[0] % v[0] == 0 and du[1] * v[0] == du[0] * v[1]
    for sigma in (1, -1):
        if straight:
            n = du[0] // v[0]
            sp = -sigma * eps * eta
            three = pow(pow(3, (n + 1) * v[1], Dp), -1, Dp)   # 3^{-(n+1)K_p}
            shift = 0
            form = f"straight n={n}: 3^-({n+1})K_p, shift 0"
        else:
            tot = (u[0] + r[0], u[1] + r[1])
            m = tot[0] // v[0]
            assert tot[1] * v[0] == tot[0] * v[1]
            sp = sigma * eps * eta
            e3 = r[1] - v[1] - m * v[1]                       # S - K_p - m K_p
            three = (pow(3, e3, Dp) if e3 >= 0
                     else pow(pow(3, -e3, Dp), -1, Dp))
            shift = r[0]                                      # +R = A_pp
            form = f"turn m={m}: 3^({e3}), shift +{shift}"
        base = sp * three % Dp * pow(Dpp, -1, Dp) % Dp * pow(2, shift, Dp) % Dp
        for t in range(D.bit_length()):
            _, s = carry(v, cur, sigma, t)
            cells += 1
            if s != base * pow(2, t, Dp) % Dp:
                bad = (v, cur, sigma, t, form)
                break
        if bad:
            break
    forms.append(f"{v}->{cur}: {form}")
    if bad:
        break
check(bad is None,
      "N2(ii) 3-TWIST FORM reproduces every guarded carry with NO period-deep "
      "offset",
      f"{cells} cells; " + "; ".join(forms) if bad is None else str(bad))

# the shifts are tiny compared with the 2-orbit period the erased-phase
# presentation used
check(all(abs(r[0]) <= 84 for (r, v, cur) in PAIRS),
      "N2(iii) every turn shift is a ladder exponent (<= 84), not a period-deep "
      "offset",
      "the erased-phase canonical offset at the (19,12) rung was 1686 = "
      "ord_7153(2) - 19; the 3-twist form needs shift 0 there")

# and: the erased-phase route's discrete log is what the 3-twist AVOIDS.
# Show the two forms agree at the (19,12)->(27,17) cell, t = 0.
_, s0 = carry((19, 12), (27, 17), -1, 0)
Dp = cond((19, 12))
twist = pow(pow(3, 12, Dp), -1, Dp) * pow(cond((8, 5)), -1, Dp) % Dp
phase = pow(cond((8, 5)), -1, Dp) * pow(2, 1686, Dp) % Dp
check(s0 == twist % Dp == phase % Dp == 450,
      "N2(iv) at the K3 cell the 3-twist form and the 1686-phase form agree",
      f"s_0 = {s0}; 3-twist value = {twist}; 2^1686-phase value = {phase}")

print()
print(f"CHECKS={CHECKS} FAILURES={len(FAILURES)}")
if FAILURES:
    print("FAILED: " + "; ".join(FAILURES))
    sys.exit(1)
print("RESULT PASS")
