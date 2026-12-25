---
name: theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_proof
desc: |
  A common ratio C/R gives a prefix identity. A nonzero source
  term caps the total clock by its 2-adic valuation. A zero source
  term makes every edge a self-loop; the effective measure of
  log2 3 gives K<3171 there, and an exact enumeration of the
  remaining clocks leaves 33 exponent pairs.
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T11:12:54Z
---

# theory/g1_tower/pointwise_slack/L15004_commuting_tails_without_subspace_premise/_proof

***

This proves the [statement](_index.md). It uses one cited claim and
one exact finite computation, described in Section 6. The claim is
the effective irrationality measure of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]:
for all integers $p$ and $q\ge1$,
$$
\Bigl|\log_2 3-\frac pq\Bigr|>\frac1{360\,q^{14.3}} .
$$
Write $a=\log_2 3$. All logarithms are to base two unless written
$\ln$.

## 1. Commuting edges and the common ratio

Edge $i$ is the affine map
$f_i(x)=(3^{D_i}x+C_i)/2^{K_i}$, so $m_{i+1}=f_i(m_i)$.
Put $R_i=3^{D_i}-2^{K_i}$. It is odd, and $R_i\equiv-2^{K_i}\not\equiv0$
modulo three, so $R_i$ is a nonzero integer prime to six.
For two affine maps $f(x)=\alpha x+\beta$, $g(x)=\gamma x+\delta$,
$$
f\circ g-g\circ f=\alpha\delta+\beta-\gamma\beta-\delta
=\beta(1-\gamma)-\delta(1-\alpha).
$$
For $f_i,f_j$ this equals
$\bigl(C_jR_i-C_iR_j\bigr)/2^{K_i+K_j}$. So $f_i$ and $f_j$
commute exactly when the vectors $(R_i,C_i)$ and $(R_j,C_j)$ are
proportional. Since every $R_i\neq0$, the maps of a set of edges
commute pairwise exactly when $C_i/R_i$ is constant on it.

A *commuting stretch* is a finite or infinite set of one or more
consecutive edges $i\ge t$ with $C_i/R_i=P/Q$ on all of them, where
$\gcd(P,Q)=1$ and $Q>0$. Then $P\neq0$, since $C_i>0$. From
$C_iQ=PR_i$ and $\gcd(P,Q)=1$ it follows that $Q\mid R_i$ and
$P\mid C_i$.
Both $R_i$ and $C_i$ are odd, so $P$ and $Q$ are odd.

## 2. The prefix identity

Multiply an edge of the stretch by $Q$ and use $C_iQ=PR_i$:
$$
2^{K_i}Qm_{i+1}=3^{D_i}Qm_i+P\bigl(3^{D_i}-2^{K_i}\bigr),
\qquad
2^{K_i}\bigl(Qm_{i+1}+P\bigr)=3^{D_i}\bigl(Qm_i+P\bigr).
$$
Put $b=m_t$ and $U=Qb+P$. For a prefix of $j\ge0$ edges let
$B=\sum_{t\le i<t+j}K_i$, $E=\sum_{t\le i<t+j}D_i$ and
$m=m_{t+j}$. Induction on $j$ gives
$$
2^B(Qm+P)=3^EU. \tag{1}
$$

## 3. Nonzero source term

Let $U\neq0$. By (1), $Qm+P\neq0$ for every bank $m$ of the stretch. Each
bank is odd, and $Q,P$ are odd, so $Qm+P$ is even and nonzero.
Taking 2-adic valuations of (1),
$$
v_2(U)=B+v_2(Qm+P)\ge B+1 ,
$$
so every prefix has $B\le v_2(U)-1$. Every $K_i\ge2$, so a
prefix of $j$ edges has $B\ge2j$. Hence the stretch has at most
$(v_2(U)-1)/2$ edges, and it is not infinite.
This branch uses no hypothesis on the size of the clocks.

## 4. Zero source term

Let $U=0$. By (1), $Qm+P=0$ for every bank of the stretch, so every
bank equals $-P/Q=b$. Each edge is a self-loop
$2^Kb=3^Db+C$, so
$$
C=(2^K-3^D)\,b>0,\qquad 2^K>3^D .
$$
Put $\Lambda=1-3^D/2^K$ and $x=K-aD>0$, so $\Lambda=1-2^{-x}$.
The floor $\log C\le .951K$ gives
$$
\Lambda=\frac{C}{2^Kb}\le\frac{2^{-.049K}}{b}. \tag{2}
$$
Apply L328 with $p=K$ and $q=D\ge2$. Since $K/D>a$,
$K/D-a>1/(360D^{14.3})$, that is, $x>1/(360D^{13.3})$.
The function $1-2^{-x}$ is concave, vanishes at $0$ and equals
$1/2$ at $1$, so $\Lambda\ge x/2$ for $0<x\le1$. For $x>1$,
$\Lambda>1/2$. In both cases
$$
\Lambda>\frac1{720\,D^{13.3}} , \tag{3}
$$
since $1/2>1/720\ge1/(720D^{13.3})$. Comparing (2) and (3),
$$
.049K+\log b<\log720+13.3\log D. \tag{4}
$$
From $3^D<2^K$ follows $D<K/a$, and $b\ge1$. Thus every edge
of the stretch satisfies $\Phi(K)<0$, where
$$
\Phi(K)=49K-13300\log(K/a)-1000\log720 .
$$

## 5. The cutoff 3171

This section shows $\Phi(K)\ge0$ for every integer $K\ge3171$.

