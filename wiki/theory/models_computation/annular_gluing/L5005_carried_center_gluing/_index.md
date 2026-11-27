---
name: theory/models_computation/annular_gluing/L5005_carried_center_gluing
title: "Carried-center block envelopes glue across returns"
desc: "The pointwise-finite carried-center repair fails on the exact annular return 41 to 47."
tags: []
sources: []
id: "L5005"
statement: "For S(n)=(3n+1)/2^v2(3n+1), let R(n,c)=v2(n+c)-log2(c+1)+log2(3)v3(c+1). For positive odd n>1 follow its initial run of valuation-2 steps and first following non-2 step, of length ell(n), and let G(n) be the supremum over positive odd center magnitudes c_i satisfying c_(i+1)=(3c_i-1)/2^v2(3S^i(n)+1) along this entire word, of min_(0<=i<=ell(n)) [i+R(S^i(n),c_i)]; put G(1)=0. For every first return p->q in one dyadic annulus of positive length l, G(p)>=l+G(q)."
status: "refuted"
depends_on: []
tier: 0
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Carried-center block envelopes glue across returns

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5005_carried_center_gluing/_refutation|_refutation]]: Author-recorded argument for L5005, with its hypotheses and limits explicit.

[[theory/models_computation/annular_gluing/L5005_carried_center_gluing/evidence/_index|evidence/]]: Exact finite witnesses and checks for L5005, delegated to the self-contained annular evidence implementation.

***

## Statement and refutation

For n>1 let (n_i)_(0<=i<=ell) be its initial run of valuation-2 steps
together with the first following step of valuation a!=2. Let C(n) consist
of positive odd centers c_0 such that c_i=(3c_(i-1)-1)/2^(a_(i-1)) is a
positive odd integer for every letter of this entire word. Define

\[
R(n,c)=v_2(n+c)-\log_2(c+1)+\log_2(3)v_3(c+1),
\qquad
G(n)=\sup_{c_0\in C(n)}\min_{0\le i\le\ell}(i+R(n_i,c_i)),
\]

and G(1)=0. This is pointwise finite, but the proposed claim that G pays
unit time on every first return to an annulus is false. The exact first
return 41->31->47 requires 16/13>=32 after exponentiating. Adding any
function of the annular index does not repair this return.

## Standing

Author-recorded, tier 0. No independent review or Lean proof is claimed.
The exact finite checks support the displayed witnesses and checked ranges;
the mathematical conclusion rests on the written argument.

## How to verify

Read the argument and run, from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5005_carried_center_gluing/evidence/main.py
```

The [[research/models_computation/annular_gluing/evidence/_index|shared evidence page]] states the exact coverage,
arithmetic, and limitations. A successful finite run does not promote the tier.

## Roadmap

The stated return inequality is refuted. The lower envelope is finite but
does not preserve the required boundary inequality. The
[[research/models_computation/annular_gluing/affine_exchange|coupled-form proposal]] permits paid exchanges of
centers and lies outside this specific refutation.
