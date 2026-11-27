---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/source_classes/fixtures
title: "Exact finite fixtures and the limits of the repairs"
desc: "Original-source extension, primitive saturation, positive filters and variable transport are checked with their complete prices."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact finite fixtures and the limits of the repairs

***

These are exact finite tests of L11072--L11077, with reproducible input
vectors in [the evidence](evidence/_index.md). Every source is fixed
within its test. Search outputs are upper bounds for returned vectors,
not shortest-vector claims and not infinite exclusions.

## Original coverage and joint extension

The complete-digit control is $y_0=1$ under
$2y_{n+1}=3y_n+e_n$. Required windows have $h=120$ and
$K=70,80,90,100,110,115,118$. The unchanged sparse fixture has

$$
y_0=2608289966896035103518189240573311,
\qquad(a,b,M)=(243,128,115),
$$

with exactly 18 actual normalized binary digits and six guarded cuts
$(h,K)=(8,4),(8,7),(9,7),(10,7),(11,6),(12,5)$.
No next defect is evaluated beyond its actual guard.

All extension branches are exercised by 486 actual finite windows:
355 regular, 54 redundant-contact, 71 source-killed and six already
source-zero. Their Bezout lifts, source images, contacts and full prices
are checked directly. On the required T1 cuts the next multiplier is two
except at $K=118$, where it is 18 and the new normalized charge is nine.
Three GE cuts reach the last guarded digit and have no guarded next row.

For the nested control one degree-seven binary trace word of period 127
is phase-shifted to begin $0110111$, repeated to 254 digits, and realized
by its least positive CRT source in coset $106\pmod{115}$.
That **one** source supplies the cuts $(126,100),(126,120),(127,125)$,
with normalized source images $16,32,32$. It is a finite trace control,
not a replacement for the 18-digit original or an infinite ordinary source.

## Complete antidiagonal saturation

For shifts $m=1,2,3,4$ the exact genuine-pair tests give:

| Source and normal order | $|\kappa|$ | Full bank indices | Image gains |
| --- | --- | --- | --- |
| T1, $h=32$ | $2695799238242$ | $c,c^2,2c^3,4c^4$, $c=1347899619121$ | $c,c,2c,2c$ |
| Original GE, $h=7$ | $1$ | $1,1,1,1$ | $1,1,1,1$ |
| Nested source, $h=126$ | $64$ | $2,4,8,16$ | $2,2,2,2$ |

All maximal-minor gcds are used. The remaining factors lie in the
double-zero kernel. The T1 source-only saturation index is 215941;
its nonzero direction still has its full integer charge.

## Paid quotient lifts and positive filters

Exact quotient lifts fix both image coordinates, then reduce in their
double-zero kernel. Stored vectors include charge-one T1 rows with
$2^{-41}<P-1<2^{-40}$ at $(40,32)$ and
$0<P-1<2^{-102}$ at $(120,70)$. Centering the real interval still
leaves positive exact excess. A rounded logarithm of zero is not equality.
On the original GE the source magnitude alone permits $q=1$ at
$\ell=17,18$: $243(y_0+1)<128^\ell$. This does not construct a
contact lift with affordable $Q$.

The positive-filter certificates cover all required original windows,
lags one through three, fixed difference orders two and three,
four wider T1 cuts, the nested source, and native complete five.
Every numerical proposal is retained only as an exact integer primal
vector or strict separator. The durable replay uses no optimizer.

At T1 $h=120$, lag-one full-basis rounding returns masses
$5993,11350,56419,443327922$ at $K=40,70,80,90$ with source
charges $150712737112,212,1,7$. At $K=80$,
$2^{-115}<P-1<2^{-113}$. All full prices exceed their charges.
On original GE, the basic positive masses at $(8,4),(11,6),(12,5)$
are $2,3,3$, while the three $K=7$ cuts have strict first-difference
separators for every tested lag. The small masses do not pay the value term.
The nested $(126,120)$ face repair gives a mass-3972 vector; the
source remains fully charged. Native complete-five rounding includes
an entire primitive refund of three.

L11075's two finite GE counterexamples exclude all possible lags at
widths $2K$ and $3K$. On its width-two example, second and third
differences repair qualitative feasibility with basic masses $19,191$;
rounding gives $15,37$, still unpaid. On original GE $(10,7)$,
orders two and three give masses $41,447$ despite the failed lag-one
cone. On T1 $(120,70)$ their rounded masses are $10354,14563$
with source charges $66,33$. Third-difference rounding at $K=100,110$
has masses $671460399681,931143902997034$ and charge one; the
exact price excess remains positive.

The retained replay checks 68 positive filters and 39 strict separators,
including both width counterexamples for all lags. A separate deterministic
rounding check starts from exact positive vectors on their actual supports,
recomputes complete integer bases and rational coordinates, rounds, divides
the full gcd, and verifies the mass bound and price. It does not claim to
reproduce an optimizer's widest-margin choice.

## Variable transport and native controls

Nine direct actual-path tests include positive-three starts $3,7,27,77031$,
the positive-three cycle, the positive signed cycle from $5$, and native-five
starts $1,14743768$. All changing weights, primitive row contents,
source-zero next images and endpoint prices are retained. The source-three
window has next image 54 before odd row division and six afterwards.
Returned nonzero prices include $16/9$, $43/36$ and
$1861450001/1836660096>1$ on the specified small controls. For
$77031$, $(h,K)=(40,30)$, primitive exponent spreads are at most six
although the largest transport weight is $3^{13}$.

The determinant test checks all $h=1,\ldots,14$ on eight actual sources,
112 exact identities in total. Every nonzero tested normal also checks
the full cofactor gcd, original source charge and finite price.
These checks calibrate the full-tape formula; the infinite nonvanishing
argument is L11077's separate author proof.
