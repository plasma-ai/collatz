---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/changed_endpoint_selectors
desc: |
  Exact failures of phase ceilings, arbitrary-clock smaller separator
  returns, and inverse rules that only insert shortcut time.
tags: []
sources: []
created: 2026-10-21T21:00:42Z
updated: 2026-10-21T21:00:42Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/changed_endpoint_selectors

The route tested here would construct a bounded whole positive integer
past through a smaller coalescing point. A bound must hold independently
of the number of input periods traversed. All arguments are author work
by Plasma AI; the full periodic-coalescence link remains open.

## Largest safe predecessor below the reference phase

At an odd reference phase `x`, with previous odd phase
`x'=(2^a x-1)/3`, construct predecessors of the current displaced
endpoint `y` as `(2^ell y-1)/3`. Choose the largest positive odd
integer predecessor below `x'` that is not divisible by three. If there
is none, the proposed bound fails. Continuing with the smallest positive
predecessor not divisible by three is a diagnostic, not a repair of the
invariant. No original-endpoint word is reused automatically.

The claimed invariant would be `0<y_j<x_j` at every odd phase. For
a reference odd maximum `M`, it would bound every intervening shortcut
value by `(3M+1)/2`. Its unproved assertion is the availability of a
branch inside that bound.

The following exact control uses the fixed lattice `(1/5)Z`. On
numerators the literal rational map is

\[
 T_5(z)=\begin{cases}z/2&z\text{ even},\\(3z+5)/2&z\text{ odd}.
 \end{cases}
\]

Dividing values by five restores the literal `+1`. This is a rational
control, not a positive integer cycle. The input cycle has numerators
`19,31,49,76,38` and word `11100`. At phase `49/5`, the point
`44/5` coalesces after three steps: the original word is `100`, the
new word `001`, and both end at `19/5`. Removing its two initial
even steps gives the odd coalescer `11/5`, with a one-step forward clock.

Starting from that odd coalescer, the rule gives the following backward
trace. Every displayed value and maximum is a numerator over five;
clocks are elapsed shortcut steps from `11/5` and from reference `49/5`.

| Step | Reference phase | New phase | Reference exponent | New exponent | Reference clock | New clock | Maximum on new block |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 31 | 13 | 1 | 2 | 1 | 2 | 22 |
| 2 | 19 | 7 | 1 | 1 | 2 | 3 | 13 |
| 3 | 49 | 17 | 3 | 3 | 5 | 6 | 28 |
| 4 | 31 | 89 | 1 | 4 | 6 | 10 | 136 |
| 5 | 19 | 473 | 1 | 4 | 7 | 14 | 712 |
| 6 | 49 | 629 | 3 | 2 | 10 | 16 | 946 |
| 7 | 31 | 3353 | 1 | 4 | 11 | 20 | 5032 |
| 8 | 19 | 4469 | 1 | 2 | 12 | 22 | 6706 |
| 9 | 49 | 5957 | 3 | 2 | 15 | 24 | 8938 |

The first failure is step four. From `17/5`, exponent two gives
`21/5`, whose numerator is divisible by three; the smallest predecessor
avoiding that trap is `89/5`, already larger than `31/5`. Thus the
first, second and third input periods have new boundaries `17/5`,
`629/5`, `5957/5`; no endpoint was reset between periods. The signed
difference formula on the index page holds at every row.

**Post-mortem.** Avoiding the permanent doubling trap does not make the
phase-bound branch set nonempty. The counterexample rejects that real
and fixed-lattice invariant. An integer-cycle argument would need to
use a property absent from this rational cycle; the hypothesis that the
reference cycle is integral is not supplied by the rule. The next test
removes the one-odd-step and clock restrictions while retaining a
separator height bound.

## Arbitrary clocks do not supply a smaller separator return

At reference minimum `19/5`, its unit coalescer `14/5` has odd part
`7/5`. Consider the more permissive requirement that each whole backward
return end at a positive odd point below `19/5`, allowing any positive
shortcut time, any odd count and arbitrarily large intermediate values.

There are only nine possible odd boundary numerators. Their complete
forward tails into the displayed cycles are:

| Numerator | Forward path to a certified cycle |
| --- | --- |
| 1 | `1 -> 4 -> 2 -> 1` |
| 3 | `3 -> 7 -> 13 -> 22 -> 11 -> 19` |
| 5 | `5 -> 10 -> 5` |
| 7 | `7 -> 13 -> 22 -> 11 -> 19` |
| 9 | `9 -> 16 -> 8 -> 4` |
| 11 | `11 -> 19` |
| 13 | `13 -> 22 -> 11 -> 19` |
| 15 | `15 -> 25 -> 40 -> 20 -> 10` |
| 17 | `17 -> 28 -> 14 -> 7 -> 13 -> 22 -> 11 -> 19` |

