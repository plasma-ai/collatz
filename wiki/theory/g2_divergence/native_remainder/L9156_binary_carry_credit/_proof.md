---
name: theory/g2_divergence/native_remainder/L9156_binary_carry_credit/_proof
title: Proof of L9156
desc: The first source switch has an explicit valuation price and forces positive carry at all later clocks; rational exit comparisons expose the missing upper payment.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-12-09T08:21:53Z
---

# Proof of L9156

Write $p=243$, $q=128$, and $\lambda=p/q$. Every binary block has five
ones, and its deposit is $c_s=172-36s$. Thus
$qz_{i+1}=pz_i+c_i$. The two initial residues are
$z_i=92+128a$ and $z_i=40+128a$, respectively. They give
$R_i=8+13a$ and $R_i=3+13a$. In particular the fixed output starts
at one positive integer $2\le R_0<r$.

## Normalized source and output

Direct substitution gives
$$
qR_{i+1}=pR_i+D_i,\qquad
D_i=2c_i-c_{i+1}\in\{100,136,172,208\}.
$$
For an actual output word of length $N$, one-count $o$, and deposit $E$,
write $m=3^o/2^N$ and $e=E/2^N$. The output update is $Y'=mY+e$.
At any selected increasing literal clocks $t_i$, starting with $t_0=0$,
the affine state $Y(t_i)=a_iR_i+b_i$ has
$$
a_i=M(t_i)/\lambda^i,\qquad J_i=b_i/M(t_i)=G(t_i)-F_i,
$$
$$
a_{i+1}=a_i m_i/\lambda,\qquad
b_{i+1}=m_i b_i+e_i-a_{i+1}D_i/q,
$$
$$
F_{i+1}-F_i=D_i/(q\lambda^{i+1}),\qquad
G(t_{i+1})-G(t_i)=e_i/M(t_{i+1}).
$$
Both $F$ and $G$ are nondecreasing. The source sum implies
$$
F_\infty-F_i\le \frac{208}{115\lambda^i}.
$$
A slightly sharper initial bound uses the correlation of the $D_i$:
$$
F_i-R_0=
\frac{c_0}{128}
+\frac{13}{128}\sum_{j<i}\frac{c_j}{128\lambda^{j+1}}
-\frac{c_i}{128\lambda^i}
<\frac{172}{128}+\frac{13}{128}\frac{172}{115}
=\frac{172}{115}.
$$
Consequently $J_i>-172/115$ at arbitrary literal clocks. This bound
retains the intercept and imposes no compactness on $a_i$.

## Positive carry after the first switch

At synchronized clocks $K_i=5i-O(0,7i)$ and
$B_i=3^{K_i}Y(7i)-R_i=\lambda^i J_i$. For the next actual
seven-letter output word,
$$
K_{i+1}=K_i+5-o_i,\qquad
128B_{i+1}=243B_i+3^{K_{i+1}}E_i-D_i.
$$
These formulas remain valid when $K_i$ is negative.

The source's two-symbol residue determines $R_i\bmod128$. At $K_i=B_i=0$
the exact transitions are:

| Source pair | $R_i\bmod128$ | Actual output word | $(K_{i+1},B_{i+1})$ |
| --- | --- | --- | --- |
| 00 | 92 | 1101110 | $(0,0)$ |
| 01 | 16 | 1111000 | $(1,1)$ |
| 10 | 116 | 1100101 | $(1,4)$ |
| 11 | 40 | 1110110 | $(0,0)$ |

These are complete residue calculations: solve the two source block
congruences modulo $128^2$, substitute in $R_i$, then iterate $S$ seven
times modulo its parity cylinder. The only resulting state with
$0<B_i<4$ is $(K_i,B_i,s_i)=(1,1,1)$. Its next source symbol gives:

