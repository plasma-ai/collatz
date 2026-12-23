---
name: theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns
desc: |
  For the mixed returns with t at least eleven, every
  ordinary cyclic coordinate exceeds 2^200. The period
  exceeds 2^158 and at least 222 letters expand. The
  argument allows arbitrary switching.
tags: []
sources: []
id: L14462
statement: |
  Let t_i>=11 be integers on a nonempty cyclic list of length
  m and suppose positive integers u_i satisfy
  u_(i+1)=3^t_i u_i/2^(t_i+8)+1/8 cyclically. Then every
  u_i>2^200, m>2^158 and at least 222 entries t_i are at
  least 14. For a least period, writing T=sum t_i, one has
  0<(T+8m)ln 2-T ln 3<2^(-169) and T>2^162.
  [map: mixed returns of L2760]
status: proved
tier: 0
depends_on:
  - L376
  - L2760
  - L2921
created: 2026-12-23T04:45:34Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns

[[theory/g0_cycles/shifted_gcd/_index|..]]

[[theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/_proof|_proof]]: Combine residues from both directions and count the
ternary residues again to bound the logarithmic correction.
Control the growth between expanding letters from the minimum.

[[theory/g0_cycles/shifted_gcd/L14462_two_sided_residues_for_mixed_returns/evidence/_index|evidence/]]: Construct the binary and ternary lists, enumerate small
positive lifts and test exact ordinary returns.

***

**The past and future of an integral mixed return together
exclude every coordinate through $2^{200}$.**

## Statement

For each integer $t\ge11$ put
$$
 R_t(u)=3^tu/2^{t+8}+1/8.
$$
Suppose $u_{i+1}=R_{t_i}(u_i)$ around a nonempty list of
$m$ positive integers with all $t_i\ge11$. Then
$$
 \min_i u_i>2^{200},\qquad m>2^{158},\qquad
 \#\{i:t_i\ge14\}\ge222.
$$
For a least period write $T=\sum_i t_i$. Then
$0<(T+8m)\ln2-T\ln3<2^{-169}$ and $T>2^{162}$.

## What it says

The backward recurrence fixes ternary digits. The forward
recurrence fixes binary digits. Combining the two lists
and testing six steps of the map from each candidate
gives the minimum. A count of the ternary residues alone
then bounds the total logarithmic correction. The count
of expanding letters holds for arbitrary runs of the
contracting letters $11,12,13$.

## What it does not give

The divisibility question in
[[theory/g0_cycles/shifted_gcd/L2761_mixed_return_nondivisibility/_index|L2761]]
remains open. The test requires ordinary integrality.
The rational controls in
[[theory/g0_cycles/shifted_gcd/L10114_uniform_floor_spacing_barrier/_index|L10114]]
satisfy much larger uniform floors and pair spacing.

## What was on file and what is new

[[theory/g0_cycles/shifted_gcd/L10106_two_sided_length_floor/_index|L10106]]
combines one previous letter with the current letter.
[[theory/g0_cycles/shifted_gcd/L10109_context_spacing/_index|L10109]]
counts binary residues, giving the period floor of
$992331170$ in
[[theory/g0_cycles/shifted_gcd/L10110_context_length_floor/_index|L10110]].
[[theory/g0_cycles/shifted_gcd/L10111_binary_context_floor/_index|L10111]]
uses the two letters $13,14$ to force $u>2^{154}$.
Here both residue lists use multiple letters on the full
alphabet. The resulting bounds apply also to the binary case.

**The search behind "new".** The search on 2026-12-23 covered
the claim ledger, the shifted gcd research index and its
context closure pages for mixed returns, expanding letters,
two-sided residues and the binary floor. The comparison
is internal. No literature search was made.

## Standing

Proved at tier 0. Working notes on mixed returns proposed
counting expanding letters by grouping intervening
contractions. The card author derived the residue test,
ternary estimate and bounds here and ran the checks.

**Dependency roles.** The tier 0
[[theory/g0_cycles/shifted_gcd/L2760_mixed_return_closure/_index|L2760]]
identifies the ordinary cycles with the divisibility test.
The elementary approximation in the
[[theory/g1_tower/L376_no_u1_return_pw/_proof|proof of L376, Lemma PW]]
at tier 1 is used only below its denominator cutoff.
The tier 0
[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921]]
bounds the logarithm at larger denominators.

## How to verify

Check both changes of modulus and the cyclic minimum
estimate in the [proof](_proof.md). The
[integer and rational checks](evidence/_index.md) cover the
small coordinates and the constants in the infinite estimates.

## Roadmap

Can simultaneous residue restrictions also force a lower
bound on the number of expanding letters proportional to $m$?
