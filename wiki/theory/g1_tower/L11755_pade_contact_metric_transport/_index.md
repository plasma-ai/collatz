---
name: theory/g1_tower/L11755_pade_contact_metric_transport
desc: "Full integer Pad\u00e9 coordinates and a uniform symbol bound reduce paid contact separation to two explicit size estimates."
tags: []
sources: []
id: L11755
statement: |
  Let T=2c+1, let G in Z[X] have degree<T, and set K_n={(Q,R) in Z[X]^2: deg Q<=n, deg R<n, X^T divides QG-R}, with the Euclidean norm of every coefficient. Suppose K_c=0 and let U_1,U_2 be a Z-basis of K_(c+1). Then delta=(Q_1 R_2-Q_2 R_1)/X^T is a nonzero integer constant. For b>=1, K_(c+b) is integrally isomorphic to N_b={(F,J) in Z[X]^2: deg F,deg J<b, F U_1+J U_2=0 coefficientwise modulo delta}, by U -> (Delta(U,U_2),-Delta(U,U_1)); reconstruction is U=(F U_1+J U_2)/delta. For t>0, sigma_t^2=max_|z|=1 tr([U_1(z),U_2(z)/t]^*[U_1(z),U_2(z)/t]) satisfies |(F,tJ)|/(t sigma_t)<=||U||<=sigma_t |(F,tJ)|/|delta|, and sigma_t^2<=(c+2)(||U_1||^2+||U_2||^2/t^2). The same estimates hold for unequal coordinate lengths from a reduced rational polynomial basis, with c+2 replaced by 1+maximal basis grade.
  For the trace source and h=c+2k+21 of L11745, along any unbounded set where normality holds, choose a Gauss-reduced basis and t=||U_2||/||U_1||. If log2(covol(K_(c+1))/|delta|)=o(kT) and lambda_(2b)(N_b^(t))<=covol(N_b^(t))^(1/(2b)) 2^o(kT), then for each nonzero rational clock K_h contains two full integer contacts of log norm o(kT) with independent evaluations at that clock. It also suffices to replace b by any C'(k) tending to infinity with 1<=C'<=b, under the same normality and distortion assumptions and balance at that shorter grade. These antecedents are unproved.
  For any integer source, the top images T_n={(q_n,r_(n-1)):U in K_n} satisfy K_(n+1)=K_n+XK_n iff T_(n+1)=T_n. For an odd-coefficient source and 1<=n<T, T_n lies in {(x,y):x=y mod2}. Thus T_(c+2) equal to that parity lattice implies block generation through every grade n<T, and stability of the homogeneous integer evaluation image at a coprime rational clock. At a clock A/B with gcd(A,B)=1, a nonzero integer cross polynomial Delta having that root must satisfy A|Delta(0) and B|lc(Delta).
status: proved
tier: 0
depends_on: [L11743, L11745, L10759]
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:37:15Z
---

# theory/g1_tower/L11755_pade_contact_metric_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L11755_pade_contact_metric_transport/_proof|_proof]]: Full integer Padé coordinates and a uniform symbol bound reduce paid contact separation to two explicit size estimates.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) covers the stated scope. No independent examination is claimed.

**Dependency roles.** [[theory/g1_tower/L11743_two_window_contact_grade/_index|L11743]] bounds the two possible minimal grades; [[theory/g1_tower/L11745_one_flip_partner_defect/_index|L11745]] bounds the full contact covolume; [[theory/g1_tower/L10759_bounded_contact_defect/_index|L10759]] supplies the full rational module and evaluation rank.

The [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/_index|shared argument places this result in the calibrated separation sketch]] and keeps all unproved implications explicit.

## Roadmap

Prove a source-specific distortion estimate and full congruence-lattice balance. Normality alone and stability of the integer evaluation image do not supply either size estimate.

**How to verify.** Read the complete argument and the [[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/_index|exact evidence coverage and limitations]]. From the repository root run `uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/main.py`. Finite checks do not certify a cofinal bound.
