---
name: theory/models_computation/minimum_heads/L12180_k27_continuation_reader/_proof
desc: "Complete K27 table, native lookahead and all-run reduction."
tags: []
sources: []
created: 2026-10-29T21:14:16Z
updated: 2026-10-29T21:14:16Z
---

# theory/models_computation/minimum_heads/L12180_k27_continuation_reader/_proof

***

For a prescribed word V write T_V(x)=(3^O(V)x+C(V))/2^N(V).
All clocks and completions use the shortcut map. The source's entire
stated macro itinerary is one ordinary integer history.

Every such source is a Z9 source. Its block clock is lambda^k with
lambda=9/8, its values exceed lambda^k times its initial value, and
its normalized additive increments are c_k/(8*lambda^(k+1)), with
c_k in{5,7}. Thus it diverges and has finite positive completion.

For K27 put p=27/1024 and assign offsets h/1024 before a macro by

    macro        AB       A^2 B      A^a B, a>=3       ABB
    h          -7369      -6649          -7033          -8009.

Allowed adjacency is: ABB -> AB; AB -> any of the four macro types;
A^a B, a>=2 -> A^b B, b>=2, or ABB. The first macro has a>=2.
The input bits of every macro begin 1101. Ten source bits determine
admission of its assigned offset. Ten lookahead bits after a macro
determine every output parity on that macro: supply the next macro,
then 1101. In the shortest case the next AB supplies six bits and
1101 supplies the other four.


The fundamental transition table is complete:

| Input macro | Next macro | Complete head |
| --- | --- | --- |
| AB | AB | 110011 |
| AB | AAB | 011011 |
| AB | AAAB | 011101 |
| AB | ABB | 110110 |
| AAB | AAB | 111001011 |
| AAB | AAAB | 111001101 |
| AAB | ABB | 111110010 |
| AAAB | AAB | 011111001011 |
| AAAB | AAAB | 011111001101 |
| AAAB | ABB | 011111110010 |
| ABB | AB | 110010111 |

Each row is admitted on the source cylinder consisting of the input macro,
the next macro and1101. For every actual continuation that final1101 is
present, because every macro begins with those four bits. The unbounded
loop reduction below covers all longer A runs.

The linked research evidence recomputes the complete emitted word on all 66
allowed ordered pairs with a,b<=8 and the 15 forbidden pairs. For each
allowed pair it checks the odd count and both coefficients of

    T_H((27x+h)/1024)=(27T_u(x)+h')/1024,
    h'=(3^O h+1024 C_H-27C_u)/2^N.

It also replays each row on three positive lifts. The finite all-parameter
reduction is as follows. For the state h=-7033, copying one input A
as output B is an exact loop, because

    (27/1024)*5+(8-9)*(-7033/1024)=7.

For a>=4 the source still has at least three A's before its B after
this transition; both endpoints are admitted. Remove such loops until
a=3. Thus only current macro types AB, AAB, AAAB, ABB need a finite
table. For the next macro, the first ten lookahead bits likewise reduce
every a>=3 to AAAB; the next macro's following 1101 is common to every
permitted continuation. These reductions cover all run lengths, not
just the tested a<=8 and random a<=25.

On the stated source, each macro boundary increases, so every anchor is
at least the initial x>=1019. Every displayed image is therefore a positive integer.
The exact endpoint equation forces the whole emitted parity word.
Concatenation produces one actual positive shadow. Its macro-boundary
clocks equal the source clocks, and its values are p*x plus one of four
bounded offsets. They grow without bound. A positive deterministic orbit
with unbounded values cannot repeatedly visit a finite set, since that
would force a cycle; it therefore diverges. The normalized completion
is nondecreasing and converges along the cofinal macro boundaries to
p*L(x), so its full completion has that value even with unbounded
macro lengths.

At original block j the full price is p*(9/8)^j. Exact arithmetic gives
p*(9/8)^30<1<p*(9/8)^31. This proves the stated exclusion on K27
entered with its actual guards at j<=30. The finite prefix

    (A^3 B)(A^3 B)(A^2 B)(ABB)(AB)

is a permitted entrance. Two hundred literal walks beginning there,
with A-runs up to 25, replay 6,000 macro transitions. This is a conditional family, not an all-word exclusion.
Every K27 tail avoids BBB, so its support is null for the Bernoulli
word law. The distinction between positive entropy and positive measure
is essential when comparing it with the proposed residual barrier.

## Native controls and verification record

For 3x-1 all offsets change sign under negation; a finite-positive-L
minimum argument does not exclude its zero-completion cycles. For 5x+1
the source block slope and carry are25/8 and7/8, and the displayed
A-to-B loop is not this affine identity. The evidence replays the
three native cycles of each control with their own constants and prices.
The construction and its all-run reduction are author-recorded, without
independent review or a general continuation-coverage conclusion.
