---
name: theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/_proof
title: "Proof of L1158"
desc: "Separated integer-realizable triangles with a common conductor n^(9/10) pass every fixed-count budget but have subexponential white-point weight."
tags: []
sources: []
created: "2026-10-24T13:04:26Z"
updated: 2026-10-24T13:14:24Z
---

# Proof of L1158

***

This author-recorded construction proves
[[theory/models_computation/tao_power_rate/L1158_partial_conductor_countermodel/_index|L1158]].
The model is deliberately not the black set of one primitive frequency.

## Separated triangles covering a typical strip

Take even $t\to\infty$ and put

$$n=t^{30},\quad L=t^{20},\quad M=t^{18},\quad T=t^{27},
\quad J=n/2,\quad d=4L+2M,\quad a_9=\log_2 9<4.$$

Define

$$R=1+\left\lfloor\frac{J-T-L-1}{L+M}\right\rfloor,\quad
j_i=1+i(L+M),\quad l_i=4(j_i+L)+M,\quad 0\leq i<R.$$

Initially use triangles of vertical size $d$:

$$j\geq j_i,\quad y\leq l_i,\quad
a_9(j-j_i)+(l_i-y)\leq d. \tag{1}$$

Their lowest height is $4j_i-M$. The lowest height of the next triangle
is $l_i+2M$, so the triangles are vertically separated.
Their horizontal lengths are less than $d/3$.
Since $T/L\to\infty$ and $j_i+L\leq J-T$, they lie at least $T/2$
from the right boundary for large $t$.
Also $l_i\leq4(J-T)+M<2n$, and $N_i=n-2j_i+2\geq2T$.

For every column $j_i\leq j\leq j_i+L$, the whole strip
$|y-4j|\leq M$ lies in triangle $i$. The lower boundary starts at
$4j_i-M$ and has slope $a_9<4$; the top remains at least $4j+M$.

For every fixed $r$, the size sum of $r$ selected triangles is at most
$rd\log2=o(T)\leq(\min N_i)\log3$ for large $t$.
After clipping at a new left boundary, a nonempty retained piece has
conductor at least $T$, by the right-boundary estimate, and has no larger
size. The same fixed-$r$ argument applies. Meanwhile
$R\sim n/(2L)=\Theta(n^{1/3})$, beyond every fixed count.

## A long model chain and its typical probability

For the word $3,5,3,5,\ldots$, the height is $B_j=4j-1$ at odd columns
and $4j$ at even columns. Since $L+M$ is even, every $j_i$ is odd.
The first marked point in triangle $i$ is $(j_i,4j_i-1)$; its depth is
$4L+M+1$. It is above the previous top by $3M-1>0$.
Thus the stopped exploration has exactly $R$ entries and

$$\sum_i d_i=R(4L+M+1)=(2-o(1))n,\qquad R/n\to0. \tag{2}$$

The model also defeats an exponential probability repair. The centered
Pascal increments have an exponential moment, so their moment generating
function is at most $\exp(Cs^2)$ for small $|s|$.
Apply Chernoff with $s$ a constant multiple of $M/n$ and use a union bound
over $j\leq J$ to obtain

$$\Pr\left(\max_{j\leq J}|B_j-4j|>M\right)
\leq Cn\exp(-cM^2/n)=o(1). \tag{3}$$

Here $M^2/n=t^6$. On the complementary event, every mark in any of the
$R$ disjoint column intervals $[j_i,j_i+L]$ is black. At most

$$U=J-R(L+1)=O(T+nM/L+L)=O(n^{14/15})=o(n)$$

other columns remain. Hence

$$\mathbb E[2^{-W_n^{\rm model}}]\geq(1-o(1))2^{-U}
=\exp(-o(n)). \tag{4}$$

This is a lower bound on the expectation under the genuine Pascal law,
with the artificial black set specified in (1).

## Integer corners with a common partial conductor

The triangles can be enlarged by less than one vertical unit so each
corner is individually arithmetically realizable. Put

$$A_i=\epsilon3^{N_i}2^{-d},\quad Q=3^{T+1},\quad
z_i=1+(i\bmod2)3^T.$$

Choose $\rho_i$ as the largest positive odd integer at most $A_i$ with

$$\rho_i2^{l_i-1}\equiv z_i\pmod Q.$$

This is one class modulo $2Q$, prime to three. Since $N_i\geq2T$
and $T/d\to\infty$, uniformly $A_i/(2Q)\to\infty$.
Consequently $A_i/2<\rho_i\leq A_i$ for large $t$, giving

$$d\log2\leq s_i=N_i\log3-\log\rho_i+\log\epsilon
<(d+1)\log2. \tag{5}$$

Use these sizes in place of $d\log2$.
The vertical separation is now at least $2M-1$; the horizontal enlargement
is less than $1/a_9$. All height, boundary, strip-coverage, and fixed-count
properties survive. The integer left-column depth is still $d$, so (2)
is unchanged and (4) remains valid.

For individual maximality at global level $n$, take

$$\xi_i=\rho_i2^{l_i-1}\pmod {3^n}\quad(j_i=1),$$

$$\xi_i=(\rho_i+4\cdot3^{N_i})2^{l_i-1}\pmod {3^n}
\quad(j_i>1).$$

At column $j_i$ the top numerator is $\rho_i$ and is black.
The point above is white because $\rho_i$ is odd.
If $j_i>1$, the phase one column to the left is
$(4\cdot3^{N_i}+\rho_i)/3^{N_i+2}$, near $4/9$ and therefore white.
Thus each is a maximal corner of its own frequency's black set.

Because $N_i\geq T+1$, every realizing frequency must satisfy
$\xi\equiv z_i\pmod {3^{T+1}}$ at that corner.
The displayed $\xi_i$ all equal one modulo $3^T$, but their next
ternary digit alternates. No single frequency realizes even two
consecutive prescribed corners. This is the exact missing compatibility.

## Limits of the countermodel

The construction refutes only the implication from the weaker listed
inputs. It does not establish that actual common-frequency triangles can
repeat these crossings. The estimates use integer numerators at separate
corners and actual possible Pascal words, never one positive integer
Collatz orbit. Negating all separate frequencies leaves the relevant
black geometry unchanged; the model supplies no sign distinction.
Nothing here proves a mixing obstruction for either 3x+1 or 3x-1.
