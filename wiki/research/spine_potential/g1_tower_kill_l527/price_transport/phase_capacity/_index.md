---
name: research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity
desc: Finite weighted signed transport, uniform phase localization, and exact failures of unpaid coherent or soft phase comparisons.
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:42:33Z
---

# research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity

[[research/spine_potential/g1_tower_kill_l527/price_transport/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/affine_descent|affine_descent]]: A whole-H1 source-descent sketch and the original-source guard left by affine clock filters.

[[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/evidence/_index|evidence/]]: A fully specified twenty-anchor integer checks coherent phases, exact source slack, and finite soft sums.

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
excluding a divergent positive integer orbit whose depths tend to infinity
at all sufficiently late pd times. This is not merely unbounded depth or
tending depth at selected anchors. All deductions here have author standing.

For T(x)=(3x+1)/2 on odd x and x/2 on even x, put a_t=v2(T^t(n)+1).
A time t is pd when 3a_t-2t is maximal among all future scores.
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies
recurrent late anchors]], and [[theory/g1_tower/L601_tape_infinitude_form/_index|L601
identifies the positive-integer H1 slice with the divergent-orbit target]].
Fix one late initial exit bank for the entire argument.

## Held inputs and remaining supplier

[[theory/g1_tower/L3600_vanishing_rank_energy/_index|Vanishing rank weights make
the multiplication envelope finite]], conditional on the published fixed
dimensional input in [[theory/g1_tower/L3580_priced_resonance_resource/_index|L3580]].
[[theory/g1_tower/L3585_uniform_rank_phase_height/_index|L3585 makes its bank-height dependence uniform]]:
every maximizing phase is O(log M+1), and the soft sum differs from the
maximum by O(log(log M+2)). Those constants are ineffective. This
replacement removes the all-run finiteness obligation from this weighted
sketch; it does not settle the unweighted endpoint.

The [[theory/g1_tower/L3586_deep_tiny_carry_control/_index|fully deep tiny-carry witness]] rules out one
specific pointwise charge. It leaves the cofinal supplier below open.

## Finite signed telescope


Fix decreasing nonnegative weights w_1=1 tending to zero, threshold
s>=1, and kappa=1/100. Define E_w(z)=sum_r w_r(ell_r(z)-s)_+, where
the one-run lengths ell_r are in decreasing order, and

    Psi(M)=max_(a>=0) [E_w(3^a M-1)-kappa*a].

L3600 proves finiteness and attainment for every fixed positive odd M.
It uses the fixed-dimensional Evertse input in L3580. No effective
low-price cutoff, growing-dimensional estimate, or digit-density theorem
is supplied or needed for this finiteness statement.

Between consecutive late pd anchors use the exact full-stretch identity

    2^k m = 3^o B0 + A,    k=G+d,    B1=3^d m,
    A>0 odd,    log2 A <= G+(alpha-1)o,    alpha=log2 3.

B0 and B1 are the exit banks on that same actual orbit. Every shallow
run in the intervening stretch is included in G and o. Define

    f_k(M)=E_w(2^k M-1)-(k-s)_+,
    H_k(M)=max_(a>=0)[f_k(3^a M)-(kappa+2)a],
    R_k(m,d)=max_(b>=d)[E_w(3^b m-1)-kappa*b]-H_k(m).

The insertion inequality gives 0<=f_k(M)<=E_w(M-1). All these maxima
are finite; the high one also has an elementary bit-length tail bound.
The paid bridge follows from the weighted subtraction inequality in L3600.
At phase a, subtracting 3^a A loses at most alpha*a+log2 A+2 from
the inserted energy. Subtract the price kappa*(a+o), use alpha<2,
and maximize the remaining f_k(3^a m)-(kappa+2)a. This gives

    Psi(B0) >= (k-s)_+ + H_k(m)-log2 A-kappa*o-2.

