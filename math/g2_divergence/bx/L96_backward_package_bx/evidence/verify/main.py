#!/usr/bin/env python3
"""V5 original attacks on L96 (backward package BX).

A1: Theorem D (D1)+(D2) at level k = 3 -- the filed evidence stops at
    k = 2; if the level-drop bookkeeping or the enabled-class
    bijection were subtly wrong at deeper levels, this catches it.
    Both signs, arithmetic collapse windows (C1 = 1).
A2: Theorem D with the CLASS-LEVEL C1-windows on a perturbed-size
    class-A member: genuine T with s(n) = n + (n mod 7), C1 = 16,
    s~ = s + 32. The filed evidence only tests s = id (arithmetic
    collapse), so the window arithmetic (2/3)x + 2*C1 is untested
    there. Also tests the tighter (4/3)C1 window the proof actually
    derives.
A3: Theorem M+(e) converse on a FRESH unmixed j = 2 member:
    offsets b(1) = 1, b(3) = 13 (both = 1 mod 3), which satisfies
    (WD) and (Nd) (residues 1,3,5,7 mod 8 -> 2,3,0,1 mod 4).
    Claim: threshold form -- enabled set is exactly
    {x = 2 mod 3} above per-offset thresholds, at most one odd
    preimage everywhere, level-1 transport holds.

Exit 0 iff every attack fails to kill.
"""
import sys

ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= ok
    print(f"  [{'ok' if ok else 'KILL'}] {name}")


def t_b(n, eps):
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


def ancestors(root, eps, n_max, terminals, max_steps=10 ** 4):
    members = set()
    for z in range(1, n_max + 1):
        n = z
        for _ in range(max_steps):
            if n == root:
                members.add(z)
                break
            if n in terminals:
                break
            n = t_b(n, eps)
        else:
            return None
    return members


TMINUS_CYCLES = frozenset(
    {1} | {5, 7, 10}
    | {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34})


def run_diff_system(anc, eps, k_values, stilde, window, grid, tag):
    """Check (D1)/(D2) with size s~ = stilde(z) and D2 target
    argument window(x); returns (d1_ok, d2_ok, nonzero cells)."""
    d1 = d2 = True
    nonzero = 0
    for k in k_values:
        mod = 3 ** k

        def f(a, x, mod=mod):
            return sum(1 for z in anc
                       if z % mod == a and stilde(z) <= x)

        for a in range(mod):
            for x in grid:
                fa = f(a, x)
                nonzero += fa > 0
                d1 &= f((2 * a) % mod, 2 * x) >= fa
                if a % 3 == (2 * eps) % 3:
                    c = (((2 * a - eps) % mod) // 3) % (mod // 3)
                    y = window(x)
                    big = sum(f(b, y) for b in range(mod)
                              if b % (mod // 3) == c)
                    d2 &= big >= fa
    report(f"{tag}: (D1) holds", d1)
    report(f"{tag}: (D2) holds", d2)
    report(f"{tag}: non-trivial ({nonzero} nonzero cells)", nonzero > 50)


# ---- A1: k = 3, both signs, arithmetic collapse (C1 = 1) ----------
N = 1500 if "--quick" in sys.argv[1:] else 6000
grid = range(30, N // 2, 97)
for eps, root, terms in ((1, 8, {1, 2}), (-1, 2, TMINUS_CYCLES)):
    anc = ancestors(root, eps, N, terms)
    report(f"A1 eps={eps:+d}: ancestors resolve", anc is not None)
    run_diff_system(anc, eps, (3,), lambda z: z + 2,
                    lambda x: (2 * x) // 3 + 2, grid,
                    f"A1 eps={eps:+d} k=3")

# ---- A2: perturbed s, class-level windows, k in {1,2,3} -----------
# s(n) = n + (n mod 7); verify Ax2 with C1 = 16 first, honestly.
def s_pert(n):
    return n + (n % 7)


ax2 = True
for n in range(1, 3 * N):
    if n % 2 == 0:
        ax2 &= abs(2 * s_pert(n // 2) - s_pert(n)) <= 2 * 16
    else:
        ax2 &= abs(2 * s_pert(t_b(n, 1)) - 3 * s_pert(n)) <= 2 * 16
report("A2: Ax2 holds for s(n)=n+(n mod 7) with C1=16", ax2)

anc = ancestors(8, 1, N, {1, 2})
report("A2: ancestors resolve", anc is not None)
grid2 = range(100, N, 331)
# theorem window: (2/3)x + 2 C1 = (2/3)x + 32 (floor is tighter=safe)
run_diff_system(anc, 1, (1, 2, 3), lambda z: s_pert(z) + 32,
                lambda x: (2 * x) // 3 + 32, grid2,
                "A2 windows 2C1")
# tighter (4/3)C1 window the proof text actually derives
run_diff_system(anc, 1, (1, 2, 3), lambda z: s_pert(z) + 32,
                lambda x: (2 * x) // 3 + 22, grid2,
                "A2 windows (4/3)C1(ceil)")

# ---- A3: fresh unmixed j = 2 member (b(1), b(3)) = (1, 13) --------
offsets = {1: 1, 3: 13}


def step(n):
    return n // 2 if n % 2 == 0 else (3 * n + offsets[n % 4]) // 2


report("A3: (WD)", all(step(n) >= 1 for n in range(1, 3 * N)))
report("A3: (Nd)",
       len({step(r) % 4 for r in (1, 3, 5, 7)}) == 4)
bucket = {}
for y in range(1, 3 * N):
    bucket.setdefault(step(y), []).append(y)
ok_thr = ok_uni = ok_lab = True
R0 = 8  # max((1+3)/2, (13+3)/2) = 8
for x in range(1, N + 1):
    odds = [y for y in bucket.get(x, []) if y % 2 == 1]
    ok_uni &= len(odds) <= 1
    if x >= R0:
        ok_thr &= (len(odds) == 1) == (x % 3 == 2)
    # below R0: no constraint claimed (threshold form)
for y in range(1, N, 2):
    # level-1 transport with eps = 1: 2*step(y) = 3y + b = 3y + 1 mod 3
    ok_lab &= (2 * step(y)) % 3 == (3 * y + 1) % 3
report("A3: enabled set is exactly {x = 2 mod 3} above R0 = 8", ok_thr)
report("A3: at most one odd preimage everywhere", ok_uni)
report("A3: level-1 label transport (eps = 1)", ok_lab)

print("ATTACKS ALL FAILED TO KILL" if ok_all else "*** KILL FOUND ***")
sys.exit(0 if ok_all else 1)
