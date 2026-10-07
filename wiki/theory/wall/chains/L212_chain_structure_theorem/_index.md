---
name: theory/wall/chains/L212_chain_structure_theorem
desc: |
  L212 (chain-structure theorem): at q = 3 on INTO-1 odd chains, a
  realized chain is uniquely (r, E, rho) per sign, with explicit
  2-adic peeling inverse and v_0 = (2^E - c rho)/3^r; realization
  is an explicit suffix congruence tower; v_0's 2-adic, 3-adic,
  and Archimedean data are explicit in (r, E, rho, c) -- every
  value-reading floor (VR1-VR4) collapses onto per-class
  rho-floors, the mu_c(r, E) terrain. Anchor identity: v_0 == -1
  iff rho == c 3^r mod 2^k. Proved; map: charter C.
tags: []
sources: []
id: L212
statement: |
  Charter family at q = 3, sign c in {+1, -1}: odd v maps to
  (3v + c)/2^e with e = v2(3v + c) (full extraction; e >= 1 on the
  odd domain). Chains are INTO-1: realized forward orbits
  v_0 -> v_1 -> ... -> v_r = 1 with every value odd positive
  (passing through 1 before the end is allowed). Words are written
  in ORBIT order (v_0's letter first); for a word
  V = (e_0, ..., e_{r-1}) with all e_i >= 1: E_i = e_0 + ... + e_i,
  E = E_{r-1}, E_{-1} = 0, and
  rho(V) = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}}; the margin
  identity on realized chains is 2^E - 3^r v_0 = c rho. Then:
  (D) DETERMINATION: for fixed c and r >= 1 the map
  (realized chain) -> (r, E, rho) is INJECTIVE, with explicit
  2-adic peeling inverse: setting R_1 = rho - 3^{r-1} and
  R_{i+1} = R_i - 3^{r-1-i} 2^{E_{i-1}}, one has
  E_{i-1} = v2(R_i) for i = 1, ..., r-1, then e_0 = E_0,
  e_i = E_i - E_{i-1} (1 <= i <= r-2), e_{r-1} = E - E_{r-2}, and
  v_0 = (2^E - c rho)/3^r. (T) REALIZATION TOWER: a word V with
  all e_i >= 1 is realized at sign c if and only if for EVERY
  i = 0, ..., r-1: 2^{S_i} == c rho_i (mod 3^{r-i}), where
  S_i = e_i + ... + e_{r-1} and rho_i = rho of the suffix word
  (e_i, ..., e_{r-1}); the realizing chain is then unique, with
  v_i = (2^{S_i} - c rho_i)/3^{r-i}. Level i = 0 is the completion
  congruence rho == c 2^E (mod 3^r). (V) VALUE-RESIDUE COLLAPSE:
  on every realized chain, (1) 2-adic, unconditional: for every
  k >= 1, v_0 == 3^{-r}(2^E - c rho) (mod 2^k); for k <= E, and
  only there, this simplifies to v_0 == -c 3^{-r} rho (mod 2^k);
  (2) 3-adic: for every j >= 1,
  v_0 mod 3^j = ((2^E - c rho) mod 3^{r+j}) / 3^r; (3) Archimedean:
  v_0 = (2^E - c rho)/3^r exactly. COROLLARY VR (the collapse):
  with bar_3(r) = 3^r - 2^r, every value-reading floor of the four
  classes -- VR1: rho >= bar_3(r) + g(v_0 mod 2^k); VR2:
  rho >= bar_3(r) + g(v_0 mod 3^j); VR3: mixed
  g(r, E, v_0 mod m) with m bounded; VR4:
  size-bracket-times-residue -- is EXTENSIONALLY a floor over
  (r, E, rho, c),
  uniformly (one explicit translation formula for all chains): the
  value-reading design space collapses onto per-class rho-floors,
  whose per-class minima are exactly mu_c(r, E) = min S_c(r, E),
  the minimum of the realized rho-set of the (r, E, c) class.
  COROLLARY A (anchor identity): for k <= E, v_0 == -1 (mod 2^k)
  iff rho == c 3^r (mod 2^k); in particular every bar-attaining
  +1 chain (rho = bar_3(r)) satisfies v_0 == -1 (mod 2^k) for all
  k <= r. [map: charter C at q = 3, INTO-1 odd domain, full
  extraction, ORBIT words]
status: proved
tier: 0
lean: Collatz.L212.claim
depends_on: []
created: 2026-07-23T20:10:00Z
updated: 2026-10-07T19:33:29Z
---

# theory/wall/chains/L212_chain_structure_theorem

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L212_chain_structure_theorem/_proof|_proof]]: Proof of L212 (chain-structure theorem): (D) by the strict
2-adic staircase inside rho's word formula (the peel), (T) by
the backward walk from 1 with integrality the only obstruction
(oddness, positivity, and full extraction are automatic), (V)
by reading the margin identity modulo 2^k, modulo 3^{r+j}, and
exactly; the corollaries are direct.

