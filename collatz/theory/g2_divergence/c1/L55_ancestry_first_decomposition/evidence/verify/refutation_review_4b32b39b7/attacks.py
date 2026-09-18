#!/usr/bin/env python3
"""Reviewer's independent legs for L55 (fresh-context refutation review).

Routes differ structurally from the author's evidence/main.py:

* membership is decided per orbit by Brent's cycle detection with a
  raising step cap -- no shared memo table, no shortcut through earlier
  results;
* the ray count in (c) is enumerated explicitly (while 2^k m <= x) --
  no bit-length floor-log -- and the identity is tested at EVERY
  integer x in [1, X], on both maps;
* (b) preimage sets are found by brute force over all y <= 2x and
  compared with L12's frozen statement and the mod-6 criteria;
* (b) second half ("backward tree above a 3-multiple is exactly the
  ray") is tested FORWARD: every n <= X whose orbit hits m must be
  2^k m;
* (d) is tested as a set identity {i : C^i(n) == 0 (mod 3)} == [0, a];
* (e) residual structure on the cousin: the residual is a union of full
  rays and its 3-multiple part equals {n : 3 | n, 3 oddpart(n) - 1 in
  unit part};
* the two cousin cycles are recomputed and their elements printed.

Exit 0 iff every attack fails to refute. No third-party packages; no
import of the repository's tools package (deliberate: an independent
implementation of v2 / odd part).
"""

import sys

X = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
FAST = len(sys.argv) > 2 and sys.argv[2] == "fast"  # skip the quadratic legs
CAP = 10**6


