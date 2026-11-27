---
name: theory/spine_potential/L8956_paid_half_descent_windows/_proof
desc: "All post-reset first size windows are paid, with geometric band decay and an exact labelled late boundary. Complete argument and scope."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/L8956_paid_half_descent_windows/_proof

***

Take theta=3/20, s=1/4 and h(n)=floor(log_2 n) for n>=2. Let

```text
A(n)=sum_(0<=t<min(h(n),sigma(n)))lambda_t(n)^s.
```

Writing c=(3/2)^(1/4), the elementary inequalities
(11/10)^4<3/2 and 3^5<2^8 give

```text
A(n)<10 c^h(n) <=10 n^(3/20),
lambda_h(n)(n)^s<=n^(3/20).                         (PW)
```

The second estimate is used only for a head still open at h(n).
No binary-residue average is needed; these are worst-case bounds.
Combining (PW) with L8953's subcritical moment bound,

```text
sum_(n>=2)b(n)A(n) <=10||b||_(3/20)<infinity.
```

Also b(1)g(1) is finite, since b is summable and the full 1,2 cycle
resolvent is explicit. This pays that whole head, not just its first
step. No other positive cycle is discarded.

The paid part has a complete geometric source-band bound, for k>=1. With C_B
the constant in L8953's complete source-tail bound,

```text
sum_(2^k<=n<2^(k+1)) b(n)A(n)
  <=10 C_B 2^(3/20) 2^(-k/10).                    (PW-band)
```

This applies to the full b, including all completed ancestry. It pays
windows that occur after arbitrarily late original times. Thus it is
more than a bound for the first few ordinary renewals of each original
source. The original price of each ancestor is still carried in b.

## Exact outgoing late atoms and the remaining norm

For n>=2 with sigma(n)>h(n), set

```text
z(n)=T^h(n)(n),
r(n)=b(n)lambda_h(n)(n)^s,
ell(n)=sum_(j>=0,h(n)+j<sigma(n))lambda_j(z(n))^s.
```

The threshold is the ORIGINAL head threshold n/2, not z(n)/2.
The label n must therefore stay attached to the endpoint z(n).
For each finite remaining horizon H>=0 define

```text
A_H(n)=sum_(0<=t<=H, t<min(h(n),sigma(n)))lambda_t(n)^s,
ell_L(n)=sum_(0<=j<=L, h(n)+j<sigma(n))lambda_j(z(n))^s.
```

For the truncated head g_H of L8953, the exact identity is

```text
g_H(n)=A_H(n)
 +1_(H>=h(n), sigma(n)>h(n))lambda_h(n)(n)^s ell_(H-h(n))(n).
```

The second term is omitted when its indicator vanishes. The first part
contains exactly the original times below h(n); multiplicativity of
lambda gives exactly the remaining original times in the second part.
Inserting this identity into L8953's finite partition, before taking
any limit, retains the original source price and coefficient on each term.
All finite-horizon splits use a late atom only when the remaining
horizon is at least h(n) and sigma(n)>h(n). When sigma(n)=h(n), the
endpoint belongs to the next reset head instead. If sigma(n)=infinity,
ell keeps its entire actual future, including any cycle tail.

Splitting each head in L8953's extended Green identity, first at finite horizons, gives

```text
M=b(1)g(1)+sum_(n>=2)b(n)A(n)
     +sum_(n>=2,sigma(n)>h(n)) r(n)ell(n).           (LH)
```

The first two terms are now proved finite. The remaining statement is

```text
LATE-HEAD: sum_(n>=2,sigma(n)>h(n))r(n)ell(n)<infinity.
```

This is equivalent to HEAD and to the full fixed-v norm by (LH).
It remains open. The improvement is the proved removal of every paid
post-reset size window and the construction of its full boundary
measure, not a change in the target's truth value.

The outgoing labelled measure itself is summable, and its source tail
is explicit. From r(n)<=b(n)n^(3/20) and L8953's complete source-tail bound, a dyadic decomposition
gives, for R>=2,

```text
sum_(n>=R)r(n)
  <= C_B 2^(3/20)/(1-2^(-1/10)) R^(-1/10).          (LB)
```

Every outgoing endpoint satisfies n/2<z(n) and
z(n)+1<=(n+1)^d, d=log_2(3). These facts do not pay ell(n).
Replacing ell by a newly sampled or independently averaged future
would lose exactly the fixed late atoms required by the norm.
