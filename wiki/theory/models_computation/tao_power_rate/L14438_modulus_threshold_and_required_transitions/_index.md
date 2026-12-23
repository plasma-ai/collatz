---
name: theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions
desc: |
  A single shortcut path gives the exact modulus threshold
  for improving a coordinate. Every improving dual certificate
  must use each transition before the first hit of one. A
  polynomial modulus bound would give logarithmic hitting
  times. No such bound is proved.
tags: []
sources: []
id: L14438
statement: |
  Use T(2u)=u and T(2u+1)=3u+2 on positive integers.
  For odd q>=1 represent residues by 1,...,q. Let W_q be the
  coordinatewise greatest nonnegative real vector with
  w(1)<=1/(q+1), w(x)<=1/x for x>1 and
  w(x)<=w(x/2)/2+2w((3x+1)/2) at all labels, using modular
  division in the arguments. It exists and W_q(x)>=1/(q+1).
  For q>=3 let R_q be the second largest entry divided by the
  largest, counting distinct labels separately even in a tie.
  For the exact formula take odd q>=81, B=q+1 and 2<=d<=q.
  Put x_i=T^i d, H=first hit of 1 (infinity on a miss),
  C_i=2^(2J_i-i) with J_i counting odd departures before i,
  e_i=5/2-C_(i+1)/C_i and b_i=x_i-1 on odd x_i, 3x_i on evens.
  On a miss W_q(d)=1/d. Otherwise define
  F_d(B)=C_H/B+sum_(i<H) 2e_i C_i/(B+b_i).
  Then W_q(d)=min(1/d,F_d(B)). Strict improvement W_q(d)<1/d
  holds iff B exceeds the unique positive root rho of F_d(rho)=1/d.
  For d>=3 with a hit put
  L=d(1+(3/2)sum_(i<H) C_i) and U=2L-d C_H.
  Then 3 max_(i<=H) x_i<=3d max_(i<=H) C_i<=L<=rho<U<2L
  and U<8*2^H. At most one B=3^p+1 lies in (L,U) for positive
  integer p. For d=2 the root is (3+sqrt(33))/2.
  On improvement put Delta=1/d-W_q(d). A dual certificate uses
  nonnegative cap and transition multipliers u,t whose combined
  left side after moving variables left dominates w(d)
  coefficientwise. Its value v is the sum of cap charges u
  times their respective caps. For v<1/d the transition
  multipliers satisfy t(x_i)>=C_i(1/d-v)/Delta for all i<H.
  For every W_q(d)<=v<1/d all these bounds are attained together.
  Under strict improvement the unique optimum uses C_i on
  transitions x_i, e_i C_i on caps at (B+b_i)/2 for i<H,
  added over repeats, and C_H on the cap at 1, all other
  charges zero. Improvement implies
  H<2 log_2 B/log_2(6/5)<8 log_2 B.
  Existence for every integer M>=2 of an odd q>=max(M,81)
  polynomially bounded in M improving all d=2,...,M is equivalent
  to H(d)=O(log d) with a finite hit from every d>=2.
  For odd 81<=q<=r and 1<=x<=q,
  (q+1)W_q(x)<=(r+1)W_r(x) and W_r(x)<=W_q(x).
  If also r<=3q and distinct labels maximize at q and r
  respectively then R_q R_r>=(q+1)/(r+1).
  Each fixed n reaching one has W_q(n)=O_n(1/(q+1)) and
  eventually ceases to maximize. A fixed n missing one has
  W_q(n)=1/n for q>=n. If m is the least miss then eventually
  all rivals have weight <=1/(m+1) and 3/5<=R_q<=m/(m+1).
  Full convergence holds iff R_q>q/(q+1) for arbitrarily large
  odd q, equivalently iff limsup R_q=1 through odd q, and
  equivalently iff each fixed positive label fails to maximize
  at arbitrarily large powers of three. Unconditionally
  R_(3^p)>1/sqrt(3) for arbitrarily large positive integers p.
  For odd q>=81 and 1<=n<=q with W_q(n)<1/n there is an integer
  k>=0 with T^k(n)=1 and 2^k<n(q+1)^4. If x maximizes at q
  and 1<=y<=q satisfies W_q(y)>q W_q(x)/(q+1), this deadline
  holds separately for each 0<n<max(x,y), allowing x=y.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-23T03:07:07Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14438_modulus_threshold_and_required_transitions/_proof|_proof]]: Follow the ordinary path even through wrapped residues.
