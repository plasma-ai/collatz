---
name: theory/g0_cycles/L2002_height_31_walk_classification/_proof
desc: "The complete height-31 reversal graph, normal windings, and the parity obstruction to the sum-conductor gcd."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2002_height_31_walk_classification/_proof

***

Use the complete seed and reversal-output exploration described in
[[theory/g0_cycles/L2001_constant_height_residual_census/_index|L2001's bounded-arithmetic graph proof]].
The algorithm and arithmetic coverage proof apply at any tested height up
to 36. At height 31 the separately checked graph data below give a
different conclusion from the no-reversal-return cases of that claim.
The shared census evidence checks this height as well.

## All odd-reversal words at height 31

Here $c=2^{31}-1$. The two eligible vertices are

$$u_0=-715827883,\quad\nu_2(3u_0-c)=32,\qquad
u_1=-5010795179,\quad\nu_2(3u_1-c)=34.$$

Both reversal outputs are 1. The normal orbit from 1 has transient 233
and cycle length $\lambda=23091222$. It reaches $u_0$ after 11545610
steps with exponent total 23091074 and never reaches $u_1$.
The normal cycle through $u_0$ has exponent total $A_\lambda=46185374$;
the arbitrary-precision leg checks all $\lambda$ steps, the absence of
an earlier return, and that it has exactly one eligible vertex.

Every closed walk with a reversal therefore uses only $u_0$ for its
reversals. Between successive reversal outputs it follows the path from
1 to $u_0$, may wind around the normal cycle any nonnegative number of
times, and reverses to 1. Writing $m$ for its number of reversals and $K$
for its total normal windings gives

$$
t=m\,11545611+K\,23091222,\qquad
a=m\,23091106+K\,46185374,\qquad m\text{ odd}.                  \tag{1}
$$

Set $p=715827883$. Exact trial division and modular powers verify

$$
2^{31}+1=3p,\quad p\text{ prime},\quad
\operatorname{ord}_p2=62,\quad 3^{11545611}=2^{35}\pmod p.
$$

Since $23091222=2\cdot11545611$, equation (1) implies

$$p\mid D\quad\Longleftrightarrow\quad39m+16K=0\pmod{62}.$$

The left expression is odd when $m$ is odd, so this congruence is
impossible. Also $3\nmid D$. Hence $\gcd(2^{31}+1,D)=1$ for every
$M$-integral word of this height. This is not merely a test of a finite
number of windings.

The known height-31 difference-only example is therefore a useful
coprime control. The proof does not mistake it for a witness in the
noncoprime residual class. Ordinary source integrality is not needed for
this census: it proves the stronger exclusion at the stated conductor
conditions on rational source words.
