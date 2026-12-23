---
name: theory/g0_cycles/L2536_height_guarded_placement_count/_refutation
desc: "Two primitive rational sources of period 58 have no zero residue in the full height bounds. Both admit the same lower-rank binary placement."
tags: []
sources: []
created: 2026-12-22T21:03:15Z
updated: 2026-12-22T21:03:15Z
---

# theory/g0_cycles/L2536_height_guarded_placement_count/_refutation

[[theory/g0_cycles/L2536_height_guarded_placement_count/_index|Claim]]

***

Either of the following run lists refutes the statement. In both cases
the modular sum misses zero even if the cyclic inequalities
$r_i+d_i-d_{i-1}\ge0$ are dropped.

$$
\begin{aligned}
r^{(1)}&=(1,1,3,3,2,3,4,1,2,4),\\
r^{(2)}&=(1,2,2,3,1,3,3,4,1,4).
\end{aligned}
$$

## The sources

Concatenate $V_r=(1,1)(2,1)^{r-1}(3)$ for the source $u$ and
$P^rE=(1,2)^r(2)$ for the aligned word $w$. Each list gives $N=10$,
$R=24$, length $K=58$, gap sum $A=92$ and $D=2^{92}-3^{58}>0$.
Any repetition multiplicity divides $\gcd(K,A)=2$. The gap 3 marks
exactly the block ends in $u$, so a square would repeat the first five
runs in the last five. In both lists $r_1\ne r_6$. Thus $u$ is primitive.

For a word $z$ with these totals write $p_j(z)$ for the numerator
$\rho$ of the rotation beginning at gap $j$, indexed from zero.
For gaps $a_0,\ldots,a_{K-1}$ in that order,

$$
p_j(z)=\sum_{i=0}^{K-1}3^{K-1-i}2^{\sum_{b<i}a_b},\qquad
3p_j(z)+D=2^{z_j}p_{j+1}(z).
$$

In $3p_j(z)+D$ the first term $3^K$ is replaced by $2^A$, the last
term on the right. Indices are cyclic. All numerators and $D$ are odd,
so the positive phases $p_j(z)/D$ have exactly the indicated halving
counts.
In both cases $G=\gcd(D,p_0(u))=275863=7\cdot39409$.
The residues of $p_0(w)$ modulo $G$ are $118227$ and $236454$,
respectively. Thus both sources meet the singularity hypothesis.
Their reduced denominator $D/G$ exceeds one.

## Exhausting the height bounds

With $T_i=\sum_{b=1}^i r_b$, reset $E_i$ is gap $j_i=2T_i+i-1$
of $w$. Its input phase gives $H_i=DY_i=p_{j_i}(w)+5D$.
Put $H=\max_i H_i$. The guard holds precisely for $0\le d_i\le m_i$,
where $m_i$ is the largest integer $d$ with

$$
6H_i9^d<7H8^d.
$$

Checking this strict inequality at $m_i$ and its failure at $m_i+1$
suffices since $9/8>1$. The resulting caps in reset order are

$$
\begin{aligned}
m^{(1)}&=(2,4,3,3,3,2,1,2,3,1),\\
m^{(2)}&=(2,3,3,2,4,3,3,1,2,1).
\end{aligned}
$$

There are $138240$ vectors in each Cartesian product. Since $9$ is a
unit modulo $G$ and all caps are at most four, multiply the sum by
$9^4$. For each reset form the row

$$
\bigl(B_i8^d9^{4-d}\bmod G\bigr)_{d=0}^{m_i},\qquad
B_i=2^{\sum_{b<j_i}w_b}3^{K-j_i-1}.
$$

The exponents are $3T_i+2(i-1)$ and $2(R-T_i)+N-i$, as in the claim.
The [[theory/g0_cycles/L2536_height_guarded_placement_count/evidence/_index|integer replay]]
sums one entry per row in lexicographic order of the displacement
vector. Reduce each sum to $[0,G)$, retain the multiples of $39409$
and divide them by $39409$. The complete lists are

$$
(1,4,2,3,3),\qquad (2,2,4,1,4).
$$

Neither contains zero. Hence neither box meets the full congruence.

## A placement outside the guard

The [[theory/g0_cycles/L2532_full_conductor_binary_placement/_index|unrestricted placement question]]
allows $t=(0,6,1,4,4,1,1,2,3,2)$, of sum 24. In the displayed order,
$d_2=d_1+6-r_2$ would exceed the second cap in each box.
Yet $v=P^{t_1}E\cdots P^{t_N}E$ has the same totals and satisfies
$\gcd(D,p_0(v))=G$. Computing all rotations gives 58 distinct phases
for $v$ and for each source, with

$$
\max_j p_j(v)<717D<746D<\max_j p_j(u).
$$

Thus $v$ preserves the conductor and strictly lowers the maximum at
equal primitive odd period for both sources. The counterexamples
leave L2532 and the ordinary-source case $G=D$ open.
