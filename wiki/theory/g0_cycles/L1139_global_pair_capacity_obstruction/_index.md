---
name: theory/g0_cycles/L1139_global_pair_capacity_obstruction
desc: >-
  Reciprocal-height bounds obstruct global pair-support majority, and an
  exact rational cycle word defeats its positive smooth-weight repair
  at every smooth modulus and every complementary height cut.
tags: []
sources: []
id: L1139
statement: >-
  For a positive accelerated 3x+1 word with K letters, A total exponent,
  D=2^A-3^K>0 and all rational states x_i>=1, let B_M(h) be the residues
  modulo M of unweighted pair sums below h, and B^w_M(h) the residues of
  pair sums below h from {2^u3^v*x_i:u,v>=0}. Repetitions are allowed.
  For every positive 2,3-smooth integer M and 0<h<M, with g=M/gcd(M,2),
  (|B_M(h)|+|B_M(M-h)|)/g < 2(K+1)D/3^K and
  (|B^w_M(h)|+|B^w_M(M-h)|)/M < (1764K+75)D/(25*3^K).
  The five-swap word Z defined below has (A,K,m)=(485,306,110) and
  satisfies |B^w_M(h)|+|B^w_M(M-h)|<M at every such M and h,
  although x_151+x_159+x_169+x_170 has 2,3-norm below one.
status: proved
tier: 0
depends_on: []
created: 2026-10-24T23:04:00Z
updated: 2026-10-24T23:08:21Z
---

# theory/g0_cycles/L1139_global_pair_capacity_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1139_global_pair_capacity_obstruction/_proof|_proof]]: Exact cycle-product bounds, summable smooth-weight pair kernels, complete bounded-height counts and a dyadic analytic tail prove the global support-capacity obstruction.

[[theory/g0_cycles/L1139_global_pair_capacity_obstruction/evidence/_index|evidence/]]: Direct rotated-sum reconstruction, complete smooth-weight pair counts, exact tail constants and signed affine controls for the capacity bound.

***

**Standing.** Author-recorded, tier 0. The general inequalities have
an elementary analytic proof. The assertion for the specified word
combines complete exact finite counts with an analytic infinite tail.
No independent review or Lean warrant is claimed. Its proof and inputs
require no private files or imported logarithm estimates.

**Definitions.** For a word $e_i\ge1$, with indices modulo $K$, set

$$
\rho_i=\sum_{j=0}^{K-1}3^{K-1-j}2^{e_i+\cdots+e_{i+j-1}},
\qquad x_i=\rho_i/D.
$$

The term with $j=0$ has empty exponent sum. All $\rho_i,D$ are
prime to six, so their residues modulo every smooth $M$ are defined.
Pair supports are sets of residues, even when different labelled pairs
give the same value or residue. The positive smooth-weight point pool
is infinite, but only finitely many of its points occur below a fixed
height. Define $H(z)=|z||z|_2|z|_3$ for $z\ne0$.

The word $Z$ is the canonical valuation list at
`wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json`
with the disjoint zero-based swaps

$$
(155,147),\ (149,145),\ (185,135),\ (154,183),\ (184,173).
$$

It is primitive, has $x_{\min}>2048$, and has $m=110$ letters
greater than one. The surviving quartet has norm strictly between
0.00262698 and 0.00262699.

**Consequence for the proposed supplier.** If the unweighted support
sum exceeded $g$, reflection in its ambient subgroup would force a
positive quartet of norm below one. The weighted support sum exceeding
$M$ would similarly force a positive smooth-weighted quartet. Neither
capacity criterion can hold on $Z$, even with asymmetric cuts and
unbounded positive smooth coefficients. This refutes those sufficient
counting rules, not the existence of a certificate: the displayed
quartet already certifies.

[[theory/g0_cycles/L1136_unit_offset_pair_supplier/_refutation|The all-weight pair and literal-offset absence proof for Z]]
places this failure in the joint P/U-free domain under its published
Bugeaud–Laurent and Matveev premises. That contextual implication retains
those qualifications; the capacity theorem itself is source-free.
The unweighted bound also obstructs every word in the entire $(485,306)$
cell whose states are at least one. The weighted cell bound is below
one for $(A,K)=(301994,190537)$, without any claim that this second
cell contains a P/U-free word.

## Evidence

The [proof](_proof.md) supplies the reduction to the finite counts and
the infinite tail. Run:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1139_global_pair_capacity_obstruction/evidence/main.py
```

The default and `--quick` both reconstruct the exact input, enumerate
all smooth moduli through $2^{32}$ and all contributing weights, and
check the tail constants and eight actual affine cycle controls.
The [evidence page](evidence/_index.md) gives coverage and limitations.

## Roadmap

The stated counting obstruction is complete at author standing.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/complementary_transfer/_index|The whole-cycle certificate route]]
still needs an arithmetic match or an integer-only operation. Selecting
a smaller residue-conditioned family with a justified ambient set is
outside this theorem; no such selector is constructed. No uniform
bound on the number of blocks or exclusion of integer cycles follows.
