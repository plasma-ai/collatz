---
name: theory/g2_divergence/bx/L156_wsat_engine_witness/_proof
desc: |
  Proof of L156 (fenced W-SAT witness): construction, Size-Floor and
  Ratio-Floor lemmas (fence consumed at the injectivity step),
  compliance with each engine hypothesis, the exact violation
  arithmetic both gauges, the non-entailment inference, the
  refutation record of the unfenced form, and the commentary section
  with its status marked.
tags: []
sources: []
created: 2026-07-23T21:50:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/g2_divergence/bx/L156_wsat_engine_witness/_proof

[[theory/g2_divergence/bx/L156_wsat_engine_witness/_index|..]]

***

Conventions: shortcut form throughout; class-A axioms Ax1-Ax3 and
the backward package BX(eps, K) per
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]] (page-level
dependency: the Lemma-S branch statement and
the (D1)-(D3) window forms). The SL statement witnessed against is
the odd-step size law recorded at L105 --
L105 is the SUBJECT of the witness, not a dependency: every genuine
law used below is re-derived inline where consumed.

## 0. The engine hypothesis set

The ENGINE HYPOTHESIS SET is the exact list of hypotheses consumed
by the in-class engines -- the tree floor
([[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97]]) and the
phase-average engines
[[theory/g2_divergence/bx/L95_level2_phase_engine/_index|L95]],
[[theory/g2_divergence/bx/L103_level3_phase_engine/_index|L103]],
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]]:

1. the 2-Lipschitz normalization s(child) <= 2 s(parent);
2. finite sublevel sets (size properness);
3. the Lemma-S branch of Ax2: s(O v) <= (2/3)(s(v) + C1);
4. the (D1)/(D2) windows in the s~ = s + 2 C1 normalization:
   s~(E) <= 2 s~ and s~(O) <= (2/3) s~ + (4/3) C1;
5. the BX(eps, K) LABEL package (unique even preimage, 3-adic
   transport, odd-preimage law, level drop, class tables).

This set is a PROPER SUBSET of full class-A membership: it omits
Ax1's two-sided counting and Ax3's equidistribution. Every claim
below is stated at the engine subset; no membership claim is made.

## 1. The construction

Fix eps in {+1, -1}, C1 >= 1, S0 >= 2 C1, and an even genuine root
u0 with 3 not dividing u0, NON-PERIODIC in the eps-system (the
fence). W-SAT(eps; C1, S0) has as point set, labels, and dynamics
the genuine eps-system's backward tree of u0: forward odd step
u -> (3u + eps)/2, even step halving; backward from a node with
label w, the E-child has label 2w (always), and the O-child has
label u = (2w - eps)/3 whenever that is an odd integer >= 1 with
u != w. Only the SIZE function is surgered, defined along the tree:

    s(u0) = S0,
    s(E-child) = 2 s(parent),
    s(O-child) = (2/3)(s(parent) + C1).

The canonical machine-checked instance is (C1, S0) = (3, 10) with
u0 = 8 at eps = +1 and u0 = 4 at eps = -1.

**The fence holds at the canonical instances.** Forward from 8 at
eps = +1: 8 -> 4 -> 2 -> 1 -> 2 -> ... enters the cycle {1, 2},
which does not contain 8; a deterministic forward orbit returns to
its start only if the start lies on its eventual cycle, so 8 is
non-periodic. Forward from 4 at eps = -1: 4 -> 2 -> 1 -> 1 (1 is a
fixed point of (3u - 1)/2), and 4 is not the fixed point, so 4 is
non-periodic. (Evidence: exact cycle detection.)

## 2. Size-Floor Lemma

Every node of W-SAT has s >= min(S0, 2 C1) = 2 C1 (using
S0 >= 2 C1).

*Proof.* Induction along the tree. E-edges double sizes. At an
O-edge from a parent with s >= 2 C1:
s(O) = (2/3)(s + C1) >= (2/3)(3 C1) = 2 C1. QED

In particular every size exceeds C1/2, so the 2-Lipschitz check at
O-edges below has room.

## 3. Ratio-Floor Lemma (properness; the fence is consumed here)

Let r(x) := s(x)/label(x). Every node of W-SAT(eps) has
r >= min(S0/u0, 2 C1); labels on the tree are distinct positive
integers (injectivity -- THIS is where non-periodicity of u0 is
consumed); hence every sublevel set {x : s(x) <= M} is finite.

*Proof of the ratio floor.* E-edges preserve r exactly (both
coordinates double). Consider an O-edge from parent w (label w,
size s) to child u = (2w - eps)/3:

    r' = s(O)/u = 2 (s + C1) / (2w - eps).

Case r <= 2 C1, i.e. s <= 2 C1 w: then C1/s >= 1/(2w), so
1 + C1/s >= 1 + 1/(2w) = (2w + 1)/(2w) >= (2w - eps)/(2w) for both
eps (trivial for eps = +1, equality for eps = -1), hence

    r' = r (1 + C1/s) (2w)/(2w - eps) >= r.

