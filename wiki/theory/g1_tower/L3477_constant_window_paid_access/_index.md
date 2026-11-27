---
name: theory/g1_tower/L3477_constant_window_paid_access
desc: Explicit two-component approximants have positive paid quadratic gain on constant binary contact windows, with arbitrary earlier prefixes and later bits.
tags: []
sources: []
id: L3477
statement: |
  Let delta_k be any binary sequence, D_k=sum_(i<k)delta_i,
  q=2^36/3^29, z=2^19/3^18, U=8/9, v=U^7, and
  h_k=q^binom(k,2) z^k U^D_k (1-U^(7k+delta_k+1)).
  Put H(Y)=sum_(k>=0)h_k Y^k. Suppose n>=1 and delta_k=epsilon
  for 2n<=k<5n, where epsilon is either zero or one. There are
  integral polynomials P,Q with degree Q=2n, degree P<4n,
  QH-P=O(Y^(5n)), and nonzero error e=Q(1)H_2(1)-P(1), such that
  v2(e)=414n^2-10n+3D_(2n)+9epsilon n and
  ||P||_1+||Q||_1<2*3^(261n^2-31n-1+2D_(2n)+4epsilon n).
  In particular v2(e)-log2(||P||_1+||Q||_1) is at least
  (414-261log2(3))n^2+(27log2(3)-4)n+log2(3)-1,
  with positive quadratic coefficient. The explicit Q also belongs
  to L3474's paid lattice: Q_j/W_j is integral for every j.
  The prefix before 2n and the bits from 5n onward are unrestricted.
  If such constant windows exist for unbounded n, H_2(1), and hence
  the compatible bank of L3473's whole binary-burst tape, is irrational.
  No such windows are asserted for every binary tape or arbitrary H1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3473, L3474]
created: 2026-10-28T02:45:00Z
updated: 2026-10-28T02:49:41Z
---

# theory/g1_tower/L3477_constant_window_paid_access

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3477_constant_window_paid_access/_proof|_proof]]: Two interleaved Gaussian root families give exact paid contacts, an all-tail nonvanishing guard and a uniform positive quadratic gain.

[[theory/g1_tower/L3477_constant_window_paid_access/evidence/_index|evidence/]]: Exact construction of paid constant-window approximants, full prefix costs, finite tail valuations and failed interior-bit mutations.

***

**Standing.** Author-recorded, tier 0. The all-order proof is in
[_proof.md](_proof.md). The exact finite checks are author evidence and
do not constitute independent verification.

**Dependency roles.**
[[theory/g1_tower/L3473_binary_burst_nonvanishing_coset/_index|L3473 supplies the complete binary source, its fixed bank and tail valuation comparisons]].
[[theory/g1_tower/L3474_binary_paid_volume/_index|L3474 supplies the fully paid coordinate lattice and coefficient-norm convention]];
its volume theorem and its open bad-class price are not used.

**Significance.** A constant contact window permits simultaneous cancellation
of the two Gaussian components. Every earlier source coefficient is retained
in P, and the nonvanishing argument allows every later bit. This gives a
cofinal supplier for tapes with arbitrarily large such windows, including
tapes that are not eventually constant.

**Scope.** All binary tapes in the statement are the formal positional-H1
tapes of L3473. An actual positive integer realization would provide one
fixed rational bank and is excluded when the stated windows recur. An
alternating binary tape has none of these windows, so positional H1 alone
does not provide the selector. The
[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/binary_burst_coset|general binary cost question]]
and the separate arbitrary-H1 supplier remain open. No claim about L527's
standing or logical strength follows from this restricted supplier.

**How to verify.** From the repository root run
`uv run --no-sync python wiki/theory/g1_tower/L3477_constant_window_paid_access/evidence/main.py`.
The full test constructs the complete integral pairs at n=1,2,4,8,12,
for both constant bits and three prefix patterns, with deterministic
arbitrary futures. It checks all contacts, paid divisibility, full norms,
finite error valuations and a contact-breaking interior mutation. The
all-tail and all-order conclusions are proved in the argument.

## Roadmap

The stated restricted supplier is proved at author standing. Quantitative
access for nonconstant contact windows and selection for arbitrary actual
H1 are separate open obligations on the linked research page.
