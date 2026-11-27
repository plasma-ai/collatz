---
name: theory/models_computation/L8420_negative_one_return_descent/_proof
desc: "Full cyclic guards and endpoint inequalities for the native negative-one return construction."
tags: []
sources: []
created: 2026-10-27T23:00:00Z
updated: 2026-10-27T23:01:52Z
---

# theory/models_computation/L8420_negative_one_return_descent/_proof

The statement is [[theory/models_computation/L8420_negative_one_return_descent/_index|L8420]].
This proof is author-recorded and uses no imported theorem.

Write H(x)=(x-1)/2, N=1, P=1010000001101 and U=0001110110000.
For a physical parity word w of length p and odd count k, its affine
map is T_w(x)=(3^k x+c_w)/2^p. The carry is obtained by starting at zero
and, at position i beginning with zero, replacing c by 3c+2^i on an odd
letter and leaving it unchanged on an even letter.

## Full guards and the cyclic boundary

Both source blocks start in one. Consequently every occurrence of N or P
has a following source one, including the last block at the cyclic boundary.
The complete source residues are

    N1: x=3 mod 4,
    P1: x=8817 mod 16384.

The affine maps satisfy

    T_N(x)=(3x+1)/2,
    T_P(x)=(243x+11965)/8192,
    T_U(x)=(243x+2008)/8192,
    T_N H=H T_N,                  T_U H=H T_P.

For N, the residue representative 3 gives source 3,5 and output 1,2.
For P the complete representative paths are

    source: 8817,13226,6613,9920,4960,2480,1240,620,310,
            155,233,350,175,263;
    output: 4408,2204,1102,551,827,1241,1862,931,1397,
            2096,1048,524,262,131.

The endpoint is H(263)=131. Adding 4, respectively 16384, to a source
representative adds 2, respectively 8192, to its output start. Such a
change preserves every input and output parity over the corresponding
block. The two congruences therefore prove the physical words on their
entire source classes, rather than just equality at the representatives.

The next output block begins at H of the actual next source boundary.
The affine identities show that this is exactly the preceding output
endpoint. Returning to the initial source boundary therefore returns to
the initial output value. No residue is chosen independently at a join.
Every output start is positive: N starts are at least 3 and P starts at
least 8817. Literal positive unit steps preserve positivity. The full
output is thus a positive integer T-cycle.

## Nonterminality

A positive source cannot consist entirely of N: repeated odd steps strictly
increase a positive value. It contains P, whose consecutive zeros cannot
occur in the terminal parity sequence 10 repeated. The source is therefore
nonterminal. In particular it contains neither 1 nor 2, so its minimum is
at least 3.

For any complete source traversal of length p and odd count k, multiply
the successive ratios T(x)/x around the cycle to obtain

    2^p = product over its odd rows x of (3+1/x) < 4^k.

Thus E=2k-p>0. Each replacement preserves length and odd count, so the
complete output has the same positive E. Every terminal repeat has E=0;
the output is nonterminal. This uses the whole source traversal: P alone
has negative excess, which is not a valid reason to reject its use.

## Minimum descent

If a source minimum m occurs in N, its output boundary H(m) is smaller.
Otherwise choose a P containing it, with starting value t. The least row
of P is its row after nine steps,

    m=(9t+7)/512.

To check this without a numerical orbit assumption, write each P-prefix
as a_i t+b_i. Direct carry recursion gives a_i>=9/512 and
a_i+b_i>=(9+7)/512, including the endpoint. Hence for t>=1 every prefix
is at least (9t+7)/512. The suffix after this row is 1101, whose map is
(27m+23)/16. The actual output endpoint is consequently

    H(T_P(t))=(27m+7)/32 < m,

since m>=3>7/5. This endpoint belongs to the closed output already
constructed, so its integrality needs no new division assumption.

## Whole-maximum descent

On N, both endpoints of the output are H of the corresponding source
endpoints, and therefore smaller. For each prefix of U write its map as
a y+b. At y=H(t) the output row is (a/2)t+b-a/2. Every prefix satisfies
a/2<1. Carry recursion over the displayed thirteen-letter U gives

    max over prefixes of U of (b-a/2)/(1-a/2) = 343/71.

The maximum is at prefix length nine, where a=243/512 and b=251/64.
For clarity, the other prefix thresholds, in order from length zero to
thirteen with the ninth omitted, are

    -1, -1/3, -1/7, -1/15, 13/29, 71/55, 277/101,
    277/229, 1087/431, 3773/1805, 3773/3853, 3773/7949,
    3773/16141.

Each is at most 343/71. Since the ordinary P guard gives
t>=8817>343/71, every output row in P is strictly smaller than its
source start t. Both endpoints are included. Thus each output row is
strictly smaller than some row of the same source cycle, proving
max(output)<max(source).

## Consequence and controls

The positive integer extrema are well ordered. A nonterminal cycle chosen
to have least whole maximum, or least minimum, cannot admit this
decomposition, because the construction would give a smaller nonterminal
cycle. The new cycle need not have the same block decomposition, so this
does not exclude all sources of the displayed form without that extremal
hypothesis.

For offset -1 the appropriate chart is (x+1)/2; it fixes the native
positive fixed point 1 and loses the strict unit inequality. For
multiplier five, the odd fixed point is -1/3 instead of -1, and the
commutation with H fails. Rational controls retain their denominators:
replacing a rational cycle by its numerators changes the offset and is
not an ordinary unit example.
