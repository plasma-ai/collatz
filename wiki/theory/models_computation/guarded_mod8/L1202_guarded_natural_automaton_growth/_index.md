---
name: theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth
desc: "Guarded natural automaton values have 0/1 internal products."
tags: []
sources: []
id: L1202
statement: |
  Let u,c be nonnegative integer vectors and N0,N1 finite square matrices over
  the nonnegative integers. For n>=1 let w be its binary digits below the
  leading 1, and put V(n)=u^T N_w c. Suppose V(n)=0 for all multiples of 3
  and there is H such that V(T(n))<=V(n) whenever n>=H, 3 does not divide n,
  and n is not congruent to 7 modulo 8. Restrict to indices reachable from u
  and able to reach c. For each strongly connected component S, every entry
  of N_w restricted to S is 0 or 1, for every finite word w. Consequently
  V(n)<=C(floor(log_2 n)+1)^d for some constants C,d and every n>=1.
  [map: shortcut T; arithmetic: ordinary sum-product over nonnegative integers]
status: proved
tier: 0
lean: Collatz.L1202.claim
depends_on: []
created: 2026-10-24T11:22:40Z
updated: 2026-11-10T01:57:08Z
---

# theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/_proof|_proof]]: Rational digit bands, compact nonnegative matrix groups and guarded shrinking chains.

[[theory/models_computation/guarded_mod8/L1202_guarded_natural_automaton_growth/arithmetic|arithmetic]]: Selected integral inverses, 110 chains and a powers-of-three covering argument.

***

The value must be weak on every sufficiently large guarded step in the
statement. [[theory/models_computation/guarded_mod8/L1203_reduced_map_polynomial_growth/_index|The reduced-map counterexample]] shows why this
hypothesis cannot be inferred after arbitrary rule deletions. The conclusion
does not assert a constant bound, a strict rank or termination.

## Standing

Author-recorded, tier 0. The written argument is the warrant for the quantified statement. Finite exact checks test the stated constructions; they are not an independent proof review. The [proof](_proof.md) derives a finite corner group by its
permutation of extreme rays of a finitely generated cone. Its
[arithmetic input](arithmetic.md) uses selected integral guarded inverses
and actual positive 110 chains.

The declaration named in the `lean:` field, `Collatz.L1202.claim`, exists
in the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). Its proof follows the prose
route with three simplifications: it compares one relevant loop of rate
close to G directly with a contracting word in the rational digit bands,
in place of the average-rate limits; it takes the minimal-rank idempotent
from the compact-semigroup idempotent theorem, in place of the power-limit
argument; and its heavy family has one free digit block, in place of the
covering argument modulo powers of 3. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, and the tier stays 0.

## How to verify

Read both mathematical pages. In the pumping argument the repetition
limit precedes the inverse-depth limit. The finite-group separation gives
an error uniform in the length of the heavy family. From the repository root run `uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/evidence/main.py`.  The exact checks
test rational floors, inverse bands and finite rational-window bounds.

## Roadmap

No gap remains in this growth statement at author-recorded standing.
[[theory/models_computation/guarded_mod8/L1205_natural_live_label_small_value_comparison/_index|The natural polynomial comparison]] supplies the additional argument needed to
deduce the specified rule-removal obstruction. A polynomial bound alone does not
contradict a linear number of strict uses.
