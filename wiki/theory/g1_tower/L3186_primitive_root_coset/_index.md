---
name: theory/g1_tower/L3186_primitive_root_coset
desc: A short forced vanishing row need not have a short lift in the single primitive root coset.
tags: []
sources: []
id: L3186
statement: |
  Proposed primitive-coset necessity. Let M be a positive integer
  shortcut-3x+1 seed and Y=M+1, with states distinct through the
  (n+1)st odd time t_n. Let E_j count even steps before odd step j
  (indexed from zero), E_(-1)=0, f=sum_j(2^E_j-2^E_(j-1))q^j,
  and 1<=n<N. Let K_{n,N}={P in Z[q]: deg P<=n, [Pf]_k=0 for n<k<N}. Put
  pi(P)=(3^n P(2/3),3^n[Pf]_{<=n}(2/3)), D(P)=sum |p_i|2^i3^{n-i},
  R={P in K: pi(P)_1 Y+pi(P)_2=0}, and D0=ker(pi). Suppose pi has
  rank two and pi(R)=Z g(1,-Y), g>0. Choose S with pi(S)=g(1,-Y).
  Let nu be the minimum exact valuation on nonzero evaluations of K
  and T=2^nu/[Y(t_n+1)]. If some nonzero-image row in R has D(P)<T,
  then some row in S+D0 has D(P)<T.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T15:05:28Z
updated: 2026-10-26T15:25:25Z
---

# theory/g1_tower/L3186_primitive_root_coset

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3186_primitive_root_coset/_refutation|_refutation]]: An exact original-seed prefix separates a short multiple of the root class from every primitive integral lift.

***

**Standing.** Refuted, tier 0, by an exact finite actual-orbit witness.
The [refutation](_refutation.md) specifies the kernel, threshold and
complete closest-vector check. This refutes a proposed necessity in a
proof strategy, not L527 or an H1-specific persistence statement.

The correct replacement is
[[theory/g1_tower/L3184_primitive_quotient_width/_index|optimization over all content multiples]],
which equals a rational quotient norm. A large cost in the single
primitive coset does not lower-bound that optimum.

## How to verify

Run the linked [research evidence](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/quotient_selection/evidence/_index.md).
It rebuilds the full integer kernel, checks the original orbit and exact
threshold, and completes rational sphere enumeration of the primitive
coset. Its Euclidean minimum already exceeds the proposed weighted
$\ell^1$ threshold.

## Roadmap

The stated universal implication is false. Controlling the normalized
cost over all multiples on an actual integer H1 orbit is a separate open
problem.
