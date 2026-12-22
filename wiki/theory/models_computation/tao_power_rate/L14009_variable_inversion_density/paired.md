---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/paired
title: "Pairing branches at depth 20"
desc: |
  Two side branches share a single unknown trit. A power mean
  controls the sum of their weights before the split.
tags: []
sources: []
created: 2026-12-20T04:37:24Z
updated: 2026-12-20T04:37:24Z
---

# Pairing branches at depth 20

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Use the [digit-two tree from five](band.md).
Logs are binary. For $7200\le H\le12000$ there is a distribution of
total mass one on a set of pairwise incomparable vertices $u$ with
$$
              2^H\le u<2^{H+6}.
$$
On a subset of mass greater than $.11$ one has simultaneously
$$
              m_u\le 2^{72}u^{-.945},\qquad J(u)\le 10H,
$$
where $J$ counts secondary edges. The crossing here is the first
crossing **at row endpoints**. A row may use up to three edges.

The [previous tree argument](tree.md) paid separately
for the unknown trit at each secondary child. At $x\equiv2\bmod9$,
we can spend the same trit to compare two secondary children and
split the mass between them. The power mean then sees the sum of
their weights before it charges for the unknown trit.

## Rows and probabilities

Write $P x=4x$, $L x=(4x-2)/3$, $S x=(2x-1)/3$ whenever the
corresponding edge exists. Write words in traversal order, so $PS$
means $S(Px)$. Use the following prefix-free rows.

| $x\bmod 9$ | Principal | Side options |
| ---: | --- | --- |
| 2 | $PPP$ | $L,PS$ |
| 5 | $P$ | none |
| 8 | $PP$ | $S$ |

Each row starts and ends on digit two. The path after any two
different choices diverges in the original tree, since no option
is an initial segment of another. Forward determinism and
nonperiodicity of five thus give incomparability at the stopping
line. For each word write $D=2^t/3^j$ for its leading multiplier,
so $j=1$ for a side and $j=0$ for a principal option. The ratio of
actual output to input is between $1/2$ and $D\le64$.

Use $n=3^{19}$, $r=n/3$, and index $i=(x-2)/3\bmod n$. Take
$$
 \alpha=.945,\quad e=1-\alpha,\quad b=.00605,\quad
 w=7/2,\quad \beta=3/8,\quad \kappa=1/32,\quad \lambda=1/16 .
$$
The [finite check](evidence/util/paired.cpp) supplies positive vectors
$c,v$ on the indices with
$$
 1260527\le c_i\le349268736,\qquad
 n^{-1}\sum_i c_i\le c_*=20100000,\qquad
 \max v/\min v\le1.8 .
$$

For $i=3a$ the $L$ index is $z=4a\bmod r$, having three possible
lifts modulo $n$. Since $PS(x)=2L(x)+1$, the other side index
is $2z+1\bmod n$ once the lift is fixed. For $i=3a+2$ the $S$
index lifts $2a+1\bmod r$. The principal indices at $3a,3a+1,3a+2$
respectively are $192a+42,12a+6,48a+42\bmod n$.

Let $B=2^{24}, F=2^{16}$ and $b_0=.0055$. The following entries
divided by $B$ are lower bounds on $D^{-\alpha}2^{-b_0j}$.

| Word | $PPP$ | $P$ | $PP$ | $L$ | $PS$ | $S$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Entry | 329518 | 4526611 | 1221311 | 12734946 | 6614907 | 24517177 |

Let $p$ be the principal entry times the principal child's $c$
divided by $B$. The principal probability is
$q=\min(1,\lfloor Fp/c_i\rfloor/F)$, leaving probability $s=1-q$
for the side. Thus $q c_i\le p$ and $s=0$ when there is no side.
For each lift $z$ let $b_z$ be the sum of side entries times their
respective child weights $c$, divided by $B$. With $\mathcal M$
denoting the power mean of order $-16$ over the three lifts,
the check gives
$$
             s c_i\le .999618\,\mathcal M(b_z)
                    \le 2^{b_0-b}\mathcal M(b_z).                 \tag{1}
$$
Upon choosing the side, reveal the lift and split the side
probability proportionally to the terms in $b_z$. The lift may be
used to choose between $L$ and $PS$ because either option consumes
exactly one trit. Write $q_f$ for the resulting probability of each
option $f$ at the actual lift, and $i_f$ for the child's index.
The time check gives, at every lift,
$$
        \sum_f q_f^{1+w\kappa} D_f^{(w-1)\kappa}
                   2^{\beta\kappa j_f}v_{i_f}\le v_i.             \tag{2}
$$

## The two processes

First run the [depth-20 split of the direct count](band.md)
to the ordinary first crossing $x_0$ of $2^{345}$. From $x_0$ use the
paired rows to the stated stopping line. Every branch terminates
since there are finitely many smaller integers, and vertices do not
repeat. Write $m_x$ for visiting probability at row endpoints, keeping
all probabilities at their original normalization. Put
$$
 h_x=\log x,\quad d_x=h_x+\log m_x,\quad
 \ell_x=\log(c(x)/c_*),\qquad g_x=d_x-\ell_x .
