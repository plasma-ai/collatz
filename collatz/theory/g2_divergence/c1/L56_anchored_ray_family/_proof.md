---
name: theory/g2_divergence/c1/L56_anchored_ray_family/_proof
desc: |
  Proof of L56 (anchored ray family): (a) by the odd-value chain of
  the forward orbit reversed into the backward path, (b) by binomial
  congruence and exact floor-log counting, (c) by the rotation law
  and the mod-3 increment of children, (d) by the climb-and-exponent
  word encoding, (e) by taking logarithms in (d)'s bound, (f) by the
  mirror computations with swapped parities.
tags: []
sources: []
created: 2026-07-23T20:10:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/c1/L56_anchored_ray_family/_proof

[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|..]]

***

Notation as on the claim page: C is the charter map,
u_j = (4^j - 1)/3, and for odd m in Anc(1) the depth d(m) counts the odd
values in the orbit of m before its first power-of-2 hit. Throughout,
"unit" means 3 does not divide. Two facts from the backward-tree cluster
are used and re-derived where short: the preimage criterion (a node has
an odd C-preimage iff it is == 4 (mod 6); L12/L13) and the odd-children
parameterization with its rotation (L14). The decomposition frame is
[[theory/g2_divergence/c1/L55_ancestry_first_decomposition/_index|L55]].

**The children parameterization, re-derived.** For odd u, the odd v with
C(v) = 3v + 1 halving down to u are exactly the solutions of
3v + 1 = 2^e u with e >= 1: v = (2^e u - 1)/3 must be an integer, which
mod 3 reads 2^e u == 1 (mod 3); since 2 has order 2 mod 3, this forces
3 not dividing u and fixes the parity of e (e even iff u == 1 (mod 3)),
and every admissible e gives v odd automatically (2^e u - 1 is odd... it
is odd minus even? 2^e u is even, so 2^e u - 1 is odd, and an odd
multiple of 3 divided by 3 is odd). So a 3-multiple has NO odd children,
and a unit u has children v_t = (2^{2t + p} u - 1)/3, t >= 0, with
p = p(u) = 2 if u == 1 (mod 3), else 1. Consecutive children satisfy
v_{t+1} = (4 (3 v_t + 1) - 1)/3 = 4 v_t + 1: the rotation law. Mod 3,
v_{t+1} == v_t + 1: among any 3 consecutive children exactly one is a
3-multiple, at the offset t_0(u) in {0, 1, 2} with v_{t_0} == 0 (mod 3),
determined by v_0 mod 3.

**(a) Grading well-defined and complete.** Let m be odd, in Anc(1),
m != 1. The orbit reaches 1, and the only C-preimage of 1 is 2 (the odd
candidate (1 - 1)/3 = 0 is not positive), whose only preimage is
4 = 2^2: the orbit meets {2^k : k >= 1}. Let s be minimal with C^s(m) a
power of 2. Before s the orbit alternates: an odd value w, then 3w + 1,
then halvings to oddpart(3w + 1), odd again. So the odd values on the
segment form a finite chain m = z_r, z_{r-1}, ..., z_1 with
z_{i-1} = oddpart(3 z_i + 1) for i = r, ..., 2, and 3 z_1 + 1 = 2^K, the
first power of 2 reached. Reducing mod 3: 2^K == 1 (mod 3) forces K
even, K = 2j, so z_1 = u_j.

Moreover j >= 2 when m != 1: if z_1 = u_1 = 1, the odd value 1 occurs in
the orbit strictly BEFORE its first power-of-2 hit; but every forward
arrival at 1 steps from 2, which steps from the power 4 already visited
-- contradicting the minimality of s -- and the orbit cannot start at 1
since m != 1.

