---
name: theory/wall/chains/L245_direction_b_closure_r5
desc: |
  L245 (Direction-B closure at r <= 5): at q = 3 on INTO-1 odd
  chains, C2'b holds on every realized class with r <= 5, all E,
  both directions, uncapped. Mechanism: one odd candidate lattice
  (spacing 2 3^r), the last-letter reading lemma (period
  2 3^(r-1)), an exact V-table (V_max = 329/2011/8807), a
  sharpened blocked floor, the complete very-high census, and
  closure of all six non-bar classes -- survivors 1675 and 4513
  killed by peel certificates. Proved; map: Syracuse q = 3, both
  signs.
tags: []
sources: []
id: L245
statement: |
  CONVENTIONS (fixed for the whole statement). Work at q = 3 with
  sign c in {+1, -1} under the full-extraction odd map
  x -> (3x + c)/2^{v_2(3x+c)} (c = +1 is the Syracuse map; the
  shared tools package fixes the definitions). An INTO-1 chain of
  length r is a sequence of odd positive values
  v_0 -> v_1 -> ... -> v_r = 1 with v_{j+1} = (3 v_j + c)/2^{e_j},
  e_j >= 1; its ORBIT word is (e_0, ..., e_{r-1}), E = e_0 + ... +
  e_{r-1}, partial sums E_i = e_0 + ... + e_i with E_{-1} = 0, and
  rho = sum_{i=0}^{r-1} 3^{r-1-i} 2^{E_{i-1}}; the margin identity
  is 2^E - 3^r v_0 = c rho. A class is a triple (r, E, c); it is
  realized if some INTO-1 chain has that data; mu_c(r, E) is the
  minimal rho over realized chains of the class. Write delta_3(r)
  = 3^{r-1} and bar_3(r) = 3^r - 2^r. C2'b is the mu-shift
  identity mu_-(r, E + delta_3(r)) = mu_+(r, E) on realized
  classes. Direction A (every realized +1 class transports to its
  -1 partner with equality) is a theorem (L213); C2'b fails iff
  (Direction B) some BLOCKED chain of (r, E + delta_3(r), +1) --
  blocked meaning e_{r-1} <= delta_3(r), the complement of the
  shift injection's image -- has rho* < mu_-(r, E); after L216
  this is open exactly on very-high (mu_- > 2^{E+1}) non-bar
  realized -1 classes at r >= 3 other than (4, 6) and (4, 8),
  which L216 closes by window lattice. A class is very-high if
  mu_-(r, E) > 2^{E+1}, and bar-attaining if mu_-(r, E) =
  bar_3(r). THEN: (Q) ONE ODD LATTICE -- on any realized
  (r, E, -1) class, every realized rho and every blocked-undercut
  candidate rho* is odd and == -2^E (mod 3^r); all lie in one
  residue class mod 2 3^r, so every candidate below mu_-(r, E) is
  mu_-(r, E) - 2 3^r t, t >= 1. (R) LAST-LETTER READING -- for a
  fixed prefix P = (e_0, ..., e_{r-2}) and sign c, realization of
  the word (P, e_last) depends on e_last only through 2^{e_last}
  mod 3^r, hence is invariant under e_last -> e_last + 2 3^{r-1}
  (= ord(2 mod 3^r)); rho(P, e_last) = rho(P) never reads e_last.
  (V) EXACT V-TABLE -- for r >= 2 and m in Z/(2 3^{r-1}), let
  V(r, m) = min{rho(P) : P completes at m}, where P completes at m
  if (P, e_last) is realized at c = -1 for one (hence every)
  e_last >= 1 with e_last == m - E_{r-2}(P) (mod 2 3^{r-1}). Then
  for E == m (mod 2 3^{r-1}): every realized (r, E, -1) chain has
  rho >= V(r, m); and if 2^E > V(r, m) the class IS realized with
  mu_-(r, E) = V(r, m) exactly. The table is finitely computable
  and exact: prefixes with E_{r-2} <= 24 suffice, since any other
  prefix has rho >= 2^{E_{r-2}} > 2^24 > V_max(r) for r <= 5
  (executed values V_max(3) = 329, V_max(4) = 2011, V_max(5) =
  8807, all < 2^14); at r = 3, 4, 5 every residue is witnessed
  (18/18, 54/54, 162/162). Hence mu_-(r, E) = V(r, E mod
  2 3^{r-1}) whenever 2^E > V: the mu table at r <= 5 is
  closed-form eventually periodic, and mu_+(r, E) =
  mu_-(r, E + delta_3(r)) follows by Direction A. (W) SHARPENED
  BLOCKED FLOOR -- every blocked chain of (r, E + delta_3(r), +1)
  has rho* >= 2^{E+1} + 3^r - 3 2^{r-1}. (B) VERY-HIGHNESS IS
  E-BOUNDED AT r IN {3, 4, 5} -- if a realized (r, E, -1) class
  with r in {3, 4, 5} is very-high, then 2^E <= V(r, E mod
  2 3^{r-1}), hence E <= 8 (r = 3), E <= 10 (r = 4), E <= 13
  (r = 5); the census is therefore complete for ALL E, and the
  very-high classes at r <= 5 are exactly: bar-attaining (3, 3),
  (4, 4), (5, 5), and non-bar (4, 6) mu = 179, (4, 8) mu = 635,
  (5, 7) mu = 601, (5, 9) mu = 2161, (5, 10) mu = 2621, (5, 11)
  mu = 4999 (minimal words (3,1,1,1), (5,1,1,1), (3,1,1,1,1),
  (5,1,1,1,1), (2,5,1,1,1), (1,7,1,1,1)). This clause is proved
  for r in {3, 4, 5} only. (X) CLOSURE OF THE SIX -- on each
  non-bar very-high class, the window [floor, mu_-) of (W) meets
  the (Q) lattice in: nothing at (4, 6) (floor 185 > 179 = mu),
  (4, 8), (5, 7), (5, 10); the single candidates 1675 at (5, 9)
  and 4513 at (5, 11) are not word values for any E or sign (the
  greedy 2-adic peel is complete and both peels fail). (A)
  ASSEMBLY -- Direction B holds on every realized (r, E, -1) class
  with r <= 5, all E, no cap; with Direction A, C2'b holds at
  q = 3 on every realized class with r <= 5, in both directions,
  uncapped. FENCES: nothing at r >= 6 is claimed or checked here
  (at r = 6 the analogous procedure is run and closed by L224);
  the (W) floor at r = 5 is proof-only (its partner classes exceed
  every census cap; zero sweep instances) [map: Syracuse q = 3,
  full extraction, both signs]
