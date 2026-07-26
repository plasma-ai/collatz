#!/usr/bin/env python3
"""Evidence for L56 (anchored ray family).

What this checks
----------------
1. Chain validation (a), all odd m in range: the odd-value chain
   z -> oddpart(3z + 1) terminates at a trunk power 4^j with j >= 2
   (j = 1 only for m = 1); every non-terminal chain node is a unit;
   every step satisfies the parity law (3 z + 1 = 2^e z' with e even
   iff z' == 1 (mod 3)); and the depth recursion d(m) = 1 +
   d(oddpart(3m + 1)) holds against a memoized table.
2. BFS-vs-forward agreement (a), depths 1..4: the breadth-first
   enumeration from the trunk via the children parameterization
   (with per-level caps sized so no member <= X is missed) generates
   EXACTLY the forward-computed A_d intersect [1, X], as sets.
3. Depth-1 closed forms (b) at multiple x: direct counts of A_1 and
   F_1 equal max(0, floor(L/2) - 1) and floor(L/6), L =
   floor(log_2(3x + 1)); and u_j == j (mod 3) on the enumerated range.
4. Rotation and leaf law (c): children of sampled units satisfy
   v_{t+1} = 4 v_t + 1, land at depth d + 1, and hit a 3-multiple
   exactly once in every 3 consecutive children.
5. Leaf recursion identity (c) at multiple x, for F_2 (parents A_1)
   and F_3 (parents A_2): the finite sum of
   floor(floor(log_2 q_u)/6) + 1 over admissible units equals the
   direct count -- exactly.
6. Word bound (d): per-depth counts at X obey
   (floor((d + floor(log_2 X))/2) + 4)^d for d = 1..4, and the
   per-node children bound holds on sampled units.
7. Sign mirror (f): mirror anchors (2^{2j+1} + 1)/3 reach 1 under the
   3n-1 cousin; the mirror child relation has the flipped parity law
   and rotation 4x - 1; and the non-transport witness is exact -- 5
   is a depth-1 charter anchor and lies on the cousin's 5-cycle.

Exact integer arithmetic only (floor-logs via bit lengths).
Deterministic; chain walks raise on exhaustion rather than classify.

Runtime: ~0.2 s (--quick, X = 5001), ~2 s (full, X = 100001,
chain range 200001).
"""

import sys

from tools import Checker, evidence_parser, odd_part, v2

# ------------------------------------------------------------ machinery


def floor_log2(n):
    """Exact integer floor(log_2 n) for n >= 1."""
    return n.bit_length() - 1


def is_power_of_two(n):
    return n >= 1 and n & (n - 1) == 0


def chain(m, max_len=100000):
    """The odd-value chain of odd m down to its trunk power.

    Returns (nodes, j): nodes = [m = z_r, ..., z_1] with
    z_{i-1} = oddpart(3 z_i + 1), and 3 z_1 + 1 = 2^(2j).
    """
    nodes = [m]
    z = m
    for _ in range(max_len):
        w = 3 * z + 1
        if is_power_of_two(w):
            k = floor_log2(w)
            if k % 2 != 0:
                raise AssertionError(f"odd trunk exponent at {z}")
            return nodes, k // 2
        z = odd_part(w)
        nodes.append(z)
    raise RuntimeError(f"chain of {m} unresolved after {max_len} steps")


def children(u, cap):
    """Odd children of unit u up to cap, in rotation order."""
    if u % 3 == 0:
        return []
    p = 2 if u % 3 == 1 else 1
    v = ((1 << p) * u - 1) // 3
    out = []
    while v <= cap:
        out.append(v)
        v = 4 * v + 1
    return out


def leaf_exponent(u):
    """e_0(u): exponent of unit u's minimal 3-multiple child."""
    p = 2 if u % 3 == 1 else 1
    v0 = ((1 << p) * u - 1) // 3
    t0 = (-v0) % 3
    return 2 * t0 + p


