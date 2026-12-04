---
name: research/spine_potential/g1_tower_kill_l527/kernel_rows_concordance
title: Concordance of kernel rows, the root line and the cost of leaving it
desc: |
  An index of one frame that this research area holds in three places:
  short kernel rows of a word series, the line on which an integer start
  puts them, and the cost of a row off that line. It lists the open
  suppliers the pages name, the one statement behind seven labels of the
  two-place tree, the kinds of routes recorded as failing with the pages'
  reasons, a dictionary to L13540, and a refuted two-variable form with
  its refutation. It derives nothing.
tags: []
sources: []
created: 2026-12-04T01:53:42Z
updated: 2026-12-04T01:53:42Z
---

# Concordance of kernel rows, the root line and the cost of leaving it

[[research/spine_potential/g1_tower_kill_l527/_index|..]]

***

**This page is an index. One frame is on file in three places of this
research area: short rows in the kernel of a word series, the line on
which a hypothetical integer start puts every such row, and the cost of
a row off that line. The page says where the frame is, lists the open
statements those pages name, groups the routes they record as failing
with each page's own reason, and matches their words with those of
L13540. It derives nothing and changes no standing.**

*Report, not derived here.* The concordance was compiled from one
reading of the pages it cites. Each quotation below was checked against
the page it is attributed to. Statements of claims are restated from
their pages. Each claim cited is author-recorded at tier 0 on its own
page, except where the text says that it is open or refuted. Where two
statements are set side by side, that is a reading of the two
statements, and no implication between them is derived here. The target
of all three places is
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, which says that no divergent positive orbit has checkpoint depths tending to infinity along pd times, and which is open]].

## The frame

The frame is stated most plainly on two pages.
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/source_kernels|The page on source kernels defines the series below, proves the source identity (S) and names the gaps E1 and W]].
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/arithmetic_escape|The page on the escape cost proves what a hypothetical start forces on the kernel and lists tested routes]].
In their notation, take a hypothetical positive integer whose orbit
under the shortcut map is the infinite word in question. Put
`y = x + 1` and read the word from just after a selected odd run,
where `y_0 = 3^(d_0) M`.

- **The series.** `F(z)` is the sum of `2^E z^O` over the even letters,
  where `O` and `E` count the odd and the even letters before that
  letter. A block of `r` even letters that starts at the counts
  `(O, E)` gives the one coefficient `2^E (2^r - 1)` at `z^O`.
- **The source identity (S).** `F(2/3) = -3^(d_0) M` in the 2-adic
  numbers.
- **Kernel rows.** Fix `rho` with `log2 3 - 1 < rho < 1` and put
  `m = floor(rho n)`. The kernel `K_n` is the set of integer
  polynomials `Q` of degree at most `n` with `[z^k] Q F = 0` for
  `n < k <= n + m`. Write `P` for the part of `Q F` whose degree is at
  most `n`.
- **The evaluated pair.** `a = 3^n P(2/3)` and `b = 3^(n + d_0) Q(2/3)`
  are integers, and `(A, B)` is the pair `(a, b)` divided by its whole
  gcd.
- **The root line.** By (S) the integer `A + B M` is divisible by a
  high power `2^V` of two. If `|A| + |B| < 2^H` and `A + B M` is not
  zero, then `M > 2^(V - H)`. So for a fixed `M` every row with
  `V - H` above `log2 M` has `A + B M = 0`: its pair lies on the line
  of the root pair `(-M, 1)`.
- **Leaving the line.** A row *escapes* when `A + B M` is not zero. The
  cost of leaving the line is the height of the cheapest escaping row,
  set against its `V`. One escaping row with `V - H` above `log2 M`
  contradicts the fixed `M`.

The claims around the frame, as the two pages use them:

- [[theory/g1_tower/L10446_weighted_source_kernel_price/_index|L10446 gives short weighted kernel rows with a positive surplus under a linear profile of the coefficients, so that one short pair with no integer root would exclude the start]].
  The profile `W_beta` is `v_2(c_k) = beta k + o(k)` and
  `log2 c_k = beta k + o(k)` on the support of the coefficients `c_k`
  of `F`.
- [[theory/g1_tower/L10449_cofinal_kernel_evaluation_rank/_index|L10449 gives rank two for the evaluation of the kernel at infinitely many orders, with no conclusion on heights]].
- [[theory/g1_tower/L10450_weighted_evaluation_factor_removal/_index|L10450 strips, under the same profile, every factor `3z - 2` from a short row and keeps it short, so that its evaluated denominator is not zero]].
- [[theory/g1_tower/L10451_cofinal_integral_ternary_head/_index|L10451 gives, when the primitive reduction modulo 3 is nonrational, rows with no integer root at infinitely many orders, without a height bound]].
- [[theory/g1_tower/L10447_sparse_source_head_obstruction/_index|L10447 is a control with the support and binary orders of a unit tape on which a nonzero head is exponentially expensive]].
- [[theory/g1_tower/L10448_dyadic_matrix_curvature/_index|L10448 shows that row and column scalings by powers of two cannot make all kernel matrices of a tending tape small]].

**What a start forces.** Under `W_beta` put
`eta_beta = (1 + beta)(1 + rho) - max(log2 3, 1 + beta)`, which is
positive. The page on the escape cost proves that a hypothetical `M`
forces the last successive minimum of `K_n` above
`2^(eta_beta n - o(n))/(M + 1)` at cofinally many orders, while the
first minimum is subexponential. In its words: "This is a necessary
condition, not a contradiction."

## Where the frame is on file

Three folders of this area hold it. The counts are of the pages in each
folder, with the index pages of their evidence folders.

1. [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|The pages on raw stretch ancestry state the frame for one infinite word, with the series in the odd count]]:
   31 pages.
2. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/_index|The two-place tree keeps one integer and no power series, and its later pages work with integer polynomials in the start]]:
   82 pages.
3. [[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|The pages on the normalized tail give a sketch of L527 through kernels of the source at normal cuts, and call the start the bank]]:
   142 pages.

The pages of all three ask one thing in different coordinates: a row,
or a certificate, that is not zero at the integer and is cheaper than
the precision, at the same orders, on one unchanged integer. None of
them proves it.

## The open suppliers on the pages on raw stretch ancestry

Nine suppliers are named there. Each is open on its page.

