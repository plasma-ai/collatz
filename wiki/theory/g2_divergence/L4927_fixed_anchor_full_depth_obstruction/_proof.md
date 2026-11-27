---
name: theory/g2_divergence/L4927_fixed_anchor_full_depth_obstruction/_proof
title: "Proof of L4927"
desc: "One positive original family keeps anchor 1, both entrance clocks and input full depth fixed while the retained source landing depth grows without bound."
tags: []
sources: []
created: 2026-10-28T20:50:00Z
updated: 2026-10-28T20:50:00Z
---

# Proof of L4927

***

## Fixed entrance and varying ordinary originals

Use the original payment of
[[theory/g2_divergence/L4924_guarded_original_graph_acquisition/_index|L4924]]
and the anchor construction of
[[theory/g2_divergence/L4926_original_price_first_integer_anchor/_index|L4926]].
Let $d=7$, $r=14$. The rational native comparison $-17/3^5$ first reaches
the integer 1 after the 15-letter word

$$
w_7=100000101000101.
$$

Set

$$
u_*=UR_3 I^{14}R_7 I^5,\qquad
v_*=1111\,I^{14}\,00101\,w_7.
$$

These words have lengths 88 and 66. Their actual endpoints satisfy

$$
Y=2+\frac{34}{3^{12}}(X+4). \tag{1}
$$

For $j\ge10$ put $V=h=6j$, $L=2j-1$, and define the odd-denominator
rational $z$ coordinate

$$
p_j=-\frac{4(3^{j+11}+17)}{17}.
$$

Let $w_j$ be its first $h+3$ literal bits and $f_j$ the opposite of the
next bit. The reduced denominator is exactly 17 throughout this rational
orbit: both ternary branches preserve a negative 17-adic valuation.
Let

$$
u_j=u_* I^L w_j f_j,\qquad H=|u_j|.
$$

Choose the least positive ordinary $N=n_j+1$ in the binary cylinder
$u_j0^{4H}$ with $n_j\equiv0\pmod3$. Such an $N$ exists and is
less than $3\cdot2^{5H}$. The original source $m_j=M(N)-1$ is the one
fixed by L4924 for this original. Its comparison anchor is always 1.

## Forced source spike

At the landing (1), the input guard gives a positive odd integer $k$ with

$$
X+4=3^{12}2^{V-1}k,\qquad
Y=2+17\cdot2^V k. \tag{2}
$$

Indeed the input at the end of $I^L$ is
$4(3^{10+4j}k-1)$. At the rational value
$k_0=-(17\cdot3^{3j-1})^{-1}$ this is $p_j$.
For odd-denominator rational starts, equality of the first $s$ parity
bits and inequality of the next is equivalent to an initial difference
of exact 2-adic valuation $s$: the difference after the common word
is multiplied by an odd number divided by $2^s$.
Thus shadowing $p_j$ for $h+3$ bits and flipping the next bit gives

$$
k\equiv k_0+2^{h+1}\pmod {2^{h+2}}. \tag{3}
$$

The derivative $4\cdot3^{10+4j}$ accounts for the two removed powers
of two. Equation (3) makes $k$ odd and proves (2).

In native coordinates the source landing is $1+17\cdot2^Vk$.
It follows the anchor cycle's word $(10)^{V/2}$ for $V$ steps, then
takes an even step. At source clock $V+1$ its $z$ coordinate is

$$
\frac{3+17\cdot3^{3j}k}{2}.
$$

The numerator vanishes at $k_0$. By (3) it has valuation exactly $h+1$,
so this state's depth is exactly $h$. Consequently

$$
D(T^{66}m_j)\ge3h-2(V+1)=6j-2. \tag{4}
$$

## Both complete input envelopes are six

At the landing, the $I^L$ run has depth contributions at most six.
Write $p_j(t)$ for the subsequent rational shadow. Its numerator
is nonzero and

$$
|17p_j(t)|+17
 \le(3/2)^t(4\cdot3^{j+11}+85). \tag{5}
$$

This follows by induction: for $F_1$ the left expression is at most
$3/2$ times its previous value, and for $F_0$ the triangle inequality
gives the same bound. Thus the rational depth is at most the base-two
logarithm of the right side. In the actual finite shadow the final
flipped letter can extend a rational odd run by at most one letter;
the following zero ends it. Since
$4\cdot3^{j+11}+85<8\cdot3^{j+11}$, the actual shadow's depth is less than

$$
4+\frac85(j+11)+\frac35t.
$$

Subtracting the clock discount from $3L+t$ gives at most

$$
\frac{354-36j}{5}-\frac t5<6,\qquad j\ge10.
$$

The flipped letter itself has depth at most one. Every prescribed
zero has depth zero.

For completeness after the padding, let $O$ be the odd count of $u_j$.
The word bound
$F_{u_j}(N)\le(3^O/2^H)(N+2^H-1)$ implies an endpoint less than
$4\cdot3^O$ after the $4H$ zeros. From the landing at least $4H$ steps
have passed. The universal positive growth bound
$z_{t+s}\le(3/2)^sz_t$ bounds the entire remaining contribution by

$$
3\log_2 z_t-2t
 <6+\frac{24}5H-8H<6,
$$

using $O\le H$. This controls every later clock, regardless of the
unprescribed continuation. Hence $D(T^{88}n_j)=6$.
The earlier fixed entrance has only depth-two and depth-three runs
before its delayed seven-odd burst; all its discounted contributions
are at most six. The same tail bound therefore gives $D(n_j)=6$.

L4924 pays $m_j$, and L4926 pays the anchor 1. The deep depth and clearing
word are fixed, while (2) forces the original and the pre-clearing source
value to infinity as $j$ grows. Its fixed additive clearing deposit divided
by that source value therefore tends to zero.

## Exact samples and scope

For $j=10,12,16,24,40,64$, the retained originals have bit lengths
$1045,1166,1402,1886,2846,4287$, and the source landing full depths
are $58,70,94,142,238,382$, attaining (4). The evidence computes complete
envelopes using a universal future-growth certificate.

This counterexample is about a uniform bound across originals at a
specified landing. It refutes neither a bound depending on the entire
original, adaptive later exits, nor cofinal H2 for one ordinary source.
It supplies no divergent ordinary realization and no counterexample to
the complete minimum-conditioned supplier. The rational shadow prescribes
a finite guard; the actual input and source in the theorem are positive
ordinary integers. The construction uses the literal ternary anchor
cycle and denominator 17, and makes no exclusion of the native controls.