Improvement forces the path into the range where each
unused child attains its cap. Raising a prefix gives sharp
dual bounds and the exact formula compares different moduli.

***

**Every dual certificate that improves the reciprocal cap
must use every transition of the ordinary path up to one.**

## Statement

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers and
count a visit to one at time zero. At odd $q\ge1$ use the labels
$1,\ldots,q$ with $q$ representing zero. Write $D_0x=x/2$,
$D_1x=(3x+1)/2$ with division modulo $q$. Among nonnegative
real vectors satisfying
$$
 w(1)\le\frac1{q+1},\qquad w(x)\le\frac1x\quad(x>1),\qquad
 w(x)\le \frac{w(D_0x)}2+2w(D_1x)\quad(1\le x\le q)
$$
there is a coordinatewise greatest vector $W_q$. Every entry is
at least $1/(q+1)$. For $q\ge3$ write $R_q$ for the second
largest entry divided by the largest. Count two equal entries
at different labels separately.

### The exact modulus threshold

For the rest of the statement take $q\ge81$ unless indicated
otherwise. Put $B=q+1$. For $2\le d\le q$ let $x_i=T^i d$,
write $H=H(d)$ for the first hit of one, possibly infinite,
and let $J_i$ count the odd sites before date $i$. Put
$$
 C_i=2^{2J_i-i},\qquad c_i=C_{i+1}/C_i,\qquad e_i=5/2-c_i,
 \qquad b_i=\begin{cases}
  x_i-1 & x_i\text{ odd},\\
  3x_i & x_i\text{ even}.
 \end{cases}
$$
If $H=\infty$, then $W_q(d)=1/d$. For finite $H$,
$$
 W_q(d)=\min\{1/d,F_d(B)\},\qquad
 F_d(B)=\frac{C_H}{B}+\sum_{i<H}\frac{2e_i C_i}{B+b_i}.
 \tag{1}
$$
Thus strict improvement $W_q(d)<1/d$ holds exactly for
$B>\rho$, where $F_d(\rho)=1/d$ has one positive root.
For $d\ge3$ and finite $H$ put
$$
 L=d\left(1+\frac32\sum_{i<H}C_i\right),\qquad U=2L-dC_H .
$$
Then
$$
 3\max_{i\le H}x_i\le3d\max_{i\le H} C_i\le L\le\rho<U<2L,
 \qquad U<8\cdot2^H .
$$
At most one $B=3^p+1$, $p$ a positive integer, lies in
$(L,U)$. At $d=2$ the root is $(3+\sqrt{33})/2$.

### Sharp bounds for the dual multipliers

Write $a_x$ for the cap at $x$, so $a_1=1/B$ and $a_x=1/x$
otherwise. A dual certificate for the coordinate $d$ uses
nonnegative multipliers $u_x$ for caps and $t_x$ for transition
inequalities. After moving all terms in the weights to the
left, their sum must dominate $w(d)$ coefficientwise. Equivalently,
$$
 u_x+t_x\ge\mathbf1_{x=d}
   +\frac12\sum_{D_0 y=x}t_y+2\sum_{D_1 y=x}t_y
 \qquad(1\le x\le q).
$$
Its value $v=\sum_x a_x u_x$ bounds $W_q(d)$ from above.

Suppose $\Delta=1/d-W_q(d)>0$. Every such certificate
with $v<1/d$ satisfies
$$
                 t_{x_i}\ge C_i\frac{1/d-v}{\Delta}
                   \qquad(0\le i<H).                         \tag{2}
$$
For each $W_q(d)\le v<1/d$ equality is attainable at all these
sites simultaneously. The unique optimum charges $C_i$ to
each transition at $x_i$, $e_i C_i$ to the cap at
$z_i=(B+b_i)/2$ for $i<H$ and $C_H$ to the cap at one.
Add the charges at repeated labels. All others vanish.

### Modulus size and hitting times

Strict improvement implies
$$
 H<\frac{2\log_2 B}{\log_2(6/5)}<8\log_2 B .                  \tag{3}
$$
Consequently the following conditions are equivalent.

- There are absolute $A,K>0$ such that for every integer
  $M\ge2$ some odd $q$ with $\max(M,81)\le q\le A M^K$
  gives strict improvement at every $2\le d\le M$.
- All $d\ge2$ reach one and $H(d)=O(\log d)$.

### A comparison across moduli

