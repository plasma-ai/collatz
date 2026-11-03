---
name: theory/wall/chains/L214_vr1_kill
desc: |
  L214 (VR1 kill, sharp both ways): at q = 3 on INTO-1 odd chains,
  residue-reading floors rho >= bar_3(r) + g(v_0 mod 2^k) carry no
  sign content beyond (i) an anchor-forced sign pattern at fixed
  residues, (ii) the negation relabeling g <-> g(-.) under the
  L213 shift (per-residue Direction A is a THEOREM), and (iii) the
  blocked corner -- proved NON-VACUOUS by a certified witness
  family with gap exactly 3^4 2^{2t} and match depth exactly 2t;
  class-min C2'b unaffected. Proved; map: charter C.
tags: []
sources: []
id: L214
statement: |
  Conventions as in L212: charter family at q = 3, sign
  c in {+1, -1}, odd v maps to (3v + c)/2^e with e = v2(3v + c)
  (full extraction), INTO-1 odd chains, ORBIT words, margin
  identity 2^E - 3^r v_0 = c rho; bar_3(r) = 3^r - 2^r,
  delta_3(r) = 3^{r-1}; Phi = (last letter += delta_3(r), sign
  flip) as in L213. A VR1 FLOOR with data (k, g), g: Z/2^k -> Z,
  at sign c is the statement F(c; k, g): every realized (r, E, c)
  chain has rho >= bar_3(r) + g(v_0 mod 2^k). Per-residue minima:
  nu_c(r, E, x) = min{rho : realized (r, E, c) chain with
  v_0 == x mod 2^k} (modulus carried by context). The blind bar
  bound rho >= bar_3(r) holds on every realized chain, sign-blind.
  Then: LEMMA M (master value transport): for r >= 1,
  u_r = (2^{delta_3(r)} + 1)/3^r is an integer with 3 nmid u_r,
  and for every realized (r, E, c) chain with start value v_0 the
  Phi-partner chain has start value v_0' = u_r 2^E - v_0.
  COROLLARY M2 (negation pairing): for k <= E,
  v_0' == -v_0 (mod 2^k). COROLLARY M3 (3-adic face): for every j,
  v_0' == u_r 2^E - v_0 (mod 3^j) -- one explicit affine
  relabeling depending only on (r, E). LEMMA A (anchor rigidity):
  fix (r, E, c) with E in the attainment AP (c = +1:
  E == r + delta_3(r) mod 2 delta_3(r); c = -1: E == r mod
  2 delta_3(r); both APs nonempty at every r). The class's
  bar-attaining chain is UNIQUE (word (1, ..., 1, E - r + 1)) and
  its start value satisfies, for every k <= E,
  v_0 == -c 3^{-r} bar_3(r) (mod 2^k) -- a fixed residue
  x*_c(r, k) independent of E; for k <= r it reduces to
  x*_c == -c (mod 2^k), and at every (r, k) the two signs'
  residues are exact negatives: x*_+ + x*_- == 0 (mod 2^k).
  THEOREM K1 (the VR1 kill): fix k >= 1 and g. (1) (Collapse, L212
  Theorem V.) On classes with E >= k the floor F(c; k, g) reads
  only margin data: v_0 == -c 3^{-r} rho (mod 2^k). (2) (Anchor
  constraint.) If F(c; k, g) holds then g(x*_c(r, k)) <= 0 for
  every r; any g positive at either sign's fixed anchor residue is
  dead at that sign at every r simultaneously. (3) (Per-residue
  Direction A -- a theorem.) For every realized (r, E, +1) class
  with E >= k and every residue x realized there,
  nu_-(r, E + delta_3(r), -x) = nu_+(r, E, x), and on residues not
  realized at (r, E, +1) the partner class carries only blocked
  chains, all with rho >= 2^E. Consequently F(-1; k, g) restricted
  to the unblocked parts of the shifted band is EQUIVALENT to
  F(+1; k, g(-.)) on the source band: away from the blocked
  corner, the sign structure of VR1 is exactly the relabeling
  g <-> g(-.). (4) (Fringe.) The chains with E < k form a finite
  set for each k (E < k forces r <= E <= k - 1): the E < k
  restriction of any floor is a finite conjunction of closed
  integer inequalities. THEOREM K2 (sharpness: the blocked corner
  is real at the per-residue grade): the per-residue extension of
  C2'b Direction B is FALSE. For t >= 1 define, in ORBIT order,
  W_t = (2t, 1, 8, 26) at (r, E) = (4, 2t + 35), c = +1, and
  S_t = (2t + 5, 1, 1, 1) at (r, E) = (4, 2t + 8), c = -1. Then
  (i) both words are realized for EVERY t >= 1 (the t-dependence
  sits only in tower level 0, where it cancels); (ii) W_t is
  BLOCKED (last letter 26 <= delta_3(4) = 27) with
  rho*_t = 27 + 527 2^{2t}, while rho(S_t) = 27 + 608 2^{2t}: the
  gap is EXACTLY 3^4 2^{2t}, one mod-3^4 step; (iii) S_t's start
  value is (2^{2t+5} + 1)/3 -- the r = 1 minus-family value riding
  the 1-loop three times -- and the residue-match depth is EXACTLY
  k = 2t: v_0(W_t) + v_0(S_t) == 2^{2t} (mod 2^{2t+1}), so the
  pair matches under negation mod 2^{2t} and no deeper; (iv) at
  t = 1, 2, 3, rho(S_t) IS the per-residue minimum
  nu_-(4, 2t + 8, x_t) at its residue x_t mod 2^{2t}, and
  rho*_t < nu: the transported per-residue floor FAILS at the +1
  partner; (v) at every verified t the CLASS minimum is
  unaffected: rho*_t > mu_-(4, 2t + 8) (= 1325, 197, 221 at
  t = 1, 2, 3), so C2'b as posed (class-min form) survives every
  witness. LEMMA Q (lattice skeleton): on every doubly-realized
  (source class, k, residue) cell -- (r, E, -1) source, blocked +1
  partner mass at (r, E + delta_3(r)) on the negated residue --
  both rho-populations lie in ONE common residue class mod
  3^r 2^k, so per-residue offsets are quantized to steps of
  3^r 2^k; K2's gap at depth k = 2t is exactly one step. The
  offset SIGN is the free content: within the enumeration caps
  exactly 3 cells are negative (the K2 hits at t = 1, 2, 3); all
  other doubly-realized cells sit at >= 0 steps. FENCES:
  enumeration primary caps r <= 4, E <= 20, residue depths k <= 6;
  extended sweep caps r = 2: E <= 40, r = 3: E <= 40, r = 4:
  E <= 45; proofs uncapped. Per-residue MINIMALITY (nu) of the K2
  family is verified at t <= 3 only; t >= 4 members are
  tower-certified candidate undercuts with nu unverified. r = 5
  (delta = 81) is checked nowhere. [map: charter C at q = 3,
  INTO-1 odd domain, full extraction, ORBIT words]
