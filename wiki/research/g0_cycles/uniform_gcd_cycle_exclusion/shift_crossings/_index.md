---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings
desc: "Rational shift crossings, exact half-factor reconstruction, and the coprime and quadratic obstructions to a literal integer descent."
tags: []
sources: []
created: 2026-10-24T21:48:31Z
updated: 2026-10-24T22:37:15Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings

[[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|..]]

[[research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/evidence/_index|evidence/]]: Exact coprime quadratic crossings, the four-point fixture certificate, and positive affine-return and Pell-reduction tests.

***

The target remains
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, exclusion
of every nontrivial positive integer cycle]]. The argument starts with
one hypothetical integer cycle, represented by positive odd-step
exponents $w=(e_0,\ldots,e_{K-1})$, $A=\sum e_i$, full conductor
$\Delta=2^A-3^K>0$, and rational rotation values $x_k=\rho_k/\Delta$.
Integer closure is exactly $\Delta\mid\rho_0$, and then every
$x_k$ is an odd integer. The results below are author-recorded.

## The reconstruction and its exact boundary

For $K=2t$, $A=2a$, put $S_k=\sum_{j<t}e_{k+j}$,
$h_k=S_k-a$, $D=2^a-3^t$, and $M=2^a+3^t$.
[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|L1069 gives
the exact coprime split]] in the coordinates

$$
R_k=x_k-2^{h_k}x_{k+t},\qquad
s_k=x_k+2^{h_k}x_{k+t}.
$$

At a cut with $h_0\ge0$, let $P,Q$ be the two half words and
$p=\rho(P)$, $q=\rho(Q)$. Then

$$
R_0=\frac{2^{h_0}q-p}{M},\quad
s_0=\frac{p+2^{h_0}q}{D},\quad
x_0=\frac{s_0+R_0}{2},\quad
x_t=\frac{s_0-R_0}{2^{h_0+1}}.
$$

The $M$-part is integrality of all normalized differences
$2^{\max(0,-h_k)}R_k$. The $D$-part remains separate. In particular
a unit crossing $R=1$ at $h=3$ gives the opposite comparison
$R_{k+t}=-1/8$, not an integer; normalization cannot be omitted.

After cancellation of $M$, the exact half-word return is

$$
T^Q(y)=2^{h_0}y+R_0,\qquad
y=x_t=\frac{q-2^{a-h_0}R_0}{D}.
$$

The sum coordinate satisfies
$2^{e_k}s_{k+1}=3s_k+1+2^{h_k}$ and
$s_t=2^{-h_0}s_0$. Thus the construction shortens the list of
equations and removes a conductor factor, but does not produce a
shorter periodic orbit of the original map. A descent measure cannot
be iterated until its target class is closed. The inverse coordinate
identities are proved; an output word with exact valuations and
control of nontrivial lifts is not constructed.

The forced next relation is exact. At an integral crossing
$R=r>0$ one has $3r+1<2^h$, so
$e_k=\nu_2(3r+1)$ and
$R_{k+1}=(3r+1)/2^{e_k}-2^{h-e_k}$. For $r=1,h=3$ this is
$e_k=2$, $R_{k+1}=-1$, and $h_{k+1}=1+e_{k+t}$, followed by
exactly $e_{k+t}$ letters equal to one. These are already consequences
in the ring of rationals of odd denominator, rather than extra
integer-only restrictions. They hold on both unit witnesses retained in
[[theory/g0_cycles/L1067_height_two_unit_fold_supplier/_index|L1067's
bounded-fold refutation]].

For the $(t,a)=(23,37)$ witness, the cut-zero coordinates are

$$
R_0=7,\qquad
s_0=\frac{3162214784199}{43295774645},\qquad
s_t=\frac{s_0}{2}.
$$

It satisfies the $M$-part and fails the $D$-part. The smaller
$(9,15)$ witness has $s_0=68479/2617$ and the literal fold
$x_9-2$ to $(1,2,1,1,3,2,1,1,3)$. That coincidence is a
fixed-word operation, not a selection rule on integer cycles.

Dropping the coupled other arc makes even the positive-conductor
unit-return exclusion false. The positive odd integer 83 follows

$$
Q=(1,3,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3)
$$

