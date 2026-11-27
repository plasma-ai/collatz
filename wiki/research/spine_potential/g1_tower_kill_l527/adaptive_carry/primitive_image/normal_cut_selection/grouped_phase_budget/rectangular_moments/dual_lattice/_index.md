---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice
desc: "Complete source duality for primitive pairs, its polynomial chart criterion, exact certificates and the remaining H1 source-selection gap."
tags: []
sources: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:23:21Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/alternatives|alternatives]]: Exact recurrence, joint-prime and backward-digit replacements, with their repaired premises, first tests and remaining actual-integer gaps.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/evidence/_index|evidence/]]: Rational certificates for eighteen dual minima, seventy-two complete original-source forms and the replacement-route controls.

***

The target is L527: exclude a divergent positive integer shortcut orbit
whose depths tend to infinity along pd times. The complete dual lattice
provides an exact arithmetic quantity for the paired-form route. It does
not yet provide the required cofinal lower bound.

## Current argument

1. H1 supplies recurrent deep anchors and complete disjoint good-window
   groups, including all shallow bursts, as in
   [[theory/g1_tower/L3211_complete_good_window_groups/_index|the complete grouping theorem]].
   Keep one original positive integer $M$ throughout; no bank is reset.
2. [[theory/g1_tower/L3214_rectangular_carry_moments/_index|Rectangular moments]]
   allow $N/2\le D<N$ at a normal cut. With
   $c_j=2^{E_j}-2^{E_{j-1}}$, $E_{-1}=0$, put
   $b_j=c_j(2/3)^j$ and $\beta_k=1+\sum_{j\le k}b_j$.
   Every lift has image $(\sum u_k,\sum\beta_k u_k)$, cost
   $\sum|u_k|$, and contacts $\sum_k b_{k+l}u_k=0$ for $1\le l<N-D$.
3. Use the complete source $H=t_N+1$, $Q=2^H$ and $\rho=M\bmod Q$.
   [[theory/g1_tower/L3218_guarded_contact_dual_minimum/_index|The dual comparison]]
   determines the guarded paired gain within factor 28 by

   $$J_{N,D}=\min_{(p,q)\ne(0,0),\ p\equiv q\rho\pmod Q}
   \min_\lambda\|p+q\beta-A\lambda\|_\infty.$$

   The pair $(p,q)$ is not restricted to be reduced or to have odd $q$.
   Primitive polynomial clearing and dyadic dual content are separate costs.
4. [[theory/g1_tower/L3219_dual_polynomial_chart_criterion/_index|The chart criterion]]
   proves that cofinal full-chart polynomial decay is equivalent to a
   cofinal positive-power lower bound for $J$. For this existence question
   one may take $D=N-1$, where the inner norm is
   $\max(|p+q\beta_0|,|p+q\beta_{N-1}|)$.
5. **Open arithmetic supplier.** On every hypothetical actual-integer H1
   orbit, prove $J_{N,D}\ge cN^\varepsilon$ cofinally for some fixed
   $c,\varepsilon>0$. Complete grouping proves occurrence but supplies no
   such estimate. Any argument must exclude the persistent original pin
   $(M,1)$ using additional H1 arithmetic.
6. [[theory/g1_tower/L3195_h1_subpolynomial_carry/_index|The one-integer carry ceiling]]
   gives $J_{N,D}\le M+\beta_D\le C_{M,\varepsilon/2}N^{\varepsilon/2}$,
   contradicting step 5. Indeed at the endpoint $J=M+\beta_{N-1}$
   eventually. This identifies the obstruction a proof must overcome;
   it does not show that step 5 cannot be proved under contradictory H1
   hypotheses. The conditional closing implication is not L527 itself.

The hardest gap's relation to the target is **unknown**; no strictly
weaker keystone standing is claimed. The source-conditioned Schur route
in the parent page remains a possible way to exploit interior structure.
The dual criterion is an existence reduction, not a bound on every single
root-sensitive form and not an estimate for odd-content selection prices.

## Finite tests and their scope

The TM depths are $d_0=4$,
$d_{i+1}=d_i+1+\operatorname{parity}(\operatorname{popcount}(i))$, with
word $\prod_i1^{d_i}0$. The shallow-burst word has $d_i=16+i$ and blocks
$1^{d_i}0(10)^{b_i}$, where
$b_i=\lfloor(3(d_i+1)-\lceil\sqrt{d_i}\rceil-2)/4\rfloor$.
The actual controls retain the first 160 letters of seeds 27 and 16063;
their checked precisions lie entirely inside that prefix. Later formal
continuations are never assigned to those integers.

