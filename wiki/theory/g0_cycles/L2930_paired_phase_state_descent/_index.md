---
name: theory/g0_cycles/L2930_paired_phase_state_descent
desc: "A finite affine phase graph gives ordinary block descent on paired binary sources, including mixed words with bare two-pairs."
tags: []
sources: []
id: L2930
statement: |
  Put R_s=(1^s,2,2) for s=0,1,2 and d_s=3^s-2^s.
  For h in {-1,...,4}, j in {-1,0,1}, b in {-64,...,64},
  put p=29*2^h*3^j and retain the vertex (h,j,b) when 2p+b>0.
  There is an edge to (h',j',b'), labeled by s and a positive
  exponent word v, precisely when v has length k=s+2+j'-j>=1,
  total a=s+4+h-h'>=k, and
  rho(v)=2^a*b'-3^k*b+29*2^h*3^j'*d_s.
  Here rho(v)=sum_i 3^(k-1-i)*2^(sum_(r<i)v_r).
  Let C be the strongly connected component containing (0,0,-2).
  Suppose one primitive turn of a nontrivial positive ordinary
  3x+1 odd cycle is a concatenation of R_s whose labels follow
  a closed walk in C with an output exponent at least three.
  Concatenating the output words gives a positive nontrivial ordinary
  cycle with the same presented K,A and fewer exponents above one.
  Its primitive rank (A-K,m), m the block count, strictly decreases.
  In particular this applies when one primitive turn is a cyclic
  concatenation of 1, 2, 102111 and 202111, with respective
  block losses 1,1,6,5. Moreover the only affine maps in Z[1/6]
  taking all three R_s to positive words with each macro's own counts
  are x, (4x-1)/3 and (16x-7)/9; none loses a block.
  No coverage of every paired word is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T13:03:44Z
updated: 2026-10-27T13:03:44Z
---

# theory/g0_cycles/L2930_paired_phase_state_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2930_paired_phase_state_descent/_proof|_proof]]: Exact affine edge identities, cyclic phase cancellation, ordinary reconstruction and the complete fixed-phase comparison.

[[theory/g0_cycles/L2930_paired_phase_state_descent/evidence/_index|evidence/]]: Rebuild the entire finite phase graph, verify every edge, classify fixed maps and reconstruct the mixed-source descent and controls.

***

**Standing.** Author-recorded, tier 0. The proof constructs literal target
words and transfers ordinary integrality from one closed source. No
independent review or whole-cycle exclusion is claimed.

The graph has 182 vertices and 681 edges. The formula defining its edges,
not a stored list of favorable tests, specifies the entire finite operation.
The [[research/g0_cycles/dyadic_hole_lifting/reset_height/paired_phase_states|phase-state construction]]
retains the exact coverage gap and the complete fixed-phase comparison.

This extends the [[theory/g0_cycles/L2927_paired_exponent_normalizer/_index|paired normalizer fold]]
on a stated source class even when its factor seven survives. Its rank is
compatible with [[theory/g0_cycles/L2928_least_excess_paired_admission/_index|the common excess/block rank]].
A target may leave the source grammar. The conclusion excludes an accepted
source from being a globally least countercycle in that rank; it does not
exclude every countercycle in that source class without the leastness premise.
Coding a repeated source presentation is insufficient for the rank corollary.

The positive rational mixed witness has (K,A)=(58,92), minimum above 185,
and an uncancelled factor seven in the original normalizer. The phase graph
supplies a target with the full original denominator and seventeen rather
than thirty-four blocks. In contrast, the
[[theory/g0_cycles/L2929_rational_binary_rotation_supplier/_index|rational counterexample to the binary supplier]]
is not accepted by this finite graph. It is not an ordinary-source
counterexample to a stronger coverage assertion.

Run `uv run --no-sync python -O wiki/theory/g0_cycles/L2930_paired_phase_state_descent/evidence/main.py`.

## Roadmap

The accepted-language descent is proved at author standing. A construction
covering all omitted paired words, and then arbitrary exponent words, remains
open. The finite graph supplies no uniform coverage theorem.
