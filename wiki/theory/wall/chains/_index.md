---
name: theory/wall/chains
desc: |
  The chain-structure family (wr2): the format theorems
  for INTO-1 odd chains — the chain-structure theorem factoring every
  value-reading floor through margin data, the last-letter shift and
  its sign involution, the VR1 and VR2 floor kills, Direction-B
  confinement with its closure at r <= 5 and the C2'b theorem at
  r <= 6, the congruence-skeleton-forced corner, and the point
  theorem for the wall datum.
tags: []
sources: []
created: 2026-07-23T22:45:00Z
updated: 2026-10-07T20:21:03Z
---

# theory/wall/chains

[[theory/wall/_index|..]]

[[theory/wall/chains/L212_chain_structure_theorem/_index|L212_chain_structure_theorem/]]: L212 (chain-structure theorem): at q = 3 on INTO-1 odd chains, a
realized chain is uniquely (r, E, rho) per sign, with explicit
2-adic peeling inverse and v_0 = (2^E - c rho)/3^r; realization
is an explicit suffix congruence tower; v_0's 2-adic, 3-adic,
and Archimedean data are explicit in (r, E, rho, c) -- every
value-reading floor (VR1-VR4) collapses onto per-class
rho-floors, the mu_c(r, E) terrain. Anchor identity: v_0 == -1
iff rho == c 3^r mod 2^k. Proved; map: charter C.

[[theory/wall/chains/L213_last_letter_shift/_index|L213_last_letter_shift/]]: L213 (last-letter shift): at q = 3 on INTO-1 odd chains, the map
Phi (last letter += 3^{r-1}, sign flip) is a rho-preserving
realization injection (r, E, c) -> (r, E + 3^{r-1}, -c); image =
unblocked chains; blocked complement has rho >= 2^E. Direction A
of the mu-shift conjecture C2'b is an EQUALITY THEOREM:
mu_-(r, E + 3^{r-1}) = mu_+(r, E) on realized +1 classes. C2'b
in full iff no blocked +1 undercut on high classes. Proved; map:
charter C.

[[theory/wall/chains/L214_vr1_kill/_index|L214_vr1_kill/]]: L214 (VR1 kill, sharp both ways): at q = 3 on INTO-1 odd chains,
residue-reading floors rho >= bar_3(r) + g(v_0 mod 2^k) carry no
sign content beyond (i) an anchor-forced sign pattern at fixed
residues, (ii) the negation relabeling g <-> g(-.) under the
L213 shift (per-residue Direction A is a THEOREM), and (iii) the
blocked corner -- proved NON-VACUOUS by a certified witness
family with gap exactly 3^4 2^{2t} and match depth exactly 2t;
class-min C2'b unaffected. Proved; map: charter C.

[[theory/wall/chains/L215_vr2_rotation_kill/_index|L215_vr2_rotation_kill/]]: L215 (VR2 total kill by 3-adic rotation): at q = 3 on INTO-1 odd
chains, floors rho >= bar_3(r) + g(v_0 mod 3^j) with g uniform in
(r, E) are refuted at BOTH signs for every g with a positive
value anywhere (LTE rotation lemma: bar witnesses rotate v_0
through every residue mod 3^j). Valid VR2 floors have g <= 0
pointwise -- entailed by the sign-blind bar bound. No relabeling
residual, no corner. VR3 collapses onto the mu table; VR4
dispatched by composition. Proved; map: charter C.

[[theory/wall/chains/L216_direction_b_confinement/_index|L216_direction_b_confinement/]]: L216 (Direction-B confinement): at q = 3 on INTO-1 odd chains,
C2'b Direction B (no blocked +1 undercut of mu_-) is PROVED on
all r <= 2 classes, all bar-attaining -1 classes, and all
non-very-high classes (mu_- <= 2^{E+1}) -- each UNCAPPED -- via
Lemmas O (rho odd), P (last-letter parity = sign), U (mu bound)
and the parity-sharpened blocked floor rho* >= 2^{E+1}; plus the
two in-cap very-high non-bar classes (4, 6), (4, 8) by window
lattice. NOT a resolution of C2'b. Proved; map: charter C.

