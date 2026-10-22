---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_repair_boundary
desc: |
  Finite coalescence does not supply a periodic integer boundary.
  Exact inverse fibers reject reuse at a unit-displaced endpoint;
  padding a collision catalog to make it contractive loses its integer
  guards. Repeated local surgery has a separate conductor obstruction.
  Changed-separator transfers have explicit integer and height tests;
  an all-cycle periodic repair remains unconstructed.
tags: []
sources: []
created: 2026-10-21T19:16:17Z
updated: 2026-10-21T19:16:17Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_repair_boundary

The attempted theorem is the full periodic-repair link toward
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]]:
construct, from every hypothetical nontrivial positive integer cycle, a
positive integer periodic orbit with a strictly smaller minimum and the
same eventual cycle. The deciding issue is the integer periodic boundary,
including every elapsed step. The constructions below do not supply it.
All arguments here are author-recorded by Plasma AI, tier 0.

This tests the candidate following the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/proportional_prefix_phase|unpaid
actual-return term]]. It supplies no signed phase estimate. The new
restrictions concern specified ways to complete a finite repair; they do
not refute every periodic-repair method or exclude a nontrivial cycle.

## The consumer and the literal state

Use the shortcut map `T(x)=(3x+1)/2` for odd integers and `T(x)=x/2`
for even integers. A binary word `v` of length `B` and weight `L` has

\[
 F_v(x)=\frac{3^Lx+S(v)}{2^B},\qquad
 S(v)=\sum_{i=1}^{L}3^{L-i}2^{b_i},
 \quad 0\le b_1<\cdots<b_L<B.                    \tag{1}
\]

If both `x` and `F_v(x)` are integers, reduction modulo two forces
the first letter to be the parity of `x`. Applying that branch and
dividing by two proves the remaining guards inductively. Positive `x`
then gives a literal positive path. The same argument says that the
integer origins for `v` form one residue class modulo `2^B`.

Two periodic points whose forward orbits meet belong to the same cycle.
Indeed, each point already lies on its eventual cycle, and determinism
identifies the two eventual cycles at their common point. Thus their
cycle minima agree, even if their periods or meeting times differ.
The proposed strictly smaller periodic coalescer would contradict this.
A smaller transient coalescer does not.

Consequently the universal proposed construction has no proved slack:
it implies L526, and L526 makes its nontrivial input class empty. This
equivalence is a scope statement, not progress on the construction.

For synchronized actual paths put `y_i=x_i-delta_i`, with parities
`b_i` and `c_i`. The exact transition is

\[
 2\delta_{i+1}
   =3^{c_i}\delta_i+(b_i-c_i)(2x_i+1).             \tag{2}
\]

It requires `y_i>0` and `delta_i=b_i-c_i (mod 2)`. Signed
intermediate differences are allowed. A retimed path must first record
its physical time and input phase; matching labels alone does not align
(2). Once two literal paths meet, their later differences are zero.
Periodic boundary conditions cannot be inferred from this forward fact.

## Repeating a finite repair solves a different equation

Let `0<d<n`, and suppose a literal word satisfies `F_v(n-d)=n`.
Write `F_v(x)=qx+beta`, where `q=3^L/2^B`. Such a path contains
an odd step, so `beta>0`; also `q!=1`. Its repeated-word fixed point is

\[
 z_v=\frac{\beta}{1-q}
     =n+\frac{qd}{1-q}.                           \tag{3}
\]

For `q<1` the marked fixed point exceeds `n`. For `q>1` it is
negative. In neither case is the original starting value `n-d` the
periodic boundary. Pasting copies backward from the common endpoint gives

\[
 F_v^{-r}(n)=n-d\sum_{j=0}^{r-1}q^{-j}.           \tag{4}
\]

For `q<1` positivity fails by `r=ceil(n/d)`, possibly earlier.
For `q>1`, (4) tends to the negative value (3), so positivity fails
as soon as
`q^r >= (n-z_v)/(-z_v)`. Integrality can fail before either bound.
Resetting the state to `n-d` between copies would insert a different
operation into the shortcut path.

For an exact rational control take `w=11100`, with fixed point `19/5`,
and the unit repair `v=01101`. The repaired finite path is

