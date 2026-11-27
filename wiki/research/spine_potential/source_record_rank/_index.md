---
name: research/spine_potential/source_record_rank
desc: "Original-source record cuts, fixed-signature obstructions and the remaining source-conditioned stopping construction."
tags: []
sources: []
created: 2026-10-27T15:48:00Z
updated: 2026-10-27T17:07:11Z
---

# research/spine_potential/source_record_rank

[[research/spine_potential/_index|..]]

[[research/spine_potential/source_record_rank/evidence/_index|evidence/]]: Retained ordinary trajectories, arithmetic shadow sources and a deterministic exact checker for finite source-rank certificates.

***

The target is that every positive integer reaches one. A bounded positive
orbit enters a cycle; an unbounded orbit has no repeats and tends to infinity.
Thus excluding divergence and excluding nontrivial positive cycles suffices.
The cycle statement remains a separate open input. This approach addresses
no divergence through an exact original-source record label.

## The complete consumer and its open input

Let $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. Write
$n+1=2^d q$ with $q$ odd and put $J(n)=2^d q^9$. Let $S(n)$ be
the first actual orbit value above $n$, or zero at a repeat before exit.
Let $R(z)$ be the least $J(y)$ of a source having $z$ as a running
record, with the initial value included. The exact recurrence is

$$
R(z)=\min\bigl(J(z),\min_{n<z,\ S(n)=z}R(n)\bigr).
$$

[[theory/spine_potential/L1561_original_source_record_cuts/_index|L1561 proves this finite recurrence and the cut criterion]]
without a reciprocal premise. Every source label is attained by one
ordinary positive integer. Infinite record paths have an eventually constant
label with a single source witnessing the tail, but their exclusion is open.

**[GAP 1]** Construct, for each finite pool $P_B=\{y:J(y)\le B\}$,
a bound $N$ containing the pool with no edge $n\le N<S(n)$ carrying
$R(n)\le B$. This is equivalent to no divergence. The equivalence is
a useful reformulation, not a weaker keystone. The concrete tools acting on
it are the triangular minimum recurrence, exact finite exits, and finite
source-cohort certificates. **[GAP 2]** Exclude nontrivial positive cycles.
Together these inputs imply the target; neither is supplied here.

For a supplied empty cut, L1561 constructs a globally proper integer
function $W_B(n)=n+N+f(n\bmod M)$ with fixed finite table and $M>N$,
strictly decreasing on that cohort's actual record paths. A total constructor
for all cohorts is still GAP 1. Computing a table after completing every
source orbit does not prove the program always terminates.

The first two table certificates cover $B=32,65536$, with respective
complete peaks 4616 and 43046720. Their 29 and 168 record vertices and
all original source trajectories are retained in the
[[research/spine_potential/source_record_rank/evidence/_index|exact evidence]].
They are finite examples of the intended object, not asymptotic evidence.
Source 31 already shows why strict drop of $R$ is insufficient: its complete
nonzero record path carries the constant label 32 and ends at the cemetery.
A valid stopping rule must allow finite closure as well as a smaller-label
merger.

## Why a fixed birth sum asks for additional information

The source-minimum operator differs from the nonnegative energy recurrence
$E(z)=2^{-z}+\sum_{n<z,S(n)=z}\kappa_n^2 E(n)$, where $\kappa_n$
is the full first-exit multiplier. The proposed uniform boundary in
[[theory/models_computation/pair_trace/L7810_exponential_record_boundary/_index|L7810 supplies a sufficient no-divergence input]]
using its stated reciprocal premise; it remains open.

Let $B_y$ be the supremum of squared multipliers at the records of $y$,
including one at the initial record. For positive $\lambda$ define
$E_\lambda(z)=\sum_{y\text{ having record }z}2^{-\lambda y}h_z(y)^2$.
Nonnegative terms give

$$
2^{-\lambda y}B_y\le\sup_z E_\lambda(z)
\le\sum_y2^{-\lambda y}B_y.
$$

If every orbit is bounded and
$\alpha=\limsup_{y\to\infty}y^{-1}\log_2 B_y$, the upper series
converges for $\lambda>\alpha$ and the supremum is infinite for
$0<\lambda<\alpha$. The boundary case is undecided. This calculation
isolates the quantitative requirement of a prescribed exponential birth;
it does not prove logical strictness of L7810 against no divergence.
The minimum recurrence avoids that prescribed summability requirement.

## Repeated blocks and an exact replenishment failure

