---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/selector_strength
title: Focused assessment of the changing-height selector
desc: >-
  The fully integral formal selector is a restricted cycle-supply statement.
  L526 implies it; the converse and strict weakness remain open. Exact cell
  quantifiers, primitive-period obstructions, and sign and multiplier controls.
tags: []
sources: []
created: 2026-10-26T04:24:57Z
updated: 2026-10-26T04:24:57Z
---

# Focused assessment of the changing-height selector

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/selector_strength/main.py|main.py]]: ...

***

**Ruling: open relative to L526.** For the formal affine family form defined
below, L526 implies the selector. Neither its converse nor strict weakness is
established. In particular, this assessment does not license a strictly weaker
keystone. The restricted selector itself remains unproved. The coefficient
transport is proved, but its input already requires an integral target in one
of finitely many specified shorter cells.

**Subject and independence.** This focused mathematical examination took place
on 2026-10-26 UTC. The reviewer was separate from the construction and its
supervision and began from the commissioned question, the stated sketch, and
its supporting pages. The question was implication strength, not promotion of
any claim. The supplied context included the sketch's recorded strength
ratings; this is not a blind whole-statement audit. No claim tier is asserted.
The mathematical source pages as examined are preserved in
[the subject snapshot](../../assets/selector_strength_subject.txt). Its path
markers identify the 22 pages and three replayed code files, including the
target card, the reconstruction interface, the half-coordinate and affine
arguments, and the supporting claim
statements and proofs. The owning page adds a link to this report; that
editorial addition is outside the snapshot.

The examined question is step 4 of the reconstruction page's
**End-to-end sketch and exact gaps**: use the full ordinary sum and difference
coordinates and the inverse lifts to select a changed-value literal target,
prove a strict decrease in primitive odd period, and prevent a nontrivial lift
of 1. The target is exactly
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]:
for $n\ge1$ and $p\ge1$, $T^p(n)=n$ implies $n\in\{1,2\}$, where
$T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$.

## The formal source domain retains an integer cycle

Write $W$ for L526. For a positive exponent word $w$ of length $K$ and total
$A$, set

$$
\Delta_w=2^A-3^K,\qquad
\rho(w)=\sum_{j<K}3^{K-1-j}2^{e_0+\cdots+e_{j-1}}.
$$

Let $\mathcal I_{K,A}$ be the finite set of positive words with those totals,
$\Delta_w>0$, and $\Delta_w\mid\rho(w)$. Repeated presentations are allowed
in $\mathcal I_{K,A}$. Their values are
$x_i=\rho(\sigma^i w)/\Delta_w$. Rotation of the numerator identity proves
that they are positive odd integers and satisfy
$2^{e_i}x_{i+1}=3x_i+1$ with exact valuations. A word is primitive precisely
when this odd cycle has primitive period $K$.

Let $\mathcal C_{2t,2a}$ consist of the primitive words in
$\mathcal I_{2t,2a}$ for which $|h_i|$ is nonconstant, where
$h_i=\sum_{j<t}e_{i+j}-a$. Every member is nontrivial. Its odd states exceed
1, and multiplication of the literal equations gives

$$
2^{2a}=\prod_{i<2t}(3+1/x_i)<4^{2t},\qquad a<2t.
$$

These definitions can be written entirely in the reconstruction's formal
coordinates without enlarging the domain. Put
$l_i=\max(-h_i,0)$, $r_i=\max(h_i,0)$,
$\alpha_i=e_i+l_i-l_{i+1}$, $Q_i=2^{l_i}+2^{r_i}$ and
$C_i=2^{l_i}-2^{r_i}$. Require **ordinary integers** $S_i,U_i$ with

$$
2^{\alpha_i}S_{i+1}=3S_i+Q_i,\qquad
2^{\alpha_i}U_{i+1}=3U_i+C_i,
$$

$$
S_{i+t}=S_i,\quad U_{i+t}=-U_i,\quad S_i>|U_i|,
$$

and the inverse odd-lift congruences