Case r > 2 C1, i.e. s > 2 C1 w: then
r' > 2 (2 C1 w + C1)/(2w - eps) = 2 C1 (2w + 1)/(2w - eps) >= 2 C1
for both eps. So along every backward path r never drops below
min(r(u0), 2 C1) = min(S0/u0, 2 C1). (At eps = +1 the O-edge
multiplier is >= 1 everywhere, so r is monotone along edges;
evidence checks this per-edge on the box.)

*Proof of injectivity under the fence.* Suppose two distinct tree
nodes carried the same label v. Distinct nodes have distinct
backward itineraries from u0, so forward iteration from v returns
to u0 at two different times a < b (if a = b the itineraries
coincide, the forward map being deterministic). Then
u0 = T_eps^b(v) = T_eps^{b-a}(T_eps^a(v)) = T_eps^{b-a}(u0) with
b - a >= 1, making u0 periodic -- contradicting the fence. QED

*Finiteness.* s(x) >= r_floor * label(x) with
r_floor = min(S0/u0, 2 C1) > 0, so {x : s(x) <= M} injects (by
distinct labels) into the integers <= M/r_floor: finite. QED

**Where the fence is load-bearing (refutation of the unfenced
form).** For a PERIODIC root both halves fail. At eps = -1 the
root 10 lies on the 3-cycle 10 -> 5 -> 7 -> 10 (forward); going
backward one lap 10 -> 7 -> 5 -> 10 (edges O, O, E) returns the
label 10 with surgered size mapped by the affine lap map

    s -> 2 * (2/3)((2/3)(s + C1) + C1) = (8/9) s + (20/9) C1,

slope 8/9 < 1: the sizes of the infinitely many label-10 nodes
converge to the fixed point 20 C1, so some sublevel set contains
infinitely many nodes -- properness fails, and injectivity fails
with it. The 11-cycle through 34 (labels 34, 17, 25, 37, 55, 82,
41, 61, 91, 136, 68; four even, seven odd) gives lap slope
2^4 (2/3)^7 = 2048/2187 < 1: same failure at the roots 34, 68, 82,
136. At eps = +1 the periodic root u0 = 2 (on the cycle {1, 2})
breaks the injectivity step directly. These five-plus-one machine-witnessed
counterexamples are why the claim is FENCED; the unfenced form is not claimed
(walled door:
[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/unfenced_form/_index|unfenced
form]]).

## 4. Part (i): engine-hypothesis compliance

- **Labels (hypothesis 5).** The labels and dynamics are the
  genuine eps-system's own, and the genuine system satisfies its
  own label laws: unique even preimage, 3-adic transport, the
  odd-preimage law, level drop, and the class tables of BX(eps, K)
  hold for every K. (Evidence: the forward map returns every tree
  child to its parent on the box -- an instance check of BX1/BX3.)
- **2-Lipschitz (hypothesis 1).** At E-edges, s(E) = 2s: equality.
  At O-edges, s(O) = (2/3)(s + C1) <= 2s iff s >= C1/2, which
  holds with room by the Size-Floor Lemma.
- **Properness (hypothesis 2).** The Ratio-Floor Lemma, using the
  fence.
- **Lemma-S branch (hypothesis 3).** s(O) = (2/3)(s + C1): holds
  WITH EQUALITY by construction -- W-SAT saturates the window.
- **(D1)/(D2) windows (hypothesis 4).** In s~ = s + 2 C1:
  s~(E) = 2s + 2 C1 <= 2s + 4 C1 = 2 s~ (slack 2 C1), and
  s~(O) = (2/3)(s + C1) + 2 C1 = (2/3)(s + 2 C1) + (4/3) C1
  = (2/3) s~ + (4/3) C1 -- exactly (D2)'s window, saturated.

Full Ax1 counting FAILS by design and is not claimed: by the
Ratio-Floor Lemma, sizes inflate by at least r_floor over distinct
integer labels. At the canonical +1 instance r_floor = S0/u0 = 5/4,
so the count of tree nodes with s <= N is at most the count of
labels <= 4N/5 -- i.e. count(N) <= 4N/5 plus off-tree mass -- and
no additive constant C0 repairs a deficit linear in N. W-SAT's
sizes are also non-integral (the O-child of the +1 root:
s = (2/3)(10 + 3) = 26/3) where the frozen interface demands
s: X -> Z_{>=1}. Both failures are recorded, and both are why every
claim here is at the ENGINE SUBSET only.

## 5. Part (ii): the violation

At every O-edge, by construction:

    s(O-child) - (2/3) s(parent) = (2/3) C1 > 0.

