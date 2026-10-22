---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/basin_kernel
desc: >-
  Exact transfer between binary and unit ternary kernels, elementary
  rigidity consumers, and failed finite-state constructions for an
  actual integer basin. Cycle phases do not bound the carried multiplier;
  finite kernel closure and full cycle exclusion remain open.
tags: []
sources: []
created: 2026-10-21T22:52:30Z
updated: 2026-10-21T22:52:30Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/basin_kernel

The attempted theorem constructs finite digit kernels for the indicator
of the actual positive integer basin of every hypothetical nontrivial
shortcut cycle, with a rigidity argument forcing that basin to contain
one. This would prove
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].
The deciding tests are whether digit normalization closes a finite family
of actual functions and whether proposed state identifications have a
proof on their entire domain. A fixed bound on literal coalescence
clocks is refuted below by a positive integer family. Growth of formal
coefficients defeats a bounded-coefficient normal form, but does not
prove that the represented functions differ. Agreement on finite samples
cannot establish a state identity.

This is author research by Plasma AI, tier 0. The transfer between
kernels and the elementary rigidity consumers are proved; the actual
finite-family construction and the full conclusion are open. The earlier
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/_index|periodic repair argument]]
and its local transfer theorem supply no finite-kernel premise.

## The actual basin and its finite-state obligation

Let `C` be an actual positive integer cycle for
`T(2n)=n`, `T(2n+1)=3n+2`. On nonnegative integers define
`f(0)=0` and `f(n)=1` exactly when some forward iterate of positive
`n` belongs to `C`. Zero is an extension convention. Tail invariance
gives, including the consistent endpoints at zero,

\[
 f(2n)=f(n),\qquad f(2n+1)=f(3n+2).                 \tag{1}
\]

For `b>=2`, the `b`-kernel consists of the functions
`n -> f(b^e n+r)` for `e>=0`, `0<=r<b^e`. A finite family containing
`f` and closed under all five operators
`D_(b,r)g(n)=g(bn+r)`, for `b=2,3`, would suffice for both kernels.
Separate finite lists do not automatically give a finite mixed list.

The cycle boundary is `f(c)=1` for every `c in C`; a nontrivial cycle
also requires `f(1)=0`. These are statements about the actual least
backward-closed basin, not permission to choose any solution of (1).
The function which is one at every positive integer and zero at zero
satisfies (1) and the positive cycle labels. Choosing it does not prove
that it is this basin.

## Exact first restriction

For `g(n)=f(an+c)` with odd positive `a` and `c>=0`, let
`d=ar+c`. The binary restriction satisfies

\[
 D_{2,r}g(n)=
 \begin{cases}
 f(an+d/2),&d\text{ even},\\
 f(3an+(3d+1)/2),&d\text{ odd}.
 \end{cases}                                      \tag{2}
\]

The odd branch uses the literal `+1`. In particular, repeated odd
digits give

\[
 f(2^e n+2^e-1)=f(3^e n+3^e-1).                   \tag{3}
\]

These are distinct affine expressions for unbounded `e`. Whether the
functions in (3) merge for the actual basin is not settled by that
calculation. Through binary depths one, two and three the normalized
representatives are, respectively,

\[
 \begin{aligned}
 & (1,0),(3,2),\\
 & (1,0),(3,1),(3,2),(9,8),\\
 & (1,0),(3,1),(3,2),(9,2),(9,4),(9,8),(27,26).
 \end{aligned}                                                   \tag{4}
\]

They are formal representatives, not certified distinct basin functions.

## The transfer that does hold

Define the unit ternary family

\[
 \mathcal U_3(f)=
 \{n\mapsto f(3^k n+r): k\ge1,\ 0<r<3^k,\ 3\nmid r\}.
                                                                  \tag{5}
\]

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_index|L974]] proves
the exact identity `K_2(f)={f} union U_3(f)`. Its reverse inclusion
is constructive: for any positive unit `y` modulo three, choose
`1<=ell<=4` so that `(2^ell y-1)/3` is a positive odd integer
not divisible by three. Two exponents of the appropriate parity suffice
to avoid the zero residue modulo nine. Repeating this at the changed
endpoint constructs every state in (5) as an actual binary restriction
with `k<=A<=4k` shortcut steps and exactly `k` odd steps. No original
endpoint word is reused without its guards.