$$
S_i+U_i\equiv2^{l_i+1}\pmod{2^{l_i+2}},\qquad
S_i-U_i\equiv2^{r_i+1}\pmod{2^{r_i+2}}.
$$

Define $x_i=(S_i+U_i)/2^{l_i+1}$. The half-return conditions also give
$x_{i+t}=(S_i-U_i)/2^{r_i+1}$. The inequalities and congruences make these
positive odd integers. Adding the two recurrences, using
$Q_i+C_i=2^{l_i+1}$ and the definition of $\alpha_i$, gives
$2^{e_i}x_{i+1}=3x_i+1$. Thus the formal data reconstruct one ordinary
integer cycle, and cyclic closure gives $\Delta_w x_0=\rho(w)$.
Conversely an actual cycle supplies every displayed condition.

This checks the relevant content of
[[research/g0_cycles/half_coordinate_integrality/_index|the exact denominator
split]] directly. Calling the data a formal tape does not remove the integer
cycle predicate. For coordinates of a common rational word, integral $S,U$
already recover full integrality; for independently supplied coordinates the
recurrences, the return conditions, and the lifts must all be retained.

## Exact selector forms

The subject does not specify a universal algorithm or a uniform family of
carry boundaries. It does specify two affine output classes, so their
existence statements can be extracted without guessing an algorithm.

The **half-target selector** is

$$
\mathsf H:\quad
\forall t,a\ge1,\quad
\mathcal C_{2t,2a}\ne\varnothing
\ \Longrightarrow\ \mathcal I_{t,a}\ne\varnothing.
\tag{H}
$$

Its output can equivalently include a closed coefficient loop
$Z_i=A_iS_i+B_i$ over $\mathbb Z[1/6]$, with $A_0\ne0$, satisfying
the literal target equations. For an integral input $S_0=F/D$, where
$D=2^a-3^t$, the
[[theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/_index|affine reachability criterion]]
is exactly $D\mid\rho(v)$. This is the target's integer-cycle condition,
not a new restriction supplied by the coefficients.

Here is a direct check of the equivalence. A coefficient loop evaluates at
integral $S_0$ to a number in $\mathbb Z[1/6]$. The target's denominator
divides $D$, which is prime to six, so that number is an integer. Conversely,
given an integral target $z_0=\rho(v)/D$, choose a sufficiently small positive
dyadic $A_0$ and set $B_0=z_0-A_0S_0$. Transport by

$$
A_{i+1}=2^{\alpha_i-v_i}A_i,\qquad
B_{i+1}=(3B_i+1-A_iQ_i)/2^{v_i}.
$$

All coefficients remain dyadic. Equal exponent totals and the two value
returns force $A_t=A_0$ and $B_t=B_0$. Since $a<2t$, the target cannot be the
all-2 word, hence cannot pass through 1. In fact $z_0\ge3$, so $B_0>1$ may
also be arranged. The target's primitive period is at most $t<2t$.
It cannot share a value with the primitive source, since deterministic
iteration from a common value would identify their primitive cycles.
Thus nontriviality, primitive decrease, and changed values follow here from
the target condition; they are not extra suppliers.

The source explicitly permits **all eligible formal shorter totals**, not
only halves. Accordingly the principal family form assessed here is

$$
\mathsf F:\quad
\forall K,A\ge1\ \forall w\in\mathcal C_{K,A},\quad
\exists j\in\{1,\ldots,g-1\}:\quad
\mathcal I_{jK/g,jA/g}\ne\varnothing,
\qquad g=\gcd(K,A).
\tag{F}
$$

The notation $\mathcal C_{K,A}$ in (F) includes the even-even requirement
in its definition. The matching-slope restriction
$Kb=Ar$ is checked in
[[theory/g0_cycles/L1074_formal_affine_period_constraint/_index|L1074's formal
weight argument]]. Iterating any nonzero weight around the common return
multiplies it by $2^{m(rA/K-b)}$, where $m=K/\gcd(K,r)$; its return forces
$Kb=Ar$. Conversely, the preceding affine transport with an ordinary source
phase closes over $\operatorname{lcm}(K,r)$ for a target with these totals.

