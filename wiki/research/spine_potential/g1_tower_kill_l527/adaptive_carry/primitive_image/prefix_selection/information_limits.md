---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/information_limits
desc: Finite-prefix indistinguishability, the scope of odd content, and failures of unrestricted or description-length diagnostics.
tags: []
sources: []
created: 2026-10-26T18:00:00Z
updated: 2026-10-26T18:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/prefix_selection/information_limits

***

## A formal H1 continuation after every finite prefix

Append $(1^4 0)(1^5 0)(1^6 0)\cdots$ to any finite parity prefix, meaning
successive blocks with depths $4,5,6,\ldots$ and one zero each. Let $c_i$
be the run's starting time and $d_i=4+i$. The anchor scores
$3d_i-2c_i$ decrease to minus infinity, since the next score minus the old
is $3-2(d_i+1)<0$. At a position of remaining depth $r$ in run $i$, its
score exceeds the next anchor score exactly when

$$5r\ge Q_i,\qquad Q_i=3d_{i+1}-2.$$

Within a run scores decrease; future anchors after the next have smaller
scores. Zero positions are not pd: the next anchor has positive depth and
larger score than the immediately preceding zero. Hence every sufficiently
late pd time has depth at least $Q_i/5$, tending to infinity. The finite
splice changes no suffix comparison at those late times. This proves the
full tending condition, not merely unbounded deep anchors.

Thus any finite collection of kernels, quotient polygons and certified bits
from an actual integer prefix also occurs unchanged in some formal H1 word.
It rules out a finite universal discriminator or a word-uniform onset bound,
not a word-dependent cofinal theorem. In particular, append this tail after
the first 512 letters of seed $63728127$. Its degree-68 kernel and 196-bit
residue equal the actual seed's; the same apparent root capture occurs.
No infinite realization by that integer is asserted.

## What an odd-prime certificate from a finite word means

A finite parity word fixes the original seed modulo a power $2^T$.
Its positive integer realizers are $M_0+2^Tk$ for all sufficiently large
integers $k$. If $\ell^s$, for odd prime $\ell$, divides $AM+B$ for
every such realizer, subtraction of consecutive realizers gives
$\ell^s\mid A2^T$, hence $\ell^s\mid A$ and then $\ell^s\mid B$.
The universally certified divisor is full original-coordinate content.

This statement fails for the prime two: an odd prefix forces $2\mid M+1$
although its coefficient gcd is one. It does not cover restrictions deduced
from a whole infinite H1 continuation. It also does not extend to nonlinear
polynomials: $X^3-X$ has coefficient gcd one but every integer value is
divisible by three. Falling factorials have large universal divisors but
eventually vanish at each fixed nonnegative integer. They give no nonzero
supplier without a further argument.

The coordinate matters. For multiplier five $Y=3M+1$ is constrained modulo
three; $Y-1$ is always divisible by three despite primitive $Y$-coefficients.
In the original coordinate it is $3M$, and the divisor is again content.

## Diagnostics that do not provide the missing arithmetic

[[theory/g1_tower/L3188_primitive_gain_rationality/_index|L3188 proves the unrestricted fixed-norm rationality dichotomy]].
A finite direction sample is only a lower bound on that unrestricted
supremum. Rank one is different: if its primitive generator is $z_0$,
the only possible nonzero primitive gain is
$2^{v_2(z_{0,1}\rho+z_{0,2})}/h(z_0)$; if that value vanishes, there is
no admissible direction. Cofinal return does not make every level rank two.

A finite bit flip of an integer is still an integer and cannot
serve as an irrational control. An explicit irrational two-adic test value is

$$63728127+\sum_{j\ge0}2^{61+2^j}.$$

Its binary expansion has isolated ones with unbounded gaps and is not
eventually periodic. For comparison, the binary remainder numerators of
a rational $p/q$ with $q$ odd evolve by
$p_{t+1}=(p_t-qb_t)/2$; they eventually range over a finite set of integers,
so the digits are eventually periodic. This control is not asserted to have H1.

Plain prefix description length does not separate the desired classes either.
A fixed program given the binary encoding of $T$ produces the first $T$
letters of the formal ramp above, with description length $O(\log T)$.
The same is true of a fixed integer's computable orbit. Stronger arithmetic
properties would have to be specified and proved; that bound alone is not one.
