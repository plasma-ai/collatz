---
name: theory/g2_divergence/L4354_weighted_source_filter_deflation/_proof
title: "Proof: Weighted cost of dividing a source filter"
desc: "Repeated division by 128X-243 has an explicit binomial weighted cost, but source-free images can still lie on the fixed seed's zero line."
tags: []
sources: []
created: 2026-10-26T13:11:02Z
updated: 2026-10-26T13:11:02Z
---

# Proof: Weighted cost of dividing a source filter

***

The formal power-series inverse gives, for i<=n-k,

```text
beta_i=(-p)^(-k) sum_(j<=i) binom(k+i-j-1,k-1)(q/p)^(i-j)gamma_j.
```

Multiply absolute values by r^i and sum. For a fixed j the coefficient
sum is at most
`sum_(l=0)^(n-k-j)binom(k+l-1,k-1)=binom(n-j,k)<=binom(n,k)`.
This proves the first bound; the binomial theorem gives the second.

Here is the integral column assertion, including its needed smallness
hypothesis. For one division write `gamma=(qX-p)beta`. Integral
divisibility by this primitive linear polynomial follows from Gauss's
lemma if it was first identified over Q. The inverse geometric series
at weight one gives `sum|beta_i|<=sum|gamma_i|/(p-q)`.

Put `a_s=sum beta_i epsilon_(i+s)` and R=p-q=115. The constant-column
relation says `q a_(s+1)-p a_s=t` for s<m. Thus
`w_s=R a_s+t` satisfies `q w_(s+1)=p w_s`, so q^m divides w_0.
Also `|t|<=sum|gamma_i|` and
`|w_0|<=R sum|beta_i|+|t|<=2 sum|gamma_i|<q^m`.
Hence w_0=0, every a_s=-t/R for 0<=s<=m, and this common value is
integral. One column is gained and one degree lost. Iteration is legal
because the l1 norm decreases by at least R at each division while
the available power of q increases. It gives the stated result.

For `W_y=U_r(gamma)+|t|`, the quotient constant has weight
`|t|/R^k`; consequently the total weighted cost is bounded by the
larger of `binom(n,k)/p^k` and `R^(-k)`, and in particular by
`(1+1/p)^n`. This preserves a useful sufficient exponential estimate,
but is not a strict contraction claim at every n,k.

The source filter `(243,-371,128)=(128X-243)(X-1)` divides to a
repetition. Before division its value is an even-digit difference,
which can vanish identically on the selected columns. After division
one still needs a nonzero evaluation and the complete original-seed
pullback. The retained source-free legal zero-line fixture has
`128^12 gamma(243/128)=1` and primitive pair `(1,-v_0)`.
Thus absence of a source factor does not remove the seed's zero line.
