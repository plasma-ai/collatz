---
name: theory/g0_cycles/L2601_rank_gap_radix_terminal/_proof
desc: Least residue gap representatives yield separate threshold radix digits, an exact weighted budget and the terminal zero/one rectangle.
tags: []
sources: []
created: 2026-10-27T19:20:00Z
updated: 2026-10-27T19:20:00Z
---

# theory/g0_cycles/L2601_rank_gap_radix_terminal/_proof

***

Use the definitions in the statement. Because all coordinate numerators
and their common denominator are odd, a has denominator dividing q.
For d prime to q the rational residue rho_d(a_j) is well defined.
Write r_j=rho_d(a_j).

The vector h=h0+2P*r has first value L+2r_0 in [L,L+2d), and
successive gaps 2+2r_j in (0,2d]. Its coordinates have the same
residues as y modulo2d, since y=h0+2P*a. Its first entry is the
least integer at least L in its class; each adjacent gap is the
least positive representative of its class. Induction in increasing
rank proves that it is the unique coordinatewise minimal increasing
integer profile with those classes. Thus h=h_(2d).

Put z=y-h=2P*(a-r). Necessity of all floor inequalities gives
z_sigma(0)>=0 and z_sigma(j)-z_sigma(j-1)>=0, by using the
first coordinate and each adjacent pair. These conditions are exactly
a-r>=0. Conversely they imply y_i>=h_i at every coordinate and
that each actual gap dominates its h gap. Each h_i is an admissible
single representative at least L; the sum of consecutive h gaps is
an admissible positive representative for any longer pair. Hence
the corresponding single and every ordered-pair floor pass.

For p in {2,3}, put b_j=(a_j-r_j)/d and tau_j=rho_p(b_j).
Its denominator is still prime to p. The integer r_j+d*tau_j
lies in [0,pd) and represents a_j modulo pd. Uniqueness gives

    rho_(pd)(a_j)=rho_d(a_j)+d*rho_p(b_j),
    h_(2pd)=h_(2d)+2d*P*tau.

Both orders of refinement give the same unique profile at12d;
this proves commutation including the actual selected vectors.
No independent second set of carries is added by changing the order.

For any fixed weights w_i>0, put

    gamma_j=sum_(s>=j) w_sigma(s)>0.

Changing summation order yields

    Delta_(2d)=2*sum_j gamma_j*(a_j-rho_d(a_j)),
    Phi(h_(2pd)-h_(2d))=2d*sum_j gamma_j*tau_j.

Every chain of such charges telescopes. More generally
Phi(h_N-h_M)=Phi(y-h_M)-Phi(y-h_N) for any two profiles;
when M divides N the refinement profile has nonnegative threshold
increments, so this equality is a nonnegative charge identity.

Now suppose y is integral and its minimum is at least L. Distinct
odd integers have adjacent gaps at least two, so a is nonnegative
integral. In this case

    a_j-rho_d(a_j)=d*floor(a_j/d).

Because P is invertible, h_(2d)=y exactly when every a_j<d.
For a nonzero profile choose a dyadic d with d<=max a<2d, and
write M=2d. Some a_j>=d, hence h_M!=y. Every a_j<2d also
implies h_(2M)=h_(3M)=h_(6M)=y. The deficit y-h_M is
coordinatewise nonnegative and nonzero, so Delta_M>0 and

    Phi(h_(6M)-h_(2M)-h_(3M)+h_M)=-Delta_M<0.

For the squared-action conclusion let n_j=floor(a_j/d). Every
n_j is zero or one. Along M,2M,6M the first threshold jump is
M*n_j and the second is zero. Along M,3M,6M those same two
jumps occur. Their squared sums therefore agree at each threshold,
and also after multiplication by gamma_j and summation. If a=0,
every initial lift is already y and all charges vanish instead.

This argument applies to arbitrary profiles satisfying its stated
integer hypotheses. It supplies no theorem that those profiles are
impossible for positive multiplier-three unit rows. Such an exclusion
must use the actual cyclic row incidence in addition to these identities.