status: proved
tier: 0
lean: Collatz.L214.claim
depends_on: [L212, L213]
created: 2026-07-23T20:30:00Z
updated: 2026-10-07T22:50:27Z
---

# theory/wall/chains/L214_vr1_kill

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L214_vr1_kill/_proof|_proof]]: Proof of L214 (VR1 kill): Lemma M by the lifting-the-exponent
valuation v_3(2^{3^{r-1}} + 1) = r and the margin identity;
Lemma A by peeling uniqueness and the explicit start-value
formula; Theorem K1 by combining the collapse, the anchor
witnesses, the L213 shift with Lemma M's negation face, and
fringe finiteness; Theorem K2 by direct word arithmetic with
t-independence of tower levels 1-3; Lemma Q by CRT from the
collapse pin and the completion congruences.

[[theory/wall/chains/L214_vr1_kill/evidence/_index|evidence/]]: Machine evidence for L214: LTE instances of Lemma M with exact
Phi-partner replay on all 422 primary chains, the Corollary M2
congruence, in-cap anchor uniqueness and sign-negation of bar
attainers, the K1.3 per-residue minima identities, and the
uncapped K2 tower family with its exact 3^4 2^{2t} gap.

***

**Significance.** The first of the value-reading kills: it settles
what residue-reading floors (VR1, the v_0 mod 2^k grade) can say
about sign. By [[theory/wall/chains/L212_chain_structure_theorem/_index|L212]]
Theorem V such floors collapse onto margin data; this page shows the
collapsed object decomposes exactly into three parts -- an
anchor-forced sign pattern (Lemma A: bar-attainers sit at fixed,
E-independent, sign-negated residues), a pure relabeling under the
[[theory/wall/chains/L213_last_letter_shift/_index|L213]] shift (Theorem K1.3:
per-residue Direction A is a theorem, driven by the new Lemma M
transport identity v_0' = u_r 2^E - v_0), and the blocked corner.
The corner is then proved to be REAL sign terrain, not an artifact:
the K2 witness family undercuts per-residue minima with an exact gap
3^4 2^{2t} and an exact match depth 2t, so per-residue bookkeeping
genuinely fails there -- while the class-minimum form of the mu-shift
conjecture C2'b (an L186-lineage object) survives every witness.
Lemma Q shows even the failure is quantized: offsets live on a forced
lattice 3^r 2^k, and only the SIGN of the offset carries content --
in caps, exactly the three K2 cells. Lemma M's 3-adic face
(Corollary M3) is the transport
[[theory/wall/chains/L215_vr2_rotation_kill/_index|L215]] runs on.

**Conventions.** As in
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] and
[[theory/wall/chains/L213_last_letter_shift/_index|L213]], and part of the claim:
charter family at q = 3 (the shared `tools` package fixes the c = +1
member as the Syracuse map), INTO-1 odd chains, full extraction,
ORBIT words. "Blocked" is relative to the Phi-pairing (last letter
<= delta_3(r) at the shifted class), as in L213. The +1 attainment AP
is the terrain of L185 (cited as context; the -1 attainment facts
used here are proved on this page's own terms in _proof.md).

**Scope.** The theorems are uncapped; enumeration instantiates them. Fences:
primary enumeration r <= 4, E <= 20 (422 chains), residue depths k <= 6; the
per-residue blocked hunt and the lattice-skeleton census run over the extended
caps r = 2: E <= 40, r = 3: E <= 40, r = 4: E <= 45 (319310 words). Within those
caps the per-residue identity fails at exactly 3 cells -- the K2 family at
t = 1, 2, 3 -- and per-residue minimality of the family is verified at t <= 3
ONLY: t >= 4 members are tower-certified candidate undercuts whose nu is
unverified (a loud fence, not a door). r = 5 (delta = 81) is checked nowhere.
Whether any negative cell's offset SIGN is forced by a level-up identity is
recorded as a door
([[research/wall/chains/vr1_kill_l214/doors/forced_sign_decomposition/_index|forced_sign_decomposition]],
dormant).

**Area frame.** [[theory/wall/_index|The wall chapter frames the VR1 kill as
the wr2 family's 2-adic grading brick: residue-reading floors
reduced to anchors, a relabeling, and one real blocked corner]].

**Standing.** Proved (see [_proof.md](_proof.md)). The declaration
named in the `lean:` field, `Collatz.L214.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded: the grade is the author's
(tier 0). Sharp both ways: K1 caps what VR1 floors can
express (relabeling + anchors, away from the corner), K2 certifies
the corner is nonempty at the per-residue grade. The class-min
question -- C2'b Direction B proper -- is untouched here and is taken
up by [[theory/wall/chains/L216_direction_b_confinement/_index|L216]]. Machine
evidence green in quick and full modes (the extended hunt and the
lattice census run in full mode; quick covers the primary caps and
the uncapped family certificates).
Lemma Q's census clause stops at >= 0 steps: the census leg of
[evidence/main.py](evidence/main.py) (check 9) asserts the lattice and
counts only negative offsets, and the proof's Lemma Q gives the lattice
alone, so no retained check excludes a zero offset.

## Roadmap

- [x] Proved ([_proof.md](_proof.md)), sharp both ways: K1 caps what
  VR1 floors express, K2 certifies the blocked corner nonempty at the
  per-residue grade; machine evidence green in both modes.
- [x] The class-min form of C2'b survives every K2 witness; Direction
  B proper is untouched here and taken up by
  [[theory/wall/chains/L216_direction_b_confinement/_index|L216]].
- [ ] Whether any negative Lemma Q cell's offset sign is forced by (r, E, k)
  data alone --
  [[research/wall/chains/vr1_kill_l214/doors/forced_sign_decomposition/_index|forced_sign_decomposition]]
  (dormant).
- [ ] Loud fences: per-residue minimality of the K2 family verified at
  t <= 3 only (t >= 4 members are tower-certified candidates with nu
  unverified); r = 5 (delta = 81) is checked nowhere.
- [ ] Tier 0 -- author-recorded; independent fresh-context adversarial
  verification is what a tier-1 assertion would need.

**Next:**

1. Obtain the independent fresh-context verification the
   tier ladder requires; the uncapped K2 family and the exact
   3^4 2^{2t} gap are the natural attack surfaces.
2. Verify per-residue minimality (nu) of K2 members at t >= 4, or
   extend the enumeration to r = 5, closing the loud fences.
3. Push the dormant door: hunt a level-up identity predicting the
   offset sign at the three negative cells, or evidence that the
   residue is irreducibly enumerative.

## Research

Approaches and exploratory work concerning L214 are collected in
[[research/wall/chains/vr1_kill_l214/_index|its research collection]].
