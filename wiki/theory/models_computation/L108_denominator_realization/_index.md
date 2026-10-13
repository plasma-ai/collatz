---
name: theory/models_computation/L108_denominator_realization
desc: |
  L108 (denominator realization): exact characterization of the
  residues mod M realized by the certificate denominator
  d = 2^j - 3^a past the floors (the P2 x P3 admissible set, a
  proper subset of Z/M in general), pure periodicity and infinite
  distinct unbounded realization along every linear (Parikh)
  certificate family, and coverage forcing: covering
  n = -1 mod 2^(K+1) for every K forces unbounded-ones valid words.
  Proved; sign-blind — the sign lives in rho/threshold.
tags: []
sources: []
id: L108
statement: |
  Let T be the shortcut map on Z_{>=1} (T(n) = n/2 for even n,
  (3n + 1)/2 for odd n), with parity words the T-parity prefixes
  (1 = odd step). Write d(j, a) = 2^j - 3^a; a pair (a, j) is VALID
  when 3^a < 2^j (the descent-certificate validity condition: a
  certificate word p is a parity prefix with a_p ones, length
  j = |p|, and denominator d_p = 2^j - 3^{a_p} >= 1); a direction
  (alpha, beta) is COMPATIBLE when 3^alpha < 2^beta. Fix M >= 1,
  write M = 2^s 3^t u with gcd(u, 6) = 1, and set
  P2 = ord(2 mod 3^t u), P3 = ord(3 mod 2^s u) (ord(x mod 1) = 1).
  THEOREM: (i) for j >= s, a >= t the residue d(j, a) mod M depends
  only on (j mod P2, a mod P3), and the periods are exact: for
  j, j' >= s, 2^j = 2^{j'} (mod M) iff j = j' (mod P2), and for
  a, a' >= t, 3^a = 3^{a'} (mod M) iff a = a' (mod P3); (ii) the
  admissible set
  A(M) = {d(j, a) mod M : j >= s, a >= t} is EXACTLY the set of the
  P2 * P3 cell-representative residues (representatives lifted past
  the floors) — a proper subset of Z/M in general (A(8) = {5, 7},
  A(3) = {1, 2}) — and every admissible residue is realized by
  infinitely many valid pairs with pairwise distinct d-values
  tending to infinity; (iii) for every linear family
  Lambda = {x_0 + sum n_i pi_i} in N x N (one component of a
  semilinear Parikh image) with Lambda* = {x in Lambda : a >= t,
  j >= s, x valid} infinite: some period is compatible, the residue
  sequence along any period from a floor-respecting start is purely
  periodic with period dividing L(pi) = lcm(P2 / gcd(beta, P2),
  P3 / gcd(alpha, P3)), and EVERY residue in
  A_Lambda(M) = {d(x) mod M : x in Lambda*} is realized by
  infinitely many points of Lambda* with distinct d-values tending
  to infinity — hence no residue class met at a past-floor point is
  met only finitely often or with bounded denominators (points
  below the floors are carved out; they can meet a class exactly
  once); (iv) for K >= 1 every n = -1 (mod 2^(K+1)) has parity word
  beginning 1^K, so any valid certificate word for it has length
  > K and ones count >= K: a family covering that ladder for every
  K contains valid words of unbounded ones count, and if its Parikh
  image is semilinear some single component has Lambda* infinite
  with unbounded a-coordinate, where (iii) applies. [map:
  descent-certificate families for the shortcut map T (rewriting
  side); the denominator layer is sign-blind — the sign lives in
  rho and the threshold]
status: proved
tier: 0
depends_on: []
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T20:12:28Z
---

# theory/models_computation/L108_denominator_realization

[[theory/models_computation/_index|..]]

[[theory/models_computation/L108_denominator_realization/_proof|_proof]]: Proof of L108 (denominator realization): CRT exponent rigidity
for 2^j - 3^a mod M past the floors, the exact P2 x P3
admissible-set formula with infinite valid realization, the
lattice legs (compatibility forcing, pure periodicity with the
L(pi) divisor, compatible-period pumping to unbounded distinct
denominators), and coverage forcing via 1^K parity prefixes on
n = -1 mod 2^(K+1). Elementary throughout; no logarithms in any
claim-bearing step.