[[theory/wall/chains/L212_chain_structure_theorem/evidence/_index|evidence/]]: Machine evidence for L212: backward-walk soundness of all 422
in-cap chains, the peel determination, the tower-realization set
equality (12390 words; r = 4 strip to E <= 24 in full mode), the
residue collapse at k <= 6 / j <= 2, the anchor identity with all
14 bar-attaining +1 chains anchored, and the class census with
the 55 pinned r <= 3, E <= 14 minima re-derived.

***

**Significance.** The structure theorem of the value-reading-floors kill chain:
it converts the question "can a floor that reads the start value v_0 carry
sign-dependent content?" into pure margin arithmetic. A realized chain has two
coordinate systems -- the value side (v_0, r) and the margin side (r, E, rho, c)
-- and the forward map makes the first determine the second trivially. The
content of this page is the converse: margins know values. (D) recovers the
entire word and v_0 from (r, E, rho) by 2-adic peeling; (T) characterizes which
words are realized by an explicit finite congruence tower; (V) reads off every
2-adic, 3-adic, and Archimedean datum of v_0 as an explicit function of (r, E,
rho, c). Corollary VR then executes the collapse: each of the four value-reading
floor classes VR1-VR4 is extensionally a floor over (r, E, rho, c), so the whole
design space flattens onto per-class rho-floors, whose maxima-of-validity are
the per-class minima mu_c(r, E). Any sign-variant content a value-reading floor
could carry therefore lives in the structure of the realized rho-sets S_c(r, E)
-- the terrain of the shift theorem
[[theory/wall/chains/L213_last_letter_shift/_index|L213]] and the kills
[[theory/wall/chains/L214_vr1_kill/_index|L214]] and
[[theory/wall/chains/L215_vr2_rotation_kill/_index|L215]]. Corollary A identifies the
anchor progressions (v_0 == -1 mod 2^k) with the margin classes rho == c 3^r mod
2^k, the 2-adic pre-test face those kills use.

**Conventions.** The domain, word order, and extraction convention are part of
the claim. The map is the charter family at q = 3 (the c = +1 member on positive
odds is the Syracuse map, as fixed by the shared `tools` package; c = -1 is its
sign twin), always with FULL extraction e = v2(3v + c). Chains are INTO-1 with
every value odd positive; a chain may pass through 1 before its end -- 1-loops
are realized chains (e.g. the (2, 4, +1) class minimum is the double +1 1-loop,
word (2, 2)). Words are in ORBIT order. E is NOT redundant given rho: rho never
reads the last letter, so (r, rho) leaves e_{r-1} free -- exactly the freedom
the shift map of [[theory/wall/chains/L213_last_letter_shift/_index|L213]] uses. The
objects S_c(r, E) and mu_c(r, E) originate with the attainment claim L185 and
the congruence claim L186, cited here as context only: C2'a (the
forced-disjointness congruence, = tower level 0 here) is L186's proved
congruence, and C2'b (the mu-shift identity) is proved at q = 3 for r \<= 6 by
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]] and open at r >= 7;
everything this page uses is re-proved on its own conventions.

**Scope.** Two boundaries are load-bearing. (1) The quantifier fence in (V.1):
the simplified form v_0 == -c 3^{-r} rho (mod 2^k) holds for k \<= E and only
there -- past k = E the unconditional form is the statement. (2) q-generality:
Theorems D, T, V use only e_i >= 1, the oddness of q, and the margin identity --
they hold verbatim for any odd q >= 3 with 3 replaced by q (moduli q^{r-i}, unit
q^r mod 2^k). The SHIFT structure of
[[theory/wall/chains/L213_last_letter_shift/_index|L213]] is where the power-residue
structure of 2 modulo q-powers enters; nothing on this page is q = 3-special
beyond the committed instance. Fence discipline: the machine evidence checks
these theorems on r \<= 4, E \<= 20 (422 chains; 12390-word tower sweep) plus an
r = 4 uniformity strip to E \<= 24; the PROOFS carry the load at all parameters,
and no enumeration claim extends past its stated cap.

