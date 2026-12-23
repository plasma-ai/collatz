---
name: theory/models_computation/L14498_class_transposition_transitivity/evidence
desc: |
  Exact unit groups, projected guards, progression partitions
  and transfer identities for the two transitivity constructions.
tags: []
sources: []
created: 2026-12-23T07:13:43Z
updated: 2026-12-23T07:13:43Z
---

# theory/models_computation/L14498_class_transposition_transitivity/evidence

[[theory/models_computation/L14498_class_transposition_transitivity/_index|..]]

[[theory/models_computation/L14498_class_transposition_transitivity/evidence/main.py|main.py]]: Rebuild the fixed domains and check the local transitions.

***

Run from the repository root.

```sh
uv run --no-sync python wiki/theory/models_computation/L14498_class_transposition_transitivity/evidence/main.py
uv run --no-sync python wiki/theory/models_computation/L14498_class_transposition_transitivity/evidence/main.py --quick
```

Both modes use exact integers and fractions, the standard library
and the repository harness. Each takes about a second or less.

In a full replay the program printed `ALL CHECKS PASS (24 checks)`
in 0.4 seconds.

The quick run performs 16 checks. It closes the residues of one
under multiplication by three and five for all eight moduli,
checks the 32 positivity patterns in [Section 3](../_proof.md),
and builds the eleven swaps at $(T,d,J,k)=(2,3,1,1)$.

In Section 4 the sources are independent of the transfer increments.
For the 67 sources besides the pairing, pairwise disjointness
follows by testing the difference of residues modulo the gcd of
each pair of moduli. Their reciprocal moduli sum to $1/2$.
All sources are even and periodic, so this covers every even
integer. The run also follows the zero-exponent paths at cofactor
one, checks the two-prime restriction and excludes pairing pieces.

For the transfer calculation use three free positive integers
$(h,c,w)$ in place of $(7^{T-1},C_0,W)$. At each nonterminating
exit with input $a=pz+r$, compare $r'+lz$ with the stated
multiple of $a$ by checking both coefficients after clearing
denominators. These comparisons are affine in $(h,c,w)$.
The quick run uses $(7,84,35)$. Full mode adds $(49,84,35)$,
$(7,336,35)$ and $(7,84,70)$, giving four affinely independent
points. The values of $w$ are test increments. The proof
substitutes $W=5^G7^k$ without expanding the resulting moduli.

Full mode performs 24 checks in total. It also compares the
eleven swaps at $k=1,2$ and checks that changing $w$ from 35
to 70 changes targets only at sources $232$ modulo 512 and
$90$ modulo 96. The [proof](../_proof.md) supplies the general
parameter dependence, termination argument and hardness reduction.
