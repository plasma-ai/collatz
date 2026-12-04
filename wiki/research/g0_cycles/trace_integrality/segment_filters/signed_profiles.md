---
name: research/g0_cycles/trace_integrality/segment_filters/signed_profiles
desc: "Signed source-relative prefix moves repair the period-30 zero-union failure; ordinary existence remains open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/g0_cycles/trace_integrality/segment_filters/signed_profiles

***

[[theory/g0_cycles/L2672_signed_prefix_filter_repair/_index|L2672 constructs a full-D-safe signed descent]]
for the source with tails (2,3,4,5,6), primitive rank
(30,474609512712287), determinant 920008774747975 and forcing
36800350989919. All 1024 subsets of its ten legal boundary swaps are
covered. Ten satisfy the full filter certificate, seven strictly lower
rank, one is unchanged and two increase maximum. Every strict target lies
outside every union of translates of the virtual zero set, including
rotations. This repairs the fixed failure left by the
[[theory/g0_cycles/L2670_positive_filter_coverage/_index|complete positive-cone exclusion]].
It does not establish ordinary-source coverage.

The proof derives the exact conditions R(8)=0 modulo 25 and R'(3)=0
modulo 5 before target admission, including the full fifth-square and the
prime dividing period 30. The two-change target has
R_v-R_e=512Y^8(2^25-Y^15), thirty nonzero filter coefficients, thirteen
negative, and original rank (30,464943055472735). The best of the seven
specified targets has maximum 353412285984959. The two enlargements have
maxima 475792142862431 and 501941189317727; full signed admission alone
does not imply rank decrease.

## Scalar admission without the full filter

The balanced-neighborhood test uses the balanced word at (30,50),
together with all single transpositions of its unequal letters: 201 distinct
words. Ten are integral at this b and all ten strictly decrease original
rank. None passes the full-D virtual-filter certificate. For every one,
the unique filter has a coefficient denominator sharing 5 with D, and its
evaluation at -2 divided by 5 also has denominator sharing 5 with D.

**Standing: false as a sufficient repair.** Actual scalar admission modulo
E=25 and lower maximum do not imply the full-D polynomial certificate.
This is not a failure of signed transport: exact actual-cofactor cancellation
could still admit such an image. L2672 retains the missing polynomial condition in its source-relative
construction.


## Controls of source-relative prefix moves

The source-relative prefix operation is tested separately on actual
integer controls. At fixed K,A, choose h_0=0 and small integral heights,
decode v_i=e_i+h_(i+1)-h_i, require all v_i positive, and then check the
complete polynomial quotient, actual admission and original rank.
This is a first test of the operation, not an exhaustive source theorem.

- For 3x-1 through 5, radius two gives the two literal words, both source
  rotations and no strict nonfixed descent.
- For 3x-1 through 17, radius one gives 22 literal words, only one admitted,
  and no strict descent. The known period-two lower target is outside this
  fixed-count family, so the absence is not a universal no-descent result.
- The negative ordinary cycles through -5 and -17 give the exact mirrors,
  comparing absolute maxima for this diagnostic. No positive ordinary
  conclusion is claimed from them.
- For 5x+1 through 13, radius two gives six literal words, three admitted.
  It recovers (1,3,3), states (17,43,27), and its rotation (3,1,3), both
  with coefficient denominators prime to the entire D=3. Thus the genuine
  83-to-43 descent is retained.
- For 5x+1 through 17, the twelve literal radius-two words give five
  admissions, no strict same-period descent. Its genuine period-two
  target remains outside the fixed-count family.

These include the required coprime controls. The K=30 changed-forcing
certificate is not used to evade them by restricting the win to even-even
counts. The K=34 signed repair and complete positive-cone
failures remain intact.


## Exact open link

The construction starts with the actual ordered source, attaches its full
polynomial charges to legal prefix moves, cancels those charges jointly,
and checks rank independently. Its finite success does not force a strict
member for every ordinary source. A general proof must obtain the member
from the one integer source, including arbitrary count gcd, all prime
powers and any singular source support. Separate mode solutions, a scalar
congruence or a large family of legal words does not provide that existence.
The changed-forcing source here is not integral at b=1.

The [[research/g0_cycles/trace_integrality/segment_filters/_index|complete descent sketch]]
retains the other source shapes and cross-density alternatives. The
[[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|executable evidence]]
reconstructs all coefficients, all source and target rows, the complete
finite domain, and original primitive ranks. These are author checks.
