---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/chart_components/component
desc: "A five-state localized unit component covers padding 0,2,3,4 and two families with runs of 1; unrestricted source coverage is open."
created: 2026-10-29T14:33:13Z
updated: 2026-10-29T14:33:13Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/chart_components/component

The target is L526, with the same hypothetical globally least odd-period
nontrivial positive integer source as in [the complete source sketch](../_index.md). All statements here
are author-recorded, without independent review. The construction extends
the admitted languages; it is not a uniform supplier for the whole source
class or a proof of L526.

## The actual source and the five charts

Write

    P_a(X)=(3^(a+4)X+3^(a+4)+2^(a+1))/2^(a+8).

An odd-length padding cycle of N blocks has K=4N+sum a_i and
E=8N+sum a_i. Its actual physical source has least odd period 2K,
with full forcing one and positive distinct odd values at least five.
Its canonical anchors are ordinary odd integers X=50 modulo81, hence
X>=131, by
[[theory/g0_cycles/L11799_forcing_43_return_dictionary/_index|the ordinary-anchor residue]].
These are source hypotheses, not properties inferred from a
rational word or from a separately integral matching.

Use the charts

    U(X)=(301X-146)/81,
    V(X)=(301X-92)/27,
    W(X)=(301X-119)/27,
    Z(X)=(301X-155)/9,
    Q(X)=(301X-200)/27.

For binary words in temporal order, T_0(x)=x/2 and
T_1(x)=(3x+1)/2. The table means H_out P_a=T_bits H_in.
Every leading zero is part of the target word.

| input | padding a | output | target binary word |
| --- | --- | --- | --- |
| U | 0 | V | 11100011 |
| U | 2 | U | 1011100011 |
| U | 3 | U | 10101011011 |
| U | 4 | U | 101001111011 |
| V | 0 | W | 11101000 |
| V | 1 | Z | 101011011 |
| V | 2 | U | 1001100011 |
| V | 3 | U | 10001011011 |
| V | 4 | U | 100001111011 |
| W | 0 | V | 01100011 |
| W | 2 | U | 0011100011 |
| W | 3 | U | 00101011011 |
| W | 4 | U | 001001111011 |
| Z | 1 | Q | 001110010 |
| Z | 2 | U | 0000101011 |
| Q | 0 | U | 11000100 |
| Q | 1 | Q | 100110110 |

This table is a finite exact proof. To check a row, compute
C_0=0, C_(t+1)=3^(b_t) C_t+b_t 2^t for its target bits.
If the input and output coefficients are (lambda,mu) and
(lambda',mu'), and l is the target number of ones, compare

    lambda' 3^(a+4) = 3^l lambda,
    lambda' (3^(a+4)+2^(a+1)) + 2^(a+8) mu'
        = 3^l mu + C_bits.

All 17 rows satisfy both integer-cleared equalities. For example, the
U-to-U rows at a=2,3,4 have target numerators

    301 C_a -146(2^(a+8)-3^(a+4)) = 81 C_bits.

Put d_U=0, d_V=d_W=d_Q=1, d_Z=2. Each row has exactly a+8
binary steps and a+4+d_out-d_in ones. Thus every closed chart walk
on an actual cyclic padding word has totals E,K.

## Admission and strict descent

For X=50+81n, the five chart values are respectively

    184+301n, 554+903n, 553+903n, 1655+2709n, 550+903n.

An ordinary source has n>=1. All chart values are positive integers,
with respective lower bounds 485,1457,1456,4364,1453. The identity
table concatenates to a target returning to the same actual chart value.
It does not close a newly chosen fixed point unrelated to the source.

The binary branches are literal. If a branch first disagreed with the
parity of its integer input, it would introduce a negative 2-adic
valuation. Every subsequent branch makes that valuation more negative,
so the path could not finish at its integral chart endpoint. Positivity
also holds at all intermediate points because both unit branches preserve
positive real numbers.

Equivalently, chart coefficients put the initial value in Z[1/3], and
literal affine closure puts it in (2^E-3^K)^(-1)Z. The determinant is
prime to six, so the intersection admits an integer target. This second
argument applies without simplifying the source's incoming residue.

The target has a value greater than two and is nontrivial. Its least odd
period is at most K<2K, contradicting the original globally least-period
source. Therefore every source whose padding is a closed walk in this
five-state graph is excluded under the stated ordinary source hypotheses.

## Covered languages and complete calibrations

Every cyclic word over {0,2,3,4} containing a nonzero label is covered.
Start at U immediately after a nonzero label. A zero run enters V and
alternates V,W, while the following 2,3 or4 returns to U. The all-zero
word has canonical fixed point 83/175 and cannot be the ordinary source.

More explicitly, arbitrary cyclic concatenations of the following
blocks return at U:

- 0^r a for r>=0 and a in {2,3,4};
- 0^(2s+1) 1 2 for s>=0;
- 0^(2s+1) 1^r 0 for s>=0 and r>=2.

