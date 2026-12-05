---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/drift_records
desc: |
  Global multiplicative records supply actual long excursions at zero
  lower growth, but not balanced words. Fixed-seed height excludes one
  symbolic model; a coded slow-depth model defeats the proposed
  power-height supplier without asserting integer realization.
tags: []
sources: []
created: 2026-10-21T14:17:20Z
updated: 2026-12-05T07:02:38Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/drift_records

This tests two suppliers for the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/_index|fixed-orbit
DEEP sketch]]. The first selects records of the whole future multiplicative
drift, seeking balanced physical blocks. The second uses the fixed initial
integer to compare periodic matching length with accumulated drift. The
second rules out a particular infinite word that defeats the first, but
does not exclude the absent-inventory complement. No hard DEEP link is
closed. All results and controls are author work by Plasma AI.

## The actual selector and its intended implication

Fix the one positive orbit x_t=T^t(n), with Div, H2_V, global NT and
unbounded odd depths. Put alpha=log_2(3), a=alpha-1, and

\[
 O_t=\sum_{s<t}(x_s\bmod2),\qquad S_t=\alpha O_t-t.
                                                               \tag{1}
\]

Global NT says S_t tends to infinity. Its values are distinct: equality
at two different times would make a nonzero integer multiple of alpha
an integer. Beyond any actual checkpoint and any completed old halo,
take the unique minimum of S on that whole suffix. Having selected q_i,
let q_(i+1) minimize S_t for t>q_i. These are actual times, not
independent choices of words. They exist, tend to infinity, and satisfy

\[
 0<S_{q_{i+1}}-S_{q_i}\le a,\qquad
 S_t>S_{q_{i+1}}\quad(q_i<t<q_{i+1}).                \tag{2}
\]

The first step after a suffix minimum is odd; its increase is a. The
next suffix minimum is no higher than that next value, proving (2).
H2 permits beginning after arbitrarily late shallow pd checkpoints.
It does not put one at either selected endpoint or inside every block.

The full-orbit value-tail bound of
[[theory/g2_divergence/L926_actual_bridge_core_escape/_index|L926, author
tier 0]], supplies a finite orbit-independent K with sum_t 1/x_t<=K.
Multiplication of the actual shortcut ratios therefore gives

\[
 x_t=n2^{S_t}F_t,\qquad
 F_t=\prod_{\substack{s<t\\x_s\ {\rm odd}}}
       \left(1+\frac1{3x_s}\right),\qquad
 1\le F_t\le\exp(K/3).                              \tag{3}
\]

Thus log_2(x_t)-S_t is bounded on this same fixed integer orbit.
This consumes L926 only through its proved value-tail inequality,
retaining its qualitative Garcia--Tal input and the boundary at
Heppner's theorem, read in print with its proof not independently
verified. It extends no source theorem.

If g=liminf log_2(x_t)/t=0, the gaps B_i=q_(i+1)-q_i are unbounded
on every suffix. Otherwise, for some fixed B, every late increment in
(2) belongs to the finite positive set
{alpha J-L:1<=L<=B, 0<=J<=L}. Its positive minimum, and at least
one record per B time steps, would give liminf S_t/t>0. Equations
(2)--(3) contradict g=0. Consequently growing gaps can be selected
cofinally, beyond the old halos, in this branch. The g>0 branch is
not covered by this extraction.

The selected word has odd count J_i with
0<alpha J_i-B_i<=alpha-1, so B_i/J_i tends to alpha along those
growing gaps. It is primitive. If it were v^r with r>=2, the
first copy would have positive drift equal to 1/r of the whole
drift, contradicting the strict interior barrier in (2). This
supplies actual primitive near-critical words, with one copy each;
it does not supply their balance, eligible Farey parents or a second
copy. Word primitiveness does not imply that B_i,J_i are coprime.
Equality of two consecutive record words would give a square,
but such equality and the required lift estimate remain unforced.
Unbounded depth is not used in this extraction; it is retained in
the target and in the supplier tests below.

**Intended implication and deciding test.** Could these long excursions
be confined to a fixed narrow drift strip, forcing eligible balanced
blocks and then actual repetitions? The record construction supplies
only a lower barrier for its interior. It gives no upper barrier.
This is a different test from bounding the value gaps of consecutive
future minima: no new additive-gap inference is made from the bounded
ratio in (2). The test concerns literal word balance and occurrence.
Even a balanced block alone would still owe repetition and one common
nonzero lift bound.

## Zero drift does not supply balanced inventory

For j>=1 set

