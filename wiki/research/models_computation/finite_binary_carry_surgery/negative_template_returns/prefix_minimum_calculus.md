---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/prefix_minimum_calculus
desc: "Prefix and endpoint inequalities certify complete negative-template returns; a native -1 language also gives strict whole-maximum descent."
created: 2026-10-27T22:25:00Z
updated: 2026-10-28T01:35:28Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/prefix_minimum_calculus

These are author-derived conditional results. They concern one original ordinary
unit source, with every literal word and divisibility guard retained.
The chart convention is in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus|chart calculus]]. Other complete conditional
source languages are in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/block_substitutions|block substitutions]] and [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks|return blocks]].

## A sufficient prefix criterion

Suppose a finite alphabet consists of source/output blocks w/u and one
chart F(x)=rho*x+(1-rho)*v with v<0 and 0<rho<1. Assume:

1. Every full block guard is supplied by its cyclic source concatenation.
2. The literal affine identity T_u F=F T_w holds for each block, with
   equal source/output length and odd count.
3. Every proper source prefix has affine map a*x+b with a>=rho, b>=0.

Then at a positive source block start t,

    F(t) < a*t+b

for every row in that source block. Consequently, the output at the
start of the block containing the global source minimum is smaller
than that minimum. The whole output closes by the block identities.
Its positivity follows from the positive source's multiplier being
less than one and from its positive unit carry. If the source is a
nonterminal ordinary unit cycle, its positive excess is preserved,
so the output is nonterminal.

The criterion is sufficient, not necessary. A return may instead emit
its smaller row near the block's end, or in a neighboring block.

## A native -5 return satisfying the prefix criterion

Use the phase -10 of the native cycle -10,-5,-7,-10 and

    F(x)=(3x-50)/8 = -10+(3/8)*(x+10),
    N=011                         -> N,
    P=011101011011011011010011101 -> U=111101011110111001010101001.

Both source blocks begin 011. Their full endpoint guards are N011 and
P011, respectively

    x=54 mod 64,
    x=963563662 mod 1073741824.

In particular every block start is 6 mod 8, which pays F on the same
original source. The affine maps are

    T_N(x)=(9x+10)/8,
    T_P(x)=(129140163x+964779478)/134217728,
    T_U(x)=(129140163x+330057523)/134217728.

They satisfy T_N F=F T_N and T_U F=F T_P. Changing a guard representative
by its modulus changes F(x) by a multiple of 2 raised to the full output
length, so checking the displayed word at a representative proves all
its physical parities. The source supplies every endpoint guard itself.

The least prefix multiplier of N is 1/2. The least prefix multiplier
of P, including its endpoint, is

    1594323/4194304 = 3^13/2^22 > 3/8,

at prefix length 22. The inequality is 3^12>2^19, namely
531441>524288. All other prefix multipliers are at least this one,
as the explicit 27-letter word shows. Every carry is nonnegative.
The prefix criterion therefore proves strict minimum descent for every
cyclic N/P source. Block excesses one and seven make the output
nonterminal independently of its primitive period.

The P control is a cyclic rotation of AAAACE, where A=011,
C=0100111 and E=01011101. Its source/output minima are

    376571371/5077565  ->  218345827/5077565.

Its maxima are 2004995602/5077565 and 5476764916/5077565. Thus this
construction is not a whole-maximum descent. All 2046 N/P strings
through ten blocks were checked; 136 had positive fixed points, and
every one satisfied the stronger comparison between each output block
start and every source row in that block.

## A native -1 buffer with both extrema decreasing

The construction with H(x)=(x-1)/2, N=1 and
P=1010000001101 -> U=0001110110000 has a complete conditional proof in
[[theory/models_computation/L8420_negative_one_return_descent/_index|L8420]].
Its full guards N1 and P1 are x=3 mod 4 and x=8817 mod 16384.
It permits arbitrarily many N blocks. A source minimum in P lies at
its ninth step; the output endpoint is (27m+7)/32<m for m>7/5.
Every output prefix of P is below its source start once that start
exceeds 343/71, as the ordinary P guard ensures. Thus both the source
minimum and its whole maximum decrease, while the output is positive,
integral, closed and nonterminal. The cited proof includes every cyclic
join and uses positive excess of the complete original source.

The census through ten blocks has 2026 positive rational fixed points;
17 have minimum above 7/5 and all seventeen have both extrema smaller.
There are 407 minimum nondescents below that threshold. These rational
controls do not assert ordinary integrality.