The same theorem proves that (5) is closed under all binary and
ternary digit restrictions. For example a ternary digit sends the
representative `(3^k,r)` to `(3^(k+1),3^k d+r)`, still a unit
representative. Thus **finite binary kernel alone** would give both
finite kernels for `g(n)=f(3n+2)`. Separate construction of the whole
ternary kernel of `f` is unnecessary for this proposed consumer.
This is an exact transfer, not a finiteness estimate.

There is a stronger local-to-global statement within L974. For any
unit state `H(n)=f(3^e n+c)`, its binary kernel is exactly the unit
family at levels at least `e`. To reach `(e+k,R)`, take `k` guarded
odd inverses of `R`, and then prepend enough doublings to put the
origin in the class `c (mod 3^e)`. Two generates the units modulo
`3^e`, and a full residue period of choices above `2e` ensures
positivity. This constructs a binary restriction of `H` with the
target function and clock at most `4k+2e+2*3^(e-1)-1`.
The omitted lower levels form a finite list. Therefore finite binary
kernel at even one such state is equivalent to finite binary kernel
of `f`. Restricting the constructor to a single cycle phase does not
weaken this existence problem.

There are two proved elementary consumers in
[[theory/g0_cycles/L975_periodic_basin_restriction_rigidity/_index|L975]]:

- If `g(n)=f(3n+2)` is ultimately periodic, then `f` is constant
  on positive integers. The proof uses `g(4n)=g(3n)` and
  `g(4n+2)=g(n)`, strips factors two and three from a least eventual
  period, and obtains a unit translation on the remaining residue ring.
- The single identity `f(3n+1)=f(3n+2)` for all `n>=0` already
  implies the same conclusion. For their common function `h`, the
  two representations give `h(2n)=h(n)=h(2n+1)`.

For an actual nonempty cycle basin the constant would be one. In
particular that cycle would be `{1,2}`, and every positive integer
would enter it. Consequently a construction of these regularity
properties from an arbitrary finite cycle boundary, including the
trivial boundary, would prove full positive integer convergence.
It cannot be advertised as a consequence of orbit finiteness alone.

## Two-base rigidity consumer