Counting the odd values gives d(m) = r, and the displayed recursion is
exactly the chain step (3m + 1 a power of 2 iff r = 1). Uniqueness: the
forward orbit is deterministic, so the chain, hence r, is unique. The
backward path from the trunk to m is the reversal
2^{2j} -> z_1 -> (doublings and odd steps) -> m; it is unique because C
is a function (one forward path), and its odd nodes in order are
z_1, ..., z_r with d(z_i) = i by the recursion. Each backward step reads
3 z_i + 1 = 2^{e_i} z_{i-1} with e_i = v_2(3 z_i + 1) >= 1; reducing
mod 3, 2^{e_i} z_{i-1} == 1 (mod 3) forces 3 not dividing z_{i-1} (else
3 | 1) and the stated parity of e_i: non-terminal chain nodes are units
-- 3-multiples are leaves. This is exactly the children
parameterization, so the breadth-first enumeration by it is sound (every
generated node's chain reverses the construction) and complete (every
m's chain is a BFS path). The partition statement collects this with
L55(a): the odd part of Anc(1) is {1} plus the disjoint union of the
A_d. QED (a).

**(b) Depth 1, closed form.** d(m) = 1 iff 3m + 1 = 2^K with K = 2j as
above; m != 1 excludes j = 1; and every u_j with j >= 2 is genuinely in
Anc(1) (orbit: u_j -> 2^{2j} -> ... -> 1). Congruence: by the binomial
theorem 4^j = (1 + 3)^j == 1 + 3j (mod 9), so
u_j = (4^j - 1)/3 == j (mod 3); hence the depth-1 leaves are
F_1 = {u_{3t} : t >= 1}. Counts: u_j <= x iff 4^j <= 3x + 1 iff
2j <= L = floor(log_2(3x + 1)) (integer powers against the integer
floor-log). The number of j >= 2 with 2j <= L is max(0, floor(L/2) - 1);
the number of t >= 1 with 6t <= L is floor(L/6). QED (b).

**(c) Exact leaf recursion.** Children of a unit u in A_d are the v_t of
the parameterization; each has odd-value chain equal to u's chain
extended by one, so d(v_t) = d + 1 by (a). The one-in-three leaf law and
the offset t_0(u) are the mod-3 increment above. The 3-multiple children
are t = t_0 + 3s, s >= 0, with exponents e = e_0 + 6s (three rotation
steps add 6 to the exponent), e_0 = 2 t_0 + p(u). Such a child is <= x
iff 3 v + 1 = 2^{e_0 + 6s} u <= 3x + 1 iff
2^{6s} <= q_u = floor((3x + 1)/(2^{e_0} u)) (integer power against
integer floor) iff 6s <= floor(log_2 q_u), giving
floor(floor(log_2 q_u)/6) + 1 values of s >= 0 when q_u >= 1, i.e. when
2^{e_0} u <= 3x + 1. Every member of F_{d+1} is a 3-multiple child of a
unit in A_d (its parent is the previous chain node, a unit by (a)), and
children of distinct parents are distinct (the parent is determined by
the child: u = oddpart(3v + 1)). Summing over the units of A_d gives the
identity; leaves of A_d contribute nothing (3-multiples have no odd
children). QED (c).

**(d) Per-depth word bound.** (i) A child v_t <= x satisfies
3x + 1 >= 3 v_t + 1 = 2^{2t + p} u >= 2^{2t + 1}, so
2t + 1 <= floor(log_2(3x + 1)) and the number of admissible t >= 0 is at
most floor(log_2(3x + 1))/2 + 1, uniformly in u.

(ii) Fix m in A_d intersect [1, x], with odd chain w_1, ..., w_d = m
below the trunk node 2^{2j} and exponents e_i: for i = 2, ..., d this
reads 3 w_i + 1 = 2^{e_i} w_{i-1}, while at the top
3 w_1 + 1 = 2^{2j} with no odd factor (the trunk node is not a chain
member). Write L' = floor(log_2 x). CLIMB BOUND: each parent satisfies
w_{i-1} = (3 w_i + 1)/2^{e_i} <= (3 w_i + 1)/2 <= 2 w_i (as w_i >= 1),
so w_i <= 2^{d - i} x for every i, by induction up the chain from
w_d = m <= x. EXPONENT BOUND: 2^{e_i} <= 3 w_i + 1 <= 4 w_i <=
2^{d - i + 2} x, so e_i <= d - i + 2 + L'; since e_i >= 1 has a fixed
parity once w_{i-1} is built, the number of possible values of e_i is at
most (d - i + 3 + L')/2 <= floor((d + L')/2) + 4. Trunk:
2^{2j} = 3 w_1 + 1 <= 4 w_1 <= 2^{d + 1} x gives
2j <= d + 1 + L', so at most (d + 1 + L')/2 <= floor((d + L')/2) + 4
values of j. The word (j, e_2, ..., e_d) -- d coordinates -- determines
m: w_1 = u_j, then w_i = (2^{e_i} w_{i-1} - 1)/3 top-down; distinct m
give distinct words because the chain is unique. Hence
#(A_d intersect [1, x]) <= (floor((d + L')/2) + 4)^d. For fixed d the
bound is a polynomial in log x of degree d, so the truncation
UNION over d' <= d of A_{d'} has polylog counting function; its ray
closure multiplies the count by at most log_2 x + 1 (each ray
contributes at most floor(log_2 x) + 1 elements <= x), still polylog:
natural density 0. QED (d).

**(e) The forcing.** Let S be a subfamily of UNION over d' <= D of
A_{d'} with #(S intersect [1, x]) >= delta x, and write
L = floor(log_2 x). By (d)(ii),

    delta x <= D (floor((D + L)/2) + 4)^D <= (floor((D + L)/2) + 4)^{D + 1}

whenever D <= the base, which holds for D <= L + 8; and if D > L there
is nothing to prove -- the depth already exceeds log_2 x, far above the
displayed bound. Taking log_2, and using base <= (D + L)/2 + 5 <= L + 5
for D <= L:

    log_2(delta) + L <= (D + 1) log_2(L + 5),

i.e. D >= (L + log_2 delta)/log_2(L + 5) - 1 >= c log x / log log x
eventually, for an absolute c > 0 (once delta is fixed, the first
displayed lower bound is asymptotic to L / log_2 L; c = 1/2 suffices
for x large).
QED (e) -- the forcing computation; the clause's characterization
sentence is frame-grade interpretation, marked as such on the claim
page, and rests on obstruction results filed elsewhere in this area
(no single modulus determines the one-step counts; class-blind level-k
derivations cap below completeness; coefficient-only mechanisms are
sign-blind and refuted by the 3n-1 cycles).

**(f) Sign mirror.** Under Cm(n) = n/2 (even), 3n - 1 (odd), each
computation is one line. Trunk preimages: the odd Cm-preimage of x is
(x + 1)/3, integral and positive iff x == 2 (mod 3) and x even; for
x = 2^k this reads 2^k == 2 (mod 3), i.e. k ODD, with value
(2^k + 1)/3, odd. Mirror depth-1 anchors: (2^{2j + 1} + 1)/3 for
j >= 1 (k = 1 gives 1, the Cm-cycle node 1 -> 2 -> 1), each reaching 1
under Cm through its trunk power: (2^{2j+1} + 1)/3 -> 2^{2j+1} -> ...
-> 1. Child relation: odd v with Cm(v) = 3v - 1 halving to u solves
3v - 1 = 2^e u; mod 3, 2^e u == 2 (mod 3), so e even iff u == 2
(mod 3), and 3-multiples again have no odd children. Rotation:
(2^{e + 2} u + 1)/3 = 4 (2^e u + 1)/3 - 1, so sigma_-(x) = 4x - 1, and
mod 3 consecutive children step by -1, so the same one-in-three leaf
law holds. The counting skeleton -- grading, closed
forms with the mirror anchors, recursion, word bound, forcing -- then
mirrors verbatim with swapped parities. Membership does not transport:
the Cm-orbit of 5 is the cycle 5 -> 14 -> 7 -> 20 -> 10 -> 5 (exact
computation), so 5 is not in Anc_Cm(1), while 5 = u_2 is a depth-1
C-anchor. QED (f).
