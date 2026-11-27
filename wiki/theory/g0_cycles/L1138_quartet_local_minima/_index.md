---
name: theory/g0_cycles/L1138_quartet_local_minima
desc: >-
  An exact rational word has strict rejecting minima for normalized
  segment transport and unweighted two-phase exchange, while a positive
  four-sum certificate is reachable through a norm increase.
tags: []
sources: []
id: L1138
statement: >-
  Let Z be the word obtained from the canonical L1057 word asset by the
  zero-based disjoint swaps (155,147),(149,145),(185,135),(154,183),(184,173).
  For K=len(Z), A=sum(Z), m=#{i:Z_i>1}, D=2^A-3^K and
  x_i=(sum_(j<K)3^(K-1-j)2^(Z_i+...+Z_(i+j-1)))/D,
  Z is primitive with (A,K,m)=(485,306,110) and D>0.
  The quartet I=(156,157,169,170) has norm H between 1.707214 and 1.707215.
  Every nonidentity normalized transport of its four entries by
  independent cyclic displacements in [-24,24] strictly raises H, as
  does every replacement of one entry by a different phase.
  The quartet J=(12,61,84,303) has norm between 46.790056 and 46.790057,
  and every distinct multiset obtained by replacing at most two entries
  by arbitrary phases, repetitions allowed, strictly raises H.
  The quartet Q=(151,159,169,170) has norm between 0.00262698 and
  0.00262699. Replacing two entries takes I to Q and takes J to
  (12,84,169,170) to Q. Here H(z)=|z||z|_2|z|_3 and normalized
  transport is the exact positive smooth scaling defined below.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T21:38:00Z
updated: 2026-10-24T21:44:37Z
---

# theory/g0_cycles/L1138_quartet_local_minima

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1138_quartet_local_minima/_proof|_proof]]: Exact coverage of the normalized-transport and phase-exchange domains, their rejecting minima, and a nonmonotone escape with explicit scope.

[[theory/g0_cycles/L1138_quartet_local_minima/evidence/_index|evidence/]]: Complete exact reconstruction of two rejecting quartet minima, every stated transport and exchange, their escape paths and eight affine controls.

***

**Standing.** Author-recorded exact finite proof, tier 0. The statement
uses only integer and rational arithmetic. The
[proof and coverage argument](_proof.md) reduce its universal finite
move domains to complete enumerations. No independent review or Lean
warrant is claimed. The checker reconstructs all values from the
retained canonical asset; no private discovery output is required.

**Conventions.** The norm of a quartet is $H$ of the sum of its four
states, counting repetitions. Write $e_i=Z_i$; all phase indices are
cyclic modulo $K$.

**Normalized transport.**
For $h\ge0$ replace $x_i$ by

$$
\frac{2^{e_i+\cdots+e_{i+h-1}}}{3^h}x_{i+h}.
$$

For $h<0$ replace it by

$$
\frac{3^{-h}}{2^{e_{i+h}+\cdots+e_{i-1}}}x_{i+h}.
$$

The empty segment has weight one. These are normalized by the
coefficient of the original state, and retain every additive forcing
term. They differ from an unweighted phase replacement. The exact
word asset is
`wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`.

**Conditional consequence for the whole-cycle route.**
[[theory/g0_cycles/L1136_unit_offset_pair_supplier/_refutation|The all-weight argument for this same word]]
supplies the absence of every weighted-pair or literal-unit affine
certificate, conditional on its published Bugeaud–Laurent and Matveev
estimates. Consuming that refutation, not its false universal supplier,
places the present local minima inside the intended joint-failure
domain. This consequence inherits those source premises; the finite
statement above does not need them. The positive-four-sum supplier
itself and L526 remain open. This is a rational word, not an integer
cycle, and no integer-only descent theorem is refuted.

The first quartet also satisfies the hypotheses of
[[theory/g0_cycles/L1137_quartet_forcing_barrier/_index|the source-free one-step forcing obstruction]].
That contextual application explains a structural part of the failure;
the finite proof here does not depend on it.

## Evidence

From the repository root, run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1138_quartet_local_minima/evidence/main.py
```

The default and `--quick` both check the full stated domains, normally
in tens of seconds. They cover all 5,764,800 nonidentity normalized
transports, 1,220 one-phase replacements and 279,380 distinct two-phase
neighbors, the displayed escapes, and eight affine cycle controls.
The [evidence page](evidence/_index.md) states the exact limits.

## Roadmap

The stated finite obstructions and paths are complete at author
standing. The
[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|uniform selection route]]
needs a different proved invariant or an integer-only construction.
An unspecified nonmonotone path merely restates the existence of a
certificate; no optimal escape barrier or uniform bound is asserted.
