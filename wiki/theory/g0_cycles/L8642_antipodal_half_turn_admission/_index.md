---
name: theory/g0_cycles/L8642_antipodal_half_turn_admission
desc: "Scaled half-turn closure and the exact ordinary admission condition for balanced half-cycle fixed points."
id: "L8642"
statement: |
  For a positive rational unit 3x+1 cycle with K=2k,A=2a, let alpha,beta
  be its two actual k-step halves at a cut, with division sums a-d,a+d,
  and endpoints X,Y. Put u=2^a,v=3^k,r1=rho(alpha),r2=rho(beta).
  Then Z=2^d X+Y=(2^d r1+r2)/(u-v) and
  M=2^d X-Y=(r2-2^d r1)/(u+v); after a half-turn Z becomes2^(-d)Z
  and M becomes-2^(-d)M. In the paired grammar d>0 implies k>=4d-2.
  At a balanced cut d=0 of an ordinary source with X<Y and g=Y-X,
  the two half-cycle fixed points are X+u*g/(u-v) and Y-u*g/(u-v),
  both with reduced denominator (u-v)/gcd(u-v,g).
  They are ordinary if and only if u-v divides g. For a primitive
  nontrivial paired source satisfying that divisibility they give a
  positive nontrivial cycle of strictly smaller original primitive rank.
  Divisibility is not supplied by this theorem. A reversing proper
  equal-count excursion need not contract: the primitive rational paired
  cycle 01212 has at cut 4 the reversing words211 and 112, denominator-11.
status: "proved"
depends_on: []
tier: 0
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T16:13:43Z
---

# theory/g0_cycles/L8642_antipodal_half_turn_admission

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8642_antipodal_half_turn_admission/_proof|_proof]]: Scaled half-turn closure and the exact ordinary admission condition for balanced half-cycle fixed points.

[[theory/g0_cycles/L8642_antipodal_half_turn_admission/evidence/_index|evidence/]]: Exact replay of the stated finite scope of L8642.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

The [[research/g0_cycles/nonone_returns/source_ancestry/_index|source-conditioned ancestry argument]] states the target, the consumer and the remaining gap.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8642_antipodal_half_turn_admission/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/source_ancestry/evidence/_index|evidence account]] states the exact domain, arithmetic, runtime and limitations. Finite replays do not prove a uniform closed-source bound.

## Roadmap

The stated result is proved at author scope. The source-conditioned cumulative bound for arbitrary mixed returns remains open in the linked research argument.
