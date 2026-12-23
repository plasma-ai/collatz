---
name: theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs
desc: |
  A graph of size O(ln X ln ln X) recovers all capped first
  entries to targets through K ln X with summed error o(1/ln X).
  Reducing caps near the targets is allowed. In a growing graph
  strictly partial decreases of clipping loss are rare at the
  specified even insertions. Full decreases remain uncontrolled.
tags: []
sources: []
id: L14325
statement: |
  On positive integers use T(2u)=u, T(2u+1)=3u+2. At cutoff D
  put h(x)=a/x on D<x<=2D. For 1<=v<=D set I(v)=sum_(Tx=v) h(x),
  h(v)=0 on targets S, h(v)=min(b_v,I(v)) elsewhere, using
  the greatest nonnegative solution. Write Q_D(a)=(I(v))_(v in S).
  For S={1} write E_D(a)=sum_(2<=v<=D) (I(v)-h(v)).
  (1) Let A_0 be the inverse square tail constant of L13779(a).
  With independent steps ln(3/2), -ln 2 of probabilities 3/4, 1/4,
  let p(s) be the probability of staying strictly positive
  forever starting at s, including time zero. Put
  beta_0=(A_0/2) integral_(0 to ln(3/2)) exp(s) p(s) ds,
  c=ln(4/3)/2. For integers X tending to infinity set N=ln X,
  H=ceil(N ln N). Uniformly over S contained in [1,KN] for
  fixed K>0 and common caps b_v=1/v reduced arbitrarily in
  [0,1/v] at v<=KN, the sum of absolute differences between
  Q_X(1) and Q_H(c/(beta_0 N)) is o(1/N). With S=[1,floor N]
  and b_v=1/v except b_v=0 at v<=H<Tv, the lower limit of
  N times that difference norm is positive.
  (2) For integers K tending to infinity take fixed c_0>0,
  1<=T_0=o(K), k=floor(log_2(K/T_0)/10), n=floor(k^(1/8)).
  Partition the consecutive i with K<2i<=2K into consecutive
  blocks of n, allowing a shorter last block. Choose 0<t<=T_0
  and finite caps b_v>=c_0/v separately per block, fixed on
  both sides of each comparison. For S={1} the number of
  H=2i in this range with i not 1 mod 3 and
  0<E_(H-1)(t/K)-E_H(t/K)<t/(2KH) is
  O_(c_0)(K/sqrt(ln ln k)) uniformly over the choices.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13779, L13897, L13901]
created: 2026-12-23T00:45:23Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs/_proof|_proof]]: A ternary density determines the mean loss at a small cap
input. Comparing time with height and removing initial
charges gives the entry vector. For even insertions, a
conditional separation of ternary lifts bounds time near
a common clipping threshold.

***

**A single choice of exterior supply recovers the whole vector
of first entries to small targets.** A second estimate controls
how often adding an even site decreases clipping loss by a
strict fraction of the supply removed.

## Statement

Use $T(2u)=u$, $T(2u+1)=3u+2$ on positive integers. At a
positive integer cutoff $D$, offer $h(x)=a/x$ on $D<x\le2D$
with $a>0$. At each $1\le v\le D$ put
$$
 I(v)=\sum_{Tx=v}h(x),\qquad
 h(v)=
 \begin{cases}
  0 & v\in S,\\
  \min(b_v,I(v)) & v\notin S.
 \end{cases}
$$
Here $S\subset[1,D]$ and all sets of sites are integer sets.
Use the greatest nonnegative solution. First entries are
$Q_D(a)=(I(v))_{v\in S}$, measured before any cap at a target.
For $S=\{1\}$ the clipping loss is
$$
 E_D(a)=\sum_{2\le v\le D}(I(v)-h(v)).
$$
This excludes both absorption at one and mass sent outside the
box. The target set and caps are implicit in the notation.

**First entries.** Let $A_0$ be the constant
$\lim_{u\to\infty}u^2 m\{R>u\}$ for the ternary density $R$
and Haar probability $m$ of L13779(a). Let $p(s)$ be the chance
that a walk from $s$ stays strictly positive at all dates,
including zero, with independent steps $\ln(3/2),-\ln2$ of
probabilities $3/4,1/4$ respectively. Put
$$
 c=\tfrac12\ln(4/3),\qquad
 \beta_0=\frac{A_0}{2}\int_0^{\ln(3/2)} e^s p(s)\,ds,\qquad
 A=c/\beta_0.
