---
name: research/g0_cycles/shared_integer_values/residual_shadows/periodic_lanes
desc: >-
  A primitive literal family with an exact cyclic factor, a smaller residual polynomial and arbitrarily high source values.
tags: []
sources: []
created: 2026-10-27T19:34:58Z
updated: 2026-10-27T19:34:58Z
---

# research/g0_cycles/shared_integer_values/residual_shadows/periodic_lanes

***

This proves [[theory/g0_cycles/L2512_periodic_lane_factorization/_index|L2512]]
at author standing. Use the
[source and certificate conventions](_index.md#source-and-certificate-conventions).
No uniform strict bound is asserted.

## Literal construction

Let n,m be coprime integers with n<m<2n and B=2^m>A=3^n.
Let epsilon be the upper mechanical word of length n and total m,
and repeat it r=pq times, where p,q>=2 are coprime. Choose distinct
nonzero phases i,j with epsilon_i=epsilon_j=2. Let U and V be binary
words of full periods p and q. In block b set

```text
f_(nb+i)=1+U_(b mod p), f_(nb+j)=1+V_(b mod q),
f=1 elsewhere, s_k=log_2 f_k,
e_k=epsilon_k+s_(k+1)-s_k.
```

A decrease in s can occur only after a phase whose epsilon is two.
Thus every e lies in {1,2,3}. The vector f is stable because
f_k<2^epsilon_k, and f_0=1. The actual prefix sum is T_k+s_k,
so K times that sum minus Ek is nonnegative and vanishes at zero.
The displayed cut is a permitted minimum-discrepancy cut.

Any period L of e has mL/n integral, hence n divides L. Since the
mechanical word repeats every n, the recovered s then has the same
block period L/n. The two distinct lanes force that period to be
divisible by p and q. Therefore the literal word is primitive.
This uses its actual labels and closing edge, not a separate matching.

## Exact factorization

Put Y=X^n and

```text
G_l(Y)=sum_(a=0)^(l-1) B^a Y^(l-1-a),
P_0(X)=sum_(k=0)^(n-1) 2^T_k X^(n-1-k),
c_i(X)=2^T_i X^(n-1-i),
U_p(Y)=sum_a U_a B^a Y^(p-1-a),
V_q(Y)=sum_a V_a B^a Y^(q-1-a),
H=((X^(npq)-B^(pq))(X^n-B))/((X^(np)-B^p)(X^(nq)-B^q)),
R=P_0 G_p G_q+c_i U_p G_q+c_j V_q G_p.
```

The denominator root sets intersect precisely in X^n=B. Their product
therefore divides the numerator over the rationals, and monic division
makes H integral. H is monic, divides F_0 and has a power-of-two
constant term. The repeated base contribution to P_f is P_0 G_(pq).
The p-periodic lane contributes c_i U_p G_(pq)/G_p; the q-periodic
lane contributes c_j V_q G_(pq)/G_q. Since
G_(pq)=H G_p G_q, this proves P_f=HR exactly.

Define D_l=B^l-A^l. Evaluation gives

```text
h=H(3)=D_(pq) D_1/(D_p D_q)>0,
S=D_p D_q/D_1, D=hS,
g=h*gcd(S,R(3)), deg R=n(p+q-1)-1.
```

The content identity follows by taking the integer gcd of D=hS and
P_f(3)=hR(3). It retains full prime powers.

For every root z of H, z^K=Q. Consequently
F_+(z)=Q(z-3) and F_-(z)=Q(3-z)/z. Taking products over roots,
the latter denominator is, up to sign, the constant term of H.
All factors beyond H(3) are powers of two. Since H(3) divides the
odd integer D, which is prime to three, both resultant cores equal h.
Multiplicativity of the resultant yields

```text
C_pm0=C_pm=h*gcd(core Res(F_+,R),core Res(F_-,R)).
```

Indeed h_0=f and B(f)=0, so the extra initial stable observations
add nothing in this family. This proof specializes the positive
certificate convention of
[[theory/g0_cycles/L2507_opposite_anchor_consumer/_index|L2507]];
it does not replace its nonvanishing assertion by a numerical test.

## Source height

Inverse positivity for the balanced closed system gives
x=M^(-1)f>=M^(-1)1=x_base, hence y_k=x_k/f_k>=x_base,k/2.
For every rotated mechanical prefix of length a, the exponent sum
is at least ma/n-1. Its contribution to the base numerator is at least
3^(n-1)/2, since 2^(m/n)>3. Therefore

```text
min x_base >= n*3^(n-1)/(2(B-A)),
min y >= n*3^(n-1)/(4(B-A)).
```

Taking arbitrarily large prime n and m=ceil(n log_2 3) makes
B<2A, gcd(n,m)=1 and min y>n/12. Two eligible nonzero lanes exist
for all sufficiently large n. Thus no bounded-height cutoff removes
this construction. For a fixed such base, taking p=t,q=t+1 gives
log h/log D tending to one: log D is pq log B+O(1), whereas
log S is (p+q-1)log B+O(1). Since g>=h, no bound
g<=D^(1-delta) with a fixed positive delta can hold throughout any
fixed minimum-height tail of this domain.

## Exact tests and remaining obligation

The retained grid has twenty parameter records at p=2,q=3, bases
(n,m)=(5,8),(17,27),(29,46),(41,65),(94,149), two lane pairs
and two binary styles. Two records duplicate parameter choices.
The evidence recomputes both complete certificates, all heights and
the factor identities; both strict bounds hold in this finite grid.

At n=29,m=46,i=1,j=27,U=(0,1),V=(0,0,1), the primitive
174-state source has min y>211, g=h and C_pm0=C_2=155g.
Here gcd(D,C_2)=g. The third actual stabilized observation reduces
the accumulated certificate to g; this is one example, not a
uniform third-state supplier. Source minima in the grid exceed 2002.

The [[research/g0_cycles/shared_integer_values/residual_shadows/denominator_shadows|full denominator-shadow construction]]
shows why the smaller residual problem cannot be replaced by an
exact-content identity. Its uniform strict estimate remains open.
