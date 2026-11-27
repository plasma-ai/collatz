---
name: theory/g0_cycles/L2986_fixed_boundary_cycle_exclusion/_proof
desc: "For each fixed rotation boundary count an effective conditional exclusion holds, using a nearest-unit rotation also at noncoprime totals."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2986_fixed_boundary_cycle_exclusion/_proof

***

## Paid rotation criterion

Assume a primitive nontrivial positive ordinary unit source with A shortcut
rows, K odd rows, minimum m and the explicit premise
m<(2^18433/3)K^(17/3). Write Lambda=A log 2-K log 3>0.
Choose a unit p modulo A. On Z/A put J={-p*i:b_i=1}; let d count its
cyclic boundaries. A source rotation translates J and preserves d.

If gcd(u,q)=1 and q^2|p/A-u/q|<1, the interval/grid argument of
[[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977 supplies the block discrepancy and repetition mechanism]].
A q-row block follows a translated grid to accuracy below 1/q. Each of
the d/2 circular intervals has counting error below three. Splitting any
prefix into full blocks and a remainder of fewer than q rows gives

    |k_i-i*K/A| < 3*d*A/(2*q)+q.

The mean is K/A even when p differs from K. Also

    log2(3^k_i/2^i)
       =(k_i-i*K/A)*log2(3)-i*Lambda/(A*log(2)).

The last term is nonpositive. The closed affine rows give
x_i<exp(Lambda)*(3^k_i/2^i)*m. Distinct positive odd labels, sorted
as n_j>=2j+1 for j=0,...,K-1, give

    exp(Lambda)=product_j(1+1/(3*n_j))
      <=product_(j=0)^(K-1)(1+1/(j+1))=K+1,

with a strict inequality in the nontrivial case. Thus, for
c=158497/100000>log2(3), every label is below 2^L where

    L=ceil(c*(3*d*A/(2*q)+q))+18435+7*ceil(log2(K+1)).

Let ell=p^(-1) modulo A. The length-L parity window changes at most dL
times along the cyclic ordering i,i+ell,... . If A>dL, two distinct
phases share an L-window. Their ordinary labels are congruent modulo 2^L
and both lie in (0,2^L), so they coincide, contradicting primitivity.
All rows and both seams are on the same ordinary source.

## Fixed boundary count, including noncoprime totals

Choose p to be the first integer at least K coprime to A. An interval of
L consecutive integers contains

    L*phi(A)/A + error,  |error|<=2^omega(A),

coprime integers, by inclusion-exclusion. Therefore p-K is at most
ceil(2^omega(A)*A/phi(A))+1. Elementary factorwise estimates give

    phi(A)>=sqrt(A/2),
    2^omega(A)<=64*A^(1/4).

For the latter, primes at least 17 contribute 2<=p^(1/4), and the six
smaller primes can each be bounded by an extra factor 2. Hence

    0<=p-K<=64*sqrt(2)*A^(3/4)+2=o(A).

For large A, p<A and p/A tends to alpha_star, since
Lambda<log(K+1). For each fixed d, fix a convergent q large enough that
3c*d^2/(2q)<1/2, and then choose A large enough that the additional
q^2*(p-K)/A approximation error fits. The displayed discrepancy and repetition
proof excludes this declared d_p<=d class without gcd(A,K)=1.

This is an effective procedure for a threshold, not an improved numerical
table. Its fixed retained first checks select p=13,21,83,613 at totals
20/12,32/20,130/82,970/612. Those small sources are not claimed excluded.
The unrestricted high-boundary class and finite remainders remain open.

## Exact coprime thresholds

For p=K, put alpha_star=log(2)/log(3). On 2^r<=K<2^(r+1), the exact
atanh series brackets in the evidence prove
A>A0=(158496/100000)2^r and
0<alpha_star-K/A<(r+2)(6932/10000)/(A0*(10986/10000)).
For each listed u/q, both endpoints of this interval have scaled distance
q^2|alpha-u/q|<1. The precise numerator u is retained in
`evidence/assets/convergents.json`; being a convergent is not required
for the finite criterion. In addition the evidence checks

    A0*(1-3*c*d^2/(2*q)) > d*(c*q+18436+7*(r+2)).

The positive left lower bound doubles in the next dyadic bracket; the
right side increases by 7d and is already greater than 7d. The error
bound decreases. This proves propagation to every larger K.

| r with K>=2^r | excluded d at most | q |
| --- | ---: | ---: |
| 22 | 13 | 485 |
| 24 | 20 | 1054 |
| 33 | 101 | 24727 |
| 36 | 145 | 50508 |
| 41 | 356 | 301994 |
| 53 | 2680 | 17087915 |
| 60 | 5984 | 85137581 |
| 64 | 16280 | 630138897 |
| 72 | 66266 | 10439860591 |
| 88 | 708570 | 1193652440098 |
| 104 | 16954134 | 683381996816440 |
| 124 | 514819365 | 630118245525664765 |
| 144 | 11708437012 | 325919355854421968365 |

The statement is for each fixed d, with a threshold depending on d.
It gives no exclusion for arbitrary growing boundary count. The minimum
hypothesis remains conditional, with
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 supplying its source-qualified motivation, not an upstream audit here]].
Literal forcing clearings multiply the height and change the minimum
premise. Negative labels, negative forcing and native multiplier five do
not satisfy the unit positive assumptions. The result is author-recorded.
