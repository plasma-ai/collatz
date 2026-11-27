---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/grouped_unit_ancestry
title: Complete depth cost of grouping unit ancestry
desc: Every grouped positive carry pays its internal depths; bounded-dimensional compression loses the unit-face saving unless a bounded set of boundary depths holds linear mass.
created: 2026-10-29T10:45:00Z
updated: 2026-10-29T10:45:00Z
---

# Complete depth cost of grouping unit ancestry

The complete-reset argument toward
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]
needs an upper bound for cumulative normalized loss on one positive
integer orbit. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/tail_duals_and_window_lifts|fixed-window S-unit test]]
retains a moving source height and a constant depending on dimension.
Grouping the positive tolls reduces dimension, but the carry becomes
an additional arithmetic cost. This page proves that cost exactly on
the unit face and keeps the normalization debt on general words.
The deductions are author-recorded; no target proof or independent
verification is asserted.

## Consecutive groups

Take $k$ complete unit resets on one unchanged source:

$$
 2^{d_{i+1}+1}m_{i+1}=3^{d_i}m_i+1
 \quad(0\leq i<k),\qquad
 B=\sum_{i=1}^k d_i+k.                            \tag{1}
$$

All depths are positive integers. After removing the common binary
and ternary phases from the toll terms indexed by $l,\ldots,r$,
their complete carry is

$$
 S_{[l,r]}=\sum_{i=l}^r
 2^{\sum_{u=l}^{i-1}(d_{u+1}+1)}
 3^{\sum_{u=i+1}^r d_u}.                         \tag{2}
$$

The first term is uniquely odd, and the last uniquely a ternary unit.
Thus $\gcd(S_{[l,r]},6)=1$: these groups have no ternary normalization
debt. Keeping the positive first term gives

$$
 S_{[l,r]}\geq3^{\sum_{i=l+1}^r d_i}.             \tag{3}
$$

Partition the $k$ toll indices into $r$ consecutive groups. Let
$E$ contain the right endpoint depth $d_{b+1}$ of each group
ending at toll $b$, including $d_k$. Multiplication of (3) yields

$$
 \prod_{\text{groups}}S_{\text{group}}
 \geq3^{B-k-\sum_{d\in E}d}.                      \tag{4}
$$

For $\alpha=\log_2 3$, the binary clock less the complete carry
cost is therefore at most

$$
 B-\sum_{\text{groups}}\log_2 S_{\text{group}}
 \leq (1-\alpha)B+\alpha k+\alpha\sum_{d\in E}d.   \tag{5}
$$

If $d_i\to\infty$, then $k=o(B)$. If additionally
$\max_{i\leq k}d_i=o(B)$, each fixed-$r$ grouping has right side
$-(\alpha-1)B+o(B)$. The original-source and endpoint costs only
reduce the corresponding loss further. This rules out this bounded
dimension compression on diffuse unit depth mass; it does not rule
out every arithmetic method or every H1 depth distribution.

A positive loss of at least $\eta B$ requires

$$
 \sum_{d\in E}d\geq
 \frac{\alpha-1+\eta}{\alpha}B-k.                 \tag{6}
$$

For equal depths tending to infinity, a positive leading loss needs
$r/k>1-1/\alpha$, approximately $0.369$.
The cost cannot be treated as a sublinear error just because every
original toll was one.

## Interlaced groups retain the same obstruction

Consecutiveness is not needed for a uniform bound. Write the original
toll terms as $2^{\beta_i}3^{\sigma_i}$, where
$\beta_i=\sum_{u=0}^{i-1}(d_{u+1}+1)$ increases strictly and
$\sigma_i=\sum_{u=i+1}^{k-1}d_u$ decreases strictly.
For any nonempty group $J$, with least index $a$ and greatest
index $b$, remove the common phase $2^{\beta_a}3^{\sigma_b}$.
The residual carry is prime to six, and its first term is
$3^{\sigma_a-\sigma_b}=3^{\sum_{i=a+1}^b d_i}$.

