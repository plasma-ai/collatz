---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/block_substitutions
desc: "Two exact cyclic substitutions give positive integral unit outputs of unchanged type with strict minimum descent on explicit word languages."
created: 2026-10-27T21:34:28Z
updated: 2026-10-27T23:01:52Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/block_substitutions

These are author-derived conditional constructions for the shortcut
3x+1 map. They give actual closed outputs and source-to-output minimum
inequalities on two infinite word classes. They do not show that every
hypothetical nonterminal integer cycle belongs to those classes.
The full-chart conventions are in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/chart_calculus|chart calculus]].

## The -4 chart: two short blocks

Set F(x)=(x-4)/2 and use

    A=011     -> A'=101,
    B=01011   -> B'=11100.

Suppose a positive ordinary source cycle has a cyclic decomposition
into A and B blocks. Both blocks start with zero. Each A endpoint
therefore has a following source zero, and each B endpoint likewise.
The complete physical guards are

    A followed by 0: x=6 mod 16,
    B followed by 0: x=50 mod 64.

The literal affine identities are

    T_A(x)  = (9x+10)/8,       T_A'(y) = (9y+7)/8,
    T_B(x)  = (27x+58)/32,     T_B'(y) = (27y+19)/32,
    T_A' F = F T_A,            T_B' F = F T_B.

At the residue representatives, the source/output rows are

    A: 6,3,5,8       / 1,2,1,2;
    B: 50,25,38,19,29,44 / 23,35,53,80,40,20.

Adding a multiple of 16 or 64 to the respective source representative
preserves the displayed words. Thus these are whole-class identities,
not just endpoint coincidences. Concatenation gives the literal output
word and its complete cyclic boundary under the same F. The reference
-4 lies in the negative unit basin -4 -> -2 -> -1. The auxiliary -3
phase can split A using 01->10 and 1->1, but is not needed for closure.

Let m be the source minimum. It is odd, since an even minimum would
have a smaller successor. The blocks have positive excess, so the
source cannot be terminal and m>=3. Every block start is even and at
least 2m, so its output F(x)>=m-2>=1. All literal output rows are
therefore positive ordinary integers. Both substitutions preserve
length and odd count, so their closed output has positive excess and
is nonterminal.

Every source minimum is of one of two forms.

1. It is the first odd row of an A block. The preceding block start is
   2m, and the output at that start is m-2, strictly smaller.
2. It is the second odd run's first row in a B block. The first odd
   row of B cannot be a minimum above one, since its next odd row is
   (3a+1)/4<a. If the B start is z, then

       m=(3z+2)/8,       end(B)=(9m+5)/4.

   Ordinary integrality gives m=1 mod 3. Since m is odd and greater
   than one, m>=7. The next block cannot also be B: its second local
   minimum would be (27m+23)/32<m. Thus the next block is A. At its
   start the output is (9m-11)/8. After the first two letters of A'=101,
   an actual output row is

       (27m-25)/32 < m.

This proves strict minimum descent for every ordinary positive source
cycle in the A/B language. The division by 32 is paid by the literal
output trajectory; the expression does not define a new freely chosen
source residue. A nonterminal integer cycle of least minimum therefore
cannot have this cyclic block decomposition.

The conclusion is a restriction on a least-minimum counterexample,
not an independent exclusion of every source in this language. The
output need not belong to the same language. Nor does its maximum
necessarily decrease: the rational source AB has minimum 319/13 and
maximum 842/13; the output has minimum 259/13 and maximum 1364/13.
These rational cycles are controls, not ordinary unit examples.

## The -17 chart: exact native reference phases

Define

    N = 11110111000,
    P = 1110110110100,
    U = 0111111100010,
    G(x) = (9x+17)/8 = -17 + (9/8)*(x+17).

The N block is the native negative cycle through -17. The replacement
is N->N and P->U. Both source blocks begin with 111, so a complete
cyclic concatenation supplies the three-letter endpoint guards. They
are exactly

    N followed by 111: x=16367 mod 16384,
    P followed by 111: x=49831 mod 65536.

Direct substitution gives

    T_N(x) = (2187x+2363)/2048,
    T_P(x) = (6561x+9721)/8192,
    T_U(x) = (6561x+14402)/8192,
    T_N G = G T_N,        T_U G = G T_P.

