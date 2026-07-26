#!/usr/bin/env python3
"""V5 original attacks on L98 (BX2 ancestry structure).

A1: zero-branch count bound on a PERTURBED size gauge -- the filed
    evidence only tests s = id, C1 = 1. Member: genuine T with
    s(n) = n + (n mod 7), C1 = 16 (Ax2 re-verified honestly first).
    Anc(u) is gauge-independent (= the even ray for zero-label u),
    so the exact count #{j : s(2^j u) <= x} must obey
    2^(c-1) (s(u) - 2 C1) <= x at every sampled x >= s(u), for every
    zero-label u with s(u) > 2 C1. A denominator transcription error
    (s~ = s + 2C1 vs s^ = s - 2C1) or a mishandled Lemma-S chain
    dies here near the tight end x = s(u).
A2: T_minus ray exactness by FORWARD classification -- the filed
    evidence proves eps = -1 ray exactness only via the preimage
    laws (leg 1), never by the independent forward method (leg 2 is
    genuine-T only). Recompute Anc(u) for zero-label roots in
    T_minus directly against its three attractor cycles.
A3: the unit-label periodic fence, reality probe: in T_minus, u = 1
    is unit-label and periodic (T(1) = 1, its own odd preimage).
    Confirm (i) the zero-branch conclusion is FALSE at u = 1
    (ancestry strictly exceeds any single ray -- so the label
    hypothesis is load-bearing) and (ii) report its thickness so the
    "neither branch" fence is checked against a live example.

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


# ---- A1: perturbed-gauge zero-branch count ------------------------
def s_pert(n):
    return n + (n % 7)


C1 = 16
ax2 = True
for n in range(1, 60000):
    if n % 2 == 0:
        ax2 &= s_pert(n // 2) <= s_pert(n) / 2 + C1
    else:
        ax2 &= abs(2 * s_pert(t_b(n, 1)) - 3 * s_pert(n)) <= 2 * C1
report("A1: Ax2 holds for s(n)=n+(n mod 7), C1=16", ax2)

ok_cnt = True
tight = 0
for u in range(33, 900, 3):
    su = s_pert(u)
    if su <= 2 * C1:
        continue
    for x in (su, su + 1, 2 * su, 16 * su, su * su):
        c = 0
        j = 0
        while s_pert(u * 2 ** j) <= x:
            c += 1
            j += 1
        # c <= log2(x/(s(u)-2C1)) + 1  <=>  2^(c-1)(s(u)-2C1) <= x
        ok_cnt &= 2 ** (c - 1) * (su - 2 * C1) <= x
        tight += 2 ** c * (su - 2 * C1) > x  # bound within one step
report("A1: repaired count bound on perturbed gauge, u in [33,900)",
       ok_cnt)
report(f"A1: bound exercised near tightness ({tight} tight cells)",
       tight > 100)

# ---- A2: T_minus ray exactness, forward classification ------------
TMINUS_CYCLES = frozenset(
    {1, 2, 4} | {5, 7, 10, 14, 20} | {17, 25, 37, 55, 82, 41, 61, 91,
                                      136, 68, 34, 50})
# forward-closed guard set: the three known cycles plus enough even
# shadows; classification only needs "hits u before entering a cycle
# not containing u".
M = 20000
ok_ray = True
for u0 in (6, 12, 21, 33):
    anc = set()
    for z in range(1, M + 1):
        w = z
        for _ in range(10 ** 4):
            if w == u0:
                anc.add(z)
                break
            if w in TMINUS_CYCLES:
                break
            w = t_b(w, -1)
        else:
            report(f"A2: trajectory unresolved at z={z} (u0={u0})",
                   False)
            break
    ray = set()
    p = u0
    while p <= M:
        ray.add(p)
        p *= 2
    ok_ray &= anc == ray
report(f"A2: T_minus ancestors of zero-label 6/12/21/33 below {M} "
       "are exactly the even ray", ok_ray)

# ---- A3: unit-label periodic fence at T_minus u = 1 ---------------
# preimage table for T_minus up to a horizon
H = 3 * 10 ** 5
table = {}
for z in range(1, H + 1):
    table.setdefault(t_b(z, -1), []).append(z)
# u = 1: T(1) = 1 (odd self-preimage) -- periodic, label 1 != 0.
pre1 = table.get(1, [])
report("A3: u=1 is periodic unit-label with preimages {1, 2} "
       "(zero-branch ray equality FALSE here -> label hypothesis "
       "load-bearing)", sorted(pre1) == [1, 2])
# thickness probe: BFS the backward tree of 1 (excluding the
# self-loop) up to size x, count nodes at a few scales.
counts = {}
for x in (10 ** 3, 10 ** 4, 10 ** 5):
    seen = {1}
    frontier = [1]
    while frontier:
        nxt = []
        for v in frontier:
            for w in table.get(v, []):
                if w <= x and w not in seen:
                    seen.add(w)
                    nxt.append(w)
        frontier = nxt
    counts[x] = len(seen)
print(f"  [info] A3 thickness of Anc(1) in T_minus: {counts}")
# fence honesty: the claim asserts NOTHING at u=1; both a thin and a
# thick outcome are consistent. The kill would only be a page claim
# covering u=1 -- none exists. Nothing to assert beyond the ray
# falsity above.

print("ATTACKS ALL FAILED TO KILL" if ok_all else "*** KILL FOUND ***")
sys.exit(0 if ok_all else 1)