[[theory/models_computation/L108_denominator_realization/evidence/_index|evidence/]]: Machine evidence for L108: admissible-set formula vs brute
enumeration on two windows for every M <= 48, the rigidity grid,
lattice purity/pump/orbit-set legs on four case lattices x six
moduli, both floor-necessity witnesses, coverage-forcing sweeps
to K = 12, and three mutation-falsifiability legs (sign-corrupted
denominator, false period, dropped floor lift). Exact integer
arithmetic; quick ~0.08 s, full ~0.1 s.

***

**Significance.** The denominator layer of the descent-certificate
interface, characterized exactly. Descent certificates for the
shortcut map annotate a covered integer through the quantity
N_p = floor(rho_p / d_p) + 1 whose denominator is
d_p = 2^{|p|} - 3^{a_p} — exactly the d(j, a) governed here. The
theorem says what those denominators can and must do: only the
admissible residues A(M) ever appear past the floors (a proper
subset of Z/M in general), and along every linear certificate
family that stays infinitely valid, every residue class the
denominators meet past the floors is met infinitely often by
distinct, unbounded denominators — for every modulus M at once. Any
representation of the annotation maps keyed on a finite modulus
therefore faces denominators that never stabilize in any class they
touch. Part (iv) closes the pincer from the coverage side: full
coverage must cover the ladder n = -1 (mod 2^(K+1)), and covering
it forces a family component on which the realization orbit is
genuinely infinite. The ladder classes are the same 2-adic classes
that carry the chain families of the polynomial-measure kill (claim
[[theory/models_computation/L90_polynomial_trajectory_impossibility/_index|L90]])
— one mechanism seen by both formalisms. The all-degrees
annotation kill in its formula reading is claim L109, which is
self-contained and does not consume this claim; the keyed-limit
reading (defeat via this claim's (iii-b)/(iii-c) pumping) is open.

**Sign discipline.** The denominator is sign-blind: the 3n-1
shortcut's descent certificates carry the identical
d = 2^j - 3^a, so nothing in this page distinguishes the two maps
— the sign lives in rho_p and hence in the threshold N_p, not in
the denominator. Any argument that consumed ONLY denominator data
to reach a descent conclusion would be unsound under the sign gate
(claim [[theory/models_computation/L42_cousin_kill_rig/_index|L42]]); a
sound consumer must read rho/threshold data on the automata side.

**Scope and honesty.** The claim characterizes the denominator layer only: it
refutes no certificate family, no coverage statement, and no limit structure by
itself. (ii) and (iii) quantify over the past-floor range j >= s, a >= t; the
boundary strip (j < s or a < t) contributes at most finitely many further
residues per M, computable per instance, and no rigidity claim is made there —
the floor hypotheses are load-bearing (a below-floor start can break pure
periodicity, and a class met only at a below-floor point can be met exactly
once; both witnessed in the evidence). (iii-b) gives a period DIVISOR, not the
minimal period. (iii-c) needs Lambda* infinite; for finite Lambda* it is empty —
(iv-c) is what supplies infiniteness in the application. (iv-b) consumes the
certificate-word interface definition (a parity PREFIX of the covered integer's
orbit with the exact validity inequality 3^{a_p} < 2^{|p|}); if a consumer
generalizes the word class, (iv-b) must be re-checked against the generalized
definition — the one interface assumption, kept at the
[[research/models_computation/denominator_realization_l108/doors/generalized_word_classes/_index|generalized_word_classes]]
door. Everything is elementary (orders, CRT, monotone exact comparisons of
integer powers); no logarithms appear in any claim-bearing step.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the descent-certificate interface this claim
characterizes at its denominator layer: what the annotation kills
and coverage arguments in the area may assume about d = 2^j - 3^a]].

