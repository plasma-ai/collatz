---
name: theory/g2_divergence/L14540_polynomial_divisibility_in_escape_windows
desc: |
  On one positive escape, bound the number of centers near
  large divisibility by fixed primes in polynomial values.
  The bound is linear in upward variation up to a sublinear
  error. It also covers incoming paths in a narrow height band.
  No exclusion of escape follows.
tags: []
sources:
  - "Corvaja and Zannier (2005), On the length of the continued fraction for values of quotients of power sums, p. 741, Subspace Theorem"
id: L14540
statement: |
  Assume the finite-place rational Subspace Theorem. Use binary
  logs and T(2v)=v, T(2v+1)=3v+2. Fix a positive integer x with
  x_i=T^i x tending to infinity. Put m_i=floor(log x_i).
  Starting at zero, add each departure parity minus 1/log 3
  and clip to [0,1]. Let P_N total the upper losses in N steps.
  For every integer d>=2 and epsilon>0 there exists delta>0
  depending only on d,epsilon. Fix A>0 and a finite prime set S.
  At center i allow integers j,b>=0 with |j-i|,b<=A m_i and
  positive integers u with T^b u=x_j. Require for b>0 that
  |log(T^h u)-m_i|<=delta m_i for all 0<=h<=b. Call i bad if
  for some such u an integer polynomial F of degree at most d
  with coefficients of absolute value <=2^(delta m_i) gives
  F(u)!=0 and sum_(p in S) v_p(F(u)) log p>=epsilon m_i.
  The count E_N of bad i in [0,N) satisfies E_N<=C P_N+o(N)
  with C depending only on d,epsilon,A. Also E_N=o(N) along
  horizons where for each fixed a>0 only o(N) dates i<N have
  x_(i+t)>=2^(a m_i) x_i for some 0<=t<=min(m_i,N-i).
  Under either this hypothesis or P_N=o(N), outside o(N) centers
  the following holds for every allowed u. Nonzero polynomials
  Q of degree <=d with integer digits in [0,2^(delta m_i)] give
  pairwise distinct departure words of length ceil(epsilon m_i)
  from Q(u). With digits <=2^(delta m_i/4) and degree at least
  two, none of these words occurs from T^h u for 0<=h<=delta m_i/8.
  All dates and durations are integral. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14034]
created: 2026-12-24T05:44:38Z
updated: 2026-12-24T07:24:58Z
---

# theory/g2_divergence/L14540_polynomial_divisibility_in_escape_windows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14540_polynomial_divisibility_in_escape_windows/_proof|_proof]]: Select separated arrival dates and use two applications
of the Subspace Theorem. Match individual factors at the
real place and stop blocks when the height changes.

***

**On a fixed escape, sublinear upward variation rules out large
divisibility of small polynomial expressions throughout almost
every neighborhood of logarithmic length.**

## Statement

Assume the finite-place rational Subspace Theorem. Use binary
logs and $T(2v)=v$, $T(2v+1)=3v+2$. Fix a positive integer $x$
with $x_i=T^i x\to\infty$. Put $m_i=\lfloor\log x_i\rfloor$ and
$\theta=\log 3$. Starting with a buffer of zero, add
$(x_i\bmod 2)-1/\theta$ at each step and clip to $[0,1]$.
Let $P_N$ be the total amount removed above one through the first
$N$ departures. All dates and durations are integers.

For every integer $d\ge2$ and $\epsilon>0$ there is a
$\delta>0$ depending only on $d,\epsilon$ with the following
properties. Fix $A>0$ and a finite set $S$ of primes. For nonzero
integers $z$ write $[z]_S=\prod_{p\in S}p^{v_p(z)}$.

At center $i$ allow integers $j,b\ge0$ with $|j-i|,b\le A m_i$
and positive integers $u$ with $T^b u=x_j$. For $b>0$ require
$$
         |\log(T^h u)-m_i|\le\delta m_i\quad(0\le h\le b).
