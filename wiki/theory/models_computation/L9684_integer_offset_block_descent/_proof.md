---
name: theory/models_computation/L9684_integer_offset_block_descent/_proof
title: "Proof of L9684"
desc: "Positive word peeling, exact integer cylinders, the ten offset-three rows, and cyclic whole-height assembly."
tags: []
sources: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# Proof of L9684

***

For a positive word $a=(a_1,\ldots,a_k)$ put $A=\sum_i a_i$,
$A_j=\sum_{i=1}^j a_i$ and

$$
N_a=\sum_{j=0}^{k-1}3^{k-1-j}2^{A_j}.
$$

Its affine map is $(3^k x+N_a)/2^A$. A given positive odd numerator
$N$ determines at most one prefix of $k-1$ positive exponents. At each
stage with leading term $3^j$, require $N>3^j$, take
$a=v_2(N-3^j)>0$, and replace $N$ by $(N-3^j)/2^a$. The last
remainder must be $1$. For specified total $A$, the final exponent is
$A$ minus the prefix sum and must be positive. This proves both the
uniqueness and the success criterion for the decoder.

If a positive word satisfies $3^k u+N_a=2^A v$ for positive odd
integers $u,v$, it is an actual native path. Modulo $2^{a_1}$, the
identity forces $2^{a_1}\mid3u+1$. If $k>1$, reducing one digit further
forces this quotient to be odd, since the remaining numerator is odd.
Induct on the remaining word. For $k=1$, the quotient is $v$, already
odd. All intermediate labels are positive. In particular, a composite
identity with these hypotheses certifies the exact valuations, not just
formal affine endpoints.

More generally use coordinates $x=2^w u-d$ and
$x_{\rm end}=2^z u_{\rm end}-e$. Direct substitution gives

$$
u_{\rm end}=\frac{3^k u+C}{2^{A+z-w}},\qquad
C=\frac{N_a+2^Ae-3^kd}{2^w}.
$$

If $C$ peels to a prefix $p$ of length $k-1$, the required final exponent
is $z+t$, where $t=A-w-\sum p$. In the rows below $d=e=3$,
$w=v_2(x+3)$ and $z=v_2(x_{\rm end}+3)\geq1$; every $t$ is
nonnegative. The cut labels are positive odd integers, so the realization
argument applies.

The exact cylinder of the source word is

$$
x\equiv r\pmod{2^{A+1}},\qquad
r=(2^A-N_a)(3^k)^{-1}\bmod 2^{A+1},\quad 0<r<2^{A+1}.
$$

This follows by requiring the composite quotient to be odd, and the converse
follows from native realization. A positive integer input $x>1$ is at
least $r$, or $r+2^{A+1}$ if $r=1$. Each row below has
$w=v_2(r+3)<A+1$, so that $w$ is fixed over its entire cylinder.
The resulting lower bounds on $u$ use the real order of ordinary integers;
they do not follow for positive rationals in the same 2-adic cylinder.

| Source word | $w$ | $C$ | Target prefix $p$ | $t$ | Integer lower bound on $u$ |
|---|---:|---:|---|---:|---:|
| $(2)$ | 2 | 1 | empty | 0 | 3 |
| $(3,2)$ | 4 | 5 | $(1)$ | 0 | 3 |
| $(1,2,2)$ | 1 | 19 | $(1,1)$ | 2 | 23 |
| $B=(1,3,1)$ | 1 | 23 | $(1,2)$ | 1 | 11 |
| $(1,1,1,4)$ | 1 | 103 | $(2,1,1)$ | 2 | 73 |
| $(1,1,3,3,1)$ | 1 | 665 | $(3,1,1,2)$ | 1 | 189 |
| $(1,1,5,2)$ | 1 | 739 | $(3,4,1)$ | 0 | 269 |
| $(3,1,3,3,1)$ | 5 | 227 | $(1,1,1,2)$ | 1 | 47 |
| $G=(1,2,3,1,2,1,1)$ | 1 | 3443 | $(1,1,2,2,1,2)$ | 1 | 1095 |
| $(1,3,2,1,2,1,1)$ | 1 | 3767 | $(1,2,1,2,1,2)$ | 1 | 1019 |

For completeness, the next table gives the exact whole charges on those
half-lines. Starting with $(s,q)=(2^w,-3)$ for the source and $(1,0)$
for the target, each step updates

$$
(s,q)\longmapsto (3s/2^a,(3q+1)/2^a).
$$

The charge is the maximum of all input-production lines $3su+3q+1$.
The target input lines do not depend on the last exponent $z+t$.
The displayed maximizing line in each entry dominates every other line:
its difference has nonnegative slope and nonnegative value at the stated
lower endpoint. These finite affine checks are also replayed exactly by the
evidence entry point. The source-minus-target difference has nonnegative
slope and strictly positive value at that endpoint.

| Source word | Source charge | Target charge |
|---|---|---|
| $(2)$ | $12u-8$ | $3u+1$ |
| $(3,2)$ | $48u-8$ | $(9u+5)/2$ |
| $(1,2,2)$ | $9u-11$ | $(27u+19)/4$ |
| $B$ | $9u-11$ | $(9u+5)/2$ |
| $(1,1,1,4)$ | $(81u-89)/4$ | $(81u+103)/16$ |
| $(1,1,3,3,1)$ | $(27u-31)/2$ | $3u+1$ |
| $(1,1,5,2)$ | $(27u-31)/2$ | $3u+1$ |
| $(3,1,3,3,1)$ | $96u-8$ | $(81u+65)/8$ |
| $G$ | $9u-11$ | $(27u+19)/4$ |
| $(1,3,2,1,2,1,1)$ | $9u-11$ | $(729u+1085)/128$ |

For example, the $G$ difference is $(9u-63)/4>0$ for $u\geq1095$.
Every intermediate halving and each endpoint is below an unhalved positive
production, so these charges are the full finite-path maxima.

Now assume a hypothetical ordinary source has the stated cyclic cover.
Every source label exceeds one. The target blocks join through the uniquely
defined normalized cut labels and hence form an ordinary positive native
cycle. Each block keeps its odd-step count and changes its exponent sum by
$z-w$. The changes telescope around the cycle, so the target has the same
$n,E$. A positive cycle containing $1$ consists of repetitions of the
single odd step with exponent $2$. Since $E<2n$, the target cannot be
terminal. Each target block charge is strictly below the corresponding
source block charge. There are finitely many blocks, so the target's whole
maximum is strictly below the source's whole maximum.

At every cut of a $B/G$ cover the outgoing source exponent is one, forcing
$x\equiv3\pmod4$ and $v_2(x+3)=1$. Thus $w=z=1$, giving the
two fixed replacements stated in the claim. No argument here forces an
arbitrary ordinary source into this language or forces its target to admit
another such cover.
