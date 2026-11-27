---
name: research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/twisted_differences
desc: "Twisted divisibility, constant-height transition graphs, and the exact limits of separate conductor tests and coordinate splicing."
tags: []
sources: []
created: 2026-10-25T02:03:51Z
updated: 2026-10-26T07:24:46Z
---

# research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/twisted_differences

***

Use the $S,U,h,\alpha,Q,C,D,M$ notation of
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|the constrained reconstruction interface]].
The target is still L526. The deductions below are author-recorded.

## Height-lattice divisibility

Suppose $M\mid\rho(w)$, so every $U_i$ is integral, and the word is
not invariant under its half shift. Let $g$ be the gcd of its nonzero
heights, $L=2^g-1$, and $B=L/\gcd(L,M)$. Unrolling the difference
recurrence for a half period gives

$$
M U_i=-\sum_{j<t}3^{t-1-j}2^{\alpha_i+\cdots+\alpha_{i+j-1}}C_{i+j}.
$$

Each $C_j$ is divisible by $L$, so $B\mid U_i$. This uses the whole
quotient $L/\gcd(L,M)$, not just the part of $L$ coprime to $M$.
Every $U_i$ is nonzero: if a normalized difference vanishes, the two
2-adic-unit source values first force $h_i=0$, then equality of their
literal deterministic trajectories forces half-shift invariance.

At a positive-to-negative crossing the recurrence gives $h_i>0$ and
$0<3U_i<2^{h_i}-1$. A negative-to-positive crossing gives the analogous
inequality with absolute values. Consequently every crossing must satisfy

$$
3B<2^{|h_i|}-1. \tag{1}
$$

Antiperiodicity supplies a crossing. Thus excluding (1) at every possible
crossing excludes $M$-divisibility. For constant $|h|=H$ with
$\gcd(2^H-1,M)=1$, it immediately gives a contradiction.
For $g=1$, $B=1$ and it reduces to the small-crossing obstruction.
It supplies no general exclusion at a unit crossing of height three.

## A transition condition beyond the gcd bound

The next literal exponent is additional information. At constant $|h|=H$,
a change of the height's sign forces $\alpha\ge H+1$. Scaling the
integral difference by the 3-part of $2^H-1$ gives the odd-integer graph
in [[theory/g0_cycles/L1082_constant_magnitude_twisted_graph_exclusion/_index|L1082, which excludes every constant height from one through twenty uniformly in period]].
This includes noncoprime cases left by both the sum fold and (1).
The cases $H=4$ at $(t,a)=(20,38)$ and $H=6$ at $(9,15)$ are
excluded by the explicit two- and four-vertex graphs. No search through
words of those lengths is needed.

The exact height-31 counterexample refuting
[[theory/g0_cycles/L1083_uniform_constant_height_plus_exclusion/_index|L1083]]
also refutes the unrestricted all-height graph exclusion.
For $c=2^{31}-1$, the normal trajectory from 1 reaches $-1$ after
$11545611$ steps, the last of valuation 32. Reversing that last output
closes the graph walk with one reversal. The reconstructed primitive
word has constant height magnitude 31 and full $M$-divisibility, but
one source value lies strictly between 1 and 2. Strict decrease of the
crossing seed is false; full source integrality is not contradicted.

## A uniform repair using both coordinates

[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084 proves uniform decrease of an ordinary source value between small returns]].
Write $B=2^H$, $b=3^{\nu_3(B-1)}$ and $c=(B-1)/b$.
For a normal segment from a crossing seed $r$ to $-s$, followed by
a reversal to another crossing seed $s$, let $n$ be its length,
$A$ its exponent total and $\mu=3^n/2^A$. Its proof gives

$$
0<3r,3s<c\quad\Longrightarrow\quad \mu<1/2.
\tag{2}
$$

The arithmetic estimate covers every height and every segment length.
If the word numerator exceeds $3^n$, (2) follows directly from
$c\rho=3^nr+2^As$. The only smaller-numerator prefixes are all ones
or ones followed by a penultimate 2. Their final large valuation
forces respectively $n=\nu_2(c-r)<H$ or $n-1=\nu_2(c-r)<H$,
which also gives (2).

The inverse source coordinate at a reversal output is
$Y=(S-br)/(2B)$, an actual positive odd integer for a full integer
source. Keeping the sum recurrence gives the exact return

$$
Y'=\mu Y+\frac{\mu r+s/B}{c}<Y\qquad(Y\ge1).
\tag{3}
$$

Thus a fully integral constant-height cycle cannot have every reversal
output in the positive crossing-seed range. It must have a reversal
from $W=-z$ to a positive $s\ge c/3$, forcing
$bz\ge(B-1)(2B-3)/9$. This is a uniform necessary large excursion,
not an exclusion of all such excursions. The height-31 counterword
has the small return $r=s=1$ and is correctly rejected by (3).

The first local test of an automatic small-output repair is false:
the positive integer pair $(213,35)$ at height 3 has literal next
values $(5,53)$, exponents 7 and 1, and the permitted normalized
reversal $-67\to13$. Its output exceeds the seed range for $c=7$.
These are local integer trajectories, not a globally closed source.
Hence a new bound on the large returns must use global closure;
it cannot follow from those single-step lift congruences alone.

Constant $H\ge21$ outside the sum-fold gcd condition, (1), and the
small-return theorem remains open. Changing heights require a further
operation, since both the forcing and the normalization can change.

## What the two conductor conditions do and do not imply

For an original rational source word, $S$-integrality is the $D$ condition
and $U$-integrality is the $M$ condition. The inverse odd-lift congruences
already hold in the localization at 2, because the original source values
are 2-adic units. If both coordinates are ordinary integers, the inverse
formulas therefore give ordinary odd integers. This does not license
discarding the inverse congruences when constructing an independent target:
the observation assumes that the coordinates came from the same source word.

