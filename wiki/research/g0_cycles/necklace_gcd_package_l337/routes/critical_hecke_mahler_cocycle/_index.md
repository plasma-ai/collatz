---
name: research/g0_cycles/necklace_gcd_package_l337/routes/critical_hecke_mahler_cocycle
desc: |
  Dead route: the standard-word rho ladder is an exact
  phase-corrected finite boundary sum with a proved critical-boundary
  asymptotic, but the corpus already holds the deviation-block
  machinery this rests on, and the CF route's legs asked for rung
  availability and intercept timing, not coefficient size (L583
  dissolves both with no sharper coefficient estimate).
tags: []
sources: []
status: dead
created: 2026-07-26T09:23:52Z
updated: 2026-10-07T20:48:13Z
---

# research/g0_cycles/necklace_gcd_package_l337/routes/critical_hecke_mahler_cocycle

[[research/g0_cycles/necklace_gcd_package_l337/routes/_index|..]]

[[research/g0_cycles/necklace_gcd_package_l337/routes/critical_hecke_mahler_cocycle/evidence/_index|evidence/]]: Machine evidence for the dead Hecke-Mahler route: exact ladder
regeneration against L261's certified convergents, L337 (N1)/(N2)
replay, the phase law at all ten rungs and 243 auxiliary CF
families, the area identity, the two recorded failed variants,
and the asymptotic's numerical brackets.

[[research/g0_cycles/necklace_gcd_package_l337/routes/critical_hecke_mahler_cocycle/phase_law_and_asymptotic|phase_law_and_asymptotic]]: Proofs for the dead route's exact content: the adjacent-fraction
factorization of mechanical words along the CF of log2 3, the
resulting all-level phase law t_j = p_j - q_j - [j odd] for the
standard word, the boundary asymptotic rho_j/(q_j 3^(q_j-1)) ->
3/(4 log 2) with effective exponent B_j, the signed core
corollary, and the area identity A = 2 rho + D. Lead-language
support at tier 0; the route obstruction lives on the entry card.

***

**Status: dead** (obstruction and reopening condition below).

Write H_w(X, Y) = sum_i X^i Y^{E_i} for a word w with prefix
exponent sums E_i. Concatenation gives
H_{uv} = H_u + X^{|u|} Y^{E(u)} H_v, and
rho(w) = 3^{|w|-1} H_w(1/3, 2); multiplying out returns
[[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]]'s bilinear law
(N1) verbatim, so this is that law in generating-function
coordinates, not new structure. Along the standard-word ladder the
same bookkeeping is an exact continued-fraction-driven
non-autonomous polynomial cocycle, evaluated at block multipliers
2^{p_j}/3^{q_j} that alternate around and approach 1 -- a
noncontracting critical boundary.

**The phase law (proved).** With A_j = p_j - q_j and
t_j = A_j - [j odd], the standard word is the mechanical word with
prefix count E_i = i + floor((i A_j + t_j)/q_j) at every level; the
proof is an adjacent-fraction factorization
W(A, Q, t) = W(A_1, Q_1, t_1)^c W(A_2, Q_2, t_2) driven by
sigma = A_1 Q_2 - A_2 Q_1 = +-1, by direct floor comparison, plus
induction along the ladder
([phase_law_and_asymptotic.md](phase_law_and_asymptotic.md)).
Consequently

    rho_j = sum_{i=0}^{q_j - 1} 3^{q_j - 1 - i}
            2^{i + floor((i (p_j - q_j) + t_j)/q_j)},

and the lattice-area identity A(w) = 2 rho(w) + D(w) holds with
A(w) the weighted cell sum under the phased boundary.

**The critical-boundary asymptotic (proved).** Since the residues
i p_j + t_j mod q_j permute 0..q_j - 1,

    rho_j / (q_j 3^{q_j - 1}) -> 3/(4 log 2) = 1.08202...,

with the two-sided effective exponent
B_j = (1 + 1/q_j)/q_{j+1} + (1 + [j odd])/q_j (bracket
2^{-B_j} .. 2^{B_j} around the limit), and the signed core corollary
eps_j rho_j / (q_j D_j) -> 1/(4 (log 2)^2) where
eps_j = p_j - q_j log2 3. The sign stays visible: D_j and eps_j
share a sign while rho_j > 0.
[[theory/wall/wallb/d1/L261_cf_ladder/_index|L261's certified ten rungs]]
calibrate every displayed identity; evidence/main.py re-checks them
all in exact arithmetic (exit 0 = every identity holds at the ten
rungs and the recorded failed variants still fail).

**Route obstruction.** Two independent reasons, either sufficient.
First, the structure is largely corpus-held: the one-positions of
the standard word have deviation block {t_j - q_j + 1, ..., t_j},
which is
[[theory/g2_divergence/z/L363_rotation_constant_budget/_index|L363]]'s
Lemma B -- a closed form needing only gcd(h, q) = 1 and q <= h,
hence covering the subcritical rungs too -- and the standard word is
exactly its rotation m_j = q_j + [j odd]. What the present entry
adds is the rotation identification, the limit constant for that
rotation with its explicit B_j, and the area identity; L363's own
theorem brackets do not pin the constant (they give a window of
width about 2.5), but its deviation-block closed form makes the
limit a short corollary of machinery the corpus already holds at
tier 0 (L363 read tier 1 until 2026-09-18, when it was lowered).
Second, and decisively, L261's statement names the open leg G2'-Z,
refined into (R-a) rung availability past the certified ladder and
(R-b) uniform-intercept timing; neither is a statement about the size
of one coefficient, and no rewrite of rho_j supplies supply or timing
data. The leg has since been re-scoped (see
[[research/wall/wallb/d1/cf_ladder_l261/doors/g2z_all_scale/_index|g2z_all_scale]]):
the tail-level sentence is proved by
[[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] (tier 0),
and the values form is carried at every scale and intercept by
[[theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
(tier 0), where (R-a) and (R-b) are dissolved, not proved; the
coefficient bound its Theorem C consumes is L363's crude
all-rotation budget c_max < q 3^q, so no sharper coefficient estimate
is asked for, what remains there is refinement only, and the reason
stands. Two tempting
sharpenings die on the ladder itself: the unphased comparison
e(n) = max{j : 3^j <= 2^n} and a single autonomous substitution
both fail first at j = 3, where the partial quotient becomes 2
(evidence/main.py keeps both failures checked).

**Reopening condition.** Extract from a Mahler object a lower
continued-fraction growth statement or an all-intercept
defect-timing statement not contained in L363's rotation budget.
Test any proposed transfer on the ten exact rungs and on the two
recorded failed mutations before building on it; sharpening the
coefficient estimate is not a reopening.

The separate bounded-cohomology consumer of the same (rho, D)
package has its direct Rademacher transfer settled at
[[research/g0_cycles/necklace_gcd_package_l337/leads/perpetuity_quasimorphism_direction/_index|perpetuity_quasimorphism_direction]]:
the prescribed D-sign defect there is the bounded coboundary
delta(sgn D) and is twin-blind, while that entry's sharpened
question stays open. This does not reopen the present route: it
supplies neither rung availability nor intercept timing, and it
leaves this route's obstruction and reopening condition unchanged.