At $K=3171$, the rational $1054/665$ is less than $a$, because
$2^{1054}<3^{665}$. It therefore suffices that
$$
2^{49\cdot3171}\,1054^{13300}\ \ge\ 720^{1000}\,3171^{13300}\,665^{13300},
$$
an inequality between integers that the
[evidence](evidence/_index.md) checks exactly.

For the step, $\ln(1+y)\le y$ gives
$$
\Phi(K+1)-\Phi(K)=49-13300\log\Bigl(1+\frac1K\Bigr)
\ge49-\frac{13300}{K\ln2}>0
$$
for $K\ge3171$, because $\ln2>1/2+1/8=5/8$ (two terms of
$\ln2=\sum_{k\ge1}1/(k2^k)$) and $13300\cdot8/(5\cdot3171)<7<49$.
Induction gives $\Phi(K)\ge0$ for all $K\ge3171$.

Hence every edge of a stretch with $U=0$ has $K\le3170$. No smaller
cutoff follows from $\Phi(K)<0$ alone. The function $\Phi$ is convex
in $K>0$, since $-\log K$ is. At $K=2$ it is negative, because
$\log(2/a)>0$ and $98<9000<1000\log720$. At $K=3170$ it is negative
by the integer comparison with $a<485/306$ (from $3^{306}<2^{485}$)
that the evidence also checks. So $\Phi<0$ on all of
$2\le K\le3170$.

## 6. The self-loops with $K\le3170$

By (2) and $b\ge1$, every edge of a stretch with $U=0$ has
$$
3^D<2^K,\qquad (2^K-3^D)^{1000}\le2^{951K}. \tag{5}
$$
For each $K$ with $2\le K\le3170$ the evidence finds every $D\ge2$
that satisfies (5), by integer comparisons. It starts at the largest
$D$ with $3^D<2^K$ and lowers $D$ until (5) fails. This misses
nothing: $2^K-3^D$ grows as $D$ falls, so (5) then fails at every
smaller $D$. The result is exactly these 33 pairs $(D,K)$:

| $K$ | pairs $(D,K)$ |
| --- | --- |
| 4 to 9 | (2,4), (2,5), (3,5), (3,6), (4,7), (4,8), (5,8), (5,9) |
| 10 to 18 | (6,10), (6,11), (7,12), (8,13), (8,14), (9,15), (10,16), (10,17), (11,18) |
| 20 to 29 | (12,20), (13,21), (14,23), (15,24), (16,26), (17,27), (18,29) |
| 32 to 54 | (20,32), (22,35), (25,40), (27,43), (29,46), (34,54) |
| 62 to 73 | (39,62), (41,65), (46,73) |

So $K\le73$ on every such edge.

The bank also satisfies $(2^K-3^D)^{1000}b^{1000}\le2^{951K}$. For
each of the 33 pairs the evidence computes the largest integer $b$
allowed. It is at least five only in the following cases.

| $(D,K)$ | (3,5) | (5,8) | (10,16) | (17,27) | (29,46) | (41,65) |
| --- | --- | --- | --- | --- | --- | --- |
| largest $b$ | 5 | 15 | 5 | 10 | 8 | 9 |

Since $b$ is prime to six, it is $1$, $5$, $7$, $11$ or $13$. All six
pairs occur at bank five, the pairs $(5,8)$, $(17,27)$, $(29,46)$ and
$(41,65)$ at bank seven, and only $(5,8)$ at banks eleven and thirteen.
Conversely, take $b$ and a pair that satisfies this inequality. The
toll $(2^K-3^D)b$ is positive and prime to six, so the pair gives a
floor self-loop at $b$. Each infinite sequence of such loops at one
bank is a commuting path, because $C_i/R_i=-b$ throughout.

**Exponent $D=1$.** The bound (4) and Section 5 hold for $D=1$ too,
with $q=1$ in L328. Condition (5) at $D=1$ reads
$1-3/2^K\le2^{-.049K}$. The left side increases with $K$ and the right
side decreases. The inequality holds at $K=2,3,4$ and fails at $K=5$,
where the left side is $29/32$. So allowing $D=1$ adds only $(1,2)$,
$(1,3)$ and $(1,4)$, which makes 36 pairs.

## 7. Conclusion

Sections 2, 3, 4 and 6 prove the clauses on commuting stretches.
Suppose $K_i\ge74$ for infinitely many $i$, and suppose some tail
$i\ge t$ has constant ratio $C_i/R_i$. It is an infinite commuting
stretch. If $U\neq0$, Section 3 makes it finite. If $U=0$, it contains
an edge with $K_i\ge74$, against Section 6. So no tail commutes. When
$K_i$ tends to infinity, $K_i\ge74$ for all large $i$.

The least integer threshold is $74$. The pair $(46,73)$ satisfies
(5). With $73$ as the threshold, the path with every bank one
and every edge $2^{73}=3^{46}+C$, $C=2^{73}-3^{46}$, satisfies
the hypotheses and all its edge maps are equal.

**Comparison.** The bound (4) with $720/\ln2$ in place of $720$ is
the one-edge case $r=1$ of
[[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803]],
whose return-price inequality for a cycle through one bank gives the
cutoff $K<3183$. The chord bound for $1-2^{-x}$ used above replaces
the factor $\ln2/2$ there by $1/2$. The
[[theory/g1_tower/L3802_fixed_length_floor_cycle_bound/_proof|proof page of L3802]]
reports the same enumeration, with $D=1$ allowed, for $K\le4096$ at
banks one, five and seven; its counts 36, 6 and 4 agree with the
lists above. Nothing here uses L3802 or L3803.
