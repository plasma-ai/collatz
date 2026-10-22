---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/proof_map
desc: |
  Proof routes from the carry code to same-event physical covers:
  a source-height invariant closes the specified short-window family;
  repetition renewal and local recentering fail at exact interfaces;
  actual source selection or a new conductor transport remains open.
tags: []
sources: []
created: 2026-10-21T02:00:28Z
updated: 2026-10-21T02:00:28Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/proof_map

**Target and deciding tests.** Construct, from the independently supplied
source words and state, nonzero certificates covering the actual signed
physical windows, with a floor eventually greater than the same
event-independent bound on their nonzero signed lifts. The intended
consumer is the fixed-orbit global CARRY joint, including Div, H2,
global NT and unbounded odd depths. A proposed local implication fails
if an actual positive finite event satisfies its stated local hypotheses
and violates its asserted cover or lift transfer. Such a failure does
not refute an implication whose hypotheses include the fixed divergent
orbit. A proposed uniform arithmetic family is tested against its exact
source, shift and address conditions, not a computational cutoff.

All new mathematics below is author-recorded by Plasma AI, tier 0.
L328 is the tier-1 irrationality input, and Bugeaud--Laurent Theorem 3
is used as a published theorem with its read boundary stated in L884.
No route assumes L568's inventory or promotes L567's conditional
transfer to a theorem about actual events.

## Route A: source height forces nonzero digits

The chain is:

1. Generate the independent carry information. L789 and L794, tier 0,
   supply the reciprocal strip and coordinate-word gluing; the original
   64/76 collision is separated for both signs.
2. Find an invariant stronger than the inverse-doubling recurrence.
   [[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/_index|L884]],
   tier 0, supplies the integral source quotient q_j, its local update,
   its high 3-adic precision and its height bounded by (N/D)z_j.
   Bugeaud--Laurent then forces the explicit floor F.
3. Make the estimate uniform. L328 and the near-critical Farey bracket
   bound N/D polynomially and force ell to grow at least as a
   positive power of K. This proves F tends to infinity uniformly
   for beta=K_u-1+kappa, 0<=kappa<=floor(K_v/2), J=[0,A+2],
   and both signs. The attempted open estimate is closed for this family.
4. Generate the shifted and bilateral cover digits locally. L884's
   [[theory/g2_divergence/L884_source_sensitive_inverse_window_floor/source_code|source-word construction]]
   supplies these by fixed bit cells on a growing graph. The floor
   guarantees that its row-zero witness selector succeeds. This closes
   the boundary-state and nonzero-cover construction for the family,
   without a target inverse or period table. Optional higher wall
   evaluation remains available through L796, tier 0.
5. Put the actual bounded lifts in these windows on a common cofinal
   set. The exact left/right transport is proved; canonical r=1,2
   addresses lie strictly inside, and an explicit range of r=1
   rotations does too. The required event selection and common bound
   are **open**. They belong to the combined fixed-orbit realization
   argument. The arithmetic theorem does not select those events.

The source estimate was tested first on both signs and boundary addresses
at the first actual three-shift. The nontrivial retained large
certificate is an arithmetic calculation over a whole specified window,
not a scan interpreted as uniformity. Its scope is precisely step 3.
This route survives and closes a real segment of the proof map; it
stops at step 5, not at a remaining determinant calculation.

## Route B: renew the window through many repetitions

The proposed chain was to take the exact address j=(r-1)A+1,
translate the first window to it, and reuse Route A's floor.
The deciding step is a bound on the source quotient after that
translation. Increasing the auxiliary h multiplies its height allowance
by a power of two. No bound of the needed strength survives merely from
the recurrence.

More decisively, the actual positive first-target event r=1111,
y=-1 has j=21091 and representative 1, whereas the first signed
window has minimum 1089. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/source_windows|retained renewal witness]]
therefore refutes unconditional repetition renewal. Replacing j by a
congruent order representative changes the physical window and does not
repair the implication.

**Disposition.** This local renewal rule fails. Its first-principles
repair must bound the quotient height using additional orbit structure,
or transport to a genuinely different word/conductor while keeping the
integer lift. A fresh initialization or larger finite table supplies
neither. The rejection is not a counterexample to Div/H2/NT.

## Route C: reblock at the next parent

The proposed chain was to append an actual Farey parent, thereby form
a larger source word, and transfer the event to its short window.
The exact deciding step is whether the parent actually occurs after the
maximal repeated block.
[[theory/g2_divergence/L885_signed_lift_parent_continuation/_index|L885]],
tier 0, settles that local question:

\[
 \text{left next}\iff v_2(y)\ge A_u,\qquad
 \text{right next}\iff v_2(y)=A_v-1.
\]

