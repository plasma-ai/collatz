---
name: theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_proof
title: Proof of zero-event dilation transport
desc: A comparison of remaining odd runs controls every future depth; bounded discounted depth gives pd returns and record products give growth.
tags: []
sources: []
created: 2026-10-28T04:18:10Z
updated: 2026-10-28T04:18:10Z
---

# Proof of zero-event dilation transport

Write letter 1 for $z\mapsto3z/2$ and letter 0 for
$z\mapsto(z+1)/2$. For an ordinary state $z\ge2$, $v_2(z)$ is the exact
length of the following run of ones. Both letters occur infinitely often:
an eventual all-zero tail would repeatedly halve the positive integer
$z-1$, and an all-one tail would indefinitely decrease $v_2(z)$.

## Discounted depth and pd subsequences

Since $S(z)\le3z/2$ for $z\ge2$,

$$
3v_2(z_{t+r})-2r
\le3\log_2 z_t+(3\log_2(3/2)-2)r\longrightarrow-\infty.
$$

The coefficient is negative because $3^3<2^5$. Thus $D(t)$ is finite
and attained. It obeys

$$
D(t)=\max(3v_2(z_t),D(t+1)-2).
$$

At a non-pd time $D(t+1)=D(t)+2$. At a pd time with positive depth,
the next depth is one smaller, so $D(t+1)\ge D(t)-3$; the same
inequality is trivial at depth zero. Consequently, for any $C\ge0$,
cofinally many times with $D(t)\le C$ imply cofinally many pd times
with depth at most $\lfloor(C+3)/3\rfloor$. Indeed, any downward
crossing from above $C$ has a pd predecessor with $D\le C+3$.
If these crossings are not cofinal but $D\le C$ occurs cofinally,
then $D$ is eventually bounded by $C$, and the non-pd increase by two
forces cofinal pd times. The converse follows immediately from the
definition of pd.

## Full-future depth comparison

Assume $|V_k-cU_k-d|\le B$. For an integer output time $t>V_0$ put

$$
s=\left\lceil\frac{t-d+B}{c}\right\rceil.
$$

If $t$ is an output zero, its depth is zero. Otherwise choose consecutive
zeros $V_{k-1}<t<V_k$. The lower bound at $k-1$ gives
$s>U_{k-1}$. If $s\le U_k$, the source depth at $s$ is $U_k-s$ and
the output depth is $V_k-t$. The upper bound at $k$ and the ceiling give

$$
v_2(Z_t)\le c\,v_2(z_s)+2B+c. \tag{1}
$$

If $s>U_k$, then $V_k-t<2B+c$, proving (1) again since source depth
is nonnegative. This handles crossing a source zero during the rounding.

Take a source pd time $p$ of depth at most $W$, sufficiently late that
$a=\lceil cp+d-B\rceil>V_0$. At output time $t=a+r$ we have
$s\ge p$ and

$$
s-p\le r/c+1/c+1.
$$

By the pd property, $3v_2(z_s)\le3W+2(s-p)$. Hence (1) yields, for
every integer $r\ge0$,

$$
3v_2(Z_{a+r})-2r\le3cW+6B+5c+2.
$$

The times $a$ are cofinal. The discounted-depth lemma proves the required
bounded-depth pd subsequence of the one output orbit.

## Growth

Before its zero of index $k$, the source has made $k$ zeros and $U_k-k$
ones. The corresponding output has $k$ zeros and $V_k-k$ ones. Therefore

$$
\frac{\mu_Z(V_k)}{\mu_z(U_k)}=(3/2)^{V_k-U_k}.
$$

The clock hypothesis bounds this ratio below by
$(3/2)^{(c-1)U_k+d-B}$. For $c\ge1$,
[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_index|L9133]]
makes the numerator products unbounded when the source diverges. The same
conclusion follows for $c<1$ under the stated weighted-product hypothesis.
Positive forcing gives $Z_t\ge\mu_Z(t)Z_0$, so the ordinary output
diverges, again by L9133's deterministic integer argument.

## Binary specialization and limits

For source blocks $1101110$ and $1110110$, indexed by $s_j\in\{0,1\}$,

$$
U_{2j}=7j+2+s_j,\qquad U_{2j+1}=7j+6.
$$

Thus the extra growth hypothesis holds when
$c>2\log(3)/(7\log(3/2))$. At $c=6/7$ the output zero positions are
$V_k=3k+O(1)$, so their products grow like $(9/8)^k$. Their consecutive
gaps are at most $24/7+2B$, which also bounds output depths directly.

The depth proof is a statement about zero locations and does not distinguish
the arithmetic controls. The growth proof uses positive forcing, which
fails on the $3x-1$ cycle $4,6,9$. Positive forcing alone also holds for
the integral $5x+1$ shift and supplies no smaller source there. No
source-selection theorem is part of this consumer.