**How to verify.** `python3 evidence/main.py` (full: about 0.1 s)
or `python3 evidence/main.py --quick` (about 0.08 s). The evidence
checks the admissible-set formula against brute enumeration on two
windows for every M up to 48, the rigidity grid, the lattice legs
(purity with the L(pi) divisor, compatible-period pump returns,
orbit-set equality on grids), both floor-necessity witnesses, the
coverage-forcing sweeps to K = 12, and three mutation legs (the
sign-corrupted denominator, a false period, a dropped floor lift —
each must be caught). Exact integer arithmetic throughout.

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is standalone
elementary number theory — no claim of this corpus is load-bearing for it, and
the descent-certificate definitions enter as an interface only (the validity
inequality and the parity-prefix word class named in the statement). Machine
evidence green in quick and full modes. Author-recorded at tier 0. An
independent fresh-context verification pass, coding from the statement text
alone, is described here as having recomputed the admissible set A(M) two ways
(cell representatives against a wide
brute enumeration) on 128 moduli including eight beyond the evidence grid's
M <= 48 — anchors A(8) = {5, 7} and A(3) = {1, 2} confirmed, 91/128 moduli
exhibiting a proper subset — verified the strong iff reading (injectivity of the
exponent classes) on all 128, ran 200 random lattice families through
compatibility forcing, probed purity exactly at the lcm on gcd-adversarial cases
where the lcm falls strictly below the product of the period factors, realized
past-floor denominators with strictly growing distinct values, witnessed the
below-floor met-exactly-once carve-out at M = 8, and extended the parity-word
ladder to K = 20 where the evidence stops at 12 — no counterexample at any
leg; no report, grade or verification record of that pass is retained in this
repository, so it warrants no tier, and the claim stands as author-recorded
until a record is filed under `evidence/verify/`. An adversarial
re-verification program — re-implemented denominator
arithmetic, two-directional admissible-set enumeration, below-floor witness
hunts, lattice and coverage batteries — is recorded at the
[[research/models_computation/denominator_realization_l108/doors/refute_the_realization/_index|refute_the_realization]]
door, walled by the finite exactness of every check. No Lean declaration exists
for this claim in this tree. On 2026-10-07 the statement's part (i) was
corrected from "depends exactly on (j mod P2, a mod P3)" to "depends only on (j
mod P2, a mod P3)" with the exact periods stated separately for 2^j and 3^a, as
the proof's part (i) derives them: the cell-to-residue map is not injective in
general (M = 5 has sixteen cells and five residues).

## Roadmap

- [x] Proved by standalone elementary number theory
  ([_proof.md](_proof.md)).
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the verification pass this card describes (coding from the
  statement text alone, no counterexample at any leg) left none.
- [x] Evidence green in quick and full modes, including both
  floor-necessity witnesses and three mutation-falsifiability legs.
- [x] Adversarial re-verification program walled at
  [[research/models_computation/denominator_realization_l108/doors/refute_the_realization/_index|refute_the_realization]]
  by the finite exactness of every check.
- [ ] Boundary strip (j < s or a < t) characterized per instance only — a closed
  form would extend (ii)/(iii) to all valid pairs:
  [[research/models_computation/denominator_realization_l108/doors/boundary_strip_structure/_index|boundary_strip_structure]].
- [ ] Interface watch on (iv-b)'s certificate-word definition — re-derivation
  owed if a consumer generalizes the word class:
  [[research/models_computation/denominator_realization_l108/doors/generalized_word_classes/_index|generalized_word_classes]].

**Next:**

1. Feed (iii-b)/(iii-c) pumping to the keyed-limit reading of the annotation
   kill — the one named open consumption of this claim (door
   [[research/models_computation/all_degrees_annotation_kill_l109/doors/keyed_limit_representations/_index|keyed_limit_representations]]
   on L109).
2. Push
   [[research/models_computation/denominator_realization_l108/doors/boundary_strip_structure/_index|boundary_strip_structure]]:
   a closed-form strip description sharpening (ii)/(iii) into a statement about
   ALL valid pairs.
3. Trigger-driven only:
   [[research/models_computation/denominator_realization_l108/doors/generalized_word_classes/_index|generalized_word_classes]]
   re-checks (iv-b) when a consumer changes the word class; (i)-(iii) survive
   any such change.

## Research

Approaches and exploratory work concerning L108 are collected in
[[research/models_computation/denominator_realization_l108/_index|its research collection]].
