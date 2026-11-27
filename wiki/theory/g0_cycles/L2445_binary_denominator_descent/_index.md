---
name: theory/g0_cycles/L2445_binary_denominator_descent
desc: "A proposed nonbinary target for every positive-conductor binary word, preserving the complete source denominator."
tags: []
sources: []
id: L2445
statement: |
  For every word w on {1,2} of length K and sum A with K<A<2K
  and Delta=2^A-3^K>0, put
  N(w)=sum_(j=0)^(K-1) 3^(K-1-j)2^(sum_(i<j)w_i) and
  g=gcd(N(w),Delta). There exists a word t of K positive integers,
  with sum A and at least one letter at least three, for which
  g divides N(t), using the same numerator convention for t.
status: open
depends_on: []
created: 2026-10-27T15:17:26Z
updated: 2026-10-27T15:17:26Z
---

# theory/g0_cycles/L2445_binary_denominator_descent

[[theory/g0_cycles/_index|..]]

***

**Standing.** Open. Complete finite evidence through K=20 supplies
targets for all 206 gcd classes in 77 parameter cells, including those
represented by repeated words. It does not establish the universal
statement. The restriction A<2K excludes the counterexample w=(2,2)
to the unrestricted version: N(w)=Delta=7, while the two nonbinary
targets (1,3) and (3,1) have numerators five and eleven.

The [[research/g0_cycles/integral_return_folding/binary_descent|binary
target construction problem]] explains the ordinary descent consequence
and retains the full finite witness census. Since such a target has at
most A-K-1 exits, the
[[research/g0_cycles/integral_return_folding/global_folds|whole-word
denominator criterion]] would turn one primitive ordinary binary source
into a nontrivial ordinary target with fewer primitive exits. Nonbinary
sources remain outside this proposed supplier.

Run the complete finite check from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/integral_return_folding/evidence/binary_descent.py
```

## Roadmap

Construct the target for unbounded K, or find a denominator class with
no such target. Recursive binary splits and standard-pair determinant
identities are possible mechanisms, but no denominator-preserving
recursion is supplied. The finite witnesses are tests of a proposed
recursion, not its induction step.
