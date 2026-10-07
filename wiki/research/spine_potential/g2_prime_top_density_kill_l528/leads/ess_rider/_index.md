---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/ess_rider
desc: |
  Open conditional lead: coefficient-uniform S-unit finiteness (ESS)
  closes the recursive family qualitatively IF the consumer seam
  resolves anchored (bounded (m,s)); the five-term rank-two expansion
  is exact. Obligations: the seam, injectivity, and the vanishing
  subsum classification -- probed: plus/pure-plant split and twin
  emptiness survive exhaustively; the crude rule "degeneracy implies
  planted" is false with witness; open refinement = monomial-equality
  stratification.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T18:25:00Z
updated: 2026-10-07T20:53:12Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/ess_rider

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/ess_rider/evidence/_index|evidence/]]: Exit-determining leg for the vanishing-subsum classification:
exhaustive four-term box enumeration (plus/pure-plant split, twin
emptiness), five/six-term recombinations, the recursive crude
classification test whose recorded finding is failure with witness,
and mutation controls; main.py propagates (exit 0 = green).

***

**Status: open (conditional).** Tier 0 throughout.

**The rider.** Evertse–Schlickewei–Schmidt finiteness for S-unit equations
is COEFFICIENT-UNIFORM — the bound on nondegenerate solutions depends only
on the term count and the rank, never on the coefficients — the property in
the S-unit world that dodges the moving-target objection. If the consumer
seam resolves anchored (bounded (m, s)), the rider closes the recursive
family qualitatively.

**Exact evidence.** The five-term rank-two S-unit expansion underlying the
rider is exact as audited; the audit also confirms that bounded `m` alone
leaves `s` uncontrolled — the seam cannot start in the generic unbounded
zone, so the anchoring is a genuine obligation, not a formality.

**Standing obligations (explicit).** The seam resolution; the injectivity
lemma; the vanishing-subsum classification (nondegeneracy audit). All three
transfer verbatim to any consumer.

## The vanishing-subsum classification: probed state

The third obligation carries exact bounded evidence
(`evidence/main.py`, exit 0 = green, a few minutes):

- **What survives, exhaustively in the box.** Among 854,558 four-term
  events, all 1,053 proper vanishing subsums are of plus/pure-plant
  type and the twin-type cell is EMPTY (zero twin-degenerate events);
  83 five/six-term recombinations check exact. The plus/pure-plant
  split and twin emptiness are the classification's live content.
- **What is false, with witness.** The crude recursive classification
  "degeneracy implies the target term is planted" FAILS in the box:
  587 of 2,311 degenerate five-term events are unplanted. First
  witness: exponent tuple `(1,2,1,3,4,2,3,-1)` with
  `(D0, D1, s) = (7, 25, 4)`, terms `(-8, 36, 8, -108, 72)`, a mask-5
  cancellation whose `m = 4` slot is provably unplantable. Any
  consumer leaning on the crude rule inherits this counterexample; the
  classification obligation is NOT dischargeable by it.
- **The open refinement, named.** A monomial-equality stratification of
  cancellations — classifying vanishing subsums by which monomial
  equalities force them, rather than by the planted/unplanted
  dichotomy. The probe neither supplies nor refutes it; it is the
  concrete next step on this obligation.

**Death condition.** Dies permanently if the seam resolves to the
unbounded zone.

**Lens.** The +1 enters as the coset generator's carry provenance and the
conductor relation. The twin answer on the classification is exact in the
box: the twin-degenerate cell is empty. Adoption and ranking are the
owning program's.
