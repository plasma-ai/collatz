---
name: theory/g2_divergence/b1/L10_parity_words_above_floor
desc: |
  L10 (parity words above the floor): under the charter map C, orbit
  parity words avoid 11; the substitution 1 -> 10, 0 -> 0 bridges T-
  and C-words; each finite admissible prefix is realized by one full
  residue class mod 2^t (infinite-word realization fails); the exact
  drift identity with a floor cap and an integer-W distinct-values
  cap; the divergent odd-density window [log2/log6, 1/2], unbounded
  drift; cycle densities pinned within 2^-70 below the edge. Proved;
  map: C.
tags: []
sources: []
id: L10
statement: |
  Fix the charter map C (C(n) = n/2 for even n, 3n + 1 for odd n)
  and the shortcut map T (T(n) = n/2 for even n, (3n + 1)/2 for odd
  n). The parity word of a C-orbit n_0, n_1, ... (n_{j+1} = C(n_j))
  is w = w_0 w_1 ... with w_j = n_j mod 2. Write
  a(k) = #{j < k : w_j = 1}, e(k) = k - a(k), and the drift
  D(k) = a(k) log 3 - e(k) log 2 (exact real logarithms). B, B_div,
  and the verified floor V = 2^68 are those of L9. Then:
  (a) ADMISSIBILITY AND SUBSTITUTION BRIDGE: the parity word of any
  C-orbit on Z_{>=1} contains no factor 11; the C-parity word of n
  is the image of the T-parity word of n under the substitution
  1 -> 10, 0 -> 0; and this substitution is a bijection from
  {0,1}^N onto the no-11 words of {0,1}^N as SYMBOL spaces. No
  realization of infinite words is asserted or true: the C-words
  realized by Z_{>=1} orbits form a PROPER subset of the no-11
  subshift.
  (a') FINITE-PREFIX REALIZATION: for a finite no-11 word w of
  length l with a ones, set t = l - a if w ends in 0 and
  t = l - a + 1 if w ends in 1 (the number of T-steps w spans).
  Then {n in Z_{>=1} : the length-l C-parity prefix of n equals w}
  is exactly one residue class mod 2^t; every admissible finite
  prefix is realized by infinitely many n, with relative density
  2^{-t}.
  (b) DRIFT IDENTITY AND CAPS: for every k >= 0, exactly and in Q,
  n_k = n_0 * 3^{a(k)} * 2^{-e(k)} * prod over {j < k : w_j = 1} of
  (1 + 1/(3 n_j)); hence log n_k = log n_0 + D(k) + E(k) with
  E(k) = sum over {j < k : w_j = 1} of log(1 + 1/(3 n_j)) >= 0,
  strictly positive if a(k) >= 1. CAP 1 (floor cap): if n_j > W at
  every odd step j < k, for any real W > 0, then
  E(k) <= a(k) log(1 + 1/(3W)) <= a(k)/(3W). CAP 2 (distinct-values
  cap): if W is an INTEGER, W in Z_{>=1}, and the odd-step values
  {n_j : j < k, w_j = 1} are pairwise distinct integers > W, then
  E(k) <= sum_{i=1..a(k)} log(1 + 1/(3(W + i)))
  <= (1/3) log(1 + a(k)/W). The integrality of W in Cap 2 is
  load-bearing and part of the statement: for real W the first
  displayed bound is false (witness in-proof).
  (c) DENSITY WINDOW: if n_j > V for all j <= k, with k >= 1 (every
  B-orbit qualifies, for every k >= 1), then a(k)/k >
  [log 2 + (1/k) log(V/n_0)] / [log 6 + 1/(3V)]; hence every
  B-orbit has liminf_k a(k)/k >= log2/(log6 + 1/(3V)). On B_div
  orbits, exactly: liminf_k a(k)/k >= log2/log6,
  limsup_k a(k)/k <= 1/2, and limsup_k D(k) = +infinity.
  (d) CYCLE PINNING: a nontrivial C-cycle (one not containing 1)
  with a odd values, e even values, p = a + e, satisfies a >= 1,
  e >= 1, and exactly 2^e = 3^a * prod over odd cycle values v of
  (1 + 1/(3v)) > 3^a; hence its odd density satisfies
  a/p < log2/log6. If moreover every cycle value exceeds an integer
  W >= 1 (for B-cycles W = V applies by L9(b)), then
  0 < log2/log6 - a/p = (e log2 - a log3)/(p log6)
  <= (a/p)/(3W log6) <= 1/(6W log6) < 2^{-70} at W = 2^68.
  Nontrivial-cycle densities are pinned in
  [log2/log6 - 2^{-70}, log2/log6), while B_div words live at or
  above the edge by (c): the two faces of B straddle the edge
  log2/log6. [map: C; the T bridge is named in (a)/(a'); (a')
  consumes the Terras parity bijection (literature input)]
status: proved
tier: 1
depends_on: [L9]
created: 2026-07-23T20:20:00Z
updated: 2026-10-07T20:26:14Z
---

# theory/g2_divergence/b1/L10_parity_words_above_floor

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L10_parity_words_above_floor/_proof|_proof]]: Proof of L10 (parity words above the floor): admissibility by
one-line parity, the substitution bridge from the L9 orbit
interleaving, finite-prefix realization via the Terras bijection,
the exact drift identity by telescoping, the floor and
distinct-values caps by monotone packing (with the real-W
falsifier for the integer pin), the density window by
rearrangement, unbounded drift by a cube-versus-linear count, and
cycle pinning via the periodic identity and cyclic no-11.

