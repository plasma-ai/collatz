---
name: research/g0_cycles/nonaffine_words/source_selection/successors
desc: "A five-unit-term increment consumer keeps arbitrary clocks, but its source-forced strictness remains open."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T13:00:13Z
---

# research/g0_cycles/nonaffine_words/source_selection/successors

***

For any positive clock word with D>0, its rotated numerators obey

    3C_i+D=2^a_i C_(i+1),  C_i odd.

Set B_i=C_(i+1)-C_i. Then every B_i is even,

    sum B_i=0,  2^a_i B_i=(3-2^a_i)C_i+D.

For any i,j,k and sigma in {-1,1},

    N=B_i+B_j+sigma C_k
     =C_(i+1)+C_(j+1)-C_i-C_j+sigma C_k

has coefficient norm at most five and odd coefficient sum. Thus N is
numerically odd and nonzero, including repeated phases. The
[[theory/g0_cycles/L11683_odd_phase_admission_ideal/_index|full-D consumer]] applies: ordinary admission implies D|N. Consequently

    3^p | N and |N|<3^p D

would contradict it. No clock is replaced by a fixed value, and no
coefficient 2^a_i is silently bounded. The actual-clock information lies
in B_i and its displayed recurrence. This does not bound the real size
of N: every selected phase height still has to be paid in the strictness
argument.

## Source-derived clock-one pool and its limit

If an ordinary source has m=min x_i>=330750, its exact product gives
2^(A/K)<=3+1/m<2^(8/5). The last inequality follows by raising to
the fifth power at 330750. If n_1 counts its clock-one phases, then
A>=2K-n_1, so n_1>2K/5. This supplies actual eligible phases, not a
strict certificate.

For a_i=a_j=1,

    2N=C_i+C_j+2D+2 sigma C_k.

At a clock-one phase C_i=D+2 modulo 4, so v2(2N)=1 exactly. The
[[theory/g0_cycles/L11690_clock_one_successor_supplier/_index|restricted native supplier]] nevertheless fails on its literal counterexample, with 6475 boundary
tuples and none strict. Allowing all clocks passes that particular counterexample.

The complete all-clock tests give 10 strict tuples on the retained
small-weight word, 10 on the restricted counterexample, and 4 on the
further edited word `increment_edited.json`. They are native tests,
not ordinary cycles. The second word has the witness

    C_2300+C_3105-C_2299-C_3104-C_2181,

with v3=17 and core/D approximately 0.2301652963. Its two increment
clocks are one and two. A bounded sequence of further adjacent edits
retains strict certificates and also retains successful height-matched
five-term cells. These facts do not prove coverage.

## Native sum obstruction and signed repair

The [[theory/g0_cycles/L13128_native_all_clock_sum_supplier/_index|all-clock native supplier]] is false: a primitive word of counts (15601,24727), g=1 and normalized
minimum floor 376867 has only the 6590 exact boundary tuples N=D.
Its complete search retains every phase and actual clock. It also has
40 pair certificates, so it does not block the combined strategy.

The signed numerator B_i-B_j+sigma C_k is still odd, nonzero and of
coefficient norm at most five. It gives five strict tuples on that sum
obstruction and fifteen on the pair-free small-weight input. Some are
inherited from exact pair transport; the
[[research/g0_cycles/nonaffine_words/source_selection/continuation/_index|continuation argument]] records this overlap rather than counting dependent hits as independent
information. Signed native coverage and ordinary-only coverage remain open.

## Exact remaining theorem

The missing input is a selection of actual i,j,k,sigma,p from the least
ordinary source satisfying both displayed divisibility and strict size.
The zero-sum increments and their inhomogeneous rows are known; no
inequality forcing the simultaneous real and ternary event is proved.
The positive density of clock-one phases is insufficient on the broader
native domain. The [[research/g0_cycles/nonaffine_words/source_selection/forcing|forcing countermodel]] shows why replacing the pointwise rows by a mean loses essential data.

The 3x-1 controls through 5 and 17 and the 5x+1 controls through 13
and 17 have no strict increment certificate when their original divisor
and own multiplier prime are retained. For the clock-one identity at
general multiplier m, the literal form is

    C_(i+1)+C_(j+1)-(m-1)(C_i+C_j)/2+sigma C_k.

Its coefficient norm is m+2, so the multiplier-five cost is seven. The
native G=5 example retains the factor five in every checked numerator;
its literal forcing is 3517739852003, not one. The
[[research/g0_cycles/nonaffine_words/source_selection/evidence/_index|exact replay]] checks all these controls without using a density argument.