1. **GAP 1, with its explicit form (CC).**
   [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|The index of raw stretch ancestry gives the sketch whose one gap is an upper charge from the original source]].
   It asks to bound the sum over blocks of `d_end(j) + a e_j - T_j`
   "by the source and endpoint price plus logarithmic block costs,
   uniformly along one ordinary positive integer. Unknown." Of (CC) and
   its normalized form the page says: "Neither supplier is known, and
   neither is shown strictly weaker than L527".

2. **GAP E1, affordable arithmetic escape.** On the page on source
   kernels: "At cofinally many orders choose a sufficiently short
   vector outside the fixed nonzero integer-root line. Open even for
   arbitrary tending unit tapes." The page on the escape cost gives the
   size: an escaping `r` with `log2` of its norm at most
   `(eta_beta - eps) n` at cofinally many orders, for a fixed
   `eps > 0`, "or an evaluated pair with an equivalent positive
   valuation-height surplus".
   [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/graded_head_lifts|The page on graded head lifts keeps the even count as a formal variable and lists E1 as open at the same cofinal orders]].

3. **GAP W, the extension to whole words.** On the page on source
   kernels: "Supply sufficient cofinal prices for actual H1 words
   without a fixed profile. Open; L10448 blocks only a uniform
   diagonal-scaling shortcut."

4. **GAP EN, the selected cost.**
   [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms|The page on normal contact forms states E1 for forms of degree four in the source]].
   It asks, at unbounded same supplied orders, for an escaping form `q`
   with `log2` of its 1-norm at most `(2 - alpha - eps) n`. "A fully
   paid formal head suffices. Unknown even on the unit class."

5. **GAP SC, the direct signed alternative.** On the same page, at the
   same cofinal normal orders: `H_C < t B` and
   `log2(t B + P_C) <= (2 - alpha - eps) n + o(n)`. "The integral
   supplier remains open."
   [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/one_sided_source_lifts|The page on one-sided source lifts states the same supplier with its affine identity]].

6. **Q2-ESC.**
   [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/quadratic_normal_squares|The page on quadratic normal squares asks for an integral quadratic form with a nonzero source value and a bounded weighted norm]]:
   at one unbounded set of the same orders `m`, a form `A` that
   satisfies the page's condition (2), has `A(rho, -C)` not zero, and
   has `log2` of its weighted norm at most `(gamma - eps) m + o(m)`.

7. **The unpaid term.**
   [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/selected_source_characters|The page on selected source characters asks for a lower bound on a selected distance]]:
   at the same cofinal orders, for example the bound
   `delta_n >= 2^(-(2 - alpha - eps) n)` for a fixed `eps > 0`.

8. **Condition (5).**
   [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/prefix_preserving_lifts|The page on prefix-preserving lifts asks for feasible lifts with two bounded exponents]]:
   `log2 chi <= nu n + o(n)` and `e_n <= 2^(-eta n + o(n))` with
   `0 <= nu < gamma` and `eta > nu + 2 alpha - 3`, "on one cofinal
   normal sequence of every actual H1 word".

9. **The debts D and P.** The debt of growing blocks and the
   cumulative restriction on prefixes. The page on graded head lifts
   lists them with (CC): "Open; not supplied by the new selector." The
   page on normal contact forms adds: "No implication between their
   unpaid suppliers and EN is asserted."

Each of the nine asks for a bound at the same orders at which escape is
supplied.
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/literal_orbit_series|The page on the literal orbit series states the rule on orders and the closure by two cheap independent pairs]]:
a rank at one cofinal set of orders and a bound at another "cannot
silently be intersected".

## One statement behind seven labels in the two-place tree

The older part of the tree works with rational *centers*. For a pair of
centers the complete cost is `W = (M + 1) H(q0) H(qj) out(Q)`, as
defined on
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/_index|the index of endpoint directions, which states the open selection problem]].
There the statement reads: "The missing supplier is, for some fixed
delta>0, a cofinal actual-word construction with"
`log2 W <= (1-delta)N_j`. "L3784 supplies the conflicting lower charge,
not this upper bound." Here `N_j` is the clock of the prefix, and
[[theory/g1_tower/L3784_rational_center_residual_charge/_index|L3784 is the linear residual charge after both centers and the source are paid]].

The same statement, for other constructions, carries seven labels.

1. **GAP 2.**
   [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/_index|The index of primitive joint centers lists it for the joint centers of L3816]]:
   "Prove cofinal success on the same integer history, or obtain
   another actual-word loss inequality."

2. **GAP 2-chain.**
   [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/_index|The index of center chains states it for chains of centers]]:
   "On cofinal prefixes of the same history, select some fixed B and
   delta>0 with W_star<=2^((1-delta)N_j) and nondegeneracy."

3. **GAP C.**
   [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/_index|The index of center renewal states it for renewed centers]]:
   "select cofinal centers on the same history with
   W<=2^((1-delta)N_j) for a fixed delta>0".

4. **GAP 2-center.**
   [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/complete_centers/_index|The index of complete centers states it on its divisor grid]]:
   "Construct, cofinally on the same qualified H1 history, admissible
   grid data satisfying k tau Psi(e k/(d tau))<=2^(-delta N) Lambda for
   some fixed delta>0."

5. **GAP 2-packet, also SUP-bare.** On the index of primitive joint
   centers: "A cofinal construction V<=(1-delta)N_j on the same
   qualified infinite history would contradict this consumer, but no
   such upper bound is proved."
   [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/_index|The index of packet trees states it for trees of packets, and has the next two labels]]:
   "On cofinal prefixes of this same qualified infinite history,
   construct trees with V<=(1-delta)N_j for a fixed delta>0."

6. **GAP 2-root.** On the index of packet trees: "Produce a root
   satisfying P_root+log2 m_p<=(1-delta)N_j."

7. **GAP 2-signed.** On the same page: "A cofinal small-price
   intersection with the one original source remains unproved."

Each asks, on one unchanged history and at cofinally many prefixes, for
a complete cost below the clock `N_j` by a fixed fraction. The
constructions differ: one pair of centers, a chain of centers, renewed
centers, a divisor grid, a tree of packets, its root, a signed pair.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|The index of word phases states the form for center chains once more, as its GAP 1]],
and says of it: "The H1-restricted supplier is equivalent to L527 under
the consumer".

**Other open statements of the tree**, each in its page's words.

- On
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/_index|the index of the tree]]:
  "The path implication retained by L3794 and the exact floor-path
  exclusion L3797 remain conditional and open, respectively."
  [[theory/g1_tower/L3797_pointwise_growing_path_exclusion/_index|L3797 is an open exclusion of generalized paths with increasing clocks from one source]].
