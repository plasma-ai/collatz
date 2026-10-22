---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/separator_renewal
desc: |
  A locally accepted separator transfer need not renew through the next
  block. Exact current-endpoint guards reject a rational periodic control,
  including every placement of its next two even steps.
tags: []
sources: []
created: 2026-10-21T21:00:42Z
updated: 2026-10-21T21:00:42Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/separator_renewal

The attempted construction crosses earlier separators while retaining the
actual displaced endpoint, signed differences, integer guards, real values
and both shortcut clocks. The deciding claim is renewal with one bound
through every input period. The local operation succeeds in L973, but
the renewal rule tested here fails before completing one period on a
rational control. This leaves the positive integer periodic constructor
open. The proofs and checks are author work by Plasma AI.

## What the local theorem supplies

[[theory/g0_cycles/L973_separator_clock_transfer/_index|L973, tier 0]],
constructs a new word across a separator rather than reusing a collision
word from its original endpoint. Its exact earlier difference is

\[
 D_{r,b,t}(d)=
 \frac{2^{b-t}\bigl(2^{r-1+t}d-(2^t-1)(3^{r-1}-2^{r-1})\bigr)}{3^r}.
\]

The backward exponents change from `(1,...,1,b)` to
`(1+t,1,...,1,b-t)`. The arithmetic inputs are the actual reference
origin `x`, endpoint `n`, current integer difference `d`, odd count
`r` and available separator exponent `b`. For a positive integer
endpoint, acceptance is exactly `D` integral; backward positivity is
automatic for integer branches. A smaller earlier origin additionally
needs `D>0`. The total shortcut clock remains `b+r-1` on both sides.
For the rational lattice tests below, positivity is checked explicitly;
a positive rational can be smaller than one.

For example, the actual paths

\[
 \begin{aligned}
 37&\to56\to28\to14\to7\to11,\\
 35&\to53\to80\to40\to20\to10
 \end{aligned}
\]

have words `10001` and `11000`. The differences are
`2,3,-52,-26,-13,1`. The new origin is smaller, but the new maximum
is `80`, above the reference maximum `56`. Interior overshoot is part
of this accepted operation, not a rounding or clock error.

At unit endpoint difference, positive integral earlier differences occur
in this family exactly for `r=2,t=3 (mod 6)`. Then

\[
 D=2^{b-t}(2^t+1)/9,\qquad v_3(D)=v_3(t)-1.
\]

Choosing `t` to be an odd multiple of `3^(s+1)` supplies divisibility
for `s` further supplied original odd inverse steps. Their integer
boundaries are positive. The explicit family
in L973 proves this can occur for every finite `s`. The least such
choice costs `t=3^(s+1)<b`. This does not impose a nonrenewable
ternary budget on all changed-endpoint words: at another current
difference `d`, even this two-odd-step operation has a new condition

\[
 3^{s+2}\mid 2^t(2d-1)+1.
\]

For `d=2 (mod 3)` it has no solution; otherwise it is one exponent
class modulo `2*3^(s+1)`. Its smallest representative depends on the
current difference. A periodwise argument must actually find these
choices within its separators and prove their real bounds.

## Full-period test at changed endpoints

Consider the positive rational cycle with word

\[
 W=1^{42}0^{25}1^2 0^2,
 \qquad A=71,\quad K=44.
\]

Its reduced common denominator and the two odd boundary numerators used
below are

\[
 \begin{aligned}
 c&=1376412339251211373967,\\
 n&=4134904221715128735571,\\
 X&=51400886391582713159045970811.
 \end{aligned}
\]

Use `T_c(z)=z/2` for even `z`, `(3z+c)/2` for odd `z`.
Every value divided by `c` then follows the literal rational `+1` map.
Here `n/c` is the last odd phase of the two-odd run, and `X/c` the
last odd phase of the 42-odd run. The backward circuit blocks have
`(r,b)=(2,26)` followed by `(42,3)`, with shortcut lengths `27`
and `44`. They return the reference endpoint to `n/c` in 71 steps.

The unit seed `(n-c)/c` is positive and coalesces through the following
`100 -> 001` replacement. On numerator data the general formula is
obtained by multiplying its carry term by `c`; no constant is dropped.
The first block admits exactly four transfer choices:

| First transfer `t` | New real difference `delta` at `X/c` | New origin numerator `X-c*delta` |
| --- | --- | --- |
| 3 | 8388608 | 39854702831241287417695402875 |
| 9 | 7471104 | 41117566658153630858155621243 |
| 15 | 7456768 | 41137298905449136224412812155 |
| 21 | 7456544 | 41137607221813128495760580763 |

They follow `delta=2^(26-t)(2^t+1)/9`, with `0<=t<26`.
All four are actual positive words of length 27. Each new block's maximum
numerator is `(3(X-c*delta)+c)/2`; this is checked by literal execution.
No choice is privileged or silently reset to unit difference.

