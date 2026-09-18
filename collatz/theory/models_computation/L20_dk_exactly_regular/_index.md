---
name: theory/models_computation/L20_dk_exactly_regular
desc: |
  L20 (D_k exactly regular): for every fixed k >= 1 the descent
  set D_k = {n >= 1 : sigma(n) <= k} of the shortcut map T is
  exactly a regular language of LSB-first canonical base-2
  encodings — no finite correction — with an effectively
  constructible complete DFA, exact minimal counts 5, 7, 10, 25,
  38, 75, 118, 352, 645 for even k = 2..18, and every threshold
  M_c in {0, 1}. Pins the cluster's encoding convention. Proved;
  map: shortcut T at (3, +1).
tags: []
sources: []
id: L20
statement: |
  Fix the shortcut map T on Z_{>=1}: T(n) = n/2 for even n,
  (3n + 1)/2 for odd n, and let sigma(n) be its stopping time, the
  least j >= 1 with T^j(n) < n (sigma(1) is undefined: the orbit of
  1 is 1, 2, 1, ... and never drops below 1, so 1 belongs to no
  D_k). Fix k >= 1 and let D_k = {n >= 1 : sigma(n) <= k}. Encode
  each n >= 1 as its LSB-first canonical base-2 word: the word
  b_0 b_1 ... b_{L-1} over {0, 1} with n = sum_i b_i 2^i and last
  letter b_{L-1} = 1. THEOREM: the set of LSB-first canonical
  encodings of the members of D_k is a regular language, EXACTLY —
  the representation is an equality of sets, with no finite
  exceptional set added or discarded — and a complete DFA for it is
  effectively constructible from k. Moreover, writing each residue
  class c mod 2^k as {n : n = c + m 2^k, m >= 0}, membership
  collapses per class to n in D_k iff n's class has a dip level and
  n >= N_c, with effective high-part threshold
  M_c = max(0, ceil((N_c - c)/2^k)); for every even k <= 18 and
  every class c, M_c is 0 or 1. For even k = 2..18 the minimal
  complete-DFA state counts (dead state included) are exactly 5, 7,
  10, 25, 38, 75, 118, 352, 645. Scope: the step data (3, +1) only;
  no assertion for cousin step data, and no assertion about minimal
  sizes at odd k. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T16:30:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/models_computation/L20_dk_exactly_regular

[[theory/models_computation/_index|..]]

[[theory/models_computation/L20_dk_exactly_regular/_proof|_proof]]: Proof of L20 (D_k exactly regular): the prefix affine identity
and Terras bijection, the exact threshold form of one descent
event (d_p never 0; rho_p >= 0 kills the d_p < 0 branch), the
exact finite union over dip prefixes, the per-class collapse to
one threshold N_c, and the trie-plus-shared-comparator complete
DFA with the exact minimal-size table for even k = 2..18.

[[theory/models_computation/L20_dk_exactly_regular/evidence/_index|evidence/]]: Machine evidence for L20: the prefix affine identity and Terras
bijection, the descent threshold identity, DFA-vs-oracle
agreement (exhaustive, a deterministic adversarial per-class
sweep at threshold-straddling members, and every class at deep
high-part members m in {3, 5, 17, 1000} for k = 16 and 18),
exact minimal complete-DFA counts at all nine even k <= 18, the
M_c in {0, 1} census, and two mutation-falsifiability probes.
Exact integer arithmetic; quick ~0.2 s, full ~13 s.

***

**Significance.** The bedrock of the descent-automata layer: the
level-k descent sets are not merely decidable but exactly regular,
with explicit machines and exact state counts. Everything in this
cluster quantifies over languages of base-2 encodings, and this page
is where the encoding convention is pinned once for all of them:
LSB-first, canonical (last letter 1), complete DFAs over {0, 1} with
the dead state counted in minimal sizes. The exact minimal counts
are the state-complexity growth data for the automatic
certificate-family program — minimal sizes grow exponentially but
far below 2^k (about x1.8 per two levels across this range), and
every effective threshold M_c is 0 or 1, so descent thresholds only
bite within one period of the class base, consistent with the
sigma/chi margins of
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]]. Regularity
of sets defined by bounded Collatz iteration data is classical
(Shallit-Wilson); the content here is the effective construction
with exact thresholds, machine verification, and exact minimal
sizes.

**Conventions.** Base-2 encodings are read LSB-first: the DFA
consumes the low-order bit first, so on a canonical input the newest
letter read is the most significant bit so far. The DFA is complete
(total transition function over {0, 1}; a dead state absorbs
non-members), and minimal state counts count the reachable minimal
complete DFA including its dead state — the convention is pinned by
a hand Myhill-Nerode computation at k = 2 giving exactly 5 residual
classes. Non-canonical words (trailing zeros) are rejected by the
acceptance condition, never by trimming the input. The other three
pages of this cluster
([[theory/models_computation/L21_fixed_level_obstruction/_index|L21]],
[[theory/models_computation/L22_sigma_chi_agreement/_index|L22]],
[[theory/models_computation/L69_terras_coding_nonregular/_index|L69]]) read
their class and word data in this same convention.

