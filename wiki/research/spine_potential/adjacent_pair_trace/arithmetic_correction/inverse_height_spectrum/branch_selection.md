---
name: research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/branch_selection
title: Original-source inverse budgets and branch selection
desc: Exact backward budget, all-length finite failures of one- and two-branch selection, fixed-modulus obstruction, and the remaining adaptive source-conditioned gain.
tags: []
sources: []
created: 2026-10-26T23:25:00Z
updated: 2026-10-26T23:25:00Z
---

# Original-source inverse budgets and branch selection

***

This attempt attacks the improving-predecessor step of the
[[research/spine_potential/adjacent_pair_trace/arithmetic_correction/inverse_height_spectrum/_index|minimum-completion sketch]].
All results below are author-recorded. The two greedy repairs are false,
and a fixed-residue repair has a proved obstruction. The adaptive budget is
exact but has no universal gain supplier. No whole-conjecture or pillar link
is closed by these results.

## The consumer and its exact budget

Assume a divergent positive source exists. The retained finite reciprocal
bound and attained minimum give a source $n_*$ with least completion $L_*$.
At its actual endpoint $y_t$, write $A_t=3^{O_t}/2^t$. Every positive
integer predecessor head of clock $k$ has completion $A_tL_*/k$, so
$k\le A_t$. Conversely, one actual head with $k>A_t$ contradicts
minimality. Together with nontrivial-cycle exclusion, that would prove C.
The universal contradiction supplier is no-divergence-equivalent; its
proposed tool here is adaptive inverse selection with a paid positive-source
budget, not a claimed weaker keystone.

Starting backward from an endpoint $y$, keep the current positive integer
$z$, the clock $k$ of the already constructed word from $z$ to $y$, and

$$
P=k(z+1).
$$

Initially $(z,k,P)=(y,1,y+1)$. The actual inverse operations are

$$
\begin{array}{c|c|c|c}
 &z'&k'&P'\\ \hline
\text{even}&2z&k/2&P-k/2\\
\text{odd, if }z\equiv2\pmod3&(2z-1)/3&3k/2&P.
\end{array}                                                    \tag{1}
$$

Both rows retain positive integer sources and literal parity. Along a
backward construction,

$$
P=y+1-\sum_{\text{inverse even edges}}k_{\rm before}/2,
\qquad k\le P/2.                                               \tag{2}
$$

Thus $P/2\le a$ safely prunes a branch when searching for a **strict** gain
$k>a$: every continuation has no larger $P$ and source at least one.
Searching also for a smaller tied source needs a separate equality check.
A successful head has $m<y/a$ by positive carry. At an actual minimizing
endpoint, this source bound is below $L_*$. Its normalized initial budget is
$(y_t+1)/A_t\to L_*$.

The decreasing budget does not force a gain. Even at $y=31,a=9/8$ it has
strict slack $P/2=16>a$, while the all-length maximum is exactly $9/8$.
Here $27\to41\to62\to31$ is globally optimal. The complete certificate
for every pre-descent prefix of 27 is retained by
[[theory/spine_potential/L1544_inverse_conductor_obstructions/_index|the capped-conductor analysis]].
The always-legal all-even inverse branch also has finite total payment and
clock tending to zero. A finite payment bound alone cannot force a successful
choice.

Nor may an intermediate inverse value above the eventual source budget be
pruned: the successful word below starts its reverse traversal at
$767\to1534\to3068$ before reaching source 447. The eventual source bound
is not an intermediate-state bound.

## Greedy last-odd branches fail with optimal continuation allowed

For $3\nmid y$, the possible last odd inputs are

$$
z_k=\frac{2^{k+1}y-1}{3},\qquad
b_k(y)=\frac3{2^{k+1}}\kappa(z_k),                              \tag{3}
$$

where $k$ is even if $y=2$ modulo three, and odd if $y=1$ modulo three.
The final word segment is one odd edge followed by $k$ even edges. Every
nonempty word containing an odd edge has this form at its end, so
$\kappa(y)=\max(1,\sup_k b_k(y))$. The 1 also covers all-even heads.
This comparison gives each proposed branch its unrestricted optimal earlier
history; the failures are not artifacts of a shallow search within a branch.

At $y=767$, the shortest branch has $z_0=511$ and $\kappa(511)=1$,
so $b_0=3/2$. This $z_0$ is a unit modulo three, so the rule that skips
multiples of three also selects it. But source 447 follows the actual word

```text
11111101110010111100100
```

of length 23 and odd count 15 to 767. Its clock is
$3^{15}/2^{23}>3/2$. Its last odd input is $z_2=2045$.
All prefixes of both this head and the one-step head $511\to767$ are
noncontracting. Thus the failure occurs inside the intended finite domain.
The complete finite-source calculation gives
$\kappa(767)=3^{15}/2^{23}$, attained from 447.

The repair that keeps the **two** shortest admissible $k$ also fails.
At $y=3371$ they give $z_0=2247$ and $z_2=8989$, both of maximum clock
one. Their best clocks are $3/2$ and $3/8$. Source 1819 instead reaches
3371 in 53 steps with 34 odd inputs and every prefix clock at least one.
Its last odd input is $z_4=35957$, and its clock is
$3^{34}/2^{53}>3/2$.

