---
name: theory/wall/chains/L213_last_letter_shift
desc: |
  L213 (last-letter shift): at q = 3 on INTO-1 odd chains, the map
  Phi (last letter += 3^{r-1}, sign flip) is a rho-preserving
  realization injection (r, E, c) -> (r, E + 3^{r-1}, -c); image =
  unblocked chains; blocked complement has rho >= 2^E. Direction A
  of the mu-shift conjecture C2'b is an EQUALITY THEOREM:
  mu_-(r, E + 3^{r-1}) = mu_+(r, E) on realized +1 classes. C2'b
  in full iff no blocked +1 undercut on high classes. Proved; map:
  charter C.
tags: []
sources: []
id: L213
statement: |
  Conventions as in L212: charter family at q = 3, sign
  c in {+1, -1}, odd v maps to (3v + c)/2^e with e = v2(3v + c)
  (full extraction), INTO-1 odd chains, ORBIT words, margin
  identity 2^E - 3^r v_0 = c rho; S_c(r, E) = the realized rho-set
  of the (r, E, c) class, mu_c(r, E) = min S_c(r, E) where
  nonempty; bar_3(r) = 3^r - 2^r; delta_3(r) = 3^{r-1}. The
  mu-shift conjecture C2'b asserts
  mu_c(r, E) = mu_{-c}(r, E + delta_3(r)) on all realized classes.
  Then: LEMMA L (level transfer and canonicity): (i) for r >= 1,
  {x >= 1 : 2^x == -1 mod 3^r} is the arithmetic progression
  x == 3^{r-1} (mod 2 * 3^{r-1}), with minimal element
  delta_3(r) = 3^{r-1}; (ii) 2^{delta_3(r)} == -1 (mod 3^s) for
  EVERY 1 <= s <= r; consequently delta_3(r) is the minimal
  positive shift for which an E-shift-with-sign-flip can preserve
  the completion congruence rho == c 2^E (mod 3^r) classwise.
  THEOREM S (shift isomorphism): fix r >= 1, E >= r, c, and define
  Phi on words by (e_0, ..., e_{r-1}) ->
  (e_0, ..., e_{r-2}, e_{r-1} + delta_3(r)) with sign flip
  c -> -c. Then (1) Phi maps realized (r, E, c) chains to realized
  (r, E + delta_3(r), -c) chains, injectively and preserving rho
  (rho never reads the last letter); (2) the image is exactly the
  chains of the target class with last letter >= delta_3(r) + 1
  (the UNBLOCKED chains), on which Phi^{-1} (last letter -=
  delta_3(r), sign flip) is realization- and rho-preserving too;
  (3) every BLOCKED chain of (r, E + delta_3(r), -c) (last letter
  <= delta_3(r)) has rho >= 2^E; for r = 1 no blocked chains
  exist. Consequently S_c(r, E) is a subset of
  S_{-c}(r, E + delta_3(r)), and below 2^E the two rho-sets
  coincide exactly. THEOREM S+ (Direction A of C2'b, an equality
  theorem): for every realized (r, E, +1) class,
  (r, E + delta_3(r), -1) is realized and
  mu_-(r, E + delta_3(r)) = mu_+(r, E). COROLLARY B (the exact
  residue of C2'b): for every realized (r, E, -1) class,
  mu_+(r, E + delta_3(r)) <= mu_-(r, E), with strict inequality --
  a C2'b counterexample -- iff some blocked chain of
  (r, E + delta_3(r), +1) has rho* < mu_-(r, E); this requires
  mu_-(r, E) > 2^E (call such classes HIGH). Hence C2'b holds in
  full iff no +1-realized blocked undercut exists on any high
  (r, E, -1) class. Any undercut candidate is congruence-pinned:
  rho* == mu_-(r, E) (mod 3^r), so candidates live on the lattice
  mu_-(r, E) - t 3^r (t >= 1) intersected with [2^E, mu_-(r, E));
  where mu_-(r, E) - 2^E < 3^r, the candidate set is empty and
  Direction B closes outright. High classes exist: within the caps
  r <= 4, E <= 20 there are exactly 9 -- (2,2), (3,3), (3,5),
  (3,7), (4,4), (4,6), (4,8), (4,9), (4,10) -- necessarily all at
  c = -1, since the +1 positivity cap rho <= 2^E - 3^r forces
  mu_+(r, E) < 2^E on every realized +1 class. [map: charter C at
  q = 3, INTO-1 odd domain, full extraction, ORBIT words]
status: proved
tier: 0
lean: Collatz.L213.claim
depends_on: [L212]
created: 2026-07-23T20:20:00Z
updated: 2026-10-07T19:52:53Z
---

# theory/wall/chains/L213_last_letter_shift

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L213_last_letter_shift/_proof|_proof]]: Proof of L213 (last-letter shift): Lemma L by 2 being a
primitive root mod 3^r; Theorem S by transferring every suffix
congruence of the L212 tower simultaneously under the exponent
shift delta_3(r); Theorem S+ by the isomorphism on the unblocked
part plus the positivity bound rho <= 2^E - 3^r on the +1 side;
Corollary B by combining S.3 with the completion congruences.