status: proved
tier: 0
depends_on: [L185, L186, L212, L213, L216]
created: 2026-07-23T20:30:00Z
updated: 2026-10-07T21:33:00Z
---

# theory/wall/chains/L245_direction_b_closure_r5

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L245_direction_b_closure_r5/_proof|_proof]]: Proof of L245: Lemma Q (one odd lattice) from oddness and the
level-0 congruence; Lemma R (last-letter reading) by the backward
walk's 3-adic depth induction; Theorem V (exact V-table) from
Lemma R plus a prefix-cap exactness argument; Theorem W by
parity of the last letter plus all-ones prefix mass; Theorem B
by V-thresholding plus the strip census; Theorem X by exact
window arithmetic and two complete peel certificates; assembly
with the r <= 2, bar, and non-very-high closures.

[[theory/wall/chains/L245_direction_b_closure_r5/evidence/_index|evidence/]]: Machine evidence for L245: the Lemma R invariance grid, the
exact V-tables rebuilt from scratch (V_max = 329/2011/8807, all
residues witnessed), the census cross-check, the sharpened
blocked-floor sweep with its r = 5 proof-only fence, the
complete very-high census, the six window closures with the
peel kills of 1675 and 4513 plus a peel positive control, and
the six witness replays.

***

**Significance.** The closure theorem for Direction B of the mu-shift identity
on the whole range r \<= 5: the last brick that makes C2'b a theorem there, both
directions, with no cap on E. The wall interest is twofold. First, it finishes
the value-reading kill at the class-minimum grade on r \<= 5: by the
chain-structure collapse (L212), every value-reading floor factors through
per-class rho-floors, whose minima are the mu_c(r, E) — so the sign content of
that whole design space on r \<= 5 is exactly this identity, now proved. Second,
the mechanism transforms the residual question: Lemma R makes mu_- eventually
periodic in E with an exactly computable period table, so C2'b at each fixed r
\>= 6 becomes a finite procedure (build the V-table, census the strip, close the
finitely many very-high non-bar classes by floor, spacing, and peel).
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]] runs that procedure at r = 6;
the live frontier beyond is on that claim's doors.

**Conventions.** All chains are INTO-1 (they terminate at the value 1), odd
domain, full extraction, ORBIT letter order (e_0 is applied to v_0; the word
reads in orbit direction, not reversed). The map is the q = 3 block map x -> (3x
\+ c)/2^{v_2(3x+c)} on odd x, sign c in {+1, -1}: c = +1 is the Syracuse map, c
= -1 its 3n - 1 twin; the shared `tools` package fixes both (`syr_step` with
parameters (3, c)). rho is sign-free data: it reads only the word, never c. The
margin identity 2^E - 3^r v_0 = c rho ties (r, E, rho, c) to v_0 exactly, so the
class minima mu_c(r, E) carry all value information. "Blocked" is the complement
of the last-letter shift injection's image: a +1 chain at (r, E + delta_3(r),
+1) with e_{r-1} \<= delta_3(r). C2'a is the level-0 realization congruence rho
== c 2^E (mod 3^r) on realized classes (the mod-3^r face of the margin identity,
held with the exact tower above it); it is cited here as L186 and consumed in
Lemma Q.