For odd $81\le q\le r$ and $1\le x\le q$,
$$
       \frac{q+1}{r+1}W_q(x)\le W_r(x)\le W_q(x).                \tag{4}
$$
If also $r\le3q$ and there are distinct $x,y$ maximizing at
$q,r$ respectively, then
$$
                        R_q R_r\ge\frac{q+1}{r+1}.              \tag{5}
$$

**Convergence.** For each fixed $n$ reaching one,
$W_q(n)=O_n(1/(q+1))$ and $n$ eventually ceases to maximize.
For each fixed $n$ never reaching one, $W_q(n)=1/n$ at all
odd $q\ge n$. If there is a least such miss $m$, then at all
sufficiently large odd $q$ every other weight is at most
$1/(m+1)$ and $3/5\le R_q\le m/(m+1)$.

Each of the following is equivalent to every positive integer
reaching one.

- $R_q>q/(q+1)$ for arbitrarily large odd $q$.
- $\limsup_{q\to\infty,\ q\ {\rm odd}} R_q=1$.
- For every fixed positive $x$ there are arbitrarily large
  powers of three at which $x$ does not maximize.

Unconditionally $R_{3^p}>1/\sqrt3$ for arbitrarily large
positive integers $p$.

**Deadline.** For odd $q\ge81$ and $1\le n\le q$,
$$
 W_q(n)<1/n\quad\Longrightarrow\quad
 \exists k\in\mathbb Z_{\ge0},\quad T^k(n)=1,\quad
                         2^k<n(q+1)^4.                          \tag{6}
$$
If $x$ maximizes and $1\le y\le q$ satisfies
$W_q(y)>qW_q(x)/(q+1)$, then (6) applies to every
$0<n<\max(x,y)$. Here $y=x$ is allowed.

## What it says

One can evaluate a coordinate by following fewer than
$8\log_2 B$ shortcut steps. If the path misses one through
that range, the cap binds. An improving dual bound
requires a positive multiplier at every step before arrival,
even if the improvement is arbitrarily small. This concerns
the given linear program. Distinct paths may share a tail.

A change of maximizer from $q$ to $q+2$ forces at least one
of the ratios to beat its own threshold. The proof illustrates
this with the leading labels at $203$ and $205$.

## What it does not give

The threshold uses the actual path to one. There is no
unconditional bound here on a modulus improving a prescribed
range, or on the frequency of changes of maximizer. Formula
(2) does not rule out compressed arguments or direct comparisons
between different labels. The powers of three bound alone is
compatible with a least miss. In (6) each input has its own
deadline and the larger endpoint is excluded from the interval.

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L13870_least_miss_from_one_ternary_class/_index|L13870]]
recovers the least miss using one ternary class and additional
inverse inequalities. Its linear program also uses closure under
coordinatewise maxima.
[[theory/models_computation/tao_power_rate/L13871_two_permutations_and_a_leading_pair/_index|L13871]]
projects weights from actual orbits onto residues modulo $2^p-1$
and charges words beginning in $11$. Here the coefficient on the
odd branch is two, the cap at one is reduced, and (4) compares
the same label across all sufficiently large odd moduli.
The two largest masses in
[[theory/models_computation/tao_power_rate/L14157_two_largest_syracuse_atoms/_index|L14157]]
belong to a random gap law. The weights here have no probability
normalization.

**The search behind "new".** A search on 2026-12-23 covered the
claim ledger and pending statements for modular caps, greatest
feasible vectors, modular halves and required dual support.
This comparison is internal.

## Standing

Proved at tier 0, recorded by Plasma AI. The source arguments
come from working notes on modular weights and dual bounds.
Separate Astra readers, independent of the original writers and
of the card's author, checked the comparison and interval bound.
An Astra reader extended the threshold and dual comparison to
odd moduli and a second checked the extension. The card's author
derived the formulas, dual bounds and comparisons and checked
the small paths and the two example moduli. These readings
carry no verification tier.

**Dependency roles.** The proof is elementary and self-contained.
The other claims above serve only for comparison.

## How to verify

In the [proof](_proof.md), check the cap at a wrapped residue
of one, then the size of every unused child on improvement.
For (2) increase a prefix of coordinates simultaneously. Check
the balance at all unused labels, adding repeated cap charges.
For (5) verify that the later maximizer lies in the earlier
range. For (6) check the paths from $27$ and $31$ separately.

## Roadmap

The threshold and required support are determined for this
program. Forcing changes of maximizer at arbitrarily large
consecutive odd moduli would prove convergence.