The external implication needed here is Cobham's theorem: a
finite-alphabet sequence on the nonnegative integers recognizable in
bases two and three is ultimately periodic. The precise source is
[[../library/bruyere_hansel_michaux_villemaire_1994_logic_p_recognizable/_index|Bruyère, Hansel, Michaux and Villemaire's account]],
Theorem 7.7 at `m=1,p=2,q=3` (printed page 218), or its set form
Theorem 8.3 (page 224), followed by Theorem 7.3 (page 214).
The proof used is Section 8.2, pages 224--229, with the sufficient
direction of the local-periodicity criterion in Section 8.1,
pages 221--222. This is a source-dependent author argument; the
library card's claims-checked, proofs-unverified qualification is
retained. Neither L974 nor L975 consumes this external result.

Here are the convention checks for its application. The alphabet is
`{0,1}` and the domain includes zero. A finite digit kernel is itself
a complete automaton: after reading low digits first, output the final
function's value at zero. Appending a high zero changes that value
from `h(0)` to `(D_(b,0)h)(0)=h(0)`, so all padded representations
of the same integer agree. The empty word gives the value at zero.
For each output letter, reverse the transitions of its accepting
automaton, exchange initial and accepting states, and determinize.
This recognizes the reversed word language and supplies the source's
high-digit-first convention. Thus no assumption about leading zeros
or digit direction is hidden in the application. Two and three are
multiplicatively independent by unique factorization.

Apply this consumer to `g(n)=f(3n+2)`, using L974 to supply its
two finite kernels if `K_2(f)` is finite. It makes `g` ultimately
periodic; L975 then makes `f` constant on the positive integers.
Conversely positive constancy gives at most two binary kernel states,
`f` and the positive constant function, with `f(0)` still free.
For functions satisfying (1), therefore, finite binary kernel is
equivalent to positive constancy. It is also equivalent to finite
binary kernel of any one unit ternary state by L974.

The rigidity consumer is thus available at the stated source standing.
It supplies no finite-family construction. The direct single-identity
consumer avoids this source dependence but still owes that identity
on every nonnegative argument.

## Attempt to close states by the finite cycle phases

Let `c` be a phase of an actual cycle with period length `A` and
odd count `K`. Put `H_(e,c)(n)=f(3^e n+c)`, using `e` large enough
that `c<3^e` when a unit representative is wanted. Literal parity
lifting gives

\[
 T^A(c+2^A3^e n)=c+3^{e+K}n,\qquad
 D_{2,0}^{\,A}H_{e,c}=H_{e+K,c}.                            \tag{6}
\]

The finite cycle returns the constant term. It does not return the
multiplier. At `n=0` all these states have value one, but the candidate
identification `H_(e+K,c)=H_(e,c)` is an additional identity on
unbounded positive arguments. Iterating (6) gives multipliers
`3^(e+jK)`, not a proof that they may be deleted. Formula (3) also
prevents a finite exact table bounded in multiplier or offset.

A literal lattice control distinguishes the proposed phase quotient.
On numerators of the lattice `(1/5)Z`, the map is
`T_5(2n)=n`, `T_5(2n+1)=3n+4`. The cycle with numerators
`23,37,58,29,46` has `A=5,K=3`. Let `f_5` indicate this basin.
At `e=3,c=23,n=17`, the candidate identity would equate

\[
 f_5(27\cdot17+23)=f_5(482)=0,
 \qquad f_5(729\cdot17+23)=f_5(12416)=1.                     \tag{7}
\]

The first start reaches `19` in 21 steps, then stays on the disjoint
cycle `19,31,49,76,38`. The second reaches `37` in ten steps, in
the specified cycle. Both sides of the actual analogue of (6) still
agree; it is deletion of its digit restriction that fails.
This control retains the normalized literal `+1` on rationals but
has numerator offset five, so it does not refute an integer-specific
construction using (1).

**Post-mortem.** A finite periodic orbit bounds the constant terms
along the zero-digit path, while perturbations keep their growing
multiplier. A finite coefficient table fails as an algorithm. A quotient
by cycle phase fails on the shared rational-lattice hypotheses. Retrying
requires a new equality of actual integer basin functions, not a longer
period or a count of equal output labels at zero. No such equality is
supplied by (6).

A stronger exact-parity construction also fails. Suppose a synchronous
finite-state transducer read binary digits from low to high, one digit
per shortcut step, and emitted the entire actual parity sequence.
After `e` input digits equal to one, its residual trajectory on a
zero tail starts at `3^e-1`. These residual trajectories are pairwise
different as parity sequences. For distinct integers `x,y`, write
`v=v_2(x-y)`. Their parities agree for exactly the first `v` steps:
while the branches agree, the difference loses one factor of two and
gains only an odd factor; at step `v` the difference is odd.
Taking `x=3^e-1` and `y=3^j-1` distinguishes every pair of residual
states. A finite transducer would repeat a state after two all-one
prefixes and give identical outputs on the common zero tail, a
contradiction.

**Post-mortem.** A finite transducer for all parity information cannot
be used to pull the finite cycle tail back to a recognizable basin.
This rules out that synchronous whole-trajectory construction, even
before imposing cycle membership. It does not rule out a finite
automaton which forgets trajectories and computes only membership;
that semantic quotient is precisely the unconstructed part.

## Attempt to certify the first state identification by finite paths

The direct consumer suggests identifying `f(3n+1)` with `f(3n+2)`.
A proposed finite certificate partitions the binary inputs into finitely
many cylinders and proves a literal finite collision on each leaf.
Any such certificate has a uniform maximum `H` for both clocks.
That stronger supplier is false, even on positive integer inputs.

For any `H>=0`, set

\[
 n_H=2^{H+2}-2,\qquad
 x_H=3n_H+1=3\cdot2^{H+2}-5,\qquad
 y_H=3n_H+2=3\cdot2^{H+2}-4.                               \tag{8}
\]

Then `T^t(x_H)!=T^s(y_H)` for every `0<=t,s<=H`.
To prove this, use the literal signed trajectories

\[
 -5,-7,-10,-5,\ldots,\qquad -4,-2,-1,-1,\ldots .           \tag{9}
\]

Their ranges are disjoint and their differences have absolute value
at most nine. Write their states as `u_t,v_s`, and their odd counts
as `a_t,b_s`. The positive inputs in (8) follow the same respective
parities for at least `H` steps, because their initial differences
from (9) are divisible by `2^(H+2)`. More explicitly,

\[
 T^t(x_H)=u_t+3^{a_t+1}2^{H+2-t},\qquad
 T^s(y_H)=v_s+3^{b_s+1}2^{H+2-s}.                          \tag{10}
\]

These values are positive. The two added terms have difference in
`12Z`. It cannot cancel a nonzero difference `u_t-v_s` of magnitude
at most nine. This proves the asserted absence of a meeting with either
clock at most `H`, including unequal clocks and unequal odd counts.

This does **not** refute equality of the basin functions: the positive
orbits may meet later. It refutes a finite cylinder certificate whose
leaves establish the identification by uniformly bounded literal paths.
The signed control is used to prove a positive integer family; no
negative cycle is being counted as a positive cycle.

An unbounded recursive comparison is a different attempt. Its first
binary split already sends the pair `(3n+1,3n+2)` to

\[
 \begin{array}{ll}
 (9m+2,3m+1),&n=2m,\\
 (3m+2,9m+8),&n=2m+1.
 \end{array}                                                  \tag{11}
\]

The larger endpoint increases, so induction on that height does not
close. Keeping exact affine pairs creates unbounded multipliers again.
For instance the signed boundaries `(-5,-1)` return after six steps
with respective odd counts four and six. Lifting them on a binary
cylinder sends their coefficients `(a,b)` to `(81a,729b)`; their
ratio gains a factor nine at each repeated block. This defeats that
finite exact-pair memoization. It is not a proof against an unbounded
induction with a different rank or a non-coalescence proof of equality.

**Post-mortem.** Bounded-path proofs of the desired state identity
cannot work. Replacing them by recursive graphs changes the failed
hypothesis, but the literal pair recursion has neither a finite exact
state space nor a decreasing endpoint rank. An integer-specific semantic
state identity or a new terminating comparison is still required.

## Attempt to obtain closure by finite backward saturation

Let `B_t=T^(-t)({1,2})` inside the positive integers. This is exactly
the set entering the trivial cycle by time `t`; it is finite and has

\[
 \max B_t=2^{t+1}.                                          \tag{12}
\]

Indeed every inverse value of `y` is at most `2y`, and the doubling
branch realizes equality. The sets increase strictly at every step.
They never stabilize as finite sets, even for this known finite cycle.

Let `f_t` be their indicators, with value zero at zero. Their binary
kernels have at least `t+3` distinct states: take
`g_e(n)=f_t(2^e n)` for `0<=e<=t+2`. For `e<d`, evaluation at
`n=2^(t+1-e)` gives `g_e(n)=1` and `g_d(n)=0`. Thus direct
saturation neither stabilizes the sets nor gives a bounded state count.

It would be wrong to infer that the limiting basin has infinite kernel.
As a simple control, the finite sets `{2^j:0<=j<=t}`
also have increasing kernel complexity, while the
indicator of all powers of two has just the three states: itself,
the indicator of zero, and zero. That control is not shortcut-invariant;
it only refutes the proposed inference from finite approximants to their
limit. A finite-state limit would need a uniform theorem of its own.

**Post-mortem.** Computing more inverse levels cannot establish finite
closure by stabilization. A valid replacement would need a proved
acceleration of the entire least fixed point, together with a finite
state bound. Neither the cycle's finite size nor the separate finite
regularity of each approximant supplies that acceleration.

## Why a fixed binary quotient loses the basin

There is a constructive test of an alternative compactness argument.
For every positive integer `c` prime to three, its full predecessor
set meets every binary residue class in arbitrarily large integers.
Fix `0<=r<2^a`. If `r=0`, the inputs `2^(a+j)c` suffice. Otherwise
write the actual first `a` steps as

\[
 T^a(2^a n+r)=3^k n+d,\qquad k\ge1,\quad 3\nmid d.
                                                                  \tag{13}
\]

Two generates the units modulo `3^k`. One elementary proof uses
`v_3(4^(3^j)-1)=j+1`, obtained inductively by a binomial expansion;
the order of two is then `2*3^(k-1)`, the number of units.
Choose arbitrarily large `j` with `2^j c=d (mod 3^k)`. Then

\[
 n=\frac{2^j c-d}{3^k}\ge0
\]

makes the endpoint in (13) equal to `2^j c`, followed by `j`
actual even steps to `c`. This proves the assertion with every parity
and integer origin retained.

A positive cycle has a unit phase, for example the point after any odd
step. Hence its basin is dense for binary congruences. If a nontrivial
cycle existed, its basin and the disjoint basin of one would both meet
every binary cylinder, arbitrarily far out. Its indicator could not
depend on any fixed finite number of low digits, even after deleting a
finite initial interval. Taking the binary topological closure would
replace either basin by the same whole space.

**Post-mortem.** Finite residue abstraction and binary topological closure
discard the membership distinction the constructor must prove. Finite
automata reading the entire input are not limited to a fixed low-digit
quotient, so this does not refute finite kernels. A finite automaton
requires new whole-domain identities, not continuity inferred from the
finite cycle.

## Current proof map and exact remainder

| Link or construction | Present conclusion |
| --- | --- |
| Actual basin and tail invariance | Defined exactly, including zero; finite cycle labels alone do not select the least solution |
| Transfer from binary to unit ternary restrictions | L974, author 0, proves the exact family identity, both digit closures, every individual inverse word and generation of all higher unit states from any one unit state |
| Finite kernel of the actual basin | Open; coefficient normalization, cycle-phase quotient, finite saturation and fixed binary quotients do not construct it |
| Two-base finiteness to ultimate periodicity | Cobham consumer identified and reconciled with the held source at author standing; finite kernels remain an unmet hypothesis |
| Ultimate periodicity or one unit-state identity to basin rigidity | L975, author 0; the direct identity gives an elementary alternative consumer |
| Construct the unit-state identity | Open; bounded literal collision certificates fail by (8)--(10), and the attempted recursive height rank fails by (11) |
| Exclude every nontrivial positive integer cycle | Conditional on a missing supplier; L526 remains open |

The transfer and rigidity implications are held links. No cycle-excluding
supplier has moved, and no nontrivial cycle cell is removed. Over the
class of hypothetical nontrivial cycles, the universal state-identity
supplier is equivalent to L526: its forward implication is L975 and
the converse is vacuity. No strict slack or easier remaining hard link
has been proved. A further attack must construct actual basin identities
or introduce additional integer structure; naming a finite family or
its accepting path would repeat the same gap.

All short-run and missing-block complements remain in that obligation.
Repetition lengthens neither a maximal odd run nor a separator. The
source guard `d>=(2e+2)(2^(e+1)-1)` at `1^d0^e` does not cover
all cycles. The signed `-139` conductor, transient shortcut clocks,
`27` comparison, `369/368` repair, strict and enlarged `63/62` cuts,
rational `19/5` and differing surgery minima remain in
[controls.md](controls.md) and the route evidence. The additional
`23/5` control above is distinct from the `19/5` basin, whose minimum
is `3/5`. No structured alternative of an analytic inverse theorem is
assumed contradicted by any of these tests.
