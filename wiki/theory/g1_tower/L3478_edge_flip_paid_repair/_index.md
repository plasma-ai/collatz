---
name: theory/g1_tower/L3478_edge_flip_paid_repair
desc: One edge bit makes the unique double-contact pair too expensive at every order at least two; a shorter constant-window pair restores a positive paid quadratic gain.
tags: []
sources: []
id: L3478
statement: |
  Use L3473's binary source h_k=q^binom(k,2) z^k U^D_k
  (1-U^(7k+delta_k+1)), where q=2^36/3^29, z=2^19/3^18,
  U=8/9 and D_k=sum_(i<k)delta_i. Let n>=2, delta_(2n)=1,
  and delta_k=0 for 2n<k<5n. The bits before 2n and from 5n
  onward are unrestricted. Put d0=D_(2n), H=sum_k h_k Y^k,
  a_k=q^binom(k,2) z^k U^D_k, b_k=a_k-h_k,
  A(Y)=sum_k a_k Y^k and C(Y)=sum_k b_k Y^k.
  The rational Q of degree at most 2n for which both QA and QC
  have zero coefficients at 4n,...,5n-1 form one line.
  Its primitive integral pair P=(QH)_<4n,Q has nonzero error e,
  v2(e)=E=414n^2-10n+3d0+3, and coefficient norm greater than
  3^B/4>2^E, where B=290n^2-46n-1+2d0. It is fully paid in
  L3474's coordinates and has full coefficient content one.
  Nevertheless there are integral P_hat,Q_hat with degree Q_hat=2n-2,
  degree P_hat<4n, Q_hat H-P_hat=O(Y^(5n-1)), nonzero error
  e_hat, v2(e_hat)=414n^2-118n-1+3d0, and coefficient norm
  less than 2*3^(261n^2-89n+15+2d0). With L=log2(3), their
  paid gain is greater than
  (414-261L)n^2+(85L-112)n-15L-2>0 and tends to infinity.
  Unbounded such windows in one tape imply irrational H_2(1).
  No window selector for arbitrary binary tapes or H1 is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3473, L3474, L3477]
created: 2026-10-28T03:25:11Z
updated: 2026-10-28T03:42:12Z
---

# theory/g1_tower/L3478_edge_flip_paid_repair

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3478_edge_flip_paid_repair/_proof|_proof]]: A factored rank-one contact update gives the exact expensive primitive pair; shifting the constant-window order supplies a fully paid repair.

[[theory/g1_tower/L3478_edge_flip_paid_repair/evidence/_index|evidence/]]: Exact complete polynomial pairs test the edge-flip obstruction and its shorter-window repair, including primitive content, paid norms and error signs.

***

**Standing.** Author-recorded, tier 0. The all-order argument is in
[_proof.md](_proof.md); finite checks are not independent verification.

**Dependency roles.**
[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_index|L3473 supplies the complete binary source and its real and dyadic bounds]].
[[theory/g1_tower/L3474_binary_paid_volume/_index|L3474 supplies the paid coordinate convention]].
[[theory/g1_tower/L3477_constant_window_paid_access/_index|L3477 supplies the two-root construction]],
whose contact start and order are separated in the proof here.

**Consequence.** A rank-one change to one component's contact matrix can
raise the necessary clearing exponent by a quadratic amount. The failure
applies to simultaneous cancellation of both components. Keeping the actual
source and shortening the window gives a different, successful pair. Neither
the obstruction nor its repair prices the general nonconstant contact lattice.

The unrestricted prefix stays in P and contributes to both displayed
budgets. Every irrationality comparison uses one fixed rational bank. Formal
binary tapes or moving rational realizers do not replace an actual orbit of
one positive integer. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/binary_burst_coset|general binary price and arbitrary-H1 selector]]
remain open.

**How to verify.** From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3478_edge_flip_paid_repair/evidence/main.py`.
The default check constructs both complete pairs at n=1,2,4,8,12, for
zero, one and mixed prefixes and mixed futures. Order one tests the
obstruction's endpoint exception; the repaired pair starts at order two.
It checks exact contacts, coordinate divisibility, full content, complete
norms, first and later error valuations, and both component-error signs.
The infinite conclusions come from the proof.

## Roadmap

The stated edge-change obstruction and shorter-window repair are proved at
author standing. A cofinal price estimate for nonconstant contact windows
and selection for arbitrary actual H1 remain separate open obligations on
the linked research page.
