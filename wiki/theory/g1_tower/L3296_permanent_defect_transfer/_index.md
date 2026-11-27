---
name: theory/g1_tower/L3296_permanent_defect_transfer
desc: |
  One permanent depth defect gives an exact affine bank substitution;
  escaping affine pairs transfer with an explicit quadratic height charge.
tags: []
sources: []
id: L3296
statement: |
  Fix h>=1, odd c>=3 and eta in {1,-1}. Put q=c/2, w=2/q,
  phi(hb+s)=hb(b+1)/2+s(b+1), H(w)=sum_(j>=0)q^(-phi(j))w^j,
  R(z)=sum_(s<h)(z/q)^s and rho=-eta H(w)/c in Z_2.
  For J=hm>=0 define rho_J=-eta/c sum_(j>=0)q^(-phi(j))w^j q^(-(j-J)_+),
  T_J=sum_(j<J)q^(-phi(j))w^j, z=w q^(-m), C=(q/z)^h,
  B=(1-C)T_J-C q^(-phi(J))w^J R(z), b=-eta B/c,
  and D=2^(J+3h)c^(phi(J)+J-m). Then rho_J=C rho+b,
  DC and Db are integers, and v2(DC)=0.
  If two integer affine forms a_i+v_i X have nonzero coefficient
  determinant, total coefficient 1-norm <=2^H0 and values in 2^V Z_2
  at rho, the integer forms D(C a_i-b v_i+v_i M) have nonzero
  determinant, values in 2^V Z_2 at rho_J, and total norm at most
  2^(H0+(log2 c)J^2/(2h)+O_(h,c)(J+1)), uniformly in the two forms,
  J and eta. This is a conditional transfer bound and supplies no
  base pair of any prescribed height or precision.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:30:00Z
updated: 2026-10-27T02:41:47Z
---

# theory/g1_tower/L3296_permanent_defect_transfer

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3296_permanent_defect_transfer/_proof|_proof]]: A phase-block split and one functional equation give the exact bank
change; an explicit denominator pays the full prefix and tail.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains
the finite prefix and every denominator. No independent examination
is recorded. The [shared evidence](../../../research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/evidence/_index.md)
checks 64 sign/multiplier/phase/defect substitutions against a direct
sum for the defect bank. It also reconstructs actual finite escaping
images after joint normalization, without inferring cofinal height.

A base saving delta*n^2, if supplied, survives fixed J or J=o(n).
It also survives J<=theta*n when
delta>(log2 c)theta^2/(2h). These are conditional consequences.
The banks for different J need not be the bank of one integer orbit.
If an actual integer agrees with a model bank only modulo 2^A, the
transferred integer forms have usable precision only min(A,V).

**Controls and integrality.** The identity holds for c=5 and both
signs. The affine substitution is invertible and preserves root
multiplicity; scalar clearing removes no root. In particular it sends
an original-coordinate root 1 to C+b. The seed-seven exit's own
coordinate M=1 remains a root when its own tape is used; this claim
does not identify that tape with a ramp. Integrality is required only
when a future nonzero affine value is compared with its ordinary size.

## Roadmap

[[theory/g1_tower/L3295_adjacent_pade_image/_index|L3295]] supplies
a specific source of affine pairs whose cofinal height remains open.
The [[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/_index|adjacent-image argument]]
keeps the passing late-defect witnesses and the separate selection
problem for irregular H1 words, multiple defects and shallow bursts.
