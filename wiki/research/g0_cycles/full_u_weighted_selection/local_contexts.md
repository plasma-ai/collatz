---
name: research/g0_cycles/full_u_weighted_selection/local_contexts
desc: "Local context repairs without global spread, their uniform-window ceiling, and positive near-cell controls for word-weighted selection."
tags: []
sources: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-29T02:53:06Z
---

# research/g0_cycles/full_u_weighted_selection/local_contexts

***

The [full ordinary-source sketch](_index.md) still needs a strict selected
cut or an admitted legal half target. Rational full-U controls test
candidate suppliers but omit ordinary S. The block identities in
[constructions](constructions.md) explain forced smooth divisors; their
existence does not itself put a selected difference below its integer size.

## Local contexts and their precise remaining gap

[[theory/g0_cycles/L11055_bounded_spread_block_exclusion/_index|L11055 excludes every order of a fixed two-block alphabet with boundary spread at most five]],
under explicit author minimum premises, including all its mechanical
balanced orders at unbounded lengths.
[[theory/g0_cycles/L11056_local_context_minimum/_index|L11056 removes that spread assumption for a finite period range]].
It proves elementary physical minimum bounds $u>2^{142}$ for $5\le J<513$
and $u>2^{375}$ for $J\ge513$. With the retained finite minimum premise,
every primitive ordinary source in the alphabet has odd period $n>2^{170}$.
The latter conclusion is conditional; it is not the complete alphabet theorem.
[[theory/g0_cycles/L11061_block_context_threshold/_index|The exact occupancy/Farey argument gives a finite half-period threshold above two to the power 364 without a minimum upper premise]].
For the different least-source quantifier,
[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_index|an explicit admitted half target covers every order and arbitrary fixed-loop counts]].

The local mechanism retains the common congruence
$G=2^{17}3^{31}\mid S_i-S_j$ at all block boundaries. A common context
with forward exponent total F and backward odd-step count B gives
$G2^F3^B\mid S_i-S_j$. Shift $Z=S+Q/(P-R)$, using the literal maps
$A=(pS+q)/r$ and $B=(PS+Q)/R$. Forward growth is at most $P/R$ per
block and backward growth at most $r/p$. At the block containing a
physical minimum, $Z<2^8u$. Thus a short interval controls real size even
when most of the source has a large excursion.

The direct attempt to enlarge this uniform interval has a finite ceiling.
A context with k binary symbols uses $2^k+1$ selected positions in the
generic pigeonhole. If v lie before the centre and w after it,
$v+w=2^k$, and the bound pays

$$
\Gamma=\max((r/p)^v,(P/R)^w).
$$

The exact comparisons $(r/p)^5>2$ and $(P/R)^3>2$ imply
$\Gamma>2^{2^k/8}$. The transport divisor $G2^F3^B$ of this prescribed
form is below $G2^{45k}$: a symbol contributes at most $2^{44}$ in the
forward direction and at most $3^{28}<2^{45}$ in the backward direction.
Therefore its divisor-to-worst-growth ratio is bounded above by

$$
G2^{45k-2^k/8}\le G2^{341}<2^{408}.
$$

The exponent is maximized at $k=9$, since its forward difference is
$45-2^{k-3}$. These constants are checked in L11056's finite evidence.
This is a limitation of this stated estimate. Additional smooth valuations,
actual word weights, noncontiguous selections and other mixed forms are
outside it. It does not refute a universal word-weighted supplier.

The missing input is local occupancy at the source's own scale: enough
small boundaries in a sufficiently long common-context class, or another
strict selected form. The uniform bound above cannot contradict a
polynomial ordinary minimum upper bound at every unbounded period.
The [occupancy argument](occupancy.md) supplies a necessary harmonic-packing
bound, but not the ordinary arithmetic input that would exclude the
remaining small-occupancy orders. A bounded number of unweighted valleys
does not follow from small weighted occupancy on the rational full-U
domain. An arbitrary-source decomposition into this alphabet is also
not supplied.

## Large excursions still have all-root repairs

