---
name: theory/g2_divergence/native_remainder/L9141_concave_clock_consumer/_proof
title: Proof of concave-clock depth transport
desc: A decreasing secant slope compares later one-runs with the elapsed time from a source pd anchor; exact zero counts give the separate growth identity.
tags: []
sources: []
created: 2026-10-28T10:30:00Z
updated: 2026-10-28T10:30:00Z
---

# Proof of concave-clock depth transport

The zero of index $k$ is the position immediately before the $k$th
zero step, starting with index zero. Ordinary shifted sources have
infinitely many zeros: an eventual one tail would decrease their
nonnegative two-adic valuation forever. Their depth is exactly the
length of the following one-run.

Fix a source pd time $p$ of depth at most $W$, and let
$A=\lceil f(p)+h-B\rceil\ge0$. Let $U_k$ be the first zero at or
after $p$. Then $U_k-p=d(p)\le W$. The clock's lower bound gives
$V_k\ge A$, and its upper bound gives $V_k-A\le bW+2B$.
Every output depth from $A$ up to $V_k$ is therefore at most $bW+2B$,
so its contribution to the envelope at $A$ is at most $3bW+6B$.

Consider a later complete output one-run starting at $V_j+1$, where
$j\ge k$. Put $\delta=U_{j+1}-U_j$ and

$$
q=\frac{f(U_{j+1})-f(U_j)}\delta.
$$

Its length $r'$ is at most $q\delta+2B-1$. Concavity gives
$f(U_j)-f(p)\ge q(U_j-p)$. Also, since
$A<f(p)+h-B+1$, the lower clock bound implies
$V_j+1-A\ge f(U_j)-f(p)$. Therefore

$$
3r'-2(V_j+1-A)
\le q\{3\delta-2(U_j-p)\}+6B-3.
$$

At the source time $U_j+1$ the depth is $\delta-1$. The pd inequality
at $p$ gives

$$
3\delta-2(U_j-p)\le3W+5.
$$

Using $0<q\le b$ and $3W+5>0$ bounds the preceding output score by
$b(3W+5)+6B-3$. At each successive interior point of the run its
score decreases by five. Output zeros have nonpositive score. Together
with the initial partial interval this proves

$$
D_Z(A)\le3bW+6B+5b.
$$

The anchors $A$ are cofinal because $f(p)\ge ap$ and $a>0$.
The discounted-envelope lemma in
[[theory/g2_divergence/native_remainder/L9134_zero_event_dilation/_proof|L9134]]
gives the stated cofinal pd bound: non-pd steps increase the finite
envelope by two, while a downward crossing of a fixed bound has a pd
predecessor at most three above it. Its finiteness and attainment follow
from $S(z)\le3z/2$ and $3\log_2(3/2)<2$.

## The separate growth condition

Exactly $k$ zero steps have occurred before either zero of index $k$.
Thus

$$
\frac{\mu_Z(V_k)}{\mu_z(U_k)}=(3/2)^{V_k-U_k}
\ge(3/2)^{f(U_k)-U_k+h-B}.
$$

The stated weighted-product hypothesis makes $\mu_Z$ unbounded.
Positive forcing gives $Z(t)\ge\mu_Z(t)Z(0)$. The output is an
unbounded deterministic positive integer orbit, hence tends to infinity.
For $a\ge1$, the weight is at least one; a divergent ordinary source
has unbounded products at its zeros by
[[theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_proof|L9133's distinct-integer record argument]].

For binary source blocks, $U_{2j}=7j+2+s_j$ and $U_{2j+1}=7j+6$.
At a zero of index $k$,

$$
\mu_z(U_k)(3/2)^{f(U_k)-U_k}
=\frac{(3/2)^{f(U_k)}}{3^k}
\ge\frac{(3/2)^{(4/5)U_k}}{3^k}.
$$

Since $U_k=(7/2)k+O(1)$, the right side grows geometrically. The
fifth power of its growth base is $3^9/2^{14}>1$.

## Variable clocks and arithmetic controls

For instance $f(t)=t+\sqrt{t+1}-1$ is concave with slopes in
$[1,3/2]$. The integer zero times
$V_k=U_k+\lfloor\sqrt{U_k+1}\rfloor-1$ have error less than one
and unbounded departure from any affine clock. This shows the scope of
the word-level consumer; it does not construct an ordinary output with
those zeros.

The depth part is combinatorial. The growth part uses positive forcing,
which fails on the $3x-1$ shifted cycle $4,6,9$ despite its homogeneous
multiplier $9/8$. Positive forcing for the five multiplier does not
supply a smaller positive remainder: its corresponding binary coefficient
$256-5^5$ is negative. The theorem asserts no such source selection.
