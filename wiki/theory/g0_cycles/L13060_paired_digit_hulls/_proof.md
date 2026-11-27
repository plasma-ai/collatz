---
name: theory/g0_cycles/L13060_paired_digit_hulls/_proof
desc: "Unit-power density fills both digit-shift hulls; sparse rooted prefixes then exclude every finite digit graph."
tags: []
sources: []
created: 2026-10-30T08:58:42Z
updated: 2026-10-30T08:58:42Z
---

# theory/g0_cycles/L13060_paired_digit_hulls/_proof

This is the author-recorded proof of [L13060](_index.md).

## The binary hull

All three defining maps of $C_2$ are strict contractions on
$\mathbb Z_2$, with factors $2^{-4},2^{-5},2^{-6}$. Their
iterates define the compact attractor. The middle map fixes $1/5$,
so $C_2$ contains

$$x_n=\frac{16^n}{5\,9^n}\quad(n\ge0).$$

Its first $4n$ binary digits vanish. Consequently
$\sigma_2^{4n}(x_n)=1/(5\,9^n)$.

For $j\ge0$, elementary repeated squaring gives

$$v_2(9^{2^j}-1)=j+3.$$

The initial valuation is three; at each squaring the new factor
$9^{2^j}+1$ has valuation one. It follows that the order of 9
modulo $2^k$ is $2^{k-3}$ for $k\ge3$. Its powers exhaust
the units congruent to one modulo eight. Thus $1/(5\,9^n)$
is dense in $5+8\mathbb Z_2$.

The closed hull $H_2=\overline{\bigcup_{n\ge0}\sigma_2^n C_2}$
is stable under the continuous digit-deletion map. It contains
$5+8\mathbb Z_2$, and deleting three more digits maps that entire
coset onto $\mathbb Z_2$. Hence $H_2=\mathbb Z_2$.

## The ternary hull

The maps defining $C_3$ contract by $3^{-2},3^{-3},3^{-4}$.
Again the middle map fixes $1/5$, and now $C_3$ contains

$$x_n=\frac{9^n}{5\,16^n},\qquad
\sigma_3^{2n}(x_n)=\frac1{5\,16^n}.$$

Repeated cubing gives $v_3(16^{3^j}-1)=j+1$: the initial
valuation is one, and if $a=1\pmod3$, then
$a^2+a+1=3\pmod9$. Therefore 16 has order $3^{k-1}$
modulo $3^k$. The inverse powers divided by five exhaust the
units congruent to two modulo three. Their closure is
$2+3\mathbb Z_3$, whose image under one digit deletion is
$\mathbb Z_3$. This proves $H_3=\mathbb Z_3$.

## Sparse rooted prefixes and the graph obstruction

For $C_2$, stop a composition the first time its mass reaches $k$.
Every such cylinder fixes its first $k$ digits, and its mass is
between $k$ and $k+5$. With $\beta=5/4$,

$$\beta^{-4}+\beta^{-5}+\beta^{-6}=15616/15625<1.$$

The sum of these weights over the prefix-free stopping tree is at
most one. Each leaf has weight at least $\beta^{-(k+5)}$, so
$N_2(k)\le\beta^{k+5}$. The same argument with masses $2,3,4$
for $C_3$ and $\gamma=3/2$ gives

$$\gamma^{-2}+\gamma^{-3}+\gamma^{-4}=76/81<1,
\qquad N_3(k)\le\gamma^{k+3}.\tag{1}$$

Suppose a finite graph with $s$ reachable vertices and single-digit
edge labels represented $C_p$ from one designated vertex. Choose
for each vertex a shortest access word $a_v$, of length at most
$s-1$. Since $H_p$ is full, every length-$k$ digit word occurs as
a factor of a label sequence from the root. Such a factor starts at
some vertex $v$ and has an infinite continuation there. Prepending
$a_v$ makes it a rooted prefix of $C_p$. Consequently

$$p^k\le\sum_v N_p(k+|a_v|)
\le s\,b^{k+s+c},$$

where $(b,c)=(5/4,5)$ for $p=2$ and $(3/2,3)$ for $p=3$.
This is impossible as $k$ tends to infinity because $b<p$.
The proof does not require deterministic edge labels.

## What ordinary height retains

The hull construction uses rational p-adic seeds and unbounded digit
deletion. Its binary finite cylinder $0^n1^2$ has mass $4n+10$
and residue

$$r_n=2^{4n}(5\,9^n)^{-1}\pmod{2^{4n+10}}.$$

Its least positive ordinary representative has valuation exactly
$4n$, hence is at least $2^{4n}$. Likewise an ordinary state
with $n$ label-zero predecessors is divisible by $9^n$, so a
positive such state is at least $3^{2n}$. Filling the digit hull
does not supply bounded-height ordinary states with arbitrary long
paired windows.

This distinction preserves the base control: $z=0$ has an infinite
label-zero path. The seed $z=1/5$ is a rational fixed point of label
one, not an ordinary orbit. The proof concerns these particular paired
maps; it asserts no cycle exclusion for $3x-1$ or $5x+1$.

## Relation to integer transversality

[[../library/glasscock_moreira_richter_2024_additive_geometric_transversality_fractal_sets/_index|Glasscock--Moreira--Richter's published integer theorem concerns sets invariant under deletion of both endpoint digits]].
The local reading record identifies Definition 1.5 and Theorem B;
no theorem or proof from that paper is a premise here. The present
result blocks a specific attempt to reach such an invariant class by
taking the digit-shift hulls of the paired p-adic attractors: those
hulls are full. It does not settle transversality for the original
sets or for ordinary first-return intervals.