**Scope.** The statement and proof cover the step data (3, +1) only — the
threshold trichotomy in the proof's step 2 uses rho_p >= 0, which is specific to
b = +1. The general-(m, b) threshold form (rays for b > 0, finite pieces at
negative denominators for b = -1) is a separate claim,
[[theory/models_computation/L129_dk_machine_rederivation/_index|L129]], held outside
this cluster; extensions of the D_k layer to cousin rigs must lean on that
page's scoping, not on this one (see the
[[research/models_computation/dk_exactly_regular_l20/doors/cousin_rig_extension/_index|cousin_rig_extension]]
door). Minimal sizes at odd k are not asserted anywhere on this page. Nothing
here bears on the Collatz conjecture itself: every statement is at fixed finite
level k.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the descent-automata layer this claim grounds: the
regularity-and-definability lane's encoding convention and exact
machines are pinned here]].

**How to verify.** `python3 evidence/main.py` (full: about 13 s)
or `python3 evidence/main.py --quick` (about 0.2 s). The evidence
re-proves the prefix algebra on random and exhaustive ranges, builds
the DFA for each even k (k <= 8 quick, k <= 18 full), checks it
against the direct orbit oracle exhaustively, on a deterministic
adversarial per-class sweep at threshold-straddling members, and (in
full mode) at the deep high-part members m in {3, 5, 17, 1000} of
every class at k = 16 and 18, Moore-minimizes, compares the exact
counts to the table, and runs mutation-falsifiability probes. Exact
integer arithmetic throughout.

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is self-contained
(prefix algebra, threshold form, and exact union re-derived in-page; the
Shallit-Wilson anchor is context, not a dependency). Machine evidence green in
quick and full modes: prefix identity and Terras bijection legs, the descent
threshold identity, DFA-vs-oracle agreement (exhaustive, adversarial per-class
at threshold boundaries, and at deep high-part members of every class at k = 16,
18 — together closing the large-n comparator regime where exhaustion alone stops
at 2^18), exact minimal counts at all nine even k, the M_c in {0, 1} census, and
mutation probes (a bumped class threshold and a flipped comparator acceptance
are both caught). Author-recorded at tier 0. An independent fresh-context review
is described here as having rebuilt the complete DFA with a third comparator
semantics and its own Moore minimization (even-k minimal counts match exactly,
uniqueness making the agreement strong), computed the odd-k minimal table
k = 1..17 — never computed before — whose non-Beatty levels exactly repeat the
k-1 size, corroborating
[[theory/models_computation/L21_fixed_level_obstruction/_index|L21]]'s dip-level law
from the automaton side, verified DFA against a definitional oracle exhaustively
per k, extended the M_c = 1 census to all k <= 18 including odd, and found the
one regime thinner than the retired sampling (deep high-part members at
k = 16/18), closing it with the all-classes deep-m grid that is now a permanent
full-mode leg of this page's evidence. The reviewer's second-route harness (the
DFA rebuild, its minimization, the odd-k table, the exhaustive oracle, the
straddling sweep, the M_c census and the hand k = 2 machine) is retained
runnable under
[[theory/models_computation/L20_dk_exactly_regular/evidence/verify/_index|evidence/verify/]]
as a reviewer leg; no report, grade or verification record of that review is
retained in this repository, so it warrants no tier, and the claim stands as
author-recorded until a record is filed under `evidence/verify/`. A refutation
program against exactness — independent comparator semantics, independent
minimization with a distinguishability certificate, boundary sweeps — is
recorded walled at the
[[research/models_computation/dk_exactly_regular_l20/doors/refute_exact_regularity/_index|refute_exact_regularity]]
door. No Lean declaration exists for this claim in this tree.

## Roadmap

- [x] Proved by the self-contained argument on [_proof.md](_proof.md)
  (prefix algebra, exact threshold form, per-class collapse, and the
  trie-plus-shared-comparator DFA with exact minimal counts).
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the retained reviewer harness under `evidence/verify/` is a
  leg, not a report.
- [x] The described review rebuilt the DFA with a third comparator semantics
  and its own minimization, retained as the reviewer harness under
  `evidence/verify/`, and closed the one thin regime (deep high-part members
  at k = 16, 18), now a permanent full-mode evidence leg — without a retained
  record.
- [x] Machine evidence green in quick and full modes with mutation probes;
  refutation program walled at
  [[research/models_computation/dk_exactly_regular_l20/doors/refute_exact_regularity/_index|refute_exact_regularity]].
- [ ] Growth of the minimal state counts uncharacterized (odd-k minimal sizes
  unasserted, nothing beyond k = 18, no structural account of the ~x1.8 rate):
  [[research/models_computation/dk_exactly_regular_l20/doors/state_complexity_growth/_index|state_complexity_growth]].
- [ ] Cousin step data (m, b) beyond (3, +1) out of scope; extension tracked at
  [[research/models_computation/dk_exactly_regular_l20/doors/cousin_rig_extension/_index|cousin_rig_extension]].
- [ ] No Lean declaration exists for this claim in this tree.

**Next:**
1. File the odd-k minimal-count table as a claim — the verification
   pass already computed k = 1..17 and its non-Beatty levels
   repeat the k-1 size, corroborating L21's dip-level law from the
   automaton side (state_complexity_growth door, extension (i)).
2. Pursue the structural account of the minimal count through L21's
   first-dip census (state_complexity_growth door, extension (iii)).
3. Assemble the cousin-rig D_k page on L129's general-(m, b)
   threshold form, re-arguing the per-class collapse where finite
   pieces enter (cousin_rig_extension door).

## Research

Approaches and exploratory work concerning L20 are collected in
[[research/models_computation/dk_exactly_regular_l20/_index|its research collection]].