The stricter two-index formal convention is also realizable once the target
is integral. On indices $(k,q)$ modulo $(r,t)$, put a nonzero dyadic weight
on one diagonal orbit and propagate
$\beta_{k+1,q+1}=2^{\alpha_q-v_k}\beta_{k,q}$, with zero weights on the
other orbits. The equality $tb=ar$ makes the product around that orbit one.
Set $\gamma_k=z_k-\sum_q\beta_{k,q}S_q$, which is dyadic since $z,S$
are ordinary integers. Then

$$
2^{v_k}\gamma_{k+1}
=3\gamma_k+1-\sum_q\beta_{k,q}Q_q.
$$

Thus the affine functional is formally periodic with the requested target
period and nonzero weights, without dividing by the number of weights.
Necessity follows by evaluation and the same denominator intersection.
This converse requires neither a separate conductor assumption nor an
unproved selector. It applies once the target word is given.

Both (H) and (F) are finite target-search statements at a given source.
One can enumerate the indicated positive compositions and choose the first
integral one. Thus existence supplies a deterministic selector on its
declared domain, with no assertion about efficiency. A requirement of a
particular positive carry table at every phase would be an additional
restriction; no equivalence with that stronger, unspecified requirement is
claimed. Allowing arbitrary nonlinear operations or changes of slope would
instead enlarge the output class beyond (F).

Since $K,A$ are even, $j=g/2$ is eligible and $\mathsf H\Rightarrow\mathsf F$.
The reverse is not supplied by coefficient transport. Neither (H) nor (F)
requires the target to remain in the changing-height class.

## Implications and the least-period quantifier

The settled direction is

$$
W\Longrightarrow\mathsf H\Longrightarrow\mathsf F.
$$

The first implication holds because $W$ makes every
$\mathcal C_{2t,2a}$ empty. This is a logical implication, not a constructed
target-selection theorem. It continues to hold for any strengthened output
requirement whose entire input domain is these fully integral nontrivial
sources.

There is also a precise interpretation of (F) that identifies its remaining
coverage issue. Fix a rational slope $A/K<2$ which is realized by a
nontrivial integer cycle, and choose a cycle of least primitive odd period
**among cycles of that slope**. Then

$$
\mathsf F\quad\Longleftrightarrow\quad
\text{no such slope-minimal cycle belongs to }\mathcal C.
\tag{M}
$$

For the forward direction, (F) would give that cycle a shorter target of
the same slope. Passing to the target's primitive word preserves the slope
and gives the contradiction. Conversely, for a source in $\mathcal C$,
choose a shortest nontrivial cycle of its slope; one exists because the
source itself realizes that slope. By the right side of (M) its primitive
period $r$ is strictly smaller than the source's $K$. Its total $b$ obeys
$Kb=Ar$, so $(r,b)=(jK/g,jA/g)$ for an eligible $j$, which supplies (F).

The least-period wording of the sketch is different. If target totals are
left unrestricted and the premise says that the source already has globally
least primitive period, its requested smaller nontrivial cycle is impossible
by that premise. Restricted to changing-height even-even sources, this says
only that **no globally least countercycle has that form**. It does not say
that there are no countercycles. Dropping the shape restriction would give
the familiar target-equivalent unrestricted descent statement, but would
change the assigned step.

Equivalently, an arbitrary-shorter-target supplier on all sources in
$\mathcal C$ is exactly the assertion that no globally least countercycle
belongs to $\mathcal C$: in the reverse direction choose a globally least
countercycle as the target. This observation does not turn that supplier
into the stronger matching-slope statement (F).

Thus $\mathsf F\Rightarrow W$, and likewise $\mathsf H\Rightarrow W$, remain
unsettled. The existence of unhandled cases is not a proof of nonimplication.
No separation retaining the full positive-integer $3x+1$ setting is supplied
here. Constant absolute heights, primitive totals not both even, and the
other eligible common-divisor constructions must not be assumed excluded.
The additional open residual suppliers in the whole sketch are not premises
of this ruling.

