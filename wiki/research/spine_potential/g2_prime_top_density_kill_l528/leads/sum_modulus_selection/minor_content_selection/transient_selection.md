---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/transient_selection
title: First failure after a long exact prefix
desc: |
  A qualifying bad window separates finite recurrence order from
  connection degree. A long exact prefix removes the minimality
  requirement altogether and retains an integral selector at c=9/2.
tags: []
sources: []
created: 2026-10-21T01:10:15Z
updated: 2026-10-21T01:10:15Z
---

# First failure after a long exact prefix

***

**Standing.** Elementary author arguments and exact finite evidence by
Plasma AI, tier0. [[theory/g2_divergence/L805_long_prefix_first_failure_selector/_index|L805]]
proves the long-prefix selector. The finite comparison below refutes
one proposed inverse identification on an actual qualifying window.
The universal source-arithmetic alternative remains open.

## The inverse premise under test

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/minor_content_selection/first_failure_selection|first-failure
sketch]] asks whether an unavoidable large last direction can be used
to choose a later small selector. A proposed extraction identifies
the degree of an exact difference connection C with the finite
difference complexity L, and uses G=(1-X)C in
[[theory/g2_divergence/L804_first_failure_modular_selector/_index|L804]].
That identification is an additional hypothesis. A finite recurrence
is specified by both its connection and its numerator: if

```text
CB=P modulo X^m,
```

its order allowance is max(deg C,deg P+1), not necessarily deg C.
A finite initial transient can make the numerator control the order.
The test below retains the large unavoidable direction while adding
exactly such a transient. It tests an arithmetic input to the inverse
construction, not another chosen pivot height.

## A literal qualifying test

Use the sixteen literal channels in
[[theory/g2_divergence/L805_long_prefix_first_failure_selector/evidence/_index|the
evidence]]. Fifteen have length509 and the last is (1,1,1,-1).
The source prefix is

```text
a_0=a_1=1,
a_n=b_((n-2) mod16)[floor((n-2)/16) mod length], n>=2.
```

Flip exactly a_N at N=24577 and retain every sign through36864.
Any aperiodic continuation preserves the two finite certificates;
no unbounded sequence of bad levels is asserted.
The initial a_1 differs from the periodic channel continuation to
the past. Put

```text
e=r_0=8192,
G=(1-X^8144)(1+X^16+X^32+X^48), C=G/(1-X).
```

Then deg G=e, G(0)=1, its leading coefficient is-1, G(1)=0,
and its height and weight are1 and8. Exact convolution gives

```text
[GF]_(e+1)=-2,
[GF]_j=0 for e+2<=j<N,
[GF]_N=2.                                             (T)
```

The first window ends at3r_0=N-1. Independent finite-field polynomial
rank certificates give an actual F_23 jump at N_1=16382,
complexities8191 to8192, and window ranks8192 and8193. The complete
signed scan covers151005339 maximal runs, longest48. Its maximum
of1750R-231(i+k) is14399 at (i,k,R,sigma)=(9,12,11,-1).
Since243^250>2^1981, beta=log_2(243/128)>231/250, so

```text
E_(r_0)<14399/250<r_0/10.
```

Here k is the positive separation, and both signs and all intervals
inside[1,3r_0] are included. The window is in the specified actual
class before the integer height is examined.

## The transient does not remove the bad last direction

The r_0 polynomials X^j G, 0<=j<r_0, are independent height-one
members of Lambda_(r_0): their convolution indices are all at least
e+2, where (T) vanishes. Their values at1 are zero.

Monic division of any Q of degree at most2r_0 gives integral coordinates

```text
Q=G S+V, deg S<=r_0, deg V<r_0.
```

Subtracting the first r_0 shifts leaves the reduced coordinate vector
(V,S_(r_0)), of dimension r_0+1. Since the full matrix has rank r_0
and those shifts vanish, the rational kernel in these coordinates has
dimension one. This reduction is onto and integral; no saturation of
a guessed collection of short vectors is assumed.

