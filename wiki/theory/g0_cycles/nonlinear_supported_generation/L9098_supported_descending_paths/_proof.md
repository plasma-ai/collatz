---
name: theory/g0_cycles/nonlinear_supported_generation/L9098_supported_descending_paths/_proof
desc: "Proof and exact scope of L9098."
tags: []
sources: []
created: 2026-10-28T09:28:51Z
updated: 2026-10-28T09:28:51Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9098_supported_descending_paths/_proof

***

The exact inputs, including every source state and exponent, are
`scaled_path.json` and `rounded_path.json` under the
[[research/g0_cycles/nonlinear_supported_generation/residue_transfers/evidence/_index|residue-transfer evidence]].
The scaled source starts at
4468754821484433109626554590170237508997300677 and ends with

$$
3127,4691,7037,2639,3959,5939,8909.
$$

The rounded source starts at
315658554257739226987766878987481524777650277949918818562375157077
and ends with

$$
16183,24275,36413,13655,20483,30725,5761.
$$

The assets define the entire fixed paths before any support test. Their
extra initial rows are ordinary predecessors, each larger than its
successor. Thus their minima are respectively 2639 and 5761. They were
found by selecting inverse ancestors divisible by missing target primes;
no general inverse-tree selection theorem is used. The verification
reconstructs every row directly and never runs the discovery search.

The six target rows in the statement have words
$(1,1,1,1,1,3)$ and $(2,2,2,1,3,1)$. The checker verifies all
source and target states are positive odd integers prime to 3 and every
row has exactly its stated exponent. It factors only the small target
states and checks that each target prime divides at least one fixed source
state. This pays every literal factor $3n$ and $3n+1=2^a n'$ on
the frozen support. Each generated row has occupation one.

For the scaled example, the final source word is U1, the target starts
at $35\cdot3127/59=1855$, and the two products both equal
$38656/38637$. They each contain six rows and exponent sum 8.
For the rounded example, the final source word is U4, its boundary
residues are 54 and 86, and the target starts at
$(35\cdot16183+54)/59=9601$. Both exponent sums are 11, but

$$
\prod\rho(3n)_{\rm source}=\frac{11798528}{11797407},\qquad
\prod\rho(3n)_{\rm target}=\frac{7002112}{6999129},\qquad
\frac{\text{target product}}{\text{source product}}
=\frac{55329677}{55311361}
=\frac{3419\cdot16183}{9601\cdot5761}.
$$

Here $\rho(t)=(t+1)/t$. The correction is retained as an actual supported
endpoint ratio. It has zero valuations at 2 and 3 because all four states
are odd and prime to 3. Equal counts do not justify discarding this
correction or claiming a conservative old-ratio expression.

For the full rank calculation, the assets supply pairwise coprime bases
$B_1,\ldots,B_s>1$. The checker verifies pairwise coprimality and
reconstructs 2,3 and every source and target state as a product of their
nonnegative powers. The row coordinate is

$$
a\,v(2)-v(3)+v(n')-v(n).
$$

These are coordinates in multiplicatively independent integers, so exact
rational elimination computes the full prime-valuation rank even when
a large basis has not been factored. A nonsquare $B_i$ has a nonzero
quadratic class independent of all other bases: its odd prime valuations
occur in a disjoint support. A square basis contributes zero. Reducing
these coordinates modulo 2 therefore computes the full quadratic span.
The deterministic checker gives ranks (35,40) and (46,52), and each of
the six individual target classes escapes the corresponding whole source
span. These are dictionary ranks, not ranks of occupied cycles.

The first target minimum is 1855 and the second 2279, below their entire
source-path minima. Nevertheless determinism forces

$$
3\cdot5285+1=16\cdot991,\qquad
3\cdot3419+1=2\cdot5129,\qquad5129=23\cdot223.
$$

The indicated successor primes divide no state of the corresponding
fixed source path. Any ordinary cycle containing those target rows must
include that successor, so cannot stay on the fixed support.

These examples establish simultaneous literal acceptance, full support,
class escape and true global **path** minimum decrease. An existing
cycle has a fixed predecessor on that cycle; selecting a different
inverse ancestor cannot supply a prime on its frozen support. No cyclic
source or cyclic donor assertion follows from these witnesses.