The affine displacement is the same one used in
[[theory/models_computation/L7704_affine_block_core_budget/_index|L7704's exact fixed-block ternary-core rank]]; the binary-budget calculation is rederived here.
For a nonempty literal word $w$ of length $\ell$ and $p$ odd inputs,
write $T_w(x)=(a x+b)/D$ with $a=3^p$ and $D=2^\ell$.
Its displacement $\delta_w(x)=(a-D)x+b$ satisfies
$\delta_w(T_w x)=(a/D)\delta_w(x)$. When it is nonzero, the
maximum number of complete literal repetitions is exactly
$\lfloor v_2(\delta_w(x))/\ell\rfloor$. Indeed each repetition
loses $\ell$ digits, while enough initial divisibility makes the repeated
affine endpoint integral; endpoint integrality forces all shortcut parities.
For an expanding word $a>D$ and positive $x$, the displacement is positive.
This excludes an infinite fixed expanding word on one positive integer,
but finite alphabets need not have periodic itineraries.

The native first-record blocks $A=1$ and $B=011$ have maps
$(3x+1)/2$ and $(9x+10)/8$, and domains odd $x$ and $x=6\pmod8$.
For $r\ge1$ and positive $q=1\pmod4$, set $n=2^{3r+1}q-7$.
The first A edge has $v_2(n+1)=1$ and ends at $3\,2^{3r}q-10$,
with $B$ displacement valuation $3r$. The next $r$ B edges are literal
records, ending at $3\,9^r q-10$. The following A run has one letter
and gives new B displacement

$$
z+10=\frac92(9^r q-1).
$$

Thus one switch with bounded relative size increase replenishes an
arbitrarily large binary budget. A fixed charge per switch, or a charge
bounded by its logarithmic relative size increase, is false. For $q=1$
the new budget is only $2+v_2(r)$, by elementary lifting. But for any
positive $r,s$ the congruence
$q=(1+2^{3s+1})9^{-r}\pmod{2^{3s+2}}$ gives exactly $s$ further
B edges. The changing ordinary unit pays the new precision. None of these
finite changing-source constructions is an infinite positive orbit.

## Precharging inverse centers leaves a primitive-height cost

If a preceding word has data $(a,D,b)$, terminal center $c$ pulls back to
$c_u=(b+cD)/a$, and
$v_2(ax+b+cD)=\ell+v_2(T_u(x)+c)$. For the two blocks the maps on
centers are $f_A(c)=(2c+1)/3$ and $f_B(c)=(8c+10)/9$.
They preserve $[1,10]$, while $f_A^d(10)=1+9(2/3)^d$ gives infinitely
many different centers. A finite precharge list does not cover them.

The only integral centers reachable from 1 or 10 are $\{1,2,5,7,10\}$:
A fixes 1 and maps $10\to7\to5$; B fixes 10 and maps $1\to2$.
All other outgoing edges are nonintegral. Once the reduced denominator
is $3^h$ with $h>0$, A increases $h$ by one and B by two, with no
cancellation. This finite state calculation proves the complete assertion.
For a reduced center $b'/3^h$ the elementary source bound gives only

$$
v_2(3^h x+b')\le\log_2\bigl(3^h(x+10)\bigr).
$$

The price $h\log_2 3$ grows with odd work. It cannot be silently
replaced by a constant depending only on the original source.

Nor does common content in the two-center bank pay this price. Its rows
are $aX+b+D$ and $aX+b+10D$. Their common coefficient content divides
$\gcd(a,9D)$, hence divides nine. Subtraction leaves $9D$; after
primitive common division its binary valuation is $\ell$ and its
height at least $2^\ell$. This constant row has no positive
precision-minus-height surplus. Moving coefficients, larger banks and
source-conditioned relations remain outside this exact failure.

## The fixed-signature obstruction and the surviving repair

[[theory/spine_potential/L1562_fixed_arithmetic_signature_obstruction/_index|L1562 excludes the proposed global scalar closure]]
$W(n)=H(n)+F(\Phi(n))$ for strictly increasing real $H$, arbitrary
real-valued $F$, and any fixed finite signature of polynomial valuations
and residues. Its proof selects $A^dB$ with a negative rational center
away from the finitely many polynomial roots and uses finite CRT
neighborhoods to preserve the signature along an arbitrarily long ordinary
positive record path. Both the actual source and every literal guard are
retained. The source may change with the requested finite length.

This is the same finite-chain mechanism as
[[theory/models_computation/L7705_finite_colour_core_obstruction/_index|L7705's affine ternary/finite-colour obstruction]],
with polynomial and finite-prime features and a different monotonicity scope.
It does not introduce a new stopping mechanism.

The theorem does not cover source-cohort monotonicity, whole-word data,
or an additional source-rank label. Its scope differs from
[[theory/models_computation/pair_trace/L7759_linear_valuation_corrector_obstruction/_index|the linear time-dependent valuation-corrector obstruction]].
Adding fixed features cannot fix this particular global scalar construction.
The cohort table from L1561 survives because it is required to decrease
only on paths belonging to its original finite cohort. Its universal
constructor remains GAP 1.

The exact unresolved case is an infinite constant-label record path with
uncontrolled switching. A fixed finite alphabet eventually contains only
homogeneously expanding words, since any particular contracting first-record
word is legal as a record only below its finite positive fixed point.
Yet arbitrary switching is not controlled by fixed-word budgets. Unbounded
word complexity also permits carry-only records such as $386\to395$,
so a fixed alphabet cannot be assumed. The source-minimum recurrence
covers both cases and proves neither away.

The next useful input is an arithmetic bound on the boundary reachable
from a fixed cohort, with every earlier admission and primitive coefficient
price retained. Merely enlarging a source-independent local signature is
ruled out at the stated scope. No general bound of the required kind is
proved here.

For $3x-1$ a record path may stop on a nontrivial positive cycle; cycle
exclusion remains separate. The native 011 guard does not transfer to either
$3x-1$ or $5x+1$. These controls explain why the finite word algebra is
not, by itself, a proof of the target. No rational, 2-adic or density
realizer substitutes for an original positive integer in the retained
consumer or certificates.
