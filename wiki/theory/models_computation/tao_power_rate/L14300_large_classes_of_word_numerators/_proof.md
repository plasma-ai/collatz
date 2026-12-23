---
name: theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators/_proof
desc: |
  Repeat a block on either side of a run of ones. Its
  coefficient is the modulus. Count blocks under a biased
  law and use the run to distinguish rotations.
tags: []
sources:
  - "J. C. Lagarias, The set of rational cycles for the 3x+1 problem, Acta Arith. 56 (1990), p. 47, Equidistribution Conjecture (4.2a) and (4.2b)."
created: 2026-12-22T22:35:26Z
updated: 2026-12-22T22:35:26Z
---

# theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators/_proof

***

For [[theory/models_computation/tao_power_rate/L14300_large_classes_of_word_numerators/_index|L14300]]
see `word_value_repeat` and `word_value_residues` in
`paper/parts/p02_two_starts/word_values.tex`.

## Repeating a block

Let $A$ have length $b$ and $h$ ones. Appending $v$ to $u$
multiplies $N(u)$ by $3^{|v|_1}$ and adds $2^{|u|}N(v)$.
For $n=2b+d$ this gives
$$
 N(A1^d A)=M N(A)+2^b3^h(3^d-2^d),\qquad
 M=3^{d+h}+2^{n-b}.
$$
For $d>0$ the residue is nonzero, since $M$ is prime to six
and exceeds $3^d-2^d$. The first differing position of two
blocks gives the unique lowest power of two in the difference
of their numerators. This proves distinctness.

## Choosing the lengths

Write $t=(\sqrt5-1)/2$. Then $t+t^2=1$ and $\sigma=-\log_2 t$.
Take an integer $\ell=\alpha n/\theta+O(1)$ and set
$$
 b=\lfloor(n-\ell)/(2-t)\rfloor,\qquad d=n-2b,\qquad
 h=2b-(n-\ell).
$$
Now $d+h=\ell$, $h=tb+O(1)$ and $b$ grows linearly.
For the binary entropy $H_2$ we have $H_2(t)=(2-t)\sigma$.
The maximum of $H_2(x)+\theta x$ is two and occurs only at
$3/4$, by differentiation. Thus $(2-t)\sigma+\theta t<2$,
equivalently $\alpha_*>\theta t/2$. This gives linear growth
of $d$. Since $H_2(t)<1$ and $\alpha>\alpha_*$,
$$
 \frac{1-\alpha/\theta}{2-t}>\sigma(1-\alpha/\theta)>1-\alpha .
$$
Hence $2^{n-b}=o(3^\ell)$, giving the modulus estimate.
At $\alpha=1$ take $\ell=\lceil n/\theta\rceil$ to get
$M>2^n$ or $\ell=\lfloor n/\theta\rfloor-1$ to get $M<2^n$.

## Number of numerators

Give the letters one and zero probabilities $t$ and $t^2$
independently. Every block of this length and weight has probability
$t^{2b-h}=2^{-\sigma(n-\ell)}$. Stirling's formula gives
probability of order $b^{-1/2}$ to $h$ ones, so their number
has the required order.

The fraction with both end letters zero tends to $(1-t)^2$.
At most a fraction $b(h/b)^d=o(1)$ contain $d$ consecutive ones,
by sampling without replacement and a union bound. The remaining
blocks with zero ends have a unique longest cyclic run of ones in
$A1^d A$, at the same position for every block. This gives the
primitivity and rotation assertions. Finally $k=d+2h$ gives
$$
 2^n-3^k\equiv 2^{n-b}(2^b+3^h)\pmod M .
$$
Since $2^b+3^h<M$ and $M$ is odd, this residue is nonzero.
