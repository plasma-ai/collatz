---
name: theory/g2_divergence/L809_principal_block_certificate
title: A qualified pulse window with a two-term certificate
desc: |
  L809: an actual low-collision jump has a whole short principal
  sum-zero space whose first discrepancy is 256. Two terms nevertheless
  certify noncancellation on the same source. The prefix admits a
  computable aperiodic bounded-score continuation.
tags: []
sources: []
id: L809
statement: |
  Put beta=log_2(243/128), alpha=128/243, r=186916 and N=560749.
  There is a computable aperiodic sign sequence (a_j)_(j>=0) with
  bounded scores 7R-beta(i+k) over every signed agreement
  a_(i+t)=sigma a_(i+k+t), 0<=t<R, i,k,R>=1, sigma in {-1,1}.
  Write F=sum a_j X^j, g_j=a_j-a_(j-1) for j>=2,
  M_r[i,k]=a_(2r+1+i-k) for 0<=i<r, 0<=k<=2r, and
  S0={q in Q[X]: deg q<=2r, M_r q=0, q(1)=0}.
  Over F_23 the first 2r-2 and 2r-1 terms of g have linear
  complexities r-1 and r respectively, so the actual jump at
  N1=373830 gives ceil((N1+1)/2)=r. The ranks of M_r and
  [M_r;ones] over the same field are r and r+1. Over the complete
  domain i+k+R-1<=3r one has 250E_r<23912<25r, where E_r
  is the maximum signed-agreement score. The entire rational
  space S0 equals G Q[X]_(degree<=r-1), where G is primitive
  integral, G(0)=1, G(1)=0, deg G=r+1, and its r shifts have
  coefficient infinity norm at most2^r. Moreover [GF]_j=0 for
  r+1<=j<N, [GF]_N=256, and [GF]_(N+1)=32512. Thus the first
  later discrepancy is divisible by256, but the two-term numerator
  243[GF]_N+128[GF]_(N+1)=4223744 has 2-adic valuation8<15.
  If the 2-adic sum F_2=sum a_j alpha^j is rational u/v with
  integers u,v and v!=0, then |u|+(243/115)|v|>2^2428577.
  These are statements at one level of one source; no unbounded
  occurrence, eventual-guard failure, or universal two-term bound
  is asserted.
status: proved
tier: 0
depends_on: [L806]
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T10:00:23Z
---

# A qualified pulse window with a two-term certificate

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L809_principal_block_certificate/_proof|_proof]]: Disjoint periodic pulses give a genuine sign prefix and an actual full principal space.
The first discrepancy fails the one-term guard, while two terms certify noncancellation.

[[theory/g2_divergence/L809_principal_block_certificate/bounded_score_extension|bounded_score_extension]]: Conditional probabilities give an aperiodic bounded-score extension of every finite sign prefix.

[[theory/g2_divergence/L809_principal_block_certificate/evidence/_index|evidence/]]: Reconstruct all signs, certify the whole convolution interval and moment cofactor,
and scan the complete signed-collision domain before checking the finite-block margin.

[[theory/g2_divergence/L809_principal_block_certificate/moment_certificate|moment_certificate]]: Distinct nonzero pole weights and one polynomial inverse coefficient prove the two adjacent moment ranks.

***

**Standing.** Author proof and exact evidence by Plasma AI, tier 0.
The [proof](_proof.md) includes the finite-block replacement for the
one-term sufficient guard, supported by the [moment-rank argument](moment_certificate.md)
and the [bounded-score continuation](bounded_score_extension.md).
No independent verification is recorded.

**Dependency roles.**
[[theory/g2_divergence/L806_primitive_factor_first_failure/_index|L806
supplies the primitive-factor height estimate and integer rational peel]].
The block valuation argument replaces only its sufficient noncancellation
input; L806's conditional assertion is not refuted.

The example uses the actual whole sum-zero space, a supplied bounded
spanning family, and the same prime for the actual jump and both ranks.
It rules out an all-level inference of the one-term guard from those
hypotheses. Its two-term repair preserves the polynomial, selected level
and source and adds no multiplier height. The eventual low-score
continuation does not imply any further principal-space occurrences.

**How to verify.** Read the three proof pages and the complete-domain
argument in [evidence](evidence/_index.md). From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L809_principal_block_certificate/evidence/main.py
```

The full check reconstructs the retained literal periods and phase,
certifies every prefix convolution coefficient, verifies the same-prime
moment cofactor, scans all signed comparisons, and checks the valuation
margin. The computable infinite continuation is proved, not simulated.

## Roadmap

The finite claim is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/integrated_selector_sketch/_index|combined
selector sketch]] retains unbounded principal-space occurrence and a
source-conditioned noncancellation supplier. No P5 or L528 conclusion
is claimed.