- Bounded least clocks among floor cycles through each fixed bank, the
  obligation that the pages write `PC_h(b)`. On the index of endpoint
  directions: "L3802 pays this obligation only at each fixed cycle
  length r. The constant C_(epsilon,r) remains unpaid as r grows."
- Slow clocks. On
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/drift|the page on drift, which has the two-place identities and the controls for the floor]]:
  "Remaining gap: clocks may grow arbitrarily slowly, or D_i/K_i may
  have unbounded local spikes."
- A loss that is uniform in the dimension. On the index of center
  chains, of its second route: "It is unproved; fixed-dimensional
  constants do not imply it."
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/alternatives|The page on alternatives to center chains states the logarithmic form of this loss, U-log, and its limits]]:
  "Calling U-log *strictly* stronger than L527 is unwarranted: no
  converse or separation has been proved."
- The universal statement on finite chains,
  [[theory/g1_tower/L12059_actual_word_phase_loss/_index|L12059, which is open]].
  On
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/source_loss|the page on source loss, which shows that this statement implies L527]]:
  "U-phase itself is open, and its converse is not established."
- The supplier of the run series. On
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/_index|the index of the run series, which defines the polynomial certificates of the dictionary below]]:
  "**Open supplier:** select positive-degree sections, or another
  fully paid normalization, for which this ratio tends to infinity
  cofinally along the original H1 history. Nonvanishing does not supply
  this height estimate."
- Positive certificates or signed ones. On
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/_index|the index of positive prices, which has the ceiling for positive certificates]]:
  "**Open:** prove that actual-word structure forces the positive
  affine price to grow on the required integer histories, or construct
  a fully paid signed polynomial family with justified integer-only
  nonvanishing and growing margin."
- The place of one integer. On the page on source loss: "the inference
  from count to a lower bound for the one original source is false
  without an additional arithmetic location estimate".

## The same gap on the pages on the normalized tail

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/_index|The index of the normalized tail lists eight numbered gaps]]
and opens its standing with "L527 and all universal suppliers below
remain open." Its central gap is an upper bound for the cheapest row
off the line of one start, at infinitely many orders. The pages state
it in eight forms.

1. **Square contact, off the line of the start: (N-U).**
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/_index|The index of nonroot selection states (N-U) with its matching lower bound]],
   and so does
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/root_pinning|the page on root pinning, which states the same gap after exact root pinning]].
   The bound asked is
   `log2(nu_n(Y)/(3^n 2^(J_(n-1)))) <= 2n/5 + o(n)` at cofinally many
   normal orders. "No proof of (N-U) is claimed." The page on root
   pinning writes: "[GAP] Prove a cofinal upper estimate incompatible
   with this ceiling for the same source and integer."

2. **Square contact, guarded.**
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/primitive_quotient|The page on the primitive quotient reduces the supplier to one weighted minimum]]:
   `log2(bar_mu_n) <= 2n/5 + o(n)`. This is the bound in the statement
   of
   [[theory/g1_tower/L3349_weighted_pade_h1_reduction/_index|L3349, which shows that it would imply L527 and does not prove it]].

3. **Rectangular contact: (R1).**
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/rectangular_contact|The page on rectangular contact states (R1) as its exact remaining supplier]]:
   `log2(mu_(n,N)/3^n) <= n/5 + o(n)` at `N = floor(9n/5)`.
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/_index|The index of current rows repeats it and adds a second contact]]:
   "or <=o(n) at N=floor(8n/5)".

4. **Any degree `H` with `n <= H < 2n`.**
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/_index|The index of degree extension states the supplier at variable degree]]:
   the bound asked is `log2(nu_(H,N)(Y)/B_(H,N)) <= 2n/5 + o(n)`.

5. **The largest degree.**
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/source_shadows|The page on source shadows treats the largest degree]]:
   "the cofinal 2/5 test is equivalent to irrationality of theta on
   this polynomial-growth source class".

6. **A character at 3.**
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/prime_character|The page on the prime character asks for character rows of bounded norm]]:
   its display (15) asks that `log2` of the 1-norm of `A` over the odd
   part of `g(A)` be at most `n/2 + o(n)`.

7. **Blocks of the word.**
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/_index|The index of ordered blocks states the supplier for ordered source gaps]]:
   "select cofinally many nonroot directions whose complete-content
   cost times full price is strictly less than the independently
   certified scale".

8. **Pointwise.**
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/formal_shadows/_index|The index of formal shadows states the pointwise form]]:
   "the word arithmetic would need to force Y2!=Y pointwise".

The pages do not offer these as weaker statements. Of (N-U) the index
of nonroot selection says "it is target-equivalent by vacuity". Of the
guarded form the page on the primitive quotient says that it is
"target-equivalent, not a weaker keystone". Of (R1) the page on
rectangular contact says: "It is a target-equivalent conditional
statement by the vacuity converse".

## Routes recorded as failing

Each line names a route, the page that records it, and the page's
reason. Most of these are finite tests. The pages limit them
themselves: on the index of the run series, "None of these finite
failures is a representation impossibility theorem."

### On the pages on raw stretch ancestry

From the page on the escape cost and the page on source kernels.

- Rank, determinant and an available residue class of the evaluated
  image. For fixed positive integers `M` and `r`, the lattice of pairs
  `(a, b)` with `3^r` dividing `b` and `a + b M` divisible by `2^V`
  has the same three properties, and each vector off the root line
  satisfies `max(|a|, |b|) >= 2^V/(M + 1)` all the same.
- One `Q` that cancels every coefficient between two cuts: "The two
  evaluated root tests are identical after scaling."
- A real lower bound from the height of the coefficients. For every
  `l >= 1` there is an integer polynomial `U_l` of degree at most `l`
  with coefficients at most 2 in absolute value and
  `3^l U_l(2/3) = 1`. "Thus coefficient height alone cannot
  lower-bound the real evaluation."
- Support and binary orders alone. L10447 has both and is expensive.
  "Literal consecutive binary weights are missing from that control;
  they are the additional structure the next escape attempt must use."
- Shortness alone. A recursion started at `-81` gives a series with
  bounded nonnegative coefficients and dyadic value `-81`, whose cheap
  rows in the sample have the root. "Shortness alone is
  insufficient."
- The split of the theta series of the Thue–Morse bits into `2^r`
  phases: "it supplies no finite Mahler closure".
