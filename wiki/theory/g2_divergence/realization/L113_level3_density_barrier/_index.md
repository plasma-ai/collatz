---
name: theory/g2_divergence/realization/L113_level3_density_barrier
desc: |
  L113 (level-3 density barrier + model projection): steering
  rigidity at k = 3 (3 lifts per available class, sharing their
  residue mod 9), exhaustive 19683-schedule sweep both signs with
  exact Perron certificates (clean bound 863/1000), the R1-exact
  witness M*_3(-1) at root size 350478, the barrier 3881/10000 <=
  gamma*_3 <= 1 + log2(863/1000) < 7875/10000 (+1 by L16
  transport), Lemma P projection making model-barriers monotone,
  and the rising-freedom stratification. Proved; map: T_eps
  shortcut.
tags: []
sources: []
id: L113
statement: |
  Work at level k = 3 (classes Z/27) in the level systems of the
  congruence-counting class (L15) over the shortcut maps
  T_eps(n) = n/2 (n even), (3n + eps)/2 (n odd). (a) Steering
  rigidity: in every level-3 element model (Definition R1 of L88),
  every available element (class == 2 eps mod 3; exactly 9 available
  classes mod 27 per sign) has an odd child whose class is one of the
  3 lifts b of (2a - eps)/3, and the three lifts share their residue
  mod 9. Model freedom at level 3 is exactly the choice of mod-27
  refinement of a DETERMINED mod-9 value, per available element
  (stationary schedules -- one choice per class -- are the swept
  subclass): steering, never pruning, never steering the mod-9 fate.
  (b) Steered witness: there is an explicit stationary schedule
  sigma*_3 per sign (9 assignments each), each with exact Perron
  certificate rho(T_sigma*) <= 863/1000 < 1 (positive rational
  vector, entrywise exact inequalities; raw certificate minimum
  59113/68513). The eps = -1 unfolding M*_3(-1), root-size normalized
  (root 350478 at class 1; size floor c/C0 = 53.279... >= 1;
  no-pure-odd-divergence via rho < 3/2), is an R1-exact level-3
  element model. The eps = +1 unfolding is NOT claimed as a model
  (the draft +1 unfolding cap fails: odd-step deficits double under
  even steps, and a corrected cap would need root >= 10748, exceeding
  the emitted 10059); the +1 sweep optimum and mirror correspondence
  stand as corroboration only. (c) Barrier, both signs: 3881/10000 <=
  gamma*_3 <= 1 + log2(863/1000) < 7875/10000 (decimals certified by
  integer powers; lower bound = the k = 3 certificate row of L15) --
  no level-3 derivation sound over the (i)-(vii) class certifies
  positive density, a growth exponent above 1 + log2(863/1000), or
  co-x^delta completeness; eps = -1 directly by M*_3(-1), eps = +1 by
  L16 certificate transport (identical constants, level-for-level).
  (d) Sign symmetry: the negation relabeling (L16) maps the eps = -1
  automaton onto the eps = +1 automaton with schedules corresponding
  via sigma_+(a) = -sigma_-(-a) mod 27; the two independent sweeps'
  optima correspond under exactly this map (machine-checked,
  optimum-to-optimum) with identical certified bounds. (e) Sweep
  completeness: the certified bound is the minimum of exact
  per-schedule upper bounds over ALL 3^9 = 19683 stationary schedules
  per sign, both signs independently (no screening, no floats).
  Lemma P (model projection): every level-(k+1) element model of
  (i)-(vii) projects (labels reduced mod 3^k) to a level-k element
  model with the same element set, sizes, and total counting
  function; per-class counts aggregate. Corollary P1: gamma-model_k
  <= gamma-model_(k+1) for all k >= 1, and any level-j steered
  witness caps gamma*_k for all k <= j (numerically vacuous at j = 3:
  the descended bound 0.7875 exceeds the k = 2 bound 0.6118).
  Remark S (freedom stratification): the certified-upper-bound
  sequence 1 + log2(rho-cert(k)) = 0, < 0.6118, < 0.7875 at
  k = 1, 2, 3 rises; the underlying barrier provably rises 1 -> 2
  (L15's 283/1000 > 0), the strict rise 2 -> 3 is OPEN; each level's
  steering freedom lives one 3-adic layer above what the previous
  level determines and cannot reproduce the previous winner; NO
  for-all-k claim. [map: T_eps shortcut, both signs]
status: proved
tier: 0
depends_on: [L15, L16, L88, L89]
created: 2026-07-23T22:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/realization/L113_level3_density_barrier

[[theory/g2_divergence/realization/_index|..]]

[[theory/g2_divergence/realization/L113_level3_density_barrier/_proof|_proof]]: Proof of L113: steering rigidity at level 3 (three lifts sharing
their residue mod 9), the exhaustive 19683-schedule sweep with
exact Perron certificates (clean bound 863/1000), modelhood of
the root-size-normalized witness M*_3(-1), the failure analysis
of the native +1 unfolding cap and the transfer route replacing
it, the barrier 3881/10000 <= gamma*_3 <= 1 + log2(863/1000) <
7875/10000, Lemma P (model projection), and the freedom
stratification (Remark S).

[[theory/g2_divergence/realization/L113_level3_density_barrier/evidence/_index|evidence/]]: Machine evidence for L113: level-3 steering rigidity tables, the
exhaustive 19683-schedule sweep both signs with exact Perron
certificates (min 59113/68513, mirror optimum-to-optimum), the
cap-constant ceilings (350478 exact; +1: emitted 10059 vs
corrected 10748 -- the refutation record), size floors,
deficit-doubling counterexamples, pure-odd termination, honest
lower-bound censuses with Lemma P (E)-instances, and the exact
decimals (7875 tight). Exact arithmetic; ~0.1 s quick, ~3 s
full.

***

**Significance.** This is the third rung of the exponent ladder and the
level where the realization program's economics change. At level 1 the
adversary kills the odd channel outright
([[theory/g2_divergence/realization/L88_shunt_ray_realization/_index|L88]],
gamma*_1 = 0); at level 2 it exploits the one determined death among
the lifts ([[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]],
cap 0.6118); at level 3 no available class has all-dead lifts, and the
best the adversary can certify by exhaustive search over all 19683
stationary schedules per sign is rho <= 863/1000 -- a cap of 0.7875,
visibly closer to 1. Together with
[[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]'s
certified level-3 floor 3881/10000 this brackets the level-3 optimum in
[3881/10000, 7875/10000), and the rising sequence of certified caps 0,
< 0.6118, < 0.7875 at k = 1, 2, 3 is the freedom-stratification datum
for the decisive sup question sup_k gamma*_k = 1: fixed-level steered
witnesses are not on track to hold any uniform barrier below 1. Lemma P
gives the ladder its one-way structure -- level-(k+1) models project to
level-k models with identical counts, so model-barriers are monotone
and every deeper witness caps every shallower level.

**The repair carried in the statement.** The claim's +1 side is proved by
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]] certificate
transport, NOT by a native +1 witness. A draft argument capping the +1 unfolding
directly was refuted -- odd-step size deficits double under even steps, so its
"slop <= 1" accounting fails on the witness itself (exact counterexample paths
in the proof), and the corrected accounting demands a root size (>= 10748) the
emitted witness (10059) does not have. The statement therefore claims R1-exact
modelhood for eps = -1 only, exactly as proved; re-emitting a +1-native witness
at the corrected root is the open work of
[[research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood/_index|the
+1-native-modelhood door]].

