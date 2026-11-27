---
name: theory/models_computation/pair_trace/L7778_realizer_harmonic_transport
desc: "Reciprocal realizers give an exact signed residue hierarchy, a decaying harmonic boundary, and a higher-pole supersolution; the signed root bound remains open."
tags: []
sources: []
id: L7778
statement: |
  For integers n>=0 and positive shortcut Collatz sources set
  x_n=T^n(m), lambda_n=3^{o_n}/2^n,
  theta_n=x_n/lambda_n, h_n=lambda_n^{1/4}/theta_n and
  B_n=sum_{1<=m<2^n}h_n(m). Put a=(3/2)^{1/4}, b=2^{-1/4},
  kappa=(a+b)/2, beta=b/2 and gamma=3a/2. For q=3^j, j>=1,
  and 0<=r<q, the naturally ordered series
  D_n(r,q)=sum_{m>=1}(1_{m=r mod q}-1/q)h_n(m) converges.
  On these states define E(r,q)=(2^{-1}r mod q,q),
  O(r,q)=(2^{-1}(3r+1) mod 3q,3q), and KF=beta F(E)+gamma F(O).
  Let d_n=D_n(2,3), P_0=0 and P_{n+1}=kappa P_n+d_n.
  Then D_{n+1}(r,q)=KD_n(r,q)-(gamma/q)d_n and
  P_{n+1}=beta P_n+(K^nD_0)(2,3).
  With U(u)=sum_{k>=1}u/[k(k+u)], L(u)=1/u-U(u), and r*=r for
  r>0, r*=q for r=0, D_0(r,q)=[L(r*/q)-log q]/q.
  For V_n=2^{-n}sum_{1<=m<2^n}lambda_n(m)^{1/4}L(theta_n(m)/2^n),
  0<=B_n-V_n<=kappa^n and
  V_n=gamma P_n+(a log 3/2)n kappa^{n-1}, with the last term zero at n=0.
  On nonzero states put J(r,q)=1/r and R(r,q)=[log q+U(r/q)]/q.
  Then 0<=K^nR(r,q)<=[(log q+1)kappa^n+
  n(gamma/3)kappa^{n-1}log 3]/q, and
  (K^nJ)(2,3)=sum_{1<=m<3*2^n, m=2 mod 3}h_n(m).
  Also W(r,q)=r^{-5/4}+7q^{-5/4} satisfies KW<=W.
  Conditional on L6000, sup_n(K^nD_0)(2,3)<infinity implies L529.
  Neither this root bound nor a bound for K^nJ is asserted.
status: proved
tier: 0
lean: Collatz.L7778.claim
depends_on: [L6000, L529]
created: 2026-10-27T21:48:57Z
updated: 2026-11-23T16:45:28Z
---

# theory/models_computation/pair_trace/L7778_realizer_harmonic_transport

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_proof|_proof]]: Exact realizer lifts, harmonic finite parts, residue feedback, and the higher-pole estimate, with the conditional fixed-source consumer.

***

**Dependency roles.**
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the carry on a hypothetical divergent positive orbit]]
only in the final conditional implication. The exact transport, harmonic
completion, pole interpretation and higher-pole estimate are elementary and
independent of that premise. The [proof](_proof.md) derives each identity,
including the infinite-tail and zero-residue terms.

The [[research/spine_potential/fixed_source_phase_discrepancy/realizer_harmonic|research argument]]
couples the realizer to the original Fourier source kernel. It retains the
local-triple and finite-residue counterexamples, the unsuccessful higher-pole
upgrade, and the open signed root estimate. The latter is sufficient for the
whole no-divergence target, with no claim of strict weakening or necessity.

## Verification

Author-recorded, tier 0. No independent review is asserted. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared finite evidence]]
checks exact rational lift identities and the pole interpretation through
depth twelve, and certifies $(K^nD_0)(2,3)<0$ for $0\le n\le12$ by rational
intervals with a proved infinite-tail bound. Floating evaluations of the
harmonic hierarchy are separate diagnostics. Neither finite coverage nor the
higher-pole estimate proves the missing all-depth root bound.

The declaration named in the `lean:` field, `Collatz.L7778.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the card stays author-recorded (tier 0). The Lean statement takes the
L6000 statement as the hypothesis of the conditional implication and states
its conclusion as the L529 statement, so the Lean formalization imports the
statement modules of both claims.

## Roadmap

Control the signed root values without replacing them by an unbounded absolute
pole norm. The recorded higher-pole supersolution leaves an unbounded
$r^{1/4}$ factor when used for the required pole $1/r$.
