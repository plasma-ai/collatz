---
name: theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections
desc: |
  Count joint records of endpoint, odd count and finite state
  on any translated interval of 2^k integers. A common rule can
  make bounded corrections at every step. The bounds control
  multiplicities without forcing a smaller partner for each start.
tags: []
sources: []
id: L14194
statement: |
  Use binary logs. Take integers k,B>=1, a nonempty finite state
  set S and one deterministic table f. Start one path from each
  y_0 in any interval of 2^k consecutive integers, with common
  initial date t_0, odd count C_0 and state z_0 in S. Put
  e_i=y_i mod 2 in {0,1}, (b_i,z_(i+1))=f(t_0+i,e_i,C_i,z_i),
  y_(i+1)=(3^e_i y_i+b_i)/2 and C_(i+1)=C_i+e_i. Require each
  output z_(i+1) in S and b_i integral of parity e_i with |b_i|<=B.
  Let M_u count starts with (y_n,C_n,z_n)=u. Set theta=log 3,
  p=1/theta, a=-p log p-(1-p)log(1-p), v=p log(p/(1-p)),
  rho=v/(a+v), F(k)=2^(ak)/(1+k)^(3/2), A=(1+B)|S|.
  At every integer n>=k ceil(log_(1/rho)(k+1)),
  (1) the number of u with M_u>0 is
  O(F(k) A^(v/a) (1+log A)^(3/(1-rho))) with an absolute constant,
  (2) sum_u min(s,M_u)=O_A(F(k) s^rho (1+log s)^(1-rho))
  uniformly for real s>=1, and
  (3) sum_u M_u^q=O_(A,q)(F(k)) for 0<q<1-rho.
  [map: shortcut T with bounded corrections on the integers]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T22:25:02Z
updated: 2026-12-22T22:29:46Z
---

# theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_proof|_proof]]: Group paths by date and multiplier drop. Restart each group
on shorter translated intervals and count the remaining words
by two centered walks. Optimize the cut for truncated counts.

[[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence/_index|evidence/]]: Check affine formulas, parity words, drop bins and image
diameters on translated intervals. Two starts show why a
common endpoint and count need not fix the next integer.

***

**One common rule can give a different correction schedule to
every start. Even then, at a common late date the number of joint
records is $O_A(2^{ak}/(1+k)^{3/2})$ on every interval of $2^k$
consecutive integers.**

## Statement

Use binary logarithms. Take integers $k,B\ge1$, a finite nonempty
state set $\mathcal S$ and a deterministic table $f$. Start one path
from each integer $y_0$ in any interval of $2^k$ consecutive integers.
Use a common initial date $t_0$, initial odd count $C_0$ and initial
state $z_0\in\mathcal S$. At each step put
$$
 e_i=y_i\bmod2\in\{0,1\},\qquad
 (b_i,z_{i+1})=f(t_0+i,e_i,C_i,z_i),
$$
$$
 y_{i+1}=\frac{3^{e_i}y_i+b_i}{2},\qquad C_{i+1}=C_i+e_i .
$$
The same table applies to all starts. Its outputs satisfy
$z_{i+1}\in\mathcal S$, $b_i\in\mathbb Z$, $b_i\equiv e_i\bmod2$
and $|b_i|\le B$. There is no sign restriction on $y_i$ or bound on
the translation of the interval.

Let $M_u$ count the starts giving record $u=(y_n,C_n,z_n)$ after
$n$ steps. Write
$$
 \theta=\log 3,\qquad p=1/\theta,\qquad
 a=-p\log p-(1-p)\log(1-p),\qquad v=p\log\frac p{1-p},
$$
$$
 \rho=\frac v{a+v},\qquad F(m)=\frac{2^{am}}{(1+m)^{3/2}},
 \qquad A=(1+B)|\mathcal S| .
$$
For every integer $n\ge k j_0$ with
$j_0=\lceil\log_{1/\rho}(k+1)\rceil$ the following bounds hold.
The constant in (1) is absolute.
$$
 \#\{u\mid M_u>0\}\ll
 F(k)A^{v/a}(1+\log A)^{3/(1-\rho)} .                           \tag{1}
$$
Uniformly for real $s\ge1$,
$$
 \sum_u\min(s,M_u)\ll_A F(k)s^\rho(1+\log s)^{1-\rho}.          \tag{2}
$$
For $0<q<1-\rho$,
$$
                         \sum_u M_u^q\ll_{A,q} F(k).             \tag{3}
$$
Since $\rho<1/2$, the duration $k\lceil\log(k+1)\rceil$ also suffices.

## What it says

Every start whose record has multiplicity at most $s$ contributes
one to the sum in (2). Thus (2) also bounds the number of such starts.