The evidence proposes a primitive T of degree below r_0 from
X^(3r_0+1)H^(-1) modulo G, where H=(GF)_[0,e+1], and clears all
coefficients by their common gcd. It checks the resulting relation
in the original integer matrix. Write k=[TF]_(2r_0+1). In this input
k is even, and

```text
Q_*=T+(k/2) X^(r_0)G
```

has every original kernel coefficient zero. Its reduced coordinates
(T,k/2) have gcd one. A rational multiple of this vector is integral
only if the multiple is an integer. Therefore

```text
Lambda_(r_0)
  = direct_sum_(j=0)^(r_0-1) Z X^jG  + Z Q_*.          (K)
```

The sign convention T_42>0 gives Q_*(1)=6 modulo23. Its whole height
has41023bits. The complete row taking a polynomial to coefficient42
of its monic remainder modulo G has coefficient1-norm258, through
degree2r_0. The exact reconstructed coordinate satisfies

```text
T_42>258*2^(5r_0),  ||Q_*||_infinity<2^41023.          (H)
```

Every full rational spanning family has a member with nonzero Q_*
coordinate in (K), and every modular escape has such a coordinate.
That coordinate is an integer. Applying the entire remainder row
therefore gives height at least T_42/258>2^(5r_0) for that member.
Conversely Q_* escapes, and (K) supplies an integral basis below
2^41023. These are all-witness bounds, not heights of one chosen basis.

The finite recurrence on a sufficiently long prefix has order8192.
The independently certified earlier jump gives the lower bound; (T)
gives an order8192 recurrence throughout the prefix. But deg C=8191,
and C times the difference generating polynomial has a nonzero
coefficient in degree8191. Hence the numerator accounts for the
extra order. At length at least2*8192 the normalized minimal
connection is unique, by the elementary cross-polynomial uniqueness
argument in [[theory/g2_divergence/L804_first_failure_modular_selector/_proof|L804's
proof]]. Thus another connection of degree8192 cannot repair the
identification while keeping order8192 and those same prefix equations.

**Post-mortem of the degree identification.** A qualifying window with
an unavoidable large final direction need not supply a minimal
connection whose degree equals its finite complexity. The failure
comes from the numerator, not from approximate arithmetic or a missing
integer lift. Requiring that equality would discard this actual source
prefix. It does not refute L804, whose stronger input is explicit, or
the universal selector. The useful repair is to allow the order to
bound both numerator and denominator. In fact minimality can be
removed altogether once the exact prefix is long enough.

## The repaired quantitative link

Let L>=1 be any order allowance and let G be integral, with
1<=deg G<=L+1, G(1)=0 and G(0) a unit modulo p in{5,23}.
Suppose

```text
N>=2L+2,
[GF]_j=0 for L+2<=j<N,
[GF]_N is a unit modulo p.                            (LP)
```

Write n=N-2, C=G/(1-X) and B=sum_(j>=0)g_(j+2)X^j. Then
CB=P+delta X^n modulo X^(n+1), with deg P<=L-1 and
delta=[GF]_N. For any order-h recurrence E through the new difference,
let A be its numerator. The cross polynomial C A-E P has a nonzero
degree-n coefficient and degree at most L+h-1. Consequently

```text
L_g(N-2)<=L<N-1-L<=L_g(N-1).                         (J)
```

No minimality is used. Thus r=floor(N/2) is the actual prescribed
level. The same integer triangular pivot gives

```text
s=2r+1-N, d_j=[GF]_(N+j)/2, d=d_0,
D[i,j]=d_(i-j) for i>=j, zero otherwise,
v=adj(D)M_r e_0,
Q=2d^r-X^sG sum_(j=0)^(r-1)v_jX^j.
```

It has M_rQ=0, Q(1)=2d^r nonzero modulo p, and both required ranks
at this same r. L805 proves the single bound2^((9/2)r) under either
W=||G||_1<=16 or the complete T16 inequalities stated there.
The latter allow W^2<=2^r and explicitly charge every discrepancy.
Over5 neither modular unit is inferred merely from W<=16.

