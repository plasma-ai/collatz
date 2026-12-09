---
name: theory/spine_potential/L8959_labelled_second_window_bounds/_proof
desc: "The exact labelled split, a Holder source estimate, and the paid contracted-endpoint cohort."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L8959_labelled_second_window_bounds/_proof

***

Let h=floor(log_2 n), z=T^h(n)(n), and suppose sigma(n)>h.
Write ell(n) for the full continuation from z up to the ORIGINAL
threshold n/2. Splitting at h further steps gives

```text
ell(n)=A2(n)+1_(sigma(n)>2h)lambda_h(z)^s ell2(n),
A2(n)=sum_(0<=j<h,h+j<sigma(n))lambda_j(z)^s,
ell2(n)=sum_(j>=0,2h+j<sigma(n))lambda_j(T^(2h)(n))^s.
```

For a finite original horizon H, intersect each interval with t<=H.
The boundary times h and 2h occur only in the later interval. If the
half descent occurs at a boundary, that endpoint belongs to the next
reset head. Multiplicativity of lambda proves the finite identity
before taking any nonnegative limit.

For n=2^h+r, 0<=r<2^h, the two paths from n and r share their first
h parity bits. Their difference after h steps is therefore 3^o_h(r):

```text
T^h(2^h+r)=3^o_h(r)+T^h(r).
```

The residue 0 is used only in this identity, not as a positive source.

## Contracted endpoints under complete b

If z<n, positive carry gives lambda_h(n)<=z/n<1. A continuation from z
to threshold n/2 stops no later than its continuation to threshold z/2.
Thus, as an inequality of extended nonnegative sums,

```text
L(n)<=lambda_h(n)^s g(z),   z<n.
```

Its second window costs at most

```text
lambda_h(n)^s A2(n)
 <=sum_(j=0)^(h-1)c^j <c^h/(c-1)<=n^kappa/(c-1).
```

Since kappa<1/4, the complete b pays this bound by L8953's moment theorem.
The comparison is not a uniform contraction: z/n can approach one,
and expanded first endpoints z>=n are not covered.

More generally, worst-case growth pays every first
floor(a log_2 n) steps under b whenever
a<1/log_2(3/2), since the corresponding power a*kappa is below 1/4.
This observation does not control infinitely many windows.

## Original v pays the whole second window

Put N=2^h and a(n)=2^v_3(n+1). The first h parity bits over B_h are
uniform over binary words: each word specifies one residue modulo 2^h
by successive parity lifting. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) Thus for every beta,

```text
E_(B_h) lambda_h(n)^beta = phi_beta^h.
```

For 1<q<log_2 3, divisor expansion gives

```text
sum_(n=1)^(2N-1)a(n)^q
 =(2N-1)+(2^q-1)sum_(j>=1)2^(q(j-1)) floor(2N/3^j)
 <=4N/(3-2^q).
```

Apply Holder with q=3/2 and conjugate exponent 3. Since n+1>=N,

```text
sum_(n in B_h)v(n)lambda_h(n)^s
 <= N^(-s)[4/(3-2^(3/2))]^(2/3) phi_(3/4)^(h/3).
```

For each SAME n, multiplicativity and worst-case growth in the next
window give

```text
sum_(t=h)^(2h-1)lambda_t(n)^s
 <=lambda_h(n)^s c^h/(c-1).
```

Combining these inequalities proves the claimed band bound. Strict
concavity gives phi_(3/4)<1, and kappa<s, so the band bounds sum.
Stopping at the original half threshold can only reduce them.

The proof does not apply the divisor estimate to b. Its current tail
bound alone would spend a second factor n^kappa and lose the exponent:
s-2kappa<0. This is a failure of that crude lift, not a counterexample
to the actual b-weighted second-window estimate.

## Canonical coasting controls

The coasting rows constructed in
[[theory/spine_potential/L8955_half_descent_power_rows/_index|the smooth-row obstruction]]
use a prescribed word of length L=BJ+1 and source
m=residue+lift*2^L, with lift>=2, q=3^A/2^B<1 and 2q^J>1.
Their checkpoint sources n_j have first half-descent lengths L-jB.
Positive carry gives n_j>=q^j m>m/2>=2^L. Hence
sigma(n_j)<=L<=h(n_j): all displayed row heads are already paid by
their first window.

This is a scoped observation about those canonical witnesses, not a
bound for their incoming endpoint's future. The retained exact checks
cover (A,B,J)=(5,8,13),(41,65,60). Affine-center tests likewise keep
v(m)(9/128)^s after the three displayed resets from m=3^J-1; they
never replace that original price by a free v at the new center.