- One diagonal scaling for every order. L10448 refutes it, and the page
  adds that it "does not obstruct general row combinations".
- Rank and the removal of factors alone: "Formal-series rank and factor
  division are largely multiplier independent and cannot by themselves
  distinguish the target."
- Literal weights without growing depths. For the cycle through 1 and
  2, "every nonzero evaluated kernel has the admissible root one".
- Positivity and bounded coefficients. On the page on normal contact
  forms, of a positive control with a dyadic integer value: "neither
  positivity, bounded coefficients, qualitative nonrationality nor
  homogeneous shortness can replace a proof of the literal selected
  price".
- A ternary unit at the head, in the time coordinate.
  [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/ordered_prefixes|The page on ordered prefixes has the series in the time coordinate and the failed selector]]:
  for `G(z)`, the sum of `3^j z^(v_j)`, every integral kernel vector
  has `q_n` divisible by 3, and "The proposed leading-unit selector in
  this coordinate is false."

### In the two-place tree

**Drift and floor cycles.** All on the page on drift, except the last.

- Closing growing cycles at no cost by a generalized edge: "no held
  theorem forbids these growing-length cycles".
- Numerical restrictions with finite drift, as a supply of a small
  fractional part: "the numerical restrictions plus finite drift do
  not supply fractional-part approximation."
- Integrality with both completions and no strict floor: "integrality
  plus both completions alone fail on the integer rounding model."
- Dropping the 3-adic denominator: "The shortcut that discarded the
  3-adic denominator is invalid."
- One repeated cycle as a test. On the index of the tree: "No single
  repeated cycle tests L3797."

**Centers from prefixes and products.**

- Centers taken from prefixes.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/prefix_centers|The page on prefix centers computes the moving forms and their three cases]]:
  "moving a center forward buys real accuracy at linear rational
  height; moving it backward makes the height cheap and loses
  proximity".
- The alternating reciprocal product.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/reciprocal_products|The page on reciprocal products shows that the product cancels the joining banks and keeps the full toll]]:
  "The source-sensitive comparison nevertheless restores the full
  toll".
- Cross-ratios. On the same page: "It removes all banks, but also
  removes the original source".
- The product of curvature coefficients in place of the outside part
  of their sum.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/geometric_centers|The page on geometric centers tests signed extrapolation at its full cost]]:
  "Replacing the outside part of their SUM by the product of those
  coefficients is false."

**Endpoint directions and convergents.**

- Lattice reduction of the endpoint.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/finite_tests|The page of finite tests on endpoint directions has the fully charged lattice and center tests]]:
  "ordinary Thue reduction does not price the real error".
- Continued-fraction centers after an inserted depth. On the same
  page: "the changing source itself pays the clock".
- Refreshed directions. On the index of endpoint directions:
  "intermediate correction heights cannot be charged additively to the
  final W".

**Returns, cuts and phases.**

- Adaptive centers on prefixes of the word.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/_index|The index of word returns has the return costs and the restoration of the word]]:
  "no adaptive choice in this family supplies a fixed-fraction
  saving."
- Deleting boundedly many exceptional cuts.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/_index|The index of joint cuts has the charge over all cuts]]:
  "the intervals between them still have growing support".
- A fixed nonpositive correction of the source with removal of the
  last toll.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/_index|The index of phase transport cites L3812 for it]]:
  L3812 "excludes a fixed nonpositive source correction followed by
  exact terminal toll removal".
- Strictly increasing clocks by grouping, fresh centers with `Q = 1`,
  and phase laws alone.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/phase_transport/finite_controls|The page of finite controls on phase transport has the three tests]]:
  "Ties keep cycles; strictness needs an extraction whose uniform
  finite version is false."; "both rational heights restore the
  price"; "The phase laws alone do not separate the conjecture from
  cyclic controls."

**Partitions, trees and chains of centers.**

- Positivity taken as nondegeneracy.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/degeneracy|The page on degeneracy has the crossing pairs]]:
  "nondegeneracy cannot be obtained by free deletion".
- Unrestricted smooth sums as a test.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/finite_controls|The page of finite controls on primitive joint centers has the exact sources and witnesses]]:
  they "do not test complete primitive word groupings".
- A repair by linear forms in logarithms after Baker and Stewart, and
  a Fourier charge.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/excursions|The page on excursions has both repairs with their failure points]]:
  the first "fails at a specified height estimate"; for the second,
  "absolute-L1 bookkeeping itself carries an exponential-in-K toll".
- Fixed cores and sublinear births. On the index of center renewal:
  they "cannot supply a fixed fractional margin".
- Integrality of the intermediate banks as a filter, and the theorem
  of Väänänen and Wallisser for variable sequences. On the page on
  alternatives to center chains: the first is "FALSE as a source of
  new restriction"; the second "lacks the fixed q-difference
  equation".
- Counting residue classes and nesting. On the page on source loss:
  "nested singleton residue sets are a counterexample to that
  inference alone".
- The integer shadow of a transported center.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/shadows|The page on shadows has the exact shadow and its charges]]:
  a sublinear remainder "does not make the last charge negligible".
- The fixed-dimensional theorem at every node of a tree. On the index
  of packet trees: "Applying the theorem indiscriminately at every
  tree node pays an avoidable loss."
- The toll between two endpoints must survive.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/endpoint_elimination|The page on endpoint elimination has an actual word on which it does not]]:
  "the assertion that the intervening toll must survive at its full
  size is false".
- Fixed windows in the region of the Subspace theorem.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/window_limits|The page on window limits tests a slow ramp]]:
  "these points fail the required smallness before any count of
  exceptional subspaces could help".
- Extra fixed primes.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/arithmetic_repairs|The page on arithmetic repairs finds finite gains only]]:
  "This is a failed quantitative repair".
- Centers at fixed points of bursts.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/burst_centers|The page on burst centers bounds their full cost from below]]:
  "This is a proved failure of this explicit center rule on the stated
  regime".
- A bound for `v_3(2^G - 1)` carried from blocks of even letters to
  complete words.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/raw_tolls|The page on raw tolls has the extremal tolls of complete words]]:
  "That bound is false."

**The run series.** This part is nearest to the frame.

- Shifted tails as new dimensions.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/linear_forms|The page on linear forms of the run series computes the module of the tails]]:
  "all shifted tails belong to one rank-one module".
