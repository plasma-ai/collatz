---
name: theory/g2_divergence/L4686_guarded_sparse_gap_descent/_proof
title: Exact guards, changing-count resets, and restricted infinite continuation
desc: A finite graph and exact rational reset recurrence retain one paid original through all stated macro words.
tags: []
sources: []
created: 2026-10-28T02:30:00Z
updated: 2026-10-28T02:30:00Z
---

# Exact guards, changing-count resets, and restricted infinite continuation

***

Put I=110, W_r=I^r0, and P=11110110111011011110. A word W_r consists
of r depth-two runs, single even gaps between them, and two even steps
after its last run. Define Q=P W_8 W_8, of length seventy.

For any positive ordinary original n beginning Q, retain the one source

    m=(129n-239)/256.

First, after Q, allow any infinite concatenation of the following macro words:

    W_r W_s,        r in {6,7,8,9}, s>=6;
    W_10 W_18 W_s,  s>=6.

If n has that whole future, then m is a positive J_9-cheaper original,
both orbits diverge, and the source's odd runs after time seventy have
length at most twenty-three. In particular D(T^70 m)<=69 and m is H2.
This first grammar will be enlarged below without changing its original source.
The parameters s may be unbounded and independently chosen. No infinite
ordinary realization of the language is assumed or asserted to exist.

## Exact states and word identities

At every displayed cut use the same originals and actual synchronized
coordinates y+1=a(x+1)+b. The five states are

| State | a | b |
| --- | --- | --- |
| A | 129/256 | 129/64 |
| B | 1161/256 | 585/64 |
| C | 31347/256 | 11955/64 |
| D | 387/256 | 131/64 |
| E | 2539107/256 | 952803/64 |

All have b-4a integral. Their common endpoint guard is x=-5 modulo
256. Three initial copies of I imply x=-5 modulo 512, and hence this
guard. Thus every source endpoint is integral. The original cut has its
own guard n=111 modulo 256, supplied by the first eight bits of P.

For a binary word w, define its shifted deposit E_w recursively by
E_empty=0 and E_(w epsilon)=3^epsilon E_w+(1-epsilon)2^|w|. The word
acts on z=x+1 by (3^O z+E_w)/2^|w|. If input u and output v have
equal length L, the state transformation is exactly

    a'=a*3^(O_v-O_u),
    b'=(3^O_v b+E_v-a'E_u)/2^L.

The following eleven identities use these formulas. Powers of words mean
literal concatenation, and every word in a row has the stated equal length.

| Initial | Input | Output | Final |
| --- | --- | --- | --- |
| A | W_6 | 1^10 010100011 | B |
| A | W_7 | 1^13 000100011 | B |
| A | W_8 | 1^16 010011101 | C |
| A | W_9 | 1^19 000011101 | C |
| B | I | 011 | B |
| B | I^3 0 | 0011000101 | A |
| C | I^3 | 000010010 | D |
| D | I | 110 | D |
| D | I^3 0 | 1001010101 | A |
| A | W_10 | 1^22 010111111 | E |
| E | W_18 | 1001010001000110100101100100000011111111111111010100011 | B |

For example the D loop is immediate from b=4(a-1): both shifted
word maps have multiplier 9/8 and deposit 1/2. The B loop has input
deposit four and output deposit nine at common denominator eight,
which fixes b=4a-9. The other rows are finite rational identities
under the displayed recurrence, without a searched or refreshed source.

For B and any s>=6, concatenate s-3 copies of its I loop with its
I^3 0 exit. This gives

    B -- W_s / (011)^(s-3) 0011000101 --> A.

For C and any s>=6, take its I^3 head, s-6 D loops, and the D exit:

    C -- W_s / 000010010 (110)^(s-6) 1001010101 --> A.

These are proofs for all s, not extrapolations of a finite census.
They close both two-block macros. The E row followed by the B exit
closes the three-block macro.

Every macro boundary and every displayed internal cut still has at least
three I copies immediately ahead. Thus its complete binary guard is
retained even as the loop count varies. All five denominators are 256;
no extra ternary entrance condition is suppressed in this subgraph.
For general extensions, negative count defects can introduce powers of
three in the denominator and their full ternary guard must be retained.

Endpoint integrality forces the entire prescribed output word. For one
shortcut affine word, reducing its integral final numerator modulo two
forces the first parity and makes the first step integral; induction
forces all subsequent parities. Starting from a positive source makes
each of these actual integer steps positive. This supplies the actual
guards, rather than only an identity between formal branch maps.

