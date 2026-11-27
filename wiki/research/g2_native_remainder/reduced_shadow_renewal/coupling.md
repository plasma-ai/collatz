---
name: research/g2_native_remainder/reduced_shadow_renewal/coupling
title: The same-pair upper payment and every restart price
desc: A reduced exit congruence, positive forcing, a permanent finite restart failure and a half-floor repair leave a precise common-allowance gap.
tags: []
sources: []
created: 2026-10-28T23:20:00Z
updated: 2026-10-28T23:20:00Z
---

# The same-pair upper payment and every restart price

Keep the one original source $r$, one designated output
$R=(13r-c_0)/128$, and their literal orbits $z(t),Y(t)$. Count even
branches by $O_z,O_Y$, and put $k(t)=O_z(0,t)-O_Y(0,t)$.
At source block $i$, write $K_i=k(7i)$,
$R_i=(13z(7i)-c_i)/128$, $B_i=3^{K_i}Y(7i)-R_i$.
No sign of $K_i$ or integrality of $B_i$ is assumed.

## What the exit identity pays

The full reduction and literal update in
[[theory/g2_divergence/native_remainder/L9162_reduced_shadow_transport/_index|L9162]]
give
$$
a(t)=z(t)-\frac{128}{13}3^{k(t)}Y(t),\qquad
v_2(z(t)-a(t))=7+v_2(Y(t)).
$$
When the actual output is odd, the next depth is exactly
$v_2(Y(t)+1)-1$. This is the unknown cancellation event itself.
Reducing the numerator and odd denominator does not change it.
The binary exit is the agreement length plus a possible continuation
after a choice at source phase 2; that continuation is not bounded here.

The lower payment from
[[theory/g2_divergence/native_remainder/L9156_binary_carry_credit/_index|L9156]]
uses the first switch
$$
m=\left\lfloor\frac{v_2(115r+c_0)}7\right\rfloor,\qquad
\delta=\frac{252}{115}\left(\frac{243}{128}\right)^{-m-1}.
$$
With $M(t)=3^{O_Y(0,t)}/2^t$, $G(t)=Y(t)/M(t)$,
$\lambda=243/128$ and $F_i=R_i/\lambda^i$, it proves
$G(t)-F_i>\delta$ for every $t\ge7(m+1)$ and all $i\ge0$.
The proof uses the full infinite source deposit bound
$2c_i-c_{i+1}\le208$. An arbitrary continuation of a finite guard does
not inherit this all-future premise. The positive separation makes the
synchronized shadow eventually negative, but supplies no upper bound
on its height, count or exit.

There is also an exact initial perturbation identity. If the first source
change is at index $m$, let $w_i=115z_i+c_i$. Then
$w_{i+1}=\lambda w_i+c_{i+1}-c_i$, and every binary source state has
$v_2(w_i)\ge7$. The first nonzero deposit difference is $\pm36$,
of valuation two, so $v_2(w_0)=7m+2$. Consequently
$$
v_2(r-R_0)=v_2\left(\frac{115r+c_0}{128}\right)=7m-5.
$$
The source and the initial remainder agree for exactly that many native
letters and first disagree at choice phase 2. Their infinite arithmetic
correlation persists afterward; this finite disagreement does not make
their continuations independent.

The direct forcing identities are
$$
G(t)=R\prod_{\substack{j<t\\Y(j)\text{ odd}}}
          \left(1+\frac1{Y(j)}\right),\qquad
G(t)-R=\sum_{\substack{j<t\\Y(j)\text{ odd}}}
          \frac{2^j}{3^{O_Y(0,j)}}.
$$
The summand uses the clock **before** the odd step. Before repetition,
[[theory/g2_divergence/native_remainder/L9157_ordinary_forcing_budget/_index|ordinary spacing]]
gives $G(t)\le R\sqrt{q(t)+1}$, where $q(t)$ counts odd states.
This grows with time and expires when odd states repeat. Since all odd
states are at least three, convergence of $G(t)$ is equivalent to
convergence of their reciprocal sum, counted with multiplicity. That
condition is not supplied by the lower carry floor.

## The complete joint debit

Define, without logarithmic normalization,
$$
\chi(t)=\frac57t-O_Y(0,t),\quad
F_a(k)=\chi(a+7k)-\chi(a),\quad
H_a(N)=\frac{Y(a+N)^3}{4^N},\quad
M_a(N)=\frac{3^{O_Y(a,a+N)}}{2^N}.
$$
For a split $0<h<N$ the exact restart prices are
$$
H_{a+h}(N-h)=4^hH_a(N),\qquad
M_{a+h}(N-h)=\frac{M_a(N)}{M_a(h)},\qquad
F_{a+h}(k)=\chi(a+h+7k)-\chi(a+h).
$$
The original endpoint's height credit is reduced by the factor $4^h$,
the spent product is divided out, and the count baseline changes.
These identities are checked on 7,035 splits of each of the five retained
ordinary outputs, including repeated states where the algebra still holds.

Let $C_z(t)=O_z(0,t)-5t/7$. Then $\chi(t)=k(t)-C_z(t)$.
On a binary source, at $t=7i+h$, $C_z(t)=P_h(s_i)-5h/7$, where
$P_h$ counts source ones in its first $h$ letters. The two partial counts
differ only at $h=3$. In particular
$$
F_{7i}(k)=K_{i+k}-K_i.
$$
Even if $K_i\ge0$ were proved, the restart lower allowance would only
be $-K_i$, not a common $-b$.