def leaf_sum(units, x):
    """The clause-(c) finite sum for #(F_{d+1} cap [1, x])."""
    total = 0
    for u in units:
        e0 = leaf_exponent(u)
        if (1 << e0) * u <= 3 * x + 1:
            q = (3 * x + 1) // ((1 << e0) * u)
            total += floor_log2(q) // 6 + 1
    return total


def cm_step(n):
    """The 3n-1 cousin map."""
    return n // 2 if n % 2 == 0 else 3 * n - 1


# ---------------------------------------------------------------- checks

arguments = evidence_parser(
    "Verify L56: chain/depth validation, BFS-vs-forward agreement, the "
    "depth-1 closed forms, the exact leaf recursion, the per-depth word "
    "bound, and the 3n-1 mirror."
).parse_args()

X = 5001 if arguments.quick else 100001
CHAIN_RANGE = 10001 if arguments.quick else 200001
checker = Checker()

# 1. chain validation + depth recursion on all odd m <= CHAIN_RANGE.
depth = {}
ok_units = ok_parity = ok_trunk = ok_rec = True
for m in range(1, CHAIN_RANGE + 1, 2):
    nodes, j = chain(m)
    depth[m] = len(nodes)
    ok_trunk = ok_trunk and (j >= 2 or m == 1)
    ok_units = ok_units and all(z % 3 != 0 for z in nodes[1:])  # non-terminal
    for z, znext in zip(nodes, nodes[1:] + [None]):
        if znext is None:
            break
        e = v2(3 * z + 1)
        ok_parity = ok_parity and (e % 2 == 0) == (znext % 3 == 1)
    if m != 1 and not is_power_of_two(3 * m + 1):
        succ = odd_part(3 * m + 1)
        if succ in depth:
            ok_rec = ok_rec and depth[m] == 1 + depth[succ]
checker.check("(a) trunk exponent even, j >= 2 for m != 1", ok_trunk)
checker.check("(a) non-terminal chain nodes are units", ok_units)
checker.check("(a) parity law along every chain step", ok_parity)
checker.check("(a) depth recursion d(m) = 1 + d(oddpart(3m+1))", ok_rec)

# 2. BFS-vs-forward exact agreement for depths 1..4 up to X.
DEPTHS = 4
caps = [0] * (DEPTHS + 1)
caps[DEPTHS] = X
for d in range(DEPTHS - 1, 0, -1):
    caps[d] = (3 * caps[d + 1] + 1) // 2