[[theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/_index|evidence/]]: Machine evidence for L10: no-11 admissibility on whole orbits, the
substitution bridge letter-for-letter with the greedy-decode
bijection on full finite symbol spaces, exhaustive finite-prefix
realization through the verified Terras bijection, the exact
drift identity in Q, both caps in product form with the real-W
Cap-2 falsifier, integer certificates for the window and margin
arithmetic, and cycle pinning with the 3n-1 reversal.

***

**Significance.** The symbolic-dynamics interface of the divergence area: every
constraint the corpus knows on a hypothetical divergent orbit's parity word is
either stated here or built directly on what is stated here. The window (c) is
the quantitative heart -- a divergent orbit must run at odd density at least
log2/log6 (~0.38685) forever, while the heuristic-typical density is 1/3
(calibration only, never proof): a persistent atypicality margin of ~0.0535 that
is 3n+1-specific in SIGN (see the cousin calibration below). The pinning (d)
places the other face of B strictly below the same edge, within 2^{-70}: the two
faces of B straddle the Diophantine edge log2/log6, which is what makes the
window a genuine dichotomy tool. The drift identity (b) is the exact engine
behind both, and its excursion-pricing role is what the live density-zero
program leans on -- see the
[[research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|density_zero_via_tree_bounds]]
door on L9, whose re-aimed invariant is stated in this claim's language.

