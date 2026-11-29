---
name: theory/models_computation/L11198_paired_quadratic_conductor
title: "Complete paired Thue source and its exact conductor"
desc: "Pairing consecutive deposits keeps the original source, exposes an untwisted odd recurrence and gives exact local kernel prices."
tags: []
sources: []
id: L11198
statement: |
  Use L11178 with the actual Thue bits epsilon_k=popcount(k) mod 2.
  Put Q=q^4, zeta_k=(-1)^epsilon_k, alpha_i=r*q*z_i^2,
  beta_i=q^2*alpha_i, g_k=(f_(2k)+f_(2k+1))/Q^binom(k,2),
  b_k=f_(2k+1)/Q^binom(k,2). Then
  g_k=sum_i c_i[(5+zeta_k)alpha_i^k/6+r*z_i*beta_i^k],
  b_k=sum_i c_i*r*z_i*beta_i^k, and
  b_(k+2)=(beta0+beta1)b_(k+1)-beta0*beta1*b_k.
  Let n>=1,d>=n+1,J>=0, Gamma'=ker_Z(Q^(tj)g_(J+t+j))_(t<n,j<=d),
  W'_j=Q^(-binom(j,2)-Jj), U'=sum_j W'_j lambda_j,
  V'=sum_j W'_j lambda_j H_(2(J+j)). Gamma' has rank d+1-n;
  its n-th coordinate ideal is odd. With
  nu'=40[binom(J+n,2)+binom(n,2)]+87(J+2n)
       +(n+1)epsilon_(J+n)-n*epsilon_(J+n-1),
  v2(SU'-V')>=nu', with equality exactly when lambda_n is odd.
  The exact common denominator of (27U',35U'+cV') on Gamma' is
  2^D2'*3^D3', where D2'=40[binom(d,2)+Jd] and
  D3'=32binom(J,2)+53(J+d-n-1)+53. This image has rational rank two.
status: proved
tier: 0
lean: Collatz.L11198.claim
depends_on: [L11178]
created: 2026-10-29T00:00:00Z
updated: 2026-11-25T01:24:40Z
---

# Complete paired Thue source and its exact conductor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11198_paired_quadratic_conductor/_proof|_proof]]: Exact Thue decimation gives two different local dominant halves and strict determinant assignment minima.

***

**Standing.** Author-recorded, tier 0. The declaration named in the `lean:`
field, `Collatz.L11198.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the card stays author-recorded (tier 0). The Lean
proof uses the Lean modules of L11178 for its deposit valuations and its
summation and determinant lemmas. All constants and the original
S, xi=-(35+cS)/27 are those of
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete source definition and its individual deposit valuations]].
The [[theory/models_computation/L11198_paired_quadratic_conductor/_proof|proof]]
retains both original exponential components and every odd deposit.

For functional use define G(X)=sum_k Q^binom(k,2)g_k X^k. Then G(1)=S
in Q_2, while its real value is the real sum of those same deposits;
the two embeddings are not identified. The odd generating function is
B(X)=sum_k Q^binom(k,2)b_k X^k. Its second-order equation does not
identify the different complete values G(Q^j) with G(1).

**Integrality and controls.** An arithmetic consumer first takes lambda
in the integral kernel, then clears the entire original pair and divides
its individual content. The primitive valuation bound is
nu'+11+v2(D)-v2(g), with D and g computed for that full pair.
No uniform affordable vector is supplied. A fixed positive integer profile
control retains both local valuation profiles but fails the actual odd
recurrence. The signed and quinary native cycles lack a proved representation
by this growing quadratic Thue clock; they are not excluded here.

**How to verify.** Read the proof. The shared evidence with `--part structural`
checks the identities, grouped witnesses and exact common denominators,
including J=0 boundary cases. The `--part paired_images` check replays
the full-price correction images discussed in
[[research/models_computation/source_arithmetic_tools/mahler/paired_corrections|the paired correction construction]].

## Roadmap

The paired identities, conductor and denominators are proved. Uniform
useful height, nonlinear value specialization and native transfer remain open.
