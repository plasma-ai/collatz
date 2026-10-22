---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport
desc: |
  Guarded inverse transport across actual separators keeps both height
  and arithmetic. Fixed-terminal and bounded-count suppliers fail, with
  a uniform signed-shadow obstruction. A direct endpoint with a variable
  odd count can escape those failures; its fixed-orbit forcing is open.
tags: []
sources: []
created: 2026-10-21T16:14:29Z
updated: 2026-10-21T16:14:29Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/evidence/_index|evidence/]]: Exact paired inverse identities, complete smaller-origin trajectories,
signed-shadow controls, and full finite inverse searches with only a
proved height prune. The universal obstruction has a separate proof.

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/separator_obstruction|separator_obstruction]]: A surviving positive prefix with one exponent-two separator can defeat
every half-neighbor pullback with a prescribed bounded excess of odd
inverse steps, even when its shortcut clock is unrestricted. A signed
integer shadow gives the uniform bound; no divergent orbit is constructed.

***

**Target and standing.** This author-recorded construction attacks the
fixed-origin alternative in the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/_index|global
CARRY sketch]]. For one fixed `V`, let `F_V` mean positive divergence,
`H2_V`, global `NT`, and unbounded odd depth, with that sketch's exact
definitions. If this class is nonempty, choose its least positive
member `n`. It is odd, and every later value is at least `n`.
Constructing `0<m<n` and finite `s,t` with `T^s(m)=T^t(n)`
would contradict minimality. All four predicates, including the same
`V`, transfer through a common tail. No construction is supplied by
that conditional consumer alone.

The operation here allows different clocks and crosses the earlier
separators, outside the within-run restriction in
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/ordered_prefix_repair/local_replacements|the
ordered repair analysis]]. Its proposed local suppliers fail as stated.
The original mechanical inventory/lift/window joint and the SAT
obligation remain open. None of the finite examples below is a
divergent-orbit counterexample.

## Exact transport, including temporary overshoot

Write the actual accelerated odd orbit as `x_0=n,x_1,...`, with
`x_i=(3x_(i-1)+1)/2^(a_i)` and exact exponent `a_i>=1`.
For a positive odd `y`, the inverse

\[
 I_\ell(y)=\frac{2^\ell y-1}{3},\qquad \ell\ge1,
\]

is a positive odd integer exactly when `2^ell y=1 (mod 3)`.
A three-multiple has no odd inverse. At other points the legal
exponents are even for residue one and odd for residue two.
If another inverse is owed, the output must also be a unit modulo
three; a final origin may be divisible by three.

For a paired state `y_i=A_i(x_i+1)+E_i`, one actual exponent
`a_i` and one alternative inverse exponent `ell_i` give

\[
 A_{i-1}=2^{\ell_i-a_i}A_i,
\]

\[
 E_{i-1}=\frac{2^{\ell_i}E_i+
       2^{\ell_i-a_i}A_i(2^{a_i}-2)-1}{3}.          \tag{1}
\]

These equations follow by substituting the actual forward equation;
they do not replace its integer guard. An extra inverse without
changing the original rank instead sends
`(A,E)` to `(2^ell A/3,(2^ell E-1)/3)`.

For an initial half-neighbor, the equivalent coordinates
`y_i=(x_i-c_i)/2^(h_i)` obey

\[
 h_{i-1}=h_i+a_i-\ell_i,\qquad
 c_{i-1}=\frac{2^{a_i}c_i+2^{h_{i-1}}-1}{3}.       \tag{2}
\]

The offsets lie in `Z[1/2]` on legal paths. Neither `h` nor `c`
must be nonnegative. The final test is literally
`m=(n-c_0)/2^(h_0)` in the interval `0<m<n`.

For example the actual pair `119,59` has a common future at `101`.
Crossing earlier exponents `1,4` backwards with inverse exponents
`3,2` gives

\[
 59\longmapsto157\longmapsto209,
 \qquad(h,c):(1,1)\longmapsto(-1,1/2)\longmapsto(1,3).
\]