| Next symbol | Actual output word | $(o,E)$ | $(K_{i+1},B_{i+1})$ |
| --- | --- | --- | --- |
| 0 | 0110011 | $(4,297)$ | $(2,22)$ |
| 1 | 0101000 | $(2,133)$ | $(4,85)$ |

For every $B_i\ge4$, positive forcing and $D_i\le208$ imply
$$
B_{i+1}\ge\lambda B_i-\frac{208}{128}>B_i,\qquad
B_{i+1}-\frac{208}{115}\ge
\lambda\left(B_i-\frac{208}{115}\right).
$$
Induction through these cases proves $B_i\ge0$ everywhere. It also proves
geometric growth after a switch, without assuming a sign for $K_i$.

If the first $m$ symbols equal $s_0$, then
$$
115z_m+c_0=\lambda^m(115r+c_0).
$$
At the first different symbol $s_m$, the quantity $115z_m+c_{s_m}$
is divisible by $128$, while $c_0-c_{s_m}=\pm36$ has valuation two.
Hence $v_2(115r+c_0)=7m+2$. An infinite constant word would instead
make $115r+c_0$ divisible by arbitrarily large powers of two, impossible
for positive $r$. Therefore $m=\lfloor v_2(115r+c_0)/7\rfloor$ is a
finite original-dependent price.

For a 10 switch put $\tau=m$, so $B_\tau=4$. For a 01 switch put
$\tau=m+1$, so $B_\tau\ge22$. The shifted carry inequality gives the
claimed lower bound on $B_i/\lambda^i$ for $i\ge m+1$. It also yields
$$
G(7\tau)-F_\infty
\ge\lambda^{-\tau}\left(B_\tau-\frac{208}{115}\right)
>\delta,\qquad
\delta=\frac{252}{115}\lambda^{-m-1}.
$$
Since $G(t)$ is nondecreasing and $F_i\le F_\infty$, this proves
$G(t)-F_i>\delta$ for every $t\ge7(m+1)$ and every source index $i$.
Thus later output windows need not be synchronized with source blocks.

## Cancellation and the rational exit comparison

The four residues above have valuations $2,4,2,3$. Thus every virtual
remainder has depth at most four. This does not bound the literal output:
when $v_2(Y(7i))>4$, the two terms $R_i,B_i$ have equal valuation and
cancel to higher order, since $3^{K_i}$ is a two-adic unit.

For arbitrary $t=7i+h$, define the $K,B,a$ of the statement. Then
$$
z_i-a=\frac{128(R_i+B)}{13}
     =\frac{2^{7+h}3^K Y(t)}{13},
\qquad v_2(z_i-a)=7+h+v_2(Y(t)).
$$
Two rational two-adic integers congruent modulo $2^n$ have identical
first $n$ native parity bits. This follows by induction: each identical
branch divides their difference by two and multiplies it by an odd unit.
Conversely a fixed $n$-letter word has one input residue modulo $2^n$,
because its affine numerator has an odd coefficient of the input. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

The source's native word is binary forever. If $a$ has only $L$ legal
initial bits, the common prefix cannot extend beyond $L$. This proves
the stated depth bound. No assertion that every such exit is finite is
part of the theorem.

## Scope, controls, and remaining payment

The floor $\delta(r)$ and its waiting time use the same original integer;
no independent prefix realizers are selected. The proof uses positive
forcing $E_i\ge0$, which the signed-three control lacks. The smaller
remainder uses $2\cdot128-243=13>0$; the corresponding five-multiplier
difference is $256-3125<0$.

The theorem does not pay an upper bound for $J$, $K$, the rational exit,
or a common sequence of future depth windows. In fact $B_i$ is forced
to be unbounded under the infinite positive binary hypothesis. This
$B_i$ is different from the direct terminal carry of L9148; no statement
or examination of that conditional consumer is changed.

The finite checks replay both switches and the three sharp cancellation
witnesses retained in
[[research/g2_native_remainder/transported_defects/defects|the defect account]].
They verify a finite prefix only where the retained source guard reaches
the comparison in question.
