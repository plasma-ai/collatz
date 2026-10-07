---
name: research/g0_cycles/w92_window_l229/leads/zero_bin_census_layers
desc: |-
  Open lead: the automaton and census layers the zero_bin_automaton
  door lacked now exist. L59's group-ring DP is the door's per-prime
  zero-bin machine, L85's coset itinerary a free product-automaton
  factor, L91 the decider discipline for NFA-presented families, L69
  the exact rate at which the full Terras coding relation resists
  regularity -- the benchmark for the door's regularity question. The
  door's first test at p = 17218217 needs only construction over
  existing machinery. Tier-0 lead.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-28T09:00:00Z
updated: 2026-10-07T21:51:47Z
---

# research/g0_cycles/w92_window_l229/leads/zero_bin_census_layers

[[research/g0_cycles/w92_window_l229/leads/_index|..]]

***

**Status: open.**

**Where it points.** The
[[research/g0_cycles/w92_window_l229/doors/zero_bin_automaton/_index|zero_bin_automaton
door -- (M92) as product-automaton emptiness at the corner, dormant
because the automaton and census layers it assumes had not been
built]] -- and through it the
[[research/g0_cycles/w92_window_l229/doors/m92_residue/_index|(M92)/(M92+)
residue target, whose integrality condition lives purely at the wild
primes p >= 5 of Delta]]. The observation: the layers the door was
shelved for missing now exist in the corpus -- in this area's own
counting stratum and in models_computation -- and none of L59,
L85, L91, L69 is cited on the claim's own pages or doors; outside
the leads pen the door and the machines it needs are mutually
unwired. Since the
[[theory/g0_cycles/L229_w92_window/obstruction_map|obstruction map records
the wild primes p >= 5 as the one channel with no known handle --
every other classical analytic channel recorded as spent at the corner, as
author-recorded findings with no proof retained]], wiring
the built census/automaton record to the one reformulation never
pursued is the residual move the map leaves open. The sibling leads
divide the same ground: the
[[research/g0_cycles/w92_window_l229/leads/block_residue_automaton/_index|block_residue_automaton
lead owns the identification of L59(c) as the residue-side half of
the door's product automaton, with L531's Lemma T its two-block
shadow]], and the
[[research/g0_cycles/w92_window_l229/leads/corner_rotation_calculus/_index|corner_rotation_calculus
lead holds the word-side instrument for the door's regularity
question]]; this lead files the rest of the record -- the constraint
factor, the decider discipline, the quantified nonregularity
benchmark on the hinge -- and the concrete form of the door's own
first test.

**What it rests on.** Four recorded results, each read at its own
page's strength:

- [[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_index|L59's
  unipotent transfer-matrix identity computes the FULL residue
  distribution of rho mod p in O(nkp) exact integer additions --
  sign-indifferent, map-free counting infrastructure that makes
  L84/L85's numerics exact and cheap]]: the door needs, per prime
  p | Delta, an automaton whose state tracks the accumulated class
  mod ord_p(2), the partial sum S mod p, and the position mod
  ord_p(3); L59's group-ring dynamic program is exactly that machine
  -- its pinned product scans positions with weights 3^{k-j} 2^t
  whose two exponent coordinates cycle with periods ord_p(3) and
  ord_p(2) while the partial sum rides as a distribution over Z/p --
  so the first test's automaton is a read-out of an existing DP state
  space, not a fresh construction (the block-granularity form of this
  identification is the block_residue_automaton lead's ground).
- [[theory/g0_cycles/L85_two_shift_normal_form/_index|L85's coset itinerary:
  the t-free summand classes in H/<2> are beta(k-j) mod d,
  gap-independent -- every candidate vanishing sum forced through the
  prescribed coset sequence, so any future cancellation argument can
  condition on it for free]]: a deterministic, position-indexed coset
  label is precisely a product-automaton factor; the door's
  intersection acquires it at zero cost. Every word carries the
  itinerary (it is gap-independent), so the factor removes no word:
  it organizes the per-prime state space by coset, and is
  nontrivial only at primes with d = [H : <2>] > 1.
- [[theory/models_computation/L91_certificate_validity_decidable/_index|L91
  decides validity of NFA-presented certificate families in
  polynomial time by exact integer arithmetic, with a verified
  violating witness on failure -- even though the ambient language
  and its complement are both non-regular]]: the decider discipline
  the door's emptiness and twin-gate runs owe -- short-path and
  cycle reduction, exact bigint comparisons, fail-closed witness
  extraction re-verified against the defining inequality.
- [[theory/models_computation/L69_terras_coding_nonregular/_index|L69's wall
  theorem: the Terras coding relation of the shortcut map is not
  synchronized-regular, and the depth-j Nerode resolution of live
  prefixes is exactly ord_{2^j}(3) * 2^j]]: the benchmark for the
  door's sharp unasked question -- is the residual word-class regular
  at block granularity? -- telling the automaton designer which
  couplings of 2-adic class data and value data provably resist
  regularity, and at what geometric rate.

**Available mathematical inputs.** Every automaton and census layer
required for the proposed finite-state construction is a
proved, evidence-green card: the per-prime census machine (L59), a
free position-indexed coset factor that organizes rather than prunes
(L85), with L231 the block-level pin the door already cites, the
discipline for deciding NFA-presented families exactly with
re-verifiable witnesses (L91),
and the exact resolution law for the one coupling known to resist
regularity (L69). The door's concrete first test at p = 17218217 --
Delta's known prime divisor, both facts one-line
modular-exponentiation checks -- therefore asks for finite-state
construction over machinery already filed, not for new theory. What
the test settles is the door's regularity question and the twin gate
at that prime, never a promised kill: the
block_residue_automaton lead's honesty rider records L531's
all-survive branch REALIZED at this very prime, so per-prime
emptiness can fail branch-wise at the one prime the ledger holds.

**Fences.** Three, each load-bearing. First, sign-blindness: L59 and
L85 are sign-indifferent and map-free -- they exclude nothing by
themselves -- so anything built from them is the instrument of a
residue argument, never the kill; the twin duty on the m92_residue
door gates any closing statement, and the door's twin gate (the
product automaton at the 3n-1 twin cells must stay nonempty and
accept exactly the realized twin words) is the executable form of
that fence. Second, L69 quantifies nonregularity for the full Terras
coding relation at step data (3, +1); it does not answer the door's
question, whose subject is the corner's residual word-class, so
block-granularity regularity at the corner is neither implied nor
refuted by it -- which is exactly why the door's question is still a
question. Third, L91 transports as method, not statement: its theorem
is about certificate validity (m-only), and what the door inherits is
the decision discipline. Navigation only: this lead asserts that the
built record composes with the door, never standing -- each
endpoint's grade lives on its own page.

**What would upgrade it.** Run the door's own first test with the
filed tools: build the single-prime zero-bin automaton at
p = 17218217 from L59's DP state space; intersect with
[[theory/g0_cycles/L231_corner_both_signs_duty/_index|L231's both-signs
block duty -- unconditional at the corner cell given pinned CF facts
only]] and L85's coset itinerary on synthetic corner-like cells small
enough to enumerate; run the twin gate; and decide the
block-granularity regularity question at that prime. A route files
when that automaton exists and the twin gate runs green -- the
construction, not this lead, then owns the regularity verdict either
way (the door records that a "no" is itself new structure). The lead
dies if the composition is shown hollow: if the block-granularity
compression of L59's position-indexed DP provably cannot carry the
partial-sum coordinate at the primes of Delta, or if the product
construction is refuted at the twin cells by emptying automata the
realized twin words inhabit.
