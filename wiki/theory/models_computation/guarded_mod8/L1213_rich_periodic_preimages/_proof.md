---
name: theory/models_computation/guarded_mod8/L1213_rich_periodic_preimages/_proof
desc: "A principal-unit coset gives a rational remainder mesh meeting every fixed binary cylinder."
tags: []
sources: []
created: 2026-10-24T19:40:00Z
updated: 2026-10-24T19:40:00Z
---

# theory/models_computation/guarded_mod8/L1213_rich_periodic_preimages/_proof

Fix a finite binary word E. Write a rational fraction in reduced form
as R/(3^e d_0), with d_0 odd and prime to 3, and R prime to the
denominator. Let r_0 be the order of 2 modulo d_0, with r_0=1 when
d_0=1, and put v=1+v_3(r_0). If

    3^(e-v) > 2^|E|,                                  (PM)

then the pure binary period of this fraction contains E cyclically.

Proof: the identity v_3(2^(3^j)+1)=j+1, proved by induction using
a^3+1=(a+1)(a^2-a+1), shows that 2 generates the units modulo 3^e. The subgroup generated
by 2^r_0 contains every element congruent to 1 modulo 3^v. It has
at most a fixed index in the group of units; explicitly,
gcd(r_0,2*3^(e-1)) divides 2*3^(v-1), whose powers generate that
principal subgroup. On taking steps in multiples of r_0, the residue
modulo d_0 remains fixed. The Chinese remainder theorem therefore
puts in the binary-remainder orbit every residue congruent to R
modulo d_0*3^v. After division by 3^e d_0 these have mesh
3^(v-e). Every binary cylinder of length |E| is an interval of
length 2^(-|E|); (PM) puts an orbit point in that interval. Its next
|E| binary digits are E. This proves the lemma for every starting
unit numerator, not only for one sample phase.

Now let omega be a fixed heavy binary word of length r and let
theta=value(omega)/(2^r-1), interpreted in [0,1], including the
all-zero and all-one endpoints. Write theta=u/d in reduced form.
Choose a small integer c with 0<c+theta<A^i and
3 not dividing cd+u. This is possible: if 3 divides d then u is
already a unit; otherwise at most one residue class of c is excluded.
For theta=0 choose c=1, and for theta=1 one may choose c=0.

Take A=3^a with a even and sufficiently large, and set

    f_i=(c+theta)/A^i.

At endpoint i the fractional part of A^i f_i is theta (with the
lower binary expansion used when theta=1). At every earlier j<i,
A^j f_i=(c+theta)/3^(a(i-j)) lies in (0,1) when c is chosen from
the small choices above and A is large. Its reduced denominator has
3-adic exponent a(i-j)+v_3(d) and its numerator is a 3-adic unit.
Choose a so that (PM) already holds for i-j=1. The period at EVERY
earlier j then contains E. Repetition of that fixed period gives a
bounded E-free gap, independent of the repetition count.