\[
 14/5\longrightarrow7/5\longrightarrow13/5
 \longrightarrow22/5\longrightarrow11/5
 \longrightarrow19/5.
\]

The periodic fixed point of `v` is `46/5`. Its first three backward
copies ending at `19/5` start at `14/5`, `218/135`, `766/3645`;
the fourth starts at `-143158/98415`. All rational branch claims use
the reduced numerator's parity, on odd-denominator rationals. This is a
control of the calculation, not a positive integer cycle counterexample.

Equation (3) concerns the marked phase, not the global minimum.
For example, periodize a single repair in two copies of `11100`:

\[
 w=1110011100,\qquad v=0110111100.
\]

Their fixed points are `19/5` and `370/59`, respectively, but the
second cycle has minimum `185/59<19/5`. A claim that every phase
increases would therefore be false. Positive integrality and eventual
coalescence are separate obligations even when a rational minimum falls.

## Changing the repair does not preserve its endpoint address

Suppose `F_v(a)=n` with integer `a,n`. For any integer `delta`,

\[
 F_v^{-1}(n-\delta)
       =a-\frac{2^B\delta}{3^L}.                 \tag{5}
\]

Since `2^B` is coprime to `3^L`, this is an integer exactly when
`3^L` divides `delta`. It is a positive literal preimage exactly
when that divisibility holds and the displayed value is positive.
This is an exact fiber condition, not an estimate on the number of
available words.

In particular, **no word with an odd step that has an integer preimage
of `n` can also have an integer preimage of `n-1`**. This permits
arbitrary word lengths, odd counts, overlaps inside a word, and integer
origins on either side of `n`. Switching among such words does not
repair the unit displacement. A pure-even word is the exception: its
preimage of `n-1` is `2^B(n-1)`, and its preimage of `n` is
`2^B n`, which is not a smaller coalescer.

Thus a catalog enumerating repairs into the original endpoint is not a
catalog of repairs into a new endpoint. An off-address inverse operation
must construct new words and prove their guards. For a general
displacement, (5) does not give a nonrenewable digit budget: changing the
integer origin and subsequent displacement can create new divisibility.

## Making a finite collision catalog contractive

A second attempt chooses a finite collection of literal repairs into one
phase `n`, pads them with complete input periods, and seeks a periodic
point of their contracting real maps. The real fixed point exists, but
the following exact obstruction prevents the proposed integer finish.

Let each catalog word `v` satisfy

\[
 F_v(n-d_v)=n,\qquad
 0\le d_v\le D,\qquad
 q_v=3^{L_v}/2^{B_v}\le\rho<1,                    \tag{6}
\]

where `n,d_v,D` are integers and the origins are positive. Consider
any finite cyclic concatenation of these words, containing a word with
positive `d_v`. Write its boundary values as `z_i=n+h_i`. The
fixed-point equations are

\[
 h_{i+1}=q_i(h_i+d_i),\qquad h_r=h_0.             \tag{7}
\]

Unrolling around the cycle, whose slope product is less than one,
shows that every `h_i` is strictly positive. For `H=max_i h_i`,
(7) gives

\[
 0<h_i\le H\le\frac{\rho D}{1-\rho}.             \tag{8}
\]

If all boundary states were integers, (7) would also give

\[
 3^{L_i}\mid h_{i+1}.                            \tag{9}
\]

Therefore no integer periodic boundary exists whenever

\[
 \min_v3^{L_v}>\frac{\rho D}{1-\rho}.             \tag{10}
\]

This covers varying clocks and odd counts, and arbitrary ordering and
repetition of the catalog words. It uses their actual common endpoint
and integer decrements. It does not cover arbitrary off-address words,
unbounded catalogs without (6), or repairs with negative decrements.

The padding obstruction has an explicit parameter. Suppose the input
cycle word has `P=2^A`, `Q=3^K`, `Delta=P-Q>0`. For a finite
catalog with `D>=1`, let `q_max` be the maximum original slope and set

\[
 s=\max\left\{D+1,
          \left\lceil\frac{2Qq_{\max}}{\Delta}\right\rceil
          \right\}.                             \tag{11}
\]

Append `s` copies of the input period after each repair. Every word
still starts at `n-d_v` and ends at `n`, with its exact physical
length increased by `sA` and its odd count by `sK`. Bernoulli's
inequality gives

