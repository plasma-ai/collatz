---
name: theory/models_computation/L9547_canonical_signed_endpoints/_proof
desc: "Signed reflection identifies the actual endpoint of a nonzero canonical parity cylinder with its least residue modulo the odd multiplier power."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T08:50:00Z
---

# theory/models_computation/L9547_canonical_signed_endpoints/_proof

Extend the shortcut map to all integers by

$$T_a^c(z)=\begin{cases}z/2,&2\mid z,\\(az+c)/2,&2\nmid z.\end{cases}$$

If two inputs differ by $2^n$, their first $n$ parities agree. More
precisely, after $j\le n$ common steps their difference is
$2^{n-j}a^{k_j}$, where $k_j$ is the common odd count. For $j<n$ this
is even, proving the next parity agreement and the assertion by induction.
Thus the trajectories from $x$ and $x-2^n$ have difference $a^k$ at time $n$.

A positive integer stays positive for either sign: at the smallest odd
input, $(a-1)/2\ge1$. A negative integer stays negative, since at the
largest negative odd input $(-a+1)/2\le-1$. Consequently their two
endpoints have opposite signs and the positive endpoint lies strictly
between zero and $a^k$.

Reflection changes the sign of the additive term exactly:
$T_a^c(-z)=-T_a^{-c}(z)$. Iterating gives

$$ (T_a^c)^n(x)=a^k-(T_a^{-c})^n(2^n-x). $$

Here the superscript $n$ denotes iteration. The usual exact affine
identity is $2^ny=a^kx+C$. Since two is invertible modulo $a^k$,
$y\equiv C2^{-n}\pmod{a^k}$, and the strict bounds identify its actual
representative. No approximation of the correction $C$ is used.

## Scope and controls

The hypothesis is on one ordinary positive integer in the canonical
interval, not on an arbitrary lift of its parity residue. There is no
requirement that its last value be a record or that its orbit diverge.
The identity holds equally for the native $3x-1$ and $5x+1$ controls and
proves neither their boundedness nor Collatz boundedness. In particular,
reflection of a small minus-three cycle produces a large complementary
plus-three source, not the same prescribed positive endpoint.