to $167=2\cdot83+1$. Here $t=17$, $a=27$, $h_0=1$,
$R_0=1$, and $D=2^{27}-3^{17}=5077565>0$. This is an actual
integer affine return with the required branch valuations. It supplies
no complementary arc from 167 back to 83. An exclusion must retain
that arc and its difference sequence.

Repeating the split on $s$ when $t,a$ are even is therefore not an
established recursion. Its boundary is twisted and its forcing varies.
Even after a dyadic change of coordinates closes the boundary, the
forcing is not constant one; the nonvanishing argument for two equal
Collatz states cannot be imported into that new system without proof.

An exact second-split test has $t=10$, $a=16$ and literal halves

$$
P=(2,1,2,1,2,1,4,2,1,3),\qquad
Q=(1,1,1,1,1,1,1,2,3,1).
$$

Every original state exceeds one. The comparison starts at
$h_0=3,R_0=1$, the plus factor cancels, and
$s_0=873447/6487$, $s_{10}=s_0/8$.
Using the gauge
$(g_0,\ldots,g_{10})=(0,1,1,2,2,3,3,3,3,3,3)$ gives the
closed sequence $z_j=2^{g_j}s_j$. Its positive exponents and
forcing are

$$
v=(1,1,1,1,1,1,4,2,1,3),\qquad
f=(9,10,10,12,12,16,16,9,9,12),
\qquad 2^{v_j}z_{j+1}=3z_j+f_j.
$$

The second half comparison has a crossing at phase five with
$H_5=3$, value $B_5=z_5-8z_0=5592/499$, and forcing $-56$.
Thus the original constant-one crossing bound cannot be reused.
On an integer orbit $B_5$ would be eight times an odd integer;
the particular word has the certificate
$(B_5/8-1)/2=100/499$. This excludes that fixture but does not
give a constant-one target or a rule for an arbitrary tower.

## A literal fold and the changing-height boundary

[[theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/_index|L1071
constructs a literal target]] on a restricted profile. Normalize the
half sum by its forcing coefficient:

$$
z_k=\frac{x_k+2^{h_k}x_{k+t}}{1+2^{h_k}}.
$$

This always closes after $t$ steps, but its equation is

$$
2^{e_k}\frac{1+2^{h_{k+1}}}{1+2^{h_k}}z_{k+1}=3z_k+1.
$$

The multiplier is a power of two at every phase exactly when
$|h_k|=H$ is constant. Then the literal exponent is
$v_k=(e_k+e_{k+t})/2$, a positive integer, and the total is $a$.
On a fully integral original orbit the target denominator divides
both $D$ and $2^H+1$. If these are coprime, the target is a positive
odd integer cycle. A target value 1 forces both positive odd source
values to be 1, so there is no nontrivial lift from the trivial cycle.
Consequently such a nontrivial cycle cannot have globally least odd
period. This is an actual descent in the original cycle class under
the stated hypotheses; the target need not retain the profile.
The gcd condition is automatic for $H=1$ and $H=3$.

The positive rational word $(1,1,1,1,7,1,1,1,1,1)$ has
$h=(3,3,3,3,3,-3,-3,-3,-3,-3)$ and minimum $58025/6487>1$.
It folds literally to $(1,1,1,1,4)$, whose first value is $211/13$.
This is a test of the identity, not an integer counterexample.

The unit stratum with $|h|=3$ also has a direct exclusion. If its
$M$-part held, a positive-to-negative crossing would have $h=3$
and $R=1$. While $h=3$, an equal-height step forces
$R'=(3R-7)/2^\nu$, where $\nu=\nu_2(3R-7)$. A switch to
$h'=-3$ would require $e=\nu+3$, $f=\nu-3\ge1$ and hence
$\nu\ge4$, because the new normalized difference is $8R'$.
The forced path is instead

$$
1\xrightarrow{2}-1\xrightarrow{1}-5\xrightarrow{1}-11
\xrightarrow{3}-5,
$$

followed by the $-5,-11$ loop. Every displayed valuation is at most
three, so switching is impossible. This contradicts $h_{k+t}=-h_k$.
The argument excludes the $M$-part for this profile even on rational
words; it does not establish a new integer-only rule at changing
heights.

