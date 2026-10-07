---
name: theory/wall/chains/L224_c2b_theorem_r6
desc: |
  L224 (C2'b theorem at r <= 6): the finite Direction-B procedure
  run at r = 6 -- exact V-table over Z/486 (486/486 residues
  witnessed, V_max(6) = 35957, exactness gated by the prefix cap
  20), complete very-high census (bar (6,6) + five non-bar
  classes), all five windows closed (11 lattice candidates, every
  one peel-certified a non-word). Direction B holds on every
  realized (6, E, -1) class, so C2'b holds at q = 3 for all
  r <= 6, both directions, uncapped. Proved; map: Syracuse q = 3,
  both signs.
tags: []
sources: []
id: L224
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
  = 3^{r-1} and bar_3(r) = 3^r - 2^r; at r = 6: delta_3(6) = 243,
  bar_3(6) = 665, and ord(2 mod 3^6) = 2 3^5 = 486. C2'b is the
  mu-shift identity mu_-(r, E + delta_3(r)) = mu_+(r, E) on
  realized classes; Direction A is a theorem (L213), and C2'b
  fails iff (Direction B) some BLOCKED chain of
  (r, E + delta_3(r), +1) -- blocked meaning e_{r-1} <=
  delta_3(r) -- has rho* < mu_-(r, E); after L216 this is open
  exactly on very-high (mu_- > 2^{E+1}) non-bar realized -1
  classes. The general-r frames of L245 -- Lemma Q (undercut
  candidates odd and == -2^E mod 3^r, one lattice of spacing
  2 3^r), Lemma R (realization reads the last letter only through
  2^{e_last} mod 3^r, period 2 3^{r-1}; rho never reads it),
  Theorem V (V-table frame and exactness argument), Theorem W
  (blocked floor rho* >= 2^{E+1} + 3^r - 3 2^{r-1}) -- are
  consumed here at r = 6. THEN, with every executed object below
  recomputable from scratch: (V6) EXACT V-TABLE AT r = 6 -- the
  table V(6, m) over m in Z/486, computed over all prefixes with
  E_4 <= 20, witnesses every residue (486/486) with V_max(6) =
  35957; since any prefix with E_4 > 20 has rho > 2^20 = 1048576 >
  35957, no prefix beyond the cap can improve an entry and the
  table is exact unconditionally. Hence mu_-(6, E) = V(6, E mod
  486) whenever 2^E > V(6, E mod 486), with realization
  guaranteed: the r = 6 column of the mu table is closed-form
  eventually periodic. (B6) COMPLETE VERY-HIGH CENSUS AT r = 6 --
  a very-high realized (6, E, -1) class satisfies 2^E <=
  V(6, E mod 486) <= 35957 (contrapositive of (V6)'s
  realization-with-equality clause; the kernel package carries
  this bound at general r), hence E <= 15, and the very-high
  classes at r = 6 are exactly: bar-attaining (6, 6) with mu_- =
  665 = bar_3(6), and non-bar (6, 8) mu_- = 1931, word
  (3,1,1,1,1,1); (6, 10) mu_- = 6995, word (5,1,1,1,1,1); (6, 11)
  mu_- = 8887, word (2,5,1,1,1,1); (6, 12) mu_- = 17045, word
  (1,7,1,1,1,1); (6, 13) mu_- = 20239, word (2,1,7,1,1,1). The
  list is complete for ALL E; no other E (in particular none of
  E = 9, 14, 15) carries a very-high class. (X6) CLOSURE OF THE
  FIVE -- on each non-bar very-high class, blocked-undercut
  candidates are confined by Lemma Q and Theorem W to the odd
  lattice == -2^E (mod 3^6), spacing 1458, within
  [2^{E+1} + 633, mu_-): at (6, 8) the window [1145, 1931) meets
  the lattice nowhere (the lattice points 473 + 1458 k skip it);
  at (6, 10)/(6, 11)/(6, 12)/(6, 13) the candidates are
  {4079, 5537} / {5971, 7429} / {9755, 11213, 12671, 14129,
  15587} / {17323, 18781}, and every one of the 11 fails the
  complete greedy 2-adic peel -- none is rho of ANY word of
  length 6, for any E, any sign; the exact realization test at
  the (6, E + 243, +1) partner (the cascade branch) is never
  reached. (A6) ASSEMBLY -- Direction B holds on EVERY realized
  (6, E, -1) class, all E, no cap; with r <= 5 (L245) and
  Direction A, the mu-shift identity C2'b holds at q = 3 on every
  realized class with r <= 6, in both directions, uncapped:
  mu_{-c}(r, E + 3^{r-1}) = mu_c(r, E) whenever (r, E, c) is
  realized, r <= 6. FENCES: nothing at r >= 7 is claimed or
  checked here -- C2'b as posed remains open exactly there; the
  Theorem W floor at r = 6 is proof-only (its partner classes sit
  at E + 243, beyond every census cap; zero sweep instances); the
  census strip E <= 30 in the evidence is a consistency check,
  never a hypothesis (the theorems carry no E-cap) [map: Syracuse
  q = 3, full extraction, both signs]
status: proved
tier: 0
depends_on: [L213, L216, L245]
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T21:08:50Z
---

# theory/wall/chains/L224_c2b_theorem_r6

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L224_c2b_theorem_r6/_proof|_proof]]: Proof of L224: the general-r frames of L245 (lattice, last-letter
reading, V-table exactness, blocked floor) instantiated at r = 6;
the exact table over Z/486 with its prefix-cap-20 exactness gate;
the census face by contrapositive of realization-with-equality;
the five window closures by exact arithmetic and 11 peel
certificates; assembly with the bar and non-very-high confinement
theorems, then with L245 and Direction A into C2'b for all r <= 6.

