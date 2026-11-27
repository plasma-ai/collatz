---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/h2_coverage
title: H2 coverage and the fixed 68/43 instance
desc: Finite ordinary realizers expose the missing H2 bridge; a fixed depth-three alphabet demands extra arithmetic saving and gives a precise unresolved finite test.
tags: []
sources: []
created: 2026-10-27T09:08:46Z
updated: 2026-10-27T09:08:46Z
---

# H2 coverage and the fixed 68/43 instance

***

An infinite positive P5 history would give a divergent shortcut orbit with
H2 and V=3. At each depth-two or depth-three anchor the next depth drops;
for s>=2 all later depths are at most three, so
3d_(t+s)-2s<=5<=3d_t. The anchors are pd, cofinal and strictly expand.
This implication is a necessary subfamily consequence of L528, not the
missing reverse coverage theorem.

Two symbolic constructions show what that reverse bridge has to use.
Constant depth four has pd anchors but no P5 blocks. Twelve such blocks
have the ordinary finite realizer z=7623399336584049392, time 60, odd
count 48 and terminal depth two. All twelve finite pd cones pass.
For unbounded depth, concatenate buffers 2^(D_j)D_j with D_j increasing
and at least four. At the beginning of each buffer the depth is two;
every later deep anchor of depth D_l lies at least 3D_l shortcuts away.
Inside its odd run, the discounted depth decreases by five per step.
The buffer starts therefore satisfy the formal pd cone with V=2, despite
unbounded excursions and no eventual uninterrupted P5 tail.

The finite choice D_j=4,...,12 has a positive 300-bit realizer, 81 blocks,
time 297 and odd count 216, with nine checked shallow cones. The evidence
reconstructs its exact integer by solving the parity congruence with final
depth two. Neither formal infinite tape nor either finite ordinary lift
is an infinite ordinary counterexample. They isolate the source-integrality
input a coverage theorem still needs.

The G consumer of
[[theory/g2_divergence/L4751_shortcut_joint_count_consumer/_index|L4751 permits both of these deep-run tapes]],
but G still excludes depth-one runs and repeated even steps. H2 gives no
such language restriction. Moreover
[[theory/g2_divergence/L4753_bounded_depth_positive_joint_entropy/_index|L4753 exhibits a fixed depth-three H2 subsystem with positive marginal exponent]],
so even finite-depth coverage needs more than the same negative-entropy
argument. Its alphabet consists of all 25-block words with depths in
{1,2,3} and odd sum 43. The word length is 68 and the number of words is
19331110150. The joint marginal exponent is approximately 0.00387510,
with exact lower bound 937/289850>0.

## A precise finite full-joint question

Does one positive ordinary root have two consecutive words in this fixed
alphabet, with middle endpoint in [2^67,2^68) and final depth in {1,2,3}?
The first word is a literal 43-odd past and the second is a 68-step future.
This is a fixed-parameter joint test, not a concatenation of different roots.
Its large interior is unresolved.

A complete smaller test uses length 19, odd count 12 and seven blocks.
There are 266 words, 133 past band candidates and zero two-word full hits.
This is an exact finite enumeration. It does not settle the 68/43 question
or an asymptotic count.

For the 68/43 code, a maximum-carry dynamic program gives

```text
A_max=88451628890023258294538.
```

Its states are (time,odd_count,current_run), retaining the largest affine
carry. Append O by A->3A while run<3; append E by A->A+2^time while
run>0. All updates are monotone in A, so keeping only the largest carry
at each state is exact. The final state has time 68, odd count 43 and
run zero. The corresponding small-code maximum is independently compared
with full word enumeration.

Since 2^68 z_mid=3^43 r+A_w, the root interval

```text
132689165173238586169 <= r <= 265378330346477172067
```

guarantees the middle band for every codeword carry. The complete possible
outer interval is bounded by subtracting A_max at the lower edge and zero
at the upper edge. The two differences contain 539 roots in total; exact
ordinary replay finds no valid two-codeword hit there. This closes only
the two height edges, leaving the displayed interior.

The retained optional search encodes the two literal words, the fixed odd
counts, absence of EE and OOOO, the common middle band and final depth.
Its repaired representation starts with 2*68+4 low bits and consumes one
bit per shortcut, leaving four bits for the terminal depth guard. It uses
the exact inner root interval, so truncating high bits never replaces the
middle height test. Any SAT model is replayed with ordinary integers.
Bounded runs of both representations can return unknown; neither unknown
nor an uncertified solver UNSAT is retained as a proof. The small instance
is instead settled by its separate enumeration.

The next finite attempt should exploit the root interval and the changing
precision together, rather than enumerate nineteen billion first words.
Any asymptotic extension must additionally pay the positive exponent of
L4753. Finite zero alone would not provide that saving.

## Fixed fixtures and controls under G

Starting just after an E, the accepted complete depth word at a=40806 is
32323, time 18, then depth zero. At a=1778076 it is 22322323 with
27 complete steps plus one valid partial O, total time 28, after which
the next E is forbidden. The nonpower controls of L4051 fail the canonical
G past at their required thresholds K=3020 and K=122420; their long
futures therefore do not refute the joint bound.

| period | n | C | t/o | complete depths | valid shortcut time | next depth |
| --- | ---: | ---: | --- | --- | ---: | ---: |
| 23 | 58 | 68 | 7/5 | 383 | 17 | 0 |
| 23 | 59 | 76 | 7/5 | 3 | 5 | 1 |
| 223 | 151 | 268 | 10/7 | 333 | 12 | 0 |
| 223 | 149 | 352 | 10/7 | 232 | 10 | 0 |
| 233 | 33 | 2512 | 11/8 | 2 | 4 | 1 |
| 233 | 37 | 2044 | 11/8 | 3 | 4 | 0 |

Times ending at next depth one include its one legal O. Every row keeps
its literal repeated past at the same n,C. The depth-eight excursion in
the first row is retained by G, without changing its fixed parameter.

The 3x-1 cycle from x=5,z=4 repeats OOE. It passes G and the affine
identities but has a negative bank and no positive anchor growth. The
5x+1 prefix from x=4914589,z=14743768 has depths 332223 and ends
at z=214550063188. Its odd multiplier 5/2 may skip dyadic bands, and
its residue operator has base five. Neither base-three correlation input
is asserted for these controls. Real convergence or Haar mass alone
would supply no valid distinction.