- A bounded rank for each defect. On the index of the run series:
  [[theory/g1_tower/L12062_one_run_full_rank_defect/_index|L12062, where one changed run changes a Hankel matrix by full rank]],
  "refutes the proposed bounded-rank-per-defect premise exactly".
- Covers of fixed degree, and a positive finite margin read as an
  exclusion.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/paid_selection|The page on paid selection has the fully charged covers and the controls]]:
  "Even the regular word fails in this fixed-degree cover"; "A
  positive finite margin alone is neither ternary-specific nor an
  exclusion of every five-map history."
- Certificates with nonnegative coefficients on an unchanged source.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/source_horizon|The page on the source horizon bounds them by the source]]:
  "its margin can never exceed log2(M+1) on an unchanged integer
  source".
- The published theorem for two phases, used for more.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/two_phase|The page on two-phase schedules applies the theorem of Rochev as a premise from outside]]:
  "Pairwise independence cannot replace joint independence of a
  growing sum."
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/phase_encoding|The page on phase encoding tests the block encodings, with L12068]]:
  "every such encoding with dm>=3 fails". Of its table of margins by
  period the page says: "The last two rows show why no monotone law in
  phase count is inferred."
- Annihilation by the exact ratio.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/polynomial_modules|The page on polynomial modules has the exact loss]]:
  "It removes M."
- Unrestricted closure under integer combinations, and derivatives.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/source_lattices|The page on source lattices has both, with L12069]]:
  "the possible primitive outputs of a full-rank module are ALL
  primitive polynomials of that degree"; "losing as much as one full
  source clock per derivative".
- One lattice volume.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/_index|The index of charged modules cites L12066 for it]]:
  "a Minkowski bound based only on the common lattice covolume cannot
  improve the uncompressed positive determinant's margin." The page
  adds: "It leaves individual short directions and lower-dimensional
  shapes open."
- Coarse growth as common positivity.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/growth_counterexample|The page on the growth counterexample has the abstract control of L12067]]:
  "What is false is its proposed replacement by the three coarse
  growth properties alone."
- The moving point of the full prefix.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/moving_deficit|The page on the moving deficit computes it, with L12064]]:
  "the same explicitly charged representation goes the opposite way".
- More dimension or degree with nonnegative coefficients. On the index
  of positive prices:
  [[theory/g1_tower/L12070_positive_polynomial_affine_ceiling/_index|L12070, the ceiling for certificates with nonnegative coefficients]],
  "proves that every nonnegative-coefficient polynomial has margin
  less than two bits above the exact best positive affine price of its
  same source class, in every degree and dimension."
- A pointwise induction on the loss.
  [[theory/g1_tower/L12073_local_toll_one_loss_increment/_index|L12073 is the pointwise bound, and it is refuted on actual finite chains]].
- Two sums identified from positivity and convergence at both places.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/integer_only|The page on integer-only certificates has the counterexample and the signed form `17M - 7`]]:
  "Positivity and convergence in both places alone do not identify
  those values."
- The auxiliary series of the Thue–Morse runs in one variable.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/positive_prices/auxiliary_series|The page on the auxiliary series has its exact recursion]]:
  it is a "two-variable, two-transformation system".
- Subexponential geometry as a reason that no fixed window can close,
  and a pigeonhole count of exponent tuples.
  [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/windows|The page on windows has the fixed-window condition and both points]]:
  "It refutes the inference from subexponential word geometry to the
  inability of a fixed window to close a contradiction."; "a collision
  can give zero".

Two results of this part say what a supply of certificates cannot rest
on if it never uses the integer. On the index of positive prices:
[[theory/g1_tower/L12071_coherent_positive_affine_prices/_index|L12071 shows that the best positive affine margins stay bounded exactly when the common 2-adic source is a positive rational]],
and "A formal-word supplier without the integer premise would owe the
stronger rational exclusion too". On the index of charged modules:
"The form 17M-7 separates the rational source 7/17 from every positive
integer, while M-7 retains its inadmissible integer root. A fully paid
selection from actual complete words remains unknown."

### On the pages on the normalized tail

Sixteen kinds, each with pages that give the reason.

1. Volume, index, rank or local jets read as escape.
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/aligned_squarefree|The page on aligned squarefree routes]]:
   "Volume does not supply the gcd condition".
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/_index|The index of slow ramps]]:
   "This refutes rank plus volume plus local jets plus squarefree
   generators implying short escape." On the page on the primitive
   quotient: "The first test rejects a generic area-only repair."
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/projected_cosets|The page on projected cosets]]:
   "Index estimates alone do not imply (6)."

2. The shortest direction taken as off the line. On the index of
   formal shadows: "the shortest full vector has exactly the original
   positive chart root", and "This refutes automatic root escape by
   the shortest direction". On the page on the primitive quotient:
   "Automatic escape of the first minimum is also false at finite
   source orders."

3. The guard at 3 in place of the start's own line. On the page on
   root pinning, the guarded minimum "can be exponentially larger".
   [[theory/g1_tower/L3379_positive_bank_guard_gap/_index|L3379 has a family on which the cheapest row off the line of the start costs at most `68 * 2^n` and the guarded minimum is at least `(3/sqrt(50)) 3^n`]].

4. Prescribed unit values.
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/_index|The index of causal selection]]:
   the selector "supplies saturation, not a strict-margin member".

5. Division by the root factor at no cost. On the page on root
   pinning: "Deflating P alone does not preserve contact."
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/_index|The index of full contact lattices]]:
   "Integer saturation of a selected rational vector space does not
   close it under division by BX-A."

6. Neighbours. On the index of the normalized tail: "plain coprimality
   is already false at C_7=2059."
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/neighbor_recurrence|The page on the neighbour recurrence]]:
   "a proposed universal short-period support bound would be false".
   On the page on root pinning: "multiplying adjacent constants can
   overpay."

7. One row with a real envelope. On the page on rectangular contact:
   "**False: an entire real envelope enforces source congruences.**"

8. A premise modulo a fixed prime drawn from the form of the word.
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/_index|The index of escape costs]]:
   "A fixed prime nonrationality assumption does not follow from
   structural H1."

9. Carrying the content divisor of a periodic tape to other tapes.
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/transfer_diagnostics/_index|The index of transfer diagnostics]]:
   "simply copying the periodic content divisor is insufficient".
   [[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits/_index|The index of confluent limits]]:
   "This refutes literal divisor transfer across this window".