**Statement repairs carried by this filing.** Two clauses are stated in
deliberately hardened form because earlier wordings were wrong or
ambiguous. (1) REALIZATION IS FINITE-PREFIX ONLY: an earlier wording of
(a) ("C-words are exactly the images of arbitrary T-words"), read
against the definition of parity words as orbit words, asserted
infinite-word realization -- and that assertion is FALSE: every infinite
0-1 word is the T-parity word of a unique 2-adic integer, but not of a
positive integer, and the no-11 subshift contains words with no Z_{>=1}
realization at all ((10)^infinity is one; the eventually periodic
expanding words of
[[theory/g2_divergence/b1/L11_divergent_aperiodic_parity/_index|L11]] -- the
claim supplying the non-realization mechanism -- are a systematic
family). The filed (a) is a
symbol-space bijection plus an explicit non-realization warning, and
(a') is the true, finite-prefix realization statement. (2) CAP 2's W IS
PINNED INTEGER: the distinct-values cap packs a(k) distinct integers
> W into the slots W + 1, ..., W + a(k), which is valid exactly when W
is an integer; for real W the displayed bound is false (a single odd
value 17 above W = 33/2 already violates it -- the exact witness is in
[_proof.md](_proof.md) and machine-checked), and a real-W reading of any
downstream transport of Cap 2 is unsound. Both repairs tighten the
statement without weakening any consumer: Cap 1 remains real-W-safe.

**Boundary conditions.** Together with L9 and L11 (aperiodicity), this
claim assembles the full known boundary profile of a hypothetical
divergent orbit's word: it avoids 11 (a); it is realized prefix-by-prefix
by full residue classes (a'); its odd density is trapped in the window
[log2/log6, 1/2] with drift unbounded above (c); it is not eventually
periodic (L11); and its values track its drift to within logarithmic
error -- by (b) with Cap 2 at W = V, along B_div orbits
log n_k = log n_0 + D(k) + O(log(1 + k/(2V))/3), using
a(k) <= ceil(k/2) from (a).

**Pressure remark.** (a') is a warning as much as a tool: candidate
divergent words canNOT be excluded by any argument that inspects only a
bounded number of parities or residues -- every admissible finite prefix
is realized by a full residue class mod 2^t. Any impossibility proof
must consume unbounded-scale information. This is why the corpus treats
bounded-residue attacks on B-words as dead on arrival.

**Cross-area alias.** (a')'s one-class-per-prefix law is an object other
areas hold under their own names:
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 part (A) (tier 0)
states it on T-words as the cylinder normal form -- a circuit pattern's
joint local system is exactly one class mod 2^{n(w)} and nothing more]];
[[theory/wall/wallb/d2_d3/L199_depth_budget_law/_index|L199's window bijection
(tier 1) prices the refined form in bits -- a class mod 2^(k+d) buys
exactly a length-k parity word plus an endpoint class mod 2^d, with at
most one sporadic member per scale past the budget]]; and
[[theory/g2_divergence/L543_depth_mantissa_factorization/_index|L543's clauses
(d)/(e) (tier 0) state it for Syracuse words with an arrival class
mod 2^l -- one realizer class mod 2^{E+l} per word and arrival
class]].

**Cousin calibration.** The machinery is cousin-safe (it asserts
constraints, never emptiness), and the calibration is mandatory reading
for any consumer. On 5n+1, (a) holds verbatim, (b)'s factors become
(1 + 1/(5 n_j)), and the window edge drops to log2/log10 (~0.30103) --
BELOW the typical density 1/3: typical 5n+1 words already satisfy the
divergence window, consistent with heuristically generic divergence
there. On 3n-1, the factors become (1 - 1/(3 v_j)) < 1 and the cycle
identity REVERSES to 2^e < 3^a: cycle densities sit strictly ABOVE
log2/log6 (the cycle through 5 has density 2/5, the cycle {1, 2}
density 1/2 -- both machine-checked). The 3n+1-specific content of this
page is the SIGN of the margin (edge minus typical) and of the pinning
direction; any argument excluding 3n+1 divergence or cycles that does
not consume the +1's positivity through (b)'s factors (or equivalent)
would apply verbatim to 3n-1 and is wrong before checking its steps.
Separately, the finite-k window of (c) applied to cycle orbits sharpens
(d)'s lower pinning edge to log2/(log6 + 1/(3V)); that sharpened window
is its own claim (L82) and is not asserted here.

**How to verify.** [_proof.md](_proof.md) is the complete argument: (a) by
one-line parity, (a') by inverting the substitution and the Terras
bijection, (b) by multiplying per-step identities, the caps by monotone
packing (with the integer-W witness spelled out), (c) by rearranging the
identity under each cap, unbounded drift by a cube-versus-linear count,
and (d) by the identity around one period plus the cyclic no-11 bound.
`evidence/main.py` machine-checks, in exact arithmetic: no-11 on ranges,
the substitution bridge word-by-word, the bijection by greedy decoding
on full finite symbol spaces, (a')'s single-residue-class realization
exhaustively for all admissible prefixes to a length, the drift identity
in Q on whole orbits, both caps in product form, the real-W Cap-2
falsifier, the window and margin arithmetic by integer power
certificates, the cycle identity and pinning on the trivial cycle and on
both 3n-1 cycles (reversal), and the 5n+1 edge comparison.

**Dependency roles.**
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9 supplies the object
this page constrains: the verified floor V = 2^68 entering (c)/(d) and
Cap 2's W = V reading, and the B_div structure (injective visits,
divergence to infinity) the drift identity and window are read along]].

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L10 as the symbolic-dynamics interface of its bad-set lane: the no-11
law, drift identity, and density window every word-level divergence
constraint builds on]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full modes.
The two statement repairs above are repairs of WORDING relative to an
earlier form of the claim; the mathematics proved here is the corrected
form, and nothing in this corpus consumes the refuted readings. Tier 1 on
the retained record
[[theory/g2_divergence/b1/L10_parity_words_above_floor/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]]:
an independent fresh-context refutation-charge review of the whole
statement and proof as of 2026-09-18 (reviewer: fresh-context
session, Claude Fable 5.1) returned **refutation-failed** after seventeen
independent attacks in exact arithmetic -- the one-class realization law
(a') checked exhaustively with the sharpness of its modulus, Cap 2's
integer pin against adversarial packings and the real-W falsifier
family, the drift identity in Q, the finite-k window on 400017 (orbit
segment, floor) pairs, the cyclic no-11 bound and the pinning constant
-- and nine planted controls on the author evidence, with no finding
against any clause. A separately spawned fresh-context grader (Claude
Fable 5.1) graded the report **PASS** and asserted tier 1 conditional on
the one premise, L9, standing at tier at least 1 without a stale mark at
integration: the B-specific sentences of (c) and (d) consume L9(b) and
L9(c), while (a), (a'), (b), the finite-k display of (c) and the
conditional parts of (d) consume no premise. As of 2026-09-18 L9 read
tier 0, so the assertion was not then in effect. L9 stands at tier 1
on its own record, a review of L9 as of the same date
(`wiki/theory/g2_divergence/b1/L9_bad_set_structure/evidence/verify/refutation_review/`),
promoted first at the landing that filed both records, and this
acceptance took effect second, as the grade directs. The condition
governs: the tier lapses if L9 is lowered or marked stale. This card
cites the grade and asserts no tier of its own. The `statement:` field,
[_proof.md](_proof.md) and `evidence/main.py` are the reviewed text,
byte-identical to their text of 2026-09-18 (and still so on 2026-10-03);
this card and the evidence index differ from that text only in the prose,
fields and generated rows that record the filing. On 2026-10-07 two
mechanical corrections were made in [_proof.md](_proof.md), changing no
step: the citation "L9(0)(i)" reads "L9(0)", the grade's citation-label
repair, and Remark 2's integer inequality "111 > 102" reads "105 > 102",
the comparison the Cap 2 witness uses. The grade's other non-blocking
author repairs (a docstring in `evidence/main.py`, an optional domain
restatement in (d)) are unmade and listed in the Roadmap. An earlier fresh-context refutation review,
described on this card before the filing (the finite-k window
instantiated on real orbit segments across three floors, adversarially
tight Cap-2 packings, realization stress past the evidence's word-length
cap; one precision finding -- a prose-only reliance of the properness
step on another claim's expanding-word analysis -- repaired by the
two-line residue-class witness the proof carries inline as of
2026-09-18), left no retained record and confers nothing; the review of
record is the one filed above. The reviewer of record disclosed that
printing the card whole put its body sections in view, among them this
Standing paragraph as it then read, with that earlier description, and
the Roadmap, which the assignment excluded; the grader resolved the
exposure as non-contaminating -- "the exposed text is committed content
of the frozen claim card, not private advocacy; it carries no
mathematical content beyond the statement and proof, no retained verdict
and no grade (it says so itself); the attack areas it names in one
sentence are the obvious ones from the statement; and the report's
attacks (sharpness of t, exact packing ratios, cyclic-versus-linear
enumeration, nine mutants, a 400017-pair window sweep) go far beyond that
sentence. No part of the report could only have come from excluded
material" -- and the record's filing page states the ruling.

## Roadmap

Nothing mathematical is open on this row: the delivered clause set, the two
hardened statement repairs, the cousin calibration, and the recorded review
are folded into the standing prose above. The excursion-pricing successor
work lives on L9's
[[research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|density_zero_via_tree_bounds]]
door, whose re-aimed invariant is stated in this claim's language.

- [x] Tier 1 on a retained record under `evidence/verify/`: the report of an
  independent fresh-context refutation review naming its subject date, paths
  and verdict, graded PASS by a separate grader, filed as
  `evidence/verify/refutation_review/`, with the grade's condition
  on L9's standing met by L9's own record, promoted first.
- [x] The grade's citation-label repair: [_proof.md](_proof.md) writes
  "L9(0)" for "L9(0)(i)", since L9's clause (0) has no sub-item (i);
  Standing records the change.
- [ ] Non-blocking repairs the grade names, none needed for the tier: soften
  `evidence/main.py`'s docstring item 3 to what leg 3 computes (four
  members of the located class and one excluded neighbor, not "nothing
  else"); optionally restate "on Z_{>=1}" inside clause (d), a statement
  edit and so a new frozen statement. Each post-dates the reviewed text,
  and Standing must then say how the text differs from it.
