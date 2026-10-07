---
name: theory/g2_divergence/b1/L9_bad_set_structure/_proof
desc: |
  Proof of L9 (bad set structure): the C/T orbit bridge by
  interleaving, forward closure by tail inspection, the verified
  floor by contradiction, the divergent/cyclic decomposition by
  determinism, and the orbit-minimum bridge to stopping-time sets
  with the S_V equivalence and the predecessor-tree decomposition.
tags: []
sources: []
created: 2026-07-23T20:05:00Z
updated: 2026-10-07T21:08:04Z
---

# theory/g2_divergence/b1/L9_bad_set_structure/_proof

***

Throughout, C(n) = n/2 for even n and 3n + 1 for odd n; T(n) = n/2 for
even n and (3n + 1)/2 for odd n; Syr(n) = (3n + 1)/2^{v2(3n+1)} for odd
n. B = {n in Z_{>=1} : the C-orbit of n never contains 1}. V = 2^68 is
the verified convergence floor: every n <= V reaches 1 under C (the
statement's literature input from Barina 2020, with its two bridging
steps; used directly only in part (b)). sigma_M(n) is the
least k >= 1 with M^k(n) < n, infinity if there is none.

## Part (0): map bridge

**Claim.** For every n in Z_{>=1}: (i) the T-orbit value set of n is
contained in the C-orbit value set of n, and every C-orbit value is
either a T-orbit value or equals 3m + 1 for an odd T-orbit value m
occurring immediately before it; (ii) the C-orbit contains 1 iff the
T-orbit contains 1; (iii) for any bound x >= 1, the C-orbit dips <= x
iff the T-orbit dips <= x.

**Proof.** (i) Induct along the orbit. If n is even, C(n) = T(n) = n/2:
the two orbits take the same step. If n is odd, C(n) = 3n + 1, which is
even (n odd), and C(C(n)) = (3n + 1)/2 = T(n): the C-orbit visits the
intermediate value 3n + 1 and rejoins the T-orbit at T(n). So the
C-orbit of n is the T-orbit of n with each odd value m immediately
followed by the extra value 3m + 1; both directions of (i) follow.

(ii) 1 is odd. By (i), a C-orbit value equal to 1 is either a T-orbit
value (done) or an intermediate value 3m + 1 -- impossible, since
intermediates are even. Conversely, every T-orbit value is a C-orbit
value.

(iii) A T-value <= x is a C-value <= x by (i). Conversely, a C-value
v <= x is either a T-value <= x, or an intermediate v = 3m + 1 with m an
odd T-value immediately preceding it; then m < 3m + 1 = v <= x, so the
T-orbit dips <= x at m. QED (0)

By (ii), B is the same set whether defined by C- or T-orbits. For odd n
the Syr-orbit values are exactly the odd T-orbit values (each Syr step
fuses one T odd-step with the maximal run of T even-steps that follows
it), and 1 is odd, so the T-orbit of odd n contains 1 iff the Syr-orbit
does: B on odds is also Syr-defined.

## Part (a): forward closure

**Claim.** If n in B then every C-orbit value of n is in B; C(B) is a
subset of B; and for n > 1, n in B iff C(n) in B.

**Proof.** The C-orbit of C^k(n) is the k-tail of the C-orbit of n. If
the orbit of some orbit value contained 1, the orbit of n would contain
1. Hence every orbit value of a B-element is in B; in particular
C(B) is a subset of B. For n > 1: the orbit of n is {n} followed by the
orbit of C(n), and n itself is not 1, so the orbit of n contains 1 iff
the orbit of C(n) does; negating both sides gives the equivalence.
QED (a)

## Part (b): floor on entire orbits

**Claim.** For every n in B and every k >= 0: C^k(n) > V. In particular
min B > V = 2^68.

**Proof.** Suppose C^k(n) = m <= V. By the verified floor (every
n <= V reaches 1 under C), the orbit of m contains 1. The orbit of m is
a tail of the orbit of n, so the orbit of n contains 1, contradicting
n in B. Applying this at k = 0 gives min B > V. QED (b)

## Part (c): decomposition and divergence

Call n in B **divergent** if its C-orbit values are pairwise distinct,
and write B_div for the divergent B-elements, B_cyc = B \ B_div.

**Claim.** B = B_div disjoint-union B_cyc, where every B_cyc-orbit is
eventually periodic with least period a nontrivial C-cycle (a cycle not
containing 1, entirely > V, entirely inside B), and every B_div-orbit
tends to infinity: C^k(n) -> infinity. On B, "pairwise distinct values"
and "unbounded orbit" coincide.

**Proof.** Determinism: if C^i(n) = C^j(n) with i < j, then applying C
repeatedly gives C^{i+r}(n) = C^{j+r}(n) for all r >= 0, so the orbit is
eventually periodic with period dividing j - i. Hence either all orbit
values are pairwise distinct, or the orbit is eventually periodic --
the two cases are exclusive and exhaustive, so B = B_div ⊔ B_cyc.