## The original entrance and price

The original pair has a_0=129/256 and b_0=-7/16. On Q the actual
output word is

    1111100111011101100111111111111111110001000110110110110110110011000101.

Both words have length seventy and odd count forty-seven. The exact
state transformation ends at A. The next macro's first three I's
give the endpoint guard, so the same integrality argument proves this
whole entrance for every original in its cylinder. No late source is
charged to the original budget.

The first input run has depth four. The source is positive and less
than n, and its first three output bits are odd. Consequently

    J_9(m)/J_9(n)
      <= (1/2)*[(129n+17)/(128(n+1))]^9
      < (1/2)*(129/128)^9 < 1,

where 129^9<2*128^9. Its integrality follows already from n=111
modulo 256. This is payment at the original n, with exponent fixed
at nine.

## Infinite continuation and full depth

Every W_r used here has r>=6. Its homogeneous multiplier is

    mu_r=3^(2r)/2^(3r+1) >= 3^12/2^19 > 1.

Its shifted deposit is positive. Thus input endpoints at complete W
cuts grow without bound. For an ordinary positive integer orbit,
unboundedness implies divergence: repeated visits to a finite set would
repeat a state, making the whole future periodic and bounded.

The actual two-source states inside a macro range over a finite set.
All unbounded repetitions are repetitions of the B or D self-loop;
the heads and exits are fixed finite words. Their slopes have a positive
minimum and their offsets are bounded. Input divergence therefore gives
source divergence. This uses the actual original m throughout.

The output words in the first four A rows start with at most nineteen
ones. All B and C return words have internal odd runs of length at most
two and end in one one. Hence the two-block grammar has odd runs at
most twenty, including every boundary. The extra A-to-E word starts
with twenty-two ones; the E-to-B word has maximum odd run fourteen.
Checking their boundary suffixes gives maximum twenty-three for the
enlarged grammar. Therefore every future source depth after time
seventy is at most twenty-three, so its *whole* future D there is at
most sixty-nine. Nothing is inferred from a truncated envelope.


## The exact reset recurrence

Put A0=129/256. At a macro boundary write the actual relation as

    y = a(x+5)+q,     a=A0*3^delta,     q=b-4a-1.

Here q is an auxiliary rational reference, not an orbit source. At all
reachable macro boundaries q lies in Z[1/3]. The entrance A has
(delta,q)=(0,-1), and B has (2,-10).

Extend T to rationals with odd denominator by their two-adic parity:
T(q)=(3q+1)/2 if q is odd and T(q)=q/2 otherwise. For an actual next
input W_S followed by I^3, S>=3, put

    K=3S-8,
    q_K=T^K(q),  o=the odd count in these K reference steps,
    e=delta+o-2S,
    v=q_K-645*3^e.

Run exactly nine further reference steps from v, with odd count h. Then
the complete macro update is

    delta'=e+h,       q'=T^9(v).

The output word is the K reference parities from q followed by the nine
parities from v. This formula retains negative count defects and the full
odd denominator. It is not a fitted return rule.