For the $(9,15)$ unit witness, the first changing magnitude is
$h_2=1$, $h_3=3$, and the step factor for $z$ is 6. For the
$(23,37)$ witness it is $h_1=1$, $h_2=2$, with factor $10/3$.
These are exact failures of a literal single odd step. The odd part
of $1+2^h$ determines $|h|$, so this obstruction applies to every
changing-height extension of the same unmodified average. It says
nothing against a conditional correction or a different itinerary.

A natural arithmetic repair removes every factor 2 and 3 from
the integer normalized sum
$2^{\max(0,-h)}x+2^{\max(0,h)}y$. It preserves positive odd
integer outputs and the half-periodic list when those hypotheses
hold, but does not preserve the map. The following two actual
positive integer trajectories and transported heights give an
exact local test:

| $(x,y)$ | $h$ | Output after removing 2 and 3 |
| --- | --- | --- |
| $(329,41)$ | 3 | 73 |
| $(247,31)$ | 3 | 55 |
| $(371,47)$ | 3 | 83 |
| $(557,71)$ | 3 | 125 |
| $(209,107)$ | 1 | 47 |
| $(157,161)$ | 0 | 53 |
| $(59,121)$ | -1 | 239 |

The outputs follow four exact odd Collatz steps, then fail because
the successor of 47 is 71, not 53. These are two local integer
trajectories; they are not asserted to be phases of one periodic
orbit. Thus they refute a local intertwining identity, not an
operation that uses additional global closure. On the rational
$(23,37)$ unit word the normalized output is half-periodic, but
the phase-two values are $1223714346889/D$ and $5614953997613/D$;
their putative step factor is
$3714438815312/5614953997613<1$. The same repair is therefore
not a rational identity on the unit stratum either.

Changing only the target itinerary does not repair these exact
candidate values. On each of the $(9,15)$ and $(23,37)$ unit
witnesses, test every distinct half cut and three starting values:
the average $z_k$, its 2-adic odd part, and the normalized sum
with all factors 2 and 3 removed. Of these 96 cut-and-family
choices, 94 are positive rational 2-adic units; the other two cannot
start an odd word. Following each valid value's own deterministic
odd itinerary gives no return with fewer than $2t$ odd steps,
with no restriction on the target exponent total. This finite
test is complete for these starting values because the exact
2-adic valuation uniquely determines every subsequent letter.
For example, at cut zero of the larger witness the average is
$1054071594733/D$; after 23 odd steps it is $44225092961/D$,
not its starting value. This also rules out a block regrouping
that keeps one of these starts and claims a strict odd-period
decrease on these rational witnesses. It does not refute an
operation conditional on full integer closure, an operation that
changes the starting value, or a decrease measured differently.

The literal fold resolves the target and lift obligations only for
constant $|h|$ with the gcd condition. Changing-height forcing
correction, noncoprime averaging denominators, large discrepancy and
arbitrary coprime totals remain open. The exact tests above do not
prohibit a rule branching on full integer periodic closure.

The [fold evidence](../../../../theory/g0_cycles/L1071_constant_magnitude_half_sum_fold/evidence/main.py)
retains all these examples and the finite carry proof. The broader
reconstruction still needs a global correction preserving an actual
admissible word; simply stripping the available units does not supply it.

## Crossings beyond an involution

[[theory/g0_cycles/L1068_rational_shift_crossing_exclusion/_index|L1068
removes the two-copy representation]]. For any proper shift $\tau$
with $c=\tau A/K\in\mathbb Z$, put
$h_k=S_k(\tau)-c$ and $R_k=x_k-2^{h_k}x_{k+\tau}$.
The product of comparison scales on each orbit of the shift is one.
Unless the word is invariant under that shift, $R$ is nonzero and
must have both signs. Its recurrence is

$$
2^{e_k}R_{k+1}=3R_k+1-2^{h_k}.
$$

At a positive-to-negative crossing, $0<3R_k<2^{h_k}-1$.
If $\max h\le2$, this gives an odd full-conductor residual below
one and excludes integrality. This holds for any common-divisor
split, not only an involution. For $(1,2,3)$, $K=3$, $A=6$,
$\tau=1$, the residual at phase two is $3/37$. Real cyclic
comparisons of order three do not require roots of unity.

For a half shift, discrepancy at most three forces every integer
positive-to-negative crossing to have $h=3,R=1$, hence forces the
$M$-part. Conversely, if $M\mid\rho$ and the word is not
half-shift invariant, normalized integrality and the same bounds
force these unit crossings. The remaining $D$-part is open. At
larger discrepancy the crossing value can be any positive odd integer
below $(2^h-1)/3$, and the same reconstruction gap remains.

