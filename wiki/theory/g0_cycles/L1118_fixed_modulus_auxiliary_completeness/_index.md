---
name: theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness
desc: "A short homogeneous row system gives an explicit fixed-modulus auxiliary bound, complete for nonintegral positive cyclic words under the qualified effective measure."
tags: []
sources: []
id: L1118
statement: |
  Let w have length N>=2 and positive weight K, let m>=3 be odd,
  f in {-1,1}, D=2^N-m^K, and x_i=rho_i/D=n_i/q its signed cyclic
  phases in common lowest terms, q>0. Put A=max_i abs(n_i), X=A/q.
  Take the even rows of L, (Lz)_i=2z_(i+1)-m^(w_i)z_i, and the
  consecutive differences of its odd rows, ordered by their indices.
  Let Sigma be the sum of their l1 norms; Sigma<=3(N-K)+2(m+2)(K-1).
  For every dyadic M>=1 an explicit integer vector c satisfies
  c.n=M and norm_1(c)*X/M<=1/q+Sigma*X/(2M). Every vector with
  c.rho nonzero and divisible by M has norm_1(c)*X/M>=1/q. Specialize to
  m=3, f=1, N>=3, N<2K, D>0, a primitive word, and
  M=2^(N+J), J=ceil(log2(floor((3/2)^K))). Then an integer vector c
  with c.rho nonzero and divisible by M and norm_1(c)*X<M exists if and only if q>1:
  unconditionally when N<400 or D>=30N, and for all such cells
  using L328's published-source-qualified effective measure.
status: proved
tier: 0
depends_on: [L1113, L328]
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T23:14:49Z
---

# theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/_proof|_proof]]: Round within a short homogeneous row system to obtain an explicit nonzero modular auxiliary, then bound its error at the transfer modulus.

[[theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/evidence/_index|evidence/]]: Exact coefficient construction, cell inequalities, exceptional words and literal signed controls for L1118.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
rounding construction and its cell estimate. No independent review or
Lean warrant is claimed. The all-cell corollary retains L328's source
qualification: the published Rhin proposition is claims checked, its
proof unverified. The finite-cell corollary and the sufficient condition
on D do not require that source.

**Dependency roles.**
[[theory/g0_cycles/L1113_auxiliary_height_criterion/_index|L1113 supplies
the reduced-denominator lattice and the lower bound on auxiliary size]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies only
the effective separation of powers used for the uniform cell tail]].

This replaces an unrestricted-modulus limit by an explicit error bound
at the transfer modulus. It does not establish q>1. A proof of the
uniform construction on the nonseparated class remains a proof of the
cycle-exclusion target, as the
[[research/g0_cycles/phase_sensitive_cycle_counting/fixed_modulus|fixed-modulus
analysis explains]]. Completeness of the certificate system does not
preclude such a constructive proof.

## Evidence

From the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1118_fixed_modulus_auxiliary_completeness/evidence/main.py
```

The evidence checks 10,348 parameter cells below N=400, every indexed
primitive word in the two exceptional cells, exact tail arithmetic,
the two specified phase exceptions, seven retained long words, two
decorated-family instances, and six literal controls. It uses exact
integers and fractions, takes seconds, and reads no cached output.
The universal rounding argument is proved in prose; finite tests are
not its substitute.

## Roadmap

The stated rate and qualified completeness are proved. The remaining
research task is to derive strictness without assuming q>1 on the
class with no separating pair. The theorem does not solve L526.
