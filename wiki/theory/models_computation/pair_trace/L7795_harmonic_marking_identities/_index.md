---
name: theory/models_computation/pair_trace/L7795_harmonic_marking_identities
desc: "Symmetric odd marks and an exact positive loss express the signed harmonic root value without dropping its logarithmic boundary."
tags: []
sources: []
id: L7795
statement: |
  Let E(r,q)=((r+q*1_{r odd})/2,q) and
  O(r,q)=((3r+1+3q*1_{r even})/2,3q) on 1<=r<q, q=3^j.
  Put U(t)=sum_{l>=1}t/[l(l+t)], L(t)=1/t-U(t),
  f(r,q)=L(r/q)-log q, and start at (2,3).
  For length-n words w, let o(w) count O, define
  A_{n,k}=sum_w binom(o(w),k)f(w(2,3)),
  M_{n,k}=A_{n,k}/[binom(n,k)2^{n-k}], and
  P_n(c)=sum_w c^{o(w)}f(w(2,3)).
  Then P_n(1+t)=sum_k A_{n,k}t^k.
  With c=3^{1/4}, b=2^{-1/4}, kappa=b(1+c)/2,
  the signed root value w_n=(K^nD_0)(2,3) of L7778 is
  b^n P_n(c)/(3*2^n)=kappa^n E[M_{n,Z}]/3,
  where Z is Bin(n,(c-1)/(c+1)).
  Let y=r for odd r and y=r+q for even r, and
  Delta(r,q)=sum_{l>=0}2q/[(y+2ql)(3y+6ql+1)].
  For J=(E+O)/2 and delta=log(4/3), Jf=f+delta/2-Delta/2.
  Hence M_{n,0}=f(2,3)+n delta/2-(1/2)sum_{j<n}(J^j Delta)(2,3).
  Also (J^n Delta)(2,3)=6 sum_{m>=1,m=2 mod 3}
  [1/theta_n(m)-1/theta_{n+1}(m)], an absolutely convergent
  same-positive-source sum, with theta_n=T^n(m)/(3^{o_n(m)}/2^n).
status: proved
tier: 0
lean: Collatz.L7795.claim
depends_on: [L7778]
created: 2026-10-28T10:00:00Z
updated: 2026-11-29T03:22:49Z
---

# theory/models_computation/pair_trace/L7795_harmonic_marking_identities

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_proof|_proof]]: Proof of the harmonic mark expansion, positive loss and original-source normalization.

***

The [proof](_proof.md) establishes the identities directly and uses
[[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|L7778's harmonic normalization]]
only to identify the signed root value. The loss is positive; its proposed
two-time lower bound and a monotone ordering of marked means are
[[theory/models_computation/pair_trace/L7796_harmonic_variation_witnesses/_index|refuted by exact finite witnesses]].
No all-depth sign or variation bound is included here.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/_index|finite evidence]]
checks the marking combinatorics, coefficients and loss sums on its declared
domains, with complete rational tail bounds. It does not independently verify
the analytic proof.

The declaration named in the `lean:` field, `Collatz.L7795.claim`, exists in
the Lean corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide). No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are retained,
so the card stays author-recorded (tier 0). The Lean proof uses L7778's
harmonic finite part of $D_0$ and its definitions, and through the L7778
modules imports the statement modules of L6000 and L529, neither of whose
results it uses.

## Roadmap

The identities are closed. The
[[theory/models_computation/pair_trace/L7799_weighted_harmonic_variation/_index|weighted positive-variation estimate]]
is an additional open arithmetic statement.
