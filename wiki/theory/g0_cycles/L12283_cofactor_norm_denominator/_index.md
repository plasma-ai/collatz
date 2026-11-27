---
name: theory/g0_cycles/L12283_cofactor_norm_denominator
desc: "Cofactor and component norms have source-denominator bounds without coprimality assumptions."
tags: []
sources: []
id: L12283
statement: >-
  Let mu be 3 or 5, c a nonzero odd integer and w a positive exponent
  word with positive length K and total A. Put f=X^K-2^A, D=2^A-mu^K,
  S_c(X)=c*sum_j 2^B_j*X^(K-1-j), and let T be its closed cofactor
  from L12281. Set g=gcd(|D|,S_c(mu)) and q=|D|/g. For every
  P in Z[X], q*N_f(T-P) is integral, where N_f is the determinant norm
  of Q[X]/(f). For every monic nonconstant integer factor h of f,
  q_h*N_h(T-P) is integral, where q_h=|h(mu)|/gcd(|h(mu)|,S_c(mu)).
  Each nonzero norm has complete native ratio in (1/q)Z_{>0},
  respectively (1/q_h)Z_{>0}, after removing its powers of 2 and mu.
  No irreducibility or coprime-total hypothesis is required.
status: proved
tier: 0
depends_on: [L12281]
created: 2026-10-29T14:40:00Z
updated: 2026-10-29T14:51:49Z
---

# theory/g0_cycles/L12283_cofactor_norm_denominator

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12283_cofactor_norm_denominator/_proof|_proof]]: Cofactor and component norms have source-denominator bounds without coprimality assumptions.

***

Author-recorded, tier 0. The [proof](_proof.md) uses
[[theory/g0_cycles/L12281_closed_cofactor_scope/_index|the closing identity]].
It supplies no uniform strict height for an ordinary positive source.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/affine_row_norms/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/component_selection|The
component construction]] retains exact examples and clearing charges.

## Roadmap

The stated interface has no open obligation at author standing. The
[[research/g0_cycles/cyclic_lag_minors/affine_row_norms/_index|source-wide
sketch]] leaves selection and strict paid height open.
