"""Grader's independent spot-check of L55's two most load-bearing steps.

Route: membership by a recursive-free memoised depth-first walk over the
functional graph (neither the author's per-orbit seen-set with table
shortcut nor the reviewer's Brent detection); (c) checked at EVERY x <= X
against a direct enumeration of the set on the left, with the right side's
floor-log computed by repeated halving of floor(x/m) (no bit_length, no
2^k enumeration); (e) checked as the exact set equality between the
3-multiple residual and the preimage of the unit residual under the
landing map, and the equivalence checked on both maps. Also the mirror
(b) criterion by solving 3y +- 1 = x directly.
"""
import sys
X = int(sys.argv[1]) if len(sys.argv) > 1 else 3000

def mk(sign):
    return lambda n: n // 2 if n % 2 == 0 else 3 * n + sign

def membership(step, X):
    # colour-based walk: 0 unknown, 1 member, 2 nonmember
    col = {1: 1}
    for s in range(1, X + 1):
        path = []
        m = s
        while m not in col:
            if m in path:  # cycle closed without meeting 1 -> all nonmembers
                for p in path: col[p] = 2
                break
            path.append(m)
            m = step(m)
        else:
            v = col[m]
            for p in path: col[p] = v
    return {n: col[n] == 1 for n in range(1, X + 1)}

def flog2(F):  # floor(log_2 F) by repeated halving, F >= 1
    L = 0
    while F > 1:
        F //= 2; L += 1
    return L

def oddpart(n):
    while n % 2 == 0: n //= 2
    return n

bad = []
for label, sign in (("C", 1), ("Cm", -1)):
    step = mk(sign)
    anc = membership(step, X)
    # (c) at every x
    for x in range(1, X + 1):
        lhs = len({n for n in range(1, x + 1) if n % 3 == 0 and anc[n]})
        rhs = sum(flog2(x // m) + 1 for m in range(1, x + 1) if m % 2 == 1 and m % 3 == 0 and anc[m])
        if lhs != rhs: bad.append((label, "c", x, lhs, rhs))
    # (e) exact set equality of the 3-multiple residual with the landing preimage of the unit residual
    resid = {n for n in range(1, X + 1) if not anc[n]}
    U = {n for n in resid if n % 3 != 0}
    T = {n for n in resid if n % 3 == 0}
    def in_anc(v):  # decide a value possibly beyond X by a fresh walk
        seen = set(); m = v
        while m != 1 and m not in seen:
            if m in anc: return anc[m]
            seen.add(m); m = step(m)
        return m == 1
    T_pred = {n for n in range(3, X + 1, 3) if not in_anc(3 * oddpart(n) + sign)}
    if T != T_pred: bad.append((label, "e-residual", sorted(T ^ T_pred)[:5]))
    # (e) pointwise one-step equivalence for odd m incl. m = 1
    for m in range(1, X + 1, 2):
        if anc[m] != in_anc(3 * m + sign): bad.append((label, "e-onestep", m))
    # (e) equivalence: both sides same truth value on [1, X]
    if all(anc[u] for u in range(1, X + 1) if u % 3) != all(anc.values()): bad.append((label, "e-equiv"))
    # (b) criterion: odd y with 3y + sign = x exists iff x % 6 == (4 if sign == 1 else 2)
    for x in range(1, X + 1):
        ys = [y for y in range(1, x + 1) if y % 2 == 1 and 3 * y + sign == x]
        if (len(ys) == 1) != (x % 6 == (4 if sign == 1 else 2)): bad.append((label, "b", x, ys))
    # (d) exit-step set identity
    for n in range(3, X + 1, 3):
        a = 0; t = n
        while t % 2 == 0: t //= 2; a += 1
        m = n; zeros = []; seen = set(); i = 0
        while True:
            if m % 3 == 0: zeros.append(i)
            if m == 1 or m in seen: break
            seen.add(m); m = step(m); i += 1
        if zeros != list(range(a + 1)): bad.append((label, "d", n, zeros))
    print(f"[{label}] members {sum(anc.values())}/{X}, |U|={len(U)}, |T|={len(T)}")
print("BAD:", bad[:10] if bad else "none")
sys.exit(1 if bad else 0)
