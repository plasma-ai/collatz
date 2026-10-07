---
name: theory/wall/wallb/d4_d5/L204_exclusion_ledger/_proof
title: Proof of L204 (exclusion ledger + density-0 robustness)
desc: |
  Proof of L204: the layer identities and exact ledger by direct
  congruence computation, disjointness by nu2 separation, the
  robustness theorem by AP-tail survival (an AP minus a no-AP-tail
  set is unbounded in every layer, so the realization hypothesis of the recession reduction (P7 of L167's proof)
  survives and the same Farkas combination closes), the three-notion
  density corollary, and the positive-budget frontier both ways.
tags: []
sources: []
created: 2026-07-24T02:20:26Z
updated: 2026-10-07T19:34:02Z
---

# Proof of L204 (exclusion ledger + density-0 robustness)

***

Throughout, T = T_{3,+1} is the shortcut map, nu2 is the 2-adic
valuation, and the four killer families with their inequality system
(C1)-(C4), the MARF class, and the recession reduction (P7 of L167's proof)
are those of
L167 (bare id; its page carries the kill this theorem extends). Fix a
template (K, m) with K in {1..12}, m in {0, 2, 4}, and put
t_min = K + m + 6.

## (i) The ledger

**Layer identities.** Each family's depth-t realization set is one
residue class:

- CLIMB(t) = {2^t (2w + 1) - 1 : w >= 0} = {x >= 1 : nu2(x + 1) = t}:
  x + 1 = 2^t (2w + 1) says exactly that nu2(x + 1) = t, and the
  members are precisely the class 2^t - 1 mod 2^(t+1) (the mod-2^(t+1)
  residue pins nu2(x + 1) = t; the next bit is w's parity). Density
  2^-(t+1) at every fixed depth. The union over t >= T is
  {x : nu2(x + 1) >= T} = {x == -1 mod 2^T}, density 2^-T; at
  T = t_min this is 2^-(K+m+6).
- DESC(t) = {x : nu2(x) = t}, the class 2^t mod 2^(t+1); union over
  t >= T is {x == 0 mod 2^T}, density 2^-T = 2^-(K+m+6) at t_min.
- JUMP_X1(t) = 2^K * CLIMB(t): one class mod 2^(K+t+1) of density
  2^-(K+t+1); the union over t >= t_min is
  {2^K y : y == -1 mod 2^(t_min)}, density 2^-(K+t_min) =
  2^-(2K+m+6).
- JUMP_X(t) = {2^(K-1) z : 3z + 1 = 2^(t+1) w, w odd}. Solving
  3z + 1 == 0 mod 2^(t+1) with (3z + 1)/2^(t+1) odd forces z into one
  class mod 2^(t+2), namely z == z_t with
  z_t = (2^(t+1) r_t - 1)/3, where r_t in {1, 5} is chosen by the
  parity of t so that 2^(t+1) r_t == 1 mod 3 (r_t = 1 for t odd,
  5 for t even; then w == r_t mod 6 ranges over an AP of odd values).
  Per-layer density 2^-(K+t+1); the union over t >= t_min is a
  disjoint union of layers with densities summing geometrically to
  2 * 2^-(K+t_min+1) = 2^-(K+t_min) = 2^-(2K+m+6).

**Disjointness.** CLIMB members are odd (nu2(x + 1) = t >= t_min >= 7
forces x odd). DESC members have nu2(x) = t >= t_min. JUMP_X1 members
have nu2(x) = K exactly (2^K times an odd number). JUMP_X members have
nu2(x) = K - 1 exactly. Since t >= t_min > K > K - 1 >= 0, the three
even families are separated by their exact nu2 values, and for K >= 2
all three are even while CLIMB is odd. At K = 1, JUMP_X members are
odd (nu2 = 0) alongside CLIMB; there the classes separate mod
2^(t_min): a CLIMB-union member is == -1 mod 2^(t_min) while a JUMP_X
member at depth t has z == z_t mod 2^(t+2) with z_t != -1 mod
2^(t_min) (checked exactly; z_t + 1 = (2^(t+1) r_t + 2)/3 has
nu2 = 1, not >= t_min). So the four unions are pairwise disjoint.

**Totals.** Summing the four union densities:
d_total(K, m) = 2^-(t_min) + 2^-(t_min) + 2^-(K+t_min) + 2^-(K+t_min)
= 2^-(K+m+6) (2 + 2^(1-K)). Containing only the layers of depth
>= T >= t_min costs 2 * 2^-T + 2 * 2^-(K+T) =
2^(1-T) + 2^(1-(K+T)): positive for every finite T, tending to 0 as
T grows -- the deep-tail schedule that drives clause (iv)'s
no-uniform-floor statement.

**K = 1 compound family.** The committed K = 1 kill uses the compound
EVEN3X1 family {2z : 3z + 1 = 2^(t+1) w, w odd}: by the JUMP_X layer
computation its depth-t slice is one residue class mod 2^(t+2)
(density 2^-(t+2)), and the union over t >= t_min has density
2^-(t_min+1). Same AP-layer structure -- one class per depth, a
residue-class tail as the union -- so every clause below (survival off
no-AP-tail sets, equality of the three density notions) covers the
compound certificate verbatim.

These compound figures are the parameter z's, not the members': the
member set {2z : ...} is one class mod 2^(t+3) per depth (density
2^-(t+3)) and its union over t >= t_min has density 2^-(t_min+2).
The card's Standing records the refutation of the displayed figures;
the corrected member price is proved in clause (ii) of
[[theory/wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571]].
The one-class-per-depth AP structure the clauses below use is
unaffected. (Note added 2026-10-07.)

## (ii) The robustness theorem

**Theorem.** Let E be any set of positive integers containing no
AP-tail {x == a mod M, x >= x*}. Then no MARF R, no delta > 0 and no
n0 admit R(T^K x) - R(x) <= -delta for all x >= n0 with x not in E.

**Proof.** L167's kill derives a contradiction from the validity of
the decrease inequality on realizations of the four families: for each
family it needs realizations with arbitrarily large starts inside the
validity domain -- the base point at scale parameter s = 0 and the
direction as s -> infinity (the recession reduction, P7 of L167's proof).
The validity
domain here is {x >= n0, x not in E} instead of {x >= n0}. It
suffices that each family keeps realizations above every bound inside
the new domain; the derived inequalities and their combination are
untouched.

(C1)/(C2) (CLIMB/DESC): the increment vector along the window is
constant over the whole union (the ledger's layer structure fixes the
nu2 profile along the window for every member), and the union is an
AP: {x == -1 mod 2^(t_min)} resp. {x == 0 mod 2^(t_min)}. An AP minus
a set containing no AP-tail is unbounded -- if the survivors were
bounded, E would contain the AP's tail past the largest survivor,
contradicting the hypothesis. So realizations above any n0 survive,
and the limit argument gives (C1)/(C2) with the same constants.

(C3)/(C4) (the jump directions): each fixed jump depth t is one
residue class -- an AP -- so every layer keeps unbounded survivors off
E. The direction inequality <c, v_base + s d> <= -delta therefore
holds for every scale s realized at that depth, and letting the depth
grow gives the recession inequality for the direction d exactly as in
that recession reduction. Both jump families have infinitely many layers,
and every one of
them survives; no finite set of depths is lost.

All four inequalities (C1)-(C4) therefore hold with the same
constants, and the same Farkas combination -- the nonnegative weights
L167 exhibits, closing to a strictly negative constant -- yields the
same contradiction. No MARF R, delta > 0, n0 satisfy the relaxed
decrease. QED.

## (iii) The density-0 corollary

An AP-tail {x == a mod M, x >= x*} has lower natural density
1/M > 0. For a residue class, the logarithmic density
(lim (1/ln N) sum_{x <= N, x in class} 1/x) and the Banach density
both equal the natural density 1/M -- the class is an exact
arithmetic progression, its counting function on every interval of
length L is L/M + O(1), and the partial harmonic sums over the class
are (ln N)/M + O(1). Hence a set of upper natural density 0, or
logarithmic density 0, or Banach density 0, contains no AP-tail, and
the theorem applies: the kill holds verbatim off every density-0
exceptional set, in all three notions. This is the computed content
of the s2-literal post-mortem: on AP-structured sets the three
sparsity notions cannot differ, so no reweighting of "negligible"
rescues the shape.

## (iv) The positive-budget frontier

**Necessity.** By (ii), an escaping E contains an AP-tail, hence has
lower density >= 1/M > 0 for the tail's modulus M. If E escapes by
breaking only the direction inequalities (C3)/(C4) from depth T0(E)
on -- the cheapest strategy the ledger admits -- it must contain the
tails of both jump-family unions from that depth, two disjoint
AP-unions of densities 2^-(K+T0(E)) each: lower density
>= 2 * 2^-(K+T0(E)).

**No uniform floor.** The bound depends on E through T0(E), and the
deep-tail cost 2^(1-T) + 2^(1-(K+T)) tends to 0 as T grows: for every
epsilon > 0 there is a schedule (containing all four families only
from depth T on) of total cost below epsilon. The infimum over
escaping strategies of the exceptional density is therefore 0 -- and
it is never attained, since every escaping E has positive lower
density by the necessity half.

**Constructive half.** Genuine valid certificates off positive-budget sets
exist: the Terras certificate family
([[theory/wall/wallb/d4_d5/L205_terras_instrument/_index|L205]]) is valid above n0_3(K)
off explicit heavy-word classes of exact budget eps_3(K) -- far above the
four-family floor. What the minimal budget of a valid relaxed MARF certificate
at fixed K is remains open in (0, eps_3(K)]; the
[[research/wall/wallb/d4_d5/exclusion_ledger_l204/doors/minimal_budget/_index|minimal_budget]]
door records the question.

## The two-leg verdict

**SIGMA leg (transports verbatim).** Every object above is
word/AP-defined: layers are residue classes cut by nu2 data, budgets
are class densities, the theorem's hypothesis class ("contains no
AP-tail") is AP-defined. The twin conjugation x -> -x carries the
(3, +1) orbit structure to (3, -1) and carries nu2(x + 1)-layers to
nu2(x - 1)-layers with identical densities (the all-ones anchor class
mod 2^s is x == -c (q - 2)^(-1) mod 2^s, which at q = 3 reads -1 for
c = +1 and +1 for the twin). Every clause of this row holds verbatim
at (3, -1) with the same numbers. Sign content: NONE in word-defined
budgets -- the disclosure that routes sign-consuming successors away
from budget arithmetic.

**K1 leg (family-uniform arithmetic).** At q in {5, 9} the anchor and
layer structure persists (same classes, same densities; the climb
log-gain K(L_q - 1) > 0 exactly, by integer power comparison), so the
ledger reads the family multiplier only through L_q. The kill itself
is the committed instance's; the ledger's arithmetic offers a
sign-blind, family-blind price sheet, which is precisely what the
verdict structure demands the door's successor shapes overcome with
structure, not budgets.
