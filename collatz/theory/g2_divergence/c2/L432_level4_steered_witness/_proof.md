---
name: theory/g2_divergence/c2/L432_level4_steered_witness/_proof
title: Proof of L432 (level-4 steered witness)
desc: |
  Proof of L432: level-4 steering rigidity by congruence
  arithmetic (availability, lift triples, partition, integer
  realization mod 243), the steered-witness lemma via the
  pushforward/weight argument (certificate to counting cap to
  R1 modelhood), the searched witness sigma_4 instantiated at
  lam = 44769/50000 with root size 5161302, and the negation
  mirror of the two pinned certificates.
tags: []
sources: []
created: 2026-07-23T22:30:00Z
updated: 2026-07-23T22:30:00Z
---

# Proof of L432 (level-4 steered witness)

***

Throughout, T_eps (eps in {+1, -1}) are the shortcut maps, (i)-(vii)
is the level-k congruence-counting class of L15 instantiated at
k = 4 (residue classes mod 3^4 = 81), and element models, counting
data, and counting exponents are as in Definition R1 (L88). Every
computation named below is re-verified in exact arithmetic by
`evidence/main.py` against the two pinned witnesses in
`evidence/assets/`.

## 1. Steering rigidity (proof of (a))

For a class a in Z/81 the odd-edge lifts are
lifts(a) = {b in Z/81 : 3b == 2a - eps (mod 81)}.

**Availability.** 3b mod 81 ranges over the multiples of 3, so
lifts(a) is nonempty iff 3 divides 2a - eps, i.e. iff a == 2 eps
(mod 3) (multiply by 2 = the inverse of 2 mod 3). Exactly 27 of the
81 classes satisfy this per sign.

**Lift triples.** For available a write 2a - eps = 3u. Then
3b == 3u (mod 81) iff b == u (mod 27): the solution set is one full
residue class mod 27, i.e. exactly 3 classes mod 81 spaced 27 apart.

**Partition.** Given b in Z/81, the congruence 3b == 2a - eps
(mod 81) determines a = 41(3b + eps) mod 81 uniquely (41 = inverse
of 2 mod 81), and this a is available since 2a - eps == 3b == 0
(mod 3). So every b is a lift of exactly one available class:
the 27 lift triples partition Z/81 (27 x 3 = 81).

**Integer realization.** In the backward (predecessor) dynamics an
odd-edge child of an integer n is m = (2n - eps)/3, defined exactly
when 2n == eps (mod 3), i.e. when n's class is available -- so
availability is never vacuous and no available element can be
pruned. From 3m = 2n - eps, the class m mod 81 is determined by
n mod 243; and over the three residues n == a, a + 81, a + 162
(mod 243) of an available class a, the child classes are
(2a - eps)/3 + 54t mod 81 for t = 0, 1, 2 -- since
{0, 54, 108 mod 81} = {0, 54, 27} -- which is exactly the lift
triple of a. So integer predecessors realize all 3 lifts, each
determined by the element mod 243. (Machine-checked both signs.)

**Rigidity consequence.** Definition R1's clause (O) requires the
odd child on exactly the available elements, with class among
lifts(cl(n)). By the lift-triple fact the three candidates agree
mod 27: a level-4 element model chooses only the mod-81 refinement
of a determined mod-27 value, per available element, and never
prunes. QED (a)

## 2. The steered operator

Fix eps = -1 and a steering schedule sigma assigning to each
available class a a lift sigma(a) in lifts(a). The sigma-unfolding
M seeded at root class 1 and root size c is the tree with a root
node of class 1 and size c in which every node of class a and size
s has an even child of class 2a mod 81 and size 2s, and, when a is
available, an odd child of class sigma(a) and size (2s + 1)/3
(the R1 size law at eps = -1: (2s - eps)/3).

