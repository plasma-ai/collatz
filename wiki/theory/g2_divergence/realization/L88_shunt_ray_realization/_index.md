---
name: theory/g2_divergence/realization/L88_shunt_ray_realization
desc: |
  L88 (shunt-ray realization): an explicit synthetic level-1 element
  model of the congruence-counting axioms (i)-(vii), both signs, with
  total count Theta((log x)^2) -- level-1 congruence counting
  certifies no growth, no density, no co-completeness, and
  gamma-model_1 = gamma*_1 = 0. Home of the element-model spec
  (Definition R1) and the realization gap ledger; the class-blind
  local cap (viii) kills the witness, so the enriched question
  stays open. Proved; map: T_eps (3n+-1) shortcut.
tags: []
sources: []
id: L88
statement: |
  In the level systems of the congruence-counting class (L15) over
  the shortcut maps T_eps(n) = n/2 (n even), (3n + eps)/2 (n odd):
  the shunt-ray model M_eps is, for each sign eps, an explicit
  synthetic level-1 element model of the class axioms (i)-(vii)
  whose total count satisfies n(x) <= (log2 x + 1)^2 for all x >= 8
  and n(x) >= (1/8)(log2 x - 1)^2 for all x >= 2^11, hence
  n(x) = Theta((log x)^2): sub-polynomial but unbounded.
  Consequently no derivation sound over the (i)-(vii) class at
  level 1 certifies growth ("total count >= C x^delta", any
  delta > 0), positive density, or co-x^delta completeness (any
  0 < delta <= 1 and C < 1), and gamma-model_1 = gamma*_1 = 0: the
  realization program is complete at level 1, with the infimum
  attained. Scope: the closure is for the frozen class (i)-(vii)
  exactly. The local per-class cap (viii) -- for every class a and
  all x, f_a(x) - f_a(x - 3^k) <= 1 -- is true of every integer
  model and every negation pullback, is class-blind and transports,
  and kills the shunt-ray witness; the (viii)-enriched level-1
  question is open (gap R-d). Pullback barriers are
  enrichment-robust; synthetic ones are not.
  [map: T_eps shortcut, both signs]
status: proved
tier: 0
depends_on: [L15]
created: 2026-07-23T21:00:00Z
updated: 2026-10-07T21:08:59Z
---

# theory/g2_divergence/realization/L88_shunt_ray_realization

[[theory/g2_divergence/realization/_index|..]]

[[theory/g2_divergence/realization/L88_shunt_ray_realization/_proof|_proof]]: Proof of L88: model semantics and the element-model packaging
(Definition R1), certificates bind every model (Remark R2), the
level-1 lift degeneration, the shunt-ray construction with all
five axiom clauses, the Theta((log x)^2) count, the level-1
barrier theorem, the (viii) scope theorem, and the general
realization schema (Definition R4) with schema soundness.

[[theory/g2_divergence/realization/L88_shunt_ray_realization/evidence/_index|evidence/]]: Machine evidence for L88: the level-1 lift degeneration, the
structural axioms of Definition R1 node by node on the generated
shunt-ray model, the cap at every event size <= 2^40 with exact
maxima of n(x)/x (6/31 and 9/34), integer sufficient forms of both
Theta((log x)^2) bounds, the crossover, the (viii)-violation
witnesses, and negation equivariance. Exact arithmetic; ~0.1 s
quick, ~0.3 s full.

***

**Significance.** The congruence-counting class of
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]] proved that no
level-1 CERTIFICATE exists (gamma*_1 = 0) -- a statement about the
split-adversary game. This claim is strictly stronger in scope: it bars every
DERIVATION sound over the level-1 axioms, certificate-shaped or not, from
certifying growth, density, or co-completeness. The mechanism is realization:
an explicit synthetic structure (the shunt-ray model) that satisfies every
axiom the class consumes while carrying only Theta((log x)^2) elements. A
statement false in one model of the axioms is not derivable from them, so the
model's provable smallness converts wholesale into underivability. Level 1 is
thereby completely mapped by two independent mechanisms -- game degeneration
(L15's level-1 emptiness) and synthetic realization (this page) -- and the
barrier statements are exhaustive there. This page also fixes, once for the
whole realization program, the element-model packaging **Definition R1** (the
concrete form of model semantics that the level-2 and level-3 barriers
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]] and L113
instantiate, and that the anchored-tree instrumentation L107 consumes
spec-only), the certificates-bind-models principle (Remark R2), and the
general realization schema (Definition R4) whose gap ledger organizes the
levels above.

