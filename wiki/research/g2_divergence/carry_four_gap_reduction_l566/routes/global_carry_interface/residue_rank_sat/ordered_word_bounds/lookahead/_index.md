---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead
desc: |
  One future bit resolves the sparse support conflict at carry one.
  But any finite collection of fixed-window input-path selectors loses
  word order again and cannot certify the odd comparisons, even with
  uniform even-step control. A separate provisional whole-reader
  obstruction requires a different reader or a whole-future domain.
tags: []
sources: []
created: 2026-10-21T22:03:33Z
updated: 2026-10-21T22:03:33Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/lookahead/evidence/_index|evidence/]]: Canonical words check one-bit anticipatory paths, their finite-window
projection, a signed path bound, the depth-one calibration and the
full carry-one boundaries. The uniform obstruction consumes L958.

***

The attempted supplier is a coercive weak bound on canonical positive
words, for every finite depth cap, with anticipatory paths replacing
the failed local relation matrices. Its first deciding test is the
carry-one conflict: a continuation of zeroes requires input state
zero, whereas a continuation of ones requires the last state. One
future bit resolves that support choice. The next test is whether
the resulting selected input paths dominate *every* output path.
For selectors determined by fixed windows of input bits, this
second test has an exact negative answer at every B>=2.

This is a distinct replacement for the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/carry_coupling|past-only
local comparison]]. The argument does not extend its constant-tail
contradiction to lookahead. It instead identifies which information
the particular anticipatory construction still discards.

## One bit really does resolve the support choice

Use the three-state rational max-plus family (5) of
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/ordered_word_bounds/sparse_switching|sparse
switching]]. Zero matrices are full upper triangular and have
diagonal `(alpha,1,1)`; one matrices are full lower triangular
and have diagonal `(1,1,beta)`, with alpha,beta>1. Initial rows
are finite and at least one, and terminal columns are zero.
The scalar maximum R of all paths is at least binary length.

Let `e(0)=0`, `e(1)=2`, and read the canonical bits
`b_0,...,b_(ell-1)` from low to high. For ell>=2 choose the initial
internal state `e(b_1)`. While consuming b_i, move from `e(b_i)`
to `e(b_(i+1))`, except that the last digit stays in its own
e-state. Every transition is permitted: a zero can move from state
zero to either endpoint, and a one can move from state two to either
endpoint. This includes the switch just before a long constant tail.

The selected weight is exactly

\[
 \begin{split}
 S(n)={}&u_{b_0}[e(b_1)]\\
 &+\sum_{i=1}^{\ell-2}
 A_{b_{i-1},b_i}[e(b_i),e(b_{i+1})]\\
 &+A_{b_{\ell-2},b_{\ell-1}}
      [e(b_{\ell-1}),e(b_{\ell-1})].          \tag{1}
 \end{split}
\]

Treat the single-bit word directly with its initial row. Thus S(n)
is a valid path weight and `S(n)<=R(n)`. It is a signed additive
three-bit-window cost with explicit initial and terminal corrections.
Increasing either endpoint slope does not change this fact.

For example, with alpha=beta=2 and every permitted off-diagonal
entry two, initial rows all one and terminal columns zero, (1)
attains `R(n)=2 bitlength(n)-1`. It resolves both constant tails
and handles every even step, but fails the allowed step `3 -> 5`.
This small control distinguishes the support repair from the
missing weight comparison.

## Fixed-window anticipatory selectors cannot supply the odd bound

The obstruction allows any finite dimension and finite memory,
and any finite collection of selectors. Each selector chooses a
valid input path using a fixed number of past and future input bits,
a fixed binary residue `n mod 2^s`, and the beginning and end markers. It may
use arbitrary finite weights and different rules at the boundaries.
It does not inspect a separately chosen output path or carry an
unbounded additional state. Take S(n) to be the maximum of their
selected weights. Always `S(n)<=R(n)`.

Suppose the intended certificate supplied

\[
 R(2m)\ge R(m)\quad(m\ge1),\qquad
 S(n)\ge R(T(n))
 \quad(n>1\hbox{ odd},\ v_2(n+1)\le2).       \tag{2}
\]

Assume also `R(n)>=bitlength(n)`, as in the proposed family.
The first inequality in (2) can be supplied by the already held
complete even controls; it need not use selected paths. The second
is precisely the proposed anticipatory domination of all output
paths on odd inputs. No such certificate exists.

To prove this, first observe that S is a function of a finite
binary-window profile and a fixed low residue. An interior path
edge is determined by a bounded input window, so its contribution
is determined by the number of occurrences of that window. Enlarge
the memory to include both windows used by the two ends of an edge.
The fixed low residue records the initial bits; the final memory
and total length give the ending correction and the finitely many
short words. A finite maximum of the selected weights has the same
information dependence. Signs and coefficient sizes are irrelevant.

