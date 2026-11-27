---
name: theory/g2_divergence/L11091_real_image_generator_obstruction/_proof
title: "The smallest real image need not minimize the full price \u2014 argument"
desc: "Complete author argument, exact dependencies and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# The smallest real image need not minimize the full price — argument

***

Define the source by iterating the unique admitted binary digit in
$128y_{n+1}=243y_n+115e_n$ for exactly eighteen steps. At $h=11,K=6$
the contacts are $(BF)_k=0$ for $12\le k\le17$, with
$q=243^{11}B(128/243)$ and
$u=\sum_{i=0}^{11}\beta_i y_{12-i}/128^6$. The finite source consumer
[[theory/g2_divergence/L11084_finite_source_flatness/_index|L11084]] gives
$P\ge|u|$, and its evaluation identity gives

$$u=243y_0\,128^{-18}q=102q\pmod {115}.$$

Consequently every $|q|=1$ has $|u|\ge13$. The following contact vector
certifies that the real image generator is indeed 1:

~~~text
(-272336101178013,625807683458963,-186190792312583,
 311185977646578,42285604634313,86145308865430,
 -314621705812385,-5974990011102197,-311185977646637,
 5577658724590130,59,583522078824650).
~~~

Its real evaluation is exactly 1. The following different vector is the
price counterexample:

~~~text
(-8068772046344,19323507093938,-5114362036128,95,
 6594976304447,2954410010216,-19323507093843,
 -107365991684584,-4659758743147,99751822931221,
 4659758743052,12728530789491).
~~~

Substitution into the six contact rows gives zero. Its coefficient gcd is
1, and substitution into $q$, $u$ and
$Q=(\|\beta\|_1+|\sum\beta_i|)/2$ gives
$q=168$, $u=1$, $Q=146013005872460$. These exact integer identities
are reconstructed by the real_image_lifts and residue_lifts stages.
The envelope $\Xi=y_0+1$ is valid for every binary continuation of the
literal guard. With that envelope its full price is

$$
\frac{(y_0+1)243\cdot168}{128^{18}}
 +\frac{146013005872460}{243^6}
 =\frac{33539913441762698084813005130211021607160631801773}
 {17104766054003603635623716575324051034448397860864}<2<13.
$$

The gap below 2 has positive numerator
$669618666244509186434428020437080461736163919955$ over the same
denominator. A tighter guard envelope gives about $1.960851924889$.

The witness allows real and source images to vary and removes neither
cost. It is not a global optimum claim. The separate real-zero
minimum in L11090 is a different phenomenon; neither result supplies the
missing infinite price below one.


**Verification record.** Author-recorded complete argument with the finite checks specified on the shared evidence page. No external theorem, independent review or Lean proof is used beyond the dependencies explicitly named above.