\[
 (Q/P)^s\le\frac{1}{1+s\Delta/Q},\qquad
 q_v(Q/P)^s\le\frac{q_{\max}}{1+2q_{\max}}<\frac12.
\]

Also `3^(L_v+sK)>=3^s>D`. Apply (10) with `rho=1/2`.
**Every nontrivial cyclic concatenation of the padded catalog has a
nonintegral periodic boundary.** If all decrements are zero, its only
fixed boundary is `n`, and its literal output is the original cycle.

There is a second way to see where the real construction loses its
integer domain. An admissible integer origin for a padded word must be
`n-d_v (mod 2^(B_v+sA))`. A periodic real boundary lies at
`n+h_i`, with `0<h_i<=D`. But

\[
 0<h_i+d_v\le2D<2^{B_v+sA},
\]

so an integer such boundary satisfies no branch guard. The small real
invariant interval contains none of the required integer origins.
Real contraction is not preservation of the discrete domain.

This rejects the stated padding-and-contraction supplier. It does not
say that a finite repair is false or that every unpadded varying-clock
operation has been classified.

## A bounded past needs its own construction

A finite criterion would suffice for the periodicity obligation. If
`B>=m` is an integer and an actual history

\[
 z_{-B},\ldots,z_{-1},z_0=m\in\{1,\ldots,B\},
 \qquad T(z_i)=z_{i+1},                           \tag{12}
\]

is constructed, two of its `B+1` states agree. The repeated state
lies on a cycle, and determinism keeps the remaining states, including
`m`, on it. Together with coalescence into the input cycle and
`m<min C`, this would yield the required contradiction.

The predecessor choices are exact:

\[
 \mathcal P_B(y)=\{2y:2y\le B\}
 \cup\{(2y-1)/3:y=2\pmod3,\ 2y-1\ge3\}.          \tag{13}
\]

Their enumeration does not construct a path of length `B`. A bound
that grows whenever a path gets stuck does not give (12).

One concrete selector copies the preceding input parity whenever its
inverse is an integer, and uses the even inverse when that odd inverse
fails. It does not inherit boundedness even when both the input and the
new point are periodic. Use the input phase `n=2` of `2,1,2`,
and the new point `m=1`. At each pair of backward steps the selector
first encounters the unavailable odd inverse of `4^r`, and then copies
an even inverse. Its values are `1,2,4,8,...`. The bounded correct
history of `1` uses a different phase. This control does not meet the
strictly smaller-cycle-minimum hypothesis; it rejects the proposed
phase-copying invariant, not the full construction.

A second selector chooses the legal positive predecessor closest to the
preceding input value, breaking ties toward the smaller value. On the
`19/5` rational cycle, starting at `14/5`, it gives numerator sequence

\[
 14,28,56,112,73,47,94,61,39,78,156.
\]

The third inverse step exceeds the input maximum `76`. At numerator
`39` it enters a multiple of three, after which only doubling is
available in this lattice. Thus neither closeness to the input phase
nor avoidance of a forced odd branch supplies the proposed height
invariant. This selector remains unproved on nontrivial positive integer
cycles; the rational test only rejects a proof using the shared
real-height and fixed-lattice hypotheses alone.

Local coalescence cannot supply this bound by itself. For every odd
`d>=1`, put

\[
 n=7\,2^d-1,\qquad m=n-1.
\]

The actual prefix of `n` is `1^d00`: the odd run ends at
`7*3^d-1`, which has exactly two factors of two. The word
`0 1^(d-1)01` from `m` reaches the same endpoint. Its carry exceeds
that of `1^d00` by `3^d`, proving this assertion also directly
from (1). Yet `3` divides `m`. A positive multiple of three has
no odd predecessor, and doubling preserves that property. Its entire
positive past is therefore

\[
 m,2m,4m,8m,\ldots.
\]

For any fixed `B>=m`, no history in `[1,B]` has more than
`floor(log_2(B/m))` edges. The family is unbounded and includes
arbitrarily long exact odd runs. These are actual finite positive paths,
not assumed periodic inputs. They refute a bounded-past conclusion from
the local data alone; an implication using nontrivial positive integer
periodicity in addition remains unproved.

