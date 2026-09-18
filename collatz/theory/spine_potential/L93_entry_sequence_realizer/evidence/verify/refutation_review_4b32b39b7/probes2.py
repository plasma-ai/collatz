"""Probe 1: positive-a witness for a negative orbit value inside the window.
Probe 2: appended paragraph 'connector may be ANY finite gap word ... runs verbatim'."""
from attacks import closed_form_class, periodic_point, schedule_word, orbit, vword, depth, v2
from itertools import product

# ---- Probe 1: a > 0, b < -a: search small expanding words / schedules / members
found = []
for a, b in [(3, -5), (3, -7), (3, -11), (5, -7), (5, -9), (7, -9)]:
    for P in (1, 2, 3, 4):
        for V in product((1, 2, 3, 4), repeat=P):
            if a**P <= 2**sum(V) or V != min(V[i:] + V[:i] for i in range(P)):
                continue  # not expanding, or not the lexicographically least rotation
            for depths in [(1,), (2,), (3,), (1, 2), (2, 4), (1, 3), (3, 6), (2, 5, 7)]:
                U, ms = schedule_word(V, depths)
                if sum(U) > 16:
                    continue
                r, mod = closed_form_class(U, a, b)
                for k in range(0, 64):
                    n0 = r + mod * k
                    if n0 <= 0:
                        continue
                    orb = orbit(n0, len(U), a, b)
                    if any(x is None or x < 0 for x in orb):
                        found.append((a, b, V, depths, n0, mod, orb))
                        break
            if len(found) >= 6:
                break
        if len(found) >= 6:
            break
print("Probe 1: positive n_0 in the exact-U class with a non-positive orbit value INSIDE the window")
for a, b, V, depths, n0, mod, orb in found[:6]:
    xw = periodic_point(V, a, b)
    print(f"  (a,b)=({a},{b}) V={V} d={depths} x_W={xw} n0={n0} (class mod {mod}); window orbit = {orb}")
    # the depth clauses still hold for it:
    U, ms = schedule_word(V, depths)
    assert vword(n0, len(U), a, b) == U
    print(f"     entry depth at block 0 = {depth(n0, xw)} >= m_1*sigma+1 = {ms[0]*sum(V)+1} > d_1 = {depths[0]}: {depth(n0, xw) >= ms[0]*sum(V)+1 > depths[0]}")
if not found:
    print("  none found in the searched range")

# ---- Probe 2: gap word instead of the single connector letter
a, b, V = 3, 1, (1, 2)
xw = periodic_point(V, a, b)
sigma, v1 = sum(V), V[0]
for gap in [(2,), (1, 1), (1, 2, 3), (3, 1), (2, 2)]:
    m1, m2 = 2, 3
    U = list(V) * m1 + list(gap) + list(V) * m2
    r, mod = closed_form_class(U, a, b)
    n0 = r
    orb = orbit(n0, len(U), a, b)
    p2 = m1 * len(V) + len(gap)
    ent1, ex1, ent2 = depth(orb[0], xw), depth(orb[m1 * len(V)], xw), depth(orb[p2], xw)
    print(f"Probe 2: gap={gap}: entry1={ent1} (exact m1*sigma+min(g1,v1) = {m1*sigma+min(gap[0],v1)} if g1!=v1), exit depth at q1={ex1} (v_1={v1}), entry2={ent2} >= {m2*sigma+1}")