Give each tree edge a weight: 1/2 for even edges, 3/2 for odd
edges; the weight w(n) of a node is the product of its root-path
edge weights, so a node whose path has e even and o odd steps
("composition (e, o)", depth L = e + o) has w(n) = 2^(-e) (3/2)^o.

Define the steered transition operator on functions w : Z/81 -> Q
in predecessor-sum (left Perron) form:

(T_sigma w)[a] = (1/2) w[41 a mod 81] + (3/2) * (sum of w[a'] over
available a' with sigma(a') = a).

Equivalently T_sigma = S^T for the source-indexed matrix S with
S[a][2a mod 81] += 1/2 and S[a][sigma(a)] += 3/2 (available a): the
even term reads the doubling predecessor 41a of a (2 * 41 == 1 mod
81), the odd term sums the odd predecessors.

**Pushforward identity.** Let x_L[a] = sum of w(n) over depth-L
nodes n of class a. Then x_0 = delta_1 (the root) and
x_{L+1} = T_sigma x_L. *Proof.* Each depth-(L+1) node is the even
or odd child of a unique depth-L node. A depth-L node of class a'
sends weight (1/2) w to class 2a' via its even child and (when a'
is available) weight (3/2) w to class sigma(a') via its odd child.
Collecting at a fixed target class a: the even contributions come
from the unique class a' with 2a' = a, i.e. a' = 41a, and the odd
contributions from the available a' with sigma(a') = a -- exactly
(T_sigma x_L)[a]. QED

(The identity is machine-checked exactly on a depth-12 prefix of
the pinned witness's unfolding.)

## 3. The steered-witness lemma (proof of (b))

Assume v : Z/81 -> Q strictly positive with T_sigma v <= lam v
entrywise and lam < 1; set C0 = sum(v) / v[1] and fix a root size
c >= C0 / (1 - lam)^2. Write F(e, o) = 2^e (2/3)^o and let A(e, o)
be the number of composition-(e, o) nodes in M.

**Step 1 (weighted count cap).** T_sigma is nonnegative, so it
preserves entrywise order, and T_sigma^L v <= lam^L v by induction.
Since delta_1 <= v / v[1] entrywise,

x_L = T_sigma^L delta_1 <= lam^L v / v[1] entrywise, hence
sum_a x_L[a] <= lam^L sum(v) / v[1] = C0 lam^L.

Every composition-(e, o) node contributes weight 2^(-e) (3/2)^o =
1 / F(e, o) to sum_a x_L[a] (L = e + o), so

A(e, o) <= C0 lam^L F(e, o).

**Step 2 (size floor along compositions).** By induction on the
path: even steps double the size exactly (factor 2 = the even
factor of F), and odd steps send s to (2s + 1)/3 > (2/3) s
(the shift +1/3 is positive -- this is the descent-safe sign). So
every composition-(e, o) node has size >= c F(e, o); a node of size
<= y therefore forces F(e, o) <= y/c. Occupied compositions
(A >= 1) further force 1 / F <= C0 lam^L <= C0, so every size is
>= c / C0; and independently sizes stay >= 1 by induction (2s
>= s and (2s + 1)/3 >= 1 whenever s >= 1, root c >= 1). Both floors
land sizes in Q_(>= 1) as R1 requires.

**Step 3 (the count cap N(y) <= y).** F(e, o) <= 2^e <= 2^L always,
and there are at most L + 1 compositions of length L. Summing
Step 1 over the compositions reachable by nodes of size <= y
(all have F <= y/c by Step 2):

N(y) <= C0 sum_L (L + 1) lam^L min(y/c, 2^L) <= (y/c) C0 sum_L (L + 1) lam^L
= (y/c) C0 / (1 - lam)^2,

and c >= C0 / (1 - lam)^2 gives N(y) <= y for every real y >= 1.

**Step 4 (exponent form).** Split the sum at L_0 = log2(y/c) and
write theta = 1 + log2(lam). For L <= L_0 use min = 2^L: the
geometric sum of (2 lam)^L (here 2 lam > 1) is at most
(L_0 + 1) (2 lam)^{L_0} * (2 lam)/(2 lam - 1), and (2 lam)^{L_0} =
(y/c)^theta. For L > L_0 use min = y/c: the tail sum of
(L + 1) lam^L is at most lam^{L_0} ((L_0 + 2)/(1 - lam) +
1/(1 - lam)^2), and (y/c) lam^{L_0} = (y/c)^theta. Both halves are
O((y/c)^theta log y) with effective constants, so for every
theta' > theta there is an effective C(theta') with N(y) <=
C(theta') y^{theta'}. The bound at theta itself carries the log
factor; no clean power form at theta is claimed.