**Honesty notes.** (1) The certified stratification values are minima of
certified UPPER bounds on rho; no per-schedule lower bounds were computed, so
the true infima could be smaller -- Remark S claims the rise of the certified
sequence, the proven rise 1 -> 2, and nothing more (the strict rise 2 -> 3 is
open, see
[[research/g2_divergence/realization/level3_density_barrier_l113/doors/strict_rise_2_to_3/_index|the
strict-rise door]]). (2) The count bound at the exponent 1 + log2(863/1000)
itself carries a log factor; the statement's barrier uses only exponents
theta' > it, all < 1. (3) Census semantics: the enumeration censuses in the
evidence are LOWER bounds on N(y) (frontier-margin enumerations prune paths that
peak above the margin), so their N(y) <= y checks are refutation-probative
corroboration only. (4) The dependence on L88 (Definition R1 and Remark R2 are
load-bearing in modelhood and barrier steps) is recorded in `depends_on`,
alongside L15 (class, floor row), L16 (+1 transport), and L89 (weight-argument
pattern and bracket comparison). (5) M*_3(-1) has not been checked against the
enrichment axiom (viii); the (viii)-enriched level-3 question is open, the same
status as levels 1 and 2.

**How to verify.** [_proof.md](_proof.md) is the complete self-contained
argument: the rigidity lemma, the sweep and exact certificates, M*_3(-1)
modelhood clause by clause (root-size normalization with the exact
ceiling 350478), the +1 failure analysis and transfer route, the
barrier assembly, Lemma P with Corollary P1, and Remark S.
`evidence/main.py` machine-checks, in exact integer/Fraction
arithmetic: the rigidity tables, the EXHAUSTIVE 19683-schedule sweep
both signs (default mode; quick mode sweeps a deterministic subset and
re-verifies the pinned winners), the entrywise Perron certificates, the
mirror optimum-to-optimum correspondence, the cap-constant ceilings
(350478 exact, 350477 fails; +1: 10059 emitted vs 10748 corrected --
the refutation), the size floors, the deficit-doubling counterexamples,
the anchor ray, pure-odd termination, the censuses with Lemma P
(E)-instance checks, and the integer-power decimals (7875 exact:
7874 fails).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L113 as the realization program's level-3 barrier: the steered witness
capping level-3 congruence certificates, its plus half riding the
negation transport]].

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with every certificate and constant machine-verified exactly. The statement
carries one major repair from the claim's original adversarial scrutiny,
preserved explicitly: the +1 half rides L16 certificate transport because the
draft native +1 cap was refuted (deficit doubling), and the corrected native
route remains open work behind
[[research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood/_index|the
+1-native-modelhood door]]. The stratification question the claim surfaces --
whether the barrier strictly rises from level 2 to level 3 -- is open behind
[[research/g2_divergence/realization/level3_density_barrier_l113/doors/strict_rise_2_to_3/_index|the
strict-rise door]]. The level-2 instance of the construction is
[[theory/g2_divergence/realization/L89_level2_density_barrier/_index|L89]]; the class
and floor are [[theory/g2_divergence/c2/L15_congruence_counting_class/_index|L15]]; the
transport machinery is
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]. The claim
is recorded by its author (tier 0). This card describes a fresh-context
refutation review -- the declared statement repair scrutinized hardest -- that
confirmed the repair real, complete, and honestly declared (the draft +1 native
cap's refutation re-derived by hand AND by independent simulation, deficits
(1/3) 2^m doubling under even steps; the corrected constant arithmetic
consistent; the repaired L16-transport route sound with the +1 sweep honestly
downgraded to corroboration); matched every row clause; re-derived the proof by
hand (Lemma 1, ord(2) mod 27 = 18, the cap ceiling arithmetic with 350477
failing, no-pure-odd-divergence, the barrier decimals exact, Lemma P clause by
clause); confirmed the evidence green both modes with four mutation probes
convicting red and fast; and mounted original attacks (a full independent
19683x2 sweep both signs, the converged cap vector reproduced exactly, a Lemma-P
concrete instance, and the odd-edge chain-length pin) that failed to refute the
claim. The review discovered the sweep minimum is an exact 9-WAY TIE per sign
with the tie sets mirror-equivariant under sigma_+(a) = -sigma_-(-a) -- a
stronger end-to-end L16 corroboration than optimum-to-optimum, now recorded in
[_proof.md](_proof.md) and checked tie-aware in the evidence (the statement is
unaffected: it claims existence and the minimum value). The review's harness is
retained verbatim under
[[theory/g2_divergence/realization/L113_level3_density_barrier/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report or grade, so it confers no tier.

## Roadmap

- [ ]
  [[research/g2_divergence/realization/level3_density_barrier_l113/doors/strict_rise_2_to_3/_index|strict_rise_2_to_3]]
  -- genuine rise gamma-model_2 < gamma-model_3; only the certified cap sequence
  rises.
- [ ]
  [[research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood/_index|plus1_native_modelhood]]
  -- a +1-native witness at the corrected root size (>= 10748), upgrading
  transport to a second independent proof.
- [ ] M*_3(-1) unchecked against the enrichment axiom (viii); the
  (viii)-enriched level-3 question is open, as at levels 1 and 2.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject revision, paths, verdict) and
  a distinct grader's grade retained under `evidence/verify/`; the reviewer
  harness retained there is a leg, not a report.

**Next:**

1. [[research/g2_divergence/realization/level3_density_barrier_l113/doors/strict_rise_2_to_3/_index|strict_rise_2_to_3]]
   -- a level-3 floor above log2(191/125) or per-schedule lower bounds on rho;
   bears directly on the sup question sup_k gamma*_k = 1.
2. [[research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood/_index|plus1_native_modelhood]]
   -- re-emit at root >= 10748 with the run-grouped deficit lemma; template for
   native both-sign witnesses at higher levels.
3. Check M*_3(-1) against axiom (viii) to settle the enriched
   level-3 question.

## Research

Approaches and exploratory work concerning L113 are collected in
[[research/g2_divergence/realization/level3_density_barrier_l113/_index|its research collection]].
