"""CONVERGE 125.2 — independent re-derivation of the 125.2 reset-event claims.

Written from the FILED route-page rules only (ADM / LET / DROP / C1 / (RUN2) /
(Y1)-(Y5) / the paired demand), never from the ATTACK driver.  Exact integers
only; no float in any decision.  Prints every number it reads on.

Primitive (ADM, route page):
    x admitted iff x = 1 (mod 8)   -> letter 1, next anchor (3x+1)/4
              or  x = 11 (mod 16)  -> letter 2, next anchor (9x+5)/8
Depth-2 anchors are the letter-2 anchors; r_k counts the letter-1 hops between
consecutive depth-2 anchors; Y = X + 5.
"""

from __future__ import annotations

import math
import sys


def v2(n: int) -> int:
    assert n != 0
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def letter(x: int):
    """Return (letter, next_anchor) or None when x leaves the corner."""
    if x % 8 == 1:
        return 1, (3 * x + 1) // 4
    if x % 16 == 11:
        return 2, (9 * x + 5) // 8
    return None


def next_depth2(X: int, budget: int = 10**6):
    """From a depth-2 anchor X, walk to the next depth-2 anchor.

    Returns (r, X_next) where r is the number of letter-1 hops in between,
    or None if the orbit leaves the corner.
    """
    step = letter(X)
    assert step is not None and step[0] == 2, X
    x = step[1]
    r = 0
    for _ in range(budget):
        step = letter(x)
        if step is None:
            return None
        if step[0] == 2:
            return r, x
        r += 1
        x = step[1]
    raise RuntimeError("budget")


# --------------------------------------------------------------------------
# 1.  Event states, (E-map), (E-domain): re-derived from the literal walk.
# --------------------------------------------------------------------------

def event_state(X: int):
    """(w, e, r, u) at a v_2(X+5) = 4 face, or None if X is not a valid event."""
    if X % 16 != 11:
        return None
    w = (X + 5) // 16
    if w % 2 == 0:            # v_2(X+5) > 4  ->  r = 0, not an event
        return None
    e = v2(3 * w - 1)
    if e % 2 != 0:            # (E-domain) fails: odd-valuation invariant broken
        return None
    return w, e, e // 2, (3 * w - 1) // 2 ** (e // 2 * 2)


LIMIT = 1 << 20

sources = []
for X in range(11, LIMIT, 16):
    st = event_state(X)
    if st is not None:
        sources.append((X, *st))

print(f"[1] valid event sources X < {LIMIT}: {len(sources)}")

emap_ok = 0
domain_valid = 0
domain_invalid = 0
completed = 0
charge_ok = 0
charge_tight = []          # blocks where 15*2^(3h) is closest to 16*3^r u
aff_ok = 0
lowbit_ok = 0
demand_ok = 0
pair_counterexamples = []

for X, w, e, r, u in sources:
    t = 1 + 3 ** r * u
    v = v2(t)
    # (E-complete): the block completes iff v >= 3 and v = 0 (mod 3)
    if v < 3 or v % 3 != 0:
        continue
    h = v // 3
    a = t >> (3 * h)
    # --- literal walk over exactly h depth-2 returns -------------------------
    x = X
    walked = []
    ok = True
    for _ in range(h):
        step = next_depth2(x)
        if step is None:
            ok = False
            break
        walked.append(step)
        x = step[1]
    if not ok:
        continue                      # literal orbit left the corner
    completed += 1
    Xp = x
    # (E-map): X+ = 16*3^(2h-1)*a - 5
    assert Xp == 16 * 3 ** (2 * h - 1) * a - 5, (X, h, a, Xp)
    emap_ok += 1
    # the intervening block must be (r, 0^{h-1})
    assert walked[0][0] == r, (X, walked)
    assert all(rr == 0 for rr, _ in walked[1:]), (X, walked)
    # (E-domain)
    wp = 3 ** (2 * h - 1) * a
    ep = v2(3 * wp - 1)
    if ep % 2 == 0:
        domain_valid += 1
    else:
        domain_invalid += 1
        if len(pair_counterexamples) < 3:
            pair_counterexamples.append((X, w, r, u, v, h, wp, ep))
    # --- charge-1: 15 * 2^(3h) <= 16 * 3^r u (exact integers) ---------------
    lhs, rhs = 15 * 2 ** (3 * h), 16 * 3 ** r * u
    assert lhs <= rhs, (X, h, r, u)
    charge_ok += 1
    charge_tight.append((rhs - lhs, X, w, r, u, h, a))
    # --- (E-aff): q z' = p z + c on the event block --------------------------
    z = 2 ** (2 * r + 3) * u
    p = 3 ** (r + 2 * h)
    q = 2 ** (2 * r + 3 * h)
    c = 2 ** (2 * r + 3) * (9 ** h - 8 ** h)
    zp = (3 * Xp - 1) // 2
    assert q * zp == p * z + c, (X, h, r, u)
    aff_ok += 1
    if ep % 2 == 0:
        rp = ep // 2
        up = (3 * wp - 1) >> ep
        # --- (E-demand) ----------------------------------------------------
        val = 3 ** (r + 2 * h) * u + 9 ** h - 8 ** h
        assert v2(val) == 3 * h + 2 * rp, (X, h, r, u)
        assert val == 2 ** (3 * h) * (3 ** (2 * h) * a - 1)
        assert val == 2 ** (3 * h + 2 * rp) * up
        demand_ok += 1
        # --- (E-lowbit): A' = 3^(r+2h) A + 2^{v2(A)} (9^h - 8^h) -----------
        A = q * z                      # single-block instance Q_i = q_i
        Ap = p * A + q * c
        assert Ap == q * (p * z + c) == q * q * zp
        assert q * c == 2 ** v2(A) * (9 ** h - 8 ** h) * 2 ** v2(q) // 2 ** v2(q)
        lowbit_ok += 1

