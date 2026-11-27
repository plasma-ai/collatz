---
name: theory/g1_tower/L3747_normalized_outer_prices/periodic_failure
desc: "A positive-measure family of phase scales forces logarithmic complete raw energy on source 1, although its periodic multiplier has energy six."
tags: []
sources: []
created: 2026-10-28T15:12:13Z
updated: 2026-10-28T15:12:13Z
---

# theory/g1_tower/L3747_normalized_outer_prices/periodic_failure

***

### Statement

Fix the ordinary positive orbit n=1, x_(2j)=1, x_(2j+1)=2. Let N=2L,
let m be N or N-1, and define

    W_m=1+|F_m(s,u)|^2+|F_m(s,u^3)|^2,
    R_(N,m)=integral (1+|F_N(s,u^2)|^2)/W_m.

As L tends to infinity,

    R_(N,m)=Theta(log N),
    exp(B_(N,m))=Theta(log N),
    B_(N,m)-M_N=log log N+O(1).                           (6)

The constants refer to this one fixed source. Meanwhile h=1-s^2 has
complete energy exactly six for N>=2. Thus the raw construction is not
uniform even on this bounded control. This is stronger than a pointwise
corner counterexample: (6) is a full Haar integral statement.

### Exact graph and comparison of the two cuts

Set D_L(s^2)=sum_(j<L)s^(2j). Directly,

    F_N(s,u)=u(1+s u)D_L(s^2),
    F_N(s,u^2)=u^2(1+s u^2)D_L(s^2),
    F_N(s,u^3)=u^3(1+s u^3)D_L(s^2).                    (7)

For m=N-1 each raw graph in (7) loses precisely its final monomial.
Using |z-e|^2<=2|z|^2+2 for |e|=1 gives the two-sided comparison

    W_N<=5W_(N-1),       W_(N-1)<=5W_N.                  (8)

It therefore suffices to prove the first assertion of (6) for m=N.

### Lower bound: a positive-measure range of scales

Write s=exp(i theta), u=-exp(i eta), and restrict

    pi/L<=theta<=1/4,       |eta|<=theta/12,
    |sin(L theta)|>=1/2.                                 (9)

On this region |D_L|=|sin(L theta)/sin theta|. Since
3theta/4<=sin theta<=theta,

    1/(2theta)<=|D_L|<=4/(3theta).

Both |1+s u| and |1+s u^3| are at most 5theta/4. Hence
W_N<=1+2(5/3)^2<7. Also |1+s u^2|>=1, so the target ratio is at
least 1/(28theta^2). The eta interval has length theta/6. Integrating
there with normalized Haar measure proves

    R_(N,N)>=c integral_E dtheta/theta,                  (10)

for an absolute c>0, where E is the theta set in (9). In each full interval
[k pi/L,(k+1)pi/L], its middle two-thirds satisfy |sin(L theta)|>=1/2.
Their integral of 1/theta is at least 2/(3(k+1)). Summing for
1<=k<=floor(L/(4pi))-1 gives c' log L-O(1). This proves the lower bound
on the complete Haar ratio. No vanishing-width point has been assigned
positive mass without integration.

### Upper bound: there is only logarithmic loss

Put d=|D_L|^2<=L^2 and

    A=|1+s u|^2+|1+s u^3|^2.

Then

    V/W_N<=(1+4d)/(1+dA)
          <=1+4 min(L^2,1/A).                            (11)

The integer torus map (s,u) -> (s u,s u^3) has determinant two and
preserves normalized Haar measure. Its two image coordinates therefore
have joint Haar measure; this use of the covering occurs only after the
pointwise upper bound (11). If alpha,beta are their angles measured from
-1 in [-pi,pi], then

    A>=4(alpha^2+beta^2)/pi^2.

Integration of min(L^2,C/(alpha^2+beta^2)) over this square is
O(1+log L): split at radius 1/L and integrate 1/r outside it. This proves
the upper bound in (6), and (8) transfers both bounds to m=N-1.

The conclusion also extends to odd N. Appending one unit monomial changes
V by a pointwise factor between 1/kappa and kappa, by the shear bound in the [price proof](_proof.md). It changes W by a factor between 1/5 and 5, by (8)'s argument.
Comparison with the preceding even cut therefore preserves both bounds.
In particular no cofinal subsequence rescues this raw price on this cycle.

Finally, W_m>=1 and

    W_m<=(1+|F_m(u)|^2)(1+|F_m(u^3)|^2).

The cycle correction gives M_m<=log 6, so
0<=integral log W_m<=2log 6. Multiplying R_(N,m) by
exp(integral log W_m), a factor between 1 and 36, proves the energy
assertion in (6). The bound 0<=M_N<=log 6 gives its excess-price assertion.

### A repair and its limitation

The coupled-selector weight of the [price proof](_proof.md) repairs the
unbounded overhead, but the original logarithmic mass remains to estimate.
The raw ratio is large on a family of shrinking two-dimensional regions;
ordinary spatial samples need not resolve their full integral. Bounded
sample values therefore do not establish a uniform overhead.
Neither this cycle failure nor its repair resolves the H1 upper estimate.
