---
name: bobcik_2026_uniform_exact_depth_limits/limits
title: "Uniform limits and odd counts"
desc: |
  The normalized pruned count and the shift of the
  mean converge uniformly at every integer unit.
tags: []
sources: []
created: 2026-12-25T01:52:17Z
updated: 2026-12-25T03:00:55Z
---

# Uniform limits and odd counts

[[bobcik_2026_uniform_exact_depth_limits/_index|Source digest]]

***

**Read status: claims checked.**
Write $p=1/4$, $q=3/4$, $v=pq$. Use the pruned shortcut
tree rooted at a signed integer $y$ prime to three. It
includes earlier visits to $y$. Give the leaves equal
probability. In [Theorem 1.1](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/introduction.tex#L62-L96)
the leaf count times $q^H$ at depth $H$ converges uniformly
to a continuous positive function on the units, with error
$O(\exp(-c\ln^2(2+H)))$. This function is the infinite
offset density for Haar probability on the units. The
[averages on cylinders](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/limits.tex#L24-L80) converge
uniformly to it. The limiting extrema agree with those for
the individual levels. At one the [fraction of first visits](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/limits.tex#L92-L110)
tends to $7/16$.

[Theorem 1.2](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/introduction.tex#L97-L123) gives a mean
odd count $Hp+h(y)$ to the same accuracy. The variation
distance from the binomial law equals
$$
                 |h(y)|/\sqrt{2\pi vH}+O(1/H).
$$
For $y\equiv1\bmod3$, [deleting a forced doubling](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/correction.tex#L123-L139)
gives $h(2y)-h(y)=p$. Consequently $|h|\ge1/8$ on at
least half of the units in Haar measure. The [class
averages](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/correction.tex#L156-L200)
are taken with the level density as weight. The means
on the two unit classes modulo three are $-1/7$ and
$3/28$. At precision three they imply that $h<-0.756$
and $h>0.447$ each hold at positive integer roots.

At root one [the short cycle](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/correction.tex#L141-L154)
gives $h(2)-h(1)=1/4$ and the mean shift for first visits
to one is $h(1)-9/14$. The density in the manuscript uses
additive Haar probability on all ternary integers. In that
notation the level limit is $2F_0/3$ and $h=vF_1/F_0$.

[Theorem B.1](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/orders.tex#L1-L98)
treats higher corrections. With $Z_H$ the normalized
pruned shortcut mass and $D_H$ the source polynomial,
the finite change of variables is
$$
 \frac{D_H(1+w)}{(1+pw)^H}
       =\tfrac23 Z_H\left(p+\frac{pq w}{1+pw}\right).
$$
Indeed a legal word with $j$ ones gives
$q^H(1+w)^j/(1+pw)^H$ on each side. Thus the coefficients
through each fixed order amount to a triangular change
of derivatives of the finite sums at $p=1/4$.

The [coupling](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/tracking.tex) bounds every fixed
positive moment of the maximum difference between the running
odd counts from the root and the sums of independent bits.
The bound is uniform in depth and root. For some $\gamma>0$,
[Theorem B.2](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/orders.tex#L98-L148) gives nonempty
layers throughout $|j-pH|\le\gamma\sqrt H\ln H$ for large $H$.
[Theorem C.1](https://github.com/bbobcik/math/blob/7aa647d80a7b70e6ba23ce9533d330799cb1690b/collatz/uniform-limits/paper/conditioning.tex#L1-L9) couples counts
given such a total to those of a uniform word with the same
total. Bounds for the cumulative counts do not by themselves
estimate the probability of a specified terminal word.