Next (2) and `S<=R` make R weakly decreasing on every guarded
step. On any actual positive `110` segment n to y, its first input
is an allowed odd number, so

\[
 S(y)\le R(y)\le R(T(n))\le S(n).             \tag{3}
\]

Also on allowed odd n,

\[
 S(n)\ge R(T(n))\ge\operatorname{bitlength}(T(n)),                \tag{4}
\]

which tends to infinity with n. These are exactly the two properties
used by the
[[theory/g2_divergence/L958_finite_binary_profile_rank_obstruction/_proof|positive
profile-cycle proof of L958]]: its starts and endpoints are odd
positive values, every leg is an actual `110` segment, its matched
profiles retain the fixed low residue, and its pumped starts tend
to infinity. Equations (3)--(4) therefore make S nonincreasing
around that expanding profile cycle, contradicting (4).

This use is of L958's proof at author tier 0, including the L957
integral-circulation premise disclosed there. It does not assert
that S separately satisfies every even-step inequality, which (2)
would not imply. Only the actual macro inequalities (3) are needed.

The contradiction covers any fixed amount of lookahead and any
finite maximum of these local selectors. It also covers selectors
chosen after seeing all window counts, since the maximum still
depends only on those counts. It does not cover a sequential
selector with additional internal history, a response depending
on the particular output path, or the full maximum over all
ordered input paths.

## Calibration and post-mortem

At B=1 the familiar calibration remains available. Put every finite
matrix entry equal to one, use initial rows `(1,1,1)` and `(1,2,2)`,
and terminal columns zero. Selecting the constant internal state
two gives `S(n)=R(n)=bitlength(n)+(n mod 2)`. Even steps lose a bit
and add at most one parity unit; allowed odd inputs are one modulo
four, so the output is even and gains at most one bit. Thus all
comparisons pass at depth one, including the short positive words.

**Post-mortem.** Future bits repair the local support conflict, so
the past-only contradiction was not the final test. But a fixed
window chooses one of finitely many additive path readings and loses
the middle-word order again. Certifying every output path by those
readings would produce the coercive profile function forbidden by
(3)--(4). More future bits or more such selectors cannot repair
that certificate. The obstruction is to this supplier, not to all
anticipatory games and not to the matrix family itself.

## Additional provisional premise about the whole reader

The following stronger assertion is carried only as a provisional
premise. For the complete three-state family fixed above, and its
two-state version obtained by deleting the middle state, there are
no fixed rational coefficients with alpha,beta>1, finite initial
rows at least one and terminal columns zero for which the scalar
whole-word value decreases on every positive step starting at n>=2 with both input
and output depths at most B, for any B>=2. Its argument is separate
from (3)--(4), and it has no independent warrant here. The selector
theorem above does not depend on this premise.

Conditional on that premise, changing the comparison certificate
to an output-dependent game cannot rescue the same universal scalar
reader. A rank compared only on the whole-future survivor set is
outside the premise. So is a different reader without the bounded
context replacement and constant-block synchronization used by the
stronger proposed obstruction. These qualifications are necessary;
the fixed-window-selector proof alone does not reject every game.

## Different-reader or whole-future games

A remaining game formulation must therefore change the reader or
prove a whole-future restriction, and must also escape the
fixed-window-selector theorem. Allowing input choices to depend on
the competing output path or on additional ordered state is one
possible ingredient, not a demonstrated repair. Such a game needs
a strategy satisfying all three boundary conditions: canonical
positive input, every actual low depth guard, and the complete
output carry flush. The uniform even controls still apply. A
strategy that wins separate constant-tail games must also be
consistent across arbitrary switches; no such weighted strategy
or decreasing coefficient family is constructed here.

The proposed joint construction has two open parts: supply a changed
reader and a strategy whose accumulated input weight dominates each
output weight, then prove this on its stated language for every B.
A survivor-only language additionally needs a theorem about actual
whole futures; freely chosen locally guarded words cannot substitute
for them. A finite graph describing the game is an
instrument, not a strategy. The all-B SAT exclusion and both growth
cases remain open. The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/residue_rank_sat/mixed_inverse_height/_index|mixed
inverse alternative]] likewise needs ordered unit digits beyond its
failed finite-valuation budget.

The selected positive-path continuation uses ordered ternary unit
digits in an actual inverse operation. No game for the provisionally
rejected universal reader is retained as that continuation.

All new arguments and controls are author-recorded by Plasma AI.
No external automata-game theorem is consumed. The source's reported
finite matrix searches are not used as an exhaustive obstruction.
