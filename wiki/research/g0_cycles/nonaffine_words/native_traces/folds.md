---
name: research/g0_cycles/nonaffine_words/native_traces/folds
desc: "Three-block traces escape the rational pair obstruction; a literal barycentric criterion and native countercontrols delimit the remaining selector problem."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/nonaffine_words/native_traces/folds

***

The [[research/g0_cycles/nonaffine_words/native_traces/_index|source-pair construction]]
leaves two different questions: ordinary coverage on the equal-half
branch, and a way past the rational pair obstruction on other sources.
Three-block traces repair the specified rational terminal. A separate
criterion constructs a literal shorter word from cyclic barycentres,
but does not cover the equal-half branch. Both distinctions matter to
the original primitive-rank argument.

## A larger pair-sum first test

For each of the cells

    (t,R) = (8,13), (9,15), (10,16), (10,17), (11,18),
            (12,20), (13,21), (13,22), (14,23), (15,24),

enumerate positive t-letter words u,v of clock R whose carries have
the same residue modulo E=2^R+3^t. Reconstruct uv at its full native
conductor, reject repetitions and sources with minimum below 3d, and
identify cyclic rotations. This gives 5313 specified native sources.
Every one has a positive, nontrivial lower-rank target reached from
oddpart(x_i+x_j) for distinct original phases. The checker constructs
each source and replays a literal seed trajectory; a step cap is never
accepted as closure. This is a finite witness statement, not a uniform
theorem or a census of all conductors.

The 164 retained pairs are not all explained by conductor
reduction: 112 keep their source conductor, and 52 reduce it. Native
success still does not imply ordinary coverage. No counterexample to
the size-compatible plus-linked half-source pair supplier is supplied
by these tests.

## The three-block conductor trace

For a source word of counts (3t,3R), let the three block clocks be
R+h_j, with h_0+h_1+h_2=0. Put H_0=0, H_1=h_0,
H_2=h_0+h_1, and multiply all 2^H_j by the same power of two to
obtain positive integer coefficients b_j. At the block boundaries,

    (2^R-3^t) sum_j b_j x_(jt) = d sum_j b_j C(u_j).

Thus the reduced unit conductor of the odd-part trace seed divides
2^R-3^t, with all prime powers. The three summands carry information
that the [[theory/g0_cycles/L2828_positive_pair_conductor_obstruction/_index|two-term obstruction]]
does not include. Seed closure and rank are still separate obligations.

Take q0=2428309=13*186793, so

    2^24-3^15=(2^8-3^5)(2^16+2^8*3^5+3^10)=13*186793.

At the native original source (1^12,2,3,7), reanchoring at phase 4
gives weights (8,1,1) on phases (4,9,14). Its odd-part seed is
481739147, below the original maximum 2188171493. It cancels 186793
and after 13 odd steps reaches a period-15 cycle of maximum 346127429.

At the pair terminal

    w=(1,1,2,1,2,1,3,1,2,1,2,1,1,4,1),

the three clocks at phase 0 are (7,8,9). The weights are (2,1,1),
and oddpart(2x_0+x_5+x_10)=146632505 is below source maximum
169026569. After 11 odd steps it reaches x=186793, a period-one
cycle of 3x+q0 with exponent 4 and reduced unit conductor 13.
This native endpoint differs from the distinguished fixed point q0;
it is the rational unit point 1/13, not an ordinary countercycle.
It proves that the positive-pair terminal is not terminal for the
three-term operation.

The canonical three-block seed rule is nevertheless not a covered
supplier. At forcing 13 the primitive source

    (1,1,1,3,1,1,1,1,1,2,1,2,1,2,5)

has counts (15,24), minimum 131>3*13 and maximum 1853. Its five
distinct reanchored trace seeds are 2135, 3235, 3745, 4937 and 5663.
Every one returns to the same source cycle. They all exceed the source
maximum as well. Waiting longer or relaxing the seed-height bound
does not give rank descent. Two explicit repairs work: the pair seed
oddpart(x_0+x_1)=167 reaches native fixed point 1 in six steps, and
oddpart(2x_0+x_1+x_4)=161 reaches it in ten. This endpoint is again a
fixed point for forcing 13, not the ordinary fixed point at forcing 1.

## When the barycentre itself is a target

