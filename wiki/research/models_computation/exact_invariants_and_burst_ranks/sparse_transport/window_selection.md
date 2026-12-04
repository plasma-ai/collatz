---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_selection
title: "Window lattices, carry detection and original-source height"
desc: "Relative lifts and native arithmetic detect nonzero forms; the quantitative selector and full positive exits remain open."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T23:18:50Z
---

# Window lattices, carry detection and original-source height

***

The target is convergence of every positive integer through exact positive
source transport. The global transfer and all-height increasing-run
correction reduce that target to a full positive exit occupation estimate.
That estimate remains open. The window construction below addresses a
restricted balanced-pair continuation of one unchanged original. Its
nonvanishing certificates are proved at author tier 0; its uniform
coefficient rate is open.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_transport|The full transport sketch supplies the global comparison and retains every positive exit]].
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/arithmetic_selection|The arithmetic-selection sketch supplies the earlier positive-cone alternative and its exact remaining rate]].

## Source coordinates and the exact form to bound

Keep one original n, R=n+1, companion m=(3n+11)/4, and atom 4/R^2.
The balanced pairs (10,9) and (9,10) give

    B y_(i+1)=A y_i+c0+d epsilon_i,
    A=3^40, B=2^63, d=3^19, c0=8d+2^33,
    M=A-B, Y_i=M y_i+c0, rho=A/B, q=B/A.

All y_i and Y_i are positive integers on the same actual orbit. Thus
B Y_(i+1)=A Y_i+Md epsilon_i, Y_(i+1)>=rho Y_i,
Y_i+d<=rho^i(Y0+d), and Y0+d<7MR. The last comparison retains
the original height; replacing it by a fresh section atom is invalid.

For integral c=(c0',...,cD') with
sum c_m epsilon_(m+j)=0 for 0<=j<w, put Z_t=sum c_m Y_(m+t)
and H=sum |c_m|. Then B^w divides Z0 and

    |Z0|<=H rho^D(Y0+d).

The remaining task is to select a nonzero evaluated form with an
affordable H and D, on unbounded widths of one actual original.
Finite arbitrary words realized on different originals do not do this.

## What monic and lacunary selection establish

[[theory/models_computation/sparse_transport/L8072_lacunary_window_selector/_index|L8072 gives a finite lacunary selector and a ceiling for its whole box class]].
Using positions 0,p,...,p(s-1), the conditions
(T+1)B^p<A^p and (T+1)^s>(sT+1)^w give a dominating last term.
The exact choice T=2,p=4,w=2^55,s=1392829514098321040 excludes
complete pair lengths at least 4(s-1)+w for log2 R<=49000000000000000.
This is a finite-height statement. Its class-wide arithmetic budget is
bounded by 63*2^64+1; it does not give an asymptotic all-height bound.

[[theory/models_computation/sparse_transport/L8073_relative_window_lifts/_index|L8073 instead represents targets relative to their actual row lattice]].
For the first N windows V, retain a row basis G=Rmat V, pivot columns J,
and C=G_J^(-1)Rmat. The positive and negative column sums of C give
one budget K for every binary target belonging to the row lattice.
For an actual later window v_D in that lattice and g=D-N+1,
K q^g<1-q makes Z=Y_D-sum r_m Y_m positive and less than 2Y_D.
An exact contradiction requires B^(w+D)>14M A^D R.

Membership cannot be replaced by rational full rank. Conversely, large
lattice index does not force large relative lifts:
[[theory/models_computation/sparse_transport/L8074_large_index_small_lifts/_index|L8074 constructs cyclic binary windows with log-index of order w log w and all-target relative budget one]].
Poor HNF coefficients and successful finite LLL reductions therefore
settle neither a uniform lower bound nor a uniform upper bound.

The retained four-code panels have relative K equal to 7,7,8,6 at w=16;
18,26,12,17 at w=32; and 40,86,31,39 at w=48. The actual w=16
originals have R bitlengths 3928,3925,3928,3864 and 60,60,60,59 pairs.
Their unchanged-source margins are all nonpositive.

## Two exact detectors without a fixed coefficient ceiling

[[theory/models_computation/sparse_transport/L8075_window_carry_residue_nonvanishing/_index|L8075 proves the native residue and finite carry detectors]].
First, Y_i=c0 modulo M and gcd(c0,M)=1. If M does not divide sum c_m,
then Z0 is nonzero and 2^(63w)<=|Z0|.

Second, for u available later boundaries put

    b_j=sum c_m epsilon_(m+w+j),
    T_u=sum_(j<u) A^(u-1-j) B^j b_j.