At the next block the possible single transfers have `t=0,1,2`.
Put

\[
 H=\frac{2^{44}\delta}{3^{42}},\qquad
 \epsilon=(2/3)^{41}.
\]

Their new real differences are, respectively,

\[
 H,\qquad H-\tfrac43(1-\epsilon),\qquad H-2(1-\epsilon).
\]

For all four incoming choices,

\[
 2^{26}/9<\delta\le2^{23},\qquad
 1<H<3/2,\qquad0<\epsilon<1/4.
\]

The middle inequalities follow from `2^70>3^44` and
`2^68<3^43`; all are strict exact integer comparisons. The first new
difference lies in `(1,3/2)`. The last lies in `(-1,0)`. The middle
lies in `(-1,1)` and cannot be zero: equality would require
`2^41(2delta+1)=3^41`, impossible by parity. Thus none is an integer.
The reduced denominators of these differences are powers of three and
`3` does not divide `c`, so none is integral in the numerator lattice
either. All four first repairs fail at this next boundary. A first full
period cannot be completed, so neither a second nor a third period starts.

The reference contains 42 consecutive odd steps followed by at least
two even steps. The numerical long-run guard with `e=2` is 42.
This does not apply an integer long-run theorem to a rational cycle;
it checks that the mere presence of a sufficiently long displayed run
does not repair the proposed real-and-lattice renewal argument.

## Every placement of the next two even steps also fails

The previous test moves all transferred steps to one position. Remove
that restriction and allow **every** word with 42 odd and two even
shortcut steps at the next endpoint, including words beginning with an
even step. An exact short inverse-prefix certificate rejects them all.

Write `E(z)=2z` for an inverse even branch and
`O(z)=(2z-c)/3` for an inverse odd branch, requiring integrality.
Normalize the current numerator modulo `3^5` by multiplying by the
inverse of `c`. The four endpoint residues are shown below. In the
path column `0` means `E` and `1` means `O`, in backward execution
order. Each listed leaf has spent both even branches and has no integral
odd predecessor; its normalized residue modulo three is zero or one.

| First transfer | Initial normalized residue modulo 243 | Complete leaves with at most two `E` branches | Largest odd count reached |
| --- | --- | --- | --- |
| 3 | 237 | `00` (residue 0) | 0 |
| 9 | 173 | `1010` (0), `100` (1), `0011` (1) | 2 |
| 15 | 172 | `010111` (0), `00` (1) | 4 |
| 21 | 153 | `00` (0) | 0 |

At each node the only possible next branches are `E`, if an even step
remains, and `O`, if its numerator is divisible by three. These rules
exhaust the displayed finite tree. No branch reaches five odd inverse
steps with at most two even steps, whereas every proposed full word
would have to do so. This is a finite certificate for the entire stated
word family, not an ancestor-height census or a cap-exhaustion claim.
For the first and fourth choices the changed endpoint is itself
divisible by three; any number of extra even branches still cannot
give an odd predecessor. For the other two choices, spending additional
even branches is outside this certificate.

## Post-mortem and revised live obligation

Moving shortcut time across a separator resolves an actual integer guard
that fixed-endpoint reuse cannot resolve. The local success is exact and
its ternary divisibility can be arbitrarily large on suitable finite
inputs. The attempted universal renewal breaks because the next current
endpoint has new arithmetic, and the next separator need not provide
enough time placements to realize an inverse word. Distributing its
available even steps does not save the retained control.

This does not disprove a construction that uses positive integer
periodicity, permits more shortcut time or changes its odd count. It
also does not identify a credible total selector with those freedoms.
Continuing the same rule for more periods or increasing a finite search
does not address its failed first-period boundary.

A fixed-block continuation with positive integral differences already has
the bound `H_0=(3/2)^R(M+1)-1`, where `M` bounds reference block
origins and `R` their odd counts. This follows from L973 even with the
intermediate overshoot in the displayed example. Its remaining obligation
is to force the accepted decreasing choices. The rational failure does
not supply that integer forcing argument.

A replacement on this link must specify an operation using the actual
integer cycle, current endpoint and clock data, and establish:

1. An accepted positive integer origin exists at every required
   continuation, including after all preceding changes. The word,
   odd count, clock and signed displacement must be exposed.
2. All resulting shortcut states lie under one bound depending only on
   the fixed input, not on the requested history length. The displayed
   bound already does this for accepted decreasing fixed-block transfers;
   more general operations must prove that it applies or supply another.
   A local
   divisibility gain whose separator length increases with that length
   does not meet this requirement.

The global minimum comparison remains an additional obligation of the
balanced route. So do the short-run and missing-block input complements;
repetition increases neither a maximal odd run nor an available separator.
An assumption that these two continuation clauses hold would restate the
unbuilt periodic-boundary construction rather than advance it.