Eventually periodic case (B_cyc): the periodic part is a C-cycle in
Z_{>=1}. It cannot contain 1: if it did, the orbit of n would contain 1
and n would not be in B (the cycle through 1 is 1 -> 4 -> 2 -> 1). Its
values are orbit values of a B-element, so they lie in B by (a) and
exceed V by (b).

Distinct-values case (B_div): for any M, the orbit visits the finite set
{1, ..., M} at most M times in total (each value at most once), so for
all large k, C^k(n) > M: the orbit tends to infinity and in particular
is unbounded. Conversely, an eventually periodic orbit takes finitely
many values, hence is bounded -- so on B, distinct values and
unboundedness coincide. QED (c)

## Part (d): orbit minima and the stopping-time bridge

**Claim.** Every B-orbit attains a minimum value m = min_k C^k(n). This
m satisfies: m in B, m > V, C^k(m) >= m for all k >= 0 (so
sigma_C(m) = infinity), and sigma_T(m) = infinity. With
S_V = {m > V : sigma_T(m) = infinity}: S_V is a subset of B,

B nonempty <==> S_V nonempty,

and B = union over m in S_V of PredTree(m), where
PredTree(m) = {n in Z_{>=1} : the C-orbit of n passes through m}.

**Proof.** *Existence of the minimum.* For n in B_cyc the orbit value
set is finite (pre-period plus cycle). For n in B_div, C^k(n) ->
infinity by (c), so only finitely many orbit values lie below any given
bound. In both cases the value set is a nonempty set of positive
integers with finitely many elements below (its infimum + 1), so the
minimum is attained, say m = C^{k_0}(n).

*Properties of m.* The forward orbit of m is the k_0-tail of the orbit
of n, so every C^k(m) is an orbit value of n, hence >= m: there is no
k >= 1 with C^k(m) < m, i.e. sigma_C(m) = infinity. By (a), m in B; by
(b), m > V. For the T-stopping time: every T-orbit value of m is a
C-orbit value of m by bridge (0)(i), hence >= m, so
sigma_T(m) = infinity as well. In particular m in S_V, so every B-orbit
passes through S_V, and B nonempty implies S_V nonempty.

*S_V is a subset of B.* Let m in S_V, so m > V >= 2 and
sigma_T(m) = infinity. If m were not in B, its C-orbit would contain 1;
by bridge (0)(ii) its T-orbit would contain 1, and 1 < m is a dip of
the T-orbit strictly below m -- contradicting sigma_T(m) = infinity. So
m in B, and S_V nonempty implies B nonempty: the bridge is an
equivalence.

*Predecessor-tree decomposition.* If n in B, its orbit passes through
its minimum m, shown above to lie in S_V; so n in PredTree(m) for that
m. Conversely, let n in PredTree(m) for some m in S_V, say
C^j(n) = m. The orbit of n from step j on is the orbit of m, which
never contains 1 since m in B (just shown). And the orbit of n cannot
contain 1 before step j either: if C^i(n) = 1 with i < j, then
m = C^j(n) is a value of the orbit of 1, which is the cycle
1 -> 4 -> 2 -> 1, forcing m <= 4 <= V -- contradicting m > V. So the
orbit of n never contains 1: n in B. Hence the union over m in S_V of
PredTree(m) is exactly B. QED (d)

## Remarks

1. Part (d) is the only bridge by which stopping-time theorems touch B.
   Terras 1976 / Everett 1977 give natural density 0 for
   {n : sigma_T(n) = infinity}, hence for the root set S_V -- but a
   B-element with finite sigma dips to a SMALLER B-element rather than
   leaving B, and no known theorem bounds from above the density of a
   union of predecessor trees rooted in an alien (density-0,
   sigma = infinity, V-floored) root set. The claim page's
   density_zero_via_tree_bounds door records the exact missing
   inequality and the state of the program aimed at it.
2. Nothing in the proof presupposes that any orbit terminates, and no
   step passes from "almost all" to "all": every argument is pointwise
   and elementary. The verified floor enters directly only in (b), as
   base-case coverage; the clauses of (c) and (d) that mention V use it
   through (b).
3. Cousin test: the content of parts (a), (c), (d) that does not
   mention V uses only determinism and positivity and holds for any
   Collatz-like map; on 3n-1 (where orbits through 5 or 17 never reach
   1) that content is inhabited. The clauses that mention V (in (c),
   "entirely > V"; in (d), m > V, the set S_V and the step
   m <= 4 <= V) rest on (b) and on the trivial cycle 1 -> 4 -> 2, and
   do not transfer: on 3n-1, 5 -> 14 -> 7 -> 20 -> 10 -> 5 never meets
   1. Part (b) is the 3n+1-specific input, consumed as literature.
   Nothing here asserts B is empty, so no uniformity barrier is
   engaged.