For the shortcut $T(2v)=v$, $T(2v+1)=3v+2$, write the step as
$y_{i+1}=T(y_i)+c_i$ with $c_i=(b_i-e_i)/2$. For example take
$t_0=0$, $C_0=7$, $z_0=2$, $\mathcal S=\{0,1,2\}$ and
$$
 b_i=2+e_i(3+2((i+C_i+z_i)\bmod3)),\qquad
 z_{i+1}=(i+2z_i+e_i+C_i)\bmod3 .
$$
Here $B=9$. Each $c_i$ is one on even departures and one of
$2,3,4$ on odd departures. The correction therefore reveals the bit.
All $2^k$ parity words occur in the first $k$ steps by the
[[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_proof|word bijection in Section 1]],
so there are $2^k$ different schedules with no zero corrections.

The state can be essential for continuing a record. Change only
the update to $z_{i+1}=(i+z_i+e_i+C_i)\bmod3$. Starts $4$ and $9$
then give records $(9,8,0)$ and $(9,8,1)$ at date two. Their next
integers are $17$ and $18$.

## What it does not give

A multiplicity estimate need not supply a smaller positive visitor
for a specified start. Every other positive start meeting a least
counterexample for $T$ would have to be larger. In fact, for $n>k$
the uncorrected start $x=2^n-1$ has a singleton record at date $n$
on the interval of $2^k$ integers ending at $x$. Its first $n$
departures are odd. For $0<y<x$ and $0\le i\le j\le n$,
$$
 T^i y+1\le(3/2)^i(y+1)<(3/2)^j(x+1)=T^j x+1 .
$$
This varies $x$ with $n$ and permits at most $j$ steps for the visitor.
Induction could use a visitor of any duration or odd count.

A changed odd rule gives a fixed example. Keep $b_i=0$ on even
departures. Prescribe the odd offsets by following the path from
$3$, choosing $+1$ at $3\bmod4$ and $-1$ at $1\bmod4$, then use
that sequence of odd offsets by date for every start. Each step on
the reference path keeps it odd and multiplies it by at least $4/3$.
The smaller positive starts stay in $\{1,2\}$. On every interval
of $2^k$ starts containing $3$ its record is unique at every $n\ge k$,
since only the all-odd word can give the full odd count. This is a
different map from $T$.

## Comparison

[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769 (a1)]]
gives the order $F(k)$ for words with no multiplier drop.
[[theory/g2_divergence/L14039_signed_sources_and_odd_count_jumps/_index|L14039]]
bounds the number of sites through $2^k$ on one shortcut escape
by $O(F(k))$. Here the starts fill a translated interval and paths
can merge.

[[theory/g2_divergence/L14043_relative_descent_on_translated_intervals/_index|L14043]]
bounds the $0.90679804$ moment of endpoint and count multiplicities
by $O_\epsilon(2^{(0.90679804+\epsilon)k})$ in $O_\epsilon(k)$
steps on translated intervals. It counts start and schedule pairs
from small families of sparse schedules.
[[theory/g2_divergence/L14044_joint_records_with_sparse_corrections/_index|L14044]]
allows several affine inputs, sparse corrections and marked sites.
[[theory/g2_divergence/L14045_entropy_of_scheduled_affine_inputs/_index|L14045]]
studies entropy with a sublinear budget of scheduled additions.
[[theory/g2_divergence/L14098_fewer_images_by_changing_pair_order/_index|L14098]]
gives an image exponent below $0.906311$ for positive paths with
a common schedule of small logarithmic cost. In the three-state
example every step costs at least one bit in $\log(1+|c_i|)$.
Splitting by schedule would already separate all starts.
The bounds here permit those corrections and count one path per
start, retaining the state.

## Standing

Proved at tier 0, recorded by Plasma AI. The statement and argument
come from working notes on common correction rules. A separate
Astra reading, independent of the writer of the argument and the
author of this card, checked the cut estimates, the iteration,
the truncation at the same deadline and the finite arithmetic.
The author derived all three bounds here, including the walk
estimate, and reran the examples. No independent verification
record or formal proof is filed.

**Dependency roles.** The argument is elementary and self-contained.
The six claims above serve only for comparison.

## How to verify

In the [[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/_proof|proof]],
check the common multiplier at a cut, the lower endpoint of the
sum over terminal heights in Section 3 and the bound one block
before $j_0$ in Section 4. From the repository root run

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence/main.py
~~~

The [[theory/g2_divergence/L14194_joint_multiplicities_with_bounded_corrections/evidence/_index|integer replay]]
checks the affine formula, word counts, drop bins, diameters and
examples. The estimates for arbitrary widths use the proof.

## Roadmap

All three bounds hold at the same deadline. A smaller positive
visitor for each individual start above one under $T$ would
require a further argument.