Every member of $J$ other than its first contributes its depth to
this span. Across an arbitrary partition into $r$ groups, the
excluded first indices are zero and $r-1$ further indices.
Thus the total span mass is at least
$\sum_{i=1}^{k-1}d_i$ less those $r-1$ first-member depths.
Adding $d_k$ to the excluded list shows

$$
 \prod_J S_J\geq3^{B-k-L_r},                     \tag{7}
$$

where $L_r$ is the sum of the $r$ largest depths among
$d_1,\ldots,d_k$. Overlapping spans only strengthen this lower
bound. Consequently the fixed-dimension conclusion holds for arbitrary
partitions, without asserting that consecutive groups are optimal.

## Normalization debt on general raw ancestry

For the complete raw resets of
[[theory/g1_tower/L10441_complete_block_ancestry/_index|L10441]], write
$2^{K_i}m_{i+1}=3^{D_i}m_i+A_i$, with positive tolls and all
internal shallow words retained. The complete carry of a block has
first term $A_l3^{\sum_{i=l+1}^rD_i}$. If
$e_{[l,r]}=v_3(S_{[l,r]})$ and
$C_{[l,r]}=S_{[l,r]}/3^{e_{[l,r]}}$, then

$$
 \log_2 C_{[l,r]}
 \geq\alpha\sum_{i=l+1}^rD_i+\log_2 A_l
            -\alpha e_{[l,r]}.                  \tag{8}
$$

This retains every removed ternary factor. Summing (8) repairs an
estimate that omitted normalization debt. On the unit face that debt
is identically zero, so controlling it alone cannot restore the loss
spent in (5). For general words, the bounded-block debt estimate still
leaves its growing-dimension constants unpaid. Original-source
absorption must keep the actual prefix and source factors; neither
(8) nor formal telescoping erases their coefficient-product cost.

## Exact finite scope and the remaining input

The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/squares/_index|retained replay]]
uses one complete twenty-reset source with $B=320$. Exact integer
dynamic programming minimizes the product in (4) over all consecutive
partitions at each group count. Selected results are:

| Groups | Approximate $B-\log_2\prod S$ |
|---:|---:|
| 1 | -117.711 |
| 2 | -79.672 |
| 3 | -44.803 |
| 5 | 21.766 |
| 8 | 110.524 |
| 10 | 161.242 |
| 20 | 320 |

All twenty optima satisfy (4), and every grouped carry is prime to six.
The original bank $M$ is also prime to six. With the complete
endpoint $Y=2^B m_k$, every tested
$B-\log_2M-\log_2\prod S-\frac1{10}\log_2Y$ is negative;
the ungrouped value is about $-76.700$.
This statement uses the endpoint height $Y$ as displayed. It
assigns no numerical value to an external theorem's constant.
All positive parity steps and original-source identities are replayed.

The cited fixed-window specialization of Evertse's Theorem 2 is

$$
 B\leq\log_2\operatorname{out}(m_i)
       +\epsilon\log_2H+C(\epsilon,k),            \tag{9}
$$

with places $\{\infty,2,3\}$, selected place $2$, and $H$ the
largest positive summand. Positivity ensures that no nonempty subsum
vanishes. The linked window page records the exact source statement
and its reading scope; no new verification of that external proof
is supplied here. The elementary grouping bounds do not depend
on the external theorem.

Fixed $k$ leaves the moving bank height. Growing $k$ from the
original source leaves the dimension-dependent constant. Bounded
group count incurs (5). The assertion that $k=o(B)$ makes every
dimension cost negligible is false: the scalar comparison
$B_k\asymp k\log k$, $f(k)=k^2$ refutes that implication.
It does not identify the growth of Evertse's constant or construct
an ordinary orbit.

The open step is an ordered estimate that simultaneously pays the
source and dimension costs, including the zero-debt unit face.
Boundary concentration is the exact exception left by (6); the
displayed bound does not exclude it. Negative-three loses the
positive-toll comparisons used in (3) and (8), while multiplier five
changes the downstream closing margin. No generalized cycle or
compatible two-adic word is substituted for the one positive source.
