---
name: theory/g1_tower/L10547_proportional_gap_source_divisors/_proof
desc: "A one-source determinant pays each coordinate divisor and sharpens the A-null input lower bound."
tags: []
sources: []
created: 2026-10-28T20:00:00Z
updated: 2026-10-28T20:00:00Z
---

# theory/g1_tower/L10547_proportional_gap_source_divisors/_proof

***

Throughout, a is 3 or 5, F=Q(t), t^20=2, O=Z[t], alpha=log2(a),
q=t^26/a, z0=t^295/a^11, z1=t^275/a^10=beta z0, beta=a/2.
Take an integer h>=6 and set m=floor(18h/5), D=floor(h/6),
delta=-D,...,D+1.
The actual safe sources (A_delta,B0_delta,B1_delta), their weights
W_delta=2^(X_delta-Xmin) repeated twenty times, and their full integral
image N are those of L3693/L3695. In particular Xmin=(187/25)alpha h^2+O(h).
The five fixed rational descent equations on A define K5 of dimension15.
Identify Q with {source in N: A in K5}, always with the least weighted
Euclidean norm over its real input lifts. Its A-null lattice Q0 is identified
with T={(b0,b1):(0,b0,b1) in N}; P=Q/Q0 has its induced quotient metric.
O_dual denotes the trace dual of O, whereas Q_dual uses this Euclidean metric.
Theta(z)=sum_(j>=0)q^binom(j,2) z^j.

The source construction and all finite tests retain both multipliers.
Changing eta reverses the final affine C, without changing these source
lattices. These auxiliary conclusions do not exclude the bounded-depth
control cycles or prove a fixed-tape exclusion. Only the conditional integer
consumer uses the same original positive integer bank at every prefix.

Put c=18/5, theta=1/6, x=187/25 and tau=8597/900.
Let I_A be the A image of N, n_A its least positive rational integer,
and n_h=floor min_(s,delta) v2 R_s,delta from L10543. Thus
n_h=(13/10)tau h^2+O(h). All ordinary estimates below are uniform over
the twenty embeddings and the actual window interval.

Let m0*=m+D, m1*=m+D+1, M=m+h and

    n0=M-m0*=h-D, n1=M-m1*=h-D-1,
    Pi_s=product_(j=1..n_s)(a^j-t^(26j)) in O.

Every Pi_s is a unit at 2 and a. At each ordinary embedding,

    log2 |sigma Pi_s|=alpha n_s(n_s+1)/2+O(1),

because its remaining product is product(1-sigma(q)^j), with
|sigma(q)|<1. This is a two-sided bound; the infinite products are
nonzero and uniformly bounded away from zero over the fixed twenty
embeddings.

Here is the full determinant proof of the divisibility. For one source
with cutoff m_s and endpoint M, let H_s have its n_s consecutive roots,
and write F_s(P)=(T(P)(1),[T(P)(z)Theta(z_s z)]_(<=m_s)(1)). Its two
initial moments have determinant

    J_s=(-1)^(n_s+1)
        q^[binom(m_s,2)-1-n_s(n_s+3)/2] z_s^m_s
        product_(K=m_s+1..M)(q^-K/z_s-q^-m_s/z_s).      (SD)

For n_s=0 this is minus the last truncated theta coefficient times
q^-1. Adding a root multiplies the determinant by
-q^[-(n_s+2)](q^[-(M+1)]/z_s-q^-m_s/z_s). This follows from the
quadratic one-source recurrence, and proves (SD) inductively.
In O[1/(2a)], J_s is a unit times Pi_s.

Every actual H_delta is divisible by H_s. Its B_s cutoff can be raised
to m_s* because all intervening coefficients vanish at its roots. The
one-source recurrence reduces its remaining polynomial multiplier to
degree at most1, using only 2a denominators. Its cutoff condition is
satisfied because the total degree is2h and m_s*>2h. Thus every actual
pair (A,B_s) lies in the rank2 moment module of determinant J_s.

If (0,b0,b1) is an actual A-null source, wedging its s-pair with every
actual source pair yields I_A b_s subset J_s O[1/(2a)]. Write
n_A=2^e a^f d_h, with d_h coprime to2a. L10542 gives
log2 d_h=o(h^2), and hence

    d_h b_s in Pi_s O.

There is no maximal-order assumption here: in O[1/(2a)] the displayed
divisibility is exact; at2a the integer norm of Pi_s is a unit, so the
same quotient lies in O. Combining this with T subset(2^n_h O)^2 gives

    d_h b_s in 2^n_h Pi_s O, for s=0,1.               (PD)

For a nonzero b_s, its nonzero integer norm and (PD) force

    (1/20)log2 |Norm b_s|
       >=n_h+alpha(1-theta)^2 h^2/2-o(h^2).

On the other hand the ordinary remainder bound, for any real input
representing this actual A-null source, is

    max_sigma |sigma b_s|
       <=2^[Xmin-(alpha-13/10)tau h^2+O(h+log h)] ||Wy||_2.

The arithmetic membership belongs to the source, so taking the least
real representative loses nothing. Comparison proves

    log2 ||source||_Q
       >=alpha[tau-x+(1-theta)^2/2]h^2-o(h^2)
        =(871/360)alpha h^2-o(h^2).                   (NULL+)

This improves 373/180 to871/360. The exact mean is83/30; the remaining
difference is25/72. At a3 the three rates are3.2843945,3.8347287 and
4.3850629. This theorem does not address nonzero A sources.

The same divisibility gives genuinely coupled relaxed duals:

    beta_B=(d_h 2^-n_h Pi_0^-1 nu,
            d_h 2^-n_h Pi_1^-1 nu),  nu=1/20 in O^vee.

Both entries are nonzero and the pair belongs to the full T^vee.
Choosing the real gamma0=-Theta0 beta0-Theta1 beta1 gives
log2 ||s(beta_B)|| <=-(871/360)alpha h^2+o(h^2).
It need not be an allowed integral A lift. Thus the A-elimination
Liouville mechanism remains capped, now by this stronger countermodel.

## The divided integral lattice

Define T_prime={ (d_h b0/(2^n_h Pi_0),d_h b1/(2^n_h Pi_1)): b in T }.
The divisibility just proved makes this an integral O-stable rank40 lattice.
L10546 and the exact coordinate scaling give
log2 covol(T_prime)=20alpha(1-1/6)^2h^2+o(h^2).
A uniform bound log2 lambda1(T_prime)>=alpha(h-D)^2/2-o(h^2),
combined with the ordinary remainder estimate above, would prove flatness
of Q0. That additional bound is open.

The [field-action argument](field_lines.md) bounds both minimum bands and isolates the remaining line tradeoff.