The exact identity
B^(w+u)Z_(w+u)=A^(w+u)Z0+Md B^w T_u implies
v2(Z0)=63w+s whenever s=v2(T_u)<63u. No H<B assumption is used.
This detector requires the actual path through D+w+u; the residue
detector needs it through D+w. For qualitative infinite-path exclusion
u only needs to be finite. An effective stopping moment must pay it.

The width-16 carry witnesses on the same four originals have
(H,D,u,s) equal to (14,29,1,0), (10,21,2,63), (4,24,1,0),
(8,18,2,64). Native-residue witnesses have norms 11,47,31,10 and
coefficient sums -1,-1,1,-2. Every full original margin remains
nonpositive. A separate primitive form of norm 129127208515966861338
exceeds B and still has a first-boundary valuation of 3.

## Exact failures and repairs

- Nonzero first boundary need not escape all later carries. The positive
  recurrence 2h_next=3h+3(h mod2), h0=1, has the width-four relation
  (0,0,-1,1,-1,-1,1,0,0,0), evaluated sum zero and boundary -2.
  Its exact integer recurrence forces 2^u|T_u for every u. Selection
  must find another vector or use another detector.
- Fixed-width native residues can vanish on the whole kernel. For the
  period-p word with one zero, every width-p window has weight p-1,
  forcing every coefficient sum to vanish. Width adaptation repairs
  this in the field family: width 2^r-2 has a unit coefficient sum,
  norm 2^r-1, and first boundary 2^(r-1). The latter can exceed B;
  lookahead floor((r-1)/63)+1 still detects it exactly.
- [[theory/models_computation/sparse_transport/L8076_affine_window_saturation/_index|L8076 proves eventual affine primitivity for every aperiodic binary word]],
  but the source-dependent proper-prefix bound is
  N<=(1+log2(rho)/63)2^e+log2(Y0+d)/63 for some e<=w-1.
  Exponential prefix length and generic cofactor norm
  (w+1)w^(w/2) are not affordable. Counting at most
  w+(w/2)log2 w lattice changes does not bound their positions or lifts.
- [[theory/models_computation/sparse_transport/L8077_formal_independence_evaluation_failure/_index|L8077 refutes automatic evaluated independence of primitive formal pairs]].
  Two contact-order-12 pairs at q=2/3 have determinant
  X^12(3X-2). Their formal determinant is nonzero, while both evaluate
  to the same negative rational target. Evaluated independence needs
  an additional determinant argument.

Keeping even the native A,B,c0,d and congruence is insufficient without
binary arithmetic. Choose y0=1 and
epsilon=-(Ay+c0)d^(-1) mod B in {0,...,B-1}; this produces an infinite
positive integral path. Its correct source cap is Y0+d(B-1).
At widths 4,8,12 the retained detector norms have bitlengths 251,411,660,
and all paid margins are nonpositive. The controls exclude an argument
based only on integrality, positivity or the native residue.

## The live quantitative link

[[theory/models_computation/sparse_transport/L8078_actual_detecting_kernel_rate/_index|L8078 states the open detector selection rate on one actual original]].
Find widths tending to infinity, integral window relations with final
position D and norm H, and at least one detector above, such that

    63w+s-D log2(rho)-log2 H tends to infinity,

where s=0 for the residue detector. A sufficient rate is
D<=2w+O_n(1), H<=C(n)2^(kappa w), kappa<63-2log2(rho), approximately
62.203. Source-dependent constants are allowed; changing n is not.
The first tested refinement selects in the full integral kernel and
adapts width or carry depth when a chosen vector lies in both failure
sets. The unresolved case is that all affordable vectors have zero
native residue and an indefinitely integral zero-start carry. A proof
must escape their intersection quantitatively, or establish a source
height contradiction while they persist.

This is an alternative restricted supplier to L8071, not a proof of it
or of convergence. Even qualitative pair extinction only removes its
internal survivor diagonal. All resets and unequal-time mergers in
the complete positive exit measure still need their own estimate.
The 3x-1 cycles 5 and (17,41), 5x+1 cycles 13 and (17,27), and the
infinite ray retain their quadratic and linear energy obstructions.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/_index|The retained evidence reconstructs the exact witnesses, original paths and controls]].

## Deflation and the exact source-specific obstruction

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/affine_quotient_selection|The affine quotient construction removes source-independent zero factors with polynomial norm and gives exact projected-distance bounds with full lift costs]].
L8079 constructs prescribed past residues; L8080 gives saturated
deflation and a short form with nonzero affine image; L8081 pays
the quotient distance and the integer lift separately. The remaining
zero set is the exact line k(M,-Y_t/d), not merely the origin.
Affordable escape from that line on unbounded widths remains open,
as does the full positive exit estimate.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_propagation|The propagation analysis gives signed finite-height stopping, primitive carry costs, rational-rank saturation and content-aware gluing while retaining the open actual-source rate]].