The last two families use V-to-Z-to-U and V-to-Z-to-Q-to-U,
respectively. Q's literal 1-loop proves the entire unbounded run family;
this is not extrapolation from finitely many repetition lengths.

The complete source (3^51,2^8,0,4) has N=61,K=417,E=661,
physical minimum floor232, and distinct physical odd values. With
D=2^661-3^417 and its canonical numerator C, it satisfies
v43(D)=v43(C)=1 and v43((C+D)/258)=0. Its reduced denominator q
has652 bits. It is a rational calibration, not an integer countercycle.
The U target concatenates its 3-loop51 times, its 2-loop8 times,
and its 0-to-V and V-to-4 rows. It has661 distinct binary orbit values,
417 odd steps, minimum floor242 and reduced denominator exactly q.
This repairs the failed G/J one-circuit construction on the same source.

The reset word from [the exact reset](reset.md) factors here as

    (0,4) (0,1,1,1,1,0) (0,0,2).

Here the reset word called W in that argument is distinct from the chart W.

Hence its cyclic concatenation language with2 and3 is contained in this
component. The independent J-to-G identity remains valid, but this
component supplies a simpler common return for that source language.

The alphabet exclusion is a strict descent on one integer source. For a
rational source n/q it instead gives a rational target whose denominator
divides q. Clearing q changes the forcing. The native3x-1 controls
through5 and17, 5x+1 controls through13 and17, offset-five controls
through19,23,187, and offset-59 controls through133,217 are not excluded.
The different multiplier changes the identities; the listed native
3x+c controls have odd periods2,7,3,17,6, outside a least physical
R_B period2K with K>=4. No signed or changed-forcing target is admitted
as a unit integer cycle by normalization.

## Exact limits of repeating a fixed component

Suppose a fixed chart returns after s complete canonical source laps.
Affine slope equality forces its target totals to be sK,sE. If its
primitive target has j odd steps and t binary steps, then j/t=K/E.
Writing g=gcd(K,E), the primitive pair is

    (j,t)=d(K/g,E/g), d a positive integer.

A strict descent j<2K therefore requires 1<=d<2g. These are all
possible strict primitive clocks, regardless of how many source laps
are used. With g=1, a repeated-lap repair must already close at E.

On the retained coprime61 source, none of G,A,B,J,U,V,W,Z,Q at any
canonical phase returns at that sole strict clock661. On the square-free
179 source, g=4 and none returns at any of the seven strict clocks
485,970,1455,1940,2425,2910,3395 with the corresponding odd counts
306,612,918,1224,1530,1836,2142. Here G,A,B,J have the meanings in
[the exact reset](reset.md). This excludes every repeated-lap strict return that
passes through one of those named charts on those rational calibrations.
It does not exclude another chart, eventual recurrence after a transient,
a changed source-clock construction, or an integer-conditioned supplier.

These calibration inputs are the `coprime_contents_61` word in
wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/matched_paths/evidence/assets/words.json
and `anchor_counterexample` in
wiki/research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/evidence/assets/fixtures.json.
The latter is the square-free179 source of minimum floor7324, not the
different179-return inputs with other minima.

## What the next supplier must add

Literal transport is deterministic once its input chart and source
prefix are fixed. Adding unnamed intermediate states cannot change that
trajectory. A new source-wide supplier therefore needs another chart
component or another closure operation on the unresolved inputs.

Two finite tests delimit simple choices. Every positive localized chart
with two literal single-label self-loops among0..6 and H(131)>2 was
enumerated:26,616 distinct charts. None closes in one circuit at any
phase of the coprime61 or square-free179 source. The late-defect source
has86 such chart returns at its tested U cut. A separate complete catalog
from literal loops3 and23 contains1,557,296 localized nonconstant
charts. It has no return at the specified first3 cut of either unresolved
source, and79 on late-defect. These are exact finite seed tests, not a
no-chart theorem; neither catalog contains every source-dependent chart.

Nor can arbitrary transported charts be kept in a small positive
coefficient box. From G, the prefix (0,4,1,1,0,0,0,0,0,2) transports
to (3230X-1066)/27. It has negative offset and slope81 times G's.
The complete continuation by3^162,2^7 has N179,K1224,E1940,
physical minimum floor4127, distinct physical odd values and
v43(D)=v43(C)=1,v43((C+D)/258)=0. This is a complete positive
missing-43 rational counterexample to that proposed coefficient invariant.

The remaining supplier is a source-conditioned selection of compatible
grouped charts without requiring any prescribed pair of short self-loops,
or an arithmetic certificate with its exact source margin. The five-state
component is a positive test of changing the coefficient core. It removes
a whole subalphabet and the explicit late-defect failure, but does not
supply arbitrary switching, remove the original denominator obligation,
or settle any of the other branch gaps in [the complete source sketch](../_index.md).

## Executable evidence and standing

The [local exact replay](evidence/main.py) checks the displayed identities,
complete calibration inputs and bounded failures. The companion
[scope analysis](limits.md) states the catalog quantifiers and the failed
repairs. The argument is author-recorded; no independent review or
whole-source coverage is asserted. The supplying step stays open.