**The witness in one paragraph.** At level 1 the odd-edge lift condition
3b == 2a - eps (mod 3) degenerates to 0 == 0: every class in Z/3 is a legal
lift of every available class -- in particular the dead class 0. The
shunt-ray model exploits exactly this: a doubling spine anchors both unit
classes, and every available spine element routes its one odd child straight
into the dead class, where it can only double forever (a "shunt" onto a dead
ray). Log-many spine elements plus log-many rays of log-many elements each
give a (log x)^2 count. At levels k >= 2 the three lifts of an available
class share their residue mod 3^(k-1), so this dead-class routing is
impossible by choice -- the steering rigidity of
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]] -- and the
realization program above level 1 needs steered witnesses instead.

**The gap ledger (the k >= 2 program).** The page's Definition R4 schema turns
realization at higher levels into four named gaps, whose standing is: R-a (cap
normalization) -- resolved at k = 2 and k = 3 by root-size normalization
([[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]] section 3;
L113 for k = 3): the cap axiom holds once the root size is at least the
certificate's cap constant, with every R1 law exact. R-b (value equality
gamma-model_k = gamma*_k) -- the weak route (any stationary schedule with
certified spectral exponent < 1 yields the level-k density barrier) is delivered
at k = 2 and k = 3; the equality itself is open, behind
[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|the
stationary-value-equality door]]. R-c (windowed faithfulness) -- closed:
window-schedule certificates (L58, this area) are sound over the same axioms
(i)-(vii) read off R1 element models -- the one datum beyond the axiom
vocabulary their soundness chain uses, disjointness of even- and odd-child
counts, is supplied verbatim by (O)'s image-disjointness clause, and window
membership is rational arithmetic on compositions, never element size data -- so
every realization bound caps windowed derivations too, with gamma*_k read as the
windowed value. R-d (enrichment) -- open at k = 1 and k = 2, behind
[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/rd_enriched_realization/_index|the
R-d enrichment door]].

**Honesty: the frozen class, and what (viii) teaches.** The barrier is
exactly as strong as the axiom list is complete, and the list is frozen by
definition: (i)-(vii) is what L15's game, certificates, and soundness proof
consume. No informal gloss of this claim may say "no congruence-counting
argument" without the class qualifier, because a true, transportable,
class-blind congruence fact outside the class exists: the local per-class cap
(viii) (at most one integer per residue class in any half-open window of
length 3^k). Every integer model and every negation pullback satisfies
(viii); the shunt-ray model provably does not -- its exact size laws force
class-0 elements at distance 1 (the identity D_(i+2,0) = 4 D_(i,0) + eps
against D_(i,2) = 4 D_(i,0), at every pair of shunt indices two apart) -- and
by this very claim (viii) is not derivable from (i)-(vii), so the omission is
real. The resulting asymmetry is part of the method map: PULLBACK barriers
([[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]'s
falsifier, [[theory/g2_divergence/c2/L57_quantified_anchor_barrier/_index|L57]]'s
anchor barrier) survive enrichment by any class-blind axiom true of integer
data, because their witnesses ARE relabeled integer data; SYNTHETIC barriers
trade that robustness for strength (they kill growth and density claims,
which pullbacks of large true trees cannot), and each synthetic barrier must
name the axiom list it closes. The parity-of-E-runs candidate for what R1
"forgets" is eliminated -- it is entailed by (E)/(O)'s class laws at every
level, sign, and schedule (L132, the R-d entailment elimination, filed
separately) -- so the enrichment hunt narrows to the value/anchor channel.

**Relation to neighboring programs.** The realization move here -- a
synthetic member of a formal class carrying the class's axioms while
violating the target conclusion -- is performed independently in the
statistical class of the divergence program by L34's ghost-ray witness
(class-A statistics; informs, never supports: the two constructions share no
machinery). Sign symmetry needs no second construction: the model is built
once per sign, and the negation relabeling N(a) = -a of
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] carries
M_(+1)'s class data to legal -1 class data with identical counts -- the
equivariance is of the class, not of any particular integer data.