[[theory/wall/chains/L213_last_letter_shift/evidence/_index|evidence/]]: Machine evidence for L213: Lemma L verified to r <= 6, the shift
isomorphism chain-by-chain on all 422 in-cap chains (every tower
level transferring; 89 unblocked / 333 blocked split), Direction
A equality on all in-range and extended-cap pairs, the r = 1
case, and the blocked-undercut hunt (555 blocked +1 chains at
the 9 high classes, 0 undercuts).

***

**Significance.** The glue theorem of the kill chain: it explains exactly how
the two signs' realized rho-sets relate, and thereby splits the mu-shift
conjecture C2'b (an L186-lineage object; the completion congruence C2'a that
forces the two signs' rho-sets apart at fixed (r, E) is tower level 0 of
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]]) into a proved half and
an exactly-located open half. The mechanism is the one degree of freedom
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] Theorem D identifies:
rho never reads a chain's last letter, so re-tuning the last letter is the
unique rho-preserving move, and Lemma L shows the minimal re-tuning that flips
every tower level's sign simultaneously is delta_3(r) = 3^{r-1}. The resulting
shift map Phi is an isomorphism onto the unblocked part of the partner class,
and its one-sided failure -- blocked chains, whose last letter is too short to
shift down -- is confined to rho >= 2^E. Direction A of C2'b (+1-source
pairings) follows as an equality theorem with no enumeration anywhere; Direction
B (-1-source pairings) is reduced to a finite-data arithmetic question per
class: does a blocked +1 chain undercut mu_- on a HIGH class? That question is
the terrain of [[theory/wall/chains/L214_vr1_kill/_index|L214]] (where its per-residue
refinement is settled negatively) and
[[theory/wall/chains/L216_direction_b_confinement/_index|L216]] (where the class-min
form is confined and largely closed).

**Conventions.** As in [[theory/wall/chains/L212_chain_structure_theorem/_index|L212]],
and part of the claim: charter family at q = 3 (the shared `tools` package fixes
the c = +1 member as the Syracuse map), INTO-1 odd chains, full extraction,
ORBIT words. "Blocked" always means last letter \<= delta_3(r) at the SHIFTED
class (r, E + delta_3(r), -c); the term is relative to the pairing, not
intrinsic to a chain.

**Scope.** Lemma L is where q = 3 genuinely enters the kill chain: it uses 2
being a primitive root mod 3^r. The seed caution "last-letter AP retuning is NOT
it: rho never reads the last letter, but flipping c re-letters the whole chain"
resolves precisely here -- flipping c re-letters NOTHING at any tower level,
because the same exponent shift delta_3(r) flips every level's congruence
simultaneously (Lemma L(ii)); last-letter retuning IS the correspondence, valid
exactly on the unblocked part. Fences: the machine evidence verifies the shift
chain-by-chain at r \<= 4, E \<= 20 (89 unblocked, 333 blocked; 29 +1-source and
31 -1-source in-range pairs, all equal) and by the proved tower predicate over
extended caps r = 2: E \<= 40, r = 3: E \<= 40, r = 4: E \<= 45 (319310 words,
7187 realized; 71 +1-source pairs equal, 74 -1-source pairs equal; 555 blocked
+1 chains examined at high-class partners, 0 undercuts). r = 5 (delta = 81) is
checked NOWHERE here -- source classes would need E-caps past 86; Direction B
remains enumeration-open at r >= 5 and beyond the stated caps within this page's
own evidence. Direction A needs no enumeration anywhere -- it is Theorem S+. The
theorems are uncapped; the caps fence only the enumeration.

