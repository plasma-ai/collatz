---
name: theory/g0_cycles/L337_necklace_gcd_package
desc: |
  L337 ((2,3)-continuant necklace-gcd package): the cycle
  denominator D obeys the same bilinear concatenation law as the
  Bohm-Sontacchi numerator rho, and both iterate a three-term
  (2,3)-deformed continuant recursion along the standard-word ladder
  of log2 3; ladder Wronskian closed form
  rho_j D_{j-1} - rho_{j-1} D_j = (-1)^j 2^{p_j+p_{j-1}-2}; residue
  closed form N5 and self-similar renormalization N5-general;
  cross-level divisor law instances. Proved; map: exact
  (3x+1)/2^e steps.
tags: []
sources: []
id: L337
statement: |
  Words, rho(w), and D(w) = 2^{E(w)} - 3^{|w|} as on L375 (letters =
  2-adic exponents of the exact dynamics x -> (3x+1)/2^e). On the
  standard-word ladder of log2 3 = [1; 1, 1, 2, 2, 3, 1, 5, ...] —
  s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2}, so |s_j| = q_j
  and E(s_j) = p_j at the convergents p_j/q_j, with rho_j = rho(s_j),
  D_j = D(s_j), and q_43 the corner cell integer:
  (N1, mediant covariance) D(uv) = 3^{|v|} D(u) + 2^{E_u} D(v) for
  all words — the identical bilinear concatenation law as rho(uv) =
  3^{|v|} rho(u) + 2^{E_u} rho(v) — and hence both satisfy the same
  three-term (2,3)-deformed continuant recursion G_j = c_j G_{j-1} +
  d_j G_{j-2} with c_j = sum_{t<a_j} 3^{(a_j-1-t) q_{j-1} + q_{j-2}}
  2^{t p_{j-1}}, d_j = 2^{a_j p_{j-1}}.
  (N2, ladder Wronskian closed form) rho_j D_{j-1} - rho_{j-1} D_j =
  (-1)^j 2^{p_j + p_{j-1} - 2} for every j >= 1 — convention-bound to
  the standard words: lower Christoffel words at the same slopes give
  a different (still 2-3-smooth, by L375's tree rigidity) Wronskian.
  (N5, residue closed form) consecutive ladder determinants are
  exactly coprime and rho_j == (-1)^j 2^{p_j + p_{j-1} - 2} ·
  D_{j-1}^{-1} (mod D_j).
  (N5-general, self-similar renormalization) for 1 <= i < j, s_i is a
  prefix of s_j with tail t_{i,j} obeying t_{i,j} = t_{i,j-1}
  s_{j-1}^{a_j - 1} s_{j-2}, and rho_j == 3^{q_j - q_i} rho_i +
  3^{q_i} rho(t_{i,j}) (mod D_i) — rho at any deeper level, reduced
  at a shallow conductor, is exactly linear in rho_i with a pure
  3-power coefficient.
  (N6, cross-level divisor law — general form proved on L375,
  appendix) gcd(D_i, D_j) | gcd(2^d - 1, 3^d - 1) at the slope
  determinant d = |p_i q_j - p_j q_i|; consecutive levels exactly
  coprime; first nontrivial ladder instance gcd(D_4, D_11) = 23.
  The coprimality law C1 itself — gcd(rho, D) = 1 at every rotation
  of every Christoffel word, so every balanced necklace's reduced
  conductor is maximal — is L375 (i), cited, not restated. [map:
  exact (3x+1)/2^e steps]
status: proved
tier: 0
lean: Collatz.L337.claim
depends_on: [L375]
created: 2026-07-24T12:40:00Z
updated: 2026-11-10T20:25:33Z
---

# theory/g0_cycles/L337_necklace_gcd_package

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L337_necklace_gcd_package/_proof|_proof]]: Proofs of L337: the shared bilinear concatenation law of rho and D
and the three-term (2,3)-deformed continuant recursion (N1), the
ladder Wronskian closed form (N2), the residue closed form N5 and
the self-similar renormalization N5-general with the tail
recursion, and the ladder reading of the cross-level divisor law
N6, whose general form is proved on L375.

[[theory/g0_cycles/L337_necklace_gcd_package/evidence/_index|evidence/]]: Machine evidence for L337, exact integers throughout: the
standard-word ladder from an exact log2 3 enclosure (level 43 =
the corner integer), the bilinear laws and continuant recursion
against direct word evaluation, the N2 closed form exactly to
j = 13 and mod primes to the corner level, the convention rider,
N5 and N5-general at all 78 pairs, N6 instances with the
gcd(D_4, D_11) = 23 and 929-sharpness legs, and
exhaustive-rotation conductor maximality at small levels.

***

**Significance.** The cycle equation at a cell is x·Delta = rho(w) —
one integer object read at two primes' worth of places. This package
is the structure theory of the pair (rho, D) along the ladder that
matters for G0: the corner cells are the convergent denominators of
log2 3, and every conductor-sieve instrument reduces rho at divisors
of ladder determinants. N1 says the pair walks the ladder together
(one bilinear law, one continuant recursion — the (2,3)-deformation
of the convergent arithmetic itself); N2 pins their Wronskian to an
explicit power of two, which is what forces coprimality
(the C1 law, [[theory/g0_cycles/L375_c1_kernel/_index|L375]]) and
invertibility of D_{j-1} mod D_j; N5 turns that into a closed form
for rho_j mod its own determinant; N5-general renormalizes rho at
ANY deeper level to a shallow conductor — the residue closed forms
that [[theory/g0_cycles/L367_rc0_statement/_index|RC-0]]'s (U7)
conductor-sieve clause consumes: a sieve at a fixed conductor D_i
sees every deeper ladder level through an explicit affine form in
rho_i, so per-conductor kill patterns transport down the ladder
instead of being recomputed per level. N6 bounds how conductors at
different levels can share primes — the apparition-lottery
bookkeeping behind "per-prime supply does not migrate" — with
consecutive-level coprimality (the case a sieve actually uses)
exact.

