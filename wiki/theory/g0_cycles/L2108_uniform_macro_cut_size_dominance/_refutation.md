---
name: theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/_refutation
desc: "An exact compressed rational source has all seed values above the largest terminal B-run saving, defeating every cyclic cut comparison."
tags: []
sources: []
created: 2026-10-26T09:26:58Z
updated: 2026-10-26T09:26:58Z
---

# theory/g0_cycles/L2108_uniform_macro_cut_size_dominance/_refutation

***

## Literal macros and closed return

Use the two positive paired words

$$
e_A=(2,1,2,1,2,3,1,3,1,1,2,1),\quad
f_A=(1,1,1,1,1,2,2,1,1,1,1,1),
$$

$$
e_B=(2,1,2,1,3,1,1,3,4,1),\quad
f_B=(1,1,1,1,2,2,1,2,1,1).
$$

At the initial pair $(8Y+1,Y,h=3)$, both maps end at
$(F(Y),8F(Y)+1,h=-3)$, where $F=A$ or $B$. The normalized difference is
independent of $Y$, integral at every phase, and has seeds only at these
endpoints; direct substitution in these two finite word pairs proves this.
Their absolute heights are at most three. Successive blocks swap the roles
of the physical paths.

Write $\mathcal C=B^{13}\circ A$ and $\mathcal E=B^{14}\circ A$,
with positive offsets $c_{\mathcal C},c_{\mathcal E}$ and slopes

$$\gamma=3^{142}/2^{225}>1,\qquad \delta=3^{152}/2^{241}<1.$$

Put $a=c_{\mathcal C}/(\gamma-1)>0$ and
$b=c_{\mathcal E}/(1-\delta)>0$. For
$\mu=\gamma^k\delta^\ell<1$, the positive fixed point of
$\mathcal E^\ell\circ\mathcal C^k$ is

$$Y_*=(a+b)\frac{1-\delta^\ell}{1-\mu}-a>b.$$

Use the following explicit integers, also retained as the compressed input:

```text
k   = 268636701236249071400525872415961736365859793212664140643013
ell = 202731953145716422861108593392723448043497915311229344194415
```

## Certified size, without materializing the word

Let $U=\log\gamma$ and $V=-\log\delta$. With $L_2=\log2$ and
$L_{3/2}=\log(3/2)$, these are

$$U=-83L_2+142L_{3/2},\qquad V=89L_2-152L_{3/2}.$$

For $z=1/3$ and $z=1/5$, respectively, bound the logarithms by

$$
2\sum_{j=0}^{179}\frac{z^{2j+1}}{2j+1}
<\log\frac{1+z}{1-z}
<2\sum_{j=0}^{179}\frac{z^{2j+1}}{2j+1}
 +\frac{2z^{361}}{361(1-z^2)}.
$$

The series follows by integrating the geometric series for
$2/(1-z^2)$; the remainder bound replaces every remaining denominator by
361. These are exact rational enclosures. On the displayed $k,\ell$ they
certify $\ell V>\log2$ and

$$0<\Lambda=\ell V-kU<\frac{b}{2T},
\qquad T=\frac{3^{140}+70025}{6487}.$$

Thus $\delta^\ell<1/2$, $0<\mu=e^{-\Lambda}<1$, and
$1-\mu<\Lambda$. The offset of
$\mathcal E^\ell\circ\mathcal C^k$ is at least
$b(1-\delta^\ell)>b/2$. Its fixed point therefore satisfies
$Y_*>b/(2\Lambda)>T$. The exact enclosure gives the stronger integer floor

```text
Y_* > 1226229765716664919548869815687069544082172769079999524902679014.
```

No floating point estimate, unbounded search, or transcendence theorem enters
this certificate. The program reads the two integers and verifies the
inequalities; it does not construct $3^{142k+152\ell}$ explicitly.

## Every cut fails the proposed size comparison

At composite boundaries, the first $k$ expanding maps increase $Y$, and the
following $\ell$ contracting maps decrease it back to $Y_*$ while staying
above the fixed point $b$. Within either composite, A increases the light
value and its subsequent B maps decrease it toward $70025/6487$. Hence
every original macro seed value $Y_i$ is at least $Y_*$.

For $Z_i=6487Y_i-70025$, the cyclic affine equation is
$D Z_i=C T_i$. Each maximal B run has length 13 or 14, so every cut has
$0\le L_i\le14$. Consequently

$$
\frac{C T_i}{3^{10L_i}D}
=\frac{6487Y_i-70025}{3^{10L_i}}
>\frac{3^{140}}{3^{10L_i}}\ge1.
$$

This is the opposite strict inequality at every cut.

## Primitive source and exact scope

The total number of macros is $14k+15\ell$, odd because $\ell$ is odd.
The two physical paths therefore exchange their unequal starting values at
the half boundary, and concatenating them gives a positive rational Collatz
source. Its positive exponent word has the given fixed point by uniqueness
of an affine periodic solution. Every rational phase has odd denominator and
odd numerator, so the displayed exponents are actual rational valuations.
The finite difference tables of A and B propagate around the entire source,
giving ordinary integer U, inverse dyadic congruences, and changing heights.

An even repetition of a smaller source word would make the displayed half
shift consist of whole primitive periods, contradicting its unequal pair.
An odd repetition would repeat the intrinsic seed-return labels A and B.
The two distinct types of B runs, of lengths 13 and 14, have exactly four
cyclic changes over the two physical halves. Such a repetition multiplicity
must divide four, so no odd multiplicity above one is possible. The source
is primitive.

This establishes every premise of the refuted assertion. It provides no
ordinary S-integrality. Moreover, the separately qualified complete-block
argument of L2107 proves these grouped composite fixed points nonintegral.
Thus the control defeats the size comparison while leaving an integer-aware
global selector and stronger regrouping operations available.