**How to verify.** [_proof.md](_proof.md) is the complete self-contained
argument: Definition R1 and why element models are models of the class,
Remark R2 (certificates bind every element model), the level-1 lift
degeneration, the shunt-ray construction with all five axiom clauses proved
(including the exact small-x cap analysis), the Theta((log x)^2) count, the
barrier theorem, the (viii) scope theorem, and the Definition R4 schema with
schema soundness. `evidence/main.py` machine-checks every load-bearing
computation in exact integer/Fraction arithmetic: the structural axioms node
by node on the generated model, the lift degeneration, the cap at every
event size up to 2^40 with the exact maxima of n(x)/x (6/31 at x = 31/3 for
+1, 9/34 at x = 34/3 for -1), the integer crossover forms of both count
bounds, the anchor at x_1 = 16, the (viii)-violation identities and their
concrete witnesses, and the negation equivariance of the transition data.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L88 as the realization program's frame claim: Definition R1 and the
level-1 complete map, the element-model sense every barrier witness
and transport theorem is stated in]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with the count bounds machine-verified at exact event sizes both signs. The
scope boundary -- barrier for the frozen class exactly, (viii)-enriched question
open -- was drawn after adversarial scrutiny of the original argument exhibited
(viii) as a true transportable fact outside the class that kills this witness;
the boundary is preserved on this page as a permanent method lesson, and the
open enrichment question lives behind
[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/rd_enriched_realization/_index|the
R-d enrichment door]]. The value-equality half of the k >= 2 program is behind
[[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|the
stationary-value-equality door]]. The claim is recorded by its author (tier 0).
This card describes a fresh-context refutation review that matched the filed
statement to the row (the explicit two-sided bounds inherited verbatim from the
old proof page's theorem, the scope clause an earlier audit added carried in
full); re-derived the model hostilely (Lemma 1 degeneration, the R3 size and
class laws, the cap chain, the exact maxima both signs by hand, the lower-bound
domination argument with its t >= 28 threshold, the (viii)-collision identity
and both witnesses, and the load-bearing Remark-R2 bridge audited at its L15
source); confirmed both evidence modes green with five mutation probes, four
convicting red and fast; and mounted original attacks (a fully independent
census to 2^45 with the closed-form n(x) cross-checked at every event,
count-bound stress, and an exhaustive class-0 gap sweep characterizing every
sub-3 gap as a dyadic multiple of a forced collision) that failed to refute the
claim. Two evidence findings are folded in: the tautological D_(i,2)-identity
check is replaced by a two-E-step construction checked against the census, and
the census event count is pinned per mode (the review showed a halved census
passed every quick-mode check; the quick pin at 2^24 closes it, with the
independent census of the review's harness as the standing second route). That
harness is retained under
[[theory/g2_divergence/realization/L88_shunt_ray_realization/evidence/verify/_index|evidence/verify/]]
as a reviewer leg (one declared repair made on filing, everything else
verbatim), without a report or grade, so it confers no tier. On 2026-10-07
three proof steps of Theorem 1 in [_proof.md](_proof.md) were repaired: its
growth clause (3)(a) was restricted from every constant C to C > 0 (for
C <= 0 the bound holds trivially, and step (3) uses C > 0); step (3)'s
co-completeness bound was corrected from x - C x^delta >= x/2 to
x - C x^delta = (1 - C) x at delta = 1 (the x/2 bound fails for
1/2 < C < 1); and the passage from events to real x in step (2) now applies
the analytic bound directly for log2 x >= 28, using the machine-checked
integer form only for 11 <= log2 x < 28, where it had consumed that form
at events above the checked range 2^40.

## Roadmap

- [ ]
  [[research/g2_divergence/realization/shunt_ray_realization_l88/doors/rd_enriched_realization/_index|rd_enriched_realization]]
  (gap R-d) -- does a level-1 model of (i)-(vii)+(viii) with sub-polynomial
  count exist? Open at k = 1 and k = 2.
- [ ]
  [[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|stationary_value_equality]]
  (gap R-b) -- gamma-model_k = gamma*_k for k >= 2; only the weak route is
  delivered.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, verdict) and
  a distinct grader's grade retained under `evidence/verify/`; the reviewer
  harness retained there is a leg, not a report.

**Next:**

1. [[research/g2_divergence/realization/shunt_ray_realization_l88/doors/rd_enriched_realization/_index|rd_enriched_realization]]
   -- the hunt is narrowed to the value/anchor channel (the parity-of-E-runs
   axis eliminated by L132's entailment); either answer is progress.
2. [[research/g2_divergence/realization/shunt_ray_realization_l88/doors/stationary_value_equality/_index|stationary_value_equality]]
   -- attempt LP duality between the Bellman recursion of the split-adversary
   game and stationary schedules.

## Research

Approaches and exploratory work concerning L88 are collected in
[[research/g2_divergence/realization/shunt_ray_realization_l88/_index|its research collection]].