**Step 5 (R1 clauses).** M = (X, size, cl, E, O) with X the tree
nodes:

- (E) every node has its even child; injective (distinct parents
  get distinct child nodes in a tree); cl(E n) = 2 cl(n) and
  size(E n) = 2 size(n) exactly by construction.
- (O) defined exactly on the available elements (sigma is total on
  the 27 available classes, and by section 1 availability depends
  only on the class); injective, image disjoint from E's image and
  from the root (tree construction); cl(O n) = sigma(cl(n)) is a
  lift of cl(n); size(O n) = (2 size(n) + 1)/3, the R1 law at
  eps = -1 on the nose.
- (F) the edge graph is a tree (a forest), so fixed-composition
  injectivity holds a fortiori: endpoints determine their unique
  ancestor path.
- (A) 2 is a primitive root mod 81: its order divides
  phi(81) = 54, and 2^27 == 80 != 1, 2^18 == 28 != 1 (mod 81)
  rule out every proper divisor of 54 (each divides 18 or 27), so
  the order is 54. The even ray from the root therefore visits all
  54 unit classes within 54 doublings: anchor x_1 = 2^53 c.
- (C) Step 3: N(y) <= y for all y >= 1, with sizes in Q_(>= 1) by
  Step 2.

All clauses hold, so M is a level-4 element model of (i)-(vii) at
eps = -1, its counting exponent is at most 1 + log2(lam) by Step 4.

**No pure-odd divergence.** If sigma had a cycle a_1 -> a_2 -> ...
-> a_l -> a_1 of available classes (sigma(a_i) = a_{i+1}), the
nonnegative matrix S would carry a cycle of edge-weight product
(3/2)^l, forcing rho(S) >= 3/2. But a strictly positive v with
S^T v <= lam v entrywise gives rho(S) = rho(S^T) <= lam < 1 < 3/2
(standard Perron upper bound: for any positive vector,
rho <= max_a (S^T v)[a] / v[a]). So the available-to-available
odd-edge graph is acyclic. QED (b)

## 4. The searched witness (proof of (c))

The pinned eps = -1 witness (`evidence/assets/k4_m1_steer.json`)
supplies: the schedule sigma_4 -- 27 assignments, one per available
class, each machine-checked to solve its lift congruence -- a
strictly positive integer vector v of length 81, the clean
certificate value lam = 44769/50000, root class 1, and root size
c = 5161302. Machine-checked, in exact integer/Fraction arithmetic:

- the entrywise left Perron law (T_sigma_4 v)[a] <= (44769/50000)
  v[a] for all 81 classes, with the recorded raw Perron ratio
  max_a (T v)[a] / v[a] <= 44769/50000 (the raw value is the exact
  Fraction 0.89537502...; the clean bound is the quoted number);
- the cap arithmetic: C0 = sum(v) / v[1], with
  c = 5161302 = ceil(C0 / (1 - lam)^2) >= C0 / (1 - lam)^2, and the
  size floor c / C0 = 91.36... > 1;
- acyclicity of the odd-edge graph, with the longest pure-odd run
  exactly 4 odd edges (a pure-odd run from any element terminates
  within 4 steps);
- the anchor facts (2^27 != 1, 2^18 != 1 mod 81).

