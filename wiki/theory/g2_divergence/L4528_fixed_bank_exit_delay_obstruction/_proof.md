---
name: theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/_proof
title: "Three shifted poles and a complete input-depth certificate"
desc: "A rational template yields finite positive sources whose three affordable outputs have arbitrarily distant full-depth exits."
tags: []
sources: []
created: 2026-10-27T10:00:00Z
updated: 2026-10-27T10:00:00Z
---

# Three shifted poles and a complete input-depth certificate

***

This proves
[[theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/_index|L4528]].
Parity for an odd-denominator rational is its usual 2-adic parity.
The rational template below is not the positive input orbit.

## The templates and their positive realizations

Set $r=-145/81$. Its first word is $1111$, reaching $-5$,
and then it follows the negative cycle with word $110$.
The three shifted templates reach $-1$ as follows, by exact
rational substitution:

| Template | Word to $-1$ | Clock $h_i$ | Value at clock four | Depth there |
| --- | --- | --- | --- | --- |
| $r-2$ | $1001110$ | $7$ | $-13/9$ | $2$ |
| $r-4$ | $1101100100$ | $10$ | $-25/3$ | $1$ |
| $r-6$ | $101101000$ | $9$ | $-34/3$ | $0$ |

For a finite word $e_0\ldots e_{t-1}$, put
$a_0=1,C_0=0$ and

\[
a_{j+1}=3^{e_j}a_j,\qquad
C_{j+1}=3^{e_j}C_j+e_j2^j.
\]

Its least positive ordinary realizer is the representative of
$-C_t a_t^{-1}\pmod{2^t}$ in $[1,2^t]$. Apply this
construction to $w0^c$, where $w=1111(110)^b$ and
$M,O,Y,c$ are as in the statement. This fixes a single positive
integer $n$, with $n>6$ and $n\le2^{M+c}$.

Every prefix multiplier of $w$ is at least one: the initial
four odd steps expand, and every later whole return has multiplier
$9/8$, with larger partial-return multipliers. Its positive affine
carry therefore gives $T^s(n)\ge n$ for $0\le s\le M$.

## The input pd certificate includes the entire future

At the end of the zero spacer, let $y=T^{M+c}(n)$.
The carry bound $C_M<3^O2^M$ and $n\le2^{M+c}$ give
$y+1\le2\cdot3^O+1=Y$. The choice of $c$ ensures
$Y^3\le2^{2c}$.

For every positive integer $z$ and $h\ge0$,

\[
2^{3d(T^h z)-2h}\le(z+1)^3(27/32)^h.
\tag{1}
\]

Indeed $T(z)+1\le(3/2)(z+1)$ and
$2^{d(z)}\le z+1$. As seen from clock four, every score
at clock $M+c+h$ is at most

\[
3\log_2Y-2(M+c-4)+h\log_2(27/32)
\le-2(M-4)<0.
\]

Before the spacer the input depths from clock four are at most
two, and during the spacer they are zero. The depth at clock
four is exactly two. Thus its full, untruncated envelope is
$D(T^4n)=6$.

## All three output streams remain cheap

The input matches $r$ for $M$ parity bits. Its next bit is
zero, whereas the template's next bit is one. Applying the
common $M$-step affine word proves $v_2(n-r)=M$.
At the three pole clocks $h_i$, therefore,

\[
T^{h_i}(n-2i)+1=P_{n-2i}(h_i)(n-r),\qquad
d(T^{h_i}(n-2i))=M-h_i.
\tag{2}
\]

The output thereafter has odd steps through clock $M-1$,
and its depth at each clock $h_i\le s\le M$ is $M-s$.
In particular $K_{n-2i}(M)=n-r=n+145/81$.

For the positive shortcut map, $K$ is nondecreasing: it stays
constant on odd steps and increases by $1/P(s)$ on an even
step at clock $s$. Hence $K_{n-2i}(s)\le n+145/81<n+2$
for every $0\le s\le M$. At clock four, direct substitution
in the three template words gives

\[
(K_{n-2}(4),K_{n-4}(4),K_{n-6}(4))
 =(n+1,n-23/9,n-13/3),
\]

with depths $(2,1,0)$.

## Full shallow exits remain arbitrarily far away

For $4\le s<h_i$, the future peak in (2) has score

\[
3(M-h_i)-2(h_i-s)=3M-5h_i+2s\ge3M-42.
\]

For $h_i\le s\le M-3$, the current depth is at least
three, so its full envelope is at least nine. Since $M\ge19$,
these two estimates prove that every output has $D>6$ at
all clocks from four through $M-3$.

More generally, choose $M$ with $3M-42>W$. Before its pole
each output has a future score greater than $W$. After its pole,
at any clock $s<M-\lfloor W/3\rfloor$, its current depth
already gives $3d>W$. This proves the general statement.
In particular no waiting bound depending only on the displayed
local constants can guarantee a shallow exit.

## Additional finite height controls

The word of $n=9778637$ through clock $47$ is

~~~text
10010010100101010010010101011010110100110010110
~~~

It contains neither $000$ nor $111$. The endpoint is $2182$
with full envelope four. Each of $n-2,n-4,n-6$ has reached
$1$ with fifteen odd steps, so its normalized height is
$2^{48}/3^{15}>2(n+1)$. This refutes the factor-two bound
on all finite words with both runs bounded by two. The input
has already fallen below its source.

A separate control $n=27$ at clock $21$ has endpoint $593$
and full envelope three, hence is pd of depth one. All input
states through clock $58$ are at least $27$; all input prefix
multipliers through clock $21$ are at least one. Nevertheless

\[
(K_{25}(21),K_{23}(21),K_{21}(21))
=\left(\frac{2097152}{19683},\frac{4194304}{19683},
\frac{2097152}{6561}\right),
\]

all greater than $2(27+1)$. Thus these past-minimum conditions
and a genuine shallow pd cut do not supply the bound either.
The input later falls below $27$, so global least-counterexample
minimality is outside both controls.

## Scope and cousin maps

The theorem produces arbitrarily long finite positive instances,
not one infinite ordinary counterexample. Its full input-depth
certificate uses $27<32$; the quinary counterpart would require
$125<32$ and fails. On the signed positive cycle $5,7,10$,
normalized shifted height is bounded despite the orbit being
bounded, so the positive-map bounded-height consumer cannot be
imported unchanged. A supplier using global divergence and
minimality, with arbitrarily late exits on the same affordable
member, remains open.
