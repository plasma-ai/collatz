---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order
desc: "Eligible valuations, fixed-core clocks, and the full reversal-unit conductor condition for the constant-height ordinary-source residual."
tags: []
sources: []
created: 2026-10-26T20:22:00Z
updated: 2026-10-27T11:57:28Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/controls|controls]]: Changed-forcing equations, actual cycle controls, and the ordinary-sum integrality boundary.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/evidence/_index|evidence/]]: Complete finite seed-return comparisons and exact countercontrols for proposed replacements.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/failures|failures]]: Exact failures of size, primitive-width, gain-only and denominator-only substitutes, with the hypotheses a repair must retain.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/_index|full_conductor/]]: One exact ordinary kernel conductor, exponentially many variable columns in repeated sums, and the actual-source cancellation gaps.

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/_index|source_clocks/]]: Joint excursion clocks, their local obstructions, and the full positive reversal-unit kernel left by ordinary closure.

***

The target is the absence of a globally least primitive nontrivial positive
ordinary $3x+1$ cycle with $K=2t$, $A=2a$, constant absolute
half-window height $H\ge21$, and

$$D=2^a-3^t>0,\quad M=2^a+3^t,\quad
\gcd(2^H+1,D)>1,\quad \gcd(2^H-1,M)>3.$$

Call this guarded exclusion $E_{\min}$. It is a barrier target inside
the constant-height part of the even-even cycle argument. Even together
with the complementary changing-height exclusion, it covers only globally
least primitive even-even countercycles. The odd-gcd and coprime primitive
cases remain open. No classification as strictly weaker than the full
no-cycle theorem is asserted.

## End-to-end sketch

Write $B=2^H$, $c=B-1$, and $n_H=c/3^{\nu_3(c)}$.
In the oriented half-pair let $W=l-B\sigma$ and $S=l+B\sigma$.
The held half-conductor equations are

$$2^\alpha W'=\varepsilon(3W-c),\qquad
2^\alpha S'=3S+B+1.$$

Here all $\alpha\ge1$, and **only a reversal**, $\varepsilon=-1$,
requires $\alpha>H$. The original inverse phases
$l=(S+W)/2$ and $\sigma=(S-W)/(2B)$ must be positive odd integers.
Their primitive rank is the original source rank, not the length of
an abstract difference walk. These equations are supplied by
[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|the half-conductor split]].

1. The actual reduced denominator $d=\operatorname{den}(W/c)$ is
   odd, prime to three, and divides both $c$ and $M$. Antiperiodicity
   supplies an odd positive crossing seed $v$ with $0<3v<d$, so $d>3$.
2. At a normal crossing the next magnitude is
   $\operatorname{oddpart}(d-3v)$. While the signed state remains
   negative, its magnitude follows $T_d(Y)=\operatorname{oddpart}(3Y+d)$.
3. [[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|The ordinary small-return theorem]]
   forces some reversal output $s$ with $3s\ge d$. This is the
   ordinary-integrality step: if every reversal output were a small
   seed, a phase of the one positive integer source would strictly decrease.
4. [[theory/g0_cycles/L2017_first_large_event_valuation/_index|The first-large-event theorem]]
   puts the first such event in the union $S(d)$ of seed-generated
   normal orbits. Therefore $H<\Lambda(d)$.
5. [[theory/g0_cycles/L2330_height_modulus_valuation_reduction/_index|Odd scaling gives]]
   $H<\Lambda(d)\le\Lambda(n_H)$. This step needs no finite-orbit
   hypothesis and no sum-gcd guard.
6. **[GAP U]** Prove [[theory/g0_cycles/L2336_uniform_height_valuation_bound/_index|the uniform bound]]
   $\Lambda(n_H)\le H$. Equivalently prove
   $\Lambda(d)\le\operatorname{ord}_d(2)$ for every odd $d>3$
   prime to three. This contradicts step 5 and proves $E_{\min}$.
7. A sufficient, stronger route is **[GAP SD]**: each event of
   valuation $\ell>H$ in the normal excursion from seed $v$ has
   output $s\le v$. Then $3s<d$, proving U. This is
   [[theory/g0_cycles/L2332_seed_return_comparison/_index|the open seed-return comparison]].
8. A source-conditioned alternative is **[GAP SUM]**: exclude the complete
   reversal-unit kernel divisibility and its propagated grid congruence on
   the actual difference grid of the guarded primitive source.
   [[theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_index|The exact closed-return criterion]]
   supplies this interface, not its exclusion. It retains both complete
   conductors and still requires the original source rank and guards.

The new reductions use neither L328 nor global minimality. They do not
remove any qualifications from held consumers of the target.

## What the first tests decide

[[theory/g0_cycles/L2331_finite_joint_valuation_order/_index|The complete joint denominator/order census]]
verifies both $\Lambda(d)\le h_{\rm prop}(d)$ and the stronger
order bound for every odd $5\le d\le100000$ prime to three.
There is no counterexample in this domain. The exact named rows include
$3949,4933,26777$. Complete height-modulus closures give
$\Lambda(n_H)\le H$ for $1\le H\le38$. The guarded
$616318177$ denominator has $\Lambda=17$ and order $37$;
it is excluded at every admissible height. The full height-$37$
modulus has $\Lambda=23$.

Combining these finite height results with the recorded
[[theory/g0_cycles/L2007_reduced_twisted_graph_height_exclusion/_index|height exclusions at 39 and 43]]
leaves $H\ge40$, $H\ne43$ in the guarded residual, at the existing
author standing. A finite extension of that cutoff is not the uniform gap.