The original points are `421,79,119`. Thus
`T^10(421)=T^9(209)=101`, although the intermediate alternative
`157` exceeds its paired original point `79`. With the earlier
exponent two instead of four, the original is `105` and the same
alternative `209` is too large. The favorable example already
descends along its original path; it is not a least-origin witness.

## Price the whole inverse word

Put `S_k=sum_(i=1)^k a_i` and
`P_k=prod_(i=0)^(k-1)(1+1/(3x_i))`. Then
`x_k=n 3^k 2^(-S_k)P_k`. A legal inverse word with `r>=1`
odd steps and total exponent `L` has

\[
 m=2^L3^{-r}x_k-R,\qquad R>0.                     \tag{3}
\]

The remainder starts at zero and changes by
`R -> (2^ell R+1)/3` at each outer inverse. Thus
`2^L x_k<=3^r n` is an exact sufficient height test, but it is
not necessary: the positive remainder can also make `m<n`.
Equivalently, the gain
`S_k-L+(r-k)log_2(3)` exceeding `log_2(P_k)` suffices.
No estimate on the actual forward product supplies such an alternative
word or its legal residues.

Minimizing the next inverse exponent does not minimize the final
origin. For every integer `t>=0`, the endpoint `Y=11+54t` has
the two legal backward words

\[
 \begin{aligned}
 (1,4,2):&\quad Y,\ 7+36t,\ 37+192t,\ 49+256t,\\
 (3,1,2):&\quad Y,\ 29+144t,\ 19+96t,\ 25+128t.
 \end{aligned}                                    \tag{4}
\]

The first word takes the least unit-producing inverse at each
nonfinal point. Paying two more at its first step instead saves three
at the next step. The final smaller value is half the larger plus
one half. Its paired offset is negative: `(h,c)=(1,-1)`.

**Post-mortem.** A local residue repair changes the next residue and
its cost. An amortized inequality must price that later guard too.
Keeping two branches removes the specific greedy choice in (4),
but supplies no bound through the complete earlier word.

## A fixed half-neighbor can lose every smaller origin

The actual prefix from `111` has accelerated odd points

\[
 111,167,251,377,283,425,319
\]

and exponents `1,1,1,2,1,2`. The depth-six run from `319`
ends in two even steps at `911`. All points of the combined prefix
are at least `111`. Its eligible half-neighbors are

\[
 159,239,359,539,809.                               \tag{5}
\]

Every positive start below `111` reaches `{1,2}`, and none visits
any value in (5). The complete finite trajectories, including their
eventual two-cycle, are replayed by the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/evidence/_index|exact
evidence]]. Therefore no smaller start reaches one of these chosen
terminals, at **any** clock or odd count. Enlarging the inverse beam,
allowing a temporary height increase, or adding arbitrarily many
inverse steps cannot repair this particular terminal choice.

The original endpoint has a different answer. The start `103`
reaches `319` in thirteen odd steps and nineteen shortcut steps;
`111` reaches it in six odd steps and eight shortcut steps.
The backward word from `319` to `103` is

\[
 (2,1,2,1,1,3,2,1,1,1,2,1,1).                    \tag{6}
\]

No start below `111` reaches `319` in fewer than thirteen odd
steps. The same finite census gives a minimum of nineteen odd steps
to `911`, against twelve for `111`. Thus allowing one extra inverse
odd step per original even step also fails at both endpoints: its
allowances would be two and four, while the necessary excess is seven.
These count minima are finite computational conclusions with complete
origin coverage, not asymptotic statements.

**Post-mortem.** The half-neighbor has the right common future but
can have the wrong entire ancestry. The useful replacement is to
invert an actual endpoint with a variable count, so it does not
prescribe the wrong terminal or require a second even step. Equation
(6) shows a literal escape. A bound proportional to the observed
separator count does not follow from this escape; the displayed
one-extra-per-even-step candidate already fails.

## Bounded count excess does not supply a uniform separator rule

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/paired_inverse_transport/separator_obstruction|signed-shadow
argument]] gives a uniform version of the count restriction. For any
`J>=0`, take an actual prefix with accelerated exponents
`1^(d-1) 2 1^s`, where `d>=2J+4`, and use the half-neighbor
inside the second odd run. If the original prefix has `k=d+s`
odd steps, **every** positive inverse origin below the original seed
requires more than `k+J` odd steps. All inverse exponents and
shortcut clocks are allowed.