## What fails in coprime cells

When $\gcd(K,A)=1$, there is no eligible proper balanced shift.
This observation alone does not prohibit unbalanced comparisons.
The stronger obstruction in
[[theory/g0_cycles/L1070_positive_conductor_split_crossing_obstruction/_index|L1070
tests every transported two-point comparison]]: both signs require

$$
2^c>3^\tau,\qquad 2^{A-c}>3^{K-\tau}
$$

for its integral normalization $c$. In the cell $(K,A)=(306,485)$
these inequalities are incompatible for every proper $\tau$ and
every $c$. The proof reduces this to 305 exact comparisons. It
holds for all positive rational words in the cell, independent of
their order or minimum. Rounded half comparisons are a special case.

An irrational half comparison still exists when $K=2t$ and $A$
is odd. Write $U=2^{A/2}$, $Y=3^t$, $h=S-A/2=b+1/2$ and
$c=2^b\sqrt2$. Then

$$
R=x-cy=\frac{cq-p}{U+Y},\qquad
\overline R=x+cy=\frac{p+cq}{U-Y},\qquad
N(R)=x^2-c^2y^2=\frac{c^2q^2-p^2}{\Delta}.
$$

At a positive-to-negative crossing $h>0$, so $b\ge0$. On an
integer orbit $R\in\mathbb Z[\sqrt2]$, but its positive real
value is not discretely bounded below independently of its conjugate.
The four coprime fixtures have exactly one such crossing each:

| Fixture | Phase | $2h$ | Floor of the positive norm |
| --- | --- | --- | --- |
| Canonical valuation list | 16 | 27 | 117878333098 |
| Independent swap $(195,264)$ | 16 | 27 | 290892363352 |
| Independent swap $(155,147)$ | 16 | 27 | 14528258549 |
| Swaps $(155,147),(149,145),(185,135)$ | 9 | 35 | 446422194830025 |

The exact lists and signs are reconstructed by this page's evidence
from the counterexample valuation list in L1057's refutation. The opposite crossing is tied
to the first by the half-shift identity; these fixtures provide no
second independent positive-to-negative crossing.

The suggested local integer obstruction is false. The positive odd
integer pair $(x,y)=(27,19)$ has

$$
0<27-19\sqrt2<\frac{\sqrt2-1}{3},\qquad
N(27-19\sqrt2)=7.
$$

Both next valuations are one; the next pair is $(41,29)$ and
$41-29\sqrt2<0$, with norm $-1$. More generally
$x_j+y_j\sqrt2=(27+19\sqrt2)(3+2\sqrt2)^j$ has odd positive
integer coefficients, norm seven, and the same strict crossing
inequality for every $j\ge0$. The small embedding decreases to zero.
These are local integer pairs, not claimed integer periodic orbits.
They disprove a local contradiction from positivity, oddness, the
crossing bound and ramified valuations alone.

Indeed, for $\pi=\sqrt2$, coefficient valuations in
$\mathbb Q_2(\sqrt2)$ have opposite parity. At $h=b+1/2$,

$$
\nu_\pi((3x+1)-2^b\sqrt2(3y+1))
 =\min\{2\nu_2(3x+1),\,2b+1+2\nu_2(3y+1)\}.
$$

There is no cross-coefficient cancellation. These identities hold
for every pair of rational 2-adic units too. Requiring the full
$R$ to belong to $\mathbb Z[\sqrt2]$ at $b\ge0$ simply
restates integer closure: its rational coefficients are $x$ and
$-2^b y$, and $y$ has odd denominator. It does not isolate a
smaller rational conductor condition.

Pell reduction also fails to preserve the map. Multiplication by
$3+2\sqrt2$ sends $x-y\sqrt2$ to
$(3x-4y)-(3y-2x)\sqrt2$. It reduces $(27,19)$ to $(5,3)$,
but reduces their next pair $(41,29)$ to $(7,5)$; the odd-step
$3x+1$ successor of 5 is 1, not 7. When the two original
exponents agree, the first new coordinate has forcing $-1$
and the second forcing $+1$. Subtracting two from the first new
coordinate repairs a common exponent-one step: it sends these two
pairs to $(3,3)$ and $(5,5)$. But the next original pair is
$(31,11)$, where the same corrected map gives $(47,-29)$ instead
of $(1,1)$. The constant-offset repair therefore fails both positivity
and map preservation. A conditional transducer correcting the forcing
through unequal exponents remains unconstructed.