\[
 k_j=7j+3,\quad l_j=\lfloor\alpha k_j\rfloor,\quad
 e_j=l_j-(9j+3),\qquad
 B_j=(1110)^{2j}1^{j+3}0^{e_j}.                     \tag{4}
\]

Here e_j>=3, |B_j|=l_j, |B_j|_1=k_j, and each block's drift
delta_j=alpha k_j-l_j lies strictly between zero and one. Every
prefix of a block has nonnegative drift: the padding cycles have
positive drift, the long one-run increases it, and the final zeros
decrease it to delta_j>0.

The infinite concatenation B_1 B_2 ... has all the following word
properties. None asserts realization on a positive integer orbit.

- Each block start p_j is a whole-future word-pd point of depth three.
  Padding depths are at most three. The exceptional run in block k has
  depth k+3 and is at distance at least 8k from any earlier block start,
  so its score is at most 3(k+3)-16k<=9. The score decreases within
  that run, and zeros have depth zero.
- Odd depths are unbounded. Every factor of length at least six
  contains 111 or 00. Indeed the longest factor of the padding avoiding
  both has length five, and its two boundary types add no longer one.
  A cyclic mechanical word with 3/2<A/K<2 avoids both forbidden
  factors. Hence no growing eligible mechanical word occurs.
- Put beta={7 alpha}, which lies in (1/16,1/2). The exact integer
  comparisons 3^112>2^177 and 3^14<2^23 certify these bounds.
  Adjacent fractional parts satisfy delta_j+delta_(j+1)>=beta.
  Thus the drift at block starts tends to infinity, and nonnegative
  within-block drift proves global word-NT at every fixed base.
- The drift anywhere in the first j blocks is O(j), while their total
  length is of order j^2. Therefore S_t/t tends to zero, not just
  along one subsequence. The drift width within B_j is at least e_j,
  which tends to infinity.

The record selector is defined on this complete infinite word. It
has growing gaps by the argument above, but no growing eligible
mechanical word to select. The zero-growth restriction therefore does
not repair the proposed strip or inventory inference.

For every finite prefix v=B_1...B_N, let L=|v|, O=|v|_1 and c=c_v.
The actual positive completion

\[
 n_N=[-c(3^O)^{-1}]_{2^{L+3O}}                     \tag{5}
\]

has prefix v followed by 3O zeros. By
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|L829's positive
completion and whole-tail certificate, author tier 0]], every named
block start is pd against its entire actual future. The word and its
missing factors are literal on this finite prefix. The seeds vary;
neither Div nor whole-orbit NT is asserted for them.

**Post-mortem.** Whole-future drift records add a real global selector
and, at g=0, growing actual gaps. They do not compress a positive
excursion into a narrow strip. The failed inventory implication uses
only the word properties above, so the word is a valid test of that
implication, not a counterexample to DEEP. Actual integer realization
must enter beyond the selector. The next attempt makes that input
explicit instead of seeking another count or phase return.

## A fixed-seed arithmetic replacement

The divisibility mechanism is already recorded in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/repetition_length_rigidity/_index|repetition-length
rigidity analysis]]. Its fixed-point and varying-pattern forms are
the same instrument in their stated coordinates. The derivation here
states its use on global-NT orbits and tests zero-growth DEEP word
families; it is not a new general rigidity law. The earlier lead's
finite census for its different unit-gap candidate is not consumed
as an infinite repetition inventory.

For any actual power w^r at time u, with A=|w|, K_w=|w|_1,
carry c_w, delta_w=2^A-3^(K_w), and r>=2, the lift satisfies

\[
 \delta_w x_u-c_w=2^{rA}y,\qquad y\in\mathbb Z\setminus\{0\}.
                                                               \tag{6}
\]

The integer follows from the actual parity match. Zero would make
x_u the periodic rational fixed point of the word, contradicting Div.
Using (3), with C_0=n exp(K/3), gives the necessary inequality

\[
 2^{rA}\le |\delta_w|C_0 2^{S_u}+c_w.              \tag{7}
\]

This uses no bounded-lift premise. In particular the surplus

\[
 rA-\log_2\bigl(|\delta_w|2^{S_u}+c_w\bigr)         \tag{8}
\]

is bounded above by log_2(C_0), for every such power on the same
orbit. Forcing this surplus to infinity would contradict the fixed
integer hypothesis without needing mechanical inventory. The
operation searches actual record excursions for periodic stretches
whose lengths exceed this accumulated-height budget. Its deciding
test is whether the drift and pd hypotheses force such stretches.
This is a different use of integrality from treating the expanding
prefix carry as a fixed S-unit polynomial; no such treatment occurs.