There are actual positive examples with the entire original prefix
above its seed, arbitrarily large second-run depth, and two following
even steps. The seed can also be required to be divisible by three.
The proof prices both the inverse height and an integer signed shadow
through the earlier run. It excludes the shadow `-1` that would
otherwise allow a cost-free run of exponent-one inverses.

**Post-mortem.** This rejects the finite supplier, including the
two-choice version, rather than merely finding its search width too
small. Extra odd count is a substantive resource. The initial seed
and its depth vary in the examples, so this is not a counterexample
to an orbit-dependent allowance on one fixed divergent origin.

## The remaining direct-endpoint attempt

An unrestricted inverse of an actual odd endpoint avoids both
terminal selection failures. A positive inverse path automatically
supplies a literal shared future, and (3) tests its height with its
actual remainder. What remains is to construct such a path below
the same fixed least `F_V` origin.

Several tempting replacements do not discharge that construction:

- The forward `NT` gain prices the already existing inverse path
  back to `n`. It does not compare that path with a distinct guarded
  word. On that original word the gain in (3) is exactly zero.
- `H2_V` supplies cofinal bounded-depth present-dominated anchors
  and future clearance. No supplied clause controls residues of a
  cheaper inverse word or its accumulated count difference.
- If a smaller coalescent exists at one endpoint, its difference
  in odd count from the original path is constant on their common
  future. Conversely an origin-dependent finite count allowance with
  a successful path already gives that coalescent. Merely asserting
  such an allowance restates the original demand.
- For each fixed endpoint, the minimum of its positive inverse
  ancestors is an integer at most `n`. These minima along the actual
  forward orbit form a nonincreasing integer sequence, hence stabilize.
  Stability at `n` is precisely the case still needing exclusion;
  monotonicity gives no strict drop.

The last statement follows because every ancestor of one endpoint
is an ancestor of every later endpoint. It is an exact consequence,
not a mechanism forcing the minimum to decrease. No argument from
the supplied hypotheses to a strict drop is retained. The terminal
and bounded-count proposals are rejected at their stated scope;
the direct-endpoint operation remains available, but no credible
uniform repayment theorem has been constructed for it. The global
sketch therefore still owes the fixed-orbit arithmetic forcing link,
as well as the separate SAT exclusion.

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/inverse_renewal/_index|killed
inverse alternative]] supplies a bounded comparison principle and
tests its source-conditioned construction. Finite congruence envelopes
lose the literal support, an explicit unbounded power retains a growing
terminal term, and the weighted source spine leaves its initial
injection. A bounded Green-function difference is constructed, but
positivity at an actual source endpoint remains equivalent to the
smaller-coalescent demand. This does not supply the missing strict drop.

## Source scope and evidence

The local odd-even-even merging mechanism is prior art:
[[../library/angeltveit_2026_improved_collatz_check_algorithm/_index|Angeltveit's
Section 2.4, Lemma 2.9, describes it and credits Hercher's Lemma 9]].
Its comparison is with the original seed. It supplies no theorem
pulling every later half-neighbor through an earlier prefix. The
source's statement and discussion were read in the held transcription;
the inverse identities and separator obstruction here are derived
directly, not attributed to an unread source proof.

The local identity used here can also be checked directly. If
`x=2^D q-1`, `q` is odd, and `4` divides `3^D q-1`, then
the original has `D` odd steps followed by two even steps. Its
half-neighbor has `D-1` odd steps, one even step and one odd step.
Consequently

\[
 T^{D+2}(x)=T^{D+1}((x-1)/2)=\frac{3^D q-1}{4}.
\]

This elementary identity supplies the local merger in the construction;
its comparison with the fixed earlier origin is the separate gap.

The evidence checks literal positive paths, signed affine transport,
the greedy comparison, the complete smaller-origin census for (5)-(6),
negative-shadow controls, and complete inverse searches on stated
finite separator families. The universal separator bound is proved
in the linked argument. The evidence supplies no test divergent orbit,
independent verification, SAT result, or full CARRY conclusion.
