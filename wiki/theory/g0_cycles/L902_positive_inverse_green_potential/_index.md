---
name: theory/g0_cycles/L902_positive_inverse_green_potential
desc: |
  The positive odd inverse transfer has a finite critical Green
  potential with an explicit polynomial height bound and an exact
  strict drift identity. Its drift has no uniform improvement below
  the critical factor, so it does not supply the cycle-exclusion gap.
tags: []
sources: []
id: L902
statement: |
  Let 1/2<p<1, b=1-p, sigma=-log_2(b)>1, and
  Lambda=3p(2/3)^sigma. On positive odd integers define
  (P_p f)(n)=sum_{a>=1, 3 divides 2^a n-1}
  3p b^(a-1) f((2^a n-1)/3). Put f_m=P_p^m 1,
  Z_sigma=sum_{z>=1 odd} z^(-sigma), and
  q_sigma(n)=(3n/(3n+1))^sigma. Then
  f_m(n)<=Lambda^m n^sigma Z_sigma for every m>=0,
  Z_sigma<=1+1/(2(sigma-1)), and the series
  V(n)=sum_{m>=0} Lambda^(-m) f_m(n) converges with
  1<=V(n)<=n^sigma Z_sigma/(1-q_sigma(n))
  <=(3n+1)n^sigma Z_sigma. It satisfies
  P_p V=Lambda(V-1). Moreover, for n_t=2*3^t-1,
  V(n_t)>=(3/2)^(sigma t); consequently
  sup_{n>=1 odd} (P_p V)(n)/V(n)=Lambda, so this V
  admits no uniform contraction factor smaller than Lambda.
status: proved
tier: 0
lean: Collatz.L902.claim
depends_on: []
created: 2026-10-21T05:29:39Z
updated: 2026-11-05T19:35:16Z
---

# theory/g0_cycles/L902_positive_inverse_green_potential

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L902_positive_inverse_green_potential/_proof|_proof]]: A telescoping path weight and summable counting measure construct
the critical Green function. Geometric loss at successive visits
proves finiteness without any cycle-exclusion assumption.

***

**Scope.** The operator uses the literal positive `3x+1` map and
every admissible inverse exponent. All repeated visits and cycles
are included. Infinite sums are over nonnegative terms; convergence
is a conclusion. The result has no finite-height cutoff, source
theorem, or unproved orbit assumption.

**Standing.** Proved here by Plasma AI at author tier 0, without
independent verification. The declaration named in the `lean:` field,
`Collatz.L902.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so the
card stays author-recorded (tier 0). This is an inverse-transfer estimate and
a constructed positive functional. It does not estimate the full
coarse kernel `G_q` or settle L526.

**Significance.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_renewal|inverse
renewal sketch]] compares this critical bound with the smaller
factor needed by its cycle consumer. The exact drift is strict at
each positive integer, but the displayed supremum prohibits
inferring a uniform gain from that strictness. The separate
[[theory/g0_cycles/L901_inverse_transfer_potential_obstruction/_index|L901
obstruction]] explains why a power with finitely many residue or
pole corrections cannot provide the missing improvement either.

**How to verify.** The [proof](_proof.md) converts each inverse path
into its unique positive starting integer, telescopes its real
multipliers, and bounds the weighted visits to one integer by a
geometric series. Its infinite conclusions rest on that argument,
not on finite matrix powers.

## Roadmap

The critical estimate and the stated limitation are proved at
author standing. A different functional with the required uniform
subcritical factor, or an adequate conditioned estimate, remains open.