The weaker proper-divisor inequality remains a valid alternative split:
it removes proper divisors, including every actual divisor at even heights.
At odd heights the full divisor can remain. Scaling monotonicity alone
does not upgrade this weaker inequality to U; L2336 gives an exact
abstract countermodel to that implication. If an eligible high event
survives, a source-conditioned replacement must exclude the full ordinary
sum lifts through it, with all inverse phases and original rank retained.

The complete finite SD test covers every height through $31$, using
ascending seeds and certified tail merging. It is supported by the local
evidence driver. At height $31$, seed $1$ returns with output $1$:
strict descent is false, while SD survives.

## The core left by the tail theorem

[[theory/g0_cycles/L2333_fixed_core_tail_certificate/_index|The fixed-prefix cylinder theorem]]
expresses each high excursion using a positive odd integer $J$:

$$2^H J=3^m v+R,\qquad
R-J=2^{P+\ell-H}s,\qquad J\equiv R\pmod{2^{P+1}}.$$

A failed seed comparison requires
$R<2^H J<R+3^m s$; therefore
$2^H<R(1+3^m/2^{P+1})$. This is a finite all-height test for
each fixed prefix, not a height bound uniform in prefixes.

For a fixed core $\gamma$ followed by arbitrarily many normal ones,
pulling the minus-map fixed point $1$ backwards through $\gamma$
gives a rational reference $p/d$, with unreduced $d=3^{|\gamma|}$.
Retaining this denominator yields

$$\nu_2((2^H-1)p-dv)=P+1.$$

This has the same rational-reference clock form as
[[theory/g0_cycles/L2062_constant_height_positive_integer_entry/_index|the terminal-shadow entry criterion]].
That result retains a reduced reference denominator for ordinary source
blocks; L2333 derives the unreduced fixed-core version directly for all
crossing excursions. This is a connection of mechanisms, not an assumption
that either local criterion supplies ordinary-source closure.

The two cases $P+1<H$ and $P+1\ge H$ give explicit finite bounds
on every possible failed return. Thus an entire unbounded ones tail
can be removed for each fixed core. [[theory/g0_cycles/L2334_uniform_seed_return_families/_index|The 1052 exact applications]]
prove SD when all nonunit normal letters occur in the first five places
and are at most four, or when the sole normal two occurs within the
first $33$ places. Additional uniform families include all prefixes
from the positive minus cycles through $1,5,17$, all normal letters
at least two, and the full-numerator class $R<3^m$.

The missing supplier is now explicit: exclude the bad cylinders uniformly
as the core varies, or show that an actual ordinary source has a covered
core. The height-$31$ difference word is outside the small-reference
families; any source-conditioned cover must identify the ordinary sum
condition that it fails. Merely declaring all prefixes covered is false.

## The single-two diagnostic and its remaining gap

For the core $\gamma=1^j,2$, put $J_0=j+1$. Its unreduced reference is

$$p=3^{J_0}+2^{J_0},\quad d=3^{J_0},\quad
E_\gamma=J_0+1,\quad\delta=1.$$

In L2333 one may take $m_0=4J_0$ and $H_0=8J_0+6$.
Indeed $(4/3)^4>3$ makes its first inequality hold at $4J_0$,
using $p<2\cdot3^{J_0}$ and $2^{m+1}<3^m$ for $m\ge4$.
The second follows from $(4/3)^8>9$ and $3(4/3)^6>8$.
Also $\lfloor\log_2(p-1)\rfloor\le2J_0$.
Every remaining SD failure therefore has

$$J_0+1\le m\le10J_0+4,\qquad J_0<H\le30J_0+12.$$

The initial clock gives $J_0<H$. The height estimate uses
$R<2\cdot3^m$ and the fixed-prefix bound, hence
$2^H<2(9/2)^m<2^{3m+1}$.
This cone is exact as a containing range, not proved empty for every $J_0$.
The uniform applications settle $J_0\le33$ for all other parameters;
an independent bounded-word test settles total length $m\le256$
at all heights. Increasing either cutoff does not close the unbounded
parameter. The exact simultaneous binary and ternary conditions are retained in
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/cone|the joint-clock analysis]].
[[theory/g0_cycles/L2337_single_two_joint_clocks/_index|The two-clock parametrization]]
removes the normal ones tail as a free parameter and proves SD uniformly
in the thin strips $H-J_0\le3$. Its neighboring-height induction fails:
a high event in the relevant head regime has low terminal events on both
sides. The full cone and arbitrary mixed cores remain open.

The local shadow congruence and any fixed ordinary inverse history do not
close that gap; the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/local_lifts|explicit local lifts]]
satisfy them through high events without producing a closed source.
The live source-conditioned continuation is instead
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/source_clocks/_index|full positive-kernel cancellation together with one propagated grid congruence]].
The closed reset and recurrence are proved at author standing.
[[theory/g0_cycles/L2339_full_ordinary_kernel_conductor/_index|The exact complete conductor]]
incorporates both requirements into one scalar divisibility. Its
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/_index|actual-difference and actual-sum suppliers]]
remain open; ordinary exclusion at the final arithmetic condition is not proved. Rational
pointwise-contraction and minimum-unit ceilings are false and are retained
with their missing actual-difference hypotheses explicit.

The [failure analysis](failures.md) and [controls](controls.md) state
which tempting replacements are false and which ordinary inputs remain
necessary. All new results are author-recorded; no target is claimed solved.
