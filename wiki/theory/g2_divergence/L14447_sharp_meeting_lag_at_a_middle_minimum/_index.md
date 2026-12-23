---
name: theory/g2_divergence/L14447_sharp_meeting_lag_at_a_middle_minimum
desc: |
  Nine is the least fixed lag before a middle minimum that
  admits a first simultaneous meeting from two odd starts
  at every retained minimum. A single ordered pair of
  branches controls the full reciprocal square even after
  fixing two central odd counts and two source residues.
tags: []
sources: []
id: L14447
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. Let J_t
  count odd departures before t. For integers N>=17 let
  A_N(y) sum 1/x over starts first attaining their minimum
  through 2N at date N with value y. Put S_N equal to the
  sum of A_N(y)^2 over 2<=y<=2^N. Retain odd y in this
  range in classes 1,4,5,7 mod 9 with T^i y>=y for 1<=i<=N.
  For each retained y there is an explicit z with T^9 z=y,
  all earlier sites above y and both parents u=2z and
  v=(2z-1)/3 above y and prime to three. Take the least
  g in [2,7] with w=(2^g u-1)/3 an odd integer prime to
  three. Take ordered strict arrivals to w,v of lengths
  N-10-g,N-10, requiring each site r>0 steps before
  arrival to exceed 2^(r/128) times its target. These
  starts first agree at equal dates at N-9 and both
  contribute to A_N(y). Write P_N(y) for their sum of
  1/(x_1 x_2), and R_N(y) for its restriction to odd
  starts x_i in prescribed classes mod q_i with J_N(x_i)
  equal to prescribed integers N/2+d_i sqrt(N). For some
  absolute epsilon>0 and each fixed K>0, uniformly over
  retained y, odd 1<=q_i<=2^(epsilon N), residues and
  abs(d_i)<=K as N grows, P_N(y) is comparable to y^(-2)
  and B_N(y)=N q_1 q_2 R_N(y) equals
  (exp(-2d_1^2-2d_2^2)/(2 pi)+O_K(N^(-1/2))) P_N(y).
  Summing B_N(y) over retained y gives B_N <<_K S_N
  <<_K B_N^rho, rho=1-H_2(127/(128 log_2 3)) with binary
  entropy H_2. For each k=0,...,8 and every sufficiently
  large N some retained y admits no pair of odd starts
  contributing to A_N(y) with first equal-date meeting
  at N-k, even without count or residue restrictions.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13814, L13897, L14020, L14099]
created: 2026-12-23T03:06:42Z
updated: 2026-12-23T03:18:23Z
---

# theory/g2_divergence/L14447_sharp_meeting_lag_at_a_middle_minimum

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14447_sharp_meeting_lag_at_a_middle_minimum/_proof|_proof]]: Seven parity words produce the meeting sites. Eight
small inverse sets obstruct shorter lags. Split a strict
row by odd count and source residue, then count possible
tilted minima by their parity words.

***

**At every sufficiently large deadline, two odd starts can
first meet exactly nine steps before any retained middle
minimum. Each shorter fixed lag misses some such minimum.**

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Write
$J_t(x)$ for the number of odd sites at dates $0,\ldots,t-1$
from $x$. A unit is an integer prime to three. For integers
$N\ge17$ use the middle minimum of
[[theory/g2_divergence/L14020_middle_minimum/_index|L14020]].
Let $A_N(y)$ sum $1/x$ over
$$
 T^N x=y,\qquad T^i x>y\quad(0\le i<N),\qquad
 T^i x\ge y\quad(N<i\le2N).
$$
Later ties count. Set
$$
 S_N=\sum_{2\le y\le 2^N} A_N(y)^2 .
$$
Retain the odd $y$ in this range with $y\bmod9\in\{1,4,5,7\}$
and $T^i y\ge y$ for $1\le i\le N$.

**One meeting site per minimum.** The [table in the proof](_proof.md)
gives $z=z(y)$ with $T^9z=y$ and all preceding sites above $y$.
Its distinct parents $u=2z$ and $v=(2z-1)/3$ are units above $y$.
Take the least integer $2\le g\le7$ making $w=(2^g u-1)/3$
an odd unit. A strict arrival from $x$ at $a$ in $h$ steps means
$$
 T^h x=a,\qquad T^{h-r}x>2^{r/128}a\quad(1\le r\le h).
$$
Use all ordered pairs of strict arrivals from $x_1,x_2$ at
$w,v$ in $N-10-g,N-10$ steps respectively. Both starts
contribute to $A_N(y)$. The first $t$ with $T^t x_1=T^t x_2$
is $N-9$.

**Mass with prescribed counts and residues.** Write $P_N(y)$
for the sum of $1/(x_1x_2)$ over these ordered pairs. Write
$R_N(y)$ for the sum after imposing, for $i=1,2$,
$$
 x_i\ \text{odd},\qquad x_i\equiv b_i\pmod{q_i},\qquad
 J_N(x_i)=j_i,\qquad d_i=\frac{j_i-N/2}{\sqrt N}.