**Area frame.** [[theory/wall/_index|The wall chapter frames the last-letter shift as
the wr2 family's glue theorem: the rho-preserving correspondence that grades
C2'b into a proved Direction A and an exactly-located open Direction B\]\].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its author (tier
0): the kernel triple below passes the axiom audit, and no independent
whole-statement fidelity audit of its seventeen named parts is retained, so the
kernel proof does not lift the card above author-recorded. The claim carries the
full kernel triple: `Collatz.L213.claim` proves `Collatz.L213.statement`
(`lean/Collatz/Wall/L213_LastLetterShift/`, Statement/Proof/Fidelity beside the
retained shift engine `Shift.lean` and the census leaf `Census.lean`), rendering
the whole statement in seventeen named parts -- Lemma L(i) as the card's set
identity with its `IsLeast` minimal element, Lemma L(ii), the canonicity
consequence, Theorem S.1-S.3 with the rho-set consequence, Theorem S+, and all
eight Corollary B clauses including the census and the +1 positivity cap.
Rendering choices, licensed by the statement's own text: completion congruences
are carried subtraction-free (`3^r | 2^x + 1` for `2^x == -1`); canonicity's
"can preserve the completion congruence classwise" is quantified as the
congruence implication at every (E, rho, c) -- the proof page's own reduction;
Phi's injectivity is word-level injectivity of the last-letter bump plus
value-track uniqueness over a fixed word (chains are their words, via the L212
tower); the blocked floor keeps its chain hypotheses fidelity-style though the
bound is word arithmetic; the lattice pinning is subtraction-free (`rho + t 3^r
= mu_-`, `t >= 1`); the census is a kernel-decided walk sweep (`decide +kernel`
over all 6195 in-cap words through the L224 reflection layer) at the statement's
own caps; C2'b itself is defined, never asserted. On every +1-source pairing the
sign-variance of per-class minima is an exact E-relabeling: the "pure
relabeling" reading of C2'b holds unconditionally in Direction A. Combined with
the completion congruence (forced disjointness at fixed (r, E)), the value-free
sign-variance picture at q = 3 is: forced apart pointwise, glued back by the
canonical shift, in one direction as a theorem. Direction B is open as posed
here and is taken up by
[[theory/wall/chains/L216_direction_b_confinement/_index|L216]]; a certified
blocked undercut anywhere would be residual value-free sign content of the
highest grade. Machine evidence green in quick and full modes (the extended
sweep and undercut hunt run in full mode; quick covers the primary caps). This
card also describes a fresh-context refutation review that re-derived Lemma L
for r \<= 8 by direct order computation with the downward transfer s \<= r and
congruence minimality, ran its own canonicity sweep showing delta = 3^{r-1} is
the UNIQUE shift in [1, 3^{r-1} + 3] carrying the full rho-set S-property at r =
2, 3, exhausted S.1/S.2/S.3/S+/Corollary B at r \<= 4, E \<= 20 with partner
classes out to E' = 47 through an independent forward-replay realization
predicate (never the L212 tower), reproduced the page's inventory exactly -- 422
chains, 89 unblocked/333 blocked, 29 + 31 in-range pairs, the exact 9 high
classes, 555 blocked chains with 0 undercuts by both enumeration and an original
lattice-peel candidate route -- re-ran the evidence green, and caught both
planted mutants (a delta_3 := 3^r substitution and a Phi shift of delta + 2).
The review also confirmed the census is robust to E \<= 24 and that r = 5 high
classes -- among them (5,5), (5,7), (5,9), (5,10) -- exist just outside the
enumerated scope, consistent with the stated fence. No record of that review
(paths, date, scope, verdict, grade) is retained under `evidence/verify/`, so it
confers no tier. This page carries no doors: its open residue is Direction B itself, taken
up by [[theory/wall/chains/L216_direction_b_confinement/_index|L216]] and closed
through r \<= 6 by [[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]], whose
r7 frontier door is the live continuation.

## Roadmap

- [x] Proved ([_proof.md](_proof.md)); Direction A of C2'b is an equality
  theorem with no enumeration anywhere; machine evidence green in both modes.
- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report of an
  independent fresh-context refutation review naming its subject paths,
  examination date and verdict, graded by a separate grader. The review described in Standing has
  none.
- [x] Full kernel triple: `Collatz.L213.claim` packages the statement in
  seventeen named parts (Lemma L with canonicity, Theorem S, Theorem S+,
  Corollary B with lattice pinning and the nine-class census) and passes the
  axiom audit; the shift engine `towerOK_lastMod_iff` (with `directionA` and
  `last_letter_parity`) stays load-bearing beside the triple.
- [ ] Tier 2 needs, beside the kernel proof `Collatz.L213.claim`, a retained
  record under `evidence/verify/` of an independent whole-statement fidelity
  audit (subject paths, date, verdict) graded by a separate grader.
- [ ] Direction B as posed here -- taken up by
  [[theory/wall/chains/L216_direction_b_confinement/_index|L216]], closed through r \<=
  6 by [[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]]; the live continuation is
  [[research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier/_index|L224's r7 frontier
  door]] (this page carries no doors).

**Next:**

1. Push Direction B where it lives: the r7 frontier door on L224; a certified
   blocked undercut anywhere would be residual value-free sign content of the
   highest grade.