Even the input cycle's height is not a bound in the rational relaxation.
In the `19/5` control the input maximum is `76/5`. Restrict ancestors
of `14/5` to the lattice `(1/5) Z` and this height. Their successive
numerator sets are exactly

\[
 \{14\},\{28\},\{17,56\},\{34\},\{21,68\},\{42\},\varnothing.
\]

All allowed branches are included. This is a scoped counterexample to
that real-height/lattice inference, not to an integer-cycle theorem.

## Accepted separator transfers and the missing renewal

The carry `S(u)` in (1) is exactly the carry `C(u)` in
[[theory/g0_cycles/L973_separator_clock_transfer/_index|L973's
changed-endpoint transfer]], with the same forward shortcut convention.
For `r>=2`, `b>=1` and `0<=t<b`, it compares

\[
 w=1\,0^{b-1}1^{r-1},\qquad
 v=1\,0^{b-t-1}1^{r-1}0^t.
\]

Both clocks are `b+r-1` and both odd counts are `r`. If the actual
word `w` sends `x` to `n`, and `d` is an integer with `n-d>0`,
the unique changed origin is `y=x-D`, where

\[
 D=\frac{2^{b-t}}{3^r}
 \left[2^{r-1+t}d-(2^t-1)(3^{r-1}-2^{r-1})\right].
\]

The changed word is a positive integer path exactly when `D` is an
integer, and it starts below `x` exactly when `D>0`. Positivity
follows by reading integral predecessors backwards from the positive
integer endpoint; positivity of an arbitrary rational endpoint would
not suffice for that inference. Intermediate differences from the
reference path can have either sign.

For an accepted decreasing transfer, L973 proves that every intermediate
state is at most `(3/2)^r(x+1)-1`. Thus a fixed reference period with
block origins at most `M` and block odd counts at most `R` gives
one integer ceiling

\[
 H=\left\lceil(3/2)^R(M+1)-1\right\rceil
\]

for every constructed decreasing transfer. If accepted transfers through
all required earlier blocks supplied a whole past with at least `H`
edges, (12)'s finite-state argument would make its terminal point
periodic. The height bound is therefore a usable conditional interface;
it does not prove the totality of the transfer choices.

At unit displacement `d=1`, positive integral acceptance occurs exactly
for `r=2` and `t=3 (mod 6)`. Copying `s` further odd inverse steps
then requires `3^s|D`, so this operation needs `b>=3^(s+1)+1`.
Its positive integer family at every depth changes the input and
separator length with the depth. It is not a whole bounded past of a
fixed point. The [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/separator_renewal|renewal
tests]] retain an exact positive rational two-block example: every
available decreasing first transfer loses integer acceptance at the
next separator. This refutes the tested renewal invariant on its stated
rational lattice, not the positive-integer cycle theorem. The other
selector and padding failures there have the same explicit scope limits.

For the least-basin consumer, an infinite past is unnecessary. If the
changed endpoint `n-d` is already in the input cycle's basin, an
accepted inverse block puts `y` in that basin too. To contradict its
least member `m`, the construction must propagate through the entire
actual prefix to `x=m` and give `D>0` there, or produce another
whole-word origin below `m`. A decrease from a later phase `x>m`
does not suffice. L973 alone gives no initial common basin, no forced
sequence of accepted transfers and no coverage of the missing-block
complement. Its two displaced endpoints do not automatically coalesce.

## Periodic surgery without eventual coalescence

Dropping eventual coalescence allows a different consumer: choose a
nontrivial cycle with globally least minimum and construct another
nontrivial integer cycle with a smaller minimum. This still needs an
actual construction, but the local surgery has a precise arithmetic
test before one can claim it supplies that consumer.

Let a cycle word `w` start with `1^d00`, suppose its fixed point
`n` is a positive integer, and write
`P=2^A`, `Q=3^K`, `Delta=P-Q`.
For the descent consumer, additionally require `n=min C`; the
arithmetic obstruction below does not need that extra hypothesis.
Replacing that block by `0 1^(d-1)01` changes `S(w)` by `Q`.
In `r` copies of `w`, make this change in any nonempty subset
`I` of the copy positions. The total carry change is

