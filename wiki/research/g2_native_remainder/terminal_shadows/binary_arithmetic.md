---
name: research/g2_native_remainder/terminal_shadows/binary_arithmetic
title: Binary numerator and source arithmetic
desc: Exact suffix valuation, bounded-height freezing, common affine lattice scope, and the limits of small-source record statistics.
tags: []
sources: []
created: 2026-10-28T13:20:00Z
updated: 2026-10-28T13:49:04Z
---

# Binary numerator and source arithmetic

The binary laboratory has deposits 172 and 136, common multiplier 243/128,
and remainder coefficient 13. Its joint-height supplier
[[theory/g2_divergence/native_remainder/L9143_joint_shadow_height/_index|SH]]
is open. The following author-recorded results specify its arithmetic
more sharply without supplying that estimate.

## Extra target GE_bin and its original price

**GE_bin remains open:** exclude every positive ordinary integer $n$
whose entire shortcut parity word, with 1 for an odd original, is an
infinite concatenation of $M_0=1101110$ and $M_1=1110110$.
Put $r=n+1$. At block endpoints the shifted orbit obeys
$128z_{i+1}=243z_i+172-36s_i$, so it diverges. Its longest one-run
has length 3, since each block ends with 0. Thus every native depth
$v_2(z)$ is at most 3. Each block contains a three-one run; at its
start the depth is 3 and the full future envelope is 9, hence it is a
pd time. Every such ordinary source is therefore H2, so L528 would
imply GE_bin.

The explicit supplier for a direct binary exclusion is SH (L9143):
for every finite binary prefix, select a suffix-period shadow whose
joint height is at most the prefix's least positive shifted
representative $r_N$. This is a linear price in the initial ordinary
source, not a charge to a later state. If one fixed ordinary $r$ had
the entire binary future, then $r_N\le r$ for every $N$ and eventually
$r_N=r$. SH would supply the uniform constant $C=r$ to L9147, whose
freezing contradiction directly excludes that source. No extraction
or minimum-H2 assumption is needed for this conditional GE_bin route.

What is missing is SH's joint numerator-denominator inequality on all
prefixes. Its finite tests and L9152's denominator formula do not prove
it. The known smaller guarded recodings, and the mere construction of
a smaller H2 output, do not by themselves settle GE_bin: that output
need not remain in the binary language. GE_bin is retained as an extra
open target alongside the general minimum-H2 payment gap. Its price is
the whole original $r$, and its required supplier remains explicit.

[[theory/g2_divergence/native_remainder/L9152_binary_shadow_denominator/_index|L9152]]
expresses the ternary denominator as
$3^{\max(K+3-5m_L,0)}$ times the suffix's prime-to-three denominator,
except that a fully periodic prefix has exponent 0. This gives relief
for recent periodic agreement. It does not pay the numerator.

The missing numerator matters decisively:
[[theory/g2_divergence/native_remainder/L9147_binary_shadow_freeze/_index|L9147]]
combines bounded joint height with positive carry to force eventual
constancy of the selected initial shadow, contradicting a fixed positive
ordinary source. Thus a universal SH bound would exclude every infinite
positive ordinary binary source, beyond merely transporting H2 to its
temporal remainder. The relative strength of SH and L528 is unknown.

## A common affine lattice has restricted scope

Suppose one affine expression $az-b$ is a universal native recoding at
common clock $7m$, and its native deposit for every $m$-block input word
$u$ is $(3^{5m}-2^{7m})b+aC_u$. Changing the first and last input
symbols changes these integer deposits by
$36\cdot243^{m-1}a$ and $36\cdot128^{m-1}a$.
Their integer linear combination, using coprimality of 243 and 128,
gives $36a\in\mathbb Z$. A positive slope is therefore at least 1/36.

This author proof is about one common affine expression; compositions
still satisfying that definition obey the same conclusion. It does not
bound sliding windows, source-specific unbounded state, or variable
actual clocks. No census count is a premise of this proof, and no
exclusion of longer sliding windows follows from its lattice conclusion.

The known formula $(17z-76)/36$ needs its divisibility guard. The first
completed binary block and the next two ones give $z_1\equiv32\pmod{36}$,
so the valid from-initial-source calibration uses
$W_1=(17z_1-76)/36$, with

$$
W_1\le(4131/4608)z_0-6804/4608<z_0.
$$

It is not legitimate to assume the same formula is integral at every
uncalibrated initial binary residue. This does not refute the guarded
recoding or turn a finite guard failure into an infinite counterexample.

## Exact small-source tests are not an independence theorem

The [[research/g2_native_remainder/terminal_shadows/evidence/_index|record evidence]]
enumerates the 10000 smallest sources at each of lengths 38 and 44.
Each left subset sum defines a cyclically sorted row of right subset
sums. Only the 10000 least row minima can contribute to the 10000 global
minima. Heap expansion of those entire rows, including every later row
entry as needed, therefore gives the exact record list. A fixed number
of entries per row would not justify the same claim.

At length 38 the least source has $\log_2 r\approx229.753$ and the
mean count debt is 53.207; at length 44 these are 258.712 and 62.397.
The within-bank correlations of $\log_2r$ with debt are approximately
0.01351 and-0.01609. Both banks satisfy the sufficient denominator
price $115\cdot3^{\max(K-2,0)}\le r$.

These still exponentially large ordinary sources do not test the regime
of arbitrarily long prefixes of one fixed original. Absence of a useful
finite correlation does not prove independence, imply that SH is
impossible, or show that another named frame is necessary. It also does
not test SH's numerator. The finite bound of L9150 makes explicit how
large sources can pay prescribed prefixes without paying an infinite
future. The direct native terminal construction remains a live route.
