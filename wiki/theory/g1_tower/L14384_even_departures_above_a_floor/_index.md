---
name: theory/g1_tower/L14384_even_departures_above_a_floor
desc: |
  Bound reciprocal heights at even departures by averaging a
  rotation on log heights. At floor 2^71 this leaves 73 of the
  485 candidate odd counts through 10^12 for a mantissa return.
  The leading coefficient is sharp for varying segments without
  the return condition.
tags: []
sources: []
id: L14384
statement: |
  On positive integers set T(x)=x/2 for even x and (3x+1)/2
  for odd x. Take x_i=T^i(x_0) for 0<=i<=N, both endpoints odd,
  every x_i>=X>=1 and at least one even departure. Write K for
  the odd count at i<N, R=sum 1/x_i over even departures and
  Lambda=sum ln(1+1/(x_i+1)) over the same departures. Put
  C=1/(6 ln 2). For each convergent denominator q>=3 of
  log_2(3/2) and 0<w<=1 put B=26(q+1)/100+1 and
    U(K)=(K(C+1/q+B/(3wX ln 2))+B)/(1-w ln 2/2).
  Then X Lambda < X R <= U(K). As X and K tend to infinity
  the limsup of each of X Lambda/K and X R/K over these
  segments is C, allowing the starting integer to vary.
  For X=2^71, 1<=K<=10^12, q=79335 and w=10^(-7), set
  H=ceil(K log_2 3), D=H ln 2-K ln 3, L=ln(1+1/(X+1)).
  Equal odd parts of x_0+1 and x_N+1 require both
  D<=(H-1)L and XD<U(K). Of 485 counts passing the first
  test, 178 satisfy D<=(H-K)L. Exactly 73 pass both tests,
  all among these 178, with least K=72057431991. The largest
  K in range with 57 K U(K)<=X ln 2 is 10927363979.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L376, L377]
created: 2026-12-23T00:40:05Z
updated: 2026-12-23T01:03:31Z
---

# theory/g1_tower/L14384_even_departures_above_a_floor

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L14384_even_departures_above_a_floor/_proof|_proof]]: Average a bounded function of log height to absorb the extra
term in the odd step. Realize the limiting coefficient with
binary lifts and enumerate possible mantissa returns in an
integer basis of determinant one up to sign.

[[theory/g1_tower/L14384_even_departures_above_a_floor/evidence/_index|evidence/]]: Enumerate possible odd counts at floor 2^71 and compare the
three drift tests with rational intervals. Check the quadratic
cutoff on both adjacent integers.

***

**The sum of reciprocal heights at even departures has sharp
limiting coefficient $1/(6\ln 2)$ per odd departure after scaling
by the floor.** For a return with the same odd part of $x+1$, the
finite estimate leaves 73 possible odd counts at the floor below.

## Statement

Use $T(x)=x/2$ on evens and $T(x)=(3x+1)/2$ on odds. Let
$x_i=T^i(x_0)$ be positive integers for $0\le i\le N$.
Both endpoints are odd. Every value, including $x_N$, is at
least $X\ge1$. Write $K$ for the number of odd departures
and $\mathcal E$ for the nonempty set of even departure dates
$i<N$. Put
$$
 R=\sum_{i\in\mathcal E}\frac1{x_i},\qquad
 \Lambda=\sum_{i\in\mathcal E}\ln\left(1+\frac1{x_i+1}\right),
 \qquad C=\frac1{6\ln 2}.
$$
For any convergent denominator $q\ge3$ of $\log_2(3/2)$ and
$0<w\le1$ put $B=26(q+1)/100+1$. Then
$$
 X\Lambda<XR\le U(K),\qquad
 U(K)=\frac{K\left(C+1/q+B/(3wX\ln 2)\right)+B}
              {1-w\ln 2/2}.                                    \tag{1}
$$
As $X,K\to\infty$, the limsup of each of $X\Lambda/K$ and
$XR/K$ over such segments equals $C$. The upper bound is
uniform. The examples approaching it vary both the floor and
the starting integer.

For a **mantissa return**, the odd parts of $x_0+1$ and $x_N+1$
are equal. With
$$
 H=\lceil K\log_2 3\rceil,\qquad D=H\ln 2-K\ln 3,\qquad
 L=\ln\left(1+\frac1{X+1}\right),
$$
take $X=2^{71}$, $1\le K\le10^{12}$, $q=79335$ and $w=10^{-7}$.
A return requires the first and last tests in the table.

| Test on the odd count | Number of counts |
| --- | ---: |
| $D\le(H-1)L$ | 485 |
| $D\le(H-K)L$ | 178 |
| $D\le(H-1)L$ and $XD<U(K)$ | 73 |

All 73 also pass the middle test. The least of them is
$72\,057\,431\,991$. In this range the largest $K$ satisfying
$57K U(K)\le X\ln 2$ is $10\,927\,363\,979$. That quadratic
test alone excludes every count up to this cutoff.

## What it says

Every even departure starts at or above twice the floor.
A potential on the logarithm of height also accounts for how the
orbit moves between successive halvings. It bounds their combined
contribution regardless of how many occur. In the table it excludes
105 of the 178 counts that the earlier drift test allowed without
forcing a drop in endpoint depth.

## What it does not give

The 73 counts satisfy necessary inequalities. The calculation does
not construct a return at any of them. The examples for the leading
coefficient impose no mantissa return and give no optimality
statement at a fixed floor or for a single trajectory.

## What was on file and what is new

[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]
bounds the product of the two departure counts from below.
[[theory/g1_tower/L377_u1_residual_collapse/_index|L377]]
bounds the even count and records the first two rows of the
[[theory/g1_tower/L377_u1_residual_collapse/census|census]].
The [[research/g1_tower/sqrt_recycling_cost_l426/doors/c_pin_and_join/_index|argument for L426]]
uses the initial odd run to bound the first even contributions.
Equation (1) treats all even departures without an assumption on
the initial depth or on the relation between the endpoints.

**The search behind "new".** A search on 2026-12-23 covered the
ledger, theory and research pages and library cards for mantissa
returns, even-step drift, free resonances, depth taxes and
$1/(6\ln 2)$. This is a comparison within the corpus. No outside
literature search or priority claim is made.

## Standing

Author-recorded at tier 0. The potential and the census come from
the working note on the Sturmian potential for L377, Theorem 3C.
The limiting construction uses the parity word of
Theorem 3D with a lift in the correct binary class. Two Astra
mathematical readers, independent of the source writer and the
card author, checked the potential and the census and restricted
the sharpness assertion to varying segments. The card author
derived the proof and recomputed the finite tests with rational
intervals. These readings confer no verification tier.

**Dependency roles.** For returns,
[[theory/g1_tower/L377_u1_residual_collapse/_index|L377, tier 0]]
supplies the drift identity and even-count ceiling.
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376, tier 1]]
supplies only the elementary bound $D>\ln 2/(57K)$ in its
continued fraction range for the quadratic test. The rotation
bound and its limiting coefficient use neither input.

## How to verify

Check the orientation of the grid, the two height increments and
the order of limits in the [proof](_proof.md). Run the
[[theory/g1_tower/L14384_even_departures_above_a_floor/evidence/_index|exact census]]
to check the table, the least count and both sides of the
quadratic cutoff.

## Roadmap

For each remaining count, the
[[research/g1_tower/u1_residual_collapse_l377/doors/s1_free_resonances/_index|exact drift question]]
asks whether a segment with the required endpoint condition can
realize $\Lambda=D$.