Either continuation itself forces |y|>=2^min(A_u,A_v-1), at any
r, which closes the bounded-lift contradiction on that restricted
family. But maximality only gives v_2(y)<A. The retained positive
realizers y=-1,-2,-64,-1024 supply neither continuation, while
y=-128 and -2048 meet the exact right and left boundaries.

**Disposition.** The continuation criterion and its conditional
contradiction are proved; the inference from maximality to continuation
is false. A global theorem supplying either continuation on the same
cofinal bounded-lift events would close this route. It is an explicit
open source-selection step, not a consequence of the Farey word grammar.

## Route D: crop or use a uniformly short exit

Cropping to the last two copies puts the new address inside the proved
window, so the next attempted step was preservation of the small lift.
The exact transfer is y_new=3^((r-2)K)y; it fails that requirement.
Replacing cropping by an arbitrary short exit is also insufficient
under bounded local recoding: the actual family
r=1111+1705t, y=-1 has endpoints tending to infinity. For every
fixed exit bound H, new-word length bound M and repetition bound R,
every such actual recoding has

\[
 |y_{\rm new}|\ge
 {X_t/2^H-6^M\over2^{RM}}\longrightarrow\infty.
\]

The [[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/parent_continuation|exact recentering proof]]
establishes this for all t, not by exhausting a finite list of local
repairs. This failure chooses between bounded local renewal and a
transport using a growing new word or a global survival property.

**Disposition.** Both bounded local repairs fail at preservation of
the same signed integer bound. A surviving growing-word recoding must
supply its actual occurrence, exact new signed lift, uniform bound,
source anchor and unreduced address. None is supplied by taking a new
canonical modular representative. The fixed-orbit realization argument
must additionally say why its chosen recoding recurs cofinally.

## Route E: use a growing canonical Farey word

The next repair permits the new word length to grow with r, so
Route D's bounded-length obstruction no longer applies. The canonical
candidates are w(u)w^r and w^r w(v), mechanical words at
u+r(u+v) and r(u+v)+v. Their deciding step is whether the
required parent context exists on the same small-lift event.

The appended parent is governed by Route C. The preceding parent
requires a different prime, and the attempt yields a further exact
criterion in L885: a positive u predecessor needs

\[
 y\equiv2^{A_v-1-rA}3^{K_u-1}\pmod{3^{K_u}},
\]

hence v_3(y)=K_u-1. A positive v predecessor needs
3^(K_v) dividing y. Both also retain the exact positivity condition
2^(A_i)x>c_i. These necessary and sufficient existence criteria
come from the inverse affine word and the same exact Wronskians.
Existence does not select the past of a specified orbit.

Thus any actual preceding or following parent already forces a growing
lift, at arbitrary r. The y=-1 first-target event has neither
positive parent predecessor nor either next parent. This refutes the
unconditional canonical-growing-word recoding at its occurrence step.
It also gives a useful positive conditional route: prove any one of
the four actual parent contexts on the common cofinal bounded-lift set,
and L885 supplies the contradiction directly. The actual fixed-orbit
context theorem remains open. A different growing word is not ruled
out, but would need a different occurrence and lift-transfer theorem.

## Why a larger generic wall calculation is not another proof

L790--L796, all tier 0, provide nonunit-safe identities and complete
finite-halo arithmetic on a growing graph. Their stated job is held.
For this floor implication every nonzero higher-row witness is dominated
by a one in its own halo, so unrestricted determinant-cover existence is
equivalent to the row-zero cover. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/number_wall_certificates/state_reopen/window_interface|cover comparison and long-zero-run family]]
decide against extracting an unconditional constant cap from evaluator
rules and unimodularity alone. Route A adds a source-height estimate,
which is the ingredient that changes that conclusion.

A bounded ordinary-wall substitution remains a separate construction
problem with the period cost already recorded in the inherited wall
analysis. The present growing-graph construction makes no assertion
about it. It is not an omitted source of a same-event floor.

## Remaining division of the argument

The local arithmetic supplier is L884: source words, signs, shifts,
bilateral digits, uniform covers and growing floors for its exact
family. L885 supplies alternative all-r criteria on both sides of the
block, using both primes. The combined
global CARRY argument must select actual events and one constant
C(n,V) on a common cofinal set, using full forward survival and the
fixed-orbit hypotheses wherever needed.

The next mathematical discrimination on the supplier side is a
growing-word/conductor transport that preserves a bounded signed lift,
or a new source-height estimate for the physically inherited long-r
addresses. The stated local renewal, parent selection and bounded
recenterings cannot stand in for it. The global inventory and
conditional L567 transfer remain explicit; there is no L528 conclusion
or m=92 payoff from this proof map.
