---
name: theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/evidence
desc: |
  Pure-Python evidence for L13591: 100-digit Decimal certification of
  gamma_shift(0), gamma_shift(9/1000), gamma_shift(8/1000), s_c, E_2(54/100),
  monotonicity inequalities, the exponential-weight mismatch identity, and
  concrete modular reductions of Cases 1-4 on sample width-8 passes.
tags: []
sources: []
created: 2026-12-07T09:24:43Z
updated: 2026-12-09T06:13:26Z
---

# theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/evidence

[[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/_index|..]]

[[theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13591_width8_shifted_agreement_pass_count/evidence/main.py

## Checks performed

1. **100-digit Decimal shifted-agreement exponents:** Certifies
   $s_c(0)=1/3$, $\gamma_{\mathrm{shift}}(0)\in(0.47670248,0.47670249)<1/2$,
   $s_c(9/1000)\in(0.34923653,0.34923654)$,
   $\gamma_{\mathrm{shift}}(9/1000)\in(0.49944576,0.49944577)<1/2$,
   $E_2(54/100,9/1000)\in(0.433039,0.433040)<\gamma_{\mathrm{shift}}(9/1000)$,
   and $\gamma_{\mathrm{shift}}(8/1000)\in(0.49733903,0.49733904)<1/2$,
   plus the monotonicity checks $h>c(\rho)$ and $(h+c(\rho))/\alpha<2$.
2. **Exponential-weight mismatch identity:** Verifies
   $t_w^{-\rho}(1+2t_w)=2^{H_2(\rho)+\rho}$ for $t_w=\rho/(2(1-\rho))$
   and checks exact tree-count dominance over small lengths.
3. **Exact modular reductions in Cases 1–4:** Constructs concrete legal
   width-8 passes at $n=10$ and $n=12$ and verifies verbatim that the
   record intervals of Cases 1–4 determine $U\bmod 2^{A_p^-}$,
   $w\bmod 2^{A_{p+t}^+}$, $V\bmod 3^{n-t}$, and
   $w\bmod (3^{n-u}2^{A_{n-u}^+})$.
4. **Difference-vector identities of clause (a):** Verifies
   $X_1-X_0=P\,dC$, $X_2-X_1=D_-\,dF$, and the $2$-adic and $3$-adic
   divisibilities of $(X_0,X_1,X_2)$ across random modular triples.