The corresponding nonconsecutive test is equally elementary. If two
actual parity factors of length M start at u<v, their initial
integers are congruent modulo 2^M. Div excludes equality, so (3) gives

\[
 2^M\le|x_u-x_v|\le C_0 2^{\max(S_u,S_v)}.          \tag{7a}
\]

This is the parity-coordinate counterpart of
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/collision_face_ceiling/_index|the
equal-factor collision face]]. That page's specialized unit-gap
envelope and candidate conclusions are not used here; (3) supplies
the envelope and the displayed argument supplies (7a). Selecting
such a collision is still an open dynamical step.

For the specific word (4), the replacement succeeds. Its padding
at p_j is (1110)^(2j), with delta=-11 and carry 19 for the
period 1110. Its start would satisfy

\[
 11x_{p_j}+19\ge2^{8j},\qquad S_{p_j}\le j-1.       \tag{9}
\]

Equations (7) and (9) are incompatible for one fixed C_0.
There is also an elementary finite-seed bound independent of L926.
The affine map of each whole B_j has multiplier lambda_j in (1,2)
and positive additive term less than 4. To see the latter, the padding
map is rho^(2j)(x+19/11)-19/11, rho=27/16. After the deep run
and zeros the additive term is

\[
 \lambda_j\frac{19}{11}
 -\frac8{11}\frac{3^{j+3}}{2^{e_j+j+3}}-2^{-e_j}<4.
                                                               \tag{10}
\]

Hence x_(p_j)+4<=2^(j-1)(n+4). Any positive integer realizing
the first j paddings therefore satisfies

\[
 11\,2^{j-1}(n+4)\ge2^{8j}+25.                    \tag{11}
\]

The infinite word (4) has no positive integer realization. Its
finite positive completions do not converge to a fixed seed; (11)
quantifies the failure of that compactness argument. This excludes
this explicitly structured family, not general DEEP.

## The power-height supplier still needs new arithmetic

The success of (11) depends on long repeated padding relative to
accumulated drift. The following distinct word keeps the relevant
depth and drift conditions while removing that mismatch.

For j>=1 let h be the binary length of j, and set

\[
 A_0=11101110,\quad A_1=11110110,\qquad
 P_j=A_0 A_0 A_{b_1}\cdots A_{b_h},                 \tag{12}
\]

where b_1...b_h is the binary expansion of j. Both tiles have
length eight, weight six and positive prefix drift. Define

\[
 k(h)=7h+18,\quad l(h)=\lfloor\alpha k(h)\rfloor,\quad
 e(h)=l(h)-(9h+22),\qquad
 W_j=P_j1^{h+6}0^{e(h)}.                            \tag{13}
\]

Here e(h)>=8. Each W_j has length l(h), weight k(h), and total
drift delta(h) in (0,1). All its prefix drifts are nonnegative.
Padding depths are at most four, and each block begins in depth
three. A depth-four point occurs at least two steps after the
checkpoint; the deep run is at distance 8h+16. The same score
calculation therefore makes every block start a whole-future
word-pd point of depth three. The depths h+6 are unbounded.
Every tile contains 111, padding zeros are isolated, and the
terminal zero-runs have length at least eight. Every factor of
length 24 contains 111 or 00, so growing eligible mechanical
words are again absent.

There are 2^(h-1) indices of binary length h. Since
delta(h)+delta(h+1)>=beta>1/16, at the beginning of every block
j of binary length h>=3 the two preceding complete levels give

\[
 S_{p_j}\ge2^{h-3}/16>j/128.                        \tag{14}
\]

There is also S_(p_j)<j. Within-block drift is O(h), and block
length is of order h. Consequently global word-NT holds and
S_t/t tends to zero. These facts use the full infinite word,
not a finite sample or a proposed positive realization.

Crucially, every repeated factor is short relative to that drift.
The maximal one-runs of length at least seven are precisely the
deep markers, one per W_j. Two consecutive complete markers and
the interval between them identify the later index j: its marker
length gives h, and the preceding padding decodes the binary digits
in (12). Such a marked interval occurs only once.

Suppose a factor starting inside W_j agrees with its translate by
any positive displacement. If that matching interval
had length at least 3l(h(j+2)), it would contain the complete
markers of blocks j+1 and j+2 and their intervening padding.
The translate would repeat that uniquely coded interval, impossible.
Here h(k) denotes the binary length of k, and l is nondecreasing.
Thus every such match has M<3l(h(j+2)). For a power w^r,
r>=2, its first (r-1)A bits match their translate by A. It follows that