The P guard sends x=49831 to G(x)=56062, whose literal output word
is U. Adding 65536 to x adds 73728 to G(x), preserving all thirteen
output parities. For N, x+17 is divisible by 2^14; hence G(x)+17 is
divisible by 2^11 and has the negative template's complete word N.
This proves the two full physical-word identities. All block starts
are 7 mod 8, so G is an ordinary integer on them, and G(x)>0 for x>0.
Closure of the block chain closes the entire positive integer output.
Both source/output blocks have excess three, excluding terminal output.

Every proper prefix of either source block has homogeneous multiplier
at least one and nonnegative carry. The prefix numerator checks are

    N: 3^(number of prefix ones) >= 2^(prefix length), length 0..10;
    P: 3^(number of prefix ones) >= 2^(prefix length), length 0..12.

Thus a global source minimum occurs at a block boundary. Its preceding
block cannot be N, since T_N(x)>x for x>0. It is therefore P. Write
t for the start of that preceding P block and m for its end. Then

    t=(8192m-9721)/6561 >= m,
    m >= 9721/1631 > 5.

The first output letter of U is zero. Its row after that first step is

    G(t)/2 = (9t+17)/16 = (512m+167)/729 < m.

This is positive and is an actual ordinary integer row of the output,
because the complete P guard and G's division were already paid on
the same source. This gives strict minimum descent for every positive
ordinary integer cycle in the cyclic N/P language, with all negative
references remaining phases of the native -17 cycle.

The P replacement can itself be expressed as three generalized chart
edges with slope 9/8 and references

    -17 --(1110 / 0111)--> -37
        --(1 / 1)-------> -55
        --(10110100 / 11100010)--> -17.

Their source/output lengths are 4/4, 1/1 and 8/8. They preserve all
original physical guards. The example P has rational source minimum
9721/1631 and output minimum 7201/1631, while its maxima are respectively
50758/1631 and 149272/1631. The larger output maximum explicitly rules
out using this certificate as a least-maximum descent.

## Why the broader simple substitution fails

The valid additional -4-chart block

    C=0100111 -> C'=1101100

does not preserve the A/B minimum theorem. For source AAC, the rational
minimum is 9721/1631, while this fixed -4 substitution's output minimum
is 11717/1631. This is a counterexample to an unconditional rational
minimum inequality for the larger block alphabet, not to the unit
integer target. Rotating AAC to its minimum gives P above, so the -17
construction is a genuine repair of that failed example using the same
original rational source and full cyclic boundary.

The analogous AAAC and AAAACE fixtures need other return constructions.
The reciprocal native -91 return handles AAAC in
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/return_blocks|the longer-return analysis]],
and the native -5 phase -10 return handles AAAACE in
[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/prefix_minimum_calculus|the prefix construction]].
They use the same original rational source and retain its denominator;
they are not independent ordinary-unit residue lifts.

## Controls and remaining construction

For offset s, the short chart is (x-4s)/2 and the source-to-output
rows are m-2s and (27m-25s)/32. For the minus-one control, the source
5-cycle is A after rotation; its output is the same cycle, and m-2s
is larger than m. For the negative-17 construction, the positive
minus-one cycle through 17 consists of N alone; T_N no longer strictly
increases at its fixed point. The native signed cycles are retained.

For multiplier five, the A rotation would require centre -4/17,
not the integer centre -4: its affine denominator is 8-25 rather than
8-9. The native 5x+1 cycles through 13 and 17 therefore do not satisfy
the ternary block identities. The rational 23/5 cycle is B alone and
sits at the short construction's B-to-B boundary m=23/5. The rational
19/5 and 5/7 controls do not supply ordinary unit rows. Clearing their
denominators changes the map and is not used. Terminal repeats have
zero excess and are outside both positive-excess block languages.

The remaining target link is a source-dependent selection theorem:
every least-minimum nonterminal unit source must admit an actual closed
negative-template transduction with a proved smaller output row. The
two languages above are explicit sufficient classes. No theorem puts
an arbitrary ordinary unit source in their union, nor in the tested
generalized-chart language. The next useful object is a construction
for the omitted source blocks with its own full cyclic and minimum
guards, rather than an assertion that a denser catalogue forces one.

The local finite checks and their limits are described in [[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/_index|the evidence page]].