## The first coverage test: rotation and repetition fail

Let a primitive word have totals $(p,q)$, and present it $d$ times with even
displayed length and total. If $d$ is even, every displayed half consists of
whole primitive periods, so every half height is zero. If $d$ is odd, then
$p,q$ are already even, and a displayed half consists of $(d-1)/2$ full
primitive periods followed by a primitive half. Subtracting the displayed
half total leaves exactly the primitive half height. Rotation only rotates
this list.

Consequently neither rotation nor repetition converts an odd-total or
constant-absolute-height primitive source into the changing-height domain.
These exhaust closed literal presentations on the *same* deterministic odd
orbit. Shortening a displayed repeated word also does not establish a
decrease of primitive period. This proves the obstruction uniformly; the
checker additionally tests 5,445 even-even rotated presentations arising
from all 363 words of lengths 1 through 5 over $\{1,2,3\}$ and repetition
counts 1 through 6.

A second rank issue persists even for a construction which changes values.
Suppose a countercycle of primitive totals $(p,q)$ is transformed into a
new primitive changing-height cycle of totals $(2p,2q)$. The old word itself
is already an integral half target for the new word. More generally, at any
larger integer multiple of the old totals it is an eligible target for (F).
Therefore merely constructing a changing-height source from an omitted
countercycle does **not** give a contradiction: the selector may return the
old cycle. This follows directly by substituting the old word in (H) or (F),
so it needs no assumption about the existence of such a construction.
A proposed coverage bridge must control primitive rank against the original
least cycle, not only against the newly constructed source.

## Controls and ordinary integrality

For the comparison maps, use the accelerated step
$x\mapsto(mx+b)/2^{\nu_2(mx+b)}$ on odd states. These exact positive integer
cycles are retained in the checker:

| Map | Odd states | Primitive exponents | $(K,A)$ |
| --- | --- | --- | --- |
| $3x-1$ | $5,7$ | $1,2$ | $(2,3)$ |
| $3x-1$ | $17,25,37,55,41,61,91$ | $1,1,1,2,1,1,4$ | $(7,11)$ |
| $5x+1$ | $1,3$ | $1,4$ | $(2,5)$ |
| $5x+1$ | $13,33,83$ | $1,1,5$ | $(3,7)$ |
| $5x+1$ | $17,43,27$ | $1,3,3$ | $(3,7)$ |

Their primitive totals have gcd one. They have no proper matching-slope
formal target and are outside the selector's primitive even-even domain.
Every even-even repeated presentation has $h=0$. In that presentation both
ordinary coordinates and inverse congruences hold, so no argument may reject
them on failed integrality. For $3x-1$ the conductor $2^A-3^K$ is negative;
for $5x+1$ the multiplier and its coefficient equations change. Also the
special $3x+1$ no-lift-of-1 argument cannot simply be transported: 1 lies on
a two-odd-state cycle for $5x+1$.

Keeping the positive-conductor hypothesis unchanged under $3x-1$ would make
the selector's domain empty for *every* positive cycle of that map: its word
equation is $(2^A-3^K)x_0=-\rho(w)$, so positivity forces the opposite sign.
This is a global but vacuous control separation, not a reduction of the
forcing-one problem. Similarly, retaining $A<2K$ for $5x+1$ would discard
every positive cycle, since
$2^A=\prod_i(5+1/x_i)>5^K>4^K$. Natural comparison-map analogues must adjust
these map-specific conditions. The checked cycles then expose the primitive
domain restriction independently of those sign and slope exclusions.

For each map, restrict attention to the family generated by these specified
cycles under rotations and repetitions. The changing-height selector has
empty input domain there, while the corresponding cycle-exclusion statement
fails (use the cycles through 5 or through 13). This is an exact family
separation of the *domain-and-descent logic*. It does not prove that the
selector holds for every positive integer cycle of either comparison map,
and does not give a model of the full multiplier-three, forcing-one problem.
In particular, no unproved assertion about divergent $5x+1$ orbits is needed.

