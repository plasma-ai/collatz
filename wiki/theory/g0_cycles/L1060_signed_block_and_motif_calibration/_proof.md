---
name: theory/g0_cycles/L1060_signed_block_and_motif_calibration/_proof
desc: "Effective signed-residual calibration with explicit small-block and motif remainder certificates."
tags: []
sources: []
created: 2026-10-24T18:42:40Z
updated: 2026-10-24T18:42:40Z
---

# theory/g0_cycles/L1060_signed_block_and_motif_calibration/_proof

***

## Exact coordinate list and nonvanishing

A block $(k_i,\ell_i)$ denotes $(1^{k_i-1},\ell_i+1)$.
Write $K=\sum k_i$, $A=\sum(k_i+\ell_i)$,
$\Delta=2^A-3^K>0$, $x_j=\rho_j/\Delta$, and let
$s_i$ be the first odd-step index of block $i$. Then

$$
a_i=\frac{x_{s_i}+1}{2^{k_i}},\qquad
3^{k_i}a_i-1=2^{\ell_i}x_{s_{i+1}}.
$$

Every rotation numerator is odd. The quotient numerator
$\Delta a_i=(\rho_{s_i}+\Delta)/2^{k_i}$ is an integer:
the first $k_i$ word letters give the required congruence modulo
$2^{k_i}$. The second identity shows that it is odd. Consequently an
odd signed support in the extended list $(x_j)_j,(a_i)_i$ gives
$R=N/\Delta$ with $N$ odd and nonzero. If $|R|<1$, the
candidate cannot be an integer cycle. This consumes integrality of one
orbit, since all its $x_j$ and $a_i$ would be odd integers.

The selector first uses any coordinate below one. Assume none exists;
all the coordinates in the remainder of the proof are at least one.
No integral-cycle assumption is used in the analytic cutoffs.

Put $\varepsilon=\Delta/2^A$ and $\delta=\log_2 3$.
The qualified estimate in
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
$\Lambda=A\log2-K\log3>\log2/(360K^{133/10})$.
For $\Lambda<1$, use $1-e^{-\Lambda}>\Lambda/2$ and
$\log2>2/3$; for $\Lambda\ge1$ the following bound is
immediate. In either case

$$
\varepsilon>\frac1{1080K^{133/10}}. \tag{1}
$$

## At most two blocks

For one block, $\Delta a=2^\ell-1$ gives
$\varepsilon<2^{-K}$. Equation (1) would require
$2^{10K}<1080^{10}K^{133}$. The exact comparisons

$$
2^{1000}>1080^{10}100^{133},\qquad
2^{10}100^{133}>101^{133}
$$

and the decreasing ratio $((K+1)/K)^{133}$ exclude every
$K\ge100$.

For two blocks put $u_i=3^{k_i}/2^{k_i+\ell_i}$.
Solving the two block equations and using $a_i\ge1$ gives
$\varepsilon<2^{-k_0}(1+u_1)$ and
$\varepsilon<2^{-k_1}(1+u_0)$. Since $u_0u_1<1$, relabel
so $u_1<1$. Also $1+u_0<2(3/2)^{k_0}$. Therefore

$$
\varepsilon<2\min(2^{-k_0},2^{-K+\delta k_0})
 \le2^{1-K/(1+\delta)}<2^{1-5K/13}.
$$

Together with (1), this requires
$2^{50K}<2160^{130}K^{1729}$. The exact comparisons

$$
2^{16000}>2160^{130}320^{1729},\qquad
2^{50}320^{1729}>321^{1729}
$$

exclude every $K\ge320$ by the same ratio argument.

For either block count, the block equations also give

$$
\frac{2^A}{3^K}=
\prod_i\left(1+\frac{2^{\ell_i}-1}{3^{k_i}a_i}\right)<2^m.
$$

Indeed each fraction is less than $1/x_{s_{i+1}}\le1$.
Thus, with $b=\operatorname{bitlength}(3^K)$, the finite remainder
has $b\le A\le b+m-1$. Apply the necessary integer filters

$$
m=1:\ \Delta2^K<2^A;\qquad
m=2:\ \Delta^{13}2^{5K}<2^{13(A+1)}.
$$

