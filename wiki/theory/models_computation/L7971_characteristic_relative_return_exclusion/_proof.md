---
name: theory/models_computation/L7971_characteristic_relative_return_exclusion/_proof
desc: |
  Reduce relative returns to compatible correction codes and enumerate
  their cyclic integer carries with a derived finite bound.
tags: []
sources: []
created: 2026-10-28T00:19:50Z
updated: 2026-10-28T00:19:50Z
---

# theory/models_computation/L7971_characteristic_relative_return_exclusion/_proof

***

Use the maps and words of
[[theory/models_computation/L7971_characteristic_relative_return_exclusion/_index|L7971]].
All finite enumerations below are implemented in
`wiki/research/record_depth_duality/evidence/util/carry_kernels.py`,
called by the shared evidence entry point. The proof needs the complete
searches, not an extrapolation from a finite endpoint census.

## Correction codes and fixed relative triples

For a word w of length q, let s be its exponent sum,
Q=3^q, P=2^s and D=Q-P. Index letters from zero. At a B position i,
put h_i=3^i 2^(s-s_(i+1)), with s_(i+1) the exponent sum through i.
The B correction is delta=0,-1,1 according as the input is 0,1,2
modulo three. An A correction is zero. Thus a correction code delta
has numerator N_delta=sum h_i delta_i and affine return

    Q x_q = P x_0 + N_delta.

Every code delta in {-1,0,1}^b, where b is the number of B letters,
has a native rational fixed pole x=N_delta/D. Here D is coprime to
six. Residues mean residues in the rationals with denominator prime
to three, not the real floor of a rational. To verify all guards,
reduce P x+N_delta=Q x modulo three. The first numerator is divisible
by three; at B, its prescribed correction is the unique one of
{-1,0,1} that makes this true. Divide by three and repeat on the
remaining word. This also verifies each A guard and the final return.

Two such codes have an integer pole difference precisely when their
difference v satisfies

    v in {-2,-1,0,1,2}^b,    sum h_i v_i = 0 mod D.       (K)

Write K_w for this finite set and d(v)=sum h_i v_i/D.
Three codes with two difference vectors u,v exist precisely when

    max(0,u_i,v_i)-min(0,u_i,v_i) <= 2 for every i.        (C)

Indeed a common baseline is delta_i=-1-min(0,u_i,v_i). To give three
distinct poles one also needs d(u),d(v) nonzero and unequal.
Integer pole differences stay integral at every letter: the native
corrections make each difference numerator divisible by three.
They retain their order, since a positive integer difference d has
B numerator at least 4d-2>0, and A multiplies it by 2/3.

A fixed relative triple of ordinary integer paths supplies exactly
such codes: subtracting their affine return equations gives
D u=N_middle-N_lower and D v=N_upper-N_lower. Conversely the rational
codes can be realized for any specified finite word by an ordinary
integer base congruent to the lower rational pole modulo 3^q.
Adding a sufficiently large positive multiple of 3^q makes every
value positive, and preserves the corrections and relative paths.
This converse selects a base for that finite word only. It neither
selects a prescribed source nor makes an infinite rational trajectory
an ordinary integer orbit.

## A full basis with small coefficients

Assume w starts at B, as each W_q does. List the cyclic distances g_i
from its ith B to the next B, and put a_i=3^g_i, b_i=2^(g_i+1).
The integer rows a_i e_i-b_i e_(i+1), with cyclic subscripts, satisfy
(K). Their determinant is

    product a_i - product b_i = Q-P = D.

Each h_i is a unit modulo D, so the full congruence kernel has index
|D|. These rows therefore span that kernel, not just a sublattice.
Every vector in it has unique integer coordinates z satisfying

    v_i=a_i z_i-b_(i-1) z_(i-1).                         (Z)

For |v_i|<=2, propagate

    z_i=(b_(i-1) z_(i-1)+v_i)/a_i

in the order i=1,...,b-1,0. Starting with gain 1 and error 0, update

    gain <- b_(i-1) gain/a_i,
    error <- (b_(i-1) error+2)/a_i.

The resulting gain is lambda=P/Q. If the resulting error is E,
closure gives |z_0|<=E/|1-lambda|. Set H to its exact floor.
Enumerate z_0=0,...,H, propagate every integer in the inclusive
interval [(b_(i-1)z_(i-1)-2)/a_i,(b_(i-1)z_(i-1)+2)/a_i],
and check |a_0 z_0-b_(b-1)z_(b-1)|<=2 at the end. Add negatives.
This exhausts (K) by (Z) and the bound; it prunes no possible code.

The complete results are:

| q | B letters | H | Size of K_w | Nonzero values d(v) | Compatible distinct-pole pairs |
|---:|---:|---:|---:|---|---:|
| 5 | 3 | 14 | 9 | +/-2,5,16,18 | 6 |
| 12 | 7 | 122 | 11 | +/-2,4,36,38,40 | 6 |
| 41 | 24 | 513 | 5 | +/-2,5 | 0 |
| 53 | 31 | 3592 | 5 | +/-2,4 | 0 |
| 306 | 179 | 42701 | 5 | +/-2,5 | 0 |
| 665 | 389 | 2169450 | 5 | +/-2,4 | 0 |

The first two rows are also checked by enumerating every vector of
the correction cube directly. Their compatible rational pole triples
are replayed with every native guard. The four zero rows prove the
single-block assertions, for every possible initial diameter.

## All powers of three fixed blocks

For r copies of one word, the error bound becomes
E(1+lambda+...+lambda^(r-1)) and the gain becomes lambda^r. Therefore

    E(1+lambda+...+lambda^(r-1))/|1-lambda^r|
      = E/|1-lambda|.

Every boundary carry of a cyclic repeated word thus lies in [-H,H],
independently of r. Build the entire relation on these boundary
carries by propagating i=1,...,b-1 and then choosing any next
boundary t in [-H,H] with |a_0 t-b_(b-1)z_(b-1)|<=2.
The complete graphs are especially small:

- q=41: the loops at -2,-1,0,1,2, plus edges
  16->17->18->19 and -16->-17->-18->-19.
- q=53: the same five loops, plus edges
  16->17->18 and -16->-17->-18.
- q=306: just the five loops.

All other boundary states have no outgoing edge. Deleting the loops
leaves an acyclic graph, verified by topological elimination. Each
loop has exactly one internal correction code: the single-block
kernel has five vectors, with five distinct boundary values.
Consequently a periodic carry path must use one constant boundary
and repeat its unique one-block code. This applies separately to
the two difference vectors of a purported triple.

Their repeated integer pole differences equal their one-block pole
differences, by the same geometric-sum identity for the affine
numerator. Nonzero distinct differences would therefore give one of
the compatible distinct-pole pairs already excluded above. This
proves the assertions for every r. A bounded infinite relative path
under one periodic driver would repeat a relative state at block
boundaries, furnishing such a return, so it is excluded as well.

## Scope

The bound H uses cyclic closure. Applying it to arbitrary open block
segments, or combining these three finite graphs as a graph for the
nonperiodic characteristic sequence, is not justified. The
[[research/record_depth_duality/annular_cycles/carry_kernels|open-endpoint carry calculation]]
records the boundary defect that such a quantitative argument must price.
The theorem is a result on finite native gap tuples. It uses neither
an infinite ordinary orbit nor a probabilistic independence assumption,
and supplies no coefficient-three FAST exclusion.
