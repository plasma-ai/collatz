---
name: theory/models_computation/pair_trace/L6032_first_illegal_edge_repair/_proof
desc: "A whole actual (110)^j0001^r00 cylinder has a gain-four smaller unit donor, after changing the failed incoming suffix."
tags: []
sources: []
created: 2026-10-27T09:30:02Z
updated: 2026-10-27T09:30:02Z
---

# theory/models_computation/pair_trace/L6032_first_illegal_edge_repair/_proof

***

Words are chronological. The formal letters are $F_0(x)=x/2$ and
$F_1(x)=(3x+1)/2$, and the word clock is
$A_w=3^{\#1w}/2^{|w|}$. A unit is an integer prime to 3.

Let $A=9/8$. The period $110$ fixes $-5$, so

\[
 F_{(110)^j}(n)=A^j(n+5)-5.
\]

The literal run implies $8^j\mid n+5$, hence $m=(n-15)/4$ is integral.
Put $z=F_{000}(F_{(110)^j}(n))$. Direct substitution gives

\[
 F_{1000}(F_{(110)^{j-1}}(m))=(z-2)/3.
\]

For every rational $z$ and every integer $r\geq0$,

\[
 F_{1^r01}((z-2)/3)=F_{1^r00}(z),
\]

as follows by substituting $F_{1^r}(z)=(3/2)^r(z+1)-1$.
Thus $F_V(m)=F_W(n)$. An incorrect parity from an integer introduces a
binary denominator that strictly grows at every subsequent letter;
therefore integer source and endpoint force the whole literal word.
Nonpositive integers cannot reach a positive endpoint under this map,
so $m>0$. Also $n-m=(3n+15)/4>0$ and $m\equiv n\pmod3$.
The lengths are $3j+r+5$ and $3j+r+3$, with equal count $2j+r$.
Consequently the gain is four and the entire incoming conductor is

\[
 2^{3j+r+3}x_t-C_V=3^{2j+r}m.
\]

For $r=1$, each full run and its internal prefixes expand. The smallest
post-run clock is $3(9/8)^j/64$, at the endpoint. The exact comparisons
$3\cdot9^{25}<64\cdot8^{25}$ and
$3\cdot9^{26}\geq64\cdot8^{26}$ prove the threshold.

To distinguish the repair from prefixing a failed head, write
$n=a8^j-5$ and $V_0=1^{2j}01$. Its formal source and gain are

\[
 q=\frac{(a9^j+3)2^{2j}}{16\,9^j}-1,
 \qquad \gamma_0=2^{j+4}.
\]

The numerator $a9^j+3$ has ternary valuation exactly one. For the
stated $j\geq30$ the reduced denominator of $q$ is therefore
$3^{2j-1}$. The first integer reached along $V_0$ is
$b=(a3^{2j-1}-7)/8$, after $2j-1$ ones; it is a unit, and its remaining
word is $101$. Its integrality also follows from the known integer
endpoint read backward through $101$, whose denominators are powers
of 3 only. The possible legal suffix clocks, including the empty
suffix, have maximum

\[
 32(8/9)^j<1 \qquad(j\geq30).
\]

Indeed the suffix clocks of $101$ are $9/8,3/4,3/2,1$, and the
original clock is $3\,9^j/(64\,8^j)$.
If any word of length $h$ with $Q$ ones is prepended, each inverse
odd increases the ternary denominator exponent by one and an inverse
even leaves it unchanged. Its source defect is $2j-1+Q$; all positions
before the old first integer remain nonintegral. Thus its first legal
suffix is the same $b$, after $h+2j-1$ letters, and every later suffix
is unchanged. Arbitrary prefixes cannot repair this proposal.

The actual repair changes the first illegal edge. For $j\geq2$,
$b\equiv7\pmod9$. In backward order the legal unit block $0001$
takes it to $c=2a3^{2j-2}-5$. The ensuing $j-1$ inverse repetitions of
$110$ use backward blocks $011$ and the full factor $3^{2j-2}$ to
reach $-5+2a8^{j-1}=m$. With the retained suffix this is exactly $V$.
The preceding direct identity proves the result also for $j=1$ and
all $r\geq0$.

The coherent choices $a=53$, $j\equiv3\pmod8$, include $j=35,43,83$:
the originals are noncontracting, every old suffix loses, and the repair
pays. No all-length first-gain assertion is made for these sources.

An actual five-map word beginning $11$ has source $1\pmod4$, so the
same $(n-15)/4$ is nonintegral there. Sign conjugation gives the formal
minus identity with $(n+15)/4$, but the $5,7,10$ cycle has no $00$ and
never realizes the required pattern. These checks give no all-start
coverage on either map.
