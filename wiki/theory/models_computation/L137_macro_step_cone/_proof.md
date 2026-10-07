---
name: theory/models_computation/L137_macro_step_cone/_proof
desc: |
  Proof of L137 (macro-step cone): membership and the (V)
  normalization, the MS canonicity normalization re-derived for the
  weak/strict row split (N1-N4), the exact sub-cone encoding and
  the exactness claim (LP satisfiable over Q iff MS-Aff(M, M')
  nonempty), the grid decision (30 cells by Farkas dual, the j%16
  pair by theorem), the two hand-checkable minimal cores, and the
  post-mortem: why the weak relaxation buys nothing for affine
  geometry.
tags: []
sources: []
created: 2026-07-23T17:55:00Z
updated: 2026-10-07T19:49:02Z
---

# theory/models_computation/L137_macro_step_cone/_proof

[[theory/models_computation/L137_macro_step_cone/_index|..]]

***

Notation as in the statement: canonical states (S, i, j) with i the
a-count and j the pair-count, sub-rows T1-T7 with weak rows T1, T2,
T3, T4, T6 and strict rows T5, T7 (naming pinned on
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]),
systems D and D'.

## Membership and the (V) normalization

A member Phi of MS-Aff(M, M') has rational coefficients with a
common denominator N, and (V) puts its image in (1/N) Z_{>=0},
which is well-founded; (W) and (S) are the macro-step conditions.
So members are genuine MS certificates, hence (by the soundness of
the tag-system layer,
[[theory/models_computation/L17_tag_system_equivalence/_index|L17]])
Collatz monovariants.

Conversely, condition (V) loses no generality for the existence
question: any per-shape-affine keyed map that is an MS certificate
into some well-founded order has image bounded below — an image in
Q unbounded below contains an infinite strictly descending
sequence — and adding the bound's absolute value to every alpha is
a shift that changes no difference, so (W)/(S) survive and (V) is
achieved. Deciding the (V)-normalized class therefore decides the
shape class.

## Canonicity normalization for the weak/strict split

The per-step normalization rescales every row to margin 1; that
argument must be restated when weak rows carry no margin. Fix a
member Phi of MS-Aff(M, M').

- (N1) Slopes are forced nonnegative. Fix a key k = (S, r, r').
  The canonical states carrying k have i ranging over an infinite
  arithmetic progression at any fixed admissible j, and vice versa.
  If beta[k] < 0 then (V) fails for large i in the progression;
  likewise gamma[k] < 0 fails (V) for large j. So all beta, gamma
  >= 0, for every member, before any renormalization.
- (N2) Alphas nonnegative WLOG. Let C be the maximum over keys of
  max(0, -alpha[k]) and add C to every alpha. Every state value
  rises by exactly C, so the differences in (W)/(S) are unchanged
  and (V) is preserved. The shift must be global — one C for all
  keys — precisely so pre- and post-values of every row shift
  equally.
- (N3) A uniform margin at strict rows is automatic. Each strict
  row, split into its finitely many key sub-cones (below), has
  decrease form delta(t, s) = d0 + du t + dv s affine over the
  integer cone t, s >= 0. Positivity of delta on the cone forces
  du, dv >= 0 (else delta tends to minus infinity) and
  d0 = delta(0, 0) > 0; the minimum of d0 over the finitely many
  strict sub-cones is a positive uniform margin. None is assumed.
- (N4) Margin 1 and integer values WLOG. Multiply all coefficients
  by their common denominator N >= 1: (V), (W), (N1), (N2) are
  preserved, and each strict sub-cone corner N d0 is a positive
  integer, hence >= 1. Values now lie in Z_{>=0}.

So MS-Aff(M, M') is nonempty iff it has a member with all
coefficients rational and nonnegative, weak rows non-increasing,
and strict rows decreasing with margin >= 1. That normal form is
what the cone system encodes.

## The exact encoding

Variables: alpha, beta, gamma per key (S, r mod M, r' mod M') —
3 x 3 x M x M' variables, a key index dropping when its modulus
is 1. Constraints, per stepping sub-row:

- Each row carries its guard region as an exact cone
  parametrization: i and j are affine in cone variables u, v >= 0
  covering the guard exactly (T1: i = u + 3 covers i >= 3; T6:
  j = v + 1 covers j >= 1; and so on per the tables). The tables
  are validated against word-level 2-tag simulation before use.
- When a key needs a residue of a parameter that varies with u
  (resp. v), the cone is split by the exact substitution
  u = M t + off for off in {0, ..., M-1} (resp. v = M' s + off): a
  bijection between the original integer cone and the disjoint
  sub-cones, after which the pre- and post-state residues are
  constants of the sub-row — the residue of c + cu (M t + off)
  mod M is (c + cu off) mod M, independent of t. No approximation
  enters.
- On each (sub-)row, Phi(pre) - Phi(post) is affine in (t, s) with
  coefficients linear in the measure variables; nonnegativity over
  the integer cone is equivalent to: t-coefficient >= 0,
  s-coefficient >= 0, corner >= margin, with margin 1 on strict
  rows and margin 0 on weak rows. The margin split is the only
  difference from the per-step systems.
- Nonnegativity of every coefficient (the (N1)/(N2) normal form),
  as explicit rows.

**Exactness claim.** The system is satisfiable over Q iff
MS-Aff(M, M') is nonempty. Forward: a solution has nonnegative
coefficients, so (V) holds on every canonical state; the sub-cone
constraints reproduce (W)/(S) over every actual step because the
canonical table is the step relation on the invariant language
([[theory/models_computation/L18_regular_over_approximation/_index|L18]],
re-validated in-run against the word simulators) and the sub-cones
partition each guard region exactly; strict rows get margin
1 > 0; values lie in Q_{>=0} with a common denominator, so the
image is well-founded and the solution is a member. Converse:
(N1)-(N4) turn any member into a solution. QED.

Feasibility of each cell is decided by exact Phase-I simplex over
rational arithmetic (Bland's rule, terminating, no floats). Every
UNSAT emits a Farkas dual y >= 0 with y^T A <= 0 and y^T b > 0 for
the system {A x >= b, x >= 0}: any feasible x >= 0 would give
0 < y^T b <= y^T A x <= 0, so the dual is a standalone
infeasibility proof, checkable with no simplex.

## The decision

Modes: affine; i%M for M in {2, 3, 4, 6, 8, 12, 16}; j%M' for M'
in {2, 3, 4, 6, 8, 12, 16}; joint (i%2, j%2). Systems: D and D'.
Sixteen modes by two systems is 32 cells.

**Every cell is UNSAT — MS-Aff(M, M') is empty throughout the grid.** Thirty
cells carry an exact Farkas dual each, committed under `evidence/assets/certs/`
and re-verified with provenance by `evidence/main.py`. The two j%16 cells (D and
D') are decided by theorem, not by LP. For D: the boundary trajectory of any
MS-Aff(M, M') member is per-residue affine in n (on pure-a states the parameters
are determined by n through the encoding), and by
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]] Corollary S no
per-residue-affine map strictly descends along the shortcut map T; by
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]'s localization
an MS certificate's boundary trajectory must strictly descend along T. For D'
the boundary return map is T', not T; that cell is decided outright by
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]'s COROLLARY (D'
mirror) — MS(D') is empty — as the next paragraph records. So MS-Aff(1, 16) is
empty for both systems. No direct LP dual for the pair is among the committed
certificates; the reviewer's direct duals for both cells, retained under
`evidence/verify/`, corroborate but are not the decision of record (see the
[[research/models_computation/macro_step_cone_l137/doors/jmod16_direct_duals/_index|jmod16_direct_duals]]
door).

The D' half doubles as a harness gate: MS(D') is empty outright
([[theory/models_computation/L138_ms_localization_theorem/_index|L138]],
D' corollary — the E(5) cycle), so with exactness a D'-side SAT
would convict the harness, which hard-aborts on it. UNSAT
everywhere on D' is required and observed. The emptiness decisions
on D' do not lean on the D' table being exactly the step relation:
a spurious-row defect would make the encoded system a relaxation,
and UNSAT of a relaxation still yields emptiness; the evidence
additionally re-validates the D' table against word simulation.

## Minimal cores and hand chains

Greedy deletion filtering (relative to coefficient nonnegativity)
reduces the affine cells to four corner constraints each.

D, plain affine — the odd-segment growth loop (write a/b/g for
alpha/beta/gamma, subscripted by shape):
the T1 corner 2 b1 - g1 >= 0, the T3 corner
a1 + b1 + g1 - a3 - g3 >= 0, the T6 corner g3 - 3 b3 >= 0, and the
T7 corner a3 + b3 - a1 - 3 b1 >= 1. Chain: T7 + T3 give
b3 + g1 >= 2 b1 + 1 + g3; with T1, b3 >= 1 + g3; with T6,
b3 >= 1 + 3 b3, so b3 <= -1/2 — contradicting b3 >= 0. Summed as
an explicit dual: (T1 + T3 + T6 + T7 corners) + 2 (b3 >= 0) has
zero coefficient on every variable and right-hand side 1, i.e.
0 >= 1. Four lines, hand-checkable; `evidence/main.py` re-executes
it exactly.

D', plain affine — the even-branch loop: the T2 corner
a1 + 2 b1 - a2 - g2 >= 0 and the T5 corner
a2 + g2 - a1 - 3 b1 >= 1 sum to -b1 >= 1, contradicting b1 >= 0;
as a dual, (T2 + T5 corners) + (b1 >= 0) is 0 >= 1. The failure
geometry mirrors D's: D grows in the c-phase (T6: i -> i + 3), D'
in the S2 phase (T5: i -> i + 3) — the T4/T6 increment swap is
where the 3n+1 versus 3n-1 sign duty enters the tables, and both
sides are empty with sign-appropriate cores.

The i%2 core threads the same D loop through the parity banks
(T6's i -> i + 3 flips the bank mid-loop), with margins now only at
T7 — the welding geometry of the per-step kills, surviving the
weak relaxation.

## Post-mortem: why the weak relaxation buys nothing

The per-step kills never depended on interior margins; they are the
affine geometry of the growth loops. On D: T7's single margin-1
payment per odd segment must be funded by beta[S3]; T6's weak
non-increase already forces gamma[S3] >= 3 beta[S3] (one pair pays
for three a's — the 3x growth), and the weak T1/T3 legs cap what
the S1 side can return (2 beta[S1] >= gamma[S1]). Around the loop
the ledger nets beta[S3] >= 1 + 3 beta[S3], infeasible for
nonnegative coefficients. Weakening interior margins from 1 to 0
removes only lower-order constants from the chain; the welding
coefficients (the 3 in T6's corner, the 2-versus-3 mismatch between
T1 and T6/T7) are untouched. Modulus keys tile the same loop
through their residue banks, as the i%2 core shows and every keyed
dual's support confirms. This is consistent with
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]'s
localization: these classes' boundary trajectories are per-residue
affine, which cannot strictly descend along T
([[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
Corollary S); the cones decide the same emptiness unconditionally
with finite certificates.

## Machine check

The committed certificates in `evidence/assets/certs/` were
produced by one documented full-grid search run: exact rational
simplex (Bland's rule, Fraction arithmetic) deciding all thirty
LP cells (the j%16 pair is excluded by design and decided by
theorem), split across four niced concurrent shards by mode list —
shard 1: D affine, i%3, i%6, i%12, j%2, j%4, j%8, (i%2, j%2);
shard 2: the same eight modes on D'; shard 3: D i%2, i%4, i%8,
i%16, j%3, j%6, j%12; shard 4: the same seven modes on D'. Every
cell returned UNSAT with a Farkas dual, exit 0 on all four shards;
measured wall time 17.7 minutes (longest shard; the two
eight-mode shards finished in under 4 minutes, the i%16-carrying
shards dominate). The standing verification path is
`evidence/main.py` (table validation, certificate inventory, all
thirty duals with provenance, both hand cores, mutation probes),
which is simplex-free. Exact integer/Fraction
arithmetic everywhere in the decision and verification paths; no
floats.
