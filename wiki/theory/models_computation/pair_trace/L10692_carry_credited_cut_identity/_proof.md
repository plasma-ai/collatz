---
name: theory/models_computation/pair_trace/L10692_carry_credited_cut_identity/_proof
desc: "A positive carry loss can be credited exactly, leaving a summable cut remainder and a conditional signed-time consumer."
tags: []
sources: []
created: 2026-10-28T17:24:00Z
updated: 2026-10-28T17:24:00Z
---

# theory/models_computation/pair_trace/L10692_carry_credited_cut_identity/_proof

***

Use s=1/4, a=(3/2)^s, c=3^s and kappa=2^(-s)(1+c)/2<487/500.
For the actual orbit write x_n=T^n(m), lambda_n=3^o/2^n,
theta_n=x_n/lambda_n, w_n=lambda_n^s and h_n=w_n/theta_n.
The canonical source set is M_n={2,5,...,3*2^n-1}, with
mu_n(m)=c^o/(1+c)^n and t_n(m)=theta_n/(3*2^n) in (0,1).
The fixed cut restricts only the first copy, without normalization.
Every second-copy source and every suffix multiplicity is retained.

## Exact carry credit

The four ordinary children of parent m are m+j*3*2^n, j=0,1,2,3.
Their first n parity symbols are the parent's. At that time their reduced
centers are theta_n(m)+j*3*2^n; the next two positive carries can only
increase them. Thus each actual terminal phase is at least its own
ideal phase (t_n(m)+j)/4. Couple fair weights 1/4 child by child.
The pair kernel P(t,u)=(max(t,u)^(-2)-1)/2 decreases in both coordinates,
so C_n=V_n-A_n^fair>=0, also for each first-copy parent row.

Below t=1/4, the ideal CDFs are their original CDFs at 4t divided
by 4. Substitution v=4t in their product integral recovers exactly
kappa^4 E_n^[M]. Therefore I_n is precisely the ideal cross integral
on [1/4,1]. If alpha_n=mu_n^[M]((0,1))=W_n(M)/(2^n kappa^n),
where W_n(M)=sum_(m in M_n,m<=M)w_n(m), then

    0<=I_n<=(15/2)kappa^(2n+4)alpha_n<=u_n.

This includes the sharper bound I_n<=(15/2)kappa^(n+4)W_n(M)/2^n.
By definition g_n=I_n-C_n. Substitution in L10432's exact recurrence
proves the displayed corrected identity. Since 0<=L_n<=u_n,
|I_n-L_n|<=u_n. In particular the parity sum of that error has
absolute value at most A_r=(15/2)kappa^(2r+4)/(1-kappa^4).

It follows that

    |Bhat_(r,K)-(E_(r+2K)^[M]-E_r^[M])|<=A_r.

This proves the boundedness equivalence. Summing once more gives

    sum_(r=0)^1 sum_(j=1)^K E_(r+2j)^[M]
      =K(E_0^[M]+E_1^[M])+What_K
       +sum_(r=0)^1 sum_(j<K)(K-j)(I_(r+2j)-L_(r+2j)).

The last term has absolute value at most K(A_0+A_1). The left side
is nonnegative, so replacing What_K by its positive part changes this
comparison by only O_M(K). Division by K^(11/9) proves the equivalence.
Nonnegative carry credit also shows raw STA implies corrected STA.

## Integral consumer and the conditional converse

Each fixed source in the cut belongs to M_n at all sufficiently large n.
Keeping its diagonal gives E_n^[M]>=(9/2)h_n(m)^2-kappa^(2n)/2.
If its orbit is unbounded, the distinct-integer occupation estimate in
L10427 gives sum_(n<=H)h_n(m)^2>=c_m H^(11/9), c_m>0. The finite birth
segment and summable terminal subtraction cannot remove this lower
bound. It contradicts corrected STA. Bounded corrected parity sums are
sufficient because What_K=sum_r sum_(j=1)^K Bhat_(r,j)=O_M(K) above.

Every positive integer has a first odd step, whose fixed output is
2 modulo 3. For m in (N,2N], that output is at most 3N-1, so a single
canonical cut contains the anchors of the original interval. Every
bounded positive integer orbit eventually cycles. Positive affine carry
makes the coefficient of each such period strictly below one, hence the
coefficient of its original orbit eventually falls below one. This uses
neither cycle exclusion nor L6000.

For completeness, the exact nonnegative source row satisfies

    e_n(m)<=(45/2)a^n lambda_n(m)/x_n(m)^(3/4).

Indeed, drop its negative terminal term and use
max(theta,eta)^(-2)<=theta^(-3/4)eta^(-5/4), theta_n(j)>=j,
w_n(j)<=a^n and sum_(j>=1)j^(-5/4)<=1+integral_1^infinity t^(-5/4)dt=5.
If m reaches {1,2}, its displayed envelope contracts every two steps
by a^2(3/4)<243/256; the finite earlier rows cause no summability issue.
If every canonical source through M reaches 1, their finite sum E_n^[M]
is summable. The actual biased packet energy is E_(n+2)^[M]+L_n.
The fair packet and (1-kappa^4)E_n^[M] are nonnegative, so

    (R_n^[M])_+<=E_(n+2)^[M]+L_n.

This proves summable raw positive debt under the stated convergence
hypothesis. L10435 provides the concrete constant 4730649 for M=47;
Rhat<=R transfers it unchanged to corrected debt.

Consequently universal raw STA implies L529, while L529 together with
exclusion of nontrivial positive cycles implies universal raw STP and
STA. Cycle exclusion is an explicit hypothesis of this converse.
A raw boundedness equivalence cannot instead be inferred from L10432:
it bounds g only above. The abstract recurrence E=1, g=-1, L=0, R=1
has bounded E and unbounded raw parity debt. This is a counterexample
to that inference from the recurrence alone, not an actual Collatz orbit.

## Verification and controls

This proof is author-recorded. The exact carry certificate checks complete
packets at n=14 and cuts 2,5,31,47,95. Its finite checks do not supply the
universal corrected time bound. The actual minus-cycle 5,7,10 has a
growing diagonal and lacks the rightward carry coupling. For 5x+1,
kappa_5(s)>=(sqrt(5)/2)^s>1, so the error sum does not converge.
No divergent five-map orbit is assumed.