Also, with no inequality or lost exponent restriction,

    Psi(B1)=kappa*d+max_(b>=d)[E_w(3^b m-1)-kappa*b].

For d>=s, subtraction yields

    Psi(B1)-Psi(B0)
      <= -(1-kappa)d+(alpha-1+kappa)o+s+2+R_k(m,d).    (W1)

R_k is signed. It is no larger than the exact-insertion nonnegative
spread W_k=Psi(m)-H_k(m), since its low range is restricted to b>=d.
This combines the signed consumption range with finite rank-weighted
resources; finiteness of the unweighted all-run endpoint is optional.

For one hypothetical H1 orbit, let N be elapsed exit-to-exit time,
F the sum of selected deep-run lengths, and j the number of intervals.
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 gives F>2N/5]] and j=o(N). Summing (W1) gives

    0 <= Psi(B_j)
      <= Psi(B_0)-delta*N+(s+2)j+sum_(i<j) R_i,
    delta=1-3alpha/5-kappa>3/100.                       (W2)

The remaining supplier is a cofinal bound sum R_i<=(delta-eta)N+o(N)
for some eta>0 on that same integer H1 orbit. No such estimate is proved.
As a complete H1-only assertion it is target-equivalent by contradiction
and vacuity. It is not a certified strictly weaker keystone. Its intended
tool is synchronized binary subtraction with the actual maximizing
exponents and the original-prefix carry retained.


## Synchronized subtraction and its exact remaining gap


The price bridge bounds subtraction by the bit length of 3^b A and
takes a separate high-price maximum. A stronger comparison retains
the same exponent b in the source and target. Put

    Z=2^k*3^b*m-1,    C=3^b*A,
    I_k(b)=E_w(3^b*m-1)-f_k(3^b*m),
    D_k(b)=E_w(Z)-E_w(Z-C),
    J_k(b)=I_k(b)+D_k(b).

I_k>=0; D_k can have either sign. Since Z-C=3^(b+o)B0-1,

    J_k(b)=(k-s)_+ + E_w(3^b*m-1)-E_w(3^(b+o)B0-1). (S1)

Choose b>=d attaining the finite target tail maximum. Comparing the
source envelope with that same candidate gives

    Psi(B1)-Psi(B0)
      <= -(1-kappa)d-G+s+kappa*o+J_k(b).              (S2)

There is no high-price phase mismatch in (S2), and no claim that a
finite exponent scan finds b. A sufficient common-source estimate is
sum[J_i(b_i)-log2 A_i]<=(delta-eta)N+o(N), with the usual toll bound
and all chosen b_i actual tail maximizers. This would close (W2).

At the explicit L3586 interval, h=256,L=1024,d=128,d0=32,G=160,
k=288 and A=2^160-1. Its exact test at b=256 gives

    I_288=140,    D_288=139,    J_288=279,
    E_w(3^256*m-1)=432,    E_w(3^256*B0-1)=433.

Thus the large signed spread is partly paid by the source candidate;
the fully synchronized comparison permits the candidate increment
kappa*d-1=7/25. It does not give negative drift. The candidate is not
certified as the low maximizer, so this is not a refutation of a theorem
restricted to maximizers. It locates the remaining input: an actual
common-prefix arithmetic estimate on these sorted-run and borrow costs,
including how maximizing phases change between intervals. Relative
carry summability alone does not provide it.

Pullback to the original integer remains exact. For c=2^L-3^h*m,

    2^(L+k)=3^(h+d0)*(B0/3^d0)+3^h*A+2^k*c.

Replacing the accumulated offset by its tiny relative size discards
the absolute binary digits that (S1) needs. Here Q_t is the bank divided
by the cumulative multiplier 3^(odd count)/2^t. Replacing Q_t by its real
limit instead loses the integer/algebraic bank required by L3580.
No such replacement is used in (W1)-(S2).


## Coherent phases lie in a linear cone on one actual orbit


