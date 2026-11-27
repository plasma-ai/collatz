---
name: research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/chart_components/reset
desc: "An exact nine-block J reset closes a literal unit excursion; arbitrary-source reset coverage remains open."
created: 2026-10-29T13:37:52Z
updated: 2026-10-29T14:33:13Z
---

# research/g0_cycles/shared_integer_values/adaptive_grouped_returns/arithmetic_closure/cyclic_transport/chart_components/reset

The target is L526. Fix the one hypothetical positive integer source of
globally least nontrivial odd period used in [the complete source sketch](../_index.md). The construction
below consumes its original least period, full unit forcing and exact
closure. It does not replace the source by a newly chosen rational fixed
point. All results here are author-recorded, without independent review.

## Exact return from the repaired chart

For a padding a put

    P_a(X)=(3^(a+4)X+3^(a+4)+2^(a+1))/2^(a+8).

Use G=(3230X+419)/2187, A=(6460X-377)/2187,
B=(6460X+109)/2187 and J=(3230X+11354)/19683=(G+5)/9.
For a binary word b, in temporal order, let T_b be the composition of
T_0(x)=x/2 and T_1(x)=(3x+1)/2. Its constant numerator is computed by
C_0=0 and C_(t+1)=3^(b_t)C_t+b_t*2^t.

Let

    R=(0,1,1,1,1,0,0,0,2).

It has canonical counts K=42, E=78 and numerator
C_R=322392881197836064557275. The binary word

    b=000000111111100110111011011001100101110101111011011101000110110100110001101001

has length 78, 44 ones and C_b=533480403599014038977600. Exact coefficient
comparison proves the identity

    G P_R = T_b J.

For its constant coefficient the integer equality is

    3230 C_R + 419*2^78 - 11354*3^42 = 2187 C_b.

The slope identity is (3230/2187)*3^42/2^78
=(3230/19683)*3^44/2^78. Thus the reset restores exactly the two odd
steps lost on entering J. The six initial zero bits are part of the word;
discarding them would destroy the identity.

## A closed excursion and its admission

The additional exact identities, with temporal binary words, are

| input chart | padding | output chart | binary word |
| --- | --- | --- | --- |
| G | 0 | A | 1101100 |
| A | 4 | J | 1010100110001 |
| G | 2 | G | 1111100001 |
| G | 3 | G | 11110011010 |

The A-to-J row is the L11802 defect repair. Define

    W=(0,4,0,1,1,1,1,0,0,0,2).

Concatenating the first two binary rows with b gives f, with 54 ones and
length 98, and proves G P_W=T_f G. Each of the two added return steps
has now been paid by a literal return at the same source value.

Consequently every cyclic concatenation of W, the one-letter block 2,
and the one-letter block 3 has a closed G-chart construction. Let its
padding length N be odd, its canonical counts be K,E, and its physical
source have least odd period 2K. The concatenated target has K ones and
E shortcut steps. Its slope and clock are exactly the source's canonical
slope and clock, not the physical two-lap clock.

If the source is an ordinary integer cycle, its starting chart value
y=G(X) belongs to Z[1/3]. Closure of the literal affine target gives
y=C_f/(2^E-3^K). The second denominator is prime to six, so the
intersection makes y an ordinary integer. The prescribed binary word is
its actual trajectory: once a wrong parity introduces a dyadic denominator,
every further binary branch increases that denominator, preventing a return
to the initial 2-adically integral value. Positive input and positive unit
branches give positivity throughout.

The actual integer source has X=50 modulo 81 and X odd, hence X>=131,
by [[theory/g0_cycles/L11799_forcing_43_return_dictionary/_index|the ordinary-anchor residue]].
Thus G(X)>2. The target is nontrivial, and its least odd period
is at most K<2K. This contradicts the original least-period choice.
No assumption about the target's fixed point at an unrelated source is used.
This proves exclusion of this concatenation language, not of every
missing-43 source.

The complete calibration

    W, 3^162, 2^6

has N=179, K=1224, E=1940, distinct physical values and physical minimum
floor 4129. Its source satisfies v43(D)=v43(C)=1 and
v43((C+D)/258)=0, so it lies in the missing-43 source class. It is rational:
the reduced source denominator q has 1927 bits. The literal target closes
at G(X) and has denominator q/85. Only divisibility of the target denominator
by q is required; equality would be false. Its counts are (1224,1940),
while the physical source has (2448,3880). The input is fully specified by
W and the two repetition counts; the recurrence above reconstructs both
closed words and all values. This calibration is distinct from the
square-free 179-return source with minimum floor 7324.

## What coalescence does and does not mean

On a source segment that already has a literal G-to-G path, a J-to-G
reset is a synchronized coalescence after the appropriate chart clock.
An arbitrary G(P_prefix(X)) need not be the actual trajectory started
from G(X). Hence bare trajectory coalescence neither supplies a reset
nor characterizes every reset.

An exact counterexample to the unrestricted characterization is

    S=(0,1,2,2,1,0,0,1,4), K=47, E=83.

Coefficient decoding gives literal identities T_u G=J P_S and
T_v J=G P_S with counts (45,83) and (49,83). At its positive closed
source X=27077111706531232015837153/9644817742558075894361621,
the two distinct values G(X) and J(X) are interchanged after 83 steps.
They are periodic under the same literal map, so they never coalesce at
equal times. Nevertheless the J-to-G reset exists. This source is below
the minimum-five domain and is not missing-43; it refutes the unrestricted
algebraic characterization, not the integer-conditioned supplier.

Simple contraction is also insufficient for a reset. For constant padding
0, X=83/175, J(X)=1856/2835 enters an eight-step cycle at step 26 and
never meets G(X), A(X), or B(X). Constant padding 1 has a distinct
18-step eventual cycle; constant padding 2 meets G(X) only at times
28 modulo 10, incompatible with its synchronized reset clock. These
positive rational sources also lie below the minimum-five domain.

## Remaining link

A compatible return from J exists and joins the G/A/B component through
a literal 04 excursion. What is still missing is a supplier of a closed
accepted chart walk for every actual integer missing-43 source, with
nontriviality and a strict period reduction. The exact resets above are
not present in every word. On the retained 61, square-free 179, grouped 61
and late-defect sources, no reset appears within one canonical circuit
after the specified defects. Some ordinary target trajectories coalesce
with each other within that time without meeting the required chart.

The concrete continuation is a source-conditioned chart system with more
than one state per preceding label, using the admitted J-to-normal return
as an edge. This lies outside L11800's one-chart-per-previous-label
obstruction. The displayed reset is its positive first test; uniform
coverage and all other branch gaps in [the complete source sketch](../_index.md) remain open. A larger
finite count alone cannot establish that coverage.

The different five-state component in [the five-state component](component.md) contains
this whole W,2,3 language: at its U chart the word W factors as
(04)(0 1^4 0)(002). It also repairs the complete late-defect source,
which fails G/J return. Thus a failure of this coefficient core on a source
does not prohibit another admitted core on the same source. The coprime61
and square-free179 sources remain outside both displayed constructions.

## Executable evidence and standing

The [local exact replay](evidence/main.py) checks the displayed identities,
complete calibration inputs and bounded failures. The companion
[scope analysis](limits.md) states the catalog quantifiers and the failed
repairs. The argument is author-recorded; no independent review or
whole-source coverage is asserted. The supplying step stays open.
