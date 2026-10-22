---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/height_selected_returns
desc: An explicit binary-height word selector closes its local positive-zero exception; exact height, digit and moving-coordinate rank failures leave a full-carry switch budget open.
tags: []
sources: []
created: 2026-10-21T06:49:28Z
updated: 2026-10-21T06:49:28Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/height_selected_returns

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/_index|..]]

***

The target remains descent below the original odd start $n\geq3$ or a
climb above the given cap $M$, uniformly in both parameters. This page
defines an adaptive word rule, closes its local zero exception, and tests
three possible ways to pay for switching words. It does not prove the
remaining termination statement or exclude all positive cycles.

## A selected exit with a complete local theorem

At a positive odd anchor $x$, put $H=\lfloor\log_2x\rfloor+1$ and read
complete maximal odd-climb/even-descent runs until the first boundary at
length $a\geq H$. Call that actual word $w(x)$, with $K$ odd steps, and
write

$$
F_w(t)=\frac{3^Kt+c}{2^a},\qquad
N_w(t)=(3^K-2^a)t+c.
$$

This is a definite rule using the whole integer $x$. In particular,
$x<2^a$: the input is the least nonnegative representative of its parity
cylinder, so it has no unconsumed higher binary quotient. That fact alone
does not say its output is smaller.

[[theory/g0_cycles/L867_height_selected_word_exits/_index|L867]], author
tier 0, proves for every odd $x\geq3$ that $N_w(x)\ne0$, and that its
exact maximal number of complete copies is

$$
r(x)=\left\lfloor\frac{\nu_2(N_w(x))-1}{a}\right\rfloor\in\{1,2\}.
$$

If $3^K<2^a$, then $r(x)=1$. Its new input beyond the elementary
accelerator L865 is L328's effective irrationality measure, with its
qualified source standing. A hypothetical selected-word period would
have $K<4h(n)$ at its global minimum $n$, then $K<560$ and $n<100000$.
The exact finite descent reduction closes that exception. A longer cycle
whose full word is never selected is not excluded.

Define the accelerated renewal by $E(x)=T^{ar(x)}(x)$. While applying it,
stop if any actual value falls below the original $n$ or a climb exceeds
$M$. Keep the original floor $n$ when changing anchors. For a hypothetical
bounded-climb survivor, every renewal is finite and the next full integer
state is defined; no positive selected-word zero remains to be disposed of.
This closes the local construction, leaving its inter-word behavior open.

## An infinite height-rank failure

For $r\geq2$ put $x_r=8^r-5$. Its height is $3r$, and its selected word is

$$
w_r=(110)^{r-1}11000=(110)^r00,
\qquad
y_r=T^{3r+2}(x_r)=\frac{9^r-5}{4}.
$$

Indeed, after $i<r$ occurrences of $110$ the formal value is
$9^i8^{r-i}-5$. The first $r-1$ complete raw runs have type $(2,1)$.
At the last one the peak is $2(9^r-5)$, whose binary valuation is exactly
3, giving final type $(2,3)$. The preceding boundary $3r-3$ is below the
selected height and the last boundary $3r+2$ is above it. This keeps the
extra even descent that the bare $(110)^r$ prefix omits.

For $r\geq12$, $9^r>4\cdot8^r$, so $y_r>x_r$. Every preceding raw-run
endpoint also exceeds $x_r$; each intervening run rises and then falls
between its endpoints. Thus all positive-time values exceed $x_r$ and
every climb has length two.

Restrict to $r\equiv14\pmod{16}$. Since $9^r\equiv49\pmod{128}$,
$y_r\equiv11\pmod{32}$, so both endpoints have exact next type $(2,1)$.
They are both coprime to 3. The affine data are

$$
p=9^r,\quad q=4\cdot8^r,\quad c=5(9^r-8^r),
\qquad
N_{w_r}(x_r)=8^r(9^r-4\cdot8^r+15).
$$

The last parenthesis has binary valuation 6; hence
$\nu_2(N_{w_r}(x_r))=3r+6$ and the exact maximal copy count is one.
These are also actual transitions of $E$.

Now $y_r/x_r\to\infty$. Therefore no rank satisfying
$c_1x^\alpha\leq R(x)\leq c_2x^\alpha$ for fixed positive
$c_1,c_2,\alpha$, independent of the initial start, can decrease at every
admissible renewal. The same family
defeats $R(x)=\log x+o(\log x)$, since
$\log y_r/\log x_r\to\log9/\log8>1$.
This does not rule out arbitrary dependence on the digits or history,
or a rank restricted to states reachable from one fixed start.

**Post-mortem.** Reading enough parities to exhaust the input quotient
does not exhaust the future carry. The affine additions and multiplications
produce a larger next integer even with the same next raw type. A renewed
word must account for that actual carry; a height debit alone cannot do it.

