---
name: research/moving_height_block_potential/native_selection
desc: |
  Native unit-fold cells, a full inverse-minimality barrier and a fixed-reserve repair, with the remaining original-price coverage gap.
tags: []
sources: []
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T21:13:20Z
---

# research/moving_height_block_potential/native_selection

***

The target is convergence of every positive integer. The boundary
target is [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16]],
with the original x and actual changing block heights retained throughout.
The inverse-source consumers below are alternatives sufficient for
convergence; they do not establish D16. All closed claims cited here
are author-recorded, tier 0.

## Whole argument and exact open links

1. Actual blocks are finite. Keep 2^A_j n_j=3^T_j x+C_j at every
   actual boundary n_j=B^j(x), with its full native history.
2. The [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|complete finite inverse envelope]]
   m_D(n) is the minimum of positive odd sources reaching n in at
   most D odd edges. Common-tail transport proves
   m_(D+t)(B(n))<=m_D(n). Every branch retains positive integer
   sources, exact valuations, original x and the endpoint's actual height.
3. A strict value m_D(n_j)<x proves x converges by strong induction
   on x. The companion's native orbit meets x's; its earlier history
   is not substituted for x's earlier blocks.
4. With D=T_j, the [[theory/models_computation/moving_height_blocks/L9758_first_run_source_fold/_index|first-run folds]],
   [[theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum/_index|paired-word progression]]
   and [[theory/models_computation/moving_height_blocks/L9763_native_unit_folds/_index|guarded unit-fold prefix classes]]
   supply strict improvement on unbounded native classes. Their exact
   price and integrality guards leave a complementary region.
5. The [[theory/models_computation/moving_height_blocks/L9764_guarded_inverse_minimality/_index|guarded minimality theorem]]
   proves that no original-depth companion can improve x while it
   follows a finite native concatenation of M0=(1,2,1,1,2) and
   M1=(1,1,2,1,2). Thus an original-depth universal selector needs
   positive-integer escape from this language. **[GAP: integer escape].**
6. A declared repair fixes an initial reserve q=4 once at x and uses
   V_j=m_(T_j+4)(n_j)/x. It is nonincreasing by the same transport.
   The [[theory/models_computation/moving_height_blocks/L9765_fixed_reserve_native_families/_index|two reserve-four families]]
   prove strict improvement for every native parameter in two original
   residue classes, even at actual first boundaries with m_T=x.
7. **[GAP: uniform original-price coverage].** Prove that every original
   reaches a strict branch at some actual boundary. A concrete sufficient
   target is j<=16 for the reserve-four consumer. No such horizon, nor
   even universal eventual strict improvement, is proved. The sixteen
   choice here is a target, not an implication of the tested classes.
8. **[GAP: literal D16].** The separate power-crossing route still needs
   an actual contracting-power boundary within sixteen. Its carry-payment
   theorem does not force one, and its height restriction is not a
   certificate for the smaller-height D16 cases.

The necessity of a bounded-horizon merger target for convergence is
unknown. With an unrestricted finite horizon, universal merger and
convergence imply each other. No strictly weaker keystone claim is made.

The [[theory/models_computation/moving_height_blocks/L9770_source_dependent_reserve_families/_index|source-dependent carry lift]]
provides a further construction for link 7. Choose a verified native
carry orbit d to 1 with length t and valuation E. At the original
x=3^r X with r>=t, put H=E+2(r-t). For delta=1 or2, an integral
candidate is

\[
p=\frac{2^s(2^{H+\delta}X+d+1)}{3^s}-1,
\]

provided 3^s divides its displayed numerator before the factor 2^s.
The exact price guards are 2^(H+delta+s)<3^(r+s) and
2^s(d+1)<3^s. This p has r+s native edges to 2^delta x+1.
The delta=2 branch meets every original after one further edge;
delta=1 meets either M-prefix. Thus these guards pay the actual
first boundary with reserve r+s fixed once at x. They hold on
unbounded CRT families for every r compatible with the chosen carry.
The carry 1 gives reserve asymptotic to (ln2/ln(3/2))*r; carry 27
has t=41,E=70 and lowers that reserve on other ternary classes.

