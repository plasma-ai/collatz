---
name: research/g0_cycles/integer_root_arithmetic/residue_tests
desc: "Exact rational and affine controls for canonical carries, the complete (27,17) census rejecting independence, and the limits of the proposed repairs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T15:33:02Z
---

# research/g0_cycles/integer_root_arithmetic/residue_tests

Use the notation of [[theory/g0_cycles/L1140_nonnegative_carry_closure/_index|L1140]].
The elementary closure criterion is valid, and
[[theory/g0_cycles/L1141_uniform_dyadic_cycle_criterion/_index|L1141]] makes
it equivalent to integer closure under the recorded height input. Neither
result supplies the missing exclusion of primitive zero-carry words.

## Rational and affine controls

For the two rational controls the exact least residues and carries are:

| Word, starting point | Residues modulo 32 | Canonical carries |
| --- | --- | --- |
| 11100, 19/5 | (23,19,29,28,14) | (1,0,1,0,-1) |
| 11010, 23/5 | (11,1,18,25,22) | (1,-1,-1,1,0) |

Both have a negative carry, as L1140 requires for nonintegral words.
The 73-state [far-spacing witness](roots_and_repeats.md) has only 35
residues below \(M/2\) and 14 below \(M/4\). It passes the stated
pair-spacing relaxation while failing the exact integrality test.

For the \((ax+c)/2\) odd branch, define the analogous residues from
\(d=2^N-a^K\), numerator \(c\rho_a\), and carries
\((a^{w_i}r_i+cw_i-2r_{i+1})/2^N\). The actual integer controls give:

| Map and start | Canonical residues | Carries |
| --- | --- | --- |
| 3x-1, 5 | (5,7,2) | (0,2,-1) |
| 3x-1, 17 | (17,25,37,55,82,41,61,91,136,68,34) | all zero |
| 5x+1, 13 | (13,33,83,80,104,52,26) | (0,0,2,-1,0,0,0) |
| 5x+1, 17 | (17,43,108,54,27,68,34) | all zero |

The 3x-1 cycle through 17 has \(d=-139\); its forcing and conductor
both have the other sign. The positive-conductor, unit-forcing proof cannot
be copied unchanged. The 5x+1 cycle through 17 has positive conductor
and zero carries. An exclusion must use multiplier three in an additional
argument. A closure consumer by itself cannot exclude actual cycles.
An integer cycle may exceed its chosen modulus, as the other two controls
show, so integrality alone must not be equated to zero carries for arbitrary
maps or without a height bound.

The evidence also checks the trivial cycle, the negative 3x+1 cycle through
-17, and all 1419 nonzero binary necklaces of lengths 2 through 13.
This is finite counterexample testing; the elementary lemma has its own proof.

## The exact first census

For \((N,K)=(27,17)\), \(d=5077565\). Complete streaming enumeration
gives 312455 necklaces, all primitive, with independent weighted count
\(27\cdot312455=\binom{27}{17}=8436285\). No word has
\(d\mid\rho\). Let \(G\) count residues below \(M/4\).
The complete histogram and witnesses are retained in
`evidence/assets/census_27_17.json` and recomputed by the entry point.

| Quantity | Exact value |
| --- | --- |
| Maximum G | 22 |
| Necklaces with G at least 20 | 8 |
| Necklaces with G at least 22 | 1 |
| Good positions, summed over all phases | 2108510 |
| Adjacent pairs both good, summed over all phases | 832507 |
| Maximum count below M/2 | 25 |

The quarter-cut maximum is attained at
`001010111100110101100111111`; a half-cut maximum is attained at
`000111001110001111011111101`. Under the uniform distribution on all
necklaces and phases,

\[
 \Pr(\text{good})=\frac{2108510}{8436285},\qquad
 \Pr(\text{both adjacent good})=\frac{832507}{8436285}
       \ne\left(\frac{2108510}{8436285}\right)^2.
\]

Thus independence is false in this exact finite model. Also

\[
 \operatorname{Var}(G)=\frac{27378243582}{3905125081}
       \ne\frac{81}{16},
\]

where \(81/16\) is the variance of the proposed independent
\(\operatorname{Binomial}(27,1/4)\) model. A small heuristic expected
count of all-good words would not prove deterministic absence even if the
model were exact. What is missing is a uniform deterministic obstruction or
a rigorously bounded count below one, not a better fitted probability.

This census is not an asymptotic result or evidence for a universal tail
estimate. Increasing its parameter range does not supply the open input.

## Repairs and their exact limits

**Integer-root descent.** The local controls exclude only a relaxation of
the literal integer-root problem. A global prime-factor decrease or unit
certificate could escape them, but no such process is constructed.

**Height strips and repeated factors.** No proved implication turns a narrow
height strip into enough repeated ones to contradict RF. The
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118 locality obstruction]]
is limited to its specified local system. It does not prohibit a
closure-sensitive integer argument. Combining RF with
[[theory/g0_cycles/L135_difference_lattice_autocorrelation/_index|L135's
difference-lattice identities]] leaves its integer-specific ascent bound open.

**Conductor-scale counting.** The bounds
\(\log x_{\max}\le K\ln(3/2)+O(\log K)\) and
\(\log d\ge K\ln3-O(\log K)\) hold for the rational cycle of
every positive-conductor word as well. They do not supply integrality.
A Fourier expansion without a proved error bound does not exclude the
single small positive integral lift. No such estimate is given here.

**Binary extinction.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/_index|binary
carry-extinction route]] preserves the original gcd under its exact
coarsening and identifies extinction with integer recovery. Its forcing
changes during the process and the terminal object is zero; no smaller
nonzero cycle in the original unit-forcing class remains. Its proposed
primitive unit-forcing lower bound on extinction time is open. The recorded
extension to arbitrary common odd forcing, even after charging a fixed
multiple of the forcing height, is refuted by a primitive family. That
counterexample does not refute the original unit-forcing assertion.

The live mathematical question is still how to distinguish a zero-carry
primitive word from the trivial orbit. No tested repair here provides a
concrete next estimate or operation solving that question. This is a
broken link in the proposed proof, not a refutation of the target.
