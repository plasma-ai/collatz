---
name: theory/g1_tower/L3782_general_toll_grouping_charge/_proof
desc: Unique dyadic minima, interval coverage, and an actual-integer cancellation counterfamily.
tags: []
sources: []
created: 2026-10-27T09:56:58Z
updated: 2026-10-27T09:56:58Z
---

# theory/g1_tower/L3782_general_toll_grouping_charge/_proof

***

Use the notation on the card. Each A_i is positive odd because the complete
stretch starts with an even letter. Its first even contribution also gives
A_i>=3^o_i. The full prefix identity follows by composing the exact reset
equations; it retains every shallow step and every joining bank.

Let j be the first carry index omitted from the bank group. Such j exists
since r>=2. The bank and carries of indices less than j sum to
3^(D-D_j)2^beta_j m_j, where D_j=sum_(i<j)D_i and m_j is an actual
odd bank. Every other included carry has dyadic valuation strictly above
beta_j. Thus the bank group's dyadic valuation is exactly beta_j.
Every carry-only group starts at or after j; its unique first odd term
gives v2(y_G)=beta_(a_G). It follows that q=beta_j.

For a carry-only group positivity and the exact dyadic valuation give

```text
out(y_G) >= 3^(alpha_(a_G)-alpha_(b_G)) A_(a_G)
             /3^(v3(y_G)-alpha_(b_G)).               (1)
```

If the bank group contains a carry with last index b, then
y_bank>=3^D M and

```text
2^q out(y_bank)
 >= out(M) 3^(sum_(h<=b)D_h)
              /3^(v3(y_bank)-alpha_b).               (2)
```

Here dropping the nonnegative v3(M) contribution only weakens the bound.
For a singleton bank q=0 and its contribution is exactly out(M).

The interval [0,b] from (2), together with all intervals (a_G,b_G] from
(1), covers every carry index except possibly the first indices a_G>b.
Indeed an uncovered index belongs to some group; if it is not that group's
first member then it is in (a_G,b_G], and if it is in the bank group it is
in [0,b]. Overlap only increases the nonnegative covered depth sum.
Multiplying (1)-(2) proves the stated multiplicative inequality. Every
index in U is a distinct first index of a carry-only group. Using
A_i>=3^o_i for those indices replaces its uncovered D_i by d_i.

For every group out(y_G/C)=out(y_G)/out(C); multiplication proves the
primitive-budget identity. In addition, if I_* is the gcd of the outside
parts of all carry-only sums, then

```text
g=gcd(m_k,I_*).                                      (3)
```

This follows prime by prime outside {2,3} from
y_bank=X-sum_(carry-only G)y_G and X=2^K m_k. With
lambda=log_2(X/(3^D M)), the bound also gives the exact useful ceiling

```text
K-B_prim <= r log_2 g-log_2 m_k+lambda+log_2(M/out(M))
             +log_2(3)(sum_(i in U)d_i+Gamma).        (4)
```

## When the terminal toll gives the exact charge

For a group with last carry index l, every earlier term, including the
source if present, is divisible by 3^(alpha_l+D_l). If
nu_l=v3(A_l)<D_l, the last carry is therefore the unique term of least
ternary valuation. The group's contribution to Gamma is exactly nu_l.
For a singleton carry the same conclusion holds without this condition.
Strict decrease of all source-and-carry ternary valuations suffices for
Gamma<=sum_i nu_i, but is not assumed in the general theorem.

## An actual counterfamily to the smaller charge

For every even t>=2 choose depths (1,1,1), stretches 00 and 0, and

```text
M=8*3^(t-1)-1,
(m_0,m_1,m_2)=(M,3^t,(3^(t+1)+1)/4),
(A_0,A_1)=(3,1),      K=5, D=2.
```

These are positive odd banks. The first exit is
3M-1=4(2*3^t-1), with exact even gap 2. The next exit is 3^(t+1)-1,
with exact even gap 1. Since t+1 is odd, the last displayed bank is odd.
This verifies the complete word on the original integer 2M-1.

The eliminated terms are (9M,9,8). Group the bank with the first carry:

```text
(y_bank,y_other)=(8*3^(t+1),8),
C=8,     B_raw=B_prim=3,     Gamma=t,     sum_i nu_i=1.
```

The weaker bound with uncovered D_i and Gamma replaced by sum_i nu_i
would assert B_raw>=log_2 M, false because M>8. Its deficit is unbounded.
For t=2 the complete interval is
45,68,34,17,26,13,20,10, with banks (23,9,7).

The repaired inequality gives 8>=M*3^(1-t)=8-3^(1-t), as required.
The primitive point is (3^(t+1),1), so its coefficients are both one,
but its residual dyadic clock K-v2(C) is only 2. This family uses different
finite original integers. It supplies neither an infinite H1 realizer nor
a contradiction to an estimate restricted to one fixed original source.

All comparisons that lower-bound a group by one positive term fail when
the 3x-1 tolls are substituted with their negative sign. The multiplier-five
closing comparison is separate and unfavorable. No control cycle is excluded.
