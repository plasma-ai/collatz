---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/block_compression
desc: Literal-unit carry divisibility and interval-residue compression for equal-gain block alphabets, with a record-period obstruction to the contracting-block extension.
tags: []
sources: []
created: 2026-10-27T12:12:02Z
updated: 2026-10-27T12:12:02Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/block_compression

***

For a positive-exponent block B of length l and sum e, put
R=2^e, T=3^l and

    F_B(x)=(T*x+C_B)/R,
    C_B=sum_(j=0..l-1)3^(l-1-j)2^S_j,
    S_j=sum_(i<j)e_i.

The literal offset c replaces C_B by c*C_B. This exposes a unit
condition that disappears if one records only the homogeneous gain T/R.

[[theory/g0_cycles/L2585_repeated_equal_gain_blocks/_index|L2585 proves
that A^r B^r cannot close at an integer for c=1 or c=-1]], when
A,B are distinct with the same l,e and r>=2. Integrality forces
R^r+T^r to divide c(C_A-C_B), while for unit absolute offset the
nonzero right side is smaller than the modulus. No irrationality
estimate is needed for this restricted family.

## Compressing an entire block alphabet

If an aligned positive unit cycle has blocks with common l,e and
R>T, its boundary values lie in

    [C_min/(R-T), C_max/(R-T)].

At the least boundary, the preceding boundary is no smaller, which
gives the lower inequality; the greatest boundary gives the upper one.
An odd integer input and output for a block must satisfy

    x=(R-C_B)*T^-1 mod 2R.

For A=(1,2,2), B=(2,2,1), the interval is [23/5,37/5] and the
two residues modulo 64 are 43 and 33. Neither meets the interval.
This excludes every aligned pattern over this alphabet, including the
complementary thirty-state example in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/context_rectangles|exact-zero
analysis]]. It requires no classification of the block pattern.

More generally,
[[theory/g0_cycles/L2586_equal_gain_block_injectivity/_index|L2586 proves
that all blocks in such a partition of a primitive ordinary unit cycle
must be distinct]]. The carry bound C_B<R*(3/2)^l and the estimate
R-3^l>(3/2)^l/2 put every boundary in (0,2R), where a block residue
has at most one representative. Repetition would force the same actual
integer vertex twice. The power-gap estimate consumes the published
Rhin proposition with its explicit source qualification; the elementary
A^r B^r proof does not.

This excludes a primitive aligned pattern with more positions than its
block alphabet has words. It neither excludes arbitrary distinct block
alphabets nor proves that all zero rectangles have an equal-gain
decomposition.

## Exact scope of the obstruction

The primitive rational examples with coprime K,E have no nontrivial
aligned equal-length, equal-total partition. Allowing different lengths
but requiring every block to contract does not reach certain examples
either. Suppose rho=3^K/2^E is larger than every contracting
3^l/2^a with 1<=l<K. Two or more proper contracting blocks would each
have gain less than rho. Their product would then be less than rho,
contradicting the full gain. At a given l, the largest contracting gain
uses a=bitlength(3^l), so checking the record property is finite.

The complete proper-length comparison holds on the retained K=17,
K=306 and K=15601 hard fixtures. It fails on the K=46 fixture,
where l=5,a=8 is a countercomparison. This is an obstruction to an
all-contracting partition, not to mixed expanding and contracting blocks.

The literal controls show why the exclusions have their stated scope.
The negative-forcing controls have R<T. The multiplier-five controls
change T, the carries and the required power-gap input. Offset c>1
scales the height interval; for the offset-1753 clearing of AABB its
four boundary values are 10931,10483,10105,10553 and each block
residue has 76 representatives in the interval. A repeated block no
longer forces a repeated actual integer. The trivial unit cycle has no
primitive repeated-boundary instance.

**Standing and evidence.** The two claims and the partition obstruction
are author-recorded. The shared `evidence/main.py` reconstructs the
zero examples, checks the absence of a repeated-pair representation at
all anchors of the thirty-state word, checks 25599 repeated-block
instances and the exact finite part of the power-gap estimate, and
rechecks all proper-length record comparisons. It does not verify
Rhin's proof or provide a uniform decomposition.