Two exact limits keep this construction separate from coverage.
The actual first boundary 603 to1291 has no smaller incoming source
at any depth, certified by a finite forward-closed set. Increasing
the reserve cannot accept that boundary. Also, on a binary word
whose original is divisible by3, applying these same branches at
later original points produces prices at least 2x+1. After one
forward edge the local ternary valuation is zero, so the local
construction permits only carry1; its divisibility is exactly paid
by the preceding actual run of valuation1. Resetting the comparison
to that later point conceals this price failure. Other paired carries,
or selection after escape, remain possible; their uniform coverage
is the unresolved link.

## Guarded branches and price failures

At an actual point y after R original edges, write y+1=2^s v and
beta=v2(3^s v-1). For beta>=2, the half branch
p2=(y-1)/2 has a native s-edge path to the run endpoint when s>=2.
The third branch p3=(y-2)/3 has a native (s+1)-edge path there
when 3 divides y+1. Their prices in joint source/carry coordinates
y/x=P+Q are (P+Q-1/x)/2 and (P+Q-2/x)/3. At the next actual
boundary they cost T-R and T-R+1; the latter respects the original
budget when R>=1.

Eight exact b=1 prefix types followed by a successful half-fold run
and four prefixes M_a M_b (1,3) followed by a successful third-fold
run satisfy their prices for every native lift. They meet by at most
boundary six. The proof retains unbounded run length and terminal
valuation, not only sampled trajectories. Literal witnesses include
283 with companion 159 at B=911, and 479835 with companion 324255
at its second boundary 1109297, all still above their originals.

The half branch is not uniformly cheap: at x=239 the runs (4,1)
and (5,3) give p=303>x, with a genuine meeting at 577. Since a
b=1 head has y=1 modulo 3, its half source is a multiple of 3 and
has no native inverse. A different incoming carry is needed to repair
that particular price. Likewise the universal fixed companion
oddpart(3x-1) fails: 75 reaches 1 in three odd edges, whereas its
proposed companion 7 reaches 13 at that depth. Ordinary descent can
already accept 75; this does not refute the full envelope.

The full paired transfer m=2^delta n+d remains available. The
[[theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut/_index|remaining-budget cut]]
requires delta>=R,d>0 and R actual reference edges with valuations
at most two. It is not extended past the reference's length when
the reserve-four repair is queried.

## The binary language and its native obstruction

The suffix-carry guard Q<=9/2 before every reverse valuation 2
allows only identity, positive delta with positive carry, and the
exceptional state (delta,d)=(0,2). Integer oddness and the forbidden
multiple-of-three inverse exclude all transitions to a smaller source.
For M0/M1, the invariant letter-boundary bound is Q<=287/115 and
the largest relevant internal bound is 319/115<3. Hence for every
finite native k-letter word from x to y, m_(5k)(y)=x exactly.
Appending the actual remaining tail proves the same equality at every
actual boundary inside that prefix.

This is an all-length full-envelope theorem, not a coefficient-limited
search. The unguarded counterexample L9759 has suffix peak
104605/19683>9/2 and remains outside its hypotheses. A finite binary
word or a sufficiently large lift is not by itself compatible with
sixteen actual boundaries. Neither D16 nor universal later merger
is refuted.

For the positive-integer exclusion GE_bin, the
[[theory/models_computation/moving_height_blocks/L9767_binary_language_integer_interfaces/_index|exact integer interface]]
is u_(k+1)=floor(243u_k/128), with every remainder in {8,9}.
Existence of an infinite positive integer orbit in that restricted
floor map is equivalent to existence of the native binary path.
Such a path would diverge. The original-depth selector must force its
escape; a universal reserve-four selector would also exclude it by
ordinary induction, but no such coverage theorem is supplied.

Fixed-suffix determinism fails without a height guard by native CRT
families. The sufficient suffix length grows linearly along a
hypothetical path. A proposed universal shortcut-length ratio 1.21 is
already violated by x=1990154519345679494715849383 and letter word
1001101011000100: its 112 shortcut edges divided by source bit length
91 give 16/13. This is a literal finite-word counterexample to that
bound, not a failure of integer escape itself. Fixed or eventual
periodic letter paths are excluded by the exact divisibility
128^(mN) | (243^m-128^m)x+C. An aperiodic escape theorem remains
missing. Arbitrary rational or 2-adic word realizations do not supply
an infinite positive integer or define its moving-height blocks.

