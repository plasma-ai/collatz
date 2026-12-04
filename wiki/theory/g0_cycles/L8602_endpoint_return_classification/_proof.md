---
name: theory/g0_cycles/L8602_endpoint_return_classification/_proof
desc: "Classification of genuine endpoint cancellations involving two terminal labels. Author argument."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# theory/g0_cycles/L8602_endpoint_return_classification/_proof

***

Call a genuine crossing triangle type H if one label is in the initial
cluster and two labels are in the terminal cluster. All three heights are
distinct; pair reductions are kept separate. For two such triangles, exact
cancellation of every positive-degree Q coefficient in (WP) forces the
hypotheses of the synchronization lemma, for every sufficiently large BOD source. Thus every
distinct close type-H/type-H EA residual supplies an original strict pair.

Here is the full argument, including the return-length issue. Use labels
a low and b<c high. Write

```text
x_a=mu_a*x0+b_a,       x_i=Q*v_i*x0+a_i (i high),
weights=(Q*L,H_b,H_c), U=u/g,
```

where g is the actual primitive divisor and u the actual signed unit.
Orient the primitive vector by the temporal order (a,b,c); an overall sign
change from annular sorting changes its actual signed unit oppositely and
leaves the normalized form unchanged.
All coefficients are fixed in the formal-Q bookkeeping; this asserts no
stability of the gcd or unit as a source is varied. The positive-degree
coefficients of the normalized form are

```text
A2=U*L*(v_c-v_b),
A1=U*(H_c*v_b-H_b*v_c),
B1=U*L*(a_c-a_b).
```

A2 is nonzero. Consequently two type-H forms whose higher coefficients
match have equal ratios

```text
R0=(a_c-a_b)/(v_c-v_b),
R1=(H_c*v_b-H_b*v_c)/(L*(v_c-v_b)).                (HR)
```

At the virtual value Q*x0=-R0 each upper return closes: x_b=x_c.
Such a fixed point has odd numerator and odd denominator, since the
return word has positive exponents and denominator 2^F-3^r. Backward
recurrence y_i=(2^e*y_(i+1)-1)/3 preserves 2-adic oddness. Starting from
the latest return endpoint therefore makes the entire union of the two
upper intervals a literal odd rational trajectory. Determinism puts both
returns on one primitive periodic word, of length p and exponent sum F0.
Their lengths and sums are r_i=m_i*p and F_i=m_i*F0. This virtual cycle
may be negative; no positive rational cycle exclusion is being assumed.

Put d_i=h_c-h_b, B_i=H_b/L (a power of 2), and
rho_i=3^r_i/2^F_i. Then

```text
R1=B_i*(2^-d_i-rho_i)/(rho_i-1)
  =-B_i*(1+(1-2^-d_i)/(rho_i-1)).                (RR)
```

We prove r1=r2, F1=F2, d1=d2 and B1=B2.

Uniform height estimate. On every nonclosing BOD arc, its affine constant
C and multiplier P obey 0<=C/P<=C_* for an absolute C_*. To see this,
each full block multiplies by at least lambda=81/64>1, and there are at
most six partial-block steps, each multiplying by at least 3/8. Hence
prefix multipliers have an exponential lower bound, and
C/P=(1/3)*sum_j(prefix_multiplier_j)^-1 is bounded by a geometric series.
The BOD minimum tends to infinity. Thus, uniformly in the arc,

```text
d=r*log2(3)-F+theta+epsilon_arc,
-1<theta<1,   0<=epsilon_arc<epsilon,             (HE)
```

where epsilon can be taken below 1/100 eventually. These are inequalities
for the heights of the actual positive source states, not virtual states.

First assume F_i>d_i for both returns. In (RR), v2(R1)=v2(B_i), so
B1=B2. Write f_i=(1-2^-d_i)/(rho_i-1); then f1=f2.

If the common primitive multiplier exceeds 1, the actual returns grow,
so d_i>0 (d_i=0 would be a pair reduction). Then v2(f_i)=F_i-d_i.
If m1!=m2, equality of these valuations and (HE) give

```text
|m1-m2|*(2F0-p*log2(3)) < 2+epsilon.              (RL)
```

For p>=5 this is impossible since F0>=p and
5*(2-log2(3))>2.075. For p<=4, any growing primitive word in the alphabet
{1,3}, other than the all-one period, has p=4,F0=6; this also contradicts
(RL). The all-one case has p=F0=1. If r2=r1+Delta with Delta>0, valuations
give d2=d1+Delta. Put t=2^-d1<=1/2, a=(3/2)^r1,
b=(3/2)^Delta and c=2^-Delta. The equality f1=f2 implies

```text
t=a*(b-1)/(a*(b-c)+c-1)
  >(b-1)/(b-c)>=1/2,
```