The following strict integer enclosures are only displays; retained
rational certificates give the exact numbers and all source data.

| Word | $N,D$ | Exact minimum $J$ lies in | Constructed paired gain lies in |
| --- | --- | --- | --- |
| TM | $40,25$ | $(40033,40034)$ | $(15719,15720)$ |
| TM | $80,50$ | $(455339168,455339169)$ | $(333294043,333294044)$ |
| TM | $190,118$ | $(4\cdot10^{19},5\cdot10^{19})$ | $(10^{19},2\cdot10^{19})$ |
| burst | $170,106$ | $(10^{32},2\cdot10^{32})$ | $(3\cdot10^{31},4\cdot10^{31})$ |

For example at TM $N=80,D=50$,

$$J=\frac{5859280935986995168538525696}{12867948410916545345},\qquad
(p,q)=(-21175005889658889,16859441410107769).$$

At that same cut $\Gamma(\rho,1)$ lies between $3\cdot10^{26}$ and
$4\cdot10^{26}$; it is not the minimum over source-consistent pins.
At the TM endpoint $N=80,D=79$, $J$ lies between $6\cdot10^{12}$ and
$7\cdot10^{12}$, and a constructed pair has gain between
$4\cdot10^{12}$ and $5\cdot10^{12}$. A pair with odd value multiples
still has gain between $2\cdot10^{12}$ and $3\cdot10^{12}$. The
direct exact-value-$Q$ rounding construction on that endpoint has gain
between $2/100$ and $3/100$. Allowing general multiples $mQ$ repairs
that particular construction without giving a free root correction.

At actual seed 27, $N=40,D=25,H=67$, the root-price lemma proves
$J=\Gamma(27,1)\in(18,19)$. At actual seed 16063,
$N=80,D=50,H=139$, it proves $J=\Gamma(16063,1)\in(11034,11035)$.
At their endpoints the minima lie in $(30,31)$ and $(16796,16797)$.
The complete original-prefix pair, rational coefficient clearing, full
gcd, cost, root and exact valuation are checked for every retained form.

There are 12 endpoint minima, four contact minima and two actual root-price
minima, with 72 primitive forms. Two forms have positive rational roots,
which are retained; their primitive denominators are divisible by three,
so neither is an integer root. The rational periodic control $(1110)^\infty$
has exact minimum eight at $N=12,24,48,96$. The transformed positive
3x-1 cycle at five has source $-5$ and word $(110)^\infty$, with exact
minimum four at $N=12,24,48$.

## Exact failures and live replacements

[[theory/g1_tower/L3217_source_pins_and_contact_costs/_index|Pins and contact costs]]
exclude replacing the contact norm by endpoints at an intermediate degree.
[[theory/g1_tower/L3218_guarded_contact_dual_minimum/_index|The complete dual theorem]]
excludes dropping dyadically imprimitive pins or applying a paired upper
bound to every single form. None is a universal barrier to original-source
arithmetic. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/grouped_phase_budget/rectangular_moments/dual_lattice/alternatives|replacement attempts]]
retain the toll-one recurrence, charged Hankel tests, joint-prime atom
theorem and the backward digit identity with their exact open links.

**Next mathematical test.** Use complete good-window groups to bound a
persistent fixed pin, rather than the norm at a changing representative.
The equivalent endpoint expression makes a proposed bound directly
falsifiable on the TM, shallow-burst and rational controls. A second
concrete continuation is the original-prefix content of normalized
Hankel determinants on non-affine depth sequences: the AP calibration
succeeds while the TM anchor-12 test remains costly. Neither continuation
has an all-H1 estimate. No new external theorem is presumed.

## Controls and integrality

For odd multiplier $a$ and offset $\eta\in\{-1,1\}$, set
$y=(a-2)x+\eta$. The branches become $y\mapsto ay/2$ at odd $x$
and $y\mapsto(y+\eta)/2$ at even $x$. The normalized source is
$\eta(a-2)M$ and the original slope is $\eta(a-2)\sum u_k$.
Thus the minus-map pin uses $-M$; the five-map source is $3M$ with
state filter $y\equiv1\pmod3$. Full gcd division follows this conversion.
The cycle controls $(a,\eta,M,d,g)=(3,1,1,1,1),(3,-1,5,2,1),(5,1,1,2,3)$
have bank one and satisfy $2^{g+d}=a^d+\eta(2^g-1)$.
They fail tending depths and distinctness. The five-map also loses
$3^3<2^5$. The finite-dimensional duality itself distinguishes none
of these maps; the missing step must use actual positive three-map H1
arithmetic. The seed-seven zero $9(s-7)/4096$ remains a zero.