10. Finite annihilators and functional equations for a nonperiodic
    tape.
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonperiodic_sources|The page on nonperiodic sources]]:
    a finite annihilator "cannot restore the exact-ramp construction."
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/structural_repairs|The page on structural repairs]]:
    "There is no nonzero finite scalar relation".

11. Explicit auxiliaries that do not pay.
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/pade_images/repairs|The page on repairs of Padé images]]
    has monic forms with `V - H` equal to -2, -66, -244 and -963, and
    says "This gives no growing-margin law."
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/scalar_controls|The page on scalar controls]],
    of an auxiliary taken from Rochev's construction: "The proposed
    targeted restriction fails its first size test."
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test/_index|The index of the Hermite test]]:
    "these two explicit triangular choices do not produce a useful
    first-jet height margin at the tested orders."

12. A real or index lower bound read as cheapness.
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/pricing|The page on pricing in the full prefix]]:
    "B=2 passes the area/root test and fails the nonroot test."

13. Accounts of local gain.
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/paid_ratios|The page on paid ratios]]:
    "A factor 1.01 at every qualifying block is false", and "even a
    strictly positive bonus after charging all price growth is false".

14. Extension of a basis and operator norms.
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/constructions|The page on constructions of integral sources]]:
    "This misses the linear bound SC."
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/projected_complements|The page on projected complements]]:
    the crude product "loses superlinear logarithmic height."

15. Filters at the boundary and jets.
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/boundary_tests|The page on boundary tests]]:
    "The paid margin is negative for m>=10."
    [[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources/_index|The index of boundary sources]]:
    "Counting these as independent original-bank equations is false."

16. The same estimates at multiplier 5. On the index of degree
    extension: "For a=5 the closing margin changes sign." On the page
    on the prime character: "Formula (6) cannot pay the
    multiplier-five height". The page on root pinning draws the
    consequence: "Any further estimate must isolate its 3-specific
    input".

## Dictionary to L13540

[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_index|L13540 states a conditional criterion: a linear floor for the even steps of every positive orbit follows from a bound on the quotients of one root descent on a supplied pair of rows, and that bound is open]].
Its section "What was on file and what is new" cites the same pages.
The tables set the words side by side. They are a reading of the
statements. No equivalence between the columns is derived.

### Raw stretch ancestry and L13540

| Pages on raw stretch ancestry | L13540 |
| --- | --- |
| the series `F(z)`, the sum of `2^E z^O`: one cell for each odd count | `F(X)`, the sum over the even letters `j` of `2^(j + r_j) 3^(d - r_j) X^(l_j)`: cells of length `d`, evaluated at `x = (2/3)^d` |
| (S): `F(2/3) = -3^(d_0) M` in the 2-adic numbers | `v_2(Z + F(x)) >= T` with `Z = 3^d (n + 1)` |
| a kernel row `Q` of `K_n`, with `P` the part of `Q F` of degree at most `n` | a row `(P, Q)` of order `M` and degree `k` |
| the window ratio `rho = m/n`, above `log2 3 - 1` | the order over the degree, less one; in rectangle I the degree is `floor(4M/7)` |
| the evaluated pair `(a, b)` and its primitive form `(A, B)` | the integer values `3^(dk) P(x)` and `3^(dk) Q(x)` |
| on the line of the root pair `(-M, 1)` | pinned: `P(x) = -Z Q(x)`, clause (a) |
| escape | two rows with independent values at `x`, where a descent of L772 ends |
| rank two of the evaluated kernel at infinitely many orders, with no height (L10449) | clause (b): two neighbouring rows that are independent as polynomial pairs, from the word alone |
| removal of the factor `3z - 2` (L10450) | a step that divides a row with both values zero by `A X - B`, at charge 1 |
| the cost: `log2` of the norm of an escaping row against the margin `eta_beta n` | the product of the charges of a descent against the reserve, `2^(T/2000)` in rectangle I; the quotient `kappa` against `beta` |
| the profile `W_beta`, and GAP W for words without one | not needed: the statement is about every finite word within the bound on its even letters |
| what a start forces: the last minimum of `K_n` is above `2^(eta_beta n - o(n))/(M + 1)` | clause (c): every descent on an admissible pair costs more than the reserve |
| GAP E1 | the hypothesis of clause (d) |

The descent is that of
[[theory/g1_tower/L772_iterated_evaluation_root_repair/_index|L772, which removes the roots of the determinant of two rows one division at a time, with a product bound for the cost]].
Read side by side, the hypothesis of clause (d) asks what E1 asks, an
affordable row off the line, with two differences. It is asked at every
large clock and for every finite word within the bound on its even
letters, where E1 is asked at cofinally many orders of one infinite
word. And it is asked of one descent from one supplied pair, where E1
takes any short row.

### The two-place tree in the words of raw stretch ancestry

The tree's frame is on the index of the run series. Each complete
stretch is `2^(K_i) m_(i+1) = 3^(D_i) m_i + A_i` with `A_i > 0`.
Eliminating the banks gives `F_j(M) = 3^(S_j) M + T_j = 2^(N_j) m_j`
for the same source `M = m_0`. A certificate is a primitive integer
polynomial `P` of degree `e > 0`, with coefficient sum `H` and fixed
divisor `2^nu` on the class of `M`. If `P(M)` is not zero then
`log2 M >= (nu - log2 H)/e`. "No theorem constant depends on e here."

| Pages on raw stretch ancestry | Two-place tree |
| --- | --- |
| the start `M` | the source `M = m_0` |
| the evaluated pair `(a, b)` of a kernel row | the certificate `a + b M`, of degree one in the source |
| on the root line | `P(M) = 0`: a source root, an admissible root |
| escape | nonvanishing: `P(M)` is not zero |
| the margin `eta_beta n` against the height of the row | the margin `nu - log2 H` of the certificate |
| GAP E1, at cofinally many orders | an upper bound on the cost at cofinally many prefixes of one unchanged history |
| GAP W, words with no fixed profile | slow clocks and growing windows |

### The normalized tail and L13540

The letter `kappa` means two things below: on the tail it is the
constant of a cross determinant, and in L13540 it is the quotient of
L772.