The third terminal cycle is `19 -> 31 -> 49 -> 76 -> 38 -> 19`.
Determinism makes these finite tails a certificate about **all** future
times of every candidate, not a stopping-time cap.

The only positive-time odd ancestors of `7/5` below `19/5` are
`3/5` and `17/5`. Neither has any positive-time odd ancestor below
`19/5`. If multiples of three are excluded, only `17/5` is available
at the first return; the second return is impossible. A third cannot
start. This holds even with unbounded intermediate excursions and clocks.
The divided local candidate `(19/5-2)/3=3/5` also coalesces with
`19/5` after five steps, with word `11101` and four odd branches.
Its numerator is divisible by three, so all of its ancestors in this
lattice are doublings. Choosing that candidate does not repair the control.

**Post-mortem.** Removing the local clock and count restrictions does
not force the desired boundary return. The selected coalescer is
transient, and a bounded whole history would incorrectly make it periodic.
This is a rational-domain failure, not a disproof of a rule that genuinely
uses positive integer periodicity. The next attempt constructs a new word
at each endpoint by changing its clock, then checks real growth explicitly.

## Terminal padding at the current endpoint

Let an actual positive integer periodic word `w` fix `n>2`, with
length `A`, odd count `K>=1`, `P=2^A`, `Q=3^K` and carry
`S=(P-Q)n>0`. Inverting the newly constructed word `w0^t` at the
current endpoint `y` gives

\[
 G_t(y)=\frac{P2^t y-S}{Q}
       =n+\frac P Q(2^t y-n),\qquad t\ge0.
\]

This really changes the endpoint word; it is not reuse of a finite
collision word. A periodic positive integer phase is not divisible by
three, since a multiple of three has only successive doublings as
ancestors. Consequently `S` is a unit modulo three. If `3|y`, no
padding exponent works. If `3` does not divide `y`, integrality is
equivalent to `P2^t y=S (mod Q)` and has one exponent class modulo
`2*3^(K-1)`. Indeed two generates the units modulo `3^K`: its order
is `2*3^(K-1)`, as follows by factoring `4^(3^h)-1` and increasing
the three-adic valuation by one at each cubing.

For the unit seed `y=n-1`, exponent zero is nonintegral because
`Q` does not divide one. Every legal exponent has `t>=1`, and

\[
 G_t(n-1)-n\ge\frac P Q(n-2)>0.
\]

Once a new endpoint exceeds `n`, every subsequent exponent satisfies

\[
 G_t(y)-n\ge\frac P Q(y-n),\qquad P/Q>1.
\]

Thus either the next integer branch fails or every completed infinite
continuation escapes every bound. Modular solvability does not repair
the real invariant.

On the rational `11100` control, using numerator carry `5C(w)`,
the least nonnegative padding exponents at the successive current
endpoints are `13,7,17`. Starting from numerator `14`, the three new
origins are `135923,20620019,3203208450803`, with cumulative shortcut
clocks `18,30,52`. The full block maxima are
`458752,69592576,10810828521472`, all over five. These are actual words.
The exception `n=2` is necessary: at the trivial phase with `w=01`,
the seed `1` gives exponents `1,0,0`, origins `2,2,2` and clocks
`3,5,7`.

## Any inverse retiming that never shortens a step

The growth argument extends beyond terminal padding. Write a positive
integer cycle at odd reference phases with inverse exponents `a_j>=1`
and start from `y=n-1`, where the reference odd endpoint is `n>2`.
Require one inverse odd branch per reference odd branch and let every
new exponent satisfy `ell_j>=a_j`.

At the first branch, `ell_1=a_1` would subtract `2^(a_1)/3` from
an integer reference predecessor, so it is nonintegral. For every legal
first exponent, `ell_1>=a_1+1`, and the new value exceeds its reference
by at least `2^(a_1)(n-2)/3>0`. Thereafter, if `y>x`,

\[
 R_\ell(y)-R_a(x)
 =\frac{2^\ell y-2^a x}{3}
 \ge\frac{2^a}{3}(y-x),\qquad\ell\ge a.
\]

Every full input period multiplies the positive excess by at least
`2^A/3^K>1`. No complete infinite path of this type is bounded.
This statement allows arbitrary choices of the larger exponents and
does not assume a fixed catalog or a particular residue selector.

**Post-mortem.** Recomputing a legal clock at each changed endpoint is
insufficient if every alteration only adds time. A viable successor must
shorten some inverse steps, change the odd count or use another phase
invariant. The separator transfer in L973 takes the first option: it
moves time from an earlier separator into a later inverse step. Its
local success and failed full-period renewal are examined separately in
[separator_renewal.md](separator_renewal.md). None of these tests resolves
the short-run or missing-block complements of the cycle target.
