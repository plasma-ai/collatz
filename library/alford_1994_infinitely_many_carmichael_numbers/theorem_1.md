---
name: alford_1994_infinitely_many_carmichael_numbers/theorem_1
title: "Theorem 1 (p. 705): C(x) ≥ x^{EB} for each E in the set ℰ and B in the set ℬ, hence C(x) > x^{2/7} for all large x"
desc: |
  The paper's main theorem: for each E in the set of smooth-shifted-prime
  exponents and each B in the set of admissible progression exponents, the
  number of Carmichael numbers up to x is at least x to the EB for all large
  x; with the known members of the two sets this gives more than x to the
  2/7 Carmichael numbers up to x for all large x.
created: 2026-10-08T14:26:20Z
updated: 2026-11-25T09:15:18Z
---

***

## Statement

**Setting** (pp. 703--705). A Carmichael number is a composite $n$ with
$n\mid a^n-a$ for every integer $a$; by Korselt's criterion (p. 703) these
are the composite squarefree $n$ with $p-1\mid n-1$ for every prime $p\mid n$.
$C(x)$ counts the Carmichael numbers up to $x$. The paper writes $\pi(x)$
for the number of primes $p\le x$, $\pi(x,y)$ for the number of those with
$p-1$ free of prime factors exceeding $y$, and $\pi(x;d,a)$ for the number of
primes up to $x$ in the progression $a\bmod d$.

- $\mathcal E$ (p. 704) is the set of $E$ with $0<E<1$ for which there are
  numbers $x_1(E)$ and $\gamma_1(E)>0$ with
  $\pi(x,x^{1-E})\ge\gamma_1(E)\pi(x)$ for all $x\ge x_1(E)$ (display
  (0.1)).
- $\mathcal B$ (p. 705) is the set of $B$ with $0<B<1$ for which there are a
  number $x_2(B)$ and a positive integer $D_B$ such that, if $x\ge x_2(B)$,
  $(a,d)=1$ and $1\le d\le\min\{x^B,y/x^{1-B}\}$, then
  $\pi(y;d,a)\ge\pi(y)/(2\varphi(d))$ (display (0.3)) whenever $d$ is not
  divisible by any member of $\mathcal D_B(x)$, a set of at most $D_B$
  integers each of which exceeds $\log x$. The print introduces $y$ only
  through this range of $d$.

**Theorem 1** (printed p. 705): "For each $E\in\mathcal E$ and
$B\in\mathcal B$ there is a number $x_0=x_0(E,B)$ such that
$\mathrm C(x)\ge x^{EB}$ for all $x\ge x_0$."

