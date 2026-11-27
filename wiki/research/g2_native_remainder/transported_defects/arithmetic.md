---
name: research/g2_native_remainder/transported_defects/arithmetic
title: Restricted binary obligations and their original prices
desc: GE_bin, GE_3 and GE_11 remain separate open exclusions with explicit shadow prices; complexity and scalar-compression tests do not settle them.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T20:43:00Z
---

# Restricted binary obligations and their original prices

## GE_bin and the source-specific prices

GE_bin excludes a positive ordinary infinite native concatenation of
1101110 and 1110110. Such a source has block multiplier $243/128>1$
and bounded one-runs, hence is H2. Therefore L528 implies GE_bin.
The converse and extraction of this language from an arbitrary H2
source are not supplied.

At the canonical integral anchors $z_i=36u_i+32$, the recurrence is
$$
128u_{i+1}=243u_i+d_i,\qquad d_i\in\{106,107\}.
$$
Here an appropriate finite source guard is required to obtain the
canonical integral lattice; it is not imposed on an arbitrary H2 source.
The
[[research/g2_native_remainder/terminal_shadows/binary_arithmetic|binary shadow arithmetic]]
retains that dictionary and the suffix construction.
A sufficient shadow price is a joint numerator/denominator height
bounded by the least positive shifted original $r_N$ for the actual
prefix. For one fixed infinite ordinary source, eventually $r_N=r$.
That would pay $C=r$ to
[[theory/g2_divergence/native_remainder/L9147_binary_shadow_freeze/_index|L9147's conditional shadow consumer]].
The denominator calculations do not pay the numerator.

An alternative sufficient price is the universal recoding family of
[[theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_index|L9158]]
with a member of slope $\alpha<1/r$. Its existence is open.
The lower credit of L9156 supplies neither of these upper prices.

## Correlated scalar cells do not fit the small-interval theorem

Put $p=243,q=128,\lambda=p/q$. The real coding
$\beta=\lim u_i\lambda^{-i}$ satisfies
$$
\beta\lambda^i-u_i\in[106/115,107/115].
$$
The single-interval width is $1/115$, exceeding $1/243$.
For comparison, the published Theorem 1 of Dubickas, Acta Arithmetica
137 (2009), p. 234, rules out a nonzero real rational-power orbit
eventually contained in a closed arc of length $1/p$ when
$q<p<q^2$. The
[[../library/dubickas_2009_powers_small_interval/_index|source card]]
records that small-interval result.
The comparison does not apply the theorem outside its width hypothesis
and supplies no proof of GE_bin.

Retaining the correlation of a binary prefix and its real tail does not
repair this by a uniform dyadic scalar. For a length-$m$ digit word set
$$
D_w=\sum_{j<m}p^{m-1-j}q^j d_j,\qquad
h_w=D_w(q^m)^{-1}\pmod{p^m}.
$$
The correlated cells for $\beta/q^m$ modulo one are
$$
(h_w+[106/115,107/115])/p^m.
$$
The tail interval is exact for unrestricted binary tapes: the two
affine images overlap because $q/p>1/2$ and cover the interval.
This assertion gives no ordinary integer realizing each tape.

For a positive integer multiplier $k$ not divisible by $p^m$, write
$k=p^v k_0$, $p\nmid k_0$, $v<m$, and flip digit $v$.
The two cell starts differ by a nonzero multiple of $1/p$ modulo one.
Their circular separation is at least $1/p$, and each cell has positive
width, so their union cannot fit in a closed arc of that length.
If $p^m\mid k$, a single cell has width at least $1/115>1/p$.
Translation cannot help. Every positive dyadic rational scalar has
form $k/q^m$ for some $m$, so the uniform scalar repair fails over
all finite binary contexts.

A specified ordinary integer's word might omit contexts. The argument
does not exclude a source-specific arithmetic estimate or a result for
disconnected arcs. The exact first tests use $m=1,2,3$ and retain
cell widths as well as their starts.

## An automatic code has a genuine original-height obstruction

[[theory/g2_divergence/native_remainder/L9161_binary_repetition_price/_index|L9161]]
proves directly, using ordinary integer congruences, that factor
complexity satisfies
$$
\liminf_{m\to\infty}\frac{P(m)}m
\ge\frac{\log128}{\log(243/128)}.
$$
For the Thue-Morse code, $P(2^k)\le4\cdot2^k$ gives the incompatible
fixed-original price
$u_0+1>(128^5/243^4)^{2^k}$.
The finite first tests reconstruct the least positive prefix originals
for lengths $10,20,40,80,160$.
General binary words can have exponential complexity. Neither a
general periodicity theorem nor a general GE_bin exclusion follows.

## GE_3 and GE_11

Retain two further open restrictions:

- GE_3: no positive ordinary infinite native word is a concatenation
  of 110 and 101.
- GE_11: no positive ordinary infinite native word is a concatenation
  of 11110111000 and 11110110100.

Their block parameters $(p,q,c_0,c_1)$ are
$(9,8,4,6)$ and $(2187,2048,2224,2352)$.
Both have positive deposits and $p/q>1$, so an infinite positive
ordinary path diverges. One-runs are bounded by three and four,
respectively, including block boundaries. Thus their envelopes are at
most 9 and 12. The envelope recurrence then supplies cofinal pd times.
This proves the implication directions L528 $\Rightarrow$ GE_3 and
L528 $\Rightarrow$ GE_11.

The exact fixed-original lattice dictionaries are
$$
\text{GE}_3:\quad v=(z+4)/2,\quad8v'=9v+s,
$$
$$
\text{GE}_{11}:\quad v=(z+16)/128,\quad2048v'=2187v+s,
\qquad s\in\{0,1\}.
$$
The native first-block guard makes these $v$ integers; for GE_11,
the source residue modulo $128$ is $-16$. Conversely the positive
source lattice and integral successors select the prescribed native
block residue. Every later state uses the same $v_0$.

For either pair $(p,q)$, append an eventually periodic continuation
to the actual length-$N$ prefix of this fixed $v_0$. It gives a
nonpositive rational two-adic shadow $\widehat v_N=a/b$, $b$ odd,
congruent to $v_0$ modulo $q^N$.
If one can select these shadows with reduced joint heights
$\max(|a|,b)\le H(v_0)$ uniformly in $N$, then
$$
q^N\le bv_0-a\le(v_0+1)H(v_0)
$$
for every $N$, a contradiction. The complete original price is therefore
a finite numerator-and-denominator bound $H(v_0)$; none is proved.
The threshold would be $N>\log_q((v_0+1)H(v_0))$.
A constant-zero tail always supplies a shadow
$-\sum_{j<N}p^{N-1-j}q^j s_j/p^N$, but not a uniform height bound.

The first tests derive the native deposits, the rational fixed points
$-4,-6,-16,-2352/139$, a positive six-block source of code 001100
for each language, the literal dictionaries, and the shadow divisibility
inequalities at the first five prefixes. These finite controls do not
supply $H(v_0)$.

## Recognized open-problem implication

The Periodicity Conjecture is stated in Lagarias, “The $3x+1$ problem
and its generalizations,” American Mathematical Monthly 92 (1985),
page 18: the parity map sends rationals with odd denominator onto
rationals with odd denominator. The
[[../library/lagarias_1985_generalizations/_index|source card records the conjecture and its implication to the Divergent Trajectories Conjecture]].
That published implication has direction
$$
\text{Periodicity Conjecture}\ \Longrightarrow\
\text{no divergent positive integer orbit}\ \Longrightarrow\
\mathrm{L528}\ \Longrightarrow\
\mathrm{GE}_{\rm bin},\mathrm{GE}_3,\mathrm{GE}_{11}.
$$
This is a recognized open-problem implication, not an imported proved
premise. No converse is asserted.

No implication to or from classical base-$3/2$ Mahler Z-numbers is known
here. A proposed bridge from generalized bases $9/8$ and $2187/2048$
to their digit paths would have to be read and examined in its exact
scope before use. If such a bridge is supplied, excluding the respective
path excludes those generalized Z-numbers, with that direction only.
Resemblance of rational-power recurrences supplies no classical implication.
