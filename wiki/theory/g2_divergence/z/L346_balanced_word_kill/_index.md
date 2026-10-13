---
name: theory/g2_divergence/z/L346_balanced_word_kill
desc: |
  L346 (divergence-word rigidity from minus-leaf pricing): J6
  (two-step squeeze) -- no divergent T-orbit has a Sturmian parity
  word, any drift, any phase; BK-2 -- every positive T-orbit with
  1-balanced parity word is bounded, closure equivalent to
  log2 3 < golden ratio; Prop U (early-repetition law, FALSE on
  3n-1); Prop J7 (rotation-word kill below s_3*). First complete
  closure of a word-complexity stratum above periodic on the
  divergence side. Proved.
tags: []
sources: []
id: L346
statement: |
  Conventions: T is the shortcut Collatz map, T(x) = (3x+1)/2 for x
  odd, x/2 for x even (map named in-statement); L3 = log2 3,
  gamma = 1/L3; for irrational alpha in (0,1), st(alpha, rho) is
  the Sturmian (mechanical) word of angle alpha and phase rho, with
  drift s = alpha L3 - 1; a divergent T-orbit is a T-orbit of
  positive integers tending to infinity; the parity word of an
  orbit writes 1 at odd values, 0 at even. THEOREM J6 (TWO-STEP
  SQUEEZE): for every irrational angle alpha in (gamma, 1) (drift
  s > 0) and EVERY phase, no divergent T-orbit has parity word
  st(alpha, rho): step 1 prices the first mismatch early, step 2
  prices the return gap right behind it, giving
  q_{m+1} <= f(s) q_m + K_2 with f(s) = s(1+beta) <= (L3-1) L3 =
  0.92714... < 1 against q_{m+1} > q_m -- contradiction at every
  large scale. THEOREM BK-2 (FULL BALANCED KILL): no divergent
  T-orbit of 3n+1 has a 1-balanced parity word; every positive
  T-orbit with balanced parity word is bounded (assembly of J6
  (s > 0) with the package's J1 (s < 0), J5(c) (s = 0), Prop R
  (ultimately periodic), and the classical Morse-Hedlund/Lothaire
  balanced classification, flagged as a literature import; the
  boundary-phase upper-mechanical convention is repaired by a
  one-line orbit shift past the single boundary hit). The closure
  criterion of this chain is EQUIVALENT to log2 3 < golden ratio
  (margin 0.0331; on 5n+1, log2 5 > phi leaves s in [0.534, 1.322)
  honestly open -- the mechanism is 3-specific). Usable fence:
  divergence words must violate 1-balance infinitely often.
  PROPOSITION U (UNIVERSAL EARLY-REPETITION LAW, balance-free): for
  EVERY positive 3n+1 T-orbit, any supercritical p-periodic stretch
  of length lambda at position n with the A-condition
  lambda >= p + o_u(L3 - 1) + 1 satisfies
  lambda <= o_n(L3 - 1) + o_u L3 + log2(x_0 + 1) + 1 (tight at
  x_0 = 2^k - 1 within L3 + 1 bits); FALSE on 3n-1 (witness 5, word
  (110)^inf -- positive pole): pure signed content. PROPOSITION J7
  (COMPLEXITY-2n KILL): no divergent T-orbit has a rotation-word
  parity word (two-boundary interval coding, c not in Z + alpha Z)
  with drift s in (0, s_3*), where s_3* = 0.2732582625... is the
  root of 2 nu s^2 + (1 + 3 nu) s + nu - 1 = 0, nu = 1 - gamma (the
  exact root; its 5-dp rounding 0.27326 overshoots and is NOT the
  endpoint). Lemma H' (the discrepancy-supply input to J7) holds
  unconditionally: divergent orbits never repeat a value plus Weyl
  equidistribution, no Diophantine hypothesis. [map: T as stated;
  mechanical-word conventions as stated]
status: proved
tier: 0
depends_on: [L260, L261, L328]
created: 2026-07-24T07:05:00Z
updated: 2026-10-07T21:10:22Z
---

# theory/g2_divergence/z/L346_balanced_word_kill

[[theory/g2_divergence/z/_index|..]]