level = {1: []}
j = 2
while (4**j - 1) // 3 <= caps[1]:
    level[1].append((4**j - 1) // 3)
    j += 1
for d in range(2, DEPTHS + 1):
    level[d] = sorted(v for u in level[d - 1] for v in children(u, caps[d]))
forward = {d: set() for d in range(1, DEPTHS + 1)}
for m in range(3, X + 1, 2):
    d = depth[m] if m in depth else len(chain(m)[0])
    if d <= DEPTHS:
        forward[d].add(m)
ok_bfs = all(
    {v for v in level[d] if v <= X} == forward[d] for d in range(1, DEPTHS + 1)
)
checker.check(f"(a) BFS = forward depths 1..{DEPTHS} up to {X}", ok_bfs)

# 3. depth-1 closed forms at multiple x; congruence u_j == j (mod 3).
xs = [X // 7, X // 3, X // 2, X - 1, X]
ok_a1 = ok_f1 = True
for x in xs:
    big_l = floor_log2(3 * x + 1)
    a1 = [m for m in level[1] if m <= x]
    ok_a1 = ok_a1 and len(a1) == max(0, big_l // 2 - 1)
    ok_f1 = ok_f1 and sum(1 for m in a1 if m % 3 == 0) == big_l // 6
checker.check(f"(b) #A_1 closed form at {len(xs)} values of x", ok_a1)
checker.check(f"(b) #F_1 closed form at {len(xs)} values of x", ok_f1)
ok_cong = all(((4**j - 1) // 3) % 3 == j % 3 for j in range(1, 40))
checker.check("(b) u_j == j (mod 3), j < 40", ok_cong)

# 4. rotation, depth increment, one-in-three leaf law on sampled units.
samples = [u for u in (level[1] + level[2])[:50] if u % 3 != 0]
ok_rot = ok_inc = ok_leaf = True
for u in samples:
    kids = children(u, 4 ** 12 * u)
    ok_rot = ok_rot and all(b == 4 * a + 1 for a, b in zip(kids, kids[1:]))
    ok_inc = ok_inc and all(
        len(chain(v)[0]) == len(chain(u)[0]) + 1 for v in kids[:4]
    )
    flags = [v % 3 == 0 for v in kids]
    ok_leaf = ok_leaf and all(sum(flags[i : i + 3]) == 1 for i in range(len(flags) - 2))
checker.check("(c) rotation law v' = 4v + 1 on sampled units", ok_rot)
checker.check("(c) children land one depth deeper", ok_inc)
checker.check("(c) one leaf in every 3 consecutive children", ok_leaf)

# 5. leaf recursion identity for F_2 and F_3 at multiple x.
ok_f2 = ok_f3 = True
for x in xs:
    direct2 = sum(1 for m in forward[2] if m <= x and m % 3 == 0)
    units1 = [u for u in level[1] if u % 3 != 0 and u <= (3 * x + 1) // 2]
    ok_f2 = ok_f2 and direct2 == leaf_sum(units1, x)
    direct3 = sum(1 for m in forward[3] if m <= x and m % 3 == 0)
    units2 = [u for u in level[2] if u % 3 != 0 and u <= (3 * x + 1) // 2]
    ok_f3 = ok_f3 and direct3 == leaf_sum(units2, x)
checker.check(f"(c) #F_2 sum identity at {len(xs)} values of x", ok_f2)
checker.check(f"(c) #F_3 sum identity at {len(xs)} values of x", ok_f3)

# 6. word bound per depth at X; per-node children bound on samples.
ok_word = all(
    len(forward[d]) <= ((d + floor_log2(X)) // 2 + 4) ** d
    for d in range(1, DEPTHS + 1)
)
checker.check(f"(d) word bound holds at depths 1..{DEPTHS}, x = {X}", ok_word)
ok_node = all(
    len(children(u, X)) <= floor_log2(3 * X + 1) // 2 + 1 for u in samples
)
checker.check("(d) per-node children bound on sampled units", ok_node)

# 7. mirror: anchors reach 1 under Cm; parity/rotation; witness 5.
ok_mirror_anchor = True
for jj in range(1, 9):
    n = (2 ** (2 * jj + 1) + 1) // 3
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        n = cm_step(n)
    ok_mirror_anchor = ok_mirror_anchor and n == 1
checker.check("(f) mirror anchors (2^(2j+1)+1)/3 reach 1 under Cm", ok_mirror_anchor)
ok_mirror_law = True
for u in range(1, 200):
    if u % 3 == 0:
        continue
    for e in range(1, 12):
        w = (1 << e) * u + 1
        if w % 3 == 0:  # odd cousin child exists at exponent e
            ok_mirror_law = ok_mirror_law and (e % 2 == 0) == (u % 3 == 2)
            v = w // 3
            v_next = ((1 << (e + 2)) * u + 1) // 3
            ok_mirror_law = ok_mirror_law and v_next == 4 * v - 1
checker.check("(f) mirror parity law and rotation 4x - 1", ok_mirror_law)
orbit5 = [5]
while cm_step(orbit5[-1]) != 5:
    orbit5.append(cm_step(orbit5[-1]))
checker.check(
    "(f) non-transport witness: 5 in A_1 (charter), Cm-periodic",
    len(chain(5)[0]) == 1 and orbit5 == [5, 14, 7, 20, 10],
)

sys.exit(checker.finish())