\[
 E_I=\sum_{i\in I}P^iQ^{r-i},\qquad
 h_I=\frac{E_I}{P^r-Q^r},\qquad
 0<h_I\le\frac Q\Delta.                          \tag{14}
\]

Since `Q` divides `E_I` and is coprime to `P^r-Q^r`, an
integer `h_I` must be a positive multiple of `Q`. If `Delta>1`,
(14) is smaller than `Q`, a contradiction. Thus **no number of
repeats or selection of copies makes this same-phase unit surgery
preserve an integer fixed point**. This includes the tempting choice
of only the first copy, whose rational fixed-point displacement tends
to zero as `r` increases.

For `K>=1`, `Delta=1` forces `(A,K)=(2,1)`: for `A>=3`,
`3^K+1` is either `2` or `4 (mod 8)`, and the cases `A<=2`
are immediate. That word has no `100` block. Hence the exception
does not furnish a positive cycle to which this surgery applies.

Different physical phases would instead give a sum of changes
`2^a 3^(K-j)`, where `j` is the preceding odd count. Selecting a
sum divisible by the full conductor, with a small enough quotient and
an actual decrease of the minimum, is an additional arithmetic problem.
The same-phase proof does not cover it. In particular, if the first
bit is changed from one to zero and the total change is `h*Delta`
with `0<h<n`, the new first even step gives `(n+h)/2<n`.
This is a valid sufficient interface, not a proved selection rule.
Equal length and weight would prevent a nontrivial input from producing
the trivial cycle. At successive odd points `x_i`, let `a_i` be
the number of shortcut steps to the next odd point. Multiplying
`2^(a_i)x_(i+1)=3x_i+1` gives
`2^A=product_i(3+1/x_i)<=4^K`. Equality requires every odd point
to be one. Thus a nontrivial positive cycle has `A<2K`, whereas
the trivial cycle has `A=2K`. Words lacking the initial block are
also uncovered.

## Post-mortem and live sketch

The final periodic-coalescence implication is held, but its all-cycle
supplier is not. Three attempted completions fail at different points.
Repetition changes the fixed-point equation. Varying integer collision
words does not transport their endpoint residue, and making a finite
catalog uniformly contractive empties its required integer boundary.
A bounded past remains unconstructed: the phase-copying selector loses
a correct periodic clock, the closest-predecessor selector has no
inherited height invariant, and the local unit-neighbor family has an
infinite doubling past. Periodic same-phase surgery can
lower a rational minimum after rotation, but its full conductor prevents
integer closure for every number of copies.

L973 pays the height of an accepted changed-separator block, including
its intermediate states. The remaining whole-past obligation is total
accepted renewal, which the local height bound does not supply. In the
least-basin alternative, a finite accepted chain below the fixed basin
minimum would suffice; that chain is also unconstructed.

These results decide the named suppliers. No cycle-excluding link has
moved, no strict signed estimate is obtained, and no finite range of
nontrivial cycle cells is claimed closed. The unrestricted repair
requires an off-address operation through earlier separators or a
different clock, a bound on its whole past or its actual periodic
boundary, and comparison with the original global minimum. It must also
cover words without the selected `1^d00` block, and any shorter-run
complement imposed by a proposed local theorem. Repeating a word does
not lengthen its maximal odd run.

No credible construction of all these properties follows from the
identities proved here. Retrying a fixed catalog, padding it further, or
enlarging an ancestor census is not a repair. A further attempt must name
how nontrivial positive integer periodicity forces new admissible branch
choices, or supply the separate conductor-preserving surgery selection.
Neither existence assertion is adopted as a new proved or easier premise.
The distinct
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/basin_minimum_repair|least-basin
consumer]] removes the periodic-output requirement by minimizing over
all eventual basin members. It retains an equivalent all-integer
existence problem: a smaller finite coalescer must actually be forced.
Its tested fixed-word, new-address, return-coordinate and rounded-companion
constructions leave that requirement open.
The original signed phase and integer occupation estimates retain their
own open standing in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/_index|combined
sketch]].

The route's
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/evidence/_index|evidence]]
retains the exact controls, tests the literal difference recurrence and
inverse fibers, and checks the displayed finite catalog and repeated-word
identities. The infinite restrictions rest on the proofs above, not a
finite search for cycles.