[[theory/g2_divergence/z/L346_balanced_word_kill/_proof|_proof]]: Proof of L346's closing layer: Lemma M (the master inequality),
Theorem J6 (the two-step squeeze -- full-phase Sturmian kill at
every positive drift), the BK-2 assembly over the lemma package
plus the classical balanced classification, Proposition U, and
Proposition J7 with the endpoint-corrected threshold s_3*.

[[theory/g2_divergence/z/L346_balanced_word_kill/evidence/_index|evidence/]]: Machine evidence for L346: the eight frozen legs behind the two
proof pages -- assertion-gated cores (pricing law, jaws, defect,
the two-step squeeze with exact-integer end-to-end cells) and
the J7 threshold/structure leg, plus three transparency probes
backing the package's empirical sections. Orchestrated by
main.py (exit codes + assertion banners).

[[theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|lemma_package]]: The input layer of L346's proof: the minus-leaf pricing law
(Lemma P), small-element repulsion (SER-P), balance and supply
laws (Lemmas B, H), the three jaws (J1 drift, J2 characteristic
phase, J3 large quotients), the pair-gap engine (Lemma GS,
Theorem J5), Prop R, the one-defect extension, and the assembled
BK-1 with its residue table -- every lemma with exact constants
and a machine leg.

***

**Significance.** This claim is the first complete closure of an
infinite word-complexity stratum above periodic on the divergence
side: the periodic kill is
[[theory/g2_divergence/b1/L11_divergent_aperiodic_parity/_index|L11]] (with
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260]] carrying the
schedule-rigidity face), and BK-2 retires the entire zero-entropy,
complexity-(n+1) stratum -- every balanced parity word, every drift,
every phase -- one level up. The engine is minus-leaf pricing: the
unique 2-adic with word u^inf is the pole -A_u/q_u, and on the plus
map the pole positivity line turns word-agreement into an
exponential demand that the drift budget cannot meet; chaining that
pricing twice down the continued-fraction ladder (the two-step
squeeze) kills every scale. The closure criterion log2 3 < phi is
arithmetic in the map, not a word-statistics artifact -- the 5n+1
honesty (log2 5 > phi leaves a genuine residue) and the 3n-1
falseness of Proposition U keep the sign load-bearing exactly where
the wall demands it.

**Structure of the filing.** The proof is two layers, kept as two
pages: [lemma_package.md](lemma_package.md) (the pricing law Lemma
P, small-element repulsion SER-P, supply law Lemma H, pair-gap
Lemma GS, the three jaws J1/J2/J3, Theorem J5, Prop R, and the
package-level assembly BK-1 with its then-open residue) and
[_proof.md](_proof.md) (Lemma M, Theorem J6 closing the residue,
the BK-2 assembly, Proposition U, Proposition J7 with the
endpoint-corrected threshold, and the honesty ledger). Two
classical imports are flagged where used: the
[[../library/morse_hedlund_1940_sturmian_trajectories/_index|Morse-Hedlund]]/[[../library/lothaire_2002_algebraic_combinatorics_words/_index|Lothaire]]
balanced-word classification, and Weyl
equidistribution inside Lemma H' (discharged without any
Diophantine hypothesis). The Morse-Hedlund card records the
conventions under which that import is read here: the 1940 paper's
"Sturmian" means balanced (its Condition C/S, periodic and skew types
included) where this page's "Sturmian" means the paper's irrational
type; the paper's series, trajectories and recurrence function are
two-sided where the words here are one-sided (its beam theorems
6.2-6.4 and the ray-of-a-trajectory reading bridge this); and its
frequency alpha counts b's per cell, the slope here being
alpha/(1 + alpha), so its formulas agree with the page's only after
that change of variable. Proposition J7's rotation-word setting
flags two more -- eventual factor complexity 2n under rational
independence (Alessandri-Berthé) and the
bounded-remainder characterization placing its words outside the
balanced stratum (Kesten) -- Alessandri-Berthé carded and Kesten held
on the symbolic shelf, whose [[../library/alessandri_berthe_1998_three_distance_theorems/_index|Alessandri-Berthé]] and [[../library/kesten_1966_bounded_remainder/theorem_4|Kesten Theorem 4]] pages record these source imports.
Alessandri-Berthé's Theorem 10 (author-copy p. 16) is claims checked on its
card for its statement, definitions and first remark, proof unread: an
irrational rotation's interval coding on p arcs has p(n) = an + b for every
n >= max(n^(1), n^(2)), n^(1) the connectedness index and n^(2) the
smallest index at which the backward boundary-return count k_n reaches its
limit a; when 1, alpha and the boundaries are rationally independent,
n^(2) = 0, b = 0 and a = p -- the 2n cited here, for p = 2, from n^(1) on.
Whether J7's two-boundary coding and its exclusion c not in Z + alpha Z
meet these hypotheses is unresolved on that card, which establishes no
all-length 2n for this page.
Kesten's Theorem 4 (p. 193) is claims checked for its opening-page statement
and definitions only: fixed xi in [0,1], 0 <= a < b <= 1, b-a < 1,
and the count of integers 1 <= k <= M with a <= {k xi} < b.
The [1-c,1) dictionary requires 0 < c < 1; phase and indexing conventions
and the balancedness application are not verified by that statement check.
Kesten's proofs remain unread. Anchor claims are consumed only at their
stated scope: L260 and
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261]] for the sign
and power forms of the pricing
law's special cases,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] for
near-critical pole caps,
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]]-adjacent
value identities are NOT consumed (the package derives its own
supply constant).