The maxima used here are all-length certificates. Any improving head into
an endpoint $x$ with clock at least one has source at most $x$. The
[evidence](evidence/_index.md) runs all sources through 8989 until they enter
$1,2$, and checks every hit at the listed endpoints. After entry into $1,2$
none of those endpoints can recur. This exhausts every possible improving
source, not just words of a bounded inverse length. It establishes no
asymptotic statement about three or more branches.

## Fixed arithmetic state does not select the best edge

[[theory/spine_potential/L1552_no_fixed_modulus_inverse_selector/_index|L1552]]
refutes a different repair: choosing the first inverse edge from the endpoint
modulo an arbitrarily large but fixed modulus. At 5 the maximizing edge is
uniquely odd. Every residue class $5$ modulo $M$ also contains arbitrarily
large actual endpoints $y=5$ modulo nine with $\kappa(y)>3/2$. Their odd
predecessors are multiples of three and have maximum clock one; their
maximizing edge is therefore even.

The construction uses $1^p0^r$ from $m=2^pa-1$, with all congruences paid.
It is compatible with binary as well as ternary residue requirements. It
refutes only a fixed-modulus rule with no value exceptions, not an automatic
relation reading the entire integer, or an eventual selector outside a
separately treated finite core. Varying endpoints in its construction do not
supply a gain on one fixed minimizing orbit.

A simple positive calibration has fixed $r=4$ and $p=4j$, $j\ge2$:

$$
m=2^p-1,
\qquad n=\frac{3^p-9}{24},
\qquad y=\frac{3^p-1}{16}=T(n).                              \tag{4}
$$

The head $1^p0^4$ from $m$ reaches $y$ with clock
$3^p/2^{p+4}>3/2$. Both heads are noncontracting, and $0<m<n$.
Indeed $(3/2)^8>24$, and the inequality strengthens with $p$.
Thus (4) excludes its sources from a least counterexample to C as well as
from a minimum-completion divergent source. It leaves all other sources
uncovered; it is not a reason to expect a fixed positive source to realize
arbitrarily many of these words.

## The bounded-source limit of few-run replacements

Let an actual head start at $m\le L$ and contain $R$ maximal nonempty odd
runs. Put $\alpha=\log_2 3>1$. An odd run of length $d$ starts with a
positive integer $u=x+1$ divisible by $2^d$, so $2^d\le u$, and ends with
shifted value $(3/2)^d u\le u^\alpha$. Even steps decrease the shifted
value. After $i$ odd runs it is therefore at most
$(m+1)^{\alpha^i}$. Summing the run-length bounds gives

$$
O\le\frac{\alpha^R-1}{\alpha-1}\log_2(m+1),
\qquad k\le(3/2)^O\le(m+1)^{\alpha^R-1}.                    \tag{5}
$$

In particular a head with $k>A_t>1$ and source below $L$ needs

$$
R>\log_\alpha\!\left(1+\frac{\log A_t}{\log(L+1)}\right).    \tag{6}
$$

On a divergent finite-completion source $A_t\to\infty$. No fixed bound on
$R$ can supply gains at arbitrarily late endpoints. This does not rule out
an early gain, or a selector with unbounded run count. It explains why the
large clocks of (4), whose sources grow with $p$, cannot be inserted into a
fixed bounded source pool without an additional construction.

## Tested adaptive repair and exact remaining gap

A breadth-first inverse search retaining both edges and applying (2) finds
447 at depth 23 for endpoint 767 and threshold $3/2$. The complete search
through depth 28 at endpoint 31 finds no gain over $9/8$, consistent with
its all-length certificate. In these two tests the bound (2) prunes no
visited branch. It restores the missed branch, but has not made the
unbounded selection problem easier by itself.

[GAP S] On an actual minimum-completion divergent orbit, select a finite
legal backward path at some actual endpoint whose clock exceeds $A_t$,
allowing unbounded branch and run complexity while preserving its one
positive source. Enumerating all paths is complete **if** a gain exists;
it proves no existence or terminating horizon. The tested greedy,
fixed-residue and bounded-run substitutes do not discharge that gap.

The next construction must use information absent from those substitutes:
the original source, its full incoming conductor, and the comparison of
possible bounded sources over their actual futures. The complete-source
budget and the known
[[theory/models_computation/pair_trace/L6016_shifted_completion_comparison/_index|completion-barrier comparisons]]
are available for that selection. A universal terminating comparison is not
supplied. The useful failure is the rejection of the concrete greedy and
fixed-modulus links; no claim is made that the main no-divergence gap has
become easier.

## Controls

For $3x-1$, positive cycles such as $5,7,10$ have unbounded incoming clocks,
so the attained-maximum premise fails. In the shifted variable $x-1$, an
inverse even edge also **adds** to the budget instead of subtracting.

For $5x+1$, the shifted integer is $3x+1$ and the same budget algebra holds,
with the odd clock factor $5/2$. The analogous finite branch contrast is
$\kappa_5(13)=5/2$, uniquely from 5, versus the actual word $1^80^4$ from
85 to 8138, of clock $5^8/2^{12}>5/2$. The odd predecessor of 8138 is
3255, a multiple of five with maximum clock one. Thus neither the budget
nor this kind of branch obstruction is a convergence mechanism specific to
three. The full no-divergence consumer retains its ternary reciprocal input.