The checker also retains the negative $3x+1$ cycles through $-1,-5,-17$.
They pass ordinary integrality but fail positivity. The positive trivial
$3x+1$ word $(2)$ is the final control. None falsely acquires a shorter
primitive cycle from a doubled presentation.

The relevant rational test is the
[[theory/g0_cycles/L1081_integral_sum_half_target_supplier/_index|refuted
sum-only supplier's counterfeit]]

$$
w=(1,2,2,2,4,1,1,1,1,1),\quad D=13,\quad M=499.
$$

It has integral $S=(163,249,189,143,108)$, but
$U=(1257,139,-769,-951,-838)/499$ over the first half. Its positive rational
phases are odd 2-adic units and pass all inverse congruences. Nevertheless
none of the 35 target words at $(t,a)=(5,8)$ has numerator divisible by 13.
Thus removing ordinary $U$ integrality to make a larger, nonempty formal
domain gives a false half-target supplier. It is not a counterexample to
(H) or (F). Conversely, the two rational quotient fixtures of L1079 have
integral $U$ but nonintegral $S$; their successful folds do not instantiate
the full integer-source premise either.

The win uses periodicity of one positive integer under $T$. The selector
uses exactly the corresponding ordinary-integer closure, encoded by both
coordinates and the lifts; its target integrality uses the intersection of
an affine coefficient ring with an odd denominator prime to three. Positivity
and deterministic iteration supply nontriviality and the primitive-period
comparison. Rational, 2-adic, and local integer path data cannot replace
these inputs.

## What was checked and what remains open

The proof checks were the formal reconstruction of the integer source,
the ordinary denominator argument and coefficient return of L1080, the
matching-slope necessity of L1074, and the period and quantifier deductions
above. The L1077 padded identity and its no-lift-of-1 argument, and the
L1079 quotient boundaries, were read and their exact evidence replayed.
They give specific useful folds, not universal input coverage. The L1081
refutation was rederived in the independent finite checker. L1069's
coordinate proof and the relevant L1071 and L1084 scope restrictions were
read; L1083's statement and counterexample description were inspected, but
its long return was not independently replayed. No claimed universal
conclusion here depends on that return or on a published Diophantine bound.

The G0 failure account in `wiki/research/frontiers.md` was read after the
target and its supporting mathematics. The two other selector targets are
outside this assessment. This focused report does not audit all claims in
the reconstruction sketch or inherit their tiers.

The independent [checker](main.py) runs from the repository root with

```sh
uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/evidence/verify/selector_strength/main.py
```

It checks the nine fixed cycles, the finite repetition test, the rational
counterfeit's failed ordinary lift and successful binary congruences, and
its complete 35-word half-target cell. It uses exact integers and fractions,
reads no cached result, and fails nonzero under optimized Python. The run
passed. The existing changing-height and half-coordinate `evidence/main.py`
entry points also passed in full under optimized Python, including the
5,005-word denominator-split cell and the two explicit quotient tables.
Those replays corroborate the declared finite scopes, not either open
implication.

The exact unresolved question is whether the absence of a least-period
changing-height countercycle at every slope forces the absence of **all**
nontrivial positive integer cycles. For equivalence, a decisive certificate
would prove $\neg W\Rightarrow\neg\mathsf F$: from an arbitrary countercycle,
derive a source in $\mathcal C$ with no occupied eligible shorter cell.
For strict weakness, a separating model or family must retain the relevant
integer-source arithmetic and the universal selector assertion; the control
families above establish less and are explicitly limited to that scope.

The first proposed coverage test, repeated or rotated presentation, is
settled negatively by the exact primitive-height formula. The next test of
any claimed bridge is therefore its rank inequality: can its selected
target be proved shorter than the *original* least countercycle, with no
assumption excluding the constant-height and odd-total cases? Returning the
original cycle after an enlarged construction fails this test. No such
bridge or valid full separation is presently supplied. That precise missing
implication, rather than lack of a larger coefficient search, is the
unresolved strength question.
