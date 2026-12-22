---
name: theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities
desc: |
  Sample either the low digits of an integer or the parities of an
  affine function of it from one stationary ergodic binary process
  of positive entropy rate. The joint block frequencies converge
  almost surely to the sampled law times fair bits. The coefficients
  must be fixed before sampling.
tags: []
sources: []
id: L14162
statement: |
  Use T(2x)=x, T(2x+1)=3x+2 on all integers. Before sampling fix
  integer sequences c_n,m_n with every m_n odd. For an integer
  0<=X_n<2^n form two rows of length n, the binary digits of X_n
  lowest first and the parities of T^i(c_n+m_n X_n) for 0<=i<n.
  Choose either row R in advance, calling the other W. Each word
  in R determines a unique X_n and hence W. For every n fill R
  with the first n letters of one stationary ergodic binary
  process of law nu with positive Shannon entropy rate in bits.
  Almost surely, simultaneously for every integer ell>=1 and
  all binary words u,v of length ell, the fraction f_n(u,v)
  of the n-ell+1 complete overlapping windows in R,W showing
  u,v respectively tends to nu[u] 2^(-ell) as n tends to
  infinity. Here nu[u] is the probability of beginning with u.
  For empty words both sides are one. The null set may depend
  on the prescribed sequences. [map: shortcut T on Z]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T05:54:19Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_proof|_proof]]: At a uniform position, estimate the entropy left in the two
blocks after revealing the slope and intercept. A strict loss
at any other candidate limit bounds the number of prefixes
that can approach it.

***

**For either choice of sampled row, the joint block frequencies
converge to the product of its law and the fair bit law.**

## Statement

Use $T(2x)=x$, $T(2x+1)=3x+2$ on all integers. Before sampling
fix integer sequences $c_n,m_n$ with every $m_n$ odd. For an integer
$0\le X_n<2^n$ take the two rows
$$
 A_i=\left\lfloor X_n/2^i\right\rfloor\bmod 2,\qquad
 E_i=T^i(c_n+m_nX_n)\bmod 2,\qquad 0\le i<n .
$$
Designate either row as $R$ and the other as $W$ before sampling.
Each word of length $n$ in $R$ specifies a unique $X_n$, hence
also $W$.

Take one stationary ergodic binary process $Z$ of law $\nu$.
Thus the shift preserves $\nu$ and invariant events have mass
zero or one. Assume
$$
 h=\lim_{n\to\infty}H(Z_0,\ldots,Z_{n-1})/n>0,
$$
with Shannon entropy $H$ in bits. At every $n$ use the first
$n$ letters of this same sample as $R$. For binary words $u,v$
of length $\ell\le n$ set
$$
 f_n(u,v)=\frac{\#\{0\le i\le n-\ell:
      R_{i:i+\ell}=u,\ W_{i:i+\ell}=v\}}{n-\ell+1},
$$
where the right endpoint of a block is excluded. Almost surely,
simultaneously for every $\ell\ge1$ and all $u,v$ of that length,
$$
 f_n(u,v)\longrightarrow \nu[u]\,2^{-\ell},
 \qquad \nu[u]=\Pr(Z_{0:\ell}=u).
$$
For empty words both sides are one.

## What it says

The windows include overlaps. Summing over $u$ gives limiting
frequency $2^{-\ell}$ for each block $v$ in the recovered row.
For example, if the sampled letters are independent with
probability $1/3$ of a one, the limiting frequency of $11$ in
that row alongside $10$ in the other is $1/36$.

## What it does not give

The complete rows determine each other. The product describes
frequencies along them. The exceptional null set can depend on
the coefficient sequences. With digits given, choosing
$c_n=-m_nX_n$ after seeing them forces all parities to vanish.
The result gives no rate and makes no assertion about independent
resampling at each length.

## What was on file and what is new

L14066 concerns residues of inputs with biased parity words.
Here both blocks are read at the same position. As detailed in
`paper/parts/front_matter/related_work.tex` under “Digit and parity
frequencies,” the preprint of u/gaylord (rStation paper 393,
version 1, Theorem 2, (2)–(3)) gives this joint law when the
parities of $X_n$ itself are sampled. The same author's paper
301, version 2, Theorems 1–2 at spacing one, treats marginal
parity frequencies for independent biased digits. The statement
here allows either direction and varying affine coefficients.

## Standing

Proved, tier 0. This is `theorem_l_joint_digits`(1) in
`paper/parts/front_matter/introduction.tex`. The corresponding
proposition is `Collatz.Paper.Digits.JointDigits`. It records
the statement only. The [proof](_proof.md) derives the integer
case of `entropy_affine` in
`paper/parts/p03_long_parity_words/joint_digits.tex`, where
the coefficients may be $2$-adic and the slope a unit.

**Dependency roles.** The parity bijection permits either
sampling direction. The slope and projection estimates bound
the number of prefixes near any other stationary limit. The
proof derives the finite-alphabet information limit used for
stationary pairs and for the ergodic sample. The preprints
above supply comparisons.

## How to verify

Check the entropy at a uniform cut for arbitrary input laws,
including zero parity tails. Take the positive part separately
on each ergodic component. Check that the prefix count holds
uniformly over coefficients before applying it to the chosen
sequence on one sample.

## Roadmap

The joint frequency limit is proved in both sampling directions.