[[theory/wall/chains/L224_c2b_theorem_r6/evidence/_index|evidence/]]: Machine evidence for L224: engine calibration against the L245
objects, the Lemma R invariance grid at r = 6, the exact V-table
over Z/486 (486/486 witnessed, V_max = 35957, the 2^20 exactness
gate), the census cross-check, the complete very-high census,
the five window closures (11 peel-certified candidates plus a
positive control), witness replays, the tail-family and
trailing-one-ladder support checks, and the small-r one-line
C2'b cross-check.

***

**Significance.** The second executed instance of the finite Direction-B
procedure, and with it the closure theorem: C2'b — the mu-shift identity
mu_{-c}(r, E + 3^{r-1}) = mu_c(r, E) on realized classes — is a theorem at q =
3 for the whole range r \<= 6, both directions, no cap on E. By the
chain-structure collapse (L212), every value-reading floor factors through
per-class rho-floors whose minima are the mu_c(r, E), so this extends the
value-reading kill at the class-minimum grade from r \<= 5
([[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]) to r \<= 6. Nothing in
the frame is new here — Lemma Q, Lemma R, Theorem V, Theorem W and the
confinement theorems are all general-r; what is new is exclusively the r = 6
EXECUTED OBJECTS: the exact V-table over Z/486, the complete very-high census,
and the closure of all five windows. Running the same procedure twice (r \<= 5,
then r = 6) is the point: it demonstrates that C2'b at each fixed r is a finite
computation (cheap at r \<= 6), which sharpens the open problem into its exact
residual form — a uniform-in-r mechanism. That frontier (r >= 7) lives on this
claim's doors.

**Conventions.** All chains are INTO-1 (they terminate at the value 1), odd
domain, full extraction, ORBIT letter order (e_0 is applied to v_0). The map is
the q = 3 block map x -> (3x + c)/2^{v_2(3x+c)} on odd x, sign c in {+1, -1}: c
= +1 is the Syracuse map, c = -1 its 3n - 1 twin; the shared `tools` package
fixes both (`syr_step` with parameters (3, c)). rho is sign-free data: it reads
only the word, never c. The margin identity 2^E - 3^r v_0 = c rho ties (r, E,
rho, c) to v_0 exactly. "Blocked" is the complement of the last-letter shift
injection's image: a +1 chain at (r, E + delta_3(r), +1) with e_{r-1} \<=
delta_3(r). C2'a — the level-0 realization congruence rho == c 2^E (mod 3^r) —
is cited as L186 and enters through Lemma Q. The r = 6 constants used
throughout: delta_3(6) = 243, bar_3(6) = 665, lattice spacing 2 3^6 = 1458,
table period ord(2 mod 3^6) = 486, floor constant 3^6 - 3 2^5 = 633.

**Scope.** Everything is at q = 3; no q-generality is claimed. The executed
objects are at r = 6; the assembly combines them with
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] (r \<= 5) and Direction
A (L213) into the r \<= 6 theorem. One scope point deserves care: the very-high
E-boundedness clause of L245 (its Theorem B face) is proved there for r in {3,
4, 5} only, so the r = 6 census face here does NOT import it — it follows from
(V6)'s executed exactness by contrapositive (a class with 2^E > V is realized at
mu_- = V < 2^{E+1}, hence not very-high), and the kernel package carries the
same bound at general r (`veryHigh_bound`). The census strip E \<= 30 in the
evidence is a consistency sweep, never a hypothesis: the theorems carry no
E-cap. The Theorem W floor at r = 6 is proof-only — its partner classes sit at E
\+ 243, beyond every census cap, so no sweep instance exists; the r >= 6 floors
rest on the general-r proof alone (same fence status as r = 5 in L245). Nothing
at r >= 7 is checked anywhere in this claim's evidence.

