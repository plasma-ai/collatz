---
name: theory/g0_cycles/L2642_complete_window_extension
desc: "Every bounded proper-window closing candidate has a finite all-phase height cap and an exact integer interval extension preserving period-first rank."
tags: []
sources: []
id: L2642
statement: |
  Let a primitive positive odd integer mx+b cycle have K>=3 states,
  with m>=3 odd and b odd nonzero. For every proper window of t states,
  2<=t<K, let P be its t-1 retained exponents, S=sum(P), S_i=sum_(j<i)P_j, and
  r=rho_(P,k)(m), independent of k. All positive integer closing targets
  occur among k>=1 with 0<2^(S+k)-m^t<=b*r for b>0, or
  b*r<=2^(S+k)-m^t<0 for b<0. For each nonempty range evaluate the
  entire rational target at its smallest k when b>0 and its largest k
  when b<0. The floor B of the maximum of those phases and the source
  maximum bounds every integer proper-window target. With
  c_i=2^(S+1-S_i)*m^i and Y_i=X_i-c_i*q, the exact all-phase interval
  I_t(B)=[L_t,U_t], where L_t=max_i ceil((X_i-B)/c_i) and
  U_t=min_i floor((X_i-1)/c_i),
  extends through a source exponent e by q_t=2^e*q_(t+1) and
  I_(t+1)(B)=[ceil(L_t/2^e),floor(U_t/2^e)] intersect
  [ceil((X_t-B)/(2*m^t)),floor((X_t-1)/(2*m^t))]. This retains every
  nonfixed smaller-period target, including those above the source maximum.
status: proved
tier: 0
depends_on: [L2639]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:26:00Z
---

# theory/g0_cycles/L2642_complete_window_extension

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2642_complete_window_extension/_proof|_proof]]: Every bounded proper-window closing candidate has a finite all-phase height cap and an exact integer interval extension preserving period-first rank. Proof and scope.

***

The complete cap makes size pruning compatible with original rank, whose
first coordinate is primitive odd period. The extension uses one integer
parameter through all actual source rows; a successful closing exponent
is still an additional requirement.

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. The universal ordinary-source supplier and
L526 remain open.

**Verification.** Read [_proof.md](_proof.md), then run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_arithmetic/evidence/main.py
```

The [[research/g0_cycles/trace_integrality/source_arithmetic/evidence/_index|shared exact evidence]] states the complete
finite domains and controls. The written argument supplies each reduction
from an unbounded source to the finite arithmetic; the checker does not
infer such reductions from a census.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/trace_integrality/source_arithmetic/_index|source-arithmetic sketch]] records the remaining
ordinary target-existence problem and the tested repairs.
