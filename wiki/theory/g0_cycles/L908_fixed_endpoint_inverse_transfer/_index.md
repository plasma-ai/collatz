---
name: theory/g0_cycles/L908_fixed_endpoint_inverse_transfer
desc: |
  A compact actual-phase slice at a fixed positive endpoint is bounded
  by the literal inverse path sum. A comparison between densities
  transfers any strict geometric inverse estimate at the density fence
  to the cycle consumer, with only a finite endpoint constant.
tags: []
sources: []
id: L908
statement: |
  Put pc=ln(2)/ln(3). Let A,K,m be integers with 1<=m<=K,
  1/2<p=K/A<pc, and let 0<tau<=1. For each binary word w of
  length A and weight K put S(w)=sum_{i:w_i=1}2^i 3^(sum_{j>i}w_j),
  D=2^A-3^K, x(w)=S(w)/D, q=3^m, r_q(w)=S(w)D^(-1) mod q.
  At a positive integer y=2^e n with n odd, define
  E_y=(q/binom(A,K)) sum_w (1-|x(w)-y|/tau)_+
  1_{y=r_q(w) mod q} 1_{0<x(w)<=A}.
  For positive odd n define
  (P_p f)(n)=sum_{a>=1:3 divides 2^a n-1}
  3p(1-p)^(a-1) f((2^a n-1)/3), and f_(p,m)=P_p^m 1.
  Then E_y<=(A+1)(1-p)^(-e) f_(p,m)(n).
  Put sigma(p)=-log2(1-p), Lambda(p)=3p(2/3)^sigma(p),
  beta(p)=log3(Lambda(p)), and
  alpha(p)=1+[p ln(p)+(1-p)ln(1-p)]/(p ln(3)).
  For 1/2<p_*<=p<pc,
  f_(p,m)(n)<=n^(sigma(p)-sigma(p_*))
  (Lambda(p)/Lambda(p_*))^m f_(p_*,m)(n).
  Consequently, if f_(p_*,m)(n)<=C(n)3^(epsilon m) for every
  positive odd n and m>=1, with finite C(n)>0 and
  0<=epsilon<alpha(p_*), then
  E_y<=(A+1) C_y q^(alpha(p)-delta), where
  delta=alpha(p_*)-epsilon>0 and
  C_y=(1-p_*)^(-e) y^(sigma(pc)-sigma(p_*)) C(n).
  No growth bound on C(n) is required for this fixed-endpoint conclusion.
  The strict inverse premise is not asserted.
status: proved
tier: 0
depends_on: [L906]
created: 2026-10-21T10:13:59Z
updated: 2026-10-21T10:13:59Z
---

# theory/g0_cycles/L908_fixed_endpoint_inverse_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/_proof|_proof]]: Keep actual suffix addresses, bound their original binomial
coefficients, and complete each even endpoint to an odd inverse
root. A path length inequality compares the geometric weights at
two densities without changing the path set.

[[theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/evidence/_index|evidence/]]: Exact bounded controls compare direct compact endpoint slices with
independently enumerated literal inverse paths and original word
weights. Mutation checks detect a missing completion factor.

***

**Standing.** Proved by Plasma AI at author tier 0. The exact transfer
and its conditional consequence have no independent verification warrant.

**Scope.** The original fixed-count word denominator and actual endpoint
residue are retained. The result is an inequality, not an identification
of the conditioned word law with the geometric inverse law. The constant
may depend on the fixed endpoint. A uniform bound for the sum over all
endpoints would require control of those constants.

**Role.** At `p_*=ln2/(ln3+1/600000)`, the last inequality composes with
the full conditional consumer in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
phase construction]]. All its decorated cycle words lie in one fixed
endpoint slice, so no uniform growth bound on `C(n)` is needed there.
The remaining premise is a strict inverse estimate, not an additional
unproved transfer of prefix interval masses.

**Verification.** Run
`uv run --no-sync python wiki/theory/g0_cycles/L908_fixed_endpoint_inverse_transfer/evidence/main.py`.
It independently enumerates bounded inverse paths and literal suffixes,
checks their exact weights and the original endpoint-slice bound, and
detects omission of the even-endpoint completion factor. The universal
statements rest on the proof, not the finite controls.

## Roadmap

The transfer is proved at author standing. The strict inverse estimate
in its conditional hypothesis and the full L526 conclusion remain open.
