---
name: theory/g1_tower/pointwise_slack/L8847_tail_stopping_price/_proof
desc: |
  Complete author-recorded argument for L8847.
tags: []
sources: []
created: 2026-10-28T08:41:36Z
updated: 2026-10-28T08:47:00Z
---

# theory/g1_tower/pointwise_slack/L8847_tail_stopping_price/_proof

***

## The stopping rule

Separating the i=j term from later terms proves the recurrence. In an
infinite sequence, s_(j,i) tends to infinity, so the minimum is attained.
The rule stops at the first index attaining it. It retains every later
term through F_j, rather than replacing the whole sum by its minimum.

## Counting all terms near the minimum

Fix j. Put u_i=theta*sum_(j<=l<i)K_l, ell_i=theta*K_i and
b=(theta+rho)/theta. The intervals [u_i,u_i+ell_i) are consecutive,
disjoint, and have length at least ell_min=theta*h>1. Also
s_(j,i)=u_i+b*ell_i. Write S=S_j.

For an interval ending at or before S, the inequality s_(j,i)>=S
implies ell_i>=(S-u_i)/b. The remaining distance to S after that
interval is at most beta times the previous distance, where
beta=1-1/b=rho/(theta+rho)<1/10. If p such intervals are passed, the
distance before the last one is at least ell_min and at most
beta^(p-1)*S. Since S<=b*theta*K_j and b/h<1, this gives
p<=1+log2(K_j+1). There is at most one interval straddling S.
Among intervals starting at or after S, those with s_(j,i)<=S+v
number at most 1+v/ell_min, because their starts are ell_min apart.
Consequently, for every v>=0,

```text
#{i : s_(j,i)-S<=v} <= 3+log2(K_j+1)+v/ell_min.
```

Integrating this bound against (ln 2)2^(-v)dv, and using
ell_min>1 and 1/ln 2<2, yields

```text
sum_i 2^(-(s_(j,i)-S))
  <=3+log2(K_j+1)+1/(ell_min ln 2)
  <8+log2(K_j+1).
```

The identity expressing the sum as the integral of its counting function
follows term by term from 2^(-x)=integral_(v=x)^infinity (ln 2)2^(-v)dv.
Nonnegativity justifies the infinite interchange.

## Complete analytic price and its scope

For K>=2, 8+log2(K+1)<=4(K+1). Taking logarithms and summing proves
the claimed price. When K_j tends to infinity, (2+log(K_j+1))/K_j
tends to zero, so splitting off a fixed initial segment proves o(N).

Finally
s_(j,i+1)-s_(j,i)=(theta+rho)K_(i+1)-rho*K_i.
The hypothesis K_(i+1)>=K_i/12 makes this nonnegative because
theta>11rho. For example 3^7>2^11 gives theta>4/7>11rho.
Then the minimum is the first term.

For a positive floor path with D=K, the actual finite or infinite real
tail r_j is at most F_j. The theorem therefore prices the analytic
normalization of that tail. It supplies no upper bound on sum log(1/r_j)
from ordinary-source arithmetic. That separate input is
[[theory/g1_tower/pointwise_slack/L8853_ordinary_source_tail_supplier/_index|L8853]].

The clock-only sequence K_(2j)=j^3, K_(2j+1)=j, j>=2, illustrates the
limit. For j>=4 its stopping values are
S_(2j+1)=(theta+rho)j and
S_(2j)=theta*j^3+(theta+rho)j. Thus the total saving above theta*N is
of order n^2, whereas N is of order n^4. These clocks both tend to
infinity but do not provide a positive linear saving in this rule.
Finite CRT realizations are retained with every bank and floor;
no infinite ordinary-source realization is inferred.

This theorem is a real positive-sum estimate. Native minus lacks the
positive tail recurrence; native five changes the exponent theta and
the applicable floor. The theorem alone excludes neither control.