$$
For $b=0$ allow $u=x_j$ without this restriction. The test can
look past $N$. Call $i$ bad if for some allowed $u$ a polynomial
$F\in\mathbb Z[Z]$ of degree at most $d$ with coefficients of
absolute value at most $2^{\delta m_i}$ satisfies
$$
               F(u)\ne0,\qquad \log [F(u)]_S\ge\epsilon m_i.
$$
The number $E_N$ of bad centers in $[0,N)$ satisfies
$$
            E_N\le C_{d,\epsilon,A}P_N+o(N).                 \tag{1}
$$
The error can depend on the fixed origin and all fixed parameters.
Also $E_N=o(N)$ along any sequence of horizons with **rare gains**,
meaning that for every fixed $a>0$,
$$
 \#\{0\le i<N:\ \exists\,0\le t\le\min(m_i,N-i),\
             x_{i+t}\ge 2^{a m_i}x_i\}=o(N).
$$

Suppose either $P_N=o(N)$ or gains are rare on the horizons in
question. Outside $o(N)$ centers, for every allowed $u$ the
following holds. A word of length $l$ from $v$ consists of the
parities of $T^h v$ for $0\le h<l$. Take $l=\lceil\epsilon m_i\rceil$.
For this one $u$ the nonzero polynomials $Q$ of degree at most
$d$ with integer coefficients in $[0,2^{\delta m_i}]$ give exactly
$$
            (1+\lfloor2^{\delta m_i}\rfloor)^{d+1}-1          \tag{2}
$$
distinct words of length $l$ from $Q(u)$. Among these take
$\deg Q\ge2$ and coefficients at most $2^{\delta m_i/4}$.
None of the resulting words occurs from $T^h u$ for
$0\le h\le\delta m_i/8$.

## What it says

One exceptional set suffices even when the source, incoming
path and polynomial vary with the center. The same estimate
applies when different primes supply the divisibility at
different dates.

## What it does not give

The count in (2) concerns polynomial images of a single source.
It gives no such count of factors on the original trajectory.
The threshold is ineffective. There is no assertion for prime
sets growing with the horizon or for arbitrary incoming heights.

## What was on file and what is new

[[theory/g2_divergence/L14074_upward_variation_from_individual_states/_index|L14074]]
relates the clipped variation to residue frequencies.
[[theory/g2_divergence/div/L14070_affine_tests_of_nearby_states/_index|L14070]]
allows affine combinations of several nearby states.
[[theory/g2_divergence/div/L14341_divisibility_on_short_incoming_paths/_index|L14341]]
gives a sharper affine test with an adjustment for the minimum
on an incoming path. Here the expression can involve powers of
one moving source. Equal powers of a path multiplier require a
second separation argument in the [proof](_proof.md).

**The search behind "new".** The internal comparison covered
claim titles on polynomial prediction, divisibility and variation,
the affine tests and the factor complexity and rising block
arguments in the paper. No literature priority is asserted.

## Standing

Author-recorded at tier 0 under the stated input. The author
checked the polynomial argument and the height stopping rule
for (1). No independent verification record is claimed.

**Dependency roles.** The
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
as stated by Corvaja and Zannier (2005), p. 741, first
separates leading terms and then bounds a product of linear
forms. Its statement is checked in the library and the proof
is imported.
[[theory/g2_divergence/div/L14034_rational_heights_of_parity_prefixes/_proof|L14034, proof Section 1]]
at tier 0 supplies the retained blocks for the rare gains case.

## How to verify

Check that the forms stay fixed as coefficients vary. Track
incoming durations in both valuation separations. Count the
fraction of diagonal replacements at each prime and verify
that the real replacements preserve the exponent box. Take the
limit in the deadline before increasing the block multiplier.

## Roadmap

It remains open here whether an escape with sublinear variation
must supply a positive proportion of bad centers for some fixed
parameters within the coefficient allowance.