Use the exact consecutive pd-exit identities below:

    2^k_i m_(i+1)=3^o_i B_i+A_i,
    B_(i+1)=3^d_(i+1) m_(i+1),
    k_i=G_i+d_(i+1),  h_i=o_i+d_(i+1).

For j intervals put N=sum k_i, O=sum h_i. Choose an actual final
maximizer a_j at B_j, and transport its phase without changing it:

    a_i=a_j+sum_(i<=r<j)h_r,
    e_i=E_w(3^a_i B_i-1).

For positive integer trajectories, y_(t+1)<=3y_t/2. Consequently
log2 B_j<=log2 B_0+(alpha-1)N, and the uniform phase bound gives a_j=O(N+1).
Under H1, O>=sum d_(i+1)>2N/5 and O<=N. Thus

    2N/5 < a_0 <= C' N+D',    e_0=o(N).             (C1)

The last assertion uses the fixed integer B_0 and L3600's
E_w(3^a B_0-1)=o(a), uniformly on this linear range. Allowing B_0
to vary with N would invalidate it. Intermediate a_i are not asserted
to maximize their own envelopes. The localization removes a possible
unbounded relative lookahead, not the loss of binary run visibility.

## The exact block identity and the cost it leaves

Take a tail where every k_i>=s. At the coherent phase
b_i=a_(i+1)+d_(i+1), the synchronized insertion-plus-subtraction
cost in the signed-reset section is exactly

    J_i=k_i-s+e_(i+1)-e_i.

It follows, with no estimate on carries, that

    sum J_i=N-s*j+e_j-e_0.                           (C2)

In particular H1 and (C1) give sum J_i>=N-o(N), because j=o(N).
Coherence does not turn the total cost into a small boundary term:
the insertion baseline N is part of it. Subtracting each interval's
negative baseline and adding its phase price gives only

    sum[-k_i+s+kappa*h_i+J_i]=kappa*O+e_j-e_0.       (C3)

The exact initial slack is

    S_0=Psi(B_0)-[e_0-kappa*(a_j+O)].

Since a_j actually maximizes at B_j, subtracting S_0 from (C3) gives
Psi(B_j)-Psi(B_0), identically. The terminal maximizer's coherent
ancestor usually has a large negative priced score; its initial slack
cannot also be counted as a new gain. A bound on (C2) or on the slack
must come from additional arithmetic. Telescoping alone supplies none.

## Repair by summing phases instead of maximizing

For a fixed theta>0 define the soft resource

    Z_theta(M)=sum_(a>=0) 2^(theta*(E_w(3^a M-1)-kappa*a)),
    U_theta(M)=log2 Z_theta(M)/theta.

It is finite by the uniform bound. More precisely, use constants C,D in the uniform bound with eta=kappa/2,
enlarging D to be positive. Put
A=ceil(2*(C*H+D-Psi(M))/kappa)>=0. The first A+1 terms are at most
2^(theta*Psi), and the rest have a geometric majorant of ratio
2^(-theta*kappa/2). Thus

    0 <= U_theta(M)-Psi(M) <= O(log(H+2)).            (U1)

Every constant is fixed with w,s,kappa,theta. In particular along a
fixed positive orbit U_theta(B_j)-Psi(B_j)=O(log(N+2))=o(N).
A negative cofinal linear endpoint-drift inequality for U_theta is
therefore equivalent to one for Psi, up to its o(N) term and a fixed
initial constant. This does not show that the soft representation cannot
help prove the inequality; it shows that softening supplies no linear
margin by itself.

There is an exact expectation form of the one-interval identity. At a
target phase a put J(a)=k-s+E_w(3^a B_1-1)-E_w(3^(a+h)B_0-1),
where h=o+d and k>=s. Give a probability proportional to the target
summand in Z_theta(B_1), and let Z_theta^tail(B_0;h) sum source phases
at least h. Then

    Z_theta^tail(B_0;h)
      =2^(theta*(k-s-kappa*h))*Z_theta(B_1)
         *Expectation_target[2^(-theta*J(a))].       (U2)