[[theory/wall/chains/L224_c2b_theorem_r6/_index|L224_c2b_theorem_r6/]]: L224 (C2'b theorem at r <= 6): the finite Direction-B procedure
run at r = 6 -- exact V-table over Z/486 (486/486 residues
witnessed, V_max(6) = 35957, exactness gated by the prefix cap
20), complete very-high census (bar (6,6) + five non-bar
classes), all five windows closed (11 lattice candidates, every
one peel-certified a non-word). Direction B holds on every
realized (6, E, -1) class, so C2'b holds at q = 3 for all
r <= 6, both directions, uncapped. Proved; map: Syracuse q = 3,
both signs.

[[theory/wall/chains/L233_congruence_skeleton_corner/_index|L233_congruence_skeleton_corner/]]: L233 (the blocked corner is congruence-skeleton-forced): the
completion-congruence cascade (backward letter parities forced
by the v mod 3^k trajectory) kills every strictly-undercutting
word in the corner class, t-free; the unique survivor is the
fixed tail (1, 8, 26) at cost frontier R* = 527 2^{2t} + 27.
Pairing law: the residue match is the negated twin pairing at
depth exactly 2t (pole reflection +-3^{-1} mod 2^{2t}).
Addendum: the margin-Collatz lemma. Proved; map: Syracuse q = 3.

[[theory/wall/chains/L234_wall_datum_point/_index|L234_wall_datum_point/]]: L234 (the wall datum is a point): for the family M_{q,c},
p_{q,c} := -c/q is a point of Z_2 presented by four faces
(displacement, ray accumulation, closed-chain cocycle
evaluation, sigma-ray attractor), with the coordinate identity
|x - p_{q,c}|_2 = |qx + c|_2 -- distance to the pole is the
next letter -- and the corollary point = channel: R(w) =
q^{r-1} P_w(1/q). Selector adjudication: blind, port depth
zero; sigma-variant confirmed, sign-consuming not established.
Proved; map: charter family.

[[theory/wall/chains/L245_direction_b_closure_r5/_index|L245_direction_b_closure_r5/]]: L245 (Direction-B closure at r <= 5): at q = 3 on INTO-1 odd
chains, C2'b holds on every realized class with r <= 5, all E,
both directions, uncapped. Mechanism: one odd candidate lattice
(spacing 2 3^r), the last-letter reading lemma (period
2 3^(r-1)), an exact V-table (V_max = 329/2011/8807), a
sharpened blocked floor, the complete very-high census, and
closure of all six non-bar classes -- survivors 1675 and 4513
killed by peel certificates. Proved; map: Syracuse q = 3, both
signs.

***

The chain family is the wall's format terrain: what a value-reading
floor on INTO-1 odd chains can even say. The chain-structure theorem
is the collapse engine — a realized chain is its margin data
(r, E, rho, c), with explicit inverses and congruence towers, so
every floor in the VR hierarchy factors through per-class rho-floors,
the mu_c(r, E) terrain. The last-letter shift is the sign involution
on that terrain: Direction A of the mu-shift conjecture C2'b is an
equality theorem, and the whole sign question compresses into whether
a blocked +1 chain can undercut mu_- on the high classes. The kills
price the hierarchy — VR1 down to an anchor pattern, a relabeling,
and one certified non-vacuous corner; every VR2 floor with a positive
value refuted at both signs by 3-adic rotation, the remaining ones
entailed by the sign-blind bar; the corner itself
congruence-skeleton-forced with an exact cost frontier. Direction-B
confinement plus the closure theorems settle C2'b uncapped through
r <= 6, and the wall-datum point theorem presents the pole -c/q as a
single 2-adic point whose distance law is the next letter. The
family's live frontier is the uniform-in-r mechanism behind the r <= 6
closures — L224's r7 frontier door; narrower doors stay open on the
cards (the cokernel characterization and minima preservation on L233,
the forced-sign decomposition on L214, pole-choice consumption on
L234).