The actual ordinary witness in
[[theory/g2_divergence/native_remainder/L9165_actual_restart_obstruction/_index|L9165]]
has nonnegative tested block $K$, yet a nine-unit drawdown. At its anchor
378, every positive length fails for each of $(b,c)=(2,2),(8,8),(8,43)$.
The first odd endpoint, 19 steps later, instead costs $c=114$ at $b=8$.
This records both the shortcut's failure and the precise local repair;
it does not refute arbitrary original-dependent allowances.

The unchanged
[[research/g2_native_remainder/transported_defects/evidence/_index|complete return graphs]]
have 17, 291 and 1612 passing edges; their last-anchor best admissible
product ratios are $4$, $262144/177147$ and $4$. Count-only,
height-only and gain-only failures on output 58100 are distinct.
A comparison that selects only endpoints after count and height have
passed cannot establish that all failure is on the gain side.

## The output's own half-floor

Suppose an output anchor has value $V$, no repeated state before the
tested endpoint, and every tested value is at least $L=\lceil V/2\rceil$.
Then $9L^2\ge2V^2$. The L9157 spacing argument supplies the uniform
one-sided allowance
$$
O_Y(a,a+7k)\ge\frac{11}3k-1.
$$
This is the upper side $F_a(k)\le4k/3+1$, not the lower count side.
The exact first tests check all eligible seven-step prefixes in the
outputs $14,224,47120,58100,4333054444307495012356700$, respectively
$0,28,11,86,439$ prefixes. They do not borrow the least-H2 source's floor.
The full future floor of each finite fixture is two.

If the fixed output is nonrepeating, it diverges: any bounded set contains
only finitely many distinct ordinary integers. It then has cofinally many
odd states, since an infinite all-even tail would require an integer
divisible by every power of two. After any sufficiently late odd state,
take a minimum $m$ of the following tail. Its immediate predecessor is
odd: if that predecessor lies inside the tail and is even, it equals
$2m/3<m$, contradicting minimality; at the first candidate it was the
chosen odd state. Hence the predecessor is $V=2m-1$ and its entire
following tail has floor $m=\lceil V/2\rceil$.

These odd anchors are cofinal and each pays the same upper count side.
Two inputs remain unpaid: nonrepetition of the actual smaller output,
and bounded lower-count drawdowns before suitably chosen gain endpoints.
Ordinary record products give late odd gain endpoints on an already
divergent orbit, but do not put them in this cofinal anchor set. Moving
to a later future minimum inserts a gap between windows and invokes
every reset price again. This conditional repair therefore leaves the
endpoint synchronization open.

## Original direct clocks and delayed mergers

For the direct output $r/2$, source time $t$ pairs with output time $t-1$:

| $r$ | Source clock | $z$ | Output state | $K$ | $B=3^KY-z$ |
| --- | --- | --- | --- | --- | --- |
| $28$ | $5$ | $72$ | $9$ | $2$ | $9$ |
| $28$ | $6$ | $108$ | $5$ | $3$ | $27$ |
| $448$ | $22$ | $1535$ | $4617$ | $-1$ | $4$ |
| $448$ | $39$ | $693$ | $81$ | $2$ | $36$ |
| $448$ | $40$ | $347$ | $41$ | $2$ | $22$ |

The complete smaller bank for 448 contains no endpoint 1535. The smaller
output 308 does reach 693 at source time 39, before descent to 347 at
time 40. For 28 the first smaller-bank merger and first descent are at
time 59. These are finite controls, not hypothetical H2 sources.
For an inverse word reaching source endpoint $x$, its whole original
price includes
$$
\frac xr\,2^\ell\left(\frac23\right)^k
\left(1-\frac{1-2^{-\ell}}x\right)<1.
$$
The
[[theory/g2_divergence/native_remainder/L9160_bounded_run_ancestor_price/_index|fixed-run ceilings]]
neither provide the event nor bound alternations. The one-run extension
already fails at $r=30$; a larger finite bank is not a renewal theorem.

## Failure scope and the remaining input

Finite-cylinder locality does not make the source and output independent.
A length-$7n$ output prefix in the least-lift model is determined by
$n+1$ source symbols, with at most $2^{n+1}$ possible words, against
$2^{7n}$ for Haar parity data. Such a model is not Haar-random; changing
originals between tests proves no fixed-original or almost-everywhere
theorem. Likewise, a worst-case height estimate allowing long rational
exits does not rule out a stronger bound on the actual coupled family.

Depth control alone does not give gain: the ordinary cycle $\{2,3\}$
has depth at most one. Formal product growth alone does not control
depth, and the retained independent bad word leaves the coupled binary
source in block two. Neither control disproves a joint arithmetic estimate.

The unresolved input is a source-dependent bound, on this one pair,
placing an odd-ended gain-two event after height payment and before the
first count-cone failure at each chosen restart, with the same $b,c$.
No exhibited infinite ordinary binary source falsifies it. The reduced
congruence, lower floor, local repair price and conditional half-floor
argument do not prove it. A future construction must add information
from the entire ordinary source and its actual output correlation.
