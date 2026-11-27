---
name: theory/models_computation/L11894_native_newton_budget_transport/_proof
desc: "Exact Newton mismatch transport and a complete dyadic guard register."
tags: []
sources: []
created: 2026-10-30T01:53:42Z
updated: 2026-10-30T01:53:42Z
---

# theory/models_computation/L11894_native_newton_budget_transport/_proof

***

The identities are exact. The monotone consequences tested below are false; uniform termination remains open.

Write

    W_k(x)=sum_(j=0)^k [8(x-1)]^j,
    M_k=8^(k+1),
    L_k=[16^(k+1)+(-1)^k-17]/34,
    D_k(e)=sum_i |[x^i]W_k| 1_(e_i != 1_([x^i]W_k<0)).

[[theory/models_computation/L11887_newton_source_defect_budget/_index|L11887 supplies the exact unchanged-source identity]]

    M_k a_k = g_0-L_k+D_k(e).                         (NT0)

Let D_k^+ denote the same cost on e_1,...,e_(k+1). At one more valid digit,
subtract (NT0) at adjacent time starts and use 8(g_1-g_0)=g_0+e_0. The result
is

    D_(k+1)(e)=L_(k+1)+e_0+8[D_k^+(e)-D_k(e)].        (NT1)

This is the coupled transport; it keeps the original g_0 through (NT0), not
a new least CRT lift. Its difference of two nonnegative costs has no fixed
sign. In particular it is not a positive-loss recurrence for g_0+D_k.

An equally exact form, from 8 Delta f=f+Delta e, is

    8a_(k+1)=a_k+Delta^(k+1)e_0.                     (NT2)

For a valid prefix e_0,...,e_k put

    P_k=sum_(j=0)^k (-1)^(k+1-j) binom(k+1,j)e_j.

The next native digit exists exactly when

    (-a_k-P_k) mod8 belongs to {0,1};                 (NT3)

it is that residue. Indeed the first k+1 increments are integral, so the
new (k+1)st difference is integral if and only if the newly appended
increment is integral. The new digit enters Delta^(k+1)e with coefficient
one. Thus (NT3) is equivalent to the original next-state guard, not an
independent source of congruence savings.

Exact tests enumerated every negative original through order ten, including
all positive lifts within each negative cylinder: 27369 originals in all.
Each was continued without changing its source. The counts for k=5,...,10
are 12,66,297,1267,5115,20612, matching the retained finite enumeration.
Every applicable (NT0)--(NT3) identity was checked.

The evidence reconstructs the following counterexamples:

* Source9664, word0010010, k=5: a_5=-1, a_6=1;
  D_5=221639, D_5^+=482575, D_6=9982648. The normalized joint budget
  (g_0+D_k)/L_k increases from 231303/493447 to 1249039/986895.
* Source223352, word01011011, k=6: D_k=5574656 and D_k^+=5546737,
  so the shifted mismatch cost can decrease as well.
* Source10222822336, word001100001001, k=10: the normalized joint budget
  decreases from 62529670927/64677154575 to 7797639448455/8278675785607.

The remaining input is an inequality or well-founded state using the full
source, the signed difference in (NT1), and the future native guards.
Replacing that state by the sign, D alone, or the normalized scalar budget
does not work. The retained examples against sign persistence and permanent
sign discharge remain in force.

### A dyadic compression and its exact first-test boundary

The compression is exact. A forbidden local phase is refuted in the complete domain below; an all-scale growing-state induction remains open.

For L=2^s, s>=3,

    (x-1)^L = 1+4x^(L/4)+6x^(L/2)+4x^(3L/4)+x^L (mod8).   (NT4)

For 0<j<L, v_2 binom(L,j)=s-v_2(j), because binom(L-1,j-1) is odd.
Only the three indicated interior indices survive modulo eight. The quarter
coefficients are four modulo eight by their valuation. Vandermonde gives the
central coefficient six: modulo eight, the sum of squared coefficients of
(1+x)^(L/2) has the two endpoint contributions 1+1 and its central
contribution 4. All signs in (NT4) are positive since these indices are even.

Consequently the order-L next-digit guard is

    e_L = -a_(L-1)-e_0-4e_(L/4)-6e_(L/2)-4e_(3L/4) (mod8),
    e_L in {0,1}.                                    (NT5)

The polynomial identity was checked exactly for L=8,...,2048 and the guard
on 35 fixed-source instances, with positive nonleast lifts retained.

At L=16, EVERY one of the 16 four-tap patterns and EVERY residue
a_15 mod8 has a positive original in K_15. This is a complete 128-case
construction, not a random census. Set all unprescribed digits to the
negative-coefficient extremizer of W_15, prescribe the four taps, put
C=-W_15(E)e_0, and choose a in {-8,...,-1} of the required residue.
All sixteen patterns have C>8*8^16; hence

    g_0=C+8^16 a>0.

Direct replay gives the prescribed sixteen digits and a_15=a. Exactly the
32 signatures allowed by (NT5) continue one more digit at those SAME
originals. Their maximum complete lifetime in this construction is nineteen.
This refutes a local phase exclusion on these registers even with the
negative source budget imposed. It does not refute an original-size-sensitive
multiscale theorem. No such theorem has been constructed here.