$$
We have $-4\le\ell_x\le33/8$. With $L_0=345$, the direct count
bounds give
$$
 d_{x_0}\le D_0=.0852(L_0+2)+8.2,\quad
 .484\,\mathbb E J(x_0)\le3.5(L_0+2)-2.5(L_0-\log5)+25.423<384 .
$$
Discard paths with $J(x_0)>48000$.

Write $J_{xy}$ for the secondary count on a path segment.
By (2) the process
$$
 \left[(m_y/m_{x_0})^w (y/x_0)^{w-1}
        2^{\beta J_{x_0y}}\right]^\kappa v(y)/v(x_0)
$$
is a nonnegative supermartingale. The maximal inequality lets us
discard mass at most $1.8\cdot 2^{-52/32}$ to ensure on all prefixes
$$
 h_y\ge a+w g_y+\beta J_{x_0y},\qquad
 a=L_0-w(D_0+4)-52 .                                              \tag{3}
$$

The other process uses a reference law in which trits beyond the
known 20 are uniform and independent. For a segment starting at $x$,
let
$$
 W_{xy}=(m_y/m_x)2^{bJ_{xy}}\frac{c(x)}{c(y)}
               \prod_f D_f^\alpha ,
$$
where the product is along the segment and the probability ratio
denotes the product of the local probabilities. In this reference
experiment $W^{16}$ is a nonnegative supermartingale. The
principal multiplier is at most one. Whether to take the side uses
only known trits. Conditional on that choice the next lift is uniform,
since the affine numerator coefficient is a power of two and the
denominator acquires one factor of three per side. At a fixed lift the
multiplier for **either** side is at most
$s c_i 2^{b-b_0}/b_z$ by the proportional split. Its sixteenth power
has conditional mean at most one by (1).

In particular the two reference bounds in
[the earlier segment argument](tree.md)
apply. For $M=3^{20+j}$, let $U_j(x)$ be the expectation over path
choices with the integer $x$ fixed of $W^{16}$ just after the $j$th
side, without height cutoffs. Use zero for paths never reaching that
side, and $U_0=1$. This depends only on $x\bmod M$. Conditional on
each fixed starting index modulo $n$, its average over the $3^j$ lifts
is at most one, by optional stopping and Fatou's lemma. The same
holds with $U_j$ replaced by $B'$ times the probability of ever
exceeding a fixed level $B'$ in $W^{16}$ within the trit budget.
Consequently
$$
 \sum_{0\le x<M,\ x\equiv2\bmod3} U_j(x)c(x)/c_*\le M/3 .       \tag{4}
$$
The weighting by $c(x)$ here uses the average bound on $c$.

## Keeping all the needed segments

At $x_0$ require $W^{16}\le 2^{D_0+6}$ up through the first
$\lfloor\log_3 x_0\rfloor-20$ sides and all intervening principal
choices. Group $x_0$ by $M=3^{\lfloor\log_3 x_0\rfloor}$.
There are at most three groups. Each residue occurs at most twice
in a group and each starting probability is at most $2^{D_0}/M$.
The unweighted maximal bound therefore costs at most $3/2^6$.

At other starts require
$$
             W_{xy}^{16}\le2^{g_x+16}
             \quad\text{whenever}\quad M\le x<64M,\qquad
             M=3^{20+J_{xy}}.                                  \tag{5}
$$
Fix $j=J_{xy}$ first. Principal choices after the $j$th side cannot
increase $W$. Markov's inequality at the fixed count bounds the
probability of visiting $x$ and violating (5) by
$$
             m_x U_j(x)2^{-g_x-16}
              = 2^{-16} U_j(x)c(x)/(x c_*) .
$$
Each integer is visited at most once. Summing over $[M,64M)$ by (4)
costs at most $2^{-16}(1+1/2+\cdots+1/63)/3<1.58\cdot2^{-16}$.

Also require $g_x\ge-16$ for every visited endpoint $x\ge3^{20}$
after or at $x_0$. Its violation costs at most $2^{-16}c(x)/(xc_*)$
per integer. On each $[3^s,3^{s+1})$ with $s\ge20$, periodicity and
the mean bound on $c$ give total at most $(1+1/2)2^{-16}/3=2^{-17}$.
By (3) all retained endpoints above that cutoff have
$h_x\ge a-16w>90$. This holds for every endpoint by induction, since
one row can decrease height by at most one.

There are at most 7580 possible counts in (5), or groups for the last
test, since $h_x<12006$. Total mass discarded is at most
$$
 \frac{384}{.484\cdot48000}+1.8\cdot 2^{-52/32}
      +3/2^6+7580(1.58\cdot2^{-16}+2^{-17})<.89 .
$$
The retained count obeys
$J(u)\le48000+(H+6-a+16w)/\beta<10H$.

## Backward partition and elimination

