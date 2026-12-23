---
name: theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_proof
desc: |
  Use the largest mass of a geometric offset for the maximum
  and a first moment for the typical upper bound. The squared
  operator norm is a weighted full level times 2^H.
tags: []
sources:
  - "V. Béhani, Linear dynamics of an operator associated to the Collatz map (2023), Question 4.1 and Proposition 4.2"
  - "A. Garcia-Labiad, The growth of 3x+1 trees (2026), Theorem 1.5"
created: 2026-12-22T19:46:55Z
updated: 2026-12-22T19:46:55Z
---

# theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_proof

***

For [[theory/models_computation/tao_power_rate/L14177_weighted_levels_of_the_inverse_tree/_index|L14177]]
let $C_j(y)$ count the words at target $y$ of length $H$ with
$j$ odd departures. All references to named results below are in
`paper/parts/p04_backward_tree/prescribed_histories.tex` unless
otherwise specified.

## The largest level

A word with $j$ ones gives one positive start exactly on one
target class modulo $3^j$ by `ll_words_progressions` in
`paper/parts/p04_backward_tree/inverse_words.tex`. The mean
of $W_H$ over all classes is $(1+t/3)^H$. The all-odd path
from $2^H-1$ to $3^H-1$ gives $t^H$ as another lower bound
for the maximum.

For $0<t\le3/2$ put $v=t/(3+t)\le1/3$. In the reversed word
take independent bits of bias $v$. The successive distances to
ones are independent geometric gaps of parameter $v$, with
partial sums $s_i$. The target class of the forward word is
the residue of $Y_j=\sum_{i=1}^j3^{i-1}2^{-s_i}$ modulo $3^j$.
The additional conditions are $s_j\le H$ and zeros after the
last one. Dropping both gives
$$
 (1+t/3)^{-H}(t/3)^j C_j(y)\le\Pr(Y_j\equiv y\bmod 3^j).
$$
By `prescribed_histories_maximum_atom` the right side is at
most $3^{-j+o(j)}$ for fixed $v$. The proof uses that at
duration $h$ each prefix of $n$ gaps has common mass
$v^n(1-v)^{h-n}\le3^{-n}$ and that the duration has an
exponential tail beyond a sufficiently large multiple of $n$.
Multiplying by $3^j$ and summing costs $2^{o(H)}$, including
the zero count. For $t>3/2$ the sum is at most $(2t/3)^H$
times the one at $3/2$. This proves the maximum formula.

## Typical roots

Set $f(p)=H_2(p)-p\log_2 3$. For fixed $0<p<p_*$ and
$j=\lfloor pH\rfloor$, first visits from units number at
least $2^{Hf(p)-o(H)}$ at every root prime to three. Indeed
as in `ph_off_center`, choose $2\le g\le5$ with
$z=(2^gy-1)/3$ an odd unit greater than $y$. Use the constant
profile $(j-1)/(H-g)$ from L14148 at $z$ and append the
$g$ steps to $y$. The new path is a first visit. Taking the
supremum over fixed interior $p$ gives the lower exponent
$\max_{0\le p\le p_*}(f(p)+p\log_2 t)=\log_2 R(t)$.

Over the invertible classes $C_j$ has mean at most
$(3/2)\binom Hj3^{-j}$. For $j\ge p_*H$ the sum of these
means is $O(H^{-1/2})$ by Stirling at the first term and a
geometric bound on successive ratios. Exclude all roots where
any such term occurs. Also exclude classes with any
$C_j>2H^2\binom Hj3^{-j}$ at cost $O(1/H)$ by Markov's
inequality. On the remaining classes sum the upper exponents
$f(j/H)+(j/H)\log_2 t$ for $j/H<p_*$. There are only $H+1$
terms up to polynomial factors. Strict concavity gives a unique
maximizer $\min(t/(3+t),p_*)$ and a fixed loss off each
neighborhood. The common lower bound therefore gives the
asserted concentration, also after either restriction.

## The quotient

In the normalized monomial basis each surviving column of
$P^H$ has only one nonzero entry, $\sqrt{(x+1)/(y+1)}$ at
$y=T^Hx$. The finite rows have disjoint supports. Thus the
squared norm is the supremum for $y\ge3$ of the sum of these
squared entries. Since $Tu+1\ge3^{u\bmod2}(u+1)/2$, each is
at most $2^H3^{-J_H(x)}$. For fixed $H$ take $y$ to infinity
in a maximizing class for $W_H(y,1/3)$. The words stay fixed
and the affine formula gives equality in the limit. Hence
$\|P^H\|^2=2^H\max_y W_H(y,1/3)$. At $H=1$ this also proves
boundedness. The spectral radius formula gives $\sqrt{20/9}$.
