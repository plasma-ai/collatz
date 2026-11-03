---
name: theory/g0_cycles/L974_binary_unit_ternary_kernel
desc: >-
  L974: the binary kernel of a shortcut-invariant function is exactly
  the function together with its ternary restrictions at unit residues.
  Every unit restriction has a literal inverse construction of at most
  four shortcut steps per odd step. This gives no kernel finiteness.
tags: []
sources: []
id: L974
statement: >-
  Let f be a function from the nonnegative integers to any set, with
  f(2n)=f(n) and f(2n+1)=f(3n+2) for every n>=0. Let K_2(f) be the
  set of functions n -> f(2^a n+s), a>=0, 0<=s<2^a, and let U_3(f)
  be the set of functions n -> f(3^k n+r), k>=1, 0<r<3^k, 3 not
  dividing r. Then K_2(f)={f} union U_3(f). For each such k,r there
  exist a binary word w of length A with exactly k ones and an integer
  0<s<2^A, with k<=A<=4k, such that every s+2^A n, n>=0, has actual
  shortcut word w and T^A(s+2^A n)=r+3^k n. The family U_3(f) is
  closed under g(n) -> g(bn+d) for b=2,3 and 0<=d<b. Consequently,
  if K_2(f) is finite, every member of U_3(f) has finite binary and
  ternary kernels, each contained in U_3(f). More precisely, if e>=1,
  0<c<3^e and 3 does not divide c, the binary kernel of
  n -> f(3^e n+c) consists exactly of all unit ternary restrictions
  at levels k>=e. Its finiteness is equivalent to finiteness of
  K_2(f). No finiteness is asserted.
status: proved
tier: 0
lean: Collatz.L974.claim
depends_on: []
created: 2026-10-21T22:52:30Z
updated: 2026-10-21T22:52:30Z
---

# theory/g0_cycles/L974_binary_unit_ternary_kernel

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/_proof|_proof]]: Binary digit normalization and positive inverse words give both inclusions of the exact kernel identity; the same formulas prove closure of the unit restrictions in both bases.

[[theory/g0_cycles/L974_binary_unit_ternary_kernel/evidence/_index|evidence/]]: Exact finite tests of binary normalization, all unit ternary restrictions through depth six, positive inverse words, literal clocks, and closure in both bases. No kernel finiteness is inferred.

***

**Significance.** The exact inverse construction identifies which ternary
restrictions already occur in a binary kernel. It supplies the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/periodic_coalescence/basin_kernel|basin-kernel sketch's transfer between bases]],
while leaving its finite-family construction unproved. In particular,
`g(n)=f(3n+2)` would have both finite kernels if `f` had finite binary
kernel. This claim imports no automatic-sequence rigidity theorem.
Even a single unit state at a cycle phase generates every sufficiently
high unit restriction; proving its finite kernel does not avoid the
global existence obligation.

**Conventions.** `T(x)=x/2` for even positive integers and
`T(x)=(3x+1)/2` for odd positive integers. Its extension `T(0)=0`
is used only to describe restrictions with zero constant term. The
value `f(0)` is unrestricted by the hypotheses. Set equalities in the
statement are equalities of functions on all nonnegative integers,
not counts of affine expressions.

**Standing.** Proved by Plasma AI at author tier 0. The
[_proof.md](_proof.md) gives the uniform argument; the
[[theory/g0_cycles/L974_binary_unit_ternary_kernel/evidence/_index|local evidence]]
checks literal parities, endpoint coefficients and finite controls.
The declaration named in the `lean:` field, `Collatz.L974.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
are retained (no report, grade or decision record naming its subject
date, paths, scope and verdict), and no independent review is
asserted, so the card is author-recorded (tier 0).

## Roadmap

The stated transfer is complete. Finiteness of the actual cycle basin's
kernel remains an open obligation of the linked research sketch.
