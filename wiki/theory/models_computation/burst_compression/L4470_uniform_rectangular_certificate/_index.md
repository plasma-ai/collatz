---
name: theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate
title: "Uniform rectangular certificates with nonzero evaluation"
desc: "Counting and primitive factor removal give a nonzero paid pair for every binary perturbation; avoiding its source line remains open."
tags: []
sources: []
id: L4470
statement: |
  For every infinite binary sequence epsilon, put C_j=sum_{i<j} epsilon_i,
  q=8/9, z=128/243 and F(X)=sum_{j>=0} q^(j*(j-1)/2+C_j)*X^j.
  For n>=1 put M=8n, d=2n, E=68n^2+46n, V=120n^2+75n+7,
  S_n=(7n^3+3n^2+2n)/6, and B_n=((2n+1)^n*3^(2S_n))^(1/(n+1)).
  For every integral r=(r_0,...,r_d) with Q(X)=sum r_k*q^(kM)*X^k,
  P=[QF]_(degree<=M), and ord_0(QF-P)>=M+n+1, the numbers
  A=3^E*P(z), B=3^E*Q(z) are integers, max(abs(A),abs(B))<=5*||r||_infinity*3^E,
  and v2(B*F(z)-A)>=V at the two-adic place, allowing infinite valuation.
  There exists such an r with 0<||r||_infinity<=B_n and Q(z) nonzero.
  Moreover V-log2(5*B_n*3^E)>8n^2+2n. Dividing the full evaluated gcd of a nonzero pair
  cannot decrease this precision-minus-log-height saving.
status: proved
tier: 0
lean: Collatz.L4470.claim
depends_on: []
created: 2026-10-27T23:06:14Z
updated: 2026-11-10T01:57:08Z
---

# Uniform rectangular certificates with nonzero evaluation

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_proof|_proof]]: A rectangular integer kernel gives uniform quadratic coefficients, and primitive evaluation-factor division preserves the paid bound.

***

**Statement.** For every infinite binary sequence epsilon, put C_j=sum_{i<j} epsilon_i, q=8/9, z=128/243 and F(X)=sum_{j>=0} q^(j*(j-1)/2+C_j)*X^j. For n>=1 put M=8n, d=2n, E=68n^2+46n, V=120n^2+75n+7, S_n=(7n^3+3n^2+2n)/6, and B_n=((2n+1)^n*3^(2S_n))^(1/(n+1)). For every integral r=(r_0,...,r_d) with Q(X)=sum r_k*q^(kM)*X^k, P=[QF]_(degree<=M), and ord_0(QF-P)>=M+n+1, the numbers A=3^E*P(z), B=3^E*Q(z) are integers, max(abs(A),abs(B))<=5*||r||_infinity*3^E, and v2(B*F(z)-A)>=V at the two-adic place, allowing infinite valuation. There exists such an r with 0<||r||_infinity<=B_n and Q(z) nonzero. Moreover V-log2(5*B_n*3^E)>8n^2+2n. Dividing the full evaluated gcd of a nonzero pair cannot decrease this precision-minus-log-height saving.

**Current verification record.** The declaration named in the `lean:` field, `Collatz.L4470.claim`, exists in the Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no independent whole-statement fidelity audit of that declaration are retained, and the [complete argument](_proof.md) has no independent review, so the tier stays as recorded: author-recorded, tier 0.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/evidence/_index|exact finite checks]] retain the original local equations, full evaluated denominators and gcds, and the precise finite coverage. They do not independently verify the infinite arguments.

## Roadmap

The stated author argument has no unresolved step. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/_index|selection sketch]] identifies the separate short source-avoiding vector gap and the remaining implications toward L4465 and L528.
