---
name: theory/wall/chains/L215_vr2_rotation_kill
desc: |
  L215 (VR2 total kill by 3-adic rotation): at q = 3 on INTO-1 odd
  chains, floors rho >= bar_3(r) + g(v_0 mod 3^j) with g uniform in
  (r, E) are refuted at BOTH signs for every g with a positive
  value anywhere (LTE rotation lemma: bar witnesses rotate v_0
  through every residue mod 3^j). Valid VR2 floors have g <= 0
  pointwise -- entailed by the sign-blind bar bound. No relabeling
  residual, no corner. VR3 collapses onto the mu table; VR4
  dispatched by composition. Proved; map: charter C.
tags: []
sources: []
id: L215
statement: |
  Conventions as in L212: charter family at q = 3, sign
  c in {+1, -1}, odd v maps to (3v + c)/2^e with e = v2(3v + c)
  (full extraction), INTO-1 odd chains, ORBIT words, margin
  identity 2^E - 3^r v_0 = c rho; bar_3(r) = 3^r - 2^r,
  delta_3(r) = 3^{r-1}; u_r = (2^{delta_3(r)} + 1)/3^r (L214
  Lemma M). A VR2 floor with data (j, g), g: Z/3^j -> Z UNIFORM in
  (r, E), at sign c is the statement G(c; j, g): every realized
  (r, E, c) chain has rho >= bar_3(r) + g(v_0 mod 3^j). (v_0 mod
  3^j reads rho mod 3^{r+j} by L212 Theorem V; the domain's v_0
  may be divisible by 3 -- residues range over ALL of Z/3^j, not
  only units.) Then: LEMMA R (rotation): (i)
  v_3(4^{delta_3(r)} - 1) = r exactly, so g_r = 2^{2 delta_3(r)}
  satisfies g_r == 1 mod 3^r, g_r != 1 mod 3^{r+1}, the order of
  g_r mod 3^{r+j} is 3^j for every j >= 1, and
  v_3(g_r^m - 1) = r + v_3(m) for every m >= 1. (ii) [r = 1
  families] For c = +1, E = 2m: v_0 = (4^m - 1)/3 is a realized
  (1, E, +1) chain (word (E), rho = 1 = bar_3(1)); for c = -1,
  E = 2m + 1: v_0 = (2^E + 1)/3 likewise. In each family
  m -> v_0 mod 3^j is injective with period 3^j: the first 3^j
  members realize EVERY residue mod 3^j exactly once. (iii) [every
  r] Fix r and c and let E run over the attainment AP (c = +1:
  E == r + delta_3(r) mod 2 delta_3(r); c = -1: E == r mod
  2 delta_3(r)). The unique bar witness
  v_0bar(r, E, c) = (2^E - c bar_3(r))/3^r realizes EVERY residue
  mod 3^j within the first 3^j AP steps. THEOREM K (the VR2 total
  kill): if g(y) > 0 for some y in Z/3^j then G(c; j, g) is FALSE
  at BOTH signs -- the r = 1 family member at residue y has
  rho = 1 = bar_3(1) < bar_3(1) + g(y). Consequently every valid
  VR2 floor has g <= 0 pointwise and is entailed by the sign-blind
  bar bound rho >= bar_3(r): the above-bar VR2 design space is
  EMPTY at both signs. The kill is r-uniform: an r-restricted
  variant dies at its own r by Lemma R(iii) -- that r's bar
  witnesses alone already rotate through every residue mod 3^j.
  There is no relabeling residual and no corner carve-out: the
  3-adic anchor set is the whole residue ring (2-adically the bar
  witness's residue is frozen, L214 Lemma A; 3-adically it rotates
  with full order). VR3 REDUCTION: an (r, E)-coupled reading
  g(r, E, v_0 mod 3^j) factors through (r, E, rho mod 3^{r+j}, c)
  (L212 Theorem V); the maximal valid per-class floor of any such
  family is the per-class minimum mu_c(r, E), so VR3's sign
  content is exactly the sign-variance of the mu table -- the
  Direction-B terrain of L216, plus the per-residue refinement
  (characterized sharply by L214 at 2-adic residues; at 3-adic
  residues L214 supplies Corollary M3's affine relabeling only).
  VR4 REDUCTION: bracket floors' value face transports by the
  exact identity v_0' = u_r 2^E - v_0 (L214 Lemma M, read mod 3^j
  via Corollary M3), and their residue
  face is VR1 + VR2 -- dispatched by composition of L214 and this
  page. FENCES: rotation instances certified at r <= 4, j <= 3
  (312 (r, c, j, t) AP steps, single-word tower certificates with
  full replays, no enumeration cap; the largest certified exponent
  is E = 1435 = 4 + 27 + 2 * 27 * 26, at r = 4, c = +1, j = 3,
  t = 26); LTE instances r <= 8; enumeration faces r <= 4,
  E <= 20, j <= 2. The kill itself is Lemma R + Theorem K,
  cap-free. [map: charter C at q = 3, INTO-1 odd domain, full
  extraction, ORBIT words]
status: proved
tier: 0
depends_on: [L212, L213, L214]
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T20:45:33Z
---

# theory/wall/chains/L215_vr2_rotation_kill

[[theory/wall/chains/_index|..]]

[[theory/wall/chains/L215_vr2_rotation_kill/_proof|_proof]]: Proof of L215 (VR2 rotation kill): Lemma R by
lifting-the-exponent at p = 3 (exact valuation of both rotation
units, order ladder v_3(g_r^m - 1) = r + v_3(m)), injectivity of
the residue walk on one period, and realization of every AP
member by the tower; Theorem K by exhibiting the rotating bar
witness at the offending residue; the VR3/VR4 reductions by
L212's collapse and L214's transport identity.