**Division of content with L375.** The coprimality law C1, rotation
transport, the loophole classification, and the general cross-level
divisor law are canonical on
[[theory/g0_cycles/L375_c1_kernel/_index|L375]] (its statement (i)-(iii)
kernel-checked; the divisor law is its proof's appendix Lemma 11) and
are cited, never restated. This claim carries what L375 does not state:
the D-side bilinear law and the explicit continuant recursion (N1),
the standard-word ladder closed form (N2) with its binding
convention rider, and the residue closed forms (N5, N5-general),
which are the load-bearing clauses for conductor-sieve consumers.
The shell theorem on the same ladder objects is
[[theory/g0_cycles/L372_area1_shell/_index|L372]].

**The divergence board reads the same forms.** The G2' center gate
consumes this package's shapes at the S-unit conductors
|2^A - 3^K|: the transport form +-3^b (D_{k-1})^{-1}<2> that
[[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|L568's
windowed_minimum_bound door names as its opening move, from the
earlier record at its recorded standing]] is N5's coset shape (a
signed 2-3-smooth unit times the previous determinant's inverse,
read in <2>-coordinates, 2- and 3-powers interchanging mod D_j via
2^{p_j} == 3^{q_j}), and that door cites N5-general's
renormalization beside it as proved arithmetic for the general
transport form; the conductor
step identity e_k = 2^a e_{k-1} + 3^{K_{k-1}} e', exact at the
eight consecutive certified rung pairs of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/ladder_step_closure/_index|L568's
ladder_step_closure lead]], is an N1 instance, with the gcd riders
answered by N5's coprimality and N6. The claim
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]
itself was refuted as stated and re-scoped to its elementary coset
dictionary and conditional reduction; it states no transport law.
The edge is navigation only: no standing transfers in either
direction, and L568's ladder includes semiconvergent rungs beyond
the standard-word levels these closed forms are stated on.

**How to verify.** [_proof.md](_proof.md) derives everything from the
concatenation law in half a page each: the shared bilinear law is a
two-line expansion, the closed form telescopes (X_j = -d_j X_{j-1}
with the exponent matching p_j - p_{j-2} = a_j p_{j-1}), N5 reduces
the closed form, and N5-general peels the standard prefix and
substitutes 2^{p_i} == 3^{q_i} mod D_i. `evidence/main.py`
re-verifies in exact integers: the ladder from an exact log2 3
enclosure (level 43 = the corner integer), the laws on random pairs,
recursion vs direct evaluation, the closed form exactly to j = 13
and mod primes to j = 43, the convention rider, coprimality + N5,
the tail recursion and renormalization at all 78 pairs i < j <= 13,
the N6 instances (gcd(D_4, D_11) = 23; the 929 | D_7 sharpness leg
with a non-Christoffel word realizing the failure), and
exhaustive-rotation conductor maximality at small levels. ~30 s in
either mode.

**Standing.** Recorded by its author (tier 0): proofs self-contained
in [_proof.md](_proof.md) modulo the cited L375 inputs, evidence green
in both modes. The declaration named in the `lean:` field,
`Collatz.L337.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). It is a
partial kernel warrant: it covers the ladder sizes, N1, N2's Wronskian identity
for the standard words, N5, N5-general, and N6's divisor law, consecutive
coprimality and the instance gcd(D_4, D_11) = 23. It leaves out N2's rider, that
lower Christoffel words at the same slopes give a different Wronskian, still
2-3-smooth by L375's tree rigidity, and that (4, 11) is the first nontrivial
ladder instance; those rest on the prose proof, L375 and the evidence. No
`Fidelity.lean` pins are retained, and no independent whole-statement fidelity
audit is retained (no report, grade or decision record naming its subject date,
paths, scope and verdict), so the card stays author-recorded (tier 0), awaiting
an independent adversarial pass.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as an RC-0 dependency bundle converted to a claim: the
structure theory of the pair (rho, D) along the ladder that the
conductor-sieve consumers read]].

## Roadmap

- [x] Proved: N1/N2/N5/N5-general and the ladder reading of N6
  self-contained in _proof.md modulo the cited
  [[theory/g0_cycles/L375_c1_kernel/_index|L375]] inputs.
- [x] Evidence green in both modes, exact integers throughout (the
  closed form exactly to j = 13 and mod primes to the corner level;
  N5-general at all 78 pairs; the N6 sharpness legs).
- [ ] Tier 0, author-recorded: awaiting an independent adversarial
  pass.

**Next:**

1. Independent fresh-context adversarial verification — the residue
   closed forms (N5, N5-general) are the load-bearing clauses for
   [[theory/g0_cycles/L367_rc0_statement/_index|RC-0]]'s (U7) conductor-sieve
   consumption, and
   [[research/g2_divergence/coset_minimum_reduction_l568/doors/windowed_minimum_bound/_index|L568's
   windowed_minimum_bound door names the same general transport form
   as its opening move]], so the tier-1 pass is due before either
   chain leans on them.

## Research

Approaches and exploratory work concerning L337 are collected in
[[research/g0_cycles/necklace_gcd_package_l337/_index|its research collection]].