**Downstream.** [[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]]'s
plus side (the ZK+ fence at the width-L3 stratum) rests on this
claim's J5(c) at drift 0 and its BK-2 sentence -- the pin it carries
is this row. The
BK-2 fence (divergence words violate 1-balance infinitely often) is
a theorem-level input available to run-capped strata floors and
other div-lane instruments.

**How to verify.** Both proof pages are complete arguments; the
machine legs under `evidence/util/` re-verify every claimed numeric:
`checks_core.py` (pricing-law core, all-ones case, assertion-gated),
`checks_jaws.py` (J1-J3 jaw constants, assertion-gated),
`checks_defect.py` (one-defect extension floors, assertion-gated),
`checks_chain.py` (the squeeze: CH0 threshold algebra, CH1 certified
floors over 5 angles x 5 phases x 8-13 scales, CH2 exact-integer
end-to-end verification on true minimal realizers -- no floats, CH3
adversarial boundary phases; assertion-gated), `checks_j7.py` (J7
threshold algebra and per-stream two-value gap structure; J7C floors
printed transparently, non-monotone by design), plus the
transparency probes `checks_gaps.py`, `checks_edge_pm.py`,
`checks_residue_edge.py` (data prints backing the package's
empirical sections). `evidence/main.py` runs all eight and gates on
exit codes plus the assertion banners.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L346 as the balanced-word kill of its z lane: the 3-specific squeeze
closing the balanced stratum, with J7 reaching rotation words of drift
in (0, s_3*)]].

**Standing.** Proved: the two proof pages carry the complete
arguments with exact constants, the classical imports flagged, and
the wall-compliance analysis on-page (twin statements true but
empty at periodic words; Proposition U exactly false on 3n-1). The
A-condition hypothesis travels with Proposition U in any
restatement; J7's drift endpoint is the exact root s_3*, never its
rounding. Recorded by its author (tier 0); awaiting independent
verification. On 2026-10-07 the proof page's u_1 = beta regime bound
was corrected from 0.32943 to 0.32910, the root of
nu s^2 + s - nu = 0 (s_3* lies below both, so J7 is unaffected), its
J7 setting was corrected to say that c in Z + alpha Z other than alpha
and 1 - alpha is covered by neither J6 nor J7, and its 2n citation now
carries Alessandri-Berthé's threshold; the statement is unchanged. On
2026-10-07 the BK-2 proof gained the step its statement names: a
Sturmian word is a lower or upper mechanical word (Morse-Hedlund
Theorem 5.3, Lothaire Theorem 2.1.13), and an upper word agrees with
the lower word of the same slope and intercept past its single
boundary hit, so the orbit shifted past that hit has a lower
mechanical parity word; the statement is unchanged.

## Roadmap

- [ ] Independent adversarial verification -- owed: the claim is
  tier 0 while [[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]]'s
  plus side already rests on its J5(c) and BK-2 content.
- [ ] J7 covers rotation-word drifts s in (0, s_3*) only; the
  stratum above the exact root s_3* = 0.27325826... is open.

**Next:**

1. Independent fresh-context verification -- the tier promotion is
   the trigger-mandated move, since L362 consumes this row
   load-bearingly.
2. Push Proposition J7's drift threshold upward from s_3* (the root
   of the stated quadratic): the residual rotation-word stratum is
   the claim's own named remainder.