**Scope.** Everything is at q = 3; no q-generality is claimed anywhere on this
page. Clauses (Q), (R), (V), (W) are general-r statements (proved for all r >=
2, with (V)'s exactness gate instantiated at r \<= 5 by the executed table
maxima); clause (B) is proved for r in {3, 4, 5} ONLY — the very-high
E-boundedness at general r is not claimed, and nothing here would supply it. At
r = 6 the analogous census face is a theorem of
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]], whose kernel package also
carries the V-table upper bounds at r = 3..6; the general-r gap is exactly what
L224's finite procedure fills one r at a time. The theorems carry no E-cap; the
census sweep cap E \<= 48 in the evidence is a consistency check plus the strip
E \<= 13, never a hypothesis. The (W) floor at r = 5 is proof-only: its partner
classes sit at E + 81, beyond every census cap, so the sweep exhibits zero
instances there — a fence datum, stated as one.

**How to verify.** Re-run [evidence/main.py](evidence/main.py): it rebuilds the
V-tables from scratch, re-derives the census, floor, lattice windows, and peel
certificates in exact integer arithmetic, and replays all six mu-witnesses
forward to 1. Every load-bearing numeral in the statement (329/2011/8807, the
residue counts 18/54/162, the E-bounds 8/10/13, the nine census classes, the
candidate lists, the survivors 1675 and 4513, the six minimal words) is
recomputed, never pinned. The proof is on [_proof.md](_proof.md); the upstream
inputs it consumes
([[theory/wall/chains/L212_chain_structure_theorem/_index|L212's peeling]],
[[theory/wall/chains/L213_last_letter_shift/_index|L213's shift frame]],
[[theory/wall/chains/L216_direction_b_confinement/_index|L216's confinement]],
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185's attainment order
fact]], [[theory/wall/wallk/L186_realized_class_congruence/_index|L186's level-0
congruence]]) are cited in prose there.

**Area frame.** [[theory/wall/_index|The wall chapter frames the r \<= 5 closure as
the wr2 family's class-minimum kill delivered on its range: the value-reading
design space's sign content there is exactly the proved mu-shift identity]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its author, tier
0\. Machine evidence green in quick and full modes. The r >= 6 extension door is
walled — the r = 6 instance is closed by
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]], where the area's live frontier
(r >= 7) now lives. On 2026-10-07 the statement's gloss on L216 was
corrected from "open exactly on very-high non-bar realized -1 classes at
r >= 3" to the same classes "other than (4, 6) and (4, 8), which L216
closes by window lattice", per L216's statement (Theorem D46/D48), and the
proof's opening paragraph the same way; clause (X) closes both classes again
independently. On 2026-10-07 `depends_on` was completed from [] to [L185, L186,
L212, L213, L216]: the proof consumes L185's order of 2 mod 3^r (Lemma R),
L186's level-0 congruence (Lemma Q), L212's peeling (Theorem X), L213's
half-order fact, blocked characterization and Direction A (Lemma Q, Theorem W,
assembly), and L216's oddness and parity lemmas and its D2, Dbar and Dnvh
closures (Lemma Q, Theorem W, assembly), and all five stand proved at tier 0,
as this card does.

## Roadmap

- [x] Proved: C2'b holds at q = 3 on every realized class with r \<= 5, both
  directions, uncapped ([_proof.md](_proof.md)).

- [x] Machine evidence green in quick and full modes; every load-bearing numeral
  in the statement is recomputed, never pinned.

- [x] The
  [[research/wall/chains/direction_b_closure_r5_l245/doors/r6_extension/_index|r6_extension]]
  door is walled by theorem — the r = 6 instance is closed by
  [[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]].

- [ ] Independent fresh-context adversarial verification — recorded at tier 0 by
  its author; due before the closure goes load-bearing.

- [ ] No kernel surface — tier-gated: the corpus law (`docs/anatomy.md`) sends a
  claim to the kernel only after it has earned its tier, and this claim stands
  at tier 0, so no Lean declaration may be minted for it yet. The blocker is the
  verification above, not the mathematics: the general-r clauses and the
  executed exact tables are of the same kind the kernel already carries for the
  r = 6 instance (L224's disclosed fragment, which also carries the V-table
  upper bounds at r = 3..5 and the kills of this claim's survivors 1675 and
  4513).

**Next:**

1. Send the card through an independent adversarial verification pass (the tier
   trigger is objective: any consumer citing the closure fires it).
2. The live frontier — r >= 7, the missing uniform-in-r mechanism — is L224's
   terrain: push it on
   [[research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier/_index|L224's r7_frontier
   door]], not here.

## Research

Approaches and exploratory work concerning L245 are collected in
[[research/wall/chains/direction_b_closure_r5_l245/_index|its research collection]].