Start at the terminal endpoint $u$. For the segment ending there
take the earliest endpoint $x$ from $x_0$ onward with
$x\ge3^{20+J_{xu}}$. There is one strictly before $u$ since the
previous height is above 90. If $x\ne x_0$ its predecessor failed
the test. With $M=3^{20+J_{xu}}$ this predecessor was below $M$
on a principal row and below $3M$ on a side row. The respective
multipliers are at most 64 and $8/3$, giving $x<64M$ in both cases.
Repeat with $x$ as endpoint until reaching $x_0$.

Write $x_0,\ldots,x_N=u$ for this partition and abbreviate
$h_i=h_{x_i},g_i=g_{x_i}$ and $J_i=J_{x_i x_{i+1}}$.
For $i\ge1$, $J_i>h_i/A-24$ with $A=1.585$. Since the product
of the leading multipliers dominates the growth ratio, (5) gives
$$
 g_{i+1}\le g_i+e(h_{i+1}-h_i)-bJ_i+\lambda(g_i+16)
$$
with the last term replaced by $\lambda(D_0+6)$ for $i=0$. Define
$$
 F_1=D_0-eL_0+4+\lambda(D_0+6),\qquad z_1=0 ,
$$
$$
 F_{i+1}=F_i+\lambda(g_i+16)-b(h_i/A-24),\qquad
 z_{i+1}=z_i+\beta(h_i/A-24)\quad (1\le i<N).
$$
Summing, dropping $J_0$ from both estimates and using (3) gives
$$
            -16\le g_i\le F_i+e h_i,\qquad
                 h_i\ge a+z_i+w g_i\quad (1\le i\le N).
$$
These are precisely the [previous elimination inequalities](tree.md)
with $g_i$ for $d_i$, 24 for 22, terminal height 12006,
and the new constants above. In particular $z_{i+1}\ge
z_i+\beta((a+z_i-16w)/A-24)$ limits $N$ to 26.
The [rational calculation](evidence/util/paired.py) applies the same backward
substitution with eight rational multipliers for each possible $N$,
giving $g_N-e h_N+33/8<72$. Thus $d_u\le e h_u+72$.

## Crossings in a fixed residue class

If $2^H=24Q$ with $Q$ a power of three, fix $0\le v<Q$.
Each possible crossing $u=v+kQ$ has $24\le k<1536$. Its previous
row endpoint was below $24Q$. Hence $S$ cannot be its last row.
For the remaining rows the multiplier and output congruence give
the following necessary conditions.

| Last row | Range | Congruence |
| --- | --- | --- |
| $L$ | $k<32$ | $u\equiv2\bmod4$ |
| $PS$ | $k<64$ | $u\equiv5\bmod8$ |
| $P$ | $k<96$ | $4\mid u$ |
| $PP$ | $k<384$ | $16\mid u$ |
| $PPP$ | $k<1536$ | $64\mid u$ |

The [integer check](evidence/util/paired.py) sums $k^{-15/16}$ rounded up to
millionths over all $k$ meeting at least one condition, for every
$v\bmod64$ and every possible $Q\bmod64$. The maximum is below
$.873$, also an upper bound on the sum of $k^{-\alpha}$.

## Checking the two vectors

Use the [direct count](band.md) up to $x_0$. The
[paired calculation](evidence/util/paired.cpp) constructs the vectors.
Start $c$ constant $B$ and make 86 simultaneous updates, capping
each entry at 64 times the old entry for five. For the three row types
the uncapped updates are
$$
 \lfloor p\rfloor+\mathcal M_-(\lfloor b_z\rfloor),\qquad
 \lfloor p\rfloor,\qquad
 \lfloor p+24517177\,\mathcal M_-(c_z)/B\rfloor .
$$
Here $\mathcal M_-$ is the [same rounded lower power mean](tree.md)
on a $2^{-17}$ grid. On the next pass check (1) using these lower
side weights. Each $z$ occurs exactly once as a lift of $4a\bmod r$,
since four permutes residues modulo $r$.

The replay checks (1) by integer products on each row.

For (2), use the exact principal probabilities and the exact side
probability where only $S$ is present. For $L,PS$ use the two upper
probabilities $(g+1)/F,s-g/F$ where $g=\lfloor Fq_L\rfloor$.
The ratio defining $g$ is evaluated in 128 bits. Maximize the sum
of the two side terms over the three lifts. Starting $v$ constant
23500, update by this upper bound on the left side of (2), rounding
up to an integer. Stop when a tested next update is at most the
current $v$ at every index.

For an upper probability $i/F$ the time coefficient is rounded
up at denominator $B$. Floating point proposes an integer $z$.
The Python replay proves for every entry
$$
        z^{256} F^{284} 3^{20j}
           \ge B^{256} i^{284}2^{20t+3j}.
$$
It also verifies the six lower growth coefficients and the extra
factor in (1) by integer powers. The growth sums before rounding fit
in 64 bits, since the two coefficients are below $2^{25}$ and the
entries below $2^{32}$. The rounded time sums are below $2^{43}$
before division. The initial indices use 64-bit products, and the
successive modular increments are below $2n$.
