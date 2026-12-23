---
name: theory/models_computation/tao_power_rate/L14445_ordered_windows_and_synchronized_meetings
desc: |
  In either class 13 or 25 modulo 36, two positive starts have
  identical counts of ordered tuples of long residue windows up
  to any prescribed order. Only one has a smaller synchronized
  partner by the deadline. The next tuple order separates them.
tags: []
sources: []
id: L14445
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on positive integers. J_t(v) counts
  odd departures before date t. Synchronization means equal states
  and equal J_t at the same t. Fix integers k>=21, d>=0 and M>=1
  prime to six. For parity blocks A=110, B=101 let P=A^4 B^k,
  Q=A^2 B^9 A^2, C=Q B^k, D=A^2 B^k. Let r,s be the permutation
  orders of C,D modulo M using A(x)=(9x+5)/8, B(x)=(9x+7)/8.
  Put X_0=C^r D^s, Y_0=D^s C^r, X_(i+1)=X_i Y_i,
  Y_(i+1)=Y_i X_i, N=3(k+5+2^d(r(k+13)+s(k+2))),
  l=floor(k/2), m=2l, e=l+1, b=2(k-l), H=2^e 3^b M.
  The words B P X_d and B P Y_d have arbitrarily large positive
  realizations with any common initial residue modulo 3^b M
  reducing to 4 or 7 modulo 9 and any common odd terminal residue
  modulo 2^e at date N. Both starts are 13 modulo 36 for residue
  4 modulo 9 and 25 modulo 36 for residue 7 modulo 9.
  For every such pair the first start v synchronizes with the even
  positive integer v-3 prime to three at t=3(k+20).
  The second start has no smaller positive synchronized
  partner through N. Label each date by the m consecutive states
  starting there modulo H, in order. Use all complete windows on
  dates 0 through N-1 or on dates 0 through N. For either convention
  counts of each label tuple at j strictly increasing dates agree
  for 1<=j<=d+1 and some count differs at j=d+2. For 1<=j<=d+1
  agreement persists with any polynomial weight of total degree
  at most d+1-j in the dates and their prior odd counts. For each
  such j a weight of degree d+2-j can separate the tuples using
  dates alone or prior odd counts alone. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:06:42Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14445_ordered_windows_and_synchronized_meetings

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14445_ordered_windows_and_synchronized_meetings/_proof|_proof]]: A bound on the remaining affine action forces four consecutive
110 blocks. Follow a signed orbit to distinguish the two
continuations. Move a common suffix across each cut and use
a commutator to find the first unequal tuple count.

***

**Even ordered counts of overlapping residue windows can give the
same observations for opposite answers to a synchronized meeting
test.** The first unequal tuple length is exact for this construction.

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. Write $J_t(v)$
for the number of odd $T^i v$ with $0\le i<t$. Two starts synchronize
at date $t$ when both their states and their odd counts agree then.

Fix integers $k\ge21$, $d\ge0$ and $M\ge1$ with $\gcd(M,6)=1$.
Read blocks of departure parities from left to right, with one for
odd. Put
$$
 A=110,\quad B=101,\quad P=A^4B^k,\quad Q=A^2B^9A^2,\quad
 C=QB^k,\quad D=A^2B^k .
$$
Let $r,s$ be the orders of the full affine permutations for $C,D$
modulo $M$, respectively, using $A(x)=(9x+5)/8$, $B(x)=(9x+7)/8$.
Take both orders to be one for $M=1$. Define
$$
 X_0=C^rD^s,\quad Y_0=D^sC^r,\qquad
 X_{i+1}=X_iY_i,\quad Y_{i+1}=Y_iX_i .
$$
The two words $BPX_d,BPY_d$ have the same shortcut length $N$.
Set
$$
 \begin{aligned}
 N&=3\big(k+5+2^d(r(k+13)+s(k+2))\big),\\
 \ell&=\lfloor k/2\rfloor,\quad m=2\ell,\quad
 e=\ell+1,\quad b=2(k-\ell),\quad H=2^e3^bM .
 \end{aligned}
$$
Prescribe any common starting residue modulo $3^b M$ reducing to
$4$ or $7$ modulo nine, and any common odd terminal residue modulo
$2^e$. There are arbitrarily large positive starts $v,v'$ realizing
$BPX_d,BPY_d$ respectively with these data. Both starts are in the
same class modulo 36, namely 13 for residue 4 and 25 for residue 7.

For every such pair, $v$ synchronizes with the positive even start
$v-3$, prime to three, at date $3(k+20)$. No positive integer
smaller than $v'$ synchronizes with $v'$ at any date through $N$.

For each start $x$ take the labels
$$
        W_t(x)=(T^{t+i}x\bmod H)_{0\le i<m}
$$
at every date where the whole window fits in $[0,N)$, or in
$[0,N]$ if including the terminal. For either convention count
each tuple of labels over all $t_1<\cdots<t_j$. Windows may
overlap. The spacings between dates are summed over.

* Every count agrees between $v,v'$ for $1\le j\le d+1$.
  Some count differs for $j=d+2$.
* For $1\le j\le d+1$ the counts still agree when weighted by
  any polynomial of total degree at most $d+1-j$ in the dates
  $t_i$ and prior odd counts $J_{t_i}(x)$. For each such $j$,
  degree $d+2-j$ suffices for a difference using dates alone,
  and also using prior odd counts alone.

## What it says

For fixed $d,M$ the orders $r,s$ are bounded in terms of $M$.
Thus the window width and both prime power precisions grow linearly
with $N$ as $k$ grows. For all sufficiently large $k$ a fixed
additional modulus can be retained by including its part prime
to six in $M$.
Even the single-window counts with polynomial weights through
degree $d$ leave the answer at this deadline undetermined.

## What it does not give

The starts vary with the words. The construction gives no permanent
failure, frequency of failures or error rate for a statistical
prediction. It does not equate observations at prescribed spacings
or rule out meetings with unequal odd counts.

## What was on file and what is new

Statement 2 of
[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|L13888]]
uses these two residue classes and allows an even partner prime
to three. It imposes no deadline. Here the finite test separates
two starts even within one class.
[[theory/g2_divergence/L14217_prescribed_parity_before_unrestricted_contact/_index|L14217]]
varies periodic complexity while retaining protection against
smaller visitors with unrestricted arrival times. Here the ordered
observations agree and the synchronized outcome changes.

The recovery theorem in
[[theory/g2_divergence/L14345_parity_order_from_two_window_lengths/_index|L14345]]
assumes sublinear initial binary height and a lower bound on the
relative window size. In this construction even the first $B^k$
after $A^4$ requires initial binary height at least linear in $N$
for fixed $d,M$.

## Standing

Proved, tier 0. The statement and argument come from working notes
on ordered window counts and synchronized competition. Two Astra
readers independent of the writers and card author examined the
finite construction and the initial block for the two classes.
The card author derived the crossing bound, both branch calculations
and the exact tuple and polynomial cutoffs. These readings confer
no verification tier.

**Dependency roles.** The proof is elementary and self-contained.
The linked claims provide comparisons only.

## How to verify

In the [proof](_proof.md) check the clock difference after stripping
initial halvings and the strict bound at a block boundary. Follow
the signed integer $-55$ for eleven steps to check both continuations.
Then check the common contexts at the cuts and count the occurrences
of $010$ in each repeated piece. No search over partners is needed.

## Roadmap

The finite construction gives no single positive integer supporting
the words at growing deadlines.
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
concerns one positive integer reading these two blocks forever.
