---
name: theory/models_computation/L9236_dyadic_logarithm_pade_bound
title: "An exact 2-adic logarithm Padé bound"
desc: "Exact Padé valuations and elementary height bounds prove irrationality of log(9) but do not supply the required eta estimate."
tags: []
sources: []
id: "L9236"
statement: "For n=2^k>=2, define Q_n(x)=sum_(j=0)^n binom(n,j)^2(1+x)^j, let P_n be the degree-n truncation of Q_n(x)log(1+x) as a formal series, and D_n=lcm(1,...,n). Then D_n P_n has integer coefficients, D_n<=4^(n-1), Q_n(8)<=16^n, and v2(D_n[Q_n(8)log(9)-P_n(8)])=6n+k+2. Consequently the 2-adic number log(9) is irrational. This supplies no asserted approximation measure for the even root eta of 3^(eta+3)log(9)/8=-1."
status: "proved"
depends_on: []
tier: 0
created: 2026-10-28T03:46:30Z
updated: 2026-10-28T03:46:30Z
---

# An exact 2-adic logarithm Padé bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9236_dyadic_logarithm_pade_bound/_proof|_proof]]: Formal remainder identity, a unique minimal 2-adic term and a real height comparison.

***

Here \(\log(9)\) denotes the 2-adic logarithm in the valuation
identity; the real logarithm is used only to bound the rational polynomial
values \(P_n(8)\). Those two logarithms are not identified with each other.
The proposition gives no transcendence result and no irrationality result for
\(\eta\). It excludes an ordinary integer value of \(\eta\), but does not
bound its approximation by large integers.

**Standing.** Author-recorded proof, tier 0. No independent verification or formal proof is claimed.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/evidence/_index|shared evidence page]] specifies the finite checks
and their limits. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/evidence/main.py
```

## Roadmap

The stated proposition is proved at author-recorded standing. The
[[research/cofactor_approximation/_index|conditional convergence sketch]] keeps its approximation,
actual-cofactor transport and universal occurrence obligations separate.
