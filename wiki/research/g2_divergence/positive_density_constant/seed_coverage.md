---
name: research/g2_divergence/positive_density_constant/seed_coverage
desc: |
  The hardest link of the explicit-constant sketch: a short seed. For the
  target 1 an averaged coverage bound ACB suffices, through L40's binary
  subtree and a density bound for Lau's good residues; for every target
  the uniform coverage statement UCC does (both proved here). UCC is
  checked for K <= 4. Five attempts carry post-mortems; no bound over all
  sets holds, since dilated archimedean intervals nearly close under the
  recursion. The live link is the endgame decay that ACB needs.
tags: []
sources: []
created: 2026-11-03T17:45:00Z
updated: 2026-12-03T04:29:09Z
---

# research/g2_divergence/positive_density_constant/seed_coverage

[[research/g2_divergence/positive_density_constant/_index|..]]

***

This page owns links 3 and 5 of
[[research/g2_divergence/positive_density_constant/_index|the explicit-constant
sketch]]. Notation follows
[[../library/lau_2026_explicit_positive_lower_density/_index|Lau's paper]] and
its section 3:

- S is the Syracuse map on odd integers, and lg is log_2.
- A letter a is valid at a unit y of Z_3 when 2^a y ≡ 1 (mod 3); its child is
  (2^a y − 1)/3.
- A word is valid when every step is, and its source is the last child.

Every node before the source is then a unit. At a unit y with least valid
letter a°, the letters of the valid parity at most 6 are a°, a° + 2 and
a° + 4, and exactly two of their children are units. Their children differ
from the first by 2^(a°) y (4^i − 1)/3 with (4^i − 1)/3 ∈ {0, 1, 5}, so they
fill the three classes mod 3. Call the two unit children the live children of
y.

## The coverage statement and the seed

**UCC(K, L).** For every unit t of Z_3 and every unit class s mod 3^K there is a
word of length L with letters at most 6, valid at t, whose source is a unit
congruent to s mod 3^K.

The source mod 3^K depends only on t mod 3^(K+L), since each inverse step
consumes one more digit. So UCC(K, L) is a finite statement for each pair. It
is monotone in L, because the depth-(L+1) sources of t are the depth-L sources
of its live children, which are units. It is also monotone downward in K.

**Proposition A (proved here).** Assume UCC(K, L) and let r be a unit class mod
3^K. Then every positive integer t with 3 ∤ t has a predecessor t1 with these
properties:

- t1 is odd and not S-periodic, and t1 ≡ r (mod 3^K);
- 2^66177 ≤ t1 and lg(t1/t) < 66188 + 5.42 L;
- C^k(t1) = t for some k ≤ 8L + 66200.

*Proof.*

1. Let a0 be the least integer at least 66180 + L with 2^a0 t ≡ 1 (mod 3)
   and 3 ∤ v, where v = (2^a0 t − 1)/3. Of three consecutive letters of one
   parity exactly one gives a multiple of 3, so a0 ≤ 66185 + L.
2. Then v is odd, C^(1+a0)(v) = t, and v ≥ 2^(a0−2).
3. Let c_1 ≠ c_2 be the live children of v. Both are units, and S(c_i) = v.
4. UCC at the target c_i gives a word of length L with letters at most 6, valid
   at c_i, with unit source s_i ≡ r. Since c_i is a positive integer, its
   inverse trajectory is a sequence of positive odd integers, and S^L(s_i) = c_i.
5. Each step x ↦ (2^b x − 1)/3 with 1 ≤ b ≤ 6 and x ≥ 2 satisfies
   x/2 ≤ (2^b x − 1)/3 < (64/3)x. Hence s_i ≥ 2^(a0−2−L−1) ≥ 2^66177, and
   lg(s_i/t) < a0 + (L + 1) lg(64/3) − lg 3 < 66188 + 5.42 L.
6. If s_1 and s_2 were both S-periodic, so would be c_1 = S^L(s_1) and
   c_2 = S^L(s_2), and they share the image v. Periodic points with a common
   image are equal: if S^j(y) = y, S^(j')(y') = y' and S(y) = S(y'), then
   with m = jj', y = S^(m−1)(S(y)) = y'. That contradicts c_1 ≠ c_2. Take t1
   to be a non-periodic one of s_1, s_2. ∎

**Link 5 for every target.** Take K = d0 and r = y0, the residue of Lau's
Proposition 6.7. Then Z_j0(t1) = Z_j0(y0) > 13/15 > 6/7 + 2^−28, so t1
satisfies the hypotheses of Proposition 7.1, and the count carries back as in
Proposition 7.4. The sources reach t1, then t. One clause is not checked here,
for this route and the next. Lau's step bound (Prop. 8.4) uses that his seed
reaches t in one odd step and a halvings, while here the path has O(L)
ordinary steps. For counted n, log(n/t) exceeds 2^352 log 2, and the margins
of Lau's displays (8.3)–(8.4) are of relative size about 5·10^(−7) and
2·10^(−5). The extra steps are below those margins by a factor above 2^169 when
L is near d0, but the accounting is Section 8's and should be redone there.

## The target 1: an averaged bound

The main form of the target concerns the target 1 alone; only the fixed-target
form needs every t. For the target 1 two facts lower what the seed needs. Lau's
good residues form a set of positive density, not a single class. And 1 has
many small predecessors, distinct as residues, from which the coverage can
start.

**Lemma C (derived here from Lau's paper as read).** Let Γ be the residues mod
3^d0 that are ≡ 6275 (mod 3^8), and G the y ∈ Γ with
Z_j0(y) > 6/7 + 2^−28. Then |G| > 2^−119.03 |Γ|, so G has density above
2^−131.13 among the unit residues mod 3^d0.

*Proof.* Lau's histogram estimate (5.8) (p. 16; Proposition 16.5, p. 65) holds
for every positive odd t, j ≥ 9853, 0 ≤ q ≤ 2δ_j and every f on Z/3^q. Take
j = j0, q = k_j0 and f = ρ_(k_j0), whose average over Z/3^q is 1 (p. 9). The
left side of (5.8) is then Z_j0(t), so Z_j0 ≤ H = 344·j0^(5/2)·(101/100)^(j0/2)
everywhere, and lg H < 112.32. By Proposition 6.7 the mean of Z_j0 over Γ
exceeds 13/15 + 2^−28. With γ = |G|/|Γ|, bounding Z_j0 by 6/7 + 2^−28 off G
and by H on G gives 13/15 + 2^−28 < (6/7 + 2^−28)(1 − γ) + Hγ. Hence
γ > (13/15 − 6/7)/H = 1/(105 H) > 2^−119.03. Finally |Γ| = 3^(d0−8) and there
are 2·3^(d0−1) unit residues, a ratio of 1/4374. ∎

**Proposition D (proved here).** Let K, L ≥ 1, let L' be the largest integer
with (64/3)^(L') < 3^(K+L), and let s be a unit class mod 3^K. Let u_L(s) be
the fraction of unit classes τ mod 3^(K+L) at which no valid word of length L
with letters at most 6 has source ≡ s (mod 3^K); by Lemma B(i) below it is the
uncovered fraction of the target-side recursion. If
u_L(s) < (3/2)·2^(L')·3^−(K+L), then some odd t1 ≡ s (mod 3^K) has
t1 < (64/3)^(L+L') and C^k(t1) = 1 for some k ≤ 7(L + L').

*Proof.*

1. [[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]'s
   embedded binary subtree (Lemma E of its proof, at the root 1) gives 2^(L')
   distinct odd integers n prime to 3, each at most (64/3)^(L'). Each reaches 1
   through L' odd steps with exponents at most 6, so within 7L' steps of C.
2. They are distinct positive integers below 3^(K+L), so they lie in distinct
   unit classes mod 3^(K+L). Fewer than 2^(L') unit classes are uncovered, so
   some n lies in a covered class.
3. At that n some valid word of length L with letters at most 6 has source
   t1 ≡ s (mod 3^K). As in step 4 of Proposition A, the inverse iterates of n
   are positive odd integers with S^L(t1) = n, and by step 5 there,
   t1 < (64/3)^L n. The path from t1 to n takes at most 7L steps of C. ∎

**ACB(K, L).** The mean of u_L(s) over the unit classes s mod 3^K is below
2^−132·2^(L')·3^−(K+L), with L' as in Proposition D.

**Link 5 for the target 1 (proved here).** Assume ACB(d0, L). Let G' be the
classes of G whose least positive representative is at least 2^66176. Fewer
than 2^66176 classes are removed, so G' has density ε' > 2^−131.13 among the
unit classes. By Markov's inequality, fewer than a fraction 2^−132.5 of the
unit classes s have u_L(s) ≥ (3/2)·2^(L')·3^−(d0+L). So some s ∈ G' meets
Proposition D's hypothesis, and Proposition D gives t1 with these properties:

- t1 is odd and at least 2^66176, being a positive integer in a class of G';
- Z_j0(t1) > 6/7 + 2^−28, by Lemma 6.4;
- t1 is not S-periodic: its orbit reaches 1, whose only cycle is {1};
- lg t1 < 4.42 (L + L'), and t1 reaches 1 within 7(L + L') steps.

That is link 3 for the target 1, and links 1 and 4 apply as before.

UCC(K, L) implies ACB(K, L), since then every u_L(s) is 0. ACB asks less in
two ways:

- **Size.** Since L' ≈ 0.359(K + L) and 2^0.359 = 3^0.2265, ACB tolerates
  averaged uncovered fractions near 3^−0.773(K+L). UCC needs 0, that is, below
  3^−(K+L). Once u_L is near 1/2, ACB needs it to fall by a factor below
  3^−0.773 ≈ 0.43 per step on average, or faster than geometrically; UCC needs a
  factor below 1/3.
- **Quantifiers.** ACB averages over source classes and concerns one target;
  UCC needs every pair.

Under the independent model ACB holds at L = K lg 3 + lg K + O(1), like
UCC. There L' ≈ 0.928K and lg t1 ≈ 11.1K, so at K = d0 the sketch gives
lg(1/δ) ≈ 2^167.0; the UCC route at the same depth gives 2^166.6.

**Sharper predecessor floors.** Proposition D uses L40's binary subtree, whose
2^(L') nodes below (64/3)^(L') give the exponent log 2/log(64/3) ≈ 0.2265
behind L40's 9/40.
[[theory/g2_divergence/b1/L149_kl_ladder_rung4/_index|L149]] reaches 41/64,
but it counts all of Pred(1), even numbers included. Restricting to odd
predecessors prime to 3 costs a factor of order (log_2 x)^2: each odd
predecessor carries at most log_2 x + 1 even ones, and each odd multiple of 3
maps to its odd successor, which is prime to 3, at most log_2(3x + 1)/6 + 1 to
one. With that count in step 1 the threshold of Proposition D becomes about
3^−0.359(K+L), and the endgame factor 3^−0.359 ≈ 0.67. That use also needs
the number of steps from each counted predecessor to 1, for the clock; this
page has not checked how L149's proof bounds it.

## The target-side recursion

**The w-coordinate.** Put w = 3y + 1. This maps Z_3 onto 1 + 3Z_3, and y is a
unit exactly when w ≢ 1 (mod 9); call such classes alive.

- **Inverse steps become forward maps.** If a is valid at y with child y', then
  w = P_a(w') with P_a(w') = 1 + 3·2^(−a) w'.
- **The converse holds.** For every w' ∈ 1 + 3Z_3 and every a ≥ 1, P_a(w') is
  alive and a is valid at (P_a(w') − 1)/3 with child (w' − 1)/3.
- **Classes map to classes.** Each P_a multiplies 3-adic distances by 1/3, so
  it maps a class mod 3^M onto a class mod 3^(M+1).

The parity condition on a and the unit condition on the intermediate nodes are
therefore automatic in this coordinate.

**Lemma B (exact, proved here).** For a unit class s mod 3^K, put
C_0(s) = {3s + 1 mod 3^(K+1)} and C_L(s) = ⋃_{a ≤ 6} P_a(C_(L−1)(s)), a set
of alive classes mod 3^(K+1+L).

- (i) A unit t admits a valid word of length L, with letters at most 6 and a
  unit source ≡ s (mod 3^K), exactly when 3t + 1 lies in C_L(s). So
  UCC(K, L) says that C_L(s) is every alive class, for every s.
- (ii) Write C = C_(L−1)(s). Then |C_L(s)| = 2|C ∪ 4^(−1)C ∪ 4^(−2)C|. Indeed
  ⋃_a P_a(C) = 1 + 3·⋃_a 2^(−a) C, and the map u ↦ 1 + 3u is injective on
  classes. The even letters give 4^(−1)(C ∪ 4^(−1)C ∪ 4^(−2)C), and the odd
  letters give 2^(−1) of the same set. These are disjoint, lying in the
  classes 1 and 2 mod 3.
- (iii) An alive class τ lies outside C_L(s) exactly when both of its live
  preimages lie outside C_(L−1)(s). Let σ = 2^(a°)(τ − 1)/3, with a° the least
  valid letter at (τ − 1)/3. The preimages of τ under P_1, …, P_6 that lie in
  1 + 3Z_3 are σ, 4σ and 16σ, and one of them is ≡ 1 (mod 9). Let z be the
  live one ≡ 4 (mod 9). Then the live pair is {z, 4z}, or {z, z/16} when
  σ ≡ 7 (mod 9).

Counting through (iii): each σ serves the two targets P_1(σ) and P_2(σ). A pair
{z, 4z} arises from σ = z/4 and from σ = z, so four targets share it; a pair
{z, z/16} arises from σ = z/16 alone, so two do. Write U for the complement of
C_(L−1) among the alive classes, and let A and B count the z ≡ 4 (mod 9) with
z and 4z in U, and with z and z/16 in U. Then the uncovered fraction is
exactly

  u_L = (2A + B)/3^(K+L−1).

If membership of z, 4z and z/16 in U were independent, A and B would be near
u_(L−1)^2·3^(K+L−2), giving u_L = u_(L−1)^2.

Through (ii), the covered fraction f_L = 1 − u_L satisfies
f_L = 2 f_(L−1)(1 − (2|C ∩ 4C| + |C ∩ 16C|)/(3|C|)). The inclusion–exclusion
term for C ∩ 4C ∩ 16C vanishes, because one of x, x/4 and x/16 is always
≡ 1 (mod 9). The independent model again gives f_L = 2f − f^2. Two
consequences:

- **Depth lower bound.** UCC(K, L) needs 6^L ≥ 2·3^(K+L−1), that is,
  L ≥ 1 + (K − 1) log_2 3.
- **Depth under the model.** The model would give coverage at
  L = log_2(3^K) + log_2(K) + O(1), doubling while f is small and squaring
  u once f passes 1/2.

**The preimage classes.** Let V_L be the classes z ≡ 1 (mod 3) mod 3^(K+L+1)
none of whose alive multiples among z, 4z and 16z lies in C_L(s). By (ii),
P_1(z) and P_2(z) lie outside C_(L+1)(s) exactly when z ∈ V_L, so u_(L+1) is
the density of V_L. One level up, 4·P_2(z) = P_1(2 + 2z) and
16·P_1(z) = P_2(20 + 32z), so the pairs of (iii) at the next level give,
for z uniform among the classes ≡ 1 (mod 3),

  u_(L+2) = (2/3)·P(z ∈ V_L and 2 + 2z ∈ V_L) + (1/3)·P(z ∈ V_L and 20 + 32z ∈ V_L).

In the alive classes one step pairs classes by multiplications. In the
preimage classes it pairs them by affine maps whose multipliers are powers of 2
and whose shifts are small integers. Attempt 5 below turns on that difference.

**Coincidences pull back affinely.** A pair z, 4z in C_L(s) comes from a pair c,
c' in C_(L−1)(s) with c' = 2^b + 2^(b+2−a) c, for a even and b odd, both at
most 6. A pair z, 16z comes likewise from a pair c, c' with
c' = 5·2^b + 2^(b+4−a) c, for a odd and b even, both at most 6. So the defect at
each level is a count of points of the previous level related by one of eighteen
explicit affine maps, nine for each kind of pair, whose multipliers are powers
of 2.

## Checked cases and numerics

The [[research/g2_divergence/positive_density_constant/evidence/_index|evidence
for this page]] holds four programs. Run the entry point from the repository
root:

```sh
uv run --no-sync python wiki/research/g2_divergence/positive_density_constant/evidence/main.py
```

The default run takes under ten seconds; `--quick` stops at K = 3.

- **The finite cases.** UCC(K, L) holds for every unit target at
  (K, L) = (1, 1), (2, 7), (3, 8) and (4, 11). It fails for some target at
  (2, 6), (3, 7) and (4, 10), so these depths are minimal. The check runs over
  all unit residues t mod 3^(K+L), which covers every 3-adic unit target and
  so every positive integer target prime to 3.
- **Identity and duality.** The same program checks the identity of
  Lemma B(ii) at every step for every unit class s at K = 2 and 3. It also
  checks that the target-side recursion first becomes full for all classes
  exactly at the depths above.
- **Independence.** The probe `coverage_dynamics_probe.py` follows every unit
  class s at K = 4. At every depth the one-step growth of C_L(s) lies within
  0.849 to 1.041 times the independent model's. While u_(L−1) < 1/2, the ratio
  u_L/u_(L−1)^2 lies within 0.908 to 1.065 at L = 7 and 8. In the last three
  steps, with few uncovered classes left, it ranges from 0 to 20.3.
- **The pre-image graphs.** The same probe checks the partner-cycle lemma of
  attempt 5 for M ≤ 9 and its singular value formula for M ≤ 7, and prints
  the two-step singular values and the archimedean energies quoted there.

These are finite facts. No finite range proves UCC or ACB at K = d0.

The second program, `residue_density_probe.py`, tabulates the offset law μ_n up
to n = 15 for the post-mortems below. The largest Fourier coefficient at
frequencies prime to 3 times n^2 stays between 3.66 and 3.90 for 8 ≤ n ≤ 15.
The minimum of ρ_n over unit residues decreases at every level from n = 7 to
15, from 0.0771 to 0.0441.

## Attempts and post-mortems

Each attempt below targeted link 3. Its outcome is a judgment about the method
tried, not an obstruction to the link.

**1. Exact algebraic families.** Lemma 7.2, the corpus's
[[theory/g2_divergence/c1/L14_odd_children_rotation/_index|L14 rotation]],
reaches every class mod 3^K exactly, at a letter near 3^K. Multi-step exact
control does no better:

- Raising the letter at inverse step i by 2·3^m changes that node by a
  quantity of valuation m.
- Each later step divides the change by 3, so keeping the later letters valid
  needs m ≥ L − i.
- The source then moves at digit m − (L − i). Steering digit p through step i
  costs a letter near 3^(p+L−i).

Spreading the K digits over the last K steps costs near 9^K/4, worse than one
letter's 2·3^K. *Post-mortem.* The inverse map multiplies 3-adic differences by
3, so exact steering pays exponentially in K. Cheap families must use choices
at valuation 0, which change the later letters themselves and admit no exact
bookkeeping. Exact steering of this kind cannot remove the seed level, which
does not exclude some other exact family. The attack moves to covering, which
needs no exactness.

**2. A pointwise floor.** Suppose Z_j were bounded below by some η_j above the
propagation tail on the whole class 6275 mod 3^8. Then a seed would only need
that class, at cost 2^13122. The plain residue density is the natural test.
Splitting a word after b letters shows that min ρ_(a+b) ≥ min ρ_a · min ρ'_b,
where ρ'_b counts only words with a unit source; that gives exponential lower
bounds only. In the probe the minimum over unit residues falls at every level,
and ρ_n(1) falls too (0.6375 at n = 10, 0.4589 at n = 15). *Post-mortem.*
Additive propagation needs a floor above a tail that decays only polynomially,
and the data suggest the minimum keeps falling. Densities carry weights that
the seed does not need. Retrying with a sharper floor is not promising;
replacing densities by support is what UCC does.

**3. Anti-concentration.** Lau's histogram estimate holds for every t. It
bounds how much weighted source mass a set can capture, from above, with factor
2^112.3 at j0. A family of candidates hits a good set G when the candidates'
mass exceeds the histogram factor times the measure of G's complement. That
needs G to be nearly everything, or the factor to be nearly 1. The good set is
not near everything: the class mean 0.873 barely exceeds 6/7.
*Post-mortem.* Upper bounds on concentration never force a hit by themselves.
The useful remnant is the packing mechanism, which bounds collisions without
averaging; Lemma C uses the same bound to show that G is not tiny.

**4. Fourier inversion and second moments.** Covering every residue by Fourier
inversion needs the sum of the nonzero coefficients to be below the main term,
an exponential decay at every frequency. The decay is polynomial in the probe,
and frequencies of level 1 never decay at all. A second-moment bound would give
coverage of a positive fraction of classes, but only for most targets, never a
given one. Averaged over targets it still cannot reach ACB: Chebyshev's
inequality cannot push the uncovered fraction below about
3^K/2^L = 3^(K−0.631L), which always exceeds 3^−0.773(K+L). *Post-mortem.*
L^2 methods average over the variable that was already averaged, and they stop
at a constant fraction. Lemma B puts the averaging on the target side, where
L^2 is natural; full or nearly full coverage needs more than second moments.

**5. A bound for all sets.** The doubling and endgame bounds of the live link
would follow from a one-step inequality valid for every uncovered set, as in
expander arguments. No such inequality holds, in either coordinate.

- **The alive classes.** The partner graph of Lemma B(iii), joining z to 4z and
  to z/16 for z ≡ 4 (mod 9), is one cycle through all 2·3^(M−2) alive classes
  mod 3^M. Indeed 64 = 1 + 7·9 has order 3^(M−2) mod 3^M, and the cycle
  alternates the two kinds of edge (proved here). Sending a function on the
  classes mod 3^M to its sum over the two live preimages has Gram matrix
  6I + W, where W is the cycle's adjacency with weight 4 on the edges z, 4z and
  2 on the edges z, z/16. The eigenvalues of W are ±|4 + 2e^(2πik/3^(M−2))|,
  so after normalizing by 12 the second singular value λ_M satisfies
  λ_M^2 = (6 + (20 + 16 cos(2π/3^(M−2)))^(1/2))/12. It tends to 1 (0.888,
  0.987 and 0.9985 at M = 3, 4, 5); an arc of the cycle loses only its ends at
  each step.
- **The preimage classes.** In η = (z + 2)/3 the pair maps of u_(L+2) become
  η ↦ 2η and η ↦ 32η − 14 on Z/3^m, with m = K + L. Let V be the union over
  0 ≤ j ≤ m of
  2^(−j)·[−R, R], with R = ⌊3^m/(2m)⌋ and [−R, R] read as integers. A point of
  V outside [−R, R] is 2^(−j)r with j ≥ 1 and |r| ≤ R, and then
  2·2^(−j)r = 2^(−(j−1))r ∈ V. If moreover j ≥ 5 and |r| ≤ R − 14·2^(j−5),
  then 32·2^(−j)r − 14 = 2^(−(j−5))(r − 14·2^(j−5)) ∈ V. So
  P(2η ∈ V | η ∈ V) ≥ 1 − (2R + 1)/|V| and
  P(32η − 14 ∈ V | η ∈ V) ≥ 1 − (10R + 5 + 2^(m+1))/|V|. The probe finds |V|
  near 3^m/2 for m = 10, 12 and 14, where the two probabilities are 0.943 to
  0.956 and 0.740 to 0.795. While |V| stays a fixed fraction of 3^m both
  defects are O(1/m), so u_(L+2)/u_(L+1) for such a set tends to 1.
- **More steps.** The 2^k descendants of a target are related to each other
  by affine maps whose multipliers are powers of 2 and whose shifts are dyadic
  rationals of small height, and dilated intervals are nearly closed under all
  of them. Graphs built from finitely many affine maps of Z/n are classically
  known not to be expanders; dilated intervals show it here directly. The
  two-step singular values in the probe rise accordingly: 0.72, 0.81, 0.84,
  0.86, 0.89, 0.91 and 0.92 for M = 3 to 9.

*Post-mortem.* The recursion admits no bound uniform over sets, for any fixed
number of steps, so a proof must use that C_L(s) grows from one class.
Retrying expansion over all sets is pointless. The obstruction is archimedean:
the bad sets are dilates of intervals of integers. The actual uncovered sets
show little of it. Measure Fourier energy at frequencies prime to 3, relative
to a random subset of the units of the same size, for every class at K = 4 and
every depth with 0.001 < u < 0.999:

- on the low band 1 to 30 it is at most 3.6;
- on the small dyadic chains, the frequencies ±2^j h below half the modulus
  for h ∈ {1, 5, 7, 11, 13}, it rises through the doubling phase to at most
  15.2 (3.7 at K = 3) and falls in the endgame.

The sets V above carry 312 to 16399 on the low band and 266 to 14578 on the
small chains. A split along this obstruction is the live link's next attack.

## Leads that change the link

The attempts above and the live link below keep the alphabet 6 and the
averaged statement ACB. The four leads here change what link 3 asks. None
closes the link, and each states its standing.

### A growing alphabet

[[../library/rstation_2026_almost_linear_valuation_budgets_modular_routing/theorem_d|Theorem D
of an rStation web paper states routes of almost linear cost from every
start]] (claims checked; proof not verified). In this page's terms it gives,
for every ε > 0, a constant C_ε and for every K a length
b ≤ C_ε(K + 1)^(1+ε) at which the following holds.

**R(K, b).** For every positive odd integer x prime to 3 and every unit class
r mod 3^K there is a word of length b and letter sum 2b, valid at x, whose
source is ≡ r (mod 3^K).

The letters are not bounded by 6: the theorem bounds them by
(3/2)(1 + ε) lg(K + 1) + C_ε. No constant is computed. The paper leaves open
the alphabet 6 at every depth, which is UCC, and a length linear in K.

**Proposition A′ (proved here).** Assume R(K, b) and let r be a unit class mod
3^K. Then every positive integer t with 3 ∤ t has a predecessor t1 with these
properties:

- t1 is odd and not S-periodic, and t1 ≡ r (mod 3^K);
- 2^66177 ≤ t1 and lg(t1/t) < 66188 + 1.42 b;
- C^k(t1) = t for some k ≤ 4b + 66200.

*Proof.* Run the proof of Proposition A with b in place of L in step 1, so
that 66180 + b ≤ a0 ≤ 66185 + b, and with R(K, b) at x = c_i in step 4. Only
step 5 changes. A word of length b and letter sum 2b sends x to
(4^b x − B)/3^b with B > 0, which is below (4/3)^b x, and each of its steps
sends an input x ≥ 2 to at least x/2. Since c_i ≥ v/2 ≥ 2^(a0−3), this gives
s_i ≥ 2^(a0−3−b) ≥ 2^66177 and
lg(s_i/t) < a0 − lg 3 + lg(64/3) + b lg(4/3) < 66188 + 1.42 b. The path from
s_i to c_i takes 3b steps of C, the path from c_i to v at most 7, and the path
from v to t takes 1 + a0. ∎

**What it would give.** At K = d0 and r = y0 this is link 3 for every target,
with the clause about Section 8's clock that link 5 leaves unchecked. For the
target 1 the cutoff-free constant must satisfy lg D ≥ 212 + (25/11) lg t1 and
lg D ≥ 5 + 2^352 + lg t1, the ledger's assembly with t1 in place of Lau's
seed. So D = 2^(2^353) holds for every b ≤ 2^350: the reachability threshold
dominates, and the sketch's constant does not need a seed linear in d0. A
length quadratic in d0, about 2^325, leaves D unchanged and lowers only the
density above the cutoff, to about 2^(−3.23 b). The clock allows less. The
margins quoted under link 5 are about 5·10^(−7) of log(n/t) > 2^352 log 2,
near 2^330 steps, and the seed path here has about 4b.

**What the proof as printed costs.** Its Lemma 11 reaches one fixed cylinder
of depth h0 by a single first letter v ≤ 2·3^(h0), which is Lau's seed step at
a fixed depth, and it needs |2 − v| ≤ 2√(b − 1). So b ≥ 1 + (3^(h0) − 1)^2,
and the paper's scales give h0 ≥ 250000, hence b above 2^792480
([[../library/rstation_2026_almost_linear_valuation_budgets_modular_routing/theorem_d|the
result page reads that onset off the print]]). The theorem as proved
therefore does not supply R(d0, b) in the range the sketch tolerates. The
onset does not grow with K. Were it the only large constant, the seed would
cost lg t1 near 2^792481 at every precision, and D would be 2^(2^k) with k
near 792483, against Lau's k = 2^163. That is a reading of one step and not a
bound, since the constants of the floor behind Lemma 11 are not computed.

The lead needs one of two things: an explicit floor on a cylinder of depth
h0 ≤ 100, which puts the onset below 2^320, or a spreading step cheaper than
one letter.

### Common-total blocks

For m ≥ 1 put P = 2·3^(m+1), a multiple of the order of 2 mod 3^h for every
h ≤ m + 2, and A = P + 1. For 1 ≤ a ≤ P the two-letter word (A − a, a) sends x
to (2^A x − 2^a − 3)/9. All P words have the slope 2^A/9 and differ only in
the translation (2^a + 3)/9. Read backwards, a block is the map
y ↦ (9y + 2^a + 3)/2^A on the units mod 3^(K+2N). Apply N of them to a fixed
unit y, with independent uniform labels. Because the slope is common, the
law of the image has a Fourier transform that factors, up to a phase, into N
sums φ_h(u) = P^(−1) Σ_(a ≤ P) e(u(2^a + 3)/3^h) with 3 ∤ u, at the conductors
h, h − 2, h − 4 and so on. A full period gives φ_1 = −1/2, the value for Haar
measure on the units, and φ_h = 0 for 2 ≤ h ≤ m + 2. If |φ_h| ≤ ρ for
m + 3 ≤ h ≤ K + 2N and 3^(K+2N) ρ^N ≤ 1, every unit class mod 3^(K+2N) has
positive mass. Take y in a unit class r mod 3^K and a positive integer x
prime to 3: some choice of labels sends y into the class of x, and the
reconstruction in Theorem D's proof makes the word of those 2N letters valid
at x, with letter sum N(P + 1) and source ≡ r (mod 3^K).

The identity and the two exact values are elementary.
[[research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing|Theorem 9.1
of the entropy route carries the construction out for K ≤ 3570000, with
m = 327500 and N = 240000]] (author-recorded; reviewed as L13549, at tier 1
for the implication from the bound it imports). It takes
ρ = e^(−19) from
[[../library/vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|Vandehey's
explicit bound for the sums of e(u·2^a/3^h)]] (claims checked; proof not
verified), and its letter sum N(P + 1) is below 3^327513. So m is near K/11
and the letter sum near 3^(K/11), which is Lau's single letter with a
smaller exponent and removes no level. Unlike Theorem D the route comes with
explicit constants, and every word has the same letter sum, which a count at
fixed total uses.

### A smaller conductor

The seed must reach a class mod 3^(d0) because Lau's good residues live at
that depth, and d0 comes from the Fourier mixing constants, steps 1 to 5 of
the [[research/g2_divergence/positive_density_constant/loss_ledger|loss
ledger]]. A floor proved from the entropy of the offset law's refinements
need not pass through those constants. That is the method of
[[../library/leen_2026_tilted_3_adic_syracuse_laws/_index|Leen's paper on
tilted Syracuse laws]] and
[[../library/el_jaouhari_2026_uniform_syracuse_atoms/_index|El Jaouhari's
paper on uniform Syracuse atoms]] (both unread here), which the rStation
paper builds on.
[[research/g2_divergence/positive_density_constant/entropy_route/_index|The
entropy route derives such a floor]] (author-recorded; reviewed with L13547
and L13548, each at tier 1 for the implication from what it imports): one
cylinder of depth q = 3561250, about 2^22 against d0 ≈ 2^162, with a uniform
floor on every lift. With the common-total blocks as its seed it gives a
lower density above 2^(−3^327513) and an all-scale constant 2^(2^k) with k
near 519097. Its count does not pass through Lau's Proposition 7.1, so it
replaces links 1 and 2 as well as link 3. A shorter legal route from 1 into
that cylinder would lower its constant: by the reading of its Section 14 on
its index page, RC(q, L) with L linear in q would give a density 2^(−O(q)).

### Coverage from the root 1

For the target 1 the coverage can start at 1 itself. Remove the loop at 1,
whose letter 2 returns to 1, and call the rest the tree from 1: its root has
the one live child 5, and every other node has two.

**RC(K, L).** Every unit class mod 3^K contains a node of depth at most L of
the tree from 1.

UCC(K, L) at the target 1 implies RC(K, L), since a word of length L valid at
1 is a run of letters 2 followed by a path in the tree. RC(d0, L) gives link 3
for the target 1 directly. A class of G' contains a node n of depth at most
L. As a positive integer in that class n is at least 2^66176, it reaches 1
within 7L steps of C, lg n < 4.42 L, and it is not S-periodic because it
reaches 1 and is not 1.

RC asks about one tree where UCC asks about every target, so a check costs
2^L nodes in place of 3^(K+L) classes. The probe `root_coverage_probe.py` of
the
[[research/g2_divergence/positive_density_constant/evidence/_index|evidence
for this page]] checks that the least L is 1, 4, 6, 8, 10, 12, 14, 16, 18, 19,
21, 23, 24 and 26 for K = 1 to 14. That is at most 2K, and within one step of
the depth at which 2^L independent draws would cover the 2·3^(K−1) classes.
These are finite facts; no finite range proves RC at K = d0.

## The live link: the endgame of ACB

ACB, and so link 3 for the target 1, follows from two bounds uniform in K, in
the class s and in L:

- **Doubling.** While f_(L−1) ≤ 1/2,
  2|C ∩ 4C| + |C ∩ 16C| ≤ (3 − 3γ/2)|C| for a fixed γ > 1, which makes
  f_L ≥ γ f_(L−1).
- **Endgame.** Once f_(L−1) ≥ 1/2, the mean over s of u_L(s) falls by a factor
  at most r < 3^−0.773 per step, until it passes 2^−132·2^(L')·3^−(K+L).

Together they give ACB(K, L) with L linear in K, hence link 3 for the target 1
with lg t1 = O(d0) and the double-tower constant of the sketch. A squaring
bound in the endgame, u_L ≤ c·u_(L−1)^(1+ε) with c·2^(−ε) < 1, also suffices,
and it would give UCC as well, at L ≤ K log 3/log γ + O(log K).

The numerics fit γ near 2 and squaring in the endgame at K ≤ 4, but neither
bound is proved, and attempt 5 shows that neither follows from the recursion
for all sets. The attack splits along that obstruction:

- **Inverse step.** Show that a set V of preimage classes whose two
  conditional probabilities P(2 + 2z ∈ V | z ∈ V) and
  P(20 + 32z ∈ V | z ∈ V) are both large carries Fourier energy on the
  frequencies 2^j h with h small. That is the signature of dilated intervals.
  It is a sum-product statement in Z/3^m, for dilation by powers of 2 against
  translation, with archimedean size as the obstruction.
- **Direct step.** Show that the uncovered sets carry little energy there.
  Archimedeanly, the pair maps act on z/3^m ∈ R/Z near the dilations
  θ ↦ 2^c θ with c ≤ 6. A heuristic profile model, which treats nearby
  classes as independent, linearizes the recursion at density u to
  g ↦ u·(1/3)Σ_(c=1..6) g(2^c θ). That map has norm 2u on profiles smooth along
  a dyadic chain of frequencies, while the density itself shrinks by the
  factor u, from u to u^2. Relative to the density such profiles can double
  at each step, so the coarse dynamics does not damp the dangerous modes. The
  direct step must use that one class starts with almost no mass on them, and
  it must bound the fine-scale terms the model drops. The probe sees the
  growth at small K: the excess on the small dyadic chains rises through the
  doubling phase, while staying far below the dilated intervals' level.

A third tool, induction along the affine pull-back of coincidences above, is
untried.

What would reopen the analytic route instead: a proof that some explicit
family of targets has a pointwise floor above the propagation tail. Attempt 2
gives no reason to expect one.

**Next attacks.**

- **The inverse step for the two maps** η ↦ 2η and η ↦ 32η − 14 on Z/3^m:
  describe the sets for which both conditional probabilities exceed 1 − ε.
- **The direct step's scaling.** The uncovered sets' energy on the small
  dyadic chains peaks near the end of the doubling phase, at most 3.7 at
  K = 3 and 15.2 at K = 4. Dilated intervals of similar size carry about 48 to
  1851. Whether the excess stays below that level as K grows decides the
  direct step; sampled classes at K = 5 and 6 would test the trend.
- **The doubling half for small sets.** When |C| is small, coincidences
  require exact affine relations between few classes, so they may be countable
  by valuations alone.
- **Exhaustive K = 5 and 6.** These would test the linear depth and locate the
  worst classes. The K = 2 depth 7 is already above the trend.
- **The ladder in Proposition D.** Check how L149's counted predecessors reach
  1; with them the endgame needs only a factor below 0.67.
- **The root count.** Extend the check of RC past K = 14. The tree from 1 has
  2^L nodes, so K near 17 is within reach of a compiled enumeration, far past
  the K ≤ 4 of UCC.
- **Constants for the growing alphabet.** Read the floor behind Lemma 11 of
  the rStation paper for explicit constants and for the least cylinder depth
  h0 it allows. R(d0, b) with b up to about 2^325 is enough for the sketch.
- **The sums behind the common-total blocks.** Check Theorem 9.1 of the
  entropy route, and the proof of Vandehey's Theorem 5.1 that its bound ρ
  rests on.