because b+c>=2. Contradiction. Therefore m1=m2 in the growing case.

If the common primitive multiplier is less than 1, any return with that
multiplier is a contracting nonclosing BOD arc. The uniform block growth
bound bounds its length by an absolute constant. Its positive virtual
fixed point thus belongs to a fixed finite set. Eventually every actual
source state exceeds all those fixed points, so these returns strictly
decrease and d_i<0. Now v2(f_i)=F_i. Equality forces F1=F2 and hence
m1=m2. In both cases, equality in (RR) then forces d1=d2.

It remains to handle F_i<=d_i. From (HE), F>=r and epsilon<1/100,

```text
F<=d  implies  r*(2-log2(3))<1+epsilon.
```

Thus r=1 or 2, the word is all ones, and d=F=r. The common virtual
primitive period is the all-one period. For any all-one return, the odd
denominator of R1 after dyadic factors are removed is

```text
(3^r-2^r)/gcd(3^r-2^r,2^d-1).
```

It equals 1 for r=1,d=1, and 5 for r=2,d=1 or 2. For r=3 and 4 the possible
denominators are respectively 19 and 65. For r>=5, (HE) bounds the
denominator below by 2^(r-2-epsilon)>5. Therefore the matching return
must have the same r. At r=2 the factors for d=1 and 2 are -7/5 and -8/5;
their ratio 8/7 is not a power of 2, so d also matches. Equality then fixes
B. This proves the assertions including the exceptional short words.

Now the two raw coefficient vectors divided by their L factors agree.
Their actual primitive ordered integer vectors therefore agree. Their low
coefficient is odd: after making the smaller upper weight 1, the other upper
weight is a distinct power of 2 and their difference is odd, as is its
primitive divisor. The common virtual period and equal return lengths
imply that the actual upper segments b to b' and c to c' are the same
word. Their multiplier P satisfies v_b'=P*v_b and v_c'=P*v_c.
Matching A2 consequently forces u2/u1=1/P. All hypotheses of the synchronization lemma hold.

**Standing: proved at author scope, eventual in the BOD family.** This
proof uses the source's uniform minimum growth and its {1,3} nonclosing
alphabet. It does not require the two highest labels to coincide, a fixed
support radius, a guessed normalizer, or a finite orbit-height bound. It
applies to a formal EA cancellation with the actual units even when their
contents are large; it does not pay the other aligned cases of the remaining-gap account.

## Mixed crossing types cannot cancel

Call a genuine crossing triangle type L if two labels a<b are low and one
label c is high. Write their weights as (Q*L_a,Q*L_b,H_c), and put

```text
z_ab(x0)=(L_a*x_b-L_b*x_a)/(L_a-L_b)=M*x0+B.
```

Its higher polynomial coefficients satisfy

```text
A2=U*(L_a-L_b)*v_c,
A1=-U*(L_a-L_b)*M,
B1=U*(L_a-L_b)*(a_c-B).                         (LR)
```

If these match a type-H form, its virtual periodic trajectory from the endpoint return classification
must have x_c=B. In particular B must be a 2-adic odd rational periodic
point for a word in {1,3}.

Let S be the exponent sum before a, let F be the exponent sum from a to b,
and d=h_b-h_a!=0. The forward intercepts obey b_0=0 and, at every positive
index i, b_i has odd numerator over 2^E_<i. Also

```text
B=(2^d*b_b-b_a)/(2^d-1).
```

If F>d and d>0, the first numerator term has the uniquely smaller binary
valuation, giving v2(B)=d-S-F<0. If F>d and d<0, clear the negative power
first; the result is v2(B)=-S-F<0. Neither can be an odd periodic point.
By (HE), F<=d is possible only for an all-one word of length 1 or 2 with
d=F. The complete remaining odd cases are

```text
(a,b)=(0,1): B=1;
(a,b)=(0,2): B=5/3;
(a,b)=(1,3): B=3, with initial word 111;
(a,b)=(2,4): B=5, with initial word 1111.
```

For length 1, B=2*b_a+1 is odd only at a=0. For length 2,
B=(8*b_a+5)/3 is odd only for S<3; the source exponents then give exactly
the three length 2 cases listed. At S=3 the numerator is even, and at S>3
it is nonintegral at 2.

None of 1,5/3,3,5 lies on a periodic literal word in {1,3}: 1 has next
valuation 2; 5 has next valuation 4; and 5/3 maps to 3, then 5. Thus a type-H
and a type-L form cannot have all their higher coefficients match.

**Standing: proved at author scope, eventual in the BOD family.** This
retains the +1 constants. The exclusion specifically uses the actual
valuation 2 at 1 and valuation 4 at 5 for 3x+1, together with the source's
nonclosing alphabet; it is not an exclusion of native integer control cycles.