The length threshold is consequential. For L=2, N=5 and
a=(1,1,-1,-1,1,-1,1), G=(1-X)(1+X^2) has [GF]_4=0 and
[GF]_5=-2, but the difference complexities remain2 over both primes.
Here the prefix length is2L-1. Direct dense ranks verify this negative
control. Dropping minimality is justified by a long exact prefix,
not by the mere existence of a recurrence or a nonzero discrepancy.

On the literal transient extension, L=8192, N=24577, d=1 and s=0.
The selected level is r=12288. The old complexity is8192, and (J)
gives new complexity at least16384 at N_1=24575. The reconstructed
integral selector has height383 and sum2. The complete new scan covers
339755249 maximal runs, longest4287, and retains maximum14399 at
(9,12,11,-1). Both required ranks are certified by the whole triangular
identity and the escape. Thus E_r<14399/250<r/10 at the selected level.
The observed height does not set the exponent: c=9/2 is supplied by
the general integer estimate.

## Editable sketch and the remaining source-arithmetic implication

The held forward alternatives are:

1. [[theory/g2_divergence/L802_integral_anchor_completion/_index|L802's
   original-coordinate anchor completion]] gives SM(b) when the actual
   integer image and full anchor height budget AC hold.
2. L805 gives SM(a) from long exact recurrence prefixes whose first
   failures satisfy its modular unit and weight or T16 conditions.

For the second branch it is enough to force pairs (C,P) with an exact
integer prefix identity and
L>=max(deg C,deg P+1), m>=2L, G=(1-X)C. Neither C nor G must be
minimal. This makes nonminimal integral multiples available to an
arithmetic construction; reducing a finite-field denominator and
lifting its coefficients arbitrarily does not supply the exact zeros.

For an aperiodic eventually-low-score source, unbounded such prefix
lengths m give unbounded finite first failures and qualifying levels.
The source-arithmetic alternative still owed is to force these inputs,
with their first-failure budget, or unbounded AC levels. A bad finite
window alone does not force either event at unbounded lengths.

The next discrimination concerns **primitive integer content of an exact
prefix pair**, with numerator and connection degrees tracked separately:
does the arithmetic causing failure of AC also furnish an integral pair
(C,P) of controlled W whose exact prefix reaches at least twice its
order allowance, and a controlled first unit discrepancy? A candidate
must exhibit its exact integer
prefix, the permitted L and the entire first-failure budget. Degree-only
order bases, a list of short nonescaping vectors and a determinant do
not answer this question. The finite transient test removes the false
degree equality from that obligation; it does not settle the remaining
content and discrepancy estimates.

## Same-level SM interface and exclusion scope

The constructed Q is already integral in the original coordinates
0,...,2r, at the actual jump and prime used in both rank certificates.
Under the candidate U/I.5/SM0 premises for a fixed positive realizer z,
F_2=A/230 with A=-27(115z+154) and A/2 an integer prime to115.
The fixed rate c=9/2 makes

```text
2^(21r+8)>(|A|+230)(2r+1)(2r+2)2^((9/2)r)243^(2r)
```

hold eventually, since243<2^8 leaves2^(r/2+8) against a fixed
quadratic. SM1 and SM2 then force115|Q(1), contradicting the actual
escape over5 or23. The AC branch retains SM(b): fullness extends the
linear identity to the whole rational kernel, and saturation and
same-prime nontrapping supply its arbitrary-height integer escape.
No displayed spanning member is required to escape by itself.
All candidate premises retain their author standing.

The long-prefix inputs do not constitute a new rational-value exclusion
class. Reverse G at index L+2. The corresponding relation has a
right-maximal zero run of length R=N-L-2 and largest position L+2.
Its first nonzero value is2d, whose valuation is at most5 under either
budget. Since L<=r-1, N>=2r and beta<1,

```text
7R-beta(L+2)-log_2 W > 6r-8-log_2 W.
```

This diverges in both weight classes, so the existing author-tier0
[[theory/g2_divergence/L797_sign_run_rational_bound/_index|L797]] already
excludes unbounded such inputs for a fixed rational value, without
the remaining T16 inequalities. The advance here is the broader exact
input for a quantitative integral selector and its actual-level proof.
The difficult inverse occurrence implication remains the same mathematical
task, with a false minimal-degree constraint removed.
