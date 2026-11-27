---
name: theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_proof
desc: Fixed-base power gcds give a subquadratic source-ideal index and a useful complete
  image-index upper bound. Proof and exact scope.
tags: []
sources: []
created: '2026-10-27T21:40:00Z'
updated: 2026-10-31T21:28:12Z
---

# theory/g1_tower/L3680_proportional_gap_subquadratic_source_index/_proof

***

Use L3678's field, source ideal, normalization and actual projected
image. Its first three moments generate the same ideal as all moments
away from 2a, by the following order-three relation.

Write $A_j=A_{v^j}(1)$. Then $A_j=q^{j(j+1)/2}P(q^j)$ with $P$ as
in L3679, and $q$ is a unit away from $2a$. With $E_\pm$ as in L3664,
put $N=2h$, $V=HE_-$ and, for every $j\ge0$,
$U_j=v^j(E_--r^{N+j+3}vE_+)$. Since $V(rv)=r^{N+2}H(v)E_+(v)$,

$$H(v)U_j(v)=v^jV(v)-rv(rv)^jV(rv),$$

and the transform $\mathcal TF(z)=\sum_if_ir^{-i(i+1)/2}z^i$ of
$F=\sum_if_iv^i$ satisfies $\mathcal T(rvF(rv))=z\mathcal TF(z)$.
Hence $A_{U_j}(z)=(1-z)\mathcal T(v^jV)(z)$, and $A_{U_j}(1)=0$ for
every $j\ge0$. This is the first step of
[[theory/g1_tower/L3664_proportional_gap_source_normal_form/_proof|L3664's proof]];
it uses no truncation, and only the vanishing of the truncated
sources there needs $m\ge N+\ell$. Write $E_-=v^2+e_1v+e_0$,
$E_+=v^2+f_1v+f_0$ and $c=N+j+3$, and multiply by $q^c$:

$$A_{j+3}=q^ce_0A_j+(q^ce_1-f_0)A_{j+1}+(q^c-f_1)A_{j+2}.$$

The roots $q^k/z_s$ of $E_\pm$ lie in $\mathbb Z[1/2,t]$, because
$1/z_0=q^{11}t^{-9}$ and $1/z_1=q^{10}t^{-15}$. So every coefficient
of the relation is integral away from 2, and by induction every
moment $P(q^n)$ lies in $(A_0,A_1,A_2)$ away from $2a$.

At unramified odd places apply L3679 with
L the residue order of q, t0=v(q^L-1), and
s_s=v(z_s^L-(-1)^(L+1)).

## Conversion to rational power gcds

Set $n=2h$ and $D_c(L)=\gcd(a^{cL}-1,2^{cL}-1)$.

Put u_s=min(t0,s_s). As p is odd, s_s>0 implies
v(z_s^(2L)-1)=s_s. The actual identities z0=t^9 q^-11 and
z1=t^15 q^-10 show, respectively, modulo valuation u_s,

    t^(18L)=1 or t^(30L)=1, and q^L=1.

Using t^20=2 and a=q t^26 yields
a^(9L)=2^(9L)=1 or a^(15L)=2^(15L)=1 modulo that valuation.
Thus u_s <= v_p D_(9 or 15)(L). Finally, when L<=2h,
ceil(h/L)<=floor(2h/L). Replacing min(t0/2,s_s) by min(t0,s_s)
proves the source-specific local bound

$$v_P(\mathfrak a_h)\le
2\left\lfloor\frac nL\right\rfloor
\bigl(v_pD_9(L)+v_pD_{15}(L)\bigr)+v_p(n!).\tag{LM'}$$

For $L>n$ the ideal is a unit. The stronger truncated bound in
L3679 is also checked by the finite evidence.

## Rational source-index bound at all primes

For p not dividing 10a, the order O=Z[t] is maximal and unramified
at p: the discriminant of t^20-2 has only 2 and 5 as prime factors.
Let P range over primes above p, with residue degrees f_P. Then

    v_p(k_h)=sum_P f_P v_P(a_h),   sum_P f_P=20.

Each summand obeys (LM'), with its own residue order L<=n whenever
it is positive. With

    G_n=prod_(L=1..n) [D_9(L)D_15(L)]^floor(n/L),

we obtain

    v_p(k_h) <=20 v_p(n!)+40 v_p(G_n).                (G)

At primes dividing a the index has valuation zero, as already
proved in L3678. The dyadic exponent is delta_h<20.

At p=5, use the universal q-Newton estimate only at this ONE fixed
prime. Gaussian binomial interpolation implies
F_n=prod_(j=1..n)(q^j-1) belongs to the local source ideal: its
leading-coefficient interpolation identity has integral coefficients,
because the ratios of q-factorials are Gaussian binomials. Thus
the index at 5 is at most the five-order of Norm(F_n). This works
in the possibly nonmaximal order O tensor Z_5 as well.

For a=3, q^10=c=3^10/2^13. Since q^j-1 divides c^j-1 in that
order, v_5 Norm(q^j-1)<=20 v_5(c^j-1). The residue order of c
modulo five is four, and v_5(c^4-1)=1 (check modulo 25). Hence

    v_5(k_h)<=B_5(n):=20(floor(n/4)+v_5(floor(n/4)!))=O(n).

For any fixed odd a not divisible by five, the same argument has
a fixed residue order dividing four and a fixed LTE constant, so
still gives O_a(n). If five divides a, the source ideal is a unit
at five. No ramified LTE assertion is used in (LM).

Combining the places gives the explicit all-prime divisibility, at a=3,

    k_h divides 2^delta_h 5^B_5(n) (n!)^20 G_n^40.      (RM*)

No smaller uniform exponent in this divisor is asserted.

## Consequence and limits

The fixed-base power-gcd theorem of Bugeaud, Corvaja and Zannier,
used with a^9,2^9 and a^15,2^15, gives log G_n=o(n^2), as the
weighted summation below proves. Factorial and exceptional
prime losses are O(n log n). Therefore

    log k_h=o(h^2),
    log2 J_h <= [299/20+(13/2)log2(a)]h^2+o(h^2).       (INDEX*)

At a=3, INDEX* is strictly below 2K_h by
[299/20-(13/2)log2(3)]h^2+o(h^2)=4.64774...h^2+o(h^2).
Combined with Q-SHAPE on the same cofinal sequence it gives a
2.32387...h^2 primitive margin, as derived on the research page.
Q-SHAPE remains open.
The sharper proposed image bound remains open and is not needed for this implication.

The local argument is independent of eta. The a=5 source has the
same qualitative index-ideal estimate but INDEX* has no positive
numerical value-height budget there. No cyclic control is excluded.


## The external fixed-base theorem and its quantifiers

The [[../library/bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|Bugeaud-Corvaja-Zannier theorem bounds fixed multiplicatively independent powers]]
says that for integers $A,B\ge2$ with no nontrivial relation
$A^uB^v=1$, and every $\epsilon>0$, one has
$\gcd(A^n-1,B^n-1)<\exp(\epsilon n)$ for all sufficiently large
$n$. Its threshold is ineffective. Here $a$ is fixed and odd,
so the fixed pairs $(a^9,2^9)$ and $(a^{15},2^{15})$ meet every
hypothesis. No moving-base or growing-dimension variant is used.

For $L\ge L_0(\epsilon)$, each logarithmic gcd is at most
$\epsilon L$. Its weighted contribution to $\log G_n$ is at
most $\epsilon n$ per $L$, so at most $2\epsilon n^2$ in total.
The finitely many $L<L_0$ contribute $O_\epsilon(n)$.
Thus $\log G_n=o(n^2)$, proving the claimed asymptotic conclusion.

## Source reading and author reconstruction

The consumed artifact is the four-page author copy of the theorem
published in Math. Z. 243 (2003), 79-84, DOI
10.1007/s00209-002-0449-z. Its theorem and Remark (5) already have
a scoped source-statement examination on the library card. The
following is an author reconstruction of the needed implication;
it is not independent verification of the paper. The standard
rational finite-place Subspace Theorem remains an external premise.

If the reduced denominator $d_n$ of $(b^n-1)/(a^n-1)$ were at most
$a^{(1-\epsilon)n}$ on an infinite sequence, use the coordinates
$z_j=(b^{jn}-1)/(a^n-1)$, $1\le j\le k$, and the geometric
truncation coordinates $a^{-sn}b^{jn}$. There are $hk+h+k$
coordinates. Clearing by $d_na^{hn}$ and multiplying the selected
linear forms at the finite places and infinity gives

$$O\bigl(d_n^{hk+h+k}b^{k^2n}a^{-hkn}\bigr).$$

Choose fixed $k$ with $\epsilon k>2$, then fixed $h$ sufficiently
large; the exponent of $a$ is
$h(1-\epsilon(k+1))+(1-\epsilon)k$, so the product decays
exponentially even after the $b^{k^2n}$ factor. The Subspace Theorem
gives a fixed nontrivial linear relation on infinitely many $n$.
After clearing denominators, multiplicative independence makes
distinct monomials $a^{un}b^{vn}$ distinct exponential bases; a
unique largest nonzero base cannot cancel infinitely often. Hence
the relation is a rational-function identity
$f(Y)/(X-1)+g(X,Y)/X^h=0$. Its pole at $X=1$ forces $f=0$,
then $g=0$, contradicting nontriviality. This yields the required
subexponential gcd bound after arbitrary choices of $\epsilon$.

The author copy's display (1) reverses the two sum signs; its later
linear forms have the consistent signs used in this reconstruction.
This is printed on page two, rather than a transcription error.
The proof was read on pages 1-4; page two was also checked visually
for that sign issue. No broader source-verification status is claimed.