$$
There is an absolute $\epsilon>0$ such that for fixed $K>0$,
uniformly as $N\to\infty$ over retained $y$, positive odd
$q_i\le2^{\epsilon N}$, arbitrary residues $b_i$ and integers
$j_i$ with $|d_i|\le K$,
$$
 \begin{aligned}
 P_N(y)&\asymp y^{-2},\\
 B_N(y):=Nq_1q_2 R_N(y)
   &=\left(\frac{\exp(-2d_1^2-2d_2^2)}{2\pi}
            +O_K(N^{-1/2})\right)P_N(y).
 \end{aligned}                                                     \tag{1}
$$
Sum over retained minima to form $B_N=\sum_y B_N(y)$. Then
$$
 B_N\ll_K S_N\ll_K B_N^\rho,\qquad
 \rho=1-H_2\left(\frac{127}{128\log_2 3}\right),                    \tag{2}
$$
where $H_2(t)=-t\log_2 t-(1-t)\log_2(1-t)$.

**Sharp lag.** For every $k\in\{0,\ldots,8\}$ and every
sufficiently large $N$ some retained $y$ admits no two odd
starts counted by $A_N(y)$ with first equal-date meeting at
$N-k$. This holds even with the branches, counts and residues
free. By (1) the specified branches at lag nine work for
every retained $y$ with all the indicated restrictions.

## What it says

One choice of the two counts and classes at each large $N$
suffices for (2). The moduli can have different prime factors
at different dates. The factor $Nq_1q_2$ accounts for the
loss from fixing both counts and both residues. The order of
the two branches is fixed.

## What it does not give

The minima obstructing shorter lags can vary with $N$. The
sharpness concerns coverage at every retained minimum. It
does not establish the least lag for an aggregate estimate
or for minima that persist forever. No decay of $B_N$ follows.

## What was on file and what is new

[[theory/g2_divergence/L14020_middle_minimum/_index|L14020 (3)]]
gives convergence in absolute mass of the middle rows at
cutoff $2^N$, which also determines the limit of their square
sum. [[theory/g2_divergence/L14025_midpoint_and_crossing_rates/_index|L14025]]
compares the largest row with individual hitting times.
[[theory/models_computation/tao_power_rate/L14147_uniform_counts_of_strict_first_arrivals/_index|L14147]]
counts strict arrivals to a single target at central clocks. The
[[theory/models_computation/tao_power_rate/L14375_source_recovery_at_a_strict_arrival/_proof|residue comparison in L14375, proof (6)]]
also allows small odd moduli.
[[theory/g2_divergence/L14076_merger_mass_and_first_meetings/_index|L14076]]
bounds sums over first meetings with faster decaying weights.
[[theory/models_computation/tao_power_rate/L14361_increments_of_the_reciprocal_square/_index|L14361 (4)]]
sums distinct parent pairs after contracting short cycles.
Here the parents lead to a prescribed middle minimum, and
the pair mass at a single sharp lag controls $S_N$ at the
same date.

**The search behind "new".** A search on 2026-12-23 covered
the ledger, theory, research and library cards for terms
including “middle minimum”, “midpoint square”, “meeting lag”,
“first synchronous meeting” and $A_N(y)^2$. This comparison
is internal to the corpus. No literature search was made.

## Standing

Author-recorded at tier 0. The statement combines working
arguments on prescribed meetings and the transfer to the
middle square. Two separate Astra readers checked the fork,
the shorter lags and the mass estimates independently of
the card author. The Astra card author derived the proof
below from the stated inputs, grouping the construction
into seven words and relaxing the shorter inverse tests.
The readings concern the working arguments only.

**Dependency roles.** All four inputs are used at tier 0
without rederiving their proofs.
[[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814 (2)]]
gives the uniform lower bound after summing strict arrivals.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1)]]
allows restriction to a single source class on a short
initial block.
[[theory/g2_divergence/L14020_middle_minimum/_index|L14020]]
provides the middle rows and the tilted minimum argument
adapted in (2).
[[theory/models_computation/tao_power_rate/L14099_strict_arrivals_skipping_a_height_band/_index|L14099, proof (4)]]
gives the uniform strict row estimates with and without
the odd count.

## How to verify

In the [proof](_proof.md) substitute the listed residues in
the seven word formulas and iterate the two inverse branches
on the eight short rows. Check the factor lost by removing
even starts, the source interval length uniformly in the
terminal, and the unique date charged to each tilted minimum.

## Roadmap

To force convergence it would suffice to obtain $B_N=o(1)$
along a sequence of increasing dates. A fixed retained unit
that never falls below itself would contribute a positive
lower bound at every sufficiently large date.
