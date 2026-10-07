---
name: theory/g0_cycles/L723_conditional_alpha_survival_bound/_proof
desc: |
  Author proof of L723, with explicit definitions and premise scope.
tags: []
sources: []
created: 2026-09-13T08:08:00Z
updated: 2026-10-07T20:18:51Z
---

# theory/g0_cycles/L723_conditional_alpha_survival_bound/_proof

***

Put q=2/3, D_0=0, D_j=delta_1+...+delta_j and
E_j=h_0+...+h_(j-1). For nu>=1 define

```text
alpha_nu=sum_(j=0)^(nu-1)2^D_j(2^delta_(j+1)-1)q^E_(j+1).
```

Assume precisely the independent geometric law in
[[theory/g0_cycles/L620_corner_crossing_survival_density/_index|L620(C), at author tier 0]]: each h_i and delta_j is
positive with mass 2^-k at k. No other clause of L620 is consumed.
Here h_0 = E_1 = j_1 - r is L620's 1 + g, whose law
P(g = k) = 2^-(k+1) (k >= 0) is that geometric law; h_i for i >= 1
are L620's inter-crossing runs.


The last term in alpha gives

    alpha_nu >= 2^D_(nu-1) q^E_nu.

On the event `alpha_nu<=1`, the inverse square root of the right side
is at least one. Markov's inequality and independence therefore give,
for every `nu>=1`,

    sigma_nu = Pr[alpha_nu<=1]
      <= E[2^(-D_(nu-1)/2) (3/2)^(E_nu/2)]
       = A^(nu-1) B^nu
       = B rho^(nu-1),

where the two geometric series are

    A = E[2^(-delta/2)] = 1/(2 sqrt(2)-1),
    B = E[(3/2)^(h/2)] = sqrt(3)/(2 sqrt(2)-sqrt(3)),
    rho = A B.

Both moments are finite. Moreover `rho<1` is equivalent to
`sqrt(6)+sqrt(2)<4`; squaring reduces this to `sqrt(3)<2`.
An entirely rational bound follows from

    1547^2 < 2*1094^2,    3*129^2 < 2*158^2:
    A < 547/1000,         B < 79/50,
    sigma_nu <= min(1, (79/50) (43213/50000)^(nu-1)).

Consequently `sigma_nu` tends to zero exponentially, conditional on the
phase law. Since alpha increases, continuity of probability on decreasing
events proves that alpha eventually exceeds one for Haar-almost every
phase. This is an upper bound on survival. It supplies neither a matching
lower bound nor the exact asymptotic exponent; it does not establish the
recorded heuristic value `0.2113` as that exponent.