[[theory/g0_cycles/L2829_cyclic_barycentric_desubstitution/_index|The cyclic barycentric criterion]]
starts with any proper divisor r of both original counts. For every
source phase i form the cyclic clock weights 2^H_(i,j), their sum
W_i=O_i 2^s_i with O_i odd, and their weighted barycentre y_i.
If all O_i are one O, the source directly constructs

    f_i=e_i+s_(i+1)-s_i.

These exponents are automatically positive, repeat after t=K/r
positions and have clock R=A/r. Their rows have unchanged forcing.
If gcd(O,2^R-3^t)=1, an integer source makes the entire target an
odd integer cycle. The proof also gives the full denominator bound
and a decorated inverse. This removes shorter-word membership as an
extra premise on this stated class.

A concrete native example is

    w=(1,1,1,1,3; 1,1,1,1,4; 1,1,1,1,5),
    d=2428309, O=1, f=(1,1,1,1,4).

The source has minimum 25936331>3d and maximum 279399689. The
literal target starts at 39413323, has actual period 5 and reduced
unit conductor 13. Its word is obtained directly, with no transient
or target supplied to the construction. Exact checks also cover all
1168 invariant-mass primitive necklaces among the 85433 primitive
necklaces in the ten small cells specified by the checker. This
finite test supports the written general proof, not a coverage claim.

The criterion has exact limitations. On a primitive equal-half source,
the two-block odd mass is 1 at an equal cut and greater than 1 at
every unequal cut. Constancy would make the source a repeated word.
Thus this particular two-block fold cannot supply that branch. With
more blocks, mass constancy remains an unproved source restriction.
At the rational pair terminal the first five odd masses are
(1,5,1,5,7). Its first two barycentres are
146632505/2 and 444754133/5, and their required division factor is
5/2, not an integer power of two. They are not literal successive
target phases. Free iteration of a seed repairs this example but
does not prove that the other barycentres follow that iteration.

## A coprime-count control for broader coverage

The [[theory/g0_cycles/L2825_native_period_certificates/_index|native period-41 witness]]
gives a further exact test. Let p=44835377399 and
N=22417688699, an odd number. The checked identities

    2^N=1 (mod p),    3=2^19137051330 (mod p)

put 2 and 3 in one subgroup H of odd order. Along a native source
of conductor p, all nonzero phase residues lie in one coset x_0 H.
No sum of two dyadically weighted phases can be zero modulo p:
such cancellation would put -1 in H, impossible for odd order.
There is no coefficient-height restriction in this argument. Literal
iteration retains the nonzero residue and hence the full prime.

For a positive cycle at forcing p with k<=41, its minimum is at
least 1 and 2^a<2^(36k). Exact enumeration of that whole determinant
range gives just (k,a)=(41,65) when p divides the determinant.
The class is nonempty by the retained word

    21121312122121113211222111312122113121212.

Choose a member with least odd maximum. This is a well-defined
minimal hard instance in a finite, nonempty set of 41/65 words;
no numerical value of that minimum is asserted. Every such cycle
has minimum greater than 3p: otherwise its product of factors
1+p/(3x_i) would exceed 10/9, whereas 9*2^65<10*3^41.
Every positive dyadic pair seed from the chosen source retains p,
so it cannot close in a cycle of lower original (K,M). Also
gcd(41,65)=1 leaves no proper cyclic block trace. This refutes
universal native coverage by combining just these two operations.
It neither claims that every seed closes nor identifies an ordinary
source. Repeating the word does not create an admissible proper
divisor of its original counts.

## Remaining link

On a least ordinary nontrivial source, a successful literal, positive,
nontrivial target of smaller original primitive rank would still
contradict leastness. The pair operation, the three-term seeds
and the conditional barycentric fold each preserve exact integer
arithmetic where asserted. No theorem yet makes their success cover
every ordinary source. In particular, the half-source pair supplier
remains open, and coprime-count ordinary sources still need a selector
or exclusion using full unit admission. The native control is a
failure of native uniformity, not a theorem that no ordinary-specific
correlation exists. The required sign and multiplier controls retain their
literal cycles and original counts.

All required inputs and tests are in
[[research/g0_cycles/nonaffine_words/native_traces/evidence/_index|the executable evidence]].
