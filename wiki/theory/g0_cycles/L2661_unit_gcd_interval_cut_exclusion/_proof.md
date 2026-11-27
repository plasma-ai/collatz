---
name: theory/g0_cycles/L2661_unit_gcd_interval_cut_exclusion/_proof
desc: "Integer partition amplitudes force an exponential near-resonance; exact small cells and L328 exclude it."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2661_unit_gcd_interval_cut_exclusion/_proof

***

Write S_i=sum_(j<i)e_j and w_i=3^(K-1-i)*2^S_i. The ordered integer rows
give D*x_0=rho, where rho=sum_i w_i>0; in particular D>0. For a set T of
positions and each cyclic start s let U_T^(s) be the partial carry with only
the terms of T retained. Define kappa_s=U_S^(s)/D and
kappa'_s=U_(S^c)^(s)/D. Then

```text
x_s=kappa_s+kappa'_s,
2^e_s*kappa_(s+1)=3*kappa_s+1_S(s),
2^e_s*kappa'_(s+1)=3*kappa'_s+1_(S^c)(s).
```

Both amplitudes are strictly positive because S and its complement are
nonempty. Anchor outside S. Changing its prefix heights by z changes the
zeroth carry from rho to rho+(2^z-1)*U_S. Thus target admission is exactly
D dividing (2^abs(z)-1)*U_S, with negative z interpreted using that two is
a unit modulo D. Under the theorem's gcd hypothesis, D divides U_S. Source
integrality gives D dividing its complementary carry too. Every cyclic
amplitude is an integer: propagation gives a dyadic rational, whereas its
partial-carry expression has odd denominator dividing D.

Let S have length t and exponent total n. At its ending boundary q, the
homogeneous complementary amplitude is divisible by 3^t. Following the
complementary interval back to the starting boundary shows that kappa_q
is divisible by 2^(A-n). Therefore

```text
x_q >= 3^t+2^(A-n).
```

At the other boundary p the analogous inequality is
`x_p>=3^(K-t)+2^n`. Multiplying gives the strict bound

```text
x_p*x_q > 3^K+2^A.                                      (1)
```

If the source is the fixed odd state 1, including a repeated presentation,
it cannot be split into two positive integer amplitudes. Otherwise every
source state is at least three. Multiplying the source rows yields

```text
2^A = product_i (3+1/x_i),       3^K<2^A<4^K,
```

so K>=2 and K<A<2K. At every rotation, positive letters give
`S_i<=A-K+i`. Summing the geometric bound on the carry gives

```text
x_s <= B=2^(A-K)*(3^K-2^K)/D
          = ((3/2)^K-1)/r_D,       r_D=1-3^K/2^A.
```

Together with (1), this requires B^2>3^K+2^A and hence

```text
r_D < (sqrt(3)/2)^K.                                    (2)
```

Indeed (1) implies B>3^(K/2), whereas B<(3/2)^K/r_D.

## Exact finite reduction

The retained helper
`wiki/research/g0_cycles/trace_integrality/cofactor_slices/evidence/util/cut_amplitudes.py`
tests all 298,475 pairs with 2<=K<=1200 and 3^K<2^A<4^K. It tests the
stronger necessary inequality B^2>3^K+2^A using integers. Exactly the
following cells survive:

| K | A | D | All positive words | Ordinary admitted words |
| --- | --- | --- | ---: | ---: |
| 3 | 5 | 5 | 6 | 0 |
| 5 | 8 | 13 | 35 | 0 |
| 8 | 13 | 1631 | 792 | 0 |
| 10 | 16 | 6487 | 5005 | 0 |
| 17 | 27 | 5077565 | 5311735 | 0 |

For each surviving cell it enumerates every increasing prefix sequence
`0=S_0<S_1<...<S_(K-1)<A`, checks that the count is binomial(A-1,K-1),
and computes the complete carry modulo D. No carry is zero. This covers
all positive words, not only primitive words or chosen representatives.
The density scan does not rely on a monotonicity break or floating-point
comparison. Every failed check raises even under Python -O.

## Infinite tail

[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective bound]]
gives, with p=A and q=K,

```text
A/K-log_2(3) > 1/(360*K^(143/10)).
```

Put t0=ln(2)/(360*K^(133/10)). Then
`r_D>1-exp(-t0)>t0/(1+t0)`. The elementary bounds 2/3<ln(2)<1 imply
t0>1/(540*K^(133/10)) and 1+t0<4/3, so

```text
r_D > 1/(720*K^(133/10)).                               (3)
```

For every K>=1201 the right side exceeds (sqrt(3)/2)^K. The retained exact
certificate is

```text
4^(5*1201) > 3^(5*1201)*720^10*1201^133,
4^5*1201^133 > 3^5*1202^133.
```

The first is the tenth-power inequality at K=1201. The second propagates
it by induction because (1+1/K)^133 decreases. Thus (2) and (3) contradict
each other. This proves the exclusion in every remaining length.

L328 is consumed at its recorded tier-1 standing and explicit reliance on
Rhin's published proposition. This proof does not rederive that proposition
or inherit an independent tier from its dependency. The finite computations
and their infinite reduction are author-recorded.