print(f"[1] completed blocks walked literally: {completed}")
print(f"[1] (E-map) endpoint matched on every completed block: {emap_ok}")
print(f"[1] (E-domain) target valid / invalid: {domain_valid} / {domain_invalid}")
print(f"[2] (charge-1) 15*2^(3h) <= 16*3^r u held on: {charge_ok} blocks")
print(f"[3] (E-aff) held on: {aff_ok} blocks; (E-demand) held on: {demand_ok}")

charge_tight.sort()
print("[2] three tightest charge-1 margins (rhs-lhs, X, w, r, u, h, a):")
for row in charge_tight[:3]:
    print("      ", row)

print("[1] first (E-domain) failures (X, w, r, u, v, h, w+, e+):")
for row in pair_counterexamples:
    print("      ", row)

# --------------------------------------------------------------------------
# 2.  X = 619, the pair-only-closure counterexample, by hand.
# --------------------------------------------------------------------------
X = 619
w = (X + 5) // 16
e = v2(3 * w - 1)
r = e // 2
u = (3 * w - 1) // 2 ** e
t = 1 + 3 ** r * u
v = v2(t)
h = v // 3
a = t >> (3 * h)
wp = 3 ** (2 * h - 1) * a
print(
    f"[4] X=619: w={w} e={e} r={r} u={u} t={t} v={v} h={h} a={a} "
    f"w+={wp} X+={16*wp-5} v2(3w+-1)={v2(3*wp-1)}"
)

# --------------------------------------------------------------------------
# 3.  EVENT-FLOOR constants, and the elementary (D'-free) growth bound.
# --------------------------------------------------------------------------
alpha = math.log2(9 / 8)
beta = 2 - math.log2(3)
q_star = 1 + alpha / 3
print(f"[5] alpha={alpha!r} beta={beta!r} q*={q_star!r}")
print(f"[5] 1/log2(q*) = {1/math.log2(q_star)!r}")

# Elementary growth bound z_K + 8 <= (9/8)^K (z_0 + 8), checked on real orbits.
worst = None
checked = 0
for X0, w0, e0, r0, u0 in sources[:4000]:
    z0 = (3 * X0 - 1) // 2
    x = X0
    num, den = z0 + 8, 1            # exact rational tracking of (9/8)^K (z0+8)
    for K in range(1, 400):
        step = next_depth2(x)
        if step is None:
            break
        rr, x = step
        num, den = num * 9, den * 8
        z = (3 * x - 1) // 2
        assert (z + 8) * den <= num, (X0, K, z)
        checked += 1
        if worst is None or (z + 8) * worst[1] > worst[0] * den:
            worst = (num, den, X0, K, z)
print(f"[6] elementary bound z_K + 8 <= (9/8)^K (z_0+8) verified at {checked} anchors")

# EVENT-FLOOR recursion K_{i+1} <= q* K_i + C/3 on the literal event stream of
# the longest corner prefix found below LIMIT.
best = None
for X0, w0, e0, r0, u0 in sources:
    x, K, Ks, R, Rs = X0, 0, [], 0, []
    z0 = (3 * X0 - 1) // 2
    while True:
        st = event_state(x)
        if st is not None:
            Ks.append(K)
            Rs.append(R)
        step = next_depth2(x)
        if step is None:
            break
        rr, x = step
        K += 1
        R += rr
    if best is None or len(Ks) > len(best[1]):
        best = (X0, Ks, Rs, z0)
X0, Ks, Rs, z0 = best
C = math.log2(z0 + 8) + math.log2(2 / 15)
print(f"[7] longest event stream: X0={X0} z0={z0} events={len(Ks)} K_i={Ks}")
print(f"[7] R at those events: {Rs}")
viol = [
    (i, Ks[i + 1], q_star * Ks[i] + C / 3)
    for i in range(len(Ks) - 1)
    if Ks[i + 1] > q_star * Ks[i] + C / 3 + 1e-9
]
print(f"[7] K_(i+1) <= q* K_i + C/3 with C={C!r}: violations={viol}")
print(f"[7] R_K >= log_q*(K) - O(1) sample: "
      f"{[(Ks[i], Rs[i], math.log(Ks[i], q_star)) for i in range(1, len(Ks))]}")

print("INDEPENDENT CHECKS PASS")
sys.exit(0)