## A finite multipoint repair and the remaining input

The triple-swapped fixture has the exact certificate

$$
0<x_{137}+x_{241}-x_{139}-2x_{94}<\frac13.
$$

Its coefficient sum is $-1$, so it would be an odd integer on an
integer cycle. Transporting its four coefficients by the actual
valuation differences gives forcing $-1$ at this phase, hence a
positive-to-negative crossing. The retained checker verifies the
inequality directly with full-conductor numerators. No search history
is needed to check it.

This repairs the specific fixture that defeats raw signed triples.
It does not prove a uniform four-point supplier. Finite failures of
three-point windows do not prove that all bounded-support comparisons
fail, and widening a window is not a forcing principle.

For completeness, a wider three-point diagnostic on that same
triple-swapped word checks all $1\le p<q<306$, sign pairs
$(+,-),(-,+),(-,-)$ and independent exponent offsets in
$[-2,2]$ about the nearest integers to $-p\log_2 3$ and
$-q\log_2 3$. The comparison at phase $k$ is

$$
x_k+\sigma_2 2^{\beta_2+S_k(p)}x_{k+p}
    +\sigma_3 2^{\beta_3+S_k(q)}x_{k+q}.
$$

The filter is exact. Put $Y=3^K$, $u=2^{\beta_2}3^p$ and
$v=2^{\beta_3}3^q$. Positivity gives each proper arc correction
product strictly between 1 and $2^A/Y=1+\Delta/Y$. Hence a
comparison can change sign only if

$$
|1+\sigma_2u+\sigma_3v|<\frac{\Delta}{Y}(u+v).
$$

After clearing powers of two this uses integer comparisons only;
the nearest logarithmic centers are also computed by integer
squares. Exactly 2,521 candidates survive. Their 1,764 strict
consecutive-phase crossings give no certificate with normalized
odd forcing of absolute value at most three. Here normalization
divides the three coefficients by their smallest common dyadic
power. The forcing is then their integer sum; at a strict crossing,
odd forcing of absolute value at most three would give an odd
full-conductor residual of absolute value below one. This is a finite
window with a proved filter, not a ban on three-point certificates
at other exponents or on larger support. The four-point certificate
above remains valid. The complete window is retained in the
research evidence, independently of its search transcript.

The full-target sketch now has three separate open inputs: literal
integer reconstruction after the half-factor split, a size or descent
rule at large discrepancy, and a supplier in coprime cells. Any
successful operation must act on the same full integer orbit, preserve
positive odd states and exact valuations, decrease a well-founded
measure within a closed class, and exclude nontrivial lifts of the
trivial orbit. Alternatively, a proved nonzero small full-conductor
residual for every remaining word would close the target. None of
these uniform inputs is established here.

The two concrete continuations are a multipoint forcing selection
that explains why a small odd residual must occur, or an integer-only
carry operation that corrects the unit reduction's forcing defect.
Their first tests are the displayed four-point fixture and the
$(27,19)\mapsto(5,3)$ local reduction, respectively. They require
new global structure; neither a finite census nor a norm lower bound
provides it. The optional fixed-polynomial height route retains the
separate fixed-data and exceptional-set gaps in the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/source_audit|source audit]].

**Evidence.** From the repository root, run
`uv run --no-sync python wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/shift_crossings/evidence/main.py`.
This verifies the four literal fixtures, their irrational crossing signs
and norm floors, the four-point certificate, the second-split fixture,
the bounded wider-three window, and the affine-return and local Pell
examples. The formula for the infinite Pell family is proved
by conjugation and multiplication, not by its finite diagnostic sample.

The negative $3x+1$ cycles through $-1,-5,-17$ and the positive
$3x-1$ cycles through 5 and 17 retain their coprime totals. The
$5x+1$ cycles through 13 and 17 also have coprime totals and a
different multiplier. No proposed operation here excludes them.
As an additional quadratic control, the $5x+1$ cycle through 1
has half comparison $3-2\sqrt2>0$ of norm one and crosses sign;
algebraic integrality alone is consistent with that actual cycle.