They leave just $(K,A)=(1,2)$ for one block and the cells
$(2,4),(2,5),(3,5),(3,6),(4,7),(4,8),(5,8),(5,9),(6,10),$
$(8,13),(10,16)$ for two blocks. Splitting both $K$ and $A-K$
into positive parts gives exactly 132 oriented two-block words.
Apart from powers of $(2)$, all have a coordinate below one except
the following five cases and their block swaps. The indices $x_j$
start at the first displayed block.

| Blocks | Signed residual | Exact value |
| --- | --- | --- |
| $(1,1),(2,1)$ | $x_0-x_1-a_1$ | $-1/5$ |
| $(1,1),(4,2)$ | $x_0+x_1-x_3$ | $1/13$ |
| $(1,2),(4,1)$ | $x_1-x_3+a_0$ | $7/13$ |
| $(2,1),(3,2)$ | $x_0-x_2+a_1$ | $-1/13$ |
| $(2,2),(3,1)$ | $x_0-x_1-x_2+x_4-a_0$ | $-9/13$ |

Swapping the blocks rotates the list and the corresponding quotients,
so the table covers both orientations. All supports are odd and at most
five. The driver reconstructs the entire filtered domain and verifies
these values exactly.

## Repeated motifs

Let $V=(1^{h-1},3)$ and $w=V^p1^q$. Put
$X=2^{h+2}$, $Y=3^h$, $D=X-Y$, and $K=hp+q$.
Positive conductor forces $h\le3$, because $X<Y$ for $h\ge4$
and $2^q\le3^q$. For $q=0$ every block quotient is $3/D<1$.

For $q\ge1$, rotate to the block list
$(h+q,2),(h,2),\ldots,(h,2)$. Under $V$, the coordinate
$y=x+1$ follows $y'=(Y/X)y+3/4$; under each appended letter 1
it follows $y'=(3/2)y$. Summing the geometric series and closing the
cycle gives the long-block quotient

$$
a_{\rm long}=\frac{3(X^p-Y^p)}{D\Delta},\qquad
\Delta=2^qX^p-3^qY^p.
$$

If it is below one it certifies the word. Otherwise

$$
\varepsilon<\frac3D2^{-q}<2^{-q}\le\frac12.
$$

Hence $\Lambda<\log2$ and the only possible total is
$A=K+2p=\operatorname{bitlength}(3^K)$. Moreover
$2p<(\delta-1)K+1<(3/5)K+1$. Since $h\le3$,
$q=K-hp>K/10-3/2$, giving
$\varepsilon<2^{3/2-K/10}$. Equation (1) now requires

$$
2^K<1080^{10}2^{15}K^{133}.
$$

The exact comparisons
$2^{1600}>1080^{10}2^{15}1600^{133}$ and
$2\cdot1600^{133}>1601^{133}$ exclude $K\ge1600$.
For each remaining $K$, the sole possible $A$ determines $p$,
and $h\in\{1,2,3\}$ determines $q$. Exactly 2394 cells have
$p,q\ge1$. Every cell has $a_{\rm long}<1$ except these three:

| $(h,p,q)$ | Signed residual on the rotated block list | Exact value |
| --- | --- | --- |
| $(3,3,1)$ | $x_0-x_2+x_4$ | $341/6487$ |
| $(3,5,2)$ | $x_0-x_{14}+a_3$ | $-260205/5077565$ |
| $(3,12,5)$ | $x_0-x_8+x_{11}$ | $-328327107033980573/420491770248316829$ |

All three supports are odd, with absolute value below one. This covers
unbounded $p$, by a proved tail and complete finite remainder.

## Scope and controls

The positive $3x-1$ cycles through 5 and 17 and the negative
$3x+1$ cycles through $-1,-5,-17$ have negative conductor, so
the positive-margin estimates do not apply. The $5x+1$ cycles through
13 and 17 use a different multiplier and block identity, so neither (1)
nor the multiplier-three numerator is an exclusion input for them.
Odd signed sums of their actual odd integer coordinates still have
absolute value at least one; certificate soundness preserves the controls.

Raw-rotation-only coverage is not proved here. For example the rotations
of $(1,2,2)$ are $(23,37,29)/5$, and no odd distinct signed sum
has absolute value below one. Its additional block quotient enables the
first table's certificate. The proof also supplies no coverage for arbitrary
block order. Those are separate supplier questions, not consequences of
this calibration.