| Pages on the normalized tail | L13540 |
| --- | --- |
| the bank `Y = x_0 + 1` | `n + 1`, with `Z = 3^d (n + 1)` |
| the source `f(q)`, the sum of `2^j q^(s_j)` over the even steps (L3349) | `F(X)`, with cells of length `d` |
| a normal cut `n` and the kernel `K_n` of the `P` of degree at most `n` with `[P f]_k = 0` for `n < k < 2n` | a row of order `M` and degree `k` |
| the image `3^n (P(2/3), [P f]_(<=n)(2/3))`, of rank two | the values of a row at `x` |
| every image value `Y w_1 + w_2` is divisible by `2^M`, `M = 2n + J_(n-1)` (L3350) | pinning, clause (a) |
| the root line through `(1, -Y)` and its generator (L3350) | the pinned line |
| the nonroot minimum `nu(Y)`: the least norm of an image `w` with `Y w_1 + w_2` not zero (L3379) | the cheapest pair of independent values |
| the guard: 3 divides `w_1` and not `w_2`, with minimum `mu_n` | none; it is a ternary test for being off the line |
| `P_1 C_2 - P_2 C_1 = kappa q^(2n)` with `kappa` a nonzero integer (L3349) | `P V - U Q` is not zero for an admissible pair |
| rectangular contact: degree at most `n` and contact `N`, `n < N <= 2n` (L3353) | the three rectangles |
| the zero-image fibre `(2 - 3q) K_(n-1,N)` (L3353) | a division by `A X - B` of a row with both values zero |

The claims in this table are
[[theory/g1_tower/L3350_root_pinned_quotient/_index|L3350, which gives the congruence that puts every image on the line of the bank modulo the precision]],
[[theory/g1_tower/L3353_rectangular_odd_filters/_index|L3353, which gives rectangular contact and its zero-image fibre]],
and L3349 and L3379, cited above. L13540's own page says that the
conditional shape of its clause (d) is on file for one such orbit at
the ratio `5/9` of degree to order, and that its rectangles have
`4/7`, `9/16` and `17/27`.

### Neighbouring rows and root divisions already on file

These bear on clauses (b) and (c) of L13540.

- **The determinant of two consecutive rows.**
  [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/contact|The page on contact tests proves the identity for the diagonal pair]].
  With `P_n(0) = 1`, degrees at most `n` and `P_n f - C_n = 0` modulo
  `q^(2n+1)`, it gives
  `P_n C_(n+1) - P_(n+1) C_n = (h_(n+1)/h_n) q^(2n+1)`. "Consecutive
  normal orders n,n+1 then do have distinct directions."
- **A warning on the choice of rows.** On the same page, the choice of
  `P` of degree below `n` "has FALSE adjacent-direction separation":
  at the orders 41 and 42 of the alternating word the two rows are `P`
  and `q P`.
- **Consecutive orders are not supplied there.** "Cofinal consecutive
  normal orders on arbitrary H1 have not been established here."
  Clause (b) of L13540 supplies an independent neighbouring pair on
  every word within its bound.
- **Neighbours are not a second supplier.** On the page on root
  pinning, of neighbouring pencils: "Thus they do not create an
  independent small supplier."
- **The count and the cost of root divisions.**
  [[theory/g1_tower/L10759_bounded_contact_defect/_index|L10759 bounds the number of exact divisions by the common residual degree and leaves the height of each relation unpaid]].
  [[theory/g1_tower/L3332_confluent_contact_repair/_index|L3332 removes a whole multiplicity of the root in one quotient, with its height as the open input]].
  [[theory/g1_tower/L12373_useful_root_quotient/_index|L12373 divides a relation among rows on the line and says when the quotient leaves the line]].
- **Saturation does not remove the root.**
  [[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/_index|The index of short contact spaces]]:
  "A degree-one rational-clock factor is possible in a large saturated
  subspace, so degree and saturation do not settle this." On the
  index of full contact lattices: "Twenty-one successive cuts
  therefore need not remove the actual root."
- **The largest degree.**
  [[theory/g1_tower/L3899_maximal_degree_shadow_quotient/_index|L3899 computes the second minimum at the largest degree up to a polynomial factor]],
  and
  [[theory/g1_tower/L3897_variable_degree_contact/_index|L3897 gives the rows of unequal degree and order with their exact evaluation kernel]].
  [[theory/g1_tower/L10754_finite_pd_proxy_counterexample/_index|L10754 is a finite form of the rate at the largest degree, and it is refuted]].

## A refuted form in two variables

**The statement (D) below is false.** It is the frame's open statement
in two variables with the start left out. It is recorded here with its
refutation, because the reason it fails is one the pages give in
advance.

*Report, not derived here.* The statement and its refutation come from
an earlier working text that is on no page of the corpus. A second
reader judged the refuting construction correct as written. Nothing in
this section was derived again for this page.

**Setting.** Fix `eps = 2^(-40)` and `lambda = 7/12`. Take integers
`L >= 10^6`, `d >= 10^6 log2((L + 3) d + 2)` and `r >= 0`, and a word
of `(L + 3) d` letters, odd or even. At the start, at the end and at
every change of letter, the count of odd letters and the count of even
letters are each within `r` of a multiple of `d`. The word has `s`
blocks of even letters, and `1 + r + s <= eps d`. No start and no
divisibility condition is part of the setting.

Keep the first `L d` letters. Each block of even letters in them gives
two *corners*: one of sign minus at its beginning and one of sign plus
at its end. At a corner with `o` odd and `e` even letters before it,
write `o = d i + u` and `e = d j + v` with `i` and `j` the nearest
integers. Put `G = ceil(L/100)`, and let `S(X, Y)` be the sum over the
corners of the signed terms `2^(2r + u + v) 3^(r - u) X^(G + i) Y^j`.
Every point `(G + i, j)` must lie in the cone `C` of the integer points
`(a, b)` with `0 <= b <= lambda a`.

Put `x = (2/3)^d`, `y = 2^d`, `k = floor(59 L/100)` and
`H = 2^(floor(d/1000))`. Let `D_k` be the points of `C` with `a <= k`,
and `J_L` the points of `C` with `a + b < L`. A *short denominator* is
a nonzero integer polynomial `A` supported in `D_k` such that the part
`P` of `S A` on `J_L` is also supported in `D_k`, with every
coefficient of `A` and of `P` at most `H` in absolute value.

Write `S` as the sum of `X^i S_i(Y)`. Cut the degrees `a = 0, ..., k`
into the maximal intervals `I_1 < ... < I_p` on which the set of the
`i <= k - a` with `S_i` not zero is constant. For a short denominator
let `z_I(A)` be the sum of `A_(ab) x^a y^b` over the points of `D_k`
with `a` in `I`. Let `V` be the rational span of the vectors with
coordinates `z_(I_1)(A), ..., z_(I_p)(A)`, over all short denominators.