To prove it, I has fixed reference -5 and homogeneous multiplier 9/8.
If x' is the endpoint of W_S, then

    x+5=(2x'+5)*(8/9)^S.

The last even of W_S makes v2(x+5)=3S. Since v2(a)=-8,
y and q have the same first K parities. At clock K the actual output is

    q_K+129*3^e*(2x'+5).

Its difference from v is 258*3^e*(x'+5). The next three I copies imply
x'=-5 modulo 512, so this difference is divisible by 2^10 in the
two-adic sense. Thus its next nine parities are those of v, and its
endpoint slope is A0*3^(e+h), as claimed. Actual endpoint integrality
comes from the same original positive source and its complete guard.
When using a local state independently, the condition a(x+5)+q integral
must be retained along with the binary input cylinder. No rational
reference is substituted for that integer condition.

If T^l(q)=-1, with o_l odd steps, put d=delta+o_l-l. Whenever
3S-8>=l and S+d>=3, the update above is exactly the update from A on W_(S+d).
Indeed q_K=-1, and e=S+d-8. In particular, if S>=6 and S+d=6 or 7,
the reached state is B. This is a conditional reset criterion; no
termination theorem for arbitrary negative references is assumed.

## Repairs with the same original source

The following exact finite reference certificates provide the repairs.

| Reference | Steps | Odd count | Endpoint |
| --- | --- | --- | --- |
| -669490 | 91 | 47 | -7 |
| -54228778 | 173 | 93 | -1 |
| -4319 | 20 | 5 | -1 |
| -38870 | 20 | 3 | -1 |

Every row is checked by the displayed rational T recurrence. The actual
pair updates, with no discarded conductor, are

| Input from A | Intermediate (delta,q) | Next input | Next (delta,q) |
| --- | --- | --- | --- |
| W_16 | (12,-669490) | W_17 | (6,-4319) |
| W_20 | (16,-54228778) | W_70 | (2,-10) |
| W_24 | (21,-13177593388) | W_17 | (8,-38870) |

The first and third rows then take W_15 to B: their -1 reset shifts
are both d=-9. The second row has d=-64 and takes W_70 to B.
All eight word identities can also be checked directly with the shifted
deposit formula in [the base word identities](#exact-states-and-word-identities). Their output words' maximum
internal odd runs, in row order with the final W_15 included, are

    40,5,17;     52,29;     64,4,17.

Consequently the paid graph accepts, in addition to its earlier macros,

    W_16 W_17 W_15 W_s,
    W_20 W_70 W_s,
    W_24 W_17 W_15 W_s,       s>=6.

Every one ends at A. Each new macro's unbounded parameter uses the
proved B self-loop; the earlier C exits use the proved D self-loop.
All states in this enlarged grammar therefore range over
a finite set. Every input W has homogeneous multiplier greater than one;
positive ordinary input endpoints are unbounded, hence the input diverges.
The finite positive slopes and bounded offsets give divergence of the
same original output. The B exit ends in one odd step. At the next
macro the largest initial odd run is sixty-four; all other boundaries
have smaller runs. Thus every source odd run after time seventy is at
most sixty-five, and its whole future D is at most 195.

This is a restricted-language descent. It does not establish that any
ordinary positive integer has the infinite language, or that arbitrary
H2 inputs enter it. A finite replay uses

    Q W_16 W_17 W_15 W_100 W_20 W_70 W_500
      W_24 W_17 W_15 W_31 W_6 W_8 W_9 W_100 I^3.

Append twice this word's length in zeros, take its least nonnegative
binary-cylinder residue r, and choose the least k in {1,2,3} for which
n=r+k*2^L is divisible by three, where L is the padded length. This
specifies one 8816-bit positive original with full D(n)=12 and its paid
m. The literal finite output reaches odd-run length sixty-five. The
infinite bound above comes from the grammar, not from this finite replay.


## H2, controls, and scope

The final enlarged grammar has D(T^t m)<=195 at every t>=70. The
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|complete depth-envelope criterion of L4506]]
therefore gives H2 for this same original. A hypothetical J_9-minimum
among divergent H2 originals cannot have the stated whole language,
because m is a cheaper member of that set. This conditional exclusion
supplies no acquisition for an arbitrary H2 input.

The proof uses the ordinary positive integers twice: the binary and
ternary guards turn every displayed word into actual integer steps of
the same original m, and an unbounded positive deterministic orbit must
diverge. Rational reference paths supply finite parity certificates only.
They are never replacement sources or infinite realizers.

The original price, shifted deposits, and numerical return table use the
literal positive ternary map. Native signed and quinary cycles are not
excluded. The evidence replays their cycles and directly checks that
neither control map satisfies this table. For multiplier p and odd
constant sigma, the natural coordinate is Z=(p-2)x+sigma, with odd
branch Z'=pZ/2 and even branch Z'=(Z+sigma)/2. Thus the signed map
reverses the even deposit and the quinary map changes both the coordinate
and multiplier. No transfer of the present constants is made.

The finite input envelope checks use z_next<=(3/2)z. At a cut t,
(z_t)^3<=2^(2t+B) proves 3d(T^u n)-2u<=B for every u>=t,
because 27<32 makes this bound decrease with u. This is a whole-future
cutoff; a sampled maximum without the inequality would not suffice.

The [[theory/g2_divergence/L4686_guarded_sparse_gap_descent/evidence/_index|retained exact word and integer evidence]]
reconstructs all inputs from their formulas and checks every finite
certificate. The infinite implications use the loops, guards and
ordinary-integer argument above. No independent verification is asserted.
