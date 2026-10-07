---
name: theory/g2_divergence/kl/L716_sw_positive_density_second_basin
desc: |
  L716 (positive-density second basin): L715's counting bound
  gives the existing two-track witness S_W a planted basin of lower
  natural density at least c/5. It answers L101's literal routing
  question at every finite K >= 2 and at infinity. Author-recorded,
  tier 0; the input from L715 retains its recorded tier-2 standing.
tags: []
sources: []
id: L716
statement: |
  Let C(n) = n/2 for even n and 3n+1 for odd n, and let T0(n)
  = n/2 for even n and (3n+1)/2 for odd n, on positive integers.
  Assume the counting conclusion of L715, with its fixed rational
  c = Collatz.L715.densityConstant > 0 and fixed natural cutoff
  X0 = Collatz.L715.cutoff > 0. Thus for every natural X >= X0,
  at least cX positive n < X reach 1 under the ordinary Collatz map
  C within (523/50) log n ordinary steps, with natural logarithm. Let
  R = {n in Z_{>=1} : C^k(n) = 1 for some natural k}.
  Let S_W = (Z_{>=1}, T_W, s = id, pi) be the two-track member of
  L49 and L99, with F = 5 Z_{>=1}, G its complement, and T_W(5n)
  = 5 T0(n), T_W(g(n)) = g(T0(n)), where T0 is the genuine shortcut
  map and g enumerates G increasingly. Put P1 = {1,2}, P2 = {5,10},
  B2 = {x : T_W^j(x) belongs to P2 for some natural j}, and
  A_R(m) = #{n in R : n <= m} for natural m.
  (a) B2 = 5R. For every natural N >= 0,
  #{x in B2 : s(x) <= N} = A_R(floor(N/5)); if
  floor(N/5) + 1 >= X0 this count is at least
  c (floor(N/5) + 1).
  (b) With lower natural density defined using inclusive integer
  cutoffs, lower_s_density(B2) = lower_natural_density(R)/5
  >= c/5 > 0. No density limit is asserted.
  (c) For every finite K >= 2 and for K = infinity, and every unit
  gauge eps permitted by BX, S_W satisfies Ax1-Ax3 and BX(eps,K),
  has the disjoint cycles P1 and P2, and has an off-cycle nonperiodic
  unit-label entry point 4 into P1. Its first basin contains Anc(4),
  with #{z in Anc(4) : z <= x} >= (1/2)(x/12)^(1/4) for x >= 12.
  Since B2 has positive upper s-density as well, S_W satisfies both
  literal Q(KL) basin conditions of L101 and witnesses R(K) at all
  these levels, including the frozen question R(infinity).
  Consequently the KL-grade axioms admit a second attractor with a
  positive-density basin. This concerns a relabeled model, not a
  second attractor of the genuine Collatz map. [map: ordinary C,
  genuine shortcut T0, and model T_W; only reaching-1 sets are
  transported between C and T0, not step counts]
status: proved
tier: 0
depends_on: [L9, L49, L99, L101, L715]
created: 2026-09-07T08:04:56Z
updated: 2026-10-07T20:07:02Z
---

# theory/g2_divergence/kl/L716_sw_positive_density_second_basin

[[theory/g2_divergence/kl/_index|..]]

[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_proof|_proof]]: Proof of L716: forget L715's clock, identify ordinary and shortcut
convergence, count the scaled basin exactly, and apply L99's full
package to L101's literal routing conditions.

***

**Area frame.**
[[theory/g2_divergence/kl/_index|The KL chapter places this witness among the limits of backward-counting axioms.]]

**Significance.** The literal second-basin question in
[[theory/g2_divergence/kl/L101_kl_question_routing/_index|L101]] lacked a
positive-density conclusion for the genuine convergent set. Mazur's
[[theory/g2_divergence/L715_explicit_positive_density_log_time/_index|L715]]
supplies that input. The existing model already has all the required
backward structure, itinerary counts, cycles, and first-basin entry. Its
planted basin is exactly a scaled copy of the genuine convergent set, so
the new input supplies the missing density condition without constructing
another model.

**Counting convention.** All counts here include the positive integers
up to the stated integer cutoff. L715 counts positive starts strictly
below its cutoff variable; the proof uses `X = floor(N/5) + 1` to match
that endpoint exactly. The model's size function is `s = id`, not the
track index. Thus a point `5n` contributes at size `5n`, and the density
factor is exactly `1/5`.

**Standing and dependencies.** This is an author-recorded corollary,
tier 0, conditional on the counting statement of L715. L715 is recorded
at tier 2 for its native Lean proof and independently graded whole-statement
fidelity; its paper-source record remains claims checked. The independent
kernel keepers retain the explicit hypotheses `densityConstant = Spec.c`
and `cutoff = Spec.X0`. Constant correspondence rests on independent
symbolic comparison; no analytical proof audit, successful constant bridge,
or executed mutation certificate is claimed.
The other consumed claims retain their existing standing. Only the
ordinary/shortcut reaching-1 equivalence of
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] part (0)
(L9 stands at tier 1) is used from L9; its verified floor and other
assertions are not inputs.
[[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]] supplies the exact model
and its class-A verdict;
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]] supplies full BX compliance and the root-4
floor; L101 supplies the literal routing definition and proved equivalence.
This composition does not acquire an independent audit or Lean warrant
from its inputs. Mazur supplies the new convergence-density theorem;
this claim records its elementary consequence for the corpus's existing
model.

**Scope.** The model's labels are the track indices, multiplied by the
chosen unit gauge, modulo powers of three. They are not raw arithmetic
residues of model points. The same model works for each permitted gauge
with the corresponding label family. Nothing here gives a second genuine
Collatz cycle, a density limit, convergence of every genuine start, or a
uniform bound for all backward forests.

L101's structural lemmas and its routing equivalence remain valid. Its
all-live level-1 construction problem, and the separate problem of
obtaining sharp class exponents from a level-2 Perron certificate, are not
settled by this witness. The positive-density existence question no longer
depends on either of those constructions.

**How to verify.** Read the
[[theory/g2_divergence/kl/L716_sw_positive_density_second_basin/_proof|proof]]
against L715's strict counting interval, L9 part (0)'s set equivalence, and
L49/L99's definitions of the tracks, size function, labels, and root 4.
The only new arithmetic is exact floor counting and a limit comparison;
no finite orbit experiment certifies the asserted asymptotic density.

## Roadmap

The literal Q(KL) existence question is resolved at the stated
author-recorded standing. No mathematical gap remains in the elementary
transport argument under its L715 premise. The stronger all-live
level-1 realizability and Perron/exponent questions remain on
[[research/g2_divergence/kl/kl_question_routing_l101/_index|the research page]].