**Consequence** (p. 705). Every $E$ with $0<E<1-(2\sqrt e)^{-1}$ is in
$\mathcal E$ (Friedlander, the paper's reference [Fr], p. 704), and
$(0,5/12)\subset\mathcal B$ (Section 2, p. 712). Hence for every
$\varepsilon>0$, $C(x)\ge x^{\beta-\varepsilon}$ for all $x$ large in terms
of $\varepsilon$, where

$$
\beta=\bigl(1-(2\sqrt e)^{-1}\bigr)\frac{5}{12}=0.290306\ldots,
$$

and in particular $C(x)>x^{2/7}$ for all large $x$. So there are infinitely
many Carmichael numbers.

The paper also notes (p. 708) that Theorem 1 settles Duparc's problem: there
are infinitely many integers that are pseudoprimes to both bases $2$ and $3$.

**With the Riemann hypothesis for Dirichlet $L$-functions.** The paper
recalls (p. 705) that this hypothesis gives
$\pi(x;d,a)\sim\pi(x)/\varphi(d)$ uniformly for coprime $a,d$ with
$d\le x^{1/2-\varepsilon}$. The hypothesis is a theorem, proved by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof]]
for every modulus and every character, and it enlarges $\mathcal B$:
every $B$ with $0<B<1/2$ lies in $\mathcal B$, with no exceptional moduli.
In a line: the hypothesis gives
$\pi(y;d,a)=\pi(y)/\varphi(d)+O(y^{1/2}\log y)$ uniformly for $d\le y$, so
(0.3) holds once $d^2(\log y)^4\le c\,y$ for a suitable absolute $c>0$; the
range $d\le\min\{x^B,y/x^{1-B}\}$ gives $d^2\le y\,x^{2B-1}$, which
suffices when $y\le x^2$ and $x$ is large, and $d^2\le x^{2B}\le y^B$,
which suffices when $y>x^2$. With Friedlander's $\mathcal E$, Theorem 1 then
gives, for every $\varepsilon>0$ and all large $x$,
$C(x)\ge x^{\beta'-\varepsilon}$ with

$$
\beta'=\bigl(1-(2\sqrt e)^{-1}\bigr)\frac12=0.3483\ldots
$$

(computed here in floating point), in place of $0.290306\ldots$. The
progression estimate is the classical one the paper recalls, not reproved
here; the deduction is made here and is not independently reviewed. The
hypothesis of
[[alford_1994_infinitely_many_carmichael_numbers/theorem_4|Theorem 4]]
asks for $d$ up to $x^{1-\varepsilon}$ and is supplied only for
$\varepsilon>1/2$, where its conclusion is empty.

**Source.** W. R. Alford, A. Granville and C. Pomerance, *There are
infinitely many Carmichael numbers*, Ann. of Math. (2) **139** (1994), no. 3,
703--722; Korselt's criterion on p. 703, $\mathcal E$ and (0.1) on p. 704,
$\mathcal B$, (0.3), Theorem 1 and its consequence on p. 705, Duparc's
problem on p. 708. The edition read is identified on the
[[alford_1994_infinitely_many_carmichael_numbers/_index|source card]].

**Read depth.** Claims checked: the statement, the definitions of
$\mathcal E$ and $\mathcal B$ and the numerical consequence were read clause
by clause on the page images of pp. 703--705, and the reduction of Theorem 1
to Theorem 4.1 and Proposition 5.1 on p. 717. The proofs were not checked,
and nothing here is independently reviewed.

## Proof pointer

Section 4 (pp. 717--719) proves Theorem 4.1 (p. 717): for each
$E\in\mathcal E$, $B\in\mathcal B$ and $\varepsilon>0$ there is
$x_4(E,B,\varepsilon)$ with $C(x)\ge x^{EB-\varepsilon}$ for all
$x\ge x_4(E,B,\varepsilon)$. Proposition 5.1 (p. 719, proved pp. 719--720)
shows that $\mathcal E=(0,E_0)$ for some $0<E_0\le1$, so $\mathcal E$ is
open; taking $E'>E$ in $\mathcal E$ and $\varepsilon=(E'-E)B$ in Theorem 4.1
gives Theorem 1 (p. 717). The construction (outlined on pp. 706--707) takes
$L$ to be the product of the primes $q$ in $(y^\theta/\log y,y^\theta]$,
$\theta=(1-E)^{-1}$, with $q-1$ free of prime factors exceeding $y$, so that
the largest element order $\lambda(L)$ of $(\mathbf Z/L\mathbf Z)^*$ is
small; finds $k$ coprime to $L$ with many primes $p=dk+1$, $d\mid L$; and
counts products of such primes that are $1\bmod L$, each of which is a
Carmichael number by Korselt's criterion.

## Dependencies

Theorem 1.1 (p. 709, the van Emde Boas--Kruyswijk bound
$n(G)<m(1+\log(|G|/m))$ for the longest sequence in a finite abelian group
$G$ of exponent $m$ with no nonempty subsequence of product the identity,
stated in the introduction as Theorem 2, p. 706) and Proposition 1.2
(p. 711); Theorem 3.1 (p. 715), the paper's modification of Prachar's
theorem, which uses membership of $B$ in $\mathcal B$; Proposition 5.1. The
numerical consequence uses Friedlander's theorem [Fr] and the zero-density
estimates of Huxley [Hu] and Jutila [Ju] through Theorem 2.1 (p. 712).

## Bears on

- [[../wiki/research/g0_cycles/area1_shell_l372/leads/demand_set_published_frontier/_index|L372's published-frontier lead]]:
  context only; the construction of $L$ with many primes $p$ such that $p-1$
  divides $kL$ is the mechanism behind lower bounds for $\gcd(2^d-1,3^d-1)$,
  as the [[alford_1994_infinitely_many_carmichael_numbers/_index|source card]]
  says.
