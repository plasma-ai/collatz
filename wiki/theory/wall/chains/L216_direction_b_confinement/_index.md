---
name: theory/wall/chains/L216_direction_b_confinement
desc: |
  L216 (Direction-B confinement): at q = 3 on INTO-1 odd chains,
  C2'b Direction B (no blocked +1 undercut of mu_-) is PROVED on
  all r <= 2 classes, all bar-attaining -1 classes, and all
  non-very-high classes (mu_- <= 2^{E+1}) -- each UNCAPPED -- via
  Lemmas O (rho odd), P (last-letter parity = sign), U (mu bound)
  and the parity-sharpened blocked floor rho* >= 2^{E+1}; plus the
  two in-cap very-high non-bar classes (4, 6), (4, 8) by window
  lattice. NOT a resolution of C2'b. Proved; map: charter C.
tags: []
sources: []
id: L216
statement: |
  Conventions as in L212: charter family at q = 3, sign
  c in {+1, -1}, odd v maps to (3v + c)/2^e with e = v2(3v + c)
  (full extraction), INTO-1 odd chains, ORBIT words, margin
  identity 2^E - 3^r v_0 = c rho; bar_3(r) = 3^r - 2^r,
  delta_3(r) = 3^{r-1}. Direction B (L213 Corollary B): does any
  BLOCKED chain of (r, E + delta_3(r), +1) have
  rho* < mu_-(r, E)? "No everywhere" = C2'b in full. Then:
  LEMMA O (oddness): rho is odd on every chain (the i = 0 term of
  rho's word formula is 3^{r-1} 2^0; every other term is even).
  LEMMA P (last-letter parity IS the sign): on every realized
  (r, E, c) chain, e_{r-1} == 0 (mod 2) at c = +1 and
  e_{r-1} == 1 (mod 2) at c = -1. LEMMA U (universal margin
  bound): every (r, E) word has rho <= 2^{E-r} bar_3(r); hence
  mu_c(r, E) <= 2^{E-r} bar_3(r) on every realized class.
  PARITY-SHARPENED BLOCKED FLOOR: every blocked chain of
  (r, E + delta_3(r), +1) has e_{r-1} even and
  e_{r-1} <= delta_3(r) with delta_3(r) odd, so
  e_{r-1} <= delta_3(r) - 1, E_{r-2} >= E + 1, and
  rho* >= 2^{E+1} -- one octave above L213 Theorem S.3; the
  undercut terrain shrinks from HIGH classes (mu_- > 2^E) to
  VERY-HIGH classes (mu_- > 2^{E+1}). THEOREM D2: Direction B
  holds on every realized (r, E, -1) class with r <= 2, uncapped.
  THEOREM Dbar: Direction B holds on every bar-attaining -1 class
  (mu_-(r, E) = bar_3(r); every r, every member of the attainment
  AP E == r mod 2 delta_3(r)), uncapped; consequently the shift
  identity mu_+(r, E + delta_3(r)) = mu_-(r, E) = bar_3(r) is a
  THEOREM on that face. THEOREM Dnvh: Direction B holds on every
  realized -1 class with mu_-(r, E) <= 2^{E+1}, uncapped. THEOREM
  D46/D48: the only very-high non-bar -1 classes within the
  extended caps (r = 2: E <= 40, r = 3: E <= 40, r = 4: E <= 45)
  are (4, 6) (mu_- = 179) and (4, 8) (mu_- = 635); Direction B
  holds on both by the window lattice: any candidate rho* lies in
  [2^{E+1}, mu_-), is odd (Lemma O), and satisfies
  rho* == -2^E (mod 3^4); at (4, 6) the residue 17 mod 81 misses
  [128, 179) entirely, and at (4, 8) the only member 554 of the
  residue 68 mod 81 in [512, 635) is even -- both candidate sets
  EMPTY. COROLLARY (state of C2'b): Direction A is an equality
  theorem everywhere (L213 Theorem S+); Direction B is proved on
  every realized -1 class within the extended caps -- the census
  assigns each of the 113 in-cap -1 classes its closing theorem
  (37 at r <= 2, 4 bar-attaining, 70 non-very-high, 2
  window-lattice) -- by theorem, not enumeration. The OPEN
  residual is exactly: very-high non-bar classes at r >= 3 outside
  the caps (and any r >= 5 territory); no member is known. C2'b AS
  POSED remains OPEN -- this page is a confinement, not a
  resolution. The possible failure locus is r >= 3,
  mu_-(r, E) in (2^{E+1}, 2^{E-r} bar_3(r)], non-bar-attaining,
  passing the odd + mod-3^r lattice window filter; the allowed
  mu_-/2^E band (2, (3/2)^r (1 - (2/3)^r)] is nonempty only for
  r >= 3. FENCES: the three closures and the sharpened floor are
  uncapped theorems; enumeration instantiates them at r <= 4,
  E <= 20 primary and the extended caps above (319310 words, 2370
  blocked +1 partner chains, 0 undercuts). r = 5 (delta = 81) is
  checked nowhere; residual membership beyond caps is unexplored.
  [map: charter C at q = 3, INTO-1 odd domain, full extraction,
  ORBIT words]
status: proved
tier: 0
lean: Collatz.L216.claim
depends_on: [L212, L213]
created: 2026-07-23T20:50:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/wall/chains/L216_direction_b_confinement

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L216_direction_b_confinement/_proof|_proof]]: Proof of L216 (Direction-B confinement): Lemmas O and U by
termwise word arithmetic on rho's formula; Lemma P by reducing
tower level 0 mod 3; the sharpened floor from parity against the
odd bound delta_3(r); D2 by Lemma U at r = 2, Dbar by the
all-ones prefix bound, Dnvh immediately; D46/D48 by intersecting
the odd + mod-81 lattice with the two windows.