## Fixed reserve: first tests and exact limits

For all k>=0, the sources 9051+20736k and 20391+20736k have
native companions 7151+16384k and 16111+16384k. The nine-edge
incoming words meet the corresponding five-edge M-word, so four
extra incoming edges suffice at the actual first boundary. These
originals have residue 60 modulo 81 and no own positive inverse.

At x=20391, B(x)=36749 with T=10 and m_10(B)=20391, while
m_14(B)<=16111. This is the intended separation between original
depth and a fixed initial reserve. It does not reset x or any height.

The [[theory/models_computation/moving_height_blocks/L9766_early_merger_limits/_index|early-endpoint exclusions]]
prevent overextending the family. Source 423 follows M1 to 805, which
no smaller odd source ever reaches, even with unlimited incoming depth;
its next point and first boundary are 151<423. At x=603, the first
boundary 1291 has T=7 and m_11=603. Source 2215 survives reserve
four through two boundaries but descends at its third, 961.

The continuation test queries later actual boundaries against the same
original. All 32 native M-starts below 4096 are accepted by boundary
three with reserve four; the first-boundary survivors are exactly
603,1959,2215,3931. This is a finite test only. It supports continuing
the construction at changing boundaries and leaves all-height coverage
of the original 3-adic classes as the exact open input.

## Information, controls and evidence

The [[theory/models_computation/moving_height_blocks/L9769_ternary_inverse_reserve_barrier/_index|ternary divisibility barrier]]
shows why a fixed larger incoming reserve does not uniformly remove
the binary-language obstruction. For every q, a native M-prefix
starting at x divisible by 3^q has m_(T+q)(y)=x; the same equality
holds at actual boundaries inside that prefix. Even the adaptive
reserve v3(x)+4 fails there when v3(x)>=6. These are unbounded
native families at every finite word length, not infinite integer
paths or D16 counterexamples. Selection must also address such
sources after escape, force escape, or use a reserve outside these
bounds. Uniform later-boundary coverage remains open.

The [[theory/models_computation/moving_height_blocks/L9768_exact_relative_carry_reconstruction/_index|exact pair (x,R), R=C/(3^T x), recovers the entire native prefix]].
Thus an algebraic reset formula alone does not rule out exact
source/carry potentials. Quantized or representative-substitution
models need their own precise failure argument.

The seven originals keep their first boundary descents
7,8,12,3,3,4,14. None lies in the two reserve-four classes or the
two-run subclass; the first-run certificates and remaining cases retain
their exact scope. The 14-boundary witness's first edge already descends,
and the source 2081751768559 uses 788 valuation bits through sixteen
blocks. Neither fact can be removed by resetting the original.

The unit identities for 3x-1 leave cycle minima 5 and 17 unpaid,
because the required run or price guard fails. The guarded minimality
proof uses positive 3x+1 carry, and is not transferred to negative
carry or multiplier five. Native reserve-four checks retain 5 and 17
under both controls; accepting 13 via 5, or 27 via 17, under 5x+1
leaves a smaller nonconvergent original.

## Exact inverse-query safeguards

The native envelope is a legitimate finite consumer only when an
exclusion is complete. A floating logarithmic tolerance can reject
a genuine strict improvement: x=1000000001, p=999999999 and
y=1499999999 satisfy p<x and S(p)=y. The same construction
with x=2^k+1 and p=x-2 gives arbitrarily small relative gaps.
Floating arithmetic may order a search but cannot decide this cut.

An exact-depth valuation table must also be completed independently
of any minimum over shorter depths. At endpoint 5, the native reverse
path 5 to13 to17 has valuations 3,2, so H_2(5)=5 in valuation
coordinates. A bound sufficient to truncate a shorter-prefix minimum
can leave this exact-depth minimum unfinished. An actual-boundary
witness is x=29206175, B(x)=112405133 at T=17. The smaller
source 19470783 reaches it with the 18-edge native word

    1,1,1,1,1,2,1,1,2,1,2,1,1,3,1,1,4,1.