At an integer source value, an affine target over $\mathbb Z[1/6]$ is
integral. [[theory/g0_cycles/L1080_affine_reconstruction_denominator_criterion/_index|The exact denominator criterion]]
therefore requires an integral target word before it constructs the
coefficient loop. It does not select such a word. This is also not a
prohibition on a selection rule using the full $M$ condition: the final
congruence for a selected target can depend only on its conductor even
when the rule selecting it used other information.

Nor is a general shorter target's conductor confined to $D$. At source
totals $(K,A)=(18,30)$, the matching-slope target $(12,20)$ has conductor
$517135$, with gcd 5 with $D=13085$ and gcd 59 with $M=52451$.
These are only eligible totals, not a constructed integral target.

The six forcing-59 words from L1075, read with forcing one, satisfy the
$D$ condition at $(t,a)=(3,5)$ but not the $M$ condition. No positive
three-letter word of total five has numerator divisible by five: the
six numerators are $19,23,29,31,37,49$. This refutes a supplier using
only that $D$ condition. The three rational unit witnesses at
$(t,a)=(10,16),(9,15),(23,37)$ satisfy the $M$ condition but not
the $D$ condition, with crossings $(|h|,|U|)=(3,1)$. They refute a
claim that the raw crossing difference alone must have magnitude below one.
Neither control refutes a supplier using full integer closure, and neither
is an impossibility theorem for every expression involving $U$.

## Mixed-coordinate splice test

A fixed coefficientwise affine half-period map has no $U$ term by the
return equations on the interface page. A nonlinear test is to take the
smaller of the two normalized terms in $S$, then remove its power of two
to obtain an odd source value. It chooses $x_{i+t}$ when $U_i>0$ and
$x_i$ when $U_i<0$.

Assume $M\mid\rho(w)$, so the crossing difference is an odd integer.
At a positive-to-negative crossing, write $x_i=2^H y+r$, where
$y=x_{i+t}>0$ and $r=U_i>0$. The crossing gives $3r<2^H-1$.
Since $y$ is a 2-adic unit, the current exponent is
$e=\nu_2(3r+1)<H$. The selected odd values across the splice are

$$
y\longmapsto x_{i+1}
 =3\,2^{H-e}y+\frac{3r+1}{2^e}>3y+1.
$$

This cannot be a literal positive-exponent $3x+1$ step. At the unit
crossing $(H,r)=(3,1)$ it is $y\mapsto6y+1$.
For the opposite choice, the larger normalized term, the splice is
$x_i\mapsto y_{i+1}$ and

$$
\frac{3x_i+1}{y_{i+1}}
 =2^f\left(2^H-\frac{2^H-3r-1}{3y+1}\right),
$$

where $f$ is the opposite source exponent. For an integer source $y\ge1$,
this lies strictly between $2^{f+H-1}$ and $2^{f+H}$, so it also cannot
be a literal step. These failures concern the proposed splice.
They do not contradict the existence of the source cycle.

Grouping more steps while keeping a target start equal to a phase of the
same primitive source cannot repair a strictly shorter literal return:
determinism would give that source value a shorter primitive period.
A useful correction must change the values, as L1077 and L1079 do.

A bounded rounding correction of the changing average also fails as a local
repair. For every integer $k\ge0$, take the two independent integer starts
$x_0=329+4608k$ and $y_0=41+576k$, with initial height 3.
Their first four exponent lists are $(2,1,1,3)$ and $(2,1,1,1)$,
so the heights are $(3,3,3,3,1)$. The initial average is the odd integer
$z_0=(x_0+8y_0)/9=73+1024k$. Its own literal four-step orbit has
the first list and ends at $z_4=47+648k$. The new average is
$S_4/Q_4=141+1944k=3z_4$. Thus its difference from the literal target is
$94+1296k$, unbounded with this fixed excursion and fixed denominator data.
All identities follow by four substitutions; no asymptotic estimate is used.
These are integer local trajectories, not globally closed source cycles.
They rule out a uniform bounded-error repair that starts at the exact
average and follows literal steps. They do not rule out a changed initial
value, larger nonlocal corrections or a rule consuming global closure.

## Second-fold test

Folding the sum loop again retains its actual forcings. For second-level
height $\ell_i$ its twisted forcing is

$$
C'_i=2^{-\min(\ell_i,0)}(Q_i-2^{\ell_i}Q_{i+t/2}).
$$

For the $(10,16)$ half-cell witness with full word
$(2,1,2,1,2,1,4,2,1,3,1,1,1,1,1,1,1,2,3,1)$,
the second height list is
$(0,-1,-1,-1,1,0,1,1,1,-1)$ and the forcing list is
$(7,8,1,-3,-3,-7,-8,-1,3,3)$. Its gcd is one. The second plus factor
is 499; the crossing twisted value is $-699/499$, at forcing 7.
Thus the hoped-for common forcing divisor is absent in this first test.
The $(9,15)$ and $(23,37)$ half cells cannot be split this way because
their lengths are odd. Full original integer closure would make the
second twisted values integral, but no bound excluding their possible
crossings is supplied here. The tower repair remains open at that input.

## Coupled ordinary returns at constant magnitude

[[research/g0_cycles/global_large_reversal_returns/_index|The ordinary-return arithmetic sketch]]
retains both source values through arbitrary large-output blocks. It gives
an exact positive difference recurrence, excludes one, three and five
reversals per half period and the balanced equal-length block family, and
records an actual-word rational obstruction to a uniform size argument.
The remaining ordinary-integer divisor problem is stated there with its
executed sparse-resultant and unequal-block first tests.
