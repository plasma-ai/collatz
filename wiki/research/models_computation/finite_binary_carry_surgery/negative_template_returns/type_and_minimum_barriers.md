---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/type_and_minimum_barriers
desc: "An exact one-period extremum, a finite rational denominator obstruction, and ordinary-minimum guards delimit the return-block supplier."
created: 2026-10-27T22:25:00Z
updated: 2026-10-27T23:01:52Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/type_and_minimum_barriers

These are author-derived mathematical bounds and a small, explicitly
finite certificate. They do not refute the ordinary unit target or its
source-dependent negative-template supplier. Full constructions are in
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks|return blocks]] and [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/prefix_minimum_calculus|prefix minimum calculus]].

## The exact one-period minimum

Fix a positive type (p,k), with 0<k<p and D=2^p-3^k>0. If the odd
positions of a word are i_0<...<i_(k-1), its unit carry is

    c_w = sum over j of 2^(i_j) 3^(k-1-j).

Since i_j>=j,

    c_w >= sum over j of 2^j 3^(k-1-j) = 3^k-2^k.

Apply this to every rotation of every positive rational cycle of that
type. Its minimum is at least

    M(p,k)=(3^k-2^k)/(2^p-3^k).

The one-block word 1^k 0^(p-k) attains this bound at its first row:
its odd steps increase and its final zero run decreases to that row.
Consequently no one-winding, same-type construction can strictly lower
that source's minimum, whatever charts or reference set it uses.

This does not forbid multiple windings. For N>1 the lower bound
M(Np,Nk) is strictly smaller than M(p,k), by factoring numerator and
denominator into geometric sums. The three-winding construction in
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks|return blocks]] attains an actual smaller output at the same original
denominator for the one-block type (8,5). Thus extending the clock is
a substantive repair, not a larger search of the impossible one-period
problem.

A further exact hard control is the one-block type (27,17), whose
minimum is 129009091/5077565. Its denominator remains visible in any
guarded smooth-chart output. The one-period bound already rules out
same-type minimum descent from this source in one winding. More
windings or another unit-sensitive selection argument remain possible;
it is a rational control, not an ordinary-unit counterexample.

## Denominator preservation and the obstruction at thirteen

[[theory/models_computation/L8421_denominator_thirteen_minimum_barrier/_index|L8421]]
proves that guarded charts with integer reference and a slope supported
on two and three preserve the original reduced denominator coprime to
six. It also gives a complete finite certificate: among the 120 possible
smaller minimum numerators at denominator thirteen, none lies on a
positive-excess cycle of minimum below 131/13. Every tested orbit
repeats within 42 transitions, so the conclusion has no period bound.

The 131/13 cycle has primitive type (24,15), word
R=111100111111011011010000, and the numerator rows displayed in
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks|the three-winding construction]].
A closed chain of class identities preserves the odd-count/time ratio,
and its charts preserve denominator thirteen. It therefore cannot
produce a smaller-minimum positive output from this source, at any
number of windings or any bounds on words and references.

This refutes a supplier asserted for every positive rational unit
cycle. It does not refute the ordinary-unit supplier or one restricted
to a higher prescribed minimum. The exact certificate and all its
inputs are retained with L8421; no discovery output is required.

## The ordinary-minimum repair and its boundary

The rational obstruction does not survive the exact ordinary minimum
guard. A literal R prefix at an ordinary source m has residue

    m=15486671 mod 16777216.

If m were a global source minimum, its return after R could not be
smaller. Since the affine map has fixed point 131/13 and multiplier
3^15/2^24<1, this requires m<=131/13. No positive integer in that
residue class satisfies it. This rules out R at the minimum of any
ordinary source cycle, even a longer cycle. It uses that same original
integer's physical word, not an independently chosen lift.

More generally, a prefix w with affine map (a*x+c)/d and a<d imposes
x<=c/(d-a) at a global minimum. Intersect all such prefix bounds with
the single physical residue modulo 2^length. This is a local arithmetic
guard; it does not assert that the source prefix closes.

The first-exit test for R has an exact limit. A nonterminal ordinary
unit minimum is at least eleven: 3,5,7,9 each have explicit iterates
below themselves, and a minimum is odd. Among the 24 possible first
disagreements with R, the prefixes

    0, 10, 1111000, 11110010

are excluded by their minimum guards. Each of the other twenty prefixes
has every homogeneous prefix multiplier at least one, and has
an infinite ordinary residue class above eleven satisfying all the
finite-window minimum inequalities. They are possible source prefixes,
not periodic cycles. Thus the first-exit rule has not supplied a closed
transduction on those twenty classes.

No fixed lookahead of minimum inequalities can dispose of all long
odd runs. For every K the ordinary integer m=2^K-1 follows K odd steps,

    T^j(m)=3^j*2^(K-j)-1 >= m,       0<=j<=K.

This is a finite-prefix obstruction, not a divergent or periodic
counterexample. The native -1 buffer in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/prefix_minimum_calculus|prefix minimum calculus]]
handles arbitrary runs of such odd source blocks when their eventual
returns have its specific P pattern. It does not handle every exit
from those runs.

## Remaining supplier

Six complete conditional source languages are now available. All give
strict minimum descent. The native -1 buffer also gives strict whole
maximum descent. One may apply all six to a cycle chosen by least
minimum; one may apply the whole-maximum proof to a cycle chosen by
least maximum. These two extremal choices are not interchangeable.

The missing universal link is a rule on one original ordinary unit
source that either excludes it by a minimum guard, or selects compatible
return blocks with all cyclic guards and the relevant height or minimum
certificate. A local choice of one admissible chart or a collection of
twenty unbounded prefix classes does not give that rule. Neither the
bounded failed searches nor the rational obstruction refutes its
existence. The unit-only supplier remains open and target-equivalent;
no strictly weaker keystone standing is asserted.

The local finite checks and their limits are described in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|the evidence page]].