Thus an exclusion there at depth T+4 is false. These examples are
query failures, not counterexamples to D16.

The retained
`wiki/theory/models_computation/moving_height_blocks/evidence/util/exact_inverse.py`
builds H_k modulo
3^(k+1), through k=8. It truncates a candidate first valuation b
only when b+k-1 is at least the best completed exact-depth cost.
For a reverse path whose first point below x occurs at depth k,
every earlier point is at least x. Hence, for total valuation B,

\[
p\ge\frac{2^B m}{3^k}(1-1/(2x))^k
 \ge\frac{2^B m(2x-k)}{2x3^k}.
\]

For k<2x, the exact integer exclusion test is
2^B m(2x-k)>=2x^2 3^k. For k>8 use B>=H_8+k-8;
its resulting bound decreases with k, so only the largest remaining
depth needs checking after depths 1 through8. For all thresholds,
the universal inverse lower bound (2/3)^r(m+1)-1 gives a finite
monotone cutoff on b. Query outputs distinguish witnessed hit,
exhausted exclusion and undecided at the node cap. A capped query
is never an exclusion. The shared entry point with
`--exact-inverse-only` checks the displayed witnesses and compares
500 deterministic queries with the independent all-one-bound search.

The source-dependent target with q(x)=2*v3(x)+4 fixed once at x
remains open at sixteen boundaries. Native tests leave it unrefuted,
but the L9770 first-boundary exclusion requires any proof to use
later boundaries for some originals. Larger initial carry libraries
alone cannot circumvent that exclusion.

The [[theory/models_computation/moving_height_blocks/L9775_fixed_word_boundary_scope/_index|fixed-word scope lemma]]
shows that a prefix shared by two sources of one height lies before
their first block boundaries. It does not rule out variable-word or
height-parametrized later selectors. Five exact sources at height 15
exclude every smaller incoming source through depth T_1+6 at their
first boundary, yet their second boundaries satisfy
x<z<(3x+1)/2 and z=2 modulo 3. The one-edge source (2z-1)/3
then pays the unchanged original. Uniform entry into such guards
remains open; the finite examples do not supply an unbounded class.

The [[research/moving_height_block_potential/ternary_credit|ternary-credit order]]
is a separate sufficient consumer with its own local cover and residual
selector. Its all-one inverse branch has an exact ordinary-price guard,
but a smaller Phi value alone does not imply a smaller ordinary ancestor:
the first boundary 27 to 71 is an all-depth counterexample. The two
prices must not be silently mixed in an induction or an inverse cut.

## Further expanding languages

Two other shortcut alphabets have native odd words
(1,2),(2,1), and (1,1,1,2,1,1,4),(1,1,1,2,1,2,3).
Their letter multipliers are 9/8 and 2187/2048. Positive carry
makes their letter endpoints grow. Positive-integer escape from
each language remains open, including its aperiodic possibilities.
Finite native residue classes and growing lifts are not infinite
integer realizations. The separate GE_bin obligation is unchanged.

The shared `--language-tests-only` first test uses one specified
large native lift per queried word and full same-depth inverse queries.
For the 9/8 alphabet, after prefix 000 all 2048 continuations to
length 14 are complete finite-depth exclusions. For the 2187/2048
alphabet, first-switch words 1,01,...,000001 pay through the
one-edge guard. Both queries at length 7 and all four at length 8
exhaust their 30000-node caps and remain undecided. They are not
exclusions. Every returned hit is replayed with its complete incoming
word and exact affine original price. Stopping extensions of a paid
test prefix is only the finite experiment's selection rule, not a
coverage theorem for all lifts of longer words.

Late switching remains the missing input: the elementary payer's
slope grows with the number of expanding letters, so its early
success does not pay arbitrary late switches. The unpaid first-block
family 6*8^k-7 for odd k>=5 also exits its repeated 101 language
without earning a Phi prefix payment. Language exit and either
original-price payment require their own proofs.

The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
rebuilds all exact inputs and complete finite exclusions with
`--native-selection-only`. Finite panels test the symbolic arguments
and do not close the uniform coverage or integer-escape gaps.
