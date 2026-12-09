---
name: theory/g2_divergence/L9345_growing_paid_ge_return/_proof
title: "Two-block growth and original-source bridges"
desc: "Literal branch identities give a merger, and powers of nine select ordinary exponents whose fixed half-prefix reaches the gate after both original digit streams end."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T08:21:53Z
---

# Two-block growth and original-source bridges

***

All arithmetic is for $T(x)=x/2$ at an even integer and $(3x+1)/2$
at an odd integer. A finite word of length $l$ has one literal source
residue modulo $2^l$: extending the word by one bit fixes one more
source bit because the current odd multiplier is a unit modulo 2.
Writing its affine branch as $(ax+b)/2^l$, that residue is
$-b/a\pmod{2^l}$. These statements follow by induction on $l$. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

## A local merger with two-block growth

The blocks $M_0=1101110$ and $M_1=1110110$ have domains
$x\equiv91,39\pmod{128}$ and branches $(243x+287)/128$ and
$(243x+251)/128$, respectively. For $y=3x+2$, the corresponding
initial input/output words are $1101/1100$ or $11101/11100$.
Substitution in the two source congruences verifies their literal
parities. Their values agree:

$$
\frac{27x+23}{16}
=\frac{9(3x+2)+5}{16},\qquad
\frac{81x+73}{32}
=\frac{27(3x+2)+19}{32}.                         \tag{1}
$$

Determinism keeps the two futures equal thereafter. If two input
blocks have deposits $c_1,c_2\in\{251,287\}$, their common endpoint is

$$
z=\frac{59049x+243c_1+128c_2}{16384}.
$$

Consequently

$$
16384(z-y)=9897x+243c_1+128c_2-32768
\ge9897x+60353>0.                               \tag{2}
$$

Both clocks advance fourteen and both values increase. The first
block alone need not increase the output above $y$.

## Two bridges from the original pair

Fix positive odd $u$ and $h\ge1$, and put

$$
n=u2^{h+3}-1,\quad m=n\mathbin{\gg}1=u2^{h+2}-1,\quad Z=u3^h.
$$

Each original has $h$ initial odd steps, after which the actual
states are $8Z-1$ and $4Z-1$. The following table gives literal
branches from these two states. The input and output clocks in the
table are measured from their common clock $h$.

| bridge | condition on $Z$ | input word | output word | $X$ | $Y$ |
| --- | --- | --- | --- | --- | --- |
| $V$ | $Z\equiv49\pmod{64}$ | 111010000 | 11000111 | $(81Z-1)/64$ | $(243Z+125)/64$ |
| $W$ | $Z\equiv69\pmod{128}$ | 1110110000 | 110011011 | $(243Z+1)/128$ | $(729Z+259)/128$ |

In both rows $Y=3X+2$. The source residues of the input words are
391 and 551; those of the output words are 195 and 275. Thus the
displayed conditions ensure both words simultaneously. These are
branches of the same two originals, not newly chosen ancestors.

If $X$ is odd, then $Y$ is odd and

$$
T(Y)=3T(X)+2.                                    \tag{3}
$$

Any prescribed run of $\ell$ actual odd steps therefore delays the
gate while advancing both clocks and increasing both values.

## A fixed pair beyond its original bits, for each odd part

Choose $V$ if $u\equiv1,3\pmod8$ and $W$ if
$u\equiv5,7\pmod8$. Let $k=9$ or $10$ be its length and set

$$
\ell=\max(0,\operatorname{bitlength}(u)+4-k).
$$

Prescribe the finite input word consisting of that bridge,
$1^\ell$, and then $M_0M_0$ for $V$ or $M_0M_1$ for $W$.
Let $l$ be its length, $r$ its residue modulo $2^l$, and
$s=l-3$. Since both bridges start with exactly three ones,
$r+1$ is divisible by 8 and not 16. Set $U=(r+1)/8$, considered
modulo $2^s$. The bridge gives $U\equiv1\pmod8$ for $V$ and
$U\equiv5\pmod8$ for $W$. In either case $U/u$ is 1 or 3 modulo 8.

For $j\ge0$, successive squaring proves
$v_2(9^{2^j}-1)=j+3$. Hence powers of 9 are precisely the units
equal to one modulo 8 in $\mathbb Z/2^s\mathbb Z$.
Multiplying them by 3 gives precisely the units equal to three
modulo 8. Powers of 3 therefore have order $2^{s-2}$ and cover
exactly these two unit classes. It follows that

$$
u3^h\equiv U\pmod{2^s}                           \tag{4}
$$

has infinitely many positive integer solutions $h$ in one arithmetic
progression. After selecting any such $h$, fix $n$ and $m$ as above.
Equation (4) gives $8Z-1\equiv r\pmod{2^l}$; the entire input word
and the bridge's output word are now forced. Equation (3) forces
the subsequent output odd run. At

$$
t=h+k+\ell,\qquad s_{\rm out}=t-1
$$

the actual pair satisfies the hypothesis of (1) and (2).

The original bit lengths are
$h+3+\operatorname{bitlength}(u)-\mathbf1_{u=1}$ and one less.
The choice of $\ell$ makes $t$ strictly exceed the first length,
and $s_{\rm out}$ strictly exceed the second. Thus both original
digit streams are permanently zero before the gate.
The originals have prices $(u,h+3)$ and $(u,h+2)$; payment uses
these original values, not a later state. Every member of the
progression is a separate fixed positive pair with a complete
deterministic future.

## Scope and controls

This proves existence of infinitely many suitable exponents for
each odd part, not coverage of the exponent of an already specified
minimum. Membership of a constructed source in an infinite eventual
GE class has not been proved.

On either native control, $T_{3,-1}$ or $T_{5,1}$, the same chosen
original is 7 modulo 8 and its first odd step is followed by an even
step. The required long odd prehistory fails. The delay identity (3)
also changes: $T_{p,c}(3X+2)=3T_{p,c}(X)+(p-c)$ for odd $X$,
and $p-c=4$ in both controls. Thus the proof does not meet its own
hypotheses on those maps.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/evidence/_index|exact evidence]]
recomputes the finite words and affine identities, all four local
two-block cases, six modular lifts, two complete ordinary pairs,
native controls and original-coordinate form evaluations. The
group and quantifier arguments above establish the infinite family;
a finite replay alone does not.