def c_plus(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def c_minus(n):
    return n // 2 if n % 2 == 0 else 3 * n - 1


def v2(n):
    a = 0
    while n % 2 == 0:
        n //= 2
        a += 1
    return a


def oddpart(n):
    while n % 2 == 0:
        n //= 2
    return n


def reaches_one(step, n):
    """Brent's algorithm: returns True iff the orbit of n hits 1.

    Raises if neither 1 nor a cycle is found within CAP steps.
    """
    power = lam = 1
    tortoise = n
    hare = step(n)
    steps = 0
    if n == 1:
        return True
    while tortoise != hare:
        if hare == 1:
            return True
        if power == lam:
            tortoise = hare
            power *= 2
            lam = 0
        hare = step(hare)
        lam += 1
        steps += 1
        if steps > CAP:
            raise RuntimeError(f"orbit of {n} unresolved after {CAP} steps")
    # a cycle was found; 1 is on it iff the cycle contains 1
    m = tortoise
    for _ in range(lam):
        if m == 1:
            return True
        m = step(m)
    return False


def brute_preimages(step, x):
    """All y in [1, 2x] with step(y) == x (any preimage satisfies y <= 2x)."""
    return sorted(y for y in range(1, 2 * x + 1) if step(y) == x)


def orbit_hits(step, n, target, cap=CAP):
    """True iff the orbit of n (k >= 0 steps) reaches target before
    reaching a cycle-or-1 terminal; used only for 3-multiple targets,
    which are never periodic, so 'hit or pass 1 / cycle' is decisive."""
    seen = set()
    m = n
    for _ in range(cap):
        if m == target:
            return True
        if m == 1 or m in seen:
            return False
        seen.add(m)
        m = step(m)
    raise RuntimeError(f"orbit of {n} unresolved after {cap} steps")


failures = []


def attack(name, ok, detail=""):
    tag = "survived" if ok else "REFUTED"
    print(f"  [{tag}] {name}" + (f" -- {detail}" if detail else ""))
    if not ok:
        failures.append(name)


for label, step, sign, bclass, lclass in (
    ("C", c_plus, 1, 4, 1),
    ("Cm", c_minus, -1, 2, 2),
):
    print(f"== map {label}, X = {X} ==")
    anc = {n: reaches_one(step, n) for n in range(1, X + 1)}
    nonmembers = [n for n in range(1, X + 1) if not anc[n]]
    print(f"  members <= X: {X - len(nonmembers)}, nonmembers: {len(nonmembers)}"
          + (f", first nonmembers {nonmembers[:8]}" if nonmembers else ""))

    # (a) ray-wise: for every odd m <= X, every 2^k m <= X shares m's membership.
    bad = []
    for m in range(1, X + 1, 2):
        k = 0
        while (m << k) <= X:
            if anc[m << k] != anc[m]:
                bad.append((m, k))
            k += 1
    attack(f"[{label}] (a) rays are membership-homogeneous", not bad, str(bad[:5]))
    attack(f"[{label}] (a) edge: 1, and every power of two <= X, are members",
           anc[1] and all(anc[1 << k] for k in range(X.bit_length())))

    # (b) brute-force preimage sets vs L12 / mirror criteria.
    bad = []
    for x in range(1, (X // 2 if not FAST else 200) + 1):
        pre = brute_preimages(step, x)
        expected = [2 * x]
        if x % 6 == bclass:
            expected = sorted([2 * x, (x - sign) // 3])
        if pre != expected:
            bad.append((x, pre, expected))
        if len(pre) == 2:
            if x % 3 != lclass or x % 3 == 0:
                bad.append(("branching non-unit", x))
            y = min(pre)
            if y % 2 != 1 or y < 1:
                bad.append(("odd preimage not odd positive", x, y))
    attack(f"[{label}] (b) brute-force preimage sets == {{2x}} + odd y iff x == {bclass} (mod 6)",
           not bad, str(bad[:3]))

    # (b) second half, forward: ancestors <= X of a 3-multiple m are exactly 2^k m.
    # Each orbit (to 1 or to its first repeat) is computed once; a 3-multiple is
    # never periodic (by (d)), so "m in orbit(n)" decides ancestry exactly.
    hits = {m: set() for m in range(3, X + 1, 3)}
    for n in range(1, X + 1):
        seen = set()
        m = n
        while m != 1 and m not in seen:
            seen.add(m)
            if m % 3 == 0 and m <= X:
                hits[m].add(n)
            m = step(m)
    bad = []
    for m in range(3, X + 1, 3):
        ray = {m << k for k in range(X.bit_length()) if (m << k) <= X}
        if hits[m] != ray:
            bad.append((m, sorted(hits[m] ^ ray)[:5]))
    attack(f"[{label}] (b) forward: ancestors <= X of every 3-multiple m <= X are exactly the rays",
           not bad, str(bad[:3]))
    attack(f"[{label}] (b) forward: no 3-multiple <= X is periodic (orbit never returns to it)",
           all(not orbit_hits(step, step(m), m) for m in range(3, X + 1, 3)))

    # (c) identity at EVERY integer x in [1, X]; ray count by explicit enumeration.
    lhs = 0
    bad = []
    for x in range(1, (X if not FAST else 300) + 1):
        if x % 3 == 0 and anc[x]:
            lhs += 1
        rhs = 0
        for m in range(3, x + 1, 6):
            if anc[m]:
                t = m
                while t <= x:
                    rhs += 1
                    t *= 2
        if lhs != rhs:
            bad.append((x, lhs, rhs))
    attack(f"[{label}] (c) identity at every x in [1, {X if not FAST else 300}] (explicit ray enumeration)",
           not bad, str(bad[:3]))
    # (c) power-of-two crossings: x = 2^j m and x = 2^j m - 1 for odd 3-multiple members m.
    bad = []
    for m in range(3, X + 1, 6):
        if not anc[m]:
            continue
        j = 0
        while (m << j) <= X:
            for x in ((m << j), (m << j) - 1):
                if x < 1:
                    continue
                l = sum(1 for n in range(3, x + 1, 3) if anc[n])
                r = sum((x // mm).bit_length() for mm in range(3, x + 1, 6) if anc[mm])
                if l != r:
                    bad.append((m, j, x, l, r))
            j += 1
        if len(bad) > 3:
            break
    attack(f"[{label}] (c) identity at every power-of-two crossing x = 2^j m, 2^j m - 1 (bit-length form)",
           not bad, str(bad[:3]))

    # (d) set identity {i : step^i(n) == 0 mod 3} == [0, a], orbit followed to 1 or cycle.
    bad = []
    for n in range(3, X + 1, 3):
        a = v2(n)
        zero_steps = []
        seen = set()
        m = n
        i = 0
        landing = None
        while True:
            if m % 3 == 0:
                zero_steps.append(i)
            if i == a + 1:
                landing = m
            if m == 1 or m in seen:
                break
            seen.add(m)
            m = step(m)
            i += 1
            if i > CAP:
                raise RuntimeError(n)
        if zero_steps != list(range(a + 1)) or landing != 3 * oddpart(n) + sign or landing % 3 != lclass:
            bad.append((n, a, zero_steps[:6], landing))
    attack(f"[{label}] (d) {{i : C^i(n) == 0 mod 3}} == [0, v2(n)] and landing == {lclass} (mod 3), all 3|n <= X",
           not bad, str(bad[:3]))
    attack(f"[{label}] (d) unit closure pointwise on [1, X]",
           all(step(u) % 3 != 0 for u in range(1, X + 1) if u % 3 != 0))
    # (d) a = 0 emphasis: odd 3-multiples exit at step 1.
    attack(f"[{label}] (d) a = 0: odd 3-multiples land on a unit at step 1",
           all(step(n) % 3 == lclass for n in range(3, X + 1, 6)))

    # (e) one-step equivalence for every n <= X (not only odd), including n = 1.
    attack(f"[{label}] (e) n in Anc iff step(n) in Anc, every n <= X (step(n) decided by fresh orbit)",
           all(anc[n] == reaches_one(step, step(n)) for n in range(1, X + 1)))
    # (e) unit reduction, landing membership decided by a fresh orbit (no table).
    attack(f"[{label}] (e) 3|n in Anc iff 3 oddpart(n) {'+' if sign > 0 else '-'} 1 in Anc",
           all(anc[n] == reaches_one(step, 3 * oddpart(n) + sign) for n in range(3, X + 1, 3)))
    # (e) residual: full rays and 3-part determined by unit part.
    resid = set(nonmembers)
    unit_part = {n for n in resid if n % 3 != 0}
    three_part = {n for n in resid if n % 3 == 0}
    predicted_three = {n for n in range(3, X + 1, 3) if not reaches_one(step, 3 * oddpart(n) + sign)}
    ray_full = all((oddpart(n) in resid) for n in resid) and all(
        all(((m << k) in resid) for k in range(X.bit_length()) if (m << k) <= X)
        for m in resid if m % 2 == 1)
    attack(f"[{label}] (e) residual <= X is a union of full rays (restricted to [1, X])", ray_full)
    attack(f"[{label}] (e) residual 3-part == {{3|n : landing unit not in Anc}}",
           three_part == predicted_three,
           f"|unit part| = {len(unit_part)}, |3-part| = {len(three_part)}")
    # (e) equivalence direction check on this map: Units subset Anc  <=>  Anc == Z+ (both sides same truth value on [1,X])
    units_in = all(anc[u] for u in range(1, X + 1) if u % 3 != 0)
    all_in = all(anc[n] for n in range(1, X + 1))
    attack(f"[{label}] (e) on [1, X]: (Units subset Anc) == (Anc == all) -- both {units_in}",
           units_in == all_in)

# cousin cycles by hand-checkable recomputation
def cycle_of(step, seed):
    seen = []
    m = seed
    while m not in seen:
        seen.append(m)
        m = step(m)
    return seen[seen.index(m):]

cyc5 = cycle_of(c_minus, 5)
cyc17 = cycle_of(c_minus, 17)
print("  Cm cycle of 5:", cyc5)
print("  Cm cycle of 17:", cyc17, "length", len(cyc17))
attack("[Cm] 5-cycle is 5,14,7,20,10 and avoids 1", cyc5 == [5, 14, 7, 20, 10])
attack("[Cm] 17-cycle avoids 1 and contains 17", 17 in cyc17 and 1 not in cyc17)
attack("[Cm] the three cycles {1,2}, 5-cycle, 17-cycle contain no 3-multiple",
       all(m % 3 != 0 for m in [1, 2] + cyc5 + cyc17))
attack("[C] the cycle {1,2,4} contains no 3-multiple", all(m % 3 != 0 for m in cycle_of(c_plus, 1)))

print()
if failures:
    print(f"REFUTATIONS ({len(failures)}): " + "; ".join(failures))
    sys.exit(1)
print("ALL ATTACKS SURVIVED")
sys.exit(0)
