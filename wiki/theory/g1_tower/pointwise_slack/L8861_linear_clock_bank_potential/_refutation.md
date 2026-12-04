---
name: theory/g1_tower/pointwise_slack/L8861_linear_clock_bank_potential/_refutation
desc: |
  Linear clock-debt and nonnegative log-bank potentials cannot bound every floor edge by a logarithmic clock price.
tags: []
sources: []
created: 2026-10-28T12:48:46Z
updated: 2026-10-28T12:48:46Z
---

# theory/g1_tower/pointwise_slack/L8861_linear_clock_bank_potential/_refutation

***

For every K>=2 put q=2^(K+1), D=K, C=1 and choose the least
nonnegative residue

```text
m=(2^K-1)3^(-K) modulo q.
```

This residue is positive and odd. If divisible by three, replace it by
m+q; the new source is prime to six and has the same residue. Let
n=(3^K m+1)/2^K. The defining congruence makes n an odd integer,
and its numerator is 1 modulo three, so n is prime to three. The floor
is automatic. Also n>m and the one-edge real envelope holds with c=1.

Write theta=log2 3-1. Then

```text
log2 n-log2 m=theta K+log2(1+1/(3^K m))<theta K+1.
```

The proposed left side is consequently greater than
(.99-.01theta)K-.01>.984K-.01, since theta<3/5. The right side is
at most A(1+log2(2K)): D-K=0 and the kappa term is nonpositive.
For every finite A,beta,kappa,h, sufficiently large K>=h contradicts
the inequality. This refutes the statement, not just a coefficient fit.

The full integer sources and terminals for K=40,100,300,1000 are
reconstructed by the shared checker. The A=2 failures use exact integer
powers. These are changing ordinary sources, and none of those four
examples meets the tested source/span ratio 100. They do not refute the
small-source supplier or the fixed-source infinite-path exclusion.

The [[research/spine_potential/pointwise_slack/spans|potential analysis]]
explains why summing the proposed inequality would have supplied the needed
source payment, and why a history-dependent arithmetic budget remains open.