**How to verify.** Re-run [evidence/main.py](evidence/main.py). It first
CALIBRATES the engine: the r = 3..5 V-tables are rebuilt from scratch and must
reproduce the committed L245 numbers (18/54/162 residues, V_max = 329/2011/8807)
before any r = 6 statement is made. It then rebuilds the r = 6 table at prefix
cap 20 (486/486 residues, V_max(6) = 35957, the 2^20 exactness gate), re-derives
the census, the five windows, and the 11 peel certificates in exact integer
arithmetic, replays all six witnesses (the bar chain and the five non-bar
minima) forward to 1, and cross-checks the one-line C2'b form on every sweepable
small-r instance. Every load-bearing numeral in the statement is recomputed,
never pinned. The proof is on [_proof.md](_proof.md); the upstream inputs
([[theory/wall/chains/L212_chain_structure_theorem/_index|L212's peeling]],
[[theory/wall/chains/L213_last_letter_shift/_index|L213's shift frame]],
[[theory/wall/chains/L216_direction_b_confinement/_index|L216's confinement]],
[[theory/wall/wallk/L186_realized_class_congruence/_index|L186's level-0
congruence]]) are cited in prose there.

**Area frame.** [[theory/wall/_index|The wall chapter frames the r \<= 6 closure as
the wr2 family's executed frontier: C2'b a theorem through r = 6, with the
missing uniform-in-r mechanism named on the open r7 door]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its author, tier
0\. Machine evidence green in quick and full modes. This claim is kernel-bearing
through the plain-namespace theorem `Collatz.veryHigh_bound` in
`lean/Collatz/Wall/L224_C2bTheoremR6/Frames.lean`; the `lean:` cell stays empty
because that fragment is not the claim's own statement/claim/refutation triple
(the corpus law's `lean:` rule), and the kernel scope split is exact: the kernel
package covers (i) the headline C2'b for all r \<= 6, E uncapped, (ii) the
V-table upper bounds mu_-(r, E) \<= V(r, m) at r = 3..6 on all residues, (iii)
the r = 6 census face (the general-r very-high bound `veryHigh_bound`
instantiated at r = 6), and (iv) the 13 kills (the 11 window candidates here and
the two r = 5 survivors 1675 and 4513). NOT in the kernel: the
attainment/exactness half of (V6) — 486/486 residues witnessed, V_max(6) = 35957
attained, the prefix-cap-20 exactness gate — and the peel-method wording; those
rest at prose level on this page and its evidence. A citer who needs r = 6
per-residue EQUALITY mu_-(6, E) = V(6, E mod 486) must therefore cite the prose
leg, not the kernel. The area's live frontier — C2'b at r >= 7 — is this claim's
open door. On 2026-10-07 `depends_on` was completed from [L245] to [L213, L216,
L245]: the proof's assembly consumes L213's Theorem S+ and Corollary B and L216's
Theorems Dbar, Dnvh and D2 verbatim (_proof.md sections 0, 3 and 4), and both
stand proved at tier 0, as this card does; L212 and L186 enter only through
L245's Theorem X and Lemma Q, so their edges belong to L245.

## Roadmap

- [x] Proved ([_proof.md](_proof.md)): C2'b is a theorem at q = 3 for all r \<=
  6, both directions, no cap on E; machine evidence green in both modes with
  every load-bearing numeral recomputed.

- [x] Kernel-bearing (`veryHigh_bound`): the headline C2'b at r \<= 6, the
  V-table upper bounds, the census face, and the 13 kills; NOT in the kernel —
  the attainment/exactness half of (V6) and the peel-method wording, which rest
  at prose level.

- [ ] C2'b at r >= 7 — the area's live frontier —
  [[research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier/_index|r7_frontier]]
  (open; the missing piece is a uniform-in-r mechanism, not any single further
  instance).

- [ ] Tier 0 — author-recorded; independent fresh-context adversarial
  verification is what a tier-1 assertion would need.

- [ ] Full kernel surface — tier-gated: the corpus law (`docs/anatomy.md`) sends
  a claim to the kernel only after it has earned its tier, and this claim stands
  at tier 0. The fragment above (`veryHigh_bound` and its package) is a
  disclosed partial warrant already in the tree; widening it — in particular the
  attainment/exactness half of (V6) — waits on the verification above, not on
  any missing mathematics.

**Next:**

1. Push the r7 frontier door: prove minima-preservation of the trailing-one
   ladder mu_-(r+1, E+1) = 3 mu_-(r, E) + 2^E, or bound the very-high census
   uniformly — either is a step toward the uniform-in-r mechanism; a per-r run
   at r = 7 stays cheap and both outcomes are wins.
2. Once the tier gate clears, kernelize the attainment/exactness half of (V6) so
   citers of the r = 6 per-residue equality need not fall back to the prose leg.
3. Obtain the independent fresh-context verification the tier
   ladder requires; the calibration-first evidence design gives a verifier its
   replay order.

## Research

Approaches and exploratory work concerning L224 are collected in
[[research/wall/chains/c2b_theorem_r6_l224/_index|its research collection]].
