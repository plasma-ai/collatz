---
name: theory/g2_divergence/L13588_multiblock_l2_h1_start_count/evidence
desc: |
  Pure-Python evidence for L13588: 100-digit Decimal certification of s*,
  (5/7) s*, 2 s* - 1, beta_0, and (4 s* - 3/5)/3; exact checks of Terras's
  bijection, the R(w)/2^L two-half decomposition, and the Fejer kernel; and
  ideal sawtooth Q-margins for M = 2..20.
tags: []
sources: []
created: 2026-12-07T09:10:00Z
updated: 2026-12-07T09:24:43Z
---

# theory/g2_divergence/L13588_multiblock_l2_h1_start_count/evidence

[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|..]]

[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13588_multiblock_l2_h1_start_count/evidence/main.py

## Checks performed

1. **100-digit Decimal constants:** Certifies $\alpha=\log_2 3$, $p$,
   $q$, $s^*$, $\frac{5}{7}s^*$, $2s^*-1$, the four-piece separate-moment
   limit $(4s^*-3/5)/3$, and the unique root $\beta_0\in(0.32999539,0.32999540)$
   of $(1-\beta)H_2((p-\beta)/(1-\beta))/(1+\beta)=1/2$.
2. **Terras's bijection and affine identity:** Exhaustively checks
   Lemma 1.1 on all $2^L$ residues for $L\in\{1,\dots,10\}$.
3. **Two-half decomposition of $R(w)/2^L$:** Verifies exact equality of
   $R(w)/2^L$ and $\gamma_0-\theta_1 C(I_1)-\theta_2 C(I_2)\pmod 1$ across
   random multi-block profile pairs.
4. **Fejér kernel and Parseval identities:** Checks the nonnegativity,
   diagonal value $K_{H_0}(0)=H_0$, arc lower bound
   $K_{H_0}(x)\ge H_0/4$ on $[0,1/(6H_0)]$, and $1+\pi^2/12<2$.
5. **Sawtooth margins ($M=2,\dots,20$):** Verifies positive ideal $P_3$
   and $Q$ margins on both halves for every cell count $M\in\{2,\dots,20\}$
   (confirming the minimum ideal $Q$-margin on $I_1$ exceeds $0.563 B$ at
   $M=3$).
