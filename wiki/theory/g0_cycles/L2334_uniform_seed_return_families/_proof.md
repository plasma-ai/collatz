---
name: theory/g0_cycles/L2334_uniform_seed_return_families/_proof
desc: "Finite bases and explicit growth comparisons prove the stated infinite prefix families."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T20:22:00Z
---

# theory/g0_cycles/L2334_uniform_seed_return_families/_proof

***

Scale every divisor-$d$ excursion to $c=2^H-1$ using the odd factor
$c/d$. The normal word and comparison of the two endpoints are unchanged.
Heights $1,2$ have no crossing seed at the actual three-free denominator.

## Fixed cores

Apply L2333 to the empty core; to each core of length at most five with
letters in $\{1,2,3,4\}$ and last letter greater than one; and to
$\gamma=1^j,2$ for $0\le j\le32$. The middle collection has
$3(1+4+4^2+4^3+4^4)=1023$ words; together the collections have
$1052$ distinct cores.

The evidence computes $p,d,m_0,H_0,M$ by the exact inequalities in
L2333, then enumerates every possible failure cylinder. It checks
$2700296$ cylinders; the largest derived full length is $301$ and
largest enumerated height is $653$. No candidate seed occurs in any
failure range. These are finite base-case limits derived by the proof,
not restrictions on the resulting infinite families. This proves (a)
and (b). The full-modulus test includes all lifted actual seeds.

## Positive integer references

Suppose the normal prefix has $q$ letters, exponent sum $P$, and is
the prefix of a positive $3x-1$ trajectory from $k_0$. Let its next
reference step be $3k_q-1=2^b k_{q+1}$, with $k_{q+1}$ positive odd.
Writing $N=3^{q+1}$ and $R$ for the full numerator gives

$$Nk_0-R=2^{P+b}k_{q+1}.$$

If $b\le H<\ell$, subtraction from the excursion equation gives

$$N(ck_0-v)=2^{P+b}(ck_{q+1}+2^{\ell-b}s),
\quad \nu_2(ck_0-v)=P+b. \tag{1}$$

For $H\ge8$ and $k_0\le91$, the possibility $P+b\ge H$ forces
$v=B-k_0\ge B-91>B/3$, a contradiction. Thus $P+b<H$ and

$$v\ge2^{P+b}-k_0\ge2^{q+1}-91,
\qquad s<\frac{k_0 N}{2^{P+1}}
\le\frac{273}{2}(3/2)^q. \tag{2}$$

At $q=15$, the lower bound exceeds the upper bound by the exact
inequality $2^{32}-91\cdot2^{16}>273\cdot3^{15}$.
This persists for larger $q$: the difference at $q+1$ is $3/2$
times that at $q$, plus $2^q+91/2$. Hence $s<v$.

The positive minus cycles have phases $(1)$, $(5,7)$, and
$(17,25,37,55,41,61,91)$, with words $(1)$, $(1,2)$, and
$(1,1,1,2,1,1,4)$. Their ten phases all have $k_0\le91$ and
next exponent $b\le4$. The argument covers $q\ge15,H\ge8$.
For $q<15$, the height bound in L2333 leaves $1435$ cylinders,
with largest enumerated height $33$; none has a candidate in the
failure range. Complete seed closures handle actual moduli at
$3\le H\le7$. This proves (c), uniformly in prefix length.

The finite procedure uses ascending seeds. When a later seed joins an
earlier path, all its future outputs were bounded by the earlier, no
larger seed. Closing a path into itself also covers every subsequent
iterate. Thus these small-height checks establish SD, not just absence
of an event before an arbitrary cap.

## Elementary classes

If every normal exponent is at least two, its normalized affine offset
$b$ starts at zero and evolves as $b'=(3b+1)/2^\alpha<1$ whenever
$b<1$. Hence $R/2^P=3b+1<4$ and

$$0<s<\frac{cR}{2^{P+\ell}}<2.$$

The lifted odd output is $1$, so $s\le v$. At a proper divisor of $c$
this high event is impossible, since the lifted output would be a
multiple of $c/d>1$. This proves (d), including an empty normal prefix
when considered by the same inequality.

For $R<N$, L1084's numerator classification leaves only an all-one
normal prefix, or an all-one prefix with its final normal letter two.
In the first case the exact initial clock is
$\nu_2(c-v)=m<H$, yielding $v\ge2^m-1$. The endpoint bound is
$s<(3/2)^m\le2^m-1$ for $m\ge2$. In the second case
$\nu_2(c-v)=m-1<H$ and $v\ge2^{m-1}-1$, while
$s<\tfrac12(3/2)^m<2^{m-1}-1$ for $m\ge3$.
The latter inequality has its base at $m=3$ and persists by comparing
growth factors $3/2$ and $2$. For $m=2$ the odd output is at most one.
The case $m=1$ cannot have a high crossing, since $c-3v<c<2^H$.
This proves (e). Also $R=N$ is impossible modulo three.

The reference argument uses $3<4$ in (2); it is not a minus-cycle
exclusion. Those actual reference cycles remain intact. The literal
positive minus and multiplier-five cycle controls have coprime primitive
totals, so the even-even source restriction itself passes them vacuously.
