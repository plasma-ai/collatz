---
name: theory/g0_cycles/L9045_complete_source_run_quotients/_proof
desc: "Exact positive run quotients retain the complete closing divisor and necessary ordinary size bounds."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9045_complete_source_run_quotients/_proof

***

Let a nonconstant binary word have K letters, A divisions, D=2^A-3^K>0,
N=N(w), G=gcd(N,D), and delta=D/G. The cyclic rational odd states are N_i/D;
the native integer 3x+delta states are X_i=N_i/G. All N_i have the same
gcd G with D, since 2^{e_i}N_{i+1}=3N_i+D and D is prime to six.

At a valley, rotate the source to w=P 2^n, where n is the entire preceding
maximal two-run and P begins with the next maximal one-run 1^r. Write
D_P=2^{A(P)}-3^{K(P)} and C=N(P)-D_P. Concatenation gives

    N(w)-D = 3^n C,
    gcd(C/2,D)=G.                                      (1)

C is even; division by two or multiplication by 3^n does not change a
gcd with D. Define the complete-source quotient coordinates

    T_i=C/(2G)=(X_i-delta)/(2*3^n),
    H_i=(N_i+D)/(2^{r+1}G)=(X_i+delta)/2^{r+1}.          (2)

Both are positive odd integers. To see positivity of T_i, every positive
nonconstant binary rational cycle lies above one: both binary branches
increase a point below one, while a point above one cannot return below
one. A cycle containing one and a one-step cannot return to one either.
For parity, at the valley the next exponent is one, so X_i-delta has
exactly one factor two. After the r one-steps, the next exponent is two;
therefore X_i+delta has exactly r+1 factors two. These arguments use the
actual rational cycle, hence the whole source and all of its rotations.

Index the valleys cyclically. Let n_i be the two-run following valley i,
so the n in (2) is n_{i-1}. Expanding the one-run and then the two-run gives

    2^{r_i} H_i - 3^{n_{i-1}} T_i = delta,
    3^{r_i} H_i - 4^{n_i} T_{i+1} = delta.              (3)

These are coupled equations for the same complete source. No congruence is
chosen separately. Conversely, a cyclic positive integral solution of (3)
with odd H_i,T_i reconstructs the native binary 3x+delta cycle with the
displayed exact run lengths. Indeed X_i=2^{r_i+1}H_i-delta starts r_i
one-steps; its peak is 2*3^{r_i}H_i-delta=delta+2*4^{n_i}T_{i+1}.
The n_i two-steps then end at delta+2*3^{n_i}T_{i+1}=X_{i+1}; all intervening
odd states have the required exact valuations because H_i,T_{i+1} are odd.

For an ordinary source delta=1, (3) implies

    T_i = 5 mod 6,             T_i >= 5,
    H_i = 1 mod 6 if r_i even, H_i >= 1,
    H_i = 5 mod 6 if r_i odd,  H_i >= 5.                (4)

Here T_i is odd and -1 mod 3 by the second equation at the preceding
valley; H_i is odd and 2^{-r_i} mod 3 by the first. This is the precise
positive unit-three input. For general delta the congruences are instead
T_i=-delta mod 3 and 2^{r_i}H_i=delta mod 3; one cannot silently set delta
to one for a rational test source.

For comparison across rational sources put t_i=T_i/delta and h_i=H_i/delta.
The weak size condition is t_i,h_i>=1 at every valley. The stronger necessary
ordinary condition is t_i>=5, with h_i>=1 or 5 according to (4). Either uses
one entire source, including its size. Equation (1) alone already gives the
ordinary exclusions

    D <= C/2  (weak),              D <= C/10  (strong). (5)

For a fixed P this bounds the possible tail n, since

    2^{A(P)+2n}-3^{K(P)+n} <= (N(P)-D_P)/10.

Thus an unbounded-tail obstruction for a fixed P is an obstruction to a
rational uniform dictionary, not by itself to a construction restricted to
the possible ordinary tails of that P.

There is no hidden reduction of integrality in these coordinates:
integrality of t_i=C/(2D) at even one valley is equivalent to D|N(w).
The size-conditioned supplier remains open. The finite selector test uses only its weaker real size consequences.
Those necessary bounds do not impose integrality or prove a supplier.

Repeated presentations multiply N,D,G,C by the same geometric factor.
Delta,T_i,H_i and the normalized quotients remain unchanged at the same
boundary. Rank must still be charged to the primitive source root.


The positive fixed point one of the unit-three two-step and the common
forcing delta are essential. The congruences for delta=1 cannot be applied
after clearing a different denominator. The native 3x-1 cycle through five
has negative D in the positive unit-three normalization; the multiplier-five
controls change the equations. The constant word 22 has no valley and is
excluded: N=D=7, while its nonbinary same-cell numerators are five and eleven.