\[
 (r-1)A<3l(h(j+2)),\qquad rA<6l(h(j+2))=O(\log j).
                                                               \tag{15}
\]

Because |delta_w|>=1, (14)--(15) show that the surplus (8)
tends to minus infinity for powers starting in late blocks. At
the finitely many earlier positions their lengths are bounded by
(15). Thus one finite constant satisfies the necessary power-height
inequality for **all** powers of this infinite word. A growing
matching surplus is not a consequence of the stated word conditions.
The stronger match bound also makes
M-max(S_u,S_v) tend to minus infinity when the earlier match start
moves through late blocks. At the finitely many earlier starts M
is bounded. Hence one finite constant C satisfies every clock
comparison 2^M<=C 2^(max(S_u,S_v)) from (7a), including arbitrarily
nonlocal matches. No actual integer difference is constructed. This is
not an evasion obtained by checking only consecutive repetitions.

Every finite prefix W_1...W_N also has positive completions (5)
with all its checkpoints pd against the whole actual future.
The
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/translated_carry_returns|nonperiodic
carry-return argument]] excludes a positive integer realization of this
infinite coded word. Its constant in (8) is not identified with C_0
of an actual orbit. It is a countermodel only to the
proposed inference from depth, drift and the power-height or
equal-factor necessary conditions. These are weaker data than full
integer evolution. Its at least order N/log N named shallow pd
checkpoints up to time N are not asserted to satisfy any separate
orbit-level temporal count theorem. Such a theorem would be an
additional input, and no assertion of its scope is used here.

**Density convention.**
[[theory/wall/wallb/d1/L304_end_to_end_map/_index|L304's Theorem AF(ii)]]
is an upper bound for 1/alpha-O/N on a window from its fixed pd
anchor to a later bounded-depth pd endpoint. O counts odd steps,
not pd times. Its displayed O(log N/N) bound therefore supplies no
O(log N) count of pd checkpoints. It is vacuous when the parity-density
defect is negative. This is a scope comparison, not a new premise
or audit of that theorem; no pd-frequency bound is used in this note.

**Post-mortem.** Integrality genuinely excludes the fast periodic
model; it cannot be discarded when judging a word countermodel.
But the successful bound needs periodic matching to outrun the
fixed orbit's accumulated height. The coded model shows that the
available drift and depth information, even at zero growth and
with every power-height and equal-factor clock inequality imposed,
forces no such excess.
The next repair would have to control the actual carries or integer
cylinders of the nonperiodic record words. Their encoding is not
an information bound: a computable sequence of distinct labels
does not consume independent bits of its starting integer.

## Contribution and unresolved composition

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/drift_records/_index|exact
evidence]] checks positive finite completions, complete pd certificates,
the fixed-seed bound, the marker encoding, and finite specializations
of the repetition and nonconsecutive matching bounds. It also checks all
33 inherited positive 11010 controls, all six signed mechanical-parent
controls and the large L886 event at its exact range. Finite suffix records on those
controls are explicitly finite-horizon objects; their convergent
orbits do not satisfy global NT. The L886 comparison supplies no
renewal inside its halo; the new finite records are taken strictly
past its right endpoint. No sign, three-shift or physical address
is reduced or reassigned.

The surviving actual statement is the record extraction (2), its
g=0 unbounded-gap consequence, and the fixed-seed necessary bound
(7). None supplies eligible words, common cofinal repetition, or a
bounded nonzero signed lift. The coded model decides against both
the drift-strip supplier and its proposed power-height repair at
their stated word-data scope. It does not refute either a stronger
integer-orbit theorem or the commissioned DEEP joint.

The linked nonperiodic argument supplies a stronger integer test:
constant weighted carries on several actual intervals force divisibility
beyond literal matching. It excludes this coded word and the displayed
monomial-coded variants, even with variable degree, but does not force
such carry relations on the
target orbit. Another finite prefix completion, count cancellation,
or periodic-height comparison would leave the same gap. The exact
remaining obligation is still an actual common-cofinal parity/value
return with growing eligible words and one event-independent lift
ceiling, or the common primitive-core/height selection of L926.
If a growing bounded-lift mechanical family is supplied, L887
still covers only its fixed-repetition subsequences; unbounded
repetition and arbitrary sparsity remain. The absent-inventory,
no-common-ceiling and positive-lower-growth complements also remain.
No SAT, CT, CARRY or whole-L528 conclusion is claimed.
