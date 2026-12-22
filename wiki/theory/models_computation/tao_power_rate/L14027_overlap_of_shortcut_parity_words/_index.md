---
name: theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words
desc: |
  For two affinely related binary inputs the overlap of their
  parity word weights at bias 3/4 falls faster than any power
  outside exact agreement of the final maps.
tags: []
sources: []
id: L14027
statement: |
  For the shortcut T on Z_2 let w_n(x) be the first n departure
  bits including the one at x. Put mu(w)=3^(number of ones in w)
  divided by 4^(length of w). For each sufficiently large n fix
  odd integers a,q with q>0 and an integer b satisfying
  log2(1+|a|+|b|+q)<=sqrt n. For y=(ax+b)/q sum
  sqrt(mu(w_n(x)) mu(w_n(y))) over the residues x modulo 2^n
  on which T^(n-1)(x) and T^(n-1)(y) are distinct affine
  functions of the lift of x. The sum is at most
  exp(-c (log2 n)^2) for an absolute c>0. This includes every
  pair with different last bits. For y=2^s x+d, s a nonnegative
  integer, d integral and s+log2(1+|d|)<=sqrt n/4, the same
  estimate holds using w_(n+s)(y) and T^(n+s-1)(y) on the right.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-17T00:08:55Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14027_overlap_of_shortcut_parity_words/_proof|_proof]]: Test the bits immediately after a long run of agreements.
The two words on this short interval determine the number
of odd steps in the preceding run.

***

**Compare two shortcut paths whose inputs are related by an affine
map. Weight each word as if every step were independently odd with
probability $3/4$. The geometric mean of the two weights has very
little total mass outside exact agreements of the two maps.**

Use the shortcut $T(x)=(3^e x+e)/2$ on the binary integers
$\mathbb Z_2$, with $e=x\bmod 2$. Write $w_n(x)$ for its first
$n$ departure bits, including that at $x$. For a word $w$ put
$\mu(w)=3^{|w|_1}/4^{|w|}$ where $|w|_1$ counts its ones. Use
binary logarithms. Take odd integers $a,q$ with $q>0$ and an
integer $b$, and put
$$
       y(x)=(ax+b)/q,\qquad \log(1+|a|+|b|+q)\le\sqrt n.
$$
For each residue $x$ modulo $2^n$ write $u=w_n(x)$,
$v=w_n(y(x))$. Let $E$ consist of the residues on which the
functions $T^{n-1}(x)$ and $T^{n-1}(y(x))$ are distinct as
affine functions of the lift of $x$. Equality at just one lift
does not remove the residue from $E$.

For some absolute $c>0$ and all sufficiently large $n$,
$$
      \sum_{x\bmod 2^n,\ x\in E}\sqrt{\mu(u)\mu(v)}
                   \le \exp(-c(\log n)^2).                     \tag{1}
$$
This includes all pairs differing in the last letter. When $a/q$
is not an integral power of three, including negative exponents
among the powers, the sum covers every residue. Indeed the ratio
of the two slopes at any cut is $a/q$ times such a power.

For a longer right word start instead at $2^s x+d$ and use
$v=w_{n+s}(2^s x+d)$, for nonnegative integral $s$ and integral
$d$. The same bound holds with the first $s$ right steps taken
before comparison, provided
$$
                s+\log(1+|d|)\le\sqrt n/4.                     \tag{2}
$$
Here compare $T^{n-1}(x)$ with $T^{n+s-1}(2^s x+d)$, and include
all $n+s$ right letters in the weight. In particular (2) holds
eventually if its left side is $O((\log n)^2)$.

## Roadmap

The estimate concerns the two probabilities assigned to a pair
of words. It gives no assertion that a prescribed pair of
positive integers must meet.