[[theory/wall/chains/L216_direction_b_confinement/evidence/_index|evidence/]]: Machine evidence for L216: Lemmas O, P, U on all 422 primary
chains, the exact D46/D48 window arithmetic, and in full mode the
319310-word extended sweep -- the parity-sharpened blocked floor,
the two window-lattice cells, the Dbar identity, the 113-class
census, and the zero-undercut consistency sweep.

***

**Significance.** The closing movement of the kill chain:
[[theory/wall/chains/L213_last_letter_shift/_index|L213]] reduced the mu-shift
conjecture C2'b (an L186-lineage object) to Direction B -- a blocked-undercut
question per class -- and this page confines that question to a thin residual.
Three elementary lemmas do the work: oddness of rho, the parity dichotomy of the
last letter (a one-line consequence of tower level 0 read mod 3, and the reason
the blocked floor gains an octave: a blocked last letter is even and cannot
equal the odd bound delta_3(r)), and the universal margin bound. Everything at
r <= 2, every bar-attaining class, and every class with mu_- <= 2^{E+1} closes
uncapped; the two in-cap survivors fall to a finite window-lattice computation.
What remains open -- very-high non-bar classes at r >= 3 beyond the caps -- is
the narrowest description of C2'b's possible failure locus this cluster
produces, recorded as the live door
([[research/wall/chains/direction_b_confinement_l216/doors/residual_face_b/_index|residual_face_b]]).

**Conventions.** As in
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] and
[[theory/wall/chains/L213_last_letter_shift/_index|L213]], and part of the claim:
charter family at q = 3 (the shared `tools` package fixes the c = +1
member as the Syracuse map), INTO-1 odd chains, full extraction,
ORBIT words. "Blocked", "high", and "very-high" are as defined on
those pages and above.

**Scope.** Theorems D2, Dbar, Dnvh and the sharpened floor are
uncapped; D46/D48 and the census are exact finite computations
within the extended caps r = 2: E <= 40, r = 3: E <= 40, r = 4:
E <= 45. Within those caps EVERY realized -1 class is closed by one
of the four mechanisms (census 37 + 4 + 70 + 2 = 113). r = 5
(delta = 81) is checked nowhere, and residual membership beyond the
caps is unexplored -- fence data, stated as such. This page is NOT
a resolution of C2'b: the conjecture stays open as posed, with
neither answer presumed.

**Area frame.** [[theory/wall/_index|The wall chapter frames Direction-B
confinement as the wr2 family's narrowing brick: C2'b's possible
failure locus confined to very-high non-bar classes at r >= 3]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. The declaration named in the `lean:` field,
`Collatz.L216.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
tier stays as recorded (tier 0). The residual face-B terrain
(very-high non-bar classes at r >= 3) is closed at r <= 5 and at
r = 6 by the successor claims
[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]] and
[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]]; the door page
records the state. The per-residue grade stays as
[[theory/wall/chains/L214_vr1_kill/_index|L214]] Theorem K2 left it -- genuinely
sign-structured in the blocked corner -- consistent with this page:
K2's witnesses undercut per-residue minima, never mu. Machine
evidence green in quick and full modes (the extended blocked sweep,
census, and undercut consistency run in full mode).

## Roadmap

- [x] Proved ([_proof.md](_proof.md)): the three uncapped closures,
  the parity-sharpened blocked floor (one octave over L213 S.3), and
  the two window-lattice cells; every in-cap -1 class carries its
  closing theorem (census 37 + 4 + 70 + 2 = 113); evidence green in
  both modes.
- [x] The residual face is closed at r <= 5
  ([[theory/wall/chains/L245_direction_b_closure_r5/_index|L245]]) and
  r = 6 ([[theory/wall/chains/L224_c2b_theorem_r6/_index|L224]]) by
  successor claims.
- [ ] C2'b Direction B on very-high non-bar -1 classes at r >= 7 --
  [[research/wall/chains/direction_b_confinement_l216/doors/residual_face_b/_index|residual_face_b]]
  (open; no residual member is known).
- [ ] Tier 0 -- author-recorded; independent fresh-context adversarial
  verification is what a tier-1 assertion would need.

**Next:**

1. Push the residual door at r >= 7 -- the live continuation is
   [[research/wall/chains/c2b_theorem_r6_l224/doors/r7_frontier/_index|L224's r7 frontier
   door]]; a certified undercut is a C2'b counterexample of the highest grade,
   emptiness everywhere is C2'b in full.
2. Obtain the independent fresh-context verification the
   tier ladder requires; the uncapped lemmas and the exact D46/D48
   window arithmetic replay cheaply.

## Research

Approaches and exploratory work concerning L216 are collected in
[[research/wall/chains/direction_b_confinement_l216/_index|its research collection]].