[[theory/wall/chains/L215_vr2_rotation_kill/evidence/_index|evidence/]]: Machine evidence for L215: the LTE rotation units and orders of
Lemma R, the r = 1 rotation kill with its pinned j = 1 refutation
table, 312 uncapped tower-certified bar-witness rotation
certificates (max exponent E = 1435), and the mod-3^j Lemma M
transport with excess-attainment transport in full mode.

***

**Significance.** The second value-reading kill, and the total one:
where VR1's 2-adic terrain retained genuine structure (anchors, a
relabeling, a real corner --
[[theory/wall/chains/L214_vr1_kill/_index|L214]]), the 3-adic residue grade
carries NOTHING above the bar at either sign. The mechanism is a
clean dichotomy in how the bar witness's start value moves along the
attainment AP: mod 2^k it is frozen at a fixed residue (L214
Lemma A), mod 3^j it rotates with full 3-part order (Lemma R, by
lifting-the-exponent at p = 3). Full rotation means the refuting
witness -- a bar-attaining chain at any prescribed residue -- always
exists, at every r separately, so no g with a positive value
anywhere survives, uniformly or r-restricted. With VR2 dead and VR1
reduced to its corner, the remaining value-reading menu collapses:
VR3 is by definition the per-class mu table (its sign-variance IS
the Direction-B question, taken up by
[[theory/wall/chains/L216_direction_b_confinement/_index|L216]]), and VR4
composes out of the settled faces via the L214 transport identity.
This page and L214 between them retire the value-reading menu down
to that single face-B object.

**Conventions.** As in
[[theory/wall/chains/L212_chain_structure_theorem/_index|L212]] and part of the
claim: charter family at q = 3 (the shared `tools` package fixes the
c = +1 member as the Syracuse map), INTO-1 odd chains, full
extraction, ORBIT words. Uniformity of g in (r, E) is what makes a
floor VR2; coupled readings are VR3 by definition. Residues mod 3^j
range over all of Z/3^j: the INTO-1 domain admits v_0 divisible by
3 (e.g. v_0 = 3 at (1, 3, -1)).

**Scope.** The kill is Lemma R + Theorem K -- cap-free; machine
instances fence only themselves. Certified instances: LTE valuations
of both rotation units at r <= 8; rotation orders r <= 4, j <= 3;
r = 1 family coverage with explicit j = 1 refutation tables (c = +1:
y = 0, 1, 2 witnessed at E = 6, 2, 4; c = -1 at E = 3, 7, 5);
every-r coverage over the attainment APs at r <= 4, j <= 3 -- 312
single-word certificates, largest exponent E = 1435 (at r = 4,
c = +1, j = 3, t = 26; each certificate is a tower check plus a full
forward replay, no enumeration anywhere); transport faces on the
primary enumeration r <= 4, E <= 20 at j <= 2. The attainment AP at
c = +1 is L185 terrain; the -1 side and the Phi-descent proof of the
+1 side are on this cluster's own pages (L214 _proof.md, Lemma A).

**Dependency roles.**
[[theory/wall/chains/L213_last_letter_shift/_index|L213 supplies Lemma L's
canonical sign-flipping shift and Theorem S+ used in the VR3
reduction]].

**Area frame.** [[theory/wall/_index|The wall chapter frames the VR2 rotation
kill as the wr2 family's total 3-adic brick: no residue-mod-3^j
floor carries sign content above the bar at either sign]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. No doors: the kill is total at its own grade, and
the residual object it exposes (the mu table's sign-variance) is
owned by [[theory/wall/chains/L216_direction_b_confinement/_index|L216]]. Machine
evidence green in quick and full modes (quick runs the LTE, r = 1
kill and every-r rotation legs at j <= 3; full adds the enumeration
transport faces at j <= 2). On 2026-10-07 the statement's VR3
attribution was corrected from "the per-residue refinement
characterized sharply by L214" to that refinement "characterized
sharply by L214 at 2-adic residues; at 3-adic residues L214 supplies
Corollary M3's affine relabeling only", since L214's sharp
per-residue results (Theorem K1(3), Theorem K2, Lemma Q) read
v_0 mod 2^k. On 2026-10-07 the proof's Lemma R(ii) parity step was
corrected from "2^E - 1 == 3 mod 8 for E >= 2" (false for E >= 3,
where 2^E - 1 == 7 mod 8) to "2^E - 1 is odd, so (2^E - 1)/3 is
odd". On 2026-10-07 the proof's VR3 reduction was corrected from
"the maximal valid VR3 family is exactly the mu table" to the
maximal valid floor per (class, residue mod 3^j), whose minimum over
residues is mu_c(r, E), with the per-residue refinement attributed to
L214 at 2-adic residues only, as in the statement.

## Roadmap

- [x] Proved ([_proof.md](_proof.md)); the kill is cap-free
  (Lemma R + Theorem K), total at its own grade, and the machine
  certificates are green in both modes.
- [x] VR3 and VR4 are reduced by composition; the residual object
  (the mu table's sign-variance) is owned by
  [[theory/wall/chains/L216_direction_b_confinement/_index|L216]] -- this
  page carries no doors.
- [ ] Tier 0 -- author-recorded; independent fresh-context adversarial
  verification is what a tier-1 assertion would need.

**Next:**

1. Obtain the independent fresh-context verification the
   tier ladder requires; the 312 uncapped rotation certificates and
   the LTE order ladder are the natural replay targets.
