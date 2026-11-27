---
name: theory/g0_cycles/L900_crossing_return_precision_tail
desc: |
  Exact first-return counts in the unequal crossing slice. A return
  of length nearly A/2 has probability of order 1/A on an infinite
  positive deep-strip family, so its exponential precision moment
  cannot fit a polynomial or small-exponent budget; tier 0.
tags: []
sources: []
id: L900
statement: |
  Let m>=3 and 2<=k<=m-1 be integers. Choose independently and uniformly
  binary words u,v of lengths m-2,m and weights k-1,k, and put
  w=0u1v, A=2m, K=2k, a=m-1, N=binom(m-2,k-1)binom(m,k).
  Indices of w are cyclic modulo 2m. Put W_i=sum_{t=0}^{a-1}w_{i+t}.
  Let r be the least positive i with W_i=k, w_i=1 and w_{i+a}=0,
  and put h=sum_{t=0}^{r-1}w_t. Such an r exists and is less than 2m.
  For 1<=r0<=m-2 and 0<=h0<=r0-1, the number of these words with
  (r,h)=(r0,h0) is
  [binom(r0-1,h0)^2-binom(r0-1,h0-1)binom(r0-1,h0+1)]
  binom(m-2-r0,k-2-h0)binom(m-r0,k-h0), with invalid binomial
  coefficients interpreted as zero. In particular,
  Pr(r=m-2,h=k-2)=k(k-1)/(m(m-1)(m-2)).
  For every n>=1, m=12n,k=7n gives A=24n,K=14n in the strip
  4/7<K/A<log_3(2), with D=2^A-3^K>=2^(A-1), and
  E[2^r]>=7*2^(A/2)/(48A). Thus for any fixed C>0,d>=0 and
  eta<1/2, E[2^r]>C A^d 2^(eta A) for all sufficiently large n
  in this family. All words, including repetitions, are counted.
  This concerns the unconditioned crossing law, not its restriction
  to an actual residue coincidence. [map: shortcut T application]
status: proved
tier: 0
lean: Collatz.L900.claim
depends_on: []
created: 2026-10-21T02:00:45Z
updated: 2026-11-05T19:35:16Z
---

# theory/g0_cycles/L900_crossing_return_precision_tail

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L900_crossing_return_precision_tail/_proof|_proof]]: A first-crossing reflection counts the two prefix paths exactly;
the long-return class gives an exponential lower bound on the
unconditioned precision moment in the positive deep strip.

[[theory/g0_cycles/L900_crossing_return_precision_tail/evidence/_index|evidence/]]: Exact cyclic-window enumeration checks the return-count formula
on 21 small cells and the long-return class at (24,14).
The infinite moment obstruction rests on the reflection proof.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. The
reflection argument in [_proof.md](_proof.md) proves the formulas
and infinite-family conclusion. The evidence checks the finite
counting interfaces; it supplies no independent review. The
declaration named in the `lean:` field, `Collatz.L900.claim`, exists
in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity
audit of that declaration are retained, so the card stays
author-recorded (tier 0).

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/return_precision|actual-phase
return refinement]] can require precision proportional to the length
of a return. This claim rules out paying its exponential cost from
return-time probabilities alone. A joint estimate retaining the actual
residue addresses is a different assertion and is not refuted here.
The [[theory/g0_cycles/_index|cycle chapter]] places that distinction
within the full-conductor cycle-exclusion problem. This claim excludes
no Collatz cycle and settles no part of L526 by itself.

**Verification.** From the repository root run `uv run --no-sync python`
followed by this folder's `evidence/main.py` path. The default and
`--quick` modes agree. The checker independently enumerates actual
cyclic windows, compares every specified return type in 21 small cells,
and checks the exact long class at `(24,14)`. It uses integer and
rational arithmetic and writes no files.

## Roadmap

The return-count theorem and the scoped moment obstruction are complete
at author standing. The research page retains the joint address
alternative and its unresolved quantitative charge.
