---
name: theory/g1_tower/L3480_nonlinear_orbit_certificate
title: Nonlinear orbit-value certificates without real convergence
desc: |
  A degree-D auxiliary has an exact integer orbit-value certificate,
  min-plus even-count divisibility, and a finite-orbit height bound.
  Real convergence and a limiting parity density are unnecessary.
  A short nonzero auxiliary remains an additional hypothesis.
tags: []
sources: []
id: L3480
statement: |
  Let p >= 3 be odd, e in {-1,1}, and let a positive integer orbit
  follow T(x)=(p*x+e)/2 on odd x and T(x)=x/2 on even x through its
  odd step numbered M. Put N=(p-2)*x_0+e, E_n equal to the number of
  even steps before odd step n, E_-1=0, c_n=2^E_n-2^E_(n-1),
  f(q)=sum c_n*q^n, and W_n=2^E_n*((p-2)*x_(n+E_n)+e)/2.
  For integers D>=1 and 0<=L<M, let A_1,...,A_D in Z[q], of degree
  at most L, satisfy [sum A_k*f^k]_n=0 for L<n<=M, and let B be the
  degree-L truncation. With a_k=p^L*A_k(2/p), b=p^L*B(2/p), the
  integer C=sum a_k*(-e*N)^k-b equals -e*2^(L+1)*X_L, where
  X=W*sum_(k=1)^D A_k*sum_(j=0)^(k-1) f^(k-1-j)*(-e*N)^j.
  It is divisible by 2^(M+1+sigma_D(M-L)), where sigma_D(m) is the
  minimum of E_n0+sum_(i=1)^(r-1)E_(ni-1) over 1<=r<=D and
  nonnegative n_0+...+n_(r-1)=m. In particular sigma_D(m) >=
  E_(ceil(m/D)-1). For e=1, A nonzero, and H=max H(A_k),
  |C| < (2p/(p-2))*p^L*H*(N+f_(<=L)(2/p))^D. If the orbit values
  before odd step L are pairwise distinct, this is at most the same
  expression with N*(L+E_L+1) in place of N+f_(<=L)(2/p).
  All coefficients and identities used here are truncated through M.
status: proved
tier: 0
lean: Collatz.L3480.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-24T18:27:42Z
---

# Nonlinear orbit-value certificates without real convergence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3480_nonlinear_orbit_certificate/_proof|_proof]]: Exact polynomial factorization, even-count convolution, and a finite positive-orbit bound.

[[theory/g1_tower/L3480_nonlinear_orbit_certificate/evidence/_index|evidence/]]: Exact replay of retained polynomial auxiliaries on integer orbit prefixes, including signed and multiplier-five controls.

***

The [proof](_proof.md) extends the
[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/orbit_value_certificate|linear orbit-value certificate]]
to polynomial auxiliaries in the word series. The proof is self-contained.
Only one integer orbit supplies N and every W_n. The statement does not replace
them by independently chosen residues or by values of the real infinite series.

**Standing.** Author-recorded, tier 0. The mathematical proof is elementary;
finite exact controls check its identities, valuation bound, and denominator
content. The declaration named in the `lean:` field, `Collatz.L3480.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No `Fidelity.lean`
pins and no independent whole-statement fidelity audit of that declaration are
retained, and no independent review is recorded, so the tier stays at 0.

**Scope.** The equality and divisibility retain both offset signs and every odd
multiplier p>=3. The stated positive size estimate uses e=1. A finite prefix is
enough: f and W need only be read through coefficient M. There is no real
convergence assumption, gap-one assumption, or density assumption.

For p=3 and fixed D, a nonzero certificate of height H<=2^(cL+o(L)), at
cofinal levels M=(D+1-epsilon)L+O(1) with
c<D+1-epsilon-log2(3), would contradict a fixed positive divergent seed.
This is a conditional consequence, not a short-vector or nonvanishing theorem.
The
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/_index|nonlinear auxiliary argument]]
records that missing input and its relation to L527.

## How to verify

Read the proof and run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3480_nonlinear_orbit_certificate/evidence/main.py
```

The evidence checks retained auxiliary vectors on actual prefixes for p=3,5
and both signs, including the 3x-1 cycles through 5 and 17 and the 5x+1 cycle
through 1. It is a finite author check, not a verification of L527.

## Roadmap

The stated finite certificate theorem is proved at author standing. The linked
research still needs a sufficiently short auxiliary with a nonzero certificate
on cofinal prefixes of every hypothetical H1 realizer.