Every hypothesis of the lemma in section 3 is met, so the unfolding
M*_4(-1) is an R1-exact level-4 element model of (i)-(vii) with
N(y) <= y for all y >= 1 and counting exponent at most
1 + log2(44769/50000). A depth-12 prefix of M*_4(-1) is additionally
verified node-by-node: the R1 laws exactly, the pushforward identity
of section 2, A(e, o) <= C0 lam^L F(e, o), and size >= c F(e, o) at
every visited node.

**Search scope (binding honesty).** sigma_4 is the best schedule
found by a stated finite deterministic search: the 9 trap-child
coordinates per sign (classes whose lift choice is provably
irrelevant to the certificate value -- machine-checked by swapping
each and re-certifying) were pinned, and the search ran on the 18
live coordinates with several thousand seeded restarts, cyclic
coordinate descent on the exact certificate bound, staged re-ranking,
and single- and pair-coordinate polish to fixpoint. Neither the full
3^27 schedule space nor its live 3^18 core was swept -- unlike the
exhaustive sweeps at k = 2 and k = 3, exhaustion is out of reach at
k = 4 -- so the schedule-optimal certificate value at k = 4 is
UNKNOWN and no optimality is claimed for sigma_4: the certificate is
independent of search quality (any positive v with T v <= lam v
certifies its own lam), so the searched provenance scopes the
claim's strength, not its soundness. Convergence color, recorded and
not consumed: four independent runs (two protocols x two signs, with
disjoint pseudo-random streams) polished to the identical raw
certified value, and the winner adopts no single- or pair-coordinate
move. QED (c)

## 5. The mirror datum (proof of (d))

Negation P : a -> -a mod 81 conjugates the two signs' backward
dynamics (the congruence form of the L16 negation isomorphism):
b in lifts_{-1}(a) iff 3b == 2a + 1 (mod 81) iff
3(-b) == 2(-a) - 1 (mod 81) iff -b in lifts_{+1}(-a), and a is
available at -1 (a == 1 mod 3) iff -a is available at +1
(-a == 2 mod 3). Hence sigma_+(a) := -sigma_-(-a) mod 81 is a valid
+1 schedule whenever sigma_- is a valid -1 schedule, and
v_+(a) := v_-(-a) satisfies the +1 predecessor-sum law entrywise at
the same lam: relabeling by P carries every -1 edge to a +1 edge
with the same weight (doubling commutes with negation:
2(-a) = -(2a)).

Machine-checked: the pinned eps = +1 witness is EXACTLY this mirror
of the pinned eps = -1 witness -- schedule and vector -- and its
entrywise certificate holds at the same clean lam = 44769/50000 for
the +1 steered automaton. It carries no modelhood claim: the R1 size
law at eps = +1 is (2s - 1)/3 < (2/3) s, so Step 2 of section 3
fails in the +1 direction and no +1-native unfolding cap is derived
here (see the door `plus_native_modelhood` for the obstruction
record); +1 consequences of this witness ride the L16 negation
transport, consumed where the barrier is stated (L164). The mirror
certificate stands as corroboration of the -1 computation and of the
transport's concrete form. QED (d)

## Dependency ledger

- **[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]**
  (congruence counting class, this theme): the class
  (i)-(vii), the level systems, and the T_eps shortcut convention;
  the lift congruence 3b == 2a - eps (mod 3^k) instantiated here at
  k = 4.
- **[[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]]**
  (shunt-ray realization, realization/): Definition R1 --
  element models, size laws, anchor and cap clauses -- and the
  counting-exponent frame this claim's lemma feeds.
- **[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]**
  (negation transfer isomorphism, this theme): the negation
  conjugation that makes the mirror datum (d) meaningful and carries
  this witness's consequences to eps = +1 where consumed (L164).
- Everything else -- rigidity scans, the Perron and cap arithmetic,
  acyclicity, the anchor facts, the mirror identities, and the
  prefix modelhood checks -- is self-contained above and
  machine-verified by `evidence/main.py`.
