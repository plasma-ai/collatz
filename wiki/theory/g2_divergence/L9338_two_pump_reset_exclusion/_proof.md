---
name: theory/g2_divergence/L9338_two_pump_reset_exclusion/_proof
title: "Two-pump reset exclusion — proof"
desc: "Dyadic divisibility forces exponentially small multiplier defects; L328 makes both repeat counts bounded, leaving two exact finite boxes."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Two-pump reset exclusion — proof

***

Use [[theory/g2_divergence/L9338_two_pump_reset_exclusion/_index|L9338's conventions]].
Put $V=110$, $W=10$. Their branch maps are

$$
V(y)=\frac98(y+5)-5,\qquad W(y)=\frac34(y-1)+1.
$$

Suppose a reset exists, and put
$\mu=(9/8)^p$, $\nu=(3/4)^q$, $M=\mu\nu$ and $\delta=1-2M$.
The output is $My$ plus a positive constant, and its target is
$(y-1)/2$. Consequently $M<1/2$ and $0<\delta<1$.

For any word $F(z)=(az+c)/d$, $a$ odd and $d$ a power of two, set
$H(z)=(a-d)z+c$. Then $H(F(z))=(a/d)H(z)$. If one integer actually
follows $r$ repetitions, its endpoint is integral, so $d^r\mid H(z)$.
In particular the initial $V^p$ forces $8^p\mid y+5=x+4$, and an
initial $W^q$ forces $4^q\mid y-1=x-2$.

## Lower bound for the defect

Set $b=2p+q$, $a=3p+2q$. The measure consumed from
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] is

$$
\left|\log_2 3-\frac AB\right|>
\frac1{360B^{143/10}}\qquad(A\in\mathbb Z,\ B\ge1).
$$

Use $A=a-1$, $B=b$, and $\log 2>1/2$. Since
$\log(2M)=b\log3-(a-1)\log2$, it follows that
$|\log(2M)|>1/(720b^{133/10})$. If $\delta\le1/2$, then
$-\log(1-\delta)\le2\delta$, whence

$$
\delta>\frac1{1440b^{133/10}}. \tag{1}
$$

We also use the elementary window $79/50<\log_2 3<8/5$ retained
with L328. Both inequalities can be checked directly as
$2^{79}<3^{50}$ and $3^5<2^8$.

## The order $V^pW^q$

Composition and the required endpoint give

$$
x=4+\frac{4\nu(4\mu-3)}\delta,\qquad
\delta(x+4)=8-12\nu. \tag{2}
$$

Here $x+4$ is a positive multiple of $8^p$, so
$\delta<8/8^p<16/8^p$. If $p\ge100$, then $\delta<1/2$ and
$-1<\log_2(2M)<0$. Writing $L=\log_2 3<8/5$ gives

$$
-1<1+p(2L-3)+q(L-2)<1+p/5-2q/5.
$$

Thus $q<(p+10)/2$ and $b<3p$. Combining with (1) would require
$8^p<23040(3p)^{133/10}$. The reverse inequality at $p=100$ is
the exact integer check

$$
8^{1000}>23040^{10}300^{133}.
$$

It persists for every $p\ge100$, because the polynomial's ratio at
consecutive integers is at most $(101/100)^{133/10}<2<8$;
the stronger rational comparison $101^{14}<2\,100^{14}$ is checked.
Therefore $p\le99$.

The first $V$ forces $x\equiv4\pmod8$, and (2) gives $x>4$,
so $x\ge8$. Equation (2) implies $\delta<2/3$, hence $2M>1/3>1/4$.
Repeating the displayed logarithmic comparison with lower bound $-2$
gives $q<(p+15)/2$, so certainly $q\le56$.

## The order $W^qV^p$

Here the endpoint equation is

$$
\delta(x-2)=12\mu-10. \tag{3}
$$

The right side is positive, and $x-2$ is a positive multiple of $4^q$.
Thus $\delta<12\mu/4^q=12M/3^q<6/3^q$. For $q\ge100$,
(1) applies. The inequalities $M<1/2$ and $L>79/50$ give

$$
0>1+p(2L-3)+q(L-2)>1+4p/25-21q/50.
$$

Consequently $8p<21q-50$, $p<3q$, and $b<7q$.
Equation (1) would require $3^q<8640(7q)^{133/10}$. Its reverse
at $q=100$ is the exact check

$$
3^{1000}>8640^{10}700^{133},
$$

and the same ratio bound, now with $2<3$, propagates it thereafter.
Hence $q\le99$ and $p\le299$.

## Finite arithmetic and scope

For each pair in the two boxes, compose its output word as
$(Ay+B)/D$. Substitution of $y=x-1$ and the target $x/2-1$ gives

$$
(D-2A)x=2D-2A+2B. \tag{4}
$$

The denominator is nonzero since $A$ is a positive power of three
and $D$ a power of two. The helper `util/pumped_bridges.py` under the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/evidence/_index|evidence owner]]
composes powers by the exact formula
$(az+c)/d\mapsto[a^rz+c(d^r-a^r)/(d-a)]/d^r$.
It checks (4) for all $99\cdot56=5544$ forward pairs and all
$299\cdot99=29601$ reverse pairs. None gives a positive even integer
$x$. These boxes, the three threshold comparisons, and the logarithmic
window comparisons use only integers. The reduction above is what makes
the finite check imply the infinite exclusion.

The integrality of the same ordinary endpoint is essential. Real
pointwise solutions need not have either divisibility property. The
bounded signed ternary and quinary scans recorded in the research account
are controls only; no infinite cousin theorem is inferred. The argument
does not constrain general output words, arbitrary interleavings, changing
input words, or other endpoint rows. In particular it proves no ordinary
coasting exclusion or instance of L528.