This allows an average subtraction cost in place of a selected maximum.
On a coherently composed block it is again precisely the source tail,
not a free positive source capacity. Paying the actual expectation or
the corresponding canonical carry losses remains open.

## Exact finite test of both comparisons

Construct the following explicit twenty-anchor integer control. Its depths are d_i=512+floor(i/6), 0<=i<20, each
followed by one even letter; append depth 518 and one even. For this
finite parity word p_0,...,p_(L-1), compute the ordinary affine carry
by C_0=0, C_(t+1)=3C_t+2^t at an odd letter and C_(t+1)=C_t at an
even letter. With O the number of odd letters, its source is the least
positive residue -C_L*3^(-O) modulo 2^L. This specifies one integer,
not a changing source within the test.

The source has 10801 bits and reaches 1 after 93450 shortcut steps.
The full path and its 1,2 tail certify all twenty selected anchors as
globally pd. Every pd depth through the last selected exit is at least
307. The nineteen exit intervals have N=9771 and O=9752.

At s=12,w_r=2^(1-r), every a in 0..9752 satisfies
100*E_all(3^a B_0-1)-a<=50000, with equality at zero. The weighted
finite maximum is consequently 500; the terminal phase-zero energy
is 506. At terminal phase zero, coherent transport gives

    a_0=9752, e_0=0, e_j=506, sum J_i=10049,
    candidate drift=15088/25, finite initial slack=14938/25.

Their difference is exactly six. The source slack here uses the
certified finite maximum 500; no value of the infinite maximum is
inferred. Terminal phases 1,4,17 also satisfy (C2)-(C3) exactly.

For theta=100 and kappa=1/100, let Z^A sum only 0<=a<=A. With
matched caps A_0=9752 and A_j=0, the exact bounds are

    Z^A_0(B_0) <= 9753*2^50000 < 2^50014,
    Z^0(B_j) = 2^50600.

The soft potential therefore increases by more than 293/50, whereas
the proposed finite-block drift -3N/100+(s+2)j is -2713/100. Thus
this matched finite-sum repair fails the same specific drift law.
The test neither certifies the infinite low-price sum nor refutes an
eventual H1 estimate with an arbitrary fixed original-bank payment.
The finite source terminates and is not an H1 counterexample.

## Remaining gap and controls

The complete sketch remains: H1 exit mass, a finite initial weighted
resource, the exact signed reset, a cofinal subcritical loss bound, and
the contradiction to nonnegativity. The loss bound is still the missing
link. As a complete H1-only supplier it is equivalent to L527 by
contradiction and vacuity; no strictly weaker keystone is claimed.

The phase and record upper bounds remove the infinite-range uncertainty
from the theoretical formulation. The proposed tool on the remaining
equivalent form is a paid canonical-borrow or labeled-run capacity law
using the exact common-prefix coefficients. It must control visibility
loss and repeated use of records, beyond (C2) and (U2). That construction
has not been provided here. Fixed-source run bounds and positive raw
transport alone cannot pay it; [[theory/g1_tower/L3581_canonical_record_window/_index|L3581 proves the raw positive transport cutoff]].

The static estimates also hold with multiplier five after changing the
fixed source set. They give no contradiction there: the required
closing coefficient is negative. Positive-offset subtraction is not
transferred to 3x-1. The seed-seven polynomial root remains zero.
All orbit conclusions use one positive integer original bank, and the
finite controls are kept separate from an infinite H1 orbit.

## Executable scope

The [[research/spine_potential/g1_tower_kill_l527/price_transport/phase_capacity/evidence/_index|exact coherent-phase and finite-soft-sum
tests]] regenerate the stated integer and its full terminating tail.
They certify finite caps only. The separately retained
[[theory/g1_tower/L3586_deep_tiny_carry_control/evidence/_index|tiny-carry evidence]] certifies that witness's
high-price maximum and global pd properties.