**Statement (D), refuted.** For every such word, no real vector `q`
orthogonal to `V` has `1 = q_p < q_(p-1) < ... < q_1 < 1 + 2^(-d/5)`.
For `p = 1` this says that `V` is not zero.

**What it was for.** Suppose that a positive integer `n` follows the
word and that its bit length is a small enough fixed fraction of the
length of the word. Put `W = 2^(2r) 3^r x^G (n + 1)`. Then every short
denominator has `P(x, y) + W A(x, y) = 0`: every short row lies on the
line of the root `W`. For `a` in `I` let `s_I` be the sum of
`x^i S_i(y)` over `i <= k - a`. Then `P(x, y)` is the sum of
`s_I z_I(A)` and `A(x, y)` is the sum of `z_I(A)`, so the vector
`q_I = 1 + s_I/W` is orthogonal to `V`. For an integer `n` it
decreases strictly to `q_p = 1`, with `q_1 < 1 + 2^(-d/5)`. So (D)
would say that no such `n` exists. In the words of the frame, (D) asks
for a row off the line of every ordered `q` within the width, and it
never uses the integer. A second reader judged this deduction from (D)
correct as written. With (D) false it proves nothing.

**The refuting family.** Put `t = 1000001`, `B_0 = 10000 (t + 1)`,
`K_0 = B_0^(t+1)`, `u_i = K_0 + B_0^i` for `0 <= i < t`, `U` the sum
of the `u_i`, and `J = 1000 (1 + U)`. Let `C(T)` be the product of the
`1 - T^(u_i)`, and `f_j` the coefficients of `1/C(T)`. For
`j <= J + 1` each `f_j` is 0 or 1, since `j` has at most one
representation by the `u_i`. Let `b/a` be a convergent of
`log2(3/2)` from above with `a` large, so that
`0 < b - a log2(3/2) < 1/a`. Put
`d = 2000000 (1 + floor(log2 a))`, `L = J (a + b)` and `r = 1`. Write
1 for an odd letter and 0 for an even letter. There are two cells,
`cell_0 = 1^(ad-1) 0^(bd-1) 1 0` and `cell_1 = 1^(ad-1) 0^(bd-1) 0 1`.
The word is `cell_(f_0) ... cell_(f_(J-1))` followed by `3d` odd
letters. For large `a` it meets every condition of the setting.

The argument has five steps. Put `M_0 = X^a Y^b`.

1. The word gives `S` equal to `X^G` times the sum over `j < J` of
   `M_0^j (15 M_0 - 18 X^a + 3 M_0 f_j)`. Through total degree below
   `L` this agrees with the rational function `E/D`, where
   `D = (1 - M_0) C(M_0)` and
   `E = X^G ((15 M_0 - 18 X^a) C(M_0) + 3 M_0 (1 - M_0))`. For every
   pair `(P, A)` that meets the contact conditions, of any height,
   `D P - E A` has no term of total degree below `L`. Its total
   degree is below `L`, because `1121 L/1200 + G + L/1000 < L`. So the
   two products are equal: `D P = E A`.

2. Put `Q_0 = M_0(x, y) = 2^(d (b - a log2(3/2)))`, which is above 1.
   Then `D(x, y)` is not zero, and `W = -E(x, y)/D(x, y)` is positive,
   since `15 Q_0 - 18 x^a > 0` and `C(Q_0) < 0` for odd `t`. So
   `P(x, y) + W A(x, y) = 0` for every pair.

3. For `0 <= c <= k` let `h(c)` be the number of `j < J` with
   `G + (j + 1) a <= k - c`. The intervals are the level sets of `h`.
   On the interval of `c` put `q` equal to 1 plus `x^G/W` times the
   sum over `j < h(c)` of `Q_0^j (15 Q_0 - 18 x^a + 3 Q_0 f_j)`. Every
   term is positive and the last interval has `h = 0`, so the `q_I`
   decrease strictly to 1. The sum of `q_I z_I(A)` is
   `A(x, y) + P(x, y)/W`, which is zero. So `q` is orthogonal to `V`.

4. The width: `0 < q_1 - 1 <= 12 J (J d/a)^t`, and this is below
   `2^(-d/5)` for large `a`, because `t > 400000` and
   `d/5 <= 400000 (log2 a + 1)`. So (D) fails on this word.

5. The root is a rational. Put `z = W/(12 x^G) - 1`. It is a positive
   rational with odd denominator `q_*`, the product over `i` of
   `2^((a + b) d u_i) - 3^(a d u_i)`, which has fewer than `L d/1000`
   bits, and `z` follows the whole word. For a positive integer `n`
   that follows the first `L d` letters, `q_* n` minus the numerator
   of `z` is a positive multiple of `2^(L d)`. So every such `n` is
   above `2^(999 L d/1000)`.

The working text adds a second family, with `t` growing like
`(log2 d)/100`, whose width is below `2^(-10^(-9) d log2 d)`. So no
fixed multiple of `d` in place of `d/5` saves (D).

**The reason, in the frame's words.** On these words the root line is
there, and its root is a rational, not an integer. A statement about
the word alone must fail wherever a rational of small denominator
follows the word. Two pages say this in advance. On the page on root
pinning: "Cross-cut small determinants can pin a rational bank;
rationality alone cannot exclude the integer in question." On the
index of positive prices: "A formal-word supplier without the integer
premise would owe the stronger rational exclusion too". The hypothesis
of clause (d) of L13540 has the integer inside it: it is asked only of
words "whose rows all have P(x) = -Z Q(x) for one integer Z >= 1".

## What this page does not cover

- The frame's words ("arithmetic escape", "nonroot", "integer-root",
  "root pair", "source root", "admissible root", "root pinning") also
  occur on pages of other folders of this area. The folders with the
  most such pages are `original_source_reciprocals`, `nonlinear_values`,
  `direct_confluence`, `fixed_source_windows`, `proportional_gap` and
  `positive_source`, and the part of `adaptive_carry` outside the
  two-place tree. They were not read for this page.
- The lists of failed routes are not complete. For the pages on raw
  stretch ancestry only the two core pages and three further pages were
  used. For the tree and the tail, each line above is one that a page
  states in the quoted words; routes whose reasons could not be quoted
  briefly were left out.
- No claim page of the tree was opened beyond its statement and
  standing.