**Area frame.** [[theory/wall/_index|The wall chapter frames the chain-structure
theorem as the wr2 family's base brick: the margin collapse every value-reading
kill in the family factors through]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its author (tier
0): the kernel triple below passes the axiom audit, and no independent
whole-statement fidelity audit of its rendering of the 21 conjuncts is retained,
so the kernel proof does not lift the card above author-recorded. The claim
carries the full kernel triple: `Collatz.L212.claim` proves
`Collatz.L212.statement` (`lean/Collatz/Wall/L212_ChainStructureTheorem/`,
Statement/Proof/Fidelity beside the retained Theorem T engine
`realized_iff_tower` and the suffix machinery `suffix_margin`), whose named
parts render the whole statement: the conventions' letter positivity and margin
identity; Theorem D -- injectivity, the peel display (closed form certified
against the R_1 identity, subtraction recursion, and termination), the staircase
E_{i-1} = v2(R_i) as an exact odd factorization R_i = 2^{E_{i-1}} * odd, letter
differencing, and the value formula v_0 = (2^E - c rho)/3^r in exact integer
division (one copy serving (D) and (V.3)); Theorem T -- the characterization in
congruence form bridged to `realized_iff_tower`, the value ladder multiplied
through (3^{r-i} v_i = 2^{S_i} \- c rho_i), uniqueness, and the
level-0/completion identification; Theorem V -- (V.1) in ZMod (2^k) with 3^{-r}
the inverse of the unit 3^r and the simplified form pinned by an iff to exactly
k \<= E (the "and only there" face is universal: past E the two forms differ by
the nonzero unit multiple 3^{-r} 2^E), (V.2) in exact integer emod/ediv;
Corollary VR -- the four classes as floor schemas over arbitrary bound
functions, each collapse an iff through the single translation formula v0Of(c,
r, E, rho) = (2^E - c rho)/3^r (VR4's size-bracket read is carried as an
arbitrary function of the value, a superclass of the card's class, so the
rendered collapse implies the card's), and the mu terrain as the attained
infimum of the realized rho-set with the valid-floor characterization; Corollary
A -- the anchor iff and the bar-attainer anchor with the bar hypothesis carried
subtraction-free (rho + 2^r = 3^r). The remaining rendering disclosures live in
the Statement.lean header notes. Machine evidence green in quick and full modes:
soundness (every enumerated chain forward-replays with the margin identity and
the word-formula rho), determination (peeling reconstructs every word; zero
duplicate rho within any class), the tower-realization set equality (exact, both
signs, 12390 words; the r = 4 strip to E \<= 24 as a uniformity belt), the
residue collapse at k \<= 6, j \<= 2 in both the unconditional and simplified
forms, the anchor identity with all 14 in-cap bar-attaining +1 chains anchored,
and the class census of the r \<= 4, E \<= 20 table (43 classes realized at both
signs, all 43 with mu_+ != mu_-, 27 one-sign-only; 55 realized classes at c =
+1, 58 at c = -1; the r \<= 3, E \<= 14 minima table pinned as 55 literal rows
re-derived by the enumeration; two sharpness probes -- the (V.1) simplified form
fails at every k in (E, E+6\] on witness chains, and bar-attainers anchor at k
\<= r but NOT at k = r + 1). This card also describes a fresh-context refutation
review that re-derived the margin identity, the peel staircase (including the r
= 1 edge), the backward walk, the V.1 fence, and the anchor cap from scratch,
re-ran the evidence green with both planted mutants caught (a peel off-by-one
and a dropped tower level), and pressed four attack legs without refutation:
peel inversion of all 31179 words at r \<= 6, E \<= 18 including
equal-consecutive and all-ones stress with zero (r, E, rho) collisions; a
forward brute realization from every odd v_0 \<= 90000 matching the tower
exactly at both signs, independently of the backward walk; fence probes
confirming V.1 fails at ALL E < k \<= E + 6 and 14 bar-attainers each anchored
at k \<= r and not at k = r + 1 (the cap is sharp); and an original
affine-fraction cross-route re-deriving rho with no sum whose closed-form
realization matches the tower everywhere. The review also proved a redundancy
lemma worth recording: Theorem T's r-level tower is implied by its level 0 alone
(via rho = 3^{r-1} + 2^{e_0} rho', confirmed by exhaustion at r \<= 6, E \<= 18)
-- the statement is true as written, but a minimal kernel statement of T needs
only the completion congruence, and `realized_iff_tower` should be read with
that simplification available. No record of that review (revision, scope,
verdict, grade) is retained under `evidence/verify/`, so it confers no tier.
This page carries no doors: it is a collapse theorem whose open residue -- the
uniform-in-r mechanism past the r \<= 6 closures -- lives on the r7 frontier
door of [[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]].

## Roadmap

- [x] Proved ([_proof.md](_proof.md)); machine evidence green in both modes,
  mutation-catching, with the class census and sharpness probes recorded.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject revision, paths
  and verdict, graded by a separate grader. The review described in Standing has
  none.
- [x] Kernel triple `Collatz.L212.claim` (D, T, V, Corollary VR, Corollary A,
  with the conventions parts) passes the axiom audit, the Theorem T engine
  `realized_iff_tower` retained beside it.
- [ ] Tier 2 needs, beside the kernel proof `Collatz.L212.claim`, a retained
  record under `evidence/verify/` of an independent whole-statement fidelity
  audit (subject revision, paths, verdict) graded by a separate grader.
- [x] The review's redundancy lemma stands recorded: Theorem T's r-level tower
  is implied by its level 0 alone.
- [ ] The uniform-in-r mechanism past the r \<= 6 closures -- held on
  [[research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier/_index|L224's r7 frontier
  door]], not here (this page carries no doors).

**Next:**

1. Read `realized_iff_tower` with the redundancy simplification available: a
   minimal kernel statement of T needs only the completion congruence.
