---
name: theory/g2_divergence/bx
desc: |
  The BX backward-explosion package: the backward package with its
  ancestry floors, the level-2 and level-3 phase engines with their
  format ceilings, the W-SAT engine witness, and the counting-grade
  no-go for the Ax1-Ax3 counting inputs.
tags: []
sources: []
created: 2026-07-23T20:40:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/g2_divergence/bx

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/bx/L103_level3_phase_engine/_index|L103_level3_phase_engine/]]: L103 (level-3 phase-average engine and its ceiling): floor -- any
class-A member with BX(eps, 3) gives every non-periodic unit-label
root the ancestry floor c0_3 (x/s~)^gamma_3, gamma_3 =
log2(1307498/10^6) > 0.3867, integer certificate both gauges;
ceiling -- ANY feasible one-step transfer pair has rho <=
1307500/10^6 < 2^(27/64), so the one-step Lemma-S-normalized format
cannot certify the 27/64 grade: an engine-format gap, not a missing
axiom. Proved; map: abstract class-A, shortcut form.

[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130_windowed_level3_engine/]]: L130 (windowed ray-block level-3 engine): floor -- on hypotheses
identical to L103's one-step engine, every class-A member with
BX(eps, 3) gives every non-periodic unit-label root the ancestry
floor c_w (x/s~)^gamma_w, gamma_w = 64 log2(100477/10^5) > 7/16 >
27/64, c_w > 2^-20, both gauges; ceiling -- the (4/3)-booked
ray-block format certifies nothing above 0.4495; value bracketed
(0.4393, 0.4495). Closes L103's format gap positively. Proved; map:
abstract class-A, shortcut form.

[[theory/g2_divergence/bx/L156_wsat_engine_witness/_index|L156_wsat_engine_witness/]]: L156 (W-SAT, the Ax2-window-saturating witness; FENCED form -- root
non-periodic): for each gauge eps a structure with genuine labels
and surgered sizes s(O) = (2/3)(s + C1) satisfying the ENGINE
HYPOTHESIS SET of the phase-average engines while violating SL(i)'s
upper face at every O-edge by exactly (2/3)C1: the engine subset
entails neither the face nor its additive constant. Not a full
class-A member; full-class non-entailment OPEN. Proved (fenced);
map: genuine eps-systems as label carriers.

[[theory/g2_divergence/bx/L71_counting_grade_nogo/_index|L71_counting_grade_nogo/]]: L71 (counting-grade no-go): nothing derivable from Ax1-Ax3, nor
from Ax1-Ax3 + Ax-P, proves the model-internal bad set B_S null
(natural or logarithmic density) or uniformly bounded below
density 1: the two-track members S_W(m) of L49 satisfy every
consequence of the axioms while their bad sets have lower density
>= 1 - 1/m. The Terras/Everett/Korec counting inputs, as
axiomatized, cannot give d(B_S) = 0. Retype of L49's
meta-corollary; rises with L49. Proved; map: class-A shortcut
systems.

[[theory/g2_divergence/bx/L95_level2_phase_engine/_index|L95_level2_phase_engine/]]: L95 (level-2 phase-average engine): in any class-A member with
BX(eps, 2), every non-periodic unit-label root carries the ancestry
floor c0 (x/s~)^gamma with gamma = log2(1249/1000) > 0.32, by an
exact integer Perron-type certificate, both gauges; proven level-2
method ceiling rho^6 <= 1 + rho + rho^2 with the certificate within
0.001 of it; KL-Count corollary at the converted constant c' > 1/6
for S_W, T, T_minus. Proved; map: abstract class-A, shortcut form.

[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96_backward_package_bx/]]: L96 (backward package BX): the Krasikov-Lagarias backward kit as
an axiom package on class-A systems -- unique even preimage,
3-adic label transport losing one level per odd backward step,
the odd-preimage law with per-point branch counts, eps-gauge,
and the difference-inequality system with C1-windows.
Genuine T and T_minus comply at every level; j = 1 members with
3|b refute every labeling, so BX is strictly beyond Ax1-Ax3; the
ghost-ray member S* fails BX1. Proved; map: class-A shortcut
systems.

[[theory/g2_divergence/bx/L97_backward_tree_floor/_index|L97_backward_tree_floor/]]: L97 (backward tree floor): the backward-counting engine -- in any
class-A member with the level-2 package BX(eps, 2), the backward
tree of every non-periodic unit-label root has at least
(1/2)(x/s~(root))^(1/4) points of size <= x. Applies to genuine T
(root 8) and to EACH T_minus attractor (roots 2, 14, 50); the
engine is eps-uniform, so Ax1-Ax3 + BX can never prove "unique
attractor" or "no nontrivial cycles". Proved; map: class-A
shortcut systems.

[[theory/g2_divergence/bx/L98_bx2_ancestry_structure/_index|L98_bx2_ancestry_structure/]]: L98 (BX2 ancestry structure): in class-A members with the level-2
backward package BX(eps, 2), ancestry is dichotomous -- a
zero-label point's backward tree is exactly its even ray
(log-thin, count bound valid for x >= s(u)), a non-periodic
unit-label point's is x^(1/4)-thick. Divergence forces infinitely
many odd steps (Ax2 alone), so a divergent set is empty or
polynomially thick: the log-thin ghost shape, satisfiable under
Ax1-Ax3, dies under BX. Proved; map: class-A shortcut systems.

***

The bx family packages the backward-explosion line: the backward
package BX (L96) with its tree floor and ancestry dichotomy (L97,
L98), the phase-average engines at levels 2 and 3 with their format
ceilings (L95, L103), the windowed engine that clears the one-step
level-3 ceiling (L130), and the W-SAT witness fencing what the engine
hypotheses entail (L156); beside them, the counting-grade no-go
(L71) shows that the Ax1-Ax3 counting inputs cannot make the model
bad set null.