The exact orders in
[[theory/g0_cycles/L11056_local_context_minimum/evidence/_index|L11056's finite evidence]]
include two full-U sources with $J=1003$ and $J=3001$. They use permutations
of ABB in one region, permutations of AAB in the other, and at most two
final A symbols, with counts in the corresponding positive mechanical
cell. The first region has increasing slope product and the second
decreasing slope product. The saved words make the tests independent of
random-generation details.

The $J=3001$ source has boundary spread above $2^{31}$, but a selected
local context gives an all-root paired bound below $2.34\cdot10^{-131}$.
The $J=1003$ source has spread above $2^{10}$ and bound below
$3.22\cdot10^{-131}$. A shuffled $J=503$ order also fails the factor-five
spread hypothesis but has a context certificate below $8.35\cdot10^{-118}$.
All are primitive positive rational full-U sources; none has ordinary S.
They disprove a spread inference from those relaxed hypotheses, while
their strict repairs leave the stronger selection route live.

The shuffled order has 503 distinct factors of length 500, whereas a
mechanical order has at most 501. An adjacent unlike-block swap also
changes its S numerator by a nonzero residue modulo D. Both statements are
recomputed by the driver. Thus full-U preservation supplies neither that
factor-complexity bound nor the ordinary S preservation needed to sort a
source into a balanced order.

These bounds cover every surviving minimum root, not only the actual
rational minimum. Let $m_*$ be that minimum and let B satisfy
$(3B+1)^{2t}<2^{2a}B^{2t}$. For every physical phase, positivity of its
forward affine representation gives

$$
U_r\lambda_{ri}+\beta_{ri}
\le\max(1,B/x_r)x_i\le\max(1,B/m_*)x_i.
$$

The physical absolute mass of $(S_i-S_j)/d$ is at most
$(S_i+S_j)/d$, because each S is a positive dyadic combination of the
same physical phases. The prefix bound gives
$m_*\ge(S_{\min}-15)/64$. Thus

$$
K=\max(1,64B/(S_{\min}-15)),\qquad
K\frac{S_i+S_j}{d}<1
$$

is a sufficient strict paired bound at every root, including relaxed
roots that do not contain their closed-source phase. The evidence checks
B by exact integer powers and the displayed masses by exact rationals.

## A positive near-cell control

The half cell $(665,1054)$ has $2^{1054}<3^{665}$ and cannot define the
positive near-source test. An actual positive cell is $(15601,24727)$.
The [near-cell evidence](evidence/context_controls/_index.md) retains the
full physical word and constructs it from the integer-U path

$$
(3,7),(5,7),(6,-5),(6,-39),(5,-45),(5,-83),(3,-35),(-3,-7)
$$

with clocks $(1,1,1,2,1,3,4)$. Concatenate 1521 alternately reflected
copies and distribute 4954 fixed clock-one loops by the mechanical count
$\lfloor(k+1)4954/1521\rfloor-\lfloor k4954/1521\rfloor$.
The resulting word has 31202 physical letters, changing absolute height
at most six, integer U with $|U|\le83$, and physical minimum strictly
between 69321087 and 69321088. Ordinary S is absent.

At boundaries 0 and 10, twenty-four forward S letters agree with total
clock 36, and ten backward letters agree. Therefore the purely contextual
divisor is $2^{36}3^{10}$. The exact scalar product certificate is
$B=285817588$. The same all-root mass argument gives

$$
\frac{B}{m_*}\frac{S_0+S_{10}}{2^{36}3^{10}}<\frac1{250000}.
$$

The complete smooth divisor is $2^{40}3^{15}$ and strengthens the
majorant to below $10^{-9}$. In physical coordinates the numerator is
$x_0+8x_{15601}-8x_{10}-x_{15611}$. The contextual certificate does not
rely on extra valuations of this numerator. The minimum is still below
the square of the physical period, so this test does not establish a
statistical independence law or settle a regime where minimum greatly
exceeds the number of candidate pairs.

## Why fixed runs and local valuations do not supply the missing link

In the two-block alphabet let
$\theta=\log(r/p)/\log(3/2)$ and use the mechanical order with
$m=\lfloor\theta J\rfloor$. Exact comparisons give
$1/3<\theta<1/2$. For all sufficiently large J its A runs have length
at most two and its B runs length one. The fixed-run commutator cut thus
has forced divisor at most $Gr$. On the other hand, every boundary S
exceeds J: the closed affine sum has J positive terms, each suffix slope
is above $4/9$, and $(4/9)(q/r)>1$.

Consequently both $|A(S)-S|$ and $|B(S)-S|$ eventually exceed $Gr$.
There are primitive inputs at arbitrarily large odd prime J, since
$0<m<J$ then gives coprime counts. The short fixed-run estimate therefore
fails at unbounded rational-source scale. Additional smooth valuations
are not ruled out, and longer contexts repair the entire mechanical
family conditionally through L11055. This is a failure of the fixed-run
sufficient estimate, not of ordinary-source selection.

The valuation identities

$$
v_2(S_i+U_i)=1+\ell_i,\qquad
v_2(S_i-U_i)=1+r_i
$$

also add no ordinary-admission premise. Every rational closed physical word
has odd numerator and odd denominator at each phase. Since
$S_i+U_i=2^{\ell_i+1}x_i$ and
$S_i-U_i=2^{r_i+1}x_{i+t}$, both identities already hold without ordinary
S. They can support a separate size argument, but cannot replace it.

Primitive full U has no zero U value. A positive-to-negative crossing in
its antiperiodic path forces $2^{H_i}>3U_i+1\ge4$, so $H_i\ge3$.
Thus a bounded-height attack starts at height three, where
[[theory/g0_cycles/L2904_bounded_height_rational_cycles/_index|the retained rational full-U construction has unbounded minimum]].
Bounded height alone is not an ordinary-source contradiction.

The [compressed large-minimum controls](discriminating_controls.md)
reach the regime $sH_{J-1}>G$ with small O, including an example passing
all real run-size bounds. Their actual long contexts still yield strict
all-root cuts. The [circuit account](circuits.md) shows why fixed local
ordinary windows, even on the physical S lattice, do not replace the full
cyclic conductor.

All these observations use their stated domains. The native sign and
multiplier controls keep their own recurrences, and no rational competing
cycle is admitted by primitive-period leastness. The complete signed
half-target supplier remains open at the full D residue and periodic seam.
