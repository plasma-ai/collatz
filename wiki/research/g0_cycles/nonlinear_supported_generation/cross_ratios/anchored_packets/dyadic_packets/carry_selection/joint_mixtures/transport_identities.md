---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/transport_identities
desc: "Exact swap and half-conductor payments, and the limits of clock-only selection."
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/transport_identities

***

For a positive-letter word w=(a_1,...,a_l), write A=sum a_i,
s_i=a_1+...+a_i, X_w=2^A, Y_w=3^l,
C_w=sum_(i=0)^(l-1) 3^(l-1-i)*2^s_i, and D_w=X_w-Y_w.
Then T_w(x)=(Y_w*x+C_w)/X_w and
C_(uv)=Y_v*C_u+X_u*C_v. An ordinary positive cyclic source has
D_w>0 and D_w|C_w. Native offset k means the map (3x+k)/2^a;
its fixed point is k*C_w/D_w. A rational fixed word or an ordinary
open window does not supply an ordinary cyclic source.

For a source u_1 u_2 u_3 and target u_1 u_3 u_2,

    C_target-C_source = 2^A_1*(D_3*C_2-D_2*C_3).

Thus ordinary source integrality leaves the exact target condition
D_source | D_3*C_2-D_2*C_3. It is not enough to count candidate cuts.
If a source splits into two blocks of clock(h,B), with endpoints x,y,
put D'=2^B-3^h and E'=2^B+3^h. Direct substitution gives

    C_1+C_2=D'*(x+y),   C_1-C_2=E'*(y-x).

Both half words are ordinary integral exactly when D' divides y-x.
If x differs from y, one half descends in maximum: for a contracting
block with endpoint y<x, its fixed point f satisfies f<y<x, and every
prefix value at f is strictly smaller than its source value. On a
nontrivial ordinary source the half target is nontrivial, since the
common ratio B/h is less than2, whereas the cycle1 has ratio2.
The missing input is this half-conductor divisibility.

For a run R=(2,...,2) of j letters, C_R=D_R=4^j-3^j.
The swap commutator becomes D_R*(C_U-D_U), so the residual is
D_source/gcd(D_source,D_R) dividing C_U-D_U. This is exact
payment by the trivial-cycle word, not a universal choice of U or R.

Permuting source blocks does not preserve their interior states: copies
started at x and y differ after i letters by 3^i*(y-x)/2^s_i.
All target support is therefore owed, not only support at junctions.
Similarly, a closing pointwise return at x/d says that integer is
periodic; this reformulation does not prove that the other source states
and D_source|C_source give no additional useful correlations.

## Clock-only payment

For a general adjacent swap, g=gcd(D,D_u,D_v) divides K and leaves
D/g | K/g. If the two block clocks are (h,B),(j,E) with
Delta=B*j-E*h nonzero, g divides both 2^|Delta|-1 and 3^|Delta|-1. Raise and
divide the two clock congruences in both orders to see this. In particular
|Delta|=1,2,3 forces g=1. Actual carries can nevertheless pay much more.

The single-clock implication is false. Take w=(1,3,1,3), C_w=125,D=175,p=5,
and split (1)|(3)|(1,3). Then D_u=5,C_u=1,D_v=7,C_v=5 and K=-18. The source
pays p and the first moved block has its clock in Lambda_p, but p does not
divide K. The native offset-7 source is the repeated cycle (5,11); the swapped
word has carry 89 and is nonintegral. This refutes the local modular inference,
not the actual ordinary-positive-source supplier.

Exact tests give these minimum clock-only residuals over nonrotation
adjacent swaps. The ordinary column is the unscaled word test; the displayed
rational words are not asserted to be ordinary integer cycles.

| Source word | Ordinary residual | Native offset | Native residual | Smaller native swap cycles |
|---|---:|---:|---:|---:|
| 12122 | 13 | 13 | 1 | 0 |
| 11111152 | 1631 | 233 | 7 | 1 |
| L9111 target 1112112112122134 | 3437449 | 233 | 14753 | 0 |
| 1111136222 | 141361 | 497 | 1991 | 1 |

For the offset-497 descent the accepted swap itself has clock gcd 1 and
commutator 3982=2*1991. The actual carries pay the residual. Its maximum falls
5821->1861, while target primes 17,23,29,43,79,167,569,593,1861 are unpaid.
Thus clock scarcity does not rule out the carry repair.

The ordinary 245 window is not a cyclic input: its word (5,1,1,5) has
D=4015,C=635 and ends at 5. It supplies a local carry, not D|C.