## Digit and moving-coordinate failures

The proposed digit-count repair also fails on an actual selected exit:

$$
1152771578875\longmapsto1332496451243.
$$

The selected word has length 41 and 26 ones, with raw types
$A^3BA^8BC$, where $A=(2,1)$, $B=(1,1)$ and $C=(2,2)$.
All intermediate values exceed the start, both endpoints have type $A$,
the start is coprime to 3, and binary digit count rises from 22 to 24.
Its maximal selected-word copy count is one. Thus lexicographic descent
in digit count and integer value fails as well.

The exact word coordinate retains more information. Define
$R(x)=\operatorname{free}_3(|N_{w(x)}(x)|)$, where
$\operatorname{free}_3$ removes all powers of 3 from a nonzero positive
integer. For the actual selected anchors beginning at 31,

| Anchor $x$ | Selected endpoint | Length $a$ | $N_{w(x)}(x)$ | $R(x)$ | $R(x)/2^a$ |
| --- | --- | --- | --- | --- | --- |
| 31 | 121 | 6 | 5760 | 640 | 10 |
| 121 | 175 | 9 | 27648 | 1024 | 2 |
| 175 | 167 | 8 | -2048 | 2048 | 8 |

Every copy count is one. These three words stay above the original floor
31 and have climbs at most five. The unnormalized rank increases on the
first transition, and the normalized one increases on the second.
The normalization equals
$\operatorname{free}_3(|E(x)-x|)$ for these one-copy exits; its sign-free
absolute value does not pay for changing the anchor.

**Post-mortem.** These failures concern the newly selected word itself,
not a fixed polynomial catalogue or the coordinate of a whole prefix at
one fixed origin. L866 alone did not exclude this adaptive rule. Keeping
the full word fixes local repetitions, but taking its 3-free magnitude,
with or without the denominator normalization, still loses the switch cost.

## A proposed cap budget and its failure

A stronger attempted certificate was: fewer than $M$ complete renewals
can remain above their original floor while every encountered climb has
length at most $M$. It would give a horizon depending on height through
the selected word lengths. The actual counterexample at $M=5$ is

$$
827503\to9554395\to6128635\to3931193\to1120735\to1278031.
$$

These are five successive selected exits, each with maximal copy count
one. Their lengths are $25,26,26,24,22$ and their odd counts are
$18,16,16,14,14$. Every intermediate value is strictly above 827503,
every climb is at most five, and the next climb at the final anchor is
four. The initial integer is coprime to 3. This is a counterexample to
that proposed budget, not a cycle or an infinite survivor.

Keeping the original floor is essential even in the shorter example
$31\to121\to175\to167\to911\to325$. It has five complete renewals at
cap six before the actual trajectory falls below 31. Stopping when 175
falls to 167 would not prove descent below the original start.

**Post-mortem.** The largest encountered climb is not a resource consumed
by renewal. A large first rise can finance several later contracting
words, followed by a fresh rise, without increasing that maximum. Simply
replacing $M$ by a larger fitted count would supply no amortization proof.
The counterexample leaves general cap-dependent budgets open.

## Exact remainder and next construction

The retained state for further work is the original floor, the current
integer anchor, its actual selected word, and its entire signed return
coordinate. The exit and reselection operations are explicit and the local
zero case is closed by L867. At each exit, the same-word 3-free coordinate
decreases by $2^{ar}$; the newly selected coordinate must be recomputed
from the full integer endpoint. The examples above show why a local
decrease is not a payment for that recomputation.

What remains is either a well-founded inequality on these actual states
which pays for all reselections, or a cycle-specific arithmetic
restriction on their closed chains. Neither has been supplied. This is
the surviving construction after failed concrete rank and budget tests,
not a claim that giving the state a larger name makes its termination
easier. The next useful test must supply such an inequality and survive
the retained chains; another finite search with no survivor would not
discharge its unbounded quantifiers.

The further
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/digit_regeneration|binary-run and repetition-compression tests]]
make that carry issue explicit. L868 gives actual selected cap-four exits
whose input runs are bounded by seventeen while arbitrary higher output
digits are regenerated. The primitive repeated word does retain a local
decrease, but its next switch and both natural compressed-coordinate
ranks have exact failures. The full switch obligation remains open.

The [L867 evidence](../../../../../theory/g0_cycles/L867_height_selected_word_exits/evidence/main.py)
reconstructs all displayed integer witnesses and the sampled family
members. Its prose proof, rather than the finite samples, proves the
all-length family and the selected-zero exclusion. All new results here
remain author-recorded; no whole-target solution or route failure is asserted.
