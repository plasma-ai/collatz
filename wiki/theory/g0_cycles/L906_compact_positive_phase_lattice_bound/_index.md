---
name: theory/g0_cycles/L906_compact_positive_phase_lattice_bound
desc: |
  A compact actual-phase average has an exact positive suffix/predecessor
  formula and an unconditional polynomial-height upper bound. Its
  exponent exceeds the cycle-consumer exponent by an explicit positive
  amount; the needed strict improvement remains open.
tags: []
sources: []
id: L906
statement: |
  For a binary word w of length A and weight K, put
  S(w)=sum_{i:w_i=1}2^i 3^(sum_{j>i}w_j), D=2^A-3^K,
  N=binom(A,K), x(w)=S(w)/D. Let A,K,m be integers with
  2^A>=2*3^K, p=K/A>=3/5 and 1<=m<=K; put q=3^m,
  delta=D/2^A and r_q(w)=S(w)D^(-1) mod q. For 0<tau<=1 define
  G_tau=(q/N) sum_w (1-dist(x(w),r_q(w)+q Z)/tau)_+
  1_{0<x(w)<=A}, where (t)_+=max(t,0).
  Put sigma=-log2(1-p),
  beta(p)=1+log3(p)+(log2(3)-1)log3(1-p).
  Then
  G_tau <= (A+1) q^beta(p) [p^(-1) sum_{y=1}^A y^sigma
  +delta*tau/(2p-1) sum_{y=1}^A y^(sigma-1)]
  <=14 A^4 q^beta(p).
  If alpha(p)=1+[p ln(p)+(1-p)ln(1-p)]/(p ln(3)) and
  eta=ln(2)/p-ln(3), then
  beta(p)-alpha(p)=sigma*eta/ln(3)>0.
  The average keeps all words and its original denominator. The bound
  is unconditional; it does not assert a smaller exponent or exclude
  nontrivial positive cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-21T09:40:05Z
updated: 2026-10-21T09:40:05Z
---

# theory/g0_cycles/L906_compact_positive_phase_lattice_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/_proof|_proof]]: Cut before the last m odd symbols, retain the exact prefix law and
positive integer suffix predecessors, and sum the resulting lattice
envelope with the original fixed-count coefficients.

[[theory/g0_cycles/L906_compact_positive_phase_lattice_bound/evidence/_index|evidence/]]: Exact finite comparisons of the compact phase, positive predecessor
formula and scalar lattice envelope, with mutation controls and
rational logarithm certificates. These do not prove a strict gain.

***

**Standing.** Proved by Plasma AI at author tier 0. The proof and exact
finite controls have no independent verification warrant.

**Scope.** The estimate retains the literal affine offsets and the
actual ternary residue. The real restriction is inside the sum; it
does not renormalize the probability. The proof handles empty and
singleton prefix fibers. Its final counting envelope enlarges an actual
suffix set to the odd lattice; the loss of that enlargement is explicit.

**Role.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/compact_positive_phase|compact
phase construction]] gives this quantity a full conditional consumer
for L526 with an explicit finite remainder. The exponent here is too
large for that consumer. The
[[theory/g0_cycles/L907_scalar_suffix_relaxation_obstruction/_index|scalar
relaxation obstruction]] shows why retaining the full prefix law while
discarding suffix realizability cannot supply the missing gain.

**Verification.** Run
`uv run --no-sync python wiki/theory/g0_cycles/L906_compact_positive_phase_lattice_bound/evidence/main.py`.
It compares direct phase values and the independently evaluated cut
formula on every positive conductor cell through length eight, and
checks mutation controls and rational constants. The infinite upper
bound rests on the proof, not those finite cells.

## Roadmap

The displayed upper bound is proved at author standing. A strict
improvement using the realizable suffix addresses inside the prefix
windows remains open. No cycle exclusion is claimed.