## A finite local minimum certificate

Given any already guarded block substitution, a window of three blocks
can certify its minimum inequality without comparing selected numerical
orbits. Let t denote the one original source at the window's beginning.
Write each source row as a_i*t+b_i and each output row, after the
initial chart, as c_j*t+d_j. Mark a source row in the middle block as
m=a_s*t+b_s. If it were a global minimum and no output were smaller,
then all the following linear inequalities would hold:

    a_i*t+b_i >= m,
    c_j*t+d_j >= m,
    m >= the stated lower bound.

Their feasible set is an interval, determined by the largest lower
bound and smallest upper bound. Contradictory bounds prove descent.
If a finite interval remains, the original source parity word, extended
by the following prefix required by the last block's output guard, fixes
one residue modulo the corresponding power of two. Intersect it with
the chart's original-source odd-denominator guard; if it contains no
integer in the interval, the ordinary-source case is also excluded.
This does not allow independent representatives at later rows.

With m>=11, all cases close over the reals for the short -4 language
(32 marked cases), the slope-9/8 -17 language (96), the reciprocal -91
language (108), the three-winding -37 language (140), and the slope-3/8
-10 language (120). For the native -1 language above, all 56 cases
close over the reals with m>=3. Its two remaining real cases at m>=1
are excluded by the original integer residue guard. The explicit
proofs do not depend on these finite certificate counts.

The method does not always succeed. With H(x)=(x-1)/2, the alternative
valid return 1010000100011 -> 0001111010000 leaves a feasible window
N,P,N at ordinary source t=42827 and marked source minimum 847. Its full
following-one guard is paid, and the literal output minimum in the
window is 953. This is a concrete
failure of that window certificate, not a periodic counterexample or
a refutation of a longer neighboring-block argument.

## Controls and remaining supplier

At offset s, use (3x-50s)/8 and (x-s)/2. For s=-1 the corresponding
native positive cycles through 5 and 1 are fixed by their phase charts;
the claimed strict unit comparisons do not carry over. At multiplier
five, the source word 011 has fixed point -14/17 rather than -10, and
the word 1 has fixed point -1/3 rather than -1, so the chart commutations
already fail. The native 5x+1 cycles are retained.

Terminal repeats are excluded only after preserving the actual source's
positive excess. Rational 19/5 and 5/7 remain rational inputs; all
offset-scaled witnesses keep their scaled offsets. The prefix and
endpoint criteria provide a checked way of accepting a return block.
They do not prove that every ordinary source admits enough compatible
return blocks to close. That universal supply statement remains open.

The local finite checks and their limits are described in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|the evidence page]].

## Union of the six-zero and seven-zero returns

The extension P7=10100000001101 -> U7=00011101000100 has the complete
following-one guard x=10353 mod 32768. Its maps are
(243x+23741)/16384 and (243x+3800)/16384, so T_U7 H=H T_P7.
The guard representative follows the output word; increasing it by
32768 increases H(x) by 16384, preserving all fourteen output parities.
Both P6 and P7 begin and end with one, as does N, so arbitrary cyclic
concatenations supply every endpoint guard, including the last one.

For P7 every output prefix after H is a*t+b with a<1, and the largest
threshold b/(1-a) is 277/101, below its guard representative. Thus every
output P7 row is below its source block start. For P6 the corresponding
threshold is 343/71. N outputs H(t)<t. This gives strict whole-maximum
descent for the complete N/P6/P7 language.

The source minimum inside P_z, z=6 or 7, is the row after 101 followed
by z zeros, namely (9t+7)/2^(z+3). The remaining suffix 1101 gives
output endpoint (27m+7)/32<m for ordinary m>=3. An N run strictly
increases its source rows, while a P endpoint exceeds its block minimum,
so a global source minimum occurs at one of these marked P rows.
The union therefore has both extrema decreasing. Closed type conservation
and the original unit source's positive excess give a nonterminal output;
positive carry and multiplier below one give positivity.

The pure P7 rational minimum instead increases from 319/16141 to
475/16141, below the minimum threshold. The complete rational words
N^9 P7 and N^10 P7 have minima above 7/5 and both extrema decrease.
This does not prove ordinary integrality of those rational examples.
The extension still forbids the factor 111100, since a run of at least
four ones must exit into the beginning 101 of a P block. It does not
supply the twenty surviving minimum-prefix classes in general.
