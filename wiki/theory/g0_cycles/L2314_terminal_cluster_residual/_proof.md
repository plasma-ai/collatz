---
name: theory/g0_cycles/L2314_terminal_cluster_residual/_proof
desc: "A terminal cluster is either a nonstrict source-state multiple or has an explicit closing-row valuation residual."
tags: []
sources: []
created: 2026-10-27T14:23:44Z
updated: 2026-10-27T14:23:44Z
---

# theory/g0_cycles/L2314_terminal_cluster_residual/_proof

Use the literal-source, norm, and original-coefficient conventions in [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/_index|the block-completion formulation]].

## The terminal residual

Collapse a member on the last ell rows before the closing state Y as

```text
Z=(a*Y+b)/3^ell,   a,b integers.
```

The closing row 3Y+1=2^D*X0 gives exactly

```text
Z=[a*2^D*X0+R]/3^(ell+1),   R=3b-a.
```

If R=0, then either Z=0 or

```text
N(Z)=strip23(a)*X0 >= X0 > 1.
```

Here X0 is a two- and three-adic unit, and a/3^(ell+1) has denominator supported on the permitted primes. This is where multiplier three is essential. A forced large two-valuation in this branch is harmless; it must not be modeled as a rare event.

If R!=0 and a=0, the equality v2(Z)=v2(R) is automatic. If R!=0, a!=0 and D+v2(a)>v2(R), the same equality holds. For coefficient supremum M_c and C labels, internal exponents at most two give

```text
|a|,|b| <= M_c*C*4^ell,
|R| <= 4*M_c*C*4^ell.
```

Thus D>log2(4*M_c*C)+2*ell ensures this valuation equality for every nonzero R. Short-window original coefficients make this an explicit bound linear in ell.

There are simple nonzero root-zero forms outside the original multiplier bound. On terminal word 12,

```text
6*x0-7*x1+x2=-(3*x2+1),
```

and on terminal word 21,

```text
3*x0-10*x1+7*x2=3*x2+1.
```

At the closing row their norms are exactly the initial state, not strict. Both are replayed. The terminal test also enumerates 160 canonical and 11760 bounded presentations on the last six labels of eight independently specified 306-state block sources. There are 72 zero vectors, two further formal zeros, and 11846 nonzero residuals. The exact valuation equality holds for all 11846; the largest residual two-valuation is twelve. None of these terminal members is strict. No original nonzero R=0 member occurred in this finite test; the theorem does not require one to occur.

This repairs the terminal single-cluster boundary. It does not yet prove the corresponding exclusion or probability bound for arbitrary mixed support at that boundary.

## Verification and controls

This is a complete author-recorded argument for the stated restricted claim. The [[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/evidence/_index|shared replay]] specifies each finite test, retains its input words, and checks the four literal integer controls. No finite sample is used as an induction or a global exclusion.