$$
For integers $X\to\infty$ take $N=\ln X$, $H=\lceil N\ln N\rceil$.
Fix $K>0$. Use $b_v=1/v$ except for arbitrary common
reductions to values in $[0,1/v]$ through $KN$. Uniformly
over those reductions and $S\subset[1,KN]$,
$$
               \|Q_X(1)-Q_H(A/N)\|_1=o(1/N),                 \tag{1}
$$
where the norm sums absolute values. If instead
$S=[1,\lfloor N\rfloor]$ and the only changes set $b_v=0$
on $v\le H<Tv$, the lower limit of $N$ times this norm is
positive.

**Even insertions.** Now let $K$ tend to infinity through
integers and fix $c_0>0$. Take $1\le T_0=o(K)$ and set
$$
 k=\left\lfloor\frac{\log_2(K/T_0)}{10}\right\rfloor,\qquad
 n=\lfloor k^{1/8}\rfloor .
$$
Partition the integers $i$ with $K<2i\le2K$ in order into
blocks of length $n$, allowing a shorter last block. For each
block choose any $0<t\le T_0$ and finite caps $b_v\ge c_0/v$.
Use that choice for both cutoffs in each comparison on the
block, with $S=\{1\}$. Uniformly over all these choices,
$$
 \#\left\{H=2i\in(K,2K]: i\not\equiv1\bmod3,\quad
  0<E_{H-1}(t/K)-E_H(t/K)<\frac{t}{2KH}\right\}
      \ll_{c_0}\frac{K}{\sqrt{\ln\ln k}}=o(K).                \tag{2}
$$

## What it says

In (1) the cutoff shrinks from $X$ to order $\ln X\ln\ln X$.
The caps on the common small sites can be chosen after the
target set is known. A path in the larger graph may leave
the small box repeatedly before entering a target. The proof
compares the supplies at its last site above $H$.

At an insertion in (2), $H$ has no odd parent. The old offer
from $H$ to $i$ is replaced by the offer from $2H$ passing
through $H$. Their difference is $t/(2KH)$. To count partial
decreases one must allow for *all* intervening insertions,
including those with an odd parent.

## What it does not give

The error in (1) gives no decision of exact saturation and
no effective threshold for a particular $X$. The estimate
in (2) permits full decreases. It gives no frequency for them
and does not allow new caps at every date. Neither assertion
excludes an extra cycle or an escape.

## What was on file and what is new

The reciprocal cost of a finite first-entry tree in L13909
depends on its leaf count. L14183 treats uncapped first entries
by time to a fixed finite target set. L14192 transports filtered
reciprocal masses by continuing exit labels. Here (1) retains
the nonlinear cap at every internal site and allows the targets
to move. L13744(b1) gives agreement of nearby paths at a common
time. In (2) the remaining issue after agreement is how often
one real interval, chosen after observing the block, contains
the cumulative changes of input.

## Standing

Proved, tier 0, recorded by Plasma AI. The statements and
arguments come from working notes on inverse trees and changes
of clipping loss. Two Astra readers independent of the writers
and the card author separately derived and challenged the two
arguments. The card author derived the normalization, graph
comparisons, counterexample and interval bound here. The four
inputs below are used at tier 0 without rederiving their proofs.
No independent verification record or formal proof is filed.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13779_sharp_ternary_density_tails_and_collision_growth/_index|L13779(a)]]
gives the ternary density, the integrable cross terms and the
tail constant.
[[theory/models_computation/tao_power_rate/L13901_harmonic_endpoint_sources/_index|L13901 (2), (4) to (6)]]
bounds changes of the periodic densities and gives a summable
error for their cutoff on integers.
[[theory/models_computation/tao_power_rate/L13897_odd_residues_after_a_shortcut_block/_index|L13897 (1) and (2)]]
removes prescribed trits in the linear iteration and after
the initial steps from the reduced boundary.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
makes the short forward paths agree outside a small exceptional
set of blocks in (2).

## How to verify

In the [[theory/models_computation/tao_power_rate/L14325_first_entries_and_losses_on_capped_graphs/_proof|proof]]
check the two expressions for the constant, the replacement of
successive losses by one early loss and both directions of the
time comparison. For (2) check the conditioning at the first
missing child, the choice of interval before averaging and the
sign of the change at each eligible insertion. All estimates
are analytic.

## Roadmap

Both comparisons hold on the stated inputs. Controlling the
number of full decreases would require more information on
where the input lies relative to the cap.
