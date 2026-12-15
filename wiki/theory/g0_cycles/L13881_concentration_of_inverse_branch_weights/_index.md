---
name: theory/g0_cycles/L13881_concentration_of_inverse_branch_weights
desc: |
  The largest inverse branch fraction for the full odd
  return weights approaches one on ordinary positive integers.
  This rules out a uniform bound below one even after finite
  exclusions.
tags: []
sources: []
id: L13881
statement: |
  Let U(x)=(3x+1)/2^a(x) on positive odd x, where a(x)=v_2(3x+1).
  For fixed real s>1 let V_s(n) sum (3^m/2^A)^s over all paths of
  m>=0 odd returns ending at n with A total halvings. Put M_s(n)
  equal to the supremum of (3/2^a(x))^s V_s(x)/V_s(n) over U(x)=n,
  or zero if empty. Put v=min(s-1,1/2), c=log_3(3/2).
  For each 0<epsilon<1, nonperiodic n with M_s(n)>1-epsilon
  have lower density at least C_s epsilon^(1/(s c)) among odd
  integers with C_s>0 independent of epsilon. For X=3^l take
  odd n in [X,3X) with 3^floor(v l/200) dividing n+1. For
  0<beta<=0.003v and beta<s c v/200, the fraction of these n
  that are nonperiodic with M_s(n)>1-n^(-beta) tends to one.
  In particular the supremum outside any finite set is one.
  [map: odd return]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T06:06:59Z
updated: 2026-12-15T06:07:07Z
---

# theory/g0_cycles/L13881_concentration_of_inverse_branch_weights

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13881_concentration_of_inverse_branch_weights/_proof|_proof]]: Bound visits to sites where the weights are spread out.
Sum the long paths over large sources and count short paths
by averaging over residue classes.

***

**No uniform upper bound below one holds for the largest full inverse branch fraction outside a finite set.**

## Statement

Let $U(x)=(3x+1)/2^{a(x)}$ on positive odd integers, where
$a(x)=v_2(3x+1)$. Fix $s>1$. Give a path of $m$ odd returns with
$A$ total halvings weight $(3^m/2^A)^s$. Let $V_s(n)$ be the sum over
all finite paths ending at $n$, including the empty path and all
repeated visits. For $U(x)=n$ put
$$
b_s(x,n)=(3/2^{a(x)})^s V_s(x)/V_s(n),\qquad
M_s(n)=\sup_{U(x)=n} b_s(x,n)
$$
with empty supremum zero.

**Theorem.** Write $v=\min(s-1,1/2)$ and $c=\log_3(3/2)$.

1. For every fixed $0<\epsilon<1$, the nonperiodic odd $n$ with
   $M_s(n)>1-\epsilon$ have lower density at least
   $C_s\epsilon^{1/(sc)}$ among positive odd integers, with $C_s>0$
   independent of $\epsilon$.
2. Put $X=3^\ell$ and $t=\lfloor v\ell/200\rfloor$.
   Fix $0<\beta\le .003v$ with $\beta<scv/200$. Among odd
   $n\in[X,3X)$ with $3^t\mid n+1$, the proportion of nonperiodic
   roots satisfying $M_s(n)>1-n^{-\beta}$ tends to one as
   $\ell\to\infty$.
   In particular one can take $\beta=v/1000$.

Thus for **every** $s>1$ and every finite exceptional set the supremum
of $M_s$ outside that set is one. The same holds for
$\sum_{U(x)=n} b_s(x,n)^r$ for each fixed $r>1$, since this sum lies
between $M_s(n)^r$ and one. No branch is prescribed. The second
assertion concerns a class of vanishing relative size.

## What it says

For every fixed tolerance, roots with nearly all the mass in one branch have positive lower density. A growing congruence condition gives a polynomial tolerance on almost the entire restricted sample.

## What it does not give

The branch can depend on the root. The result does not force convergence and gives no uniform rate of escape from the inverse tree of one fixed root.

## What was on file and what is new

The result excludes the uniform hypothesis of
[[theory/g0_cycles/L936_uniform_green_branch_convergence/_index|L936]]
for each fixed $s>1$. The implication in that claim is unchanged.
The [[theory/g0_cycles/L935_off_f_green_branch_obstruction/_index|example in L935]]
uses a specified integer for $s\ge5/2$. The
[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|Haar calculation in L937]]
concerns a different measure. Here the roots are positive integers,
and the sum defining $V_s$ includes all depths and visits.
The proof derives the path identity of
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933]],
the logarithmic identity and the finite residue average directly.

## Standing

Tier 0, author-recorded. The argument derives the identities and the finite residue average directly. The other claims locate the question and the comparisons. No verification bound for initial values enters the proof.

## How to verify

Check the two signs in the reciprocal estimate in the [[theory/g0_cycles/L13881_concentration_of_inverse_branch_weights/_proof|proof]]. For the long paths, sum over all failing roots before conditioning on a residue. For the short paths, check the first arrival at one under the minus sign. In the shrinking tolerance take the upper endpoint $3X$ of the band.

## Roadmap

The full-weight concentration bounds are complete. The failure of this particular uniform bound leaves open other choices of inverse stopping times.