SL(i)'s upper face asserts s(O-child) < (2/3) s(parent) (the
genuine law re-derived inline: the odd predecessor of w is
u = (2w - eps)/3 = (2/3) w - eps/3, additive constant -eps/3, which
for eps = +1 is strictly below (2/3) w). W-SAT sits ABOVE the face
by exactly (2/3) C1 at every O-edge, and the additive gap to the
genuine law is exactly

    (2/3) C1 + eps/3

per O-edge (at the instance: 7/3 at eps = +1, 5/3 at eps = -1 --
positive at both gauges since C1 >= 1). (Evidence: exact
per-edge checks on the box, both gauges.)

## 6. Part (iii): non-entailment at the engine subset

The standard witness inference. A statement DERIVABLE from the
engine hypothesis set holds in every structure satisfying that set.
W-SAT(eps) satisfies the set (part (i), under the fence) and
violates SL(i)'s upper face at every O-edge (part (ii)). Therefore
the engine hypothesis set entails neither the upper face, nor its
additive constant (which implies the face at every O-edge), nor the
exact identity 3u = 2w - eps (likewise). QED

Two boundaries of this inference, stated so they cannot be
over-read:

- It forces NOTHING about full class A: W-SAT is not a member (section 4), so
  the same witness cannot separate the face from the full axiom set. The
  counting-compatible surgery that would is OPEN (door:
  [[research/g2_divergence/bx/wsat_engine_witness_l156/doors/counting_compatible_surgery/_index|counting-compatible
  surgery]]).
- It forces nothing about engine FORMATS avoiding the face: it
  speaks only to what the hypothesis set entails.

## 7. Commentary (recorded readings, NOT certified consequences)

The following two readings travel with this result in the area's
records. Both rest on the consumption certificate of L105
(the SL law's own page, cited at its own standing --
parts of L105 were refuted at their original scope, and the parts
these readings touch survived, but the page carries its own
verdicts). They are preserved here as commentary with their status
marked; neither is part of the claim above.

**Operational rider to (iii).** Per L105's consumption certificate,
the b1kl engine family consumes exactly this size-input set; if so,
no engine of that family derives its own SL consumption from its
own hypotheses -- the exact -eps/3 is beyond-engine-hypothesis
input.

**Four-locus mapping (row accounting).** Running the b1kl skeleton
on W-SAT in size form: every label-only row holds verbatim (part
(i): the labels are genuine). Among the upper-face rows at the
checked violation magnitude (+2), the EXACT-GRADE bookings fail --
the box-fit locus (first in proof order) and the equality-grade
weight soundness -- while SLACK-GRADE bookings survive (the
(64/3)-slack designated-child booking, since (2/3)s + 2 < (64/3)s
for all s >= 1, and the seed-renormalization family). The
multiplicative ratio s(O)/s(parent) = (2/3)(1 + C1/s) tends to 2/3
along growing chains, so exponent-grade bookings survive and the
breakage is confined to constants/thresholds -- consistent with
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]]'s
finding that the one-step ceiling was FORMAT cost, not axiom cost.

**Breakage-zone probe (sketch, successor material).** The exponent-mode witness
suggested by the slack analysis -- a per-odd-step rate 2^{-31/32} (C-equivalent
ledger gain 63/32 in (31/16, 2), breaking the 1/16 retardation floor since
2 - 63/32 = 1/32) -- is Lemma-S-compatible (2^63 > 3^32, so 2^{-31/32} < 2/3)
but properness-OBSTRUCTED in amortized form: the size/label ratio drifts down by
the fixed factor (3/2) 2^{-31/32} < 1 per fast step, so unboundedly many fast
steps drive r -> 0 and sublevel sets go infinite, while chain-bounded use loses
only a bounded constant. Properness alone therefore forces an AMORTIZED window
(per-chain fast-step budgets) while the per-step window stays non-entailed; the
sharp statement is successor work (door:
[[research/g2_divergence/bx/wsat_engine_witness_l156/doors/exponent_mode_witness/_index|exponent-mode
witness]]), not a claim of this page. (Evidence: the three placement integers.)

## What a verifier should attack

1. Compliance (i): is any engine-subset hypothesis actually
   violated? The recursion touches sizes only -- attack the
   Ratio-Floor Lemma's two-case split and the (D1)/(D2) window
   arithmetic.
2. The fence: confirm the injectivity argument consumes
   non-periodicity exactly once and correctly; confirm the canonical
   roots are non-periodic; confirm the periodic-root refutation
   (cycle laps, slopes 8/9 and 2048/2187).
3. The violation arithmetic (ii) and its sign conventions at
   eps = -1 (genuine constant +1/3 there; gap (2/3) C1 - 1/3,
   positive since C1 >= 1).
4. The non-entailment inference (iii): confirm no hidden use of the
   violated face inside the compliance proof.
5. The scope discipline: that sections 4 and 7 claim nothing at
   full class A, and that the commentary section is consumed
   nowhere in sections 1-6.
