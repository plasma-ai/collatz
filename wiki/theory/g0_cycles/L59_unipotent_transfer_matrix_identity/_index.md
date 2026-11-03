---
name: theory/g0_cycles/L59_unipotent_transfer_matrix_identity
desc: |
  L59 (unipotent transfer-matrix identity): the nested slot sums of
  the cycle-equation congruence frame are the corner entry of a
  product of unipotent bidiagonal matrices, over any commutative
  ring; read over the group ring Z[Z/p] the pinned product computes
  the full residue distribution of rho(q) mod p in O(nkp) exact
  integer additions. Sign-indifferent, map-free counting
  infrastructure; excludes nothing itself. Proved.
tags: []
sources: []
id: L59
statement: |
  Fix integers n >= k >= 1 and call q = (q_1, ..., q_k) with
  0 = q_1 < q_2 < ... < q_k <= n - 1 an admissible (pinned) parity
  vector -- N = C(n-1, k-1) of them -- with value
  rho(q) = sum_{i=1..k} 3^{k-i} 2^{q_i}. (a) Over ANY commutative
  ring, with M_q the (k+1) x (k+1) unipotent bidiagonal matrix with
  unit diagonal and superdiagonal (M_q)_{j,j+1} = x(3^{k-(j+1)} 2^q)
  for arbitrary ring values x(.), the corner entry
  (M_a M_{a+1} ... M_b)_{0,k} equals the nested sum
  sum_{a <= t_1 < ... < t_k <= b} prod_{j=1..k} x(3^{k-j} 2^{t_j}).
  (b) Pinned form: the nested character sum
  S(psi) = sum_q prod_i psi(3^{k-i} 2^{q_i}) over admissible q
  equals psi(3^{k-1}) times the (0, k-1) entry of the k x k analog
  over positions 1..n-1. (c) Group-ring form: for a prime
  p not in {2, 3}, reading the same pinned product over Z[Z/p]
  (entry psi(c) becomes the basis element e_{c mod p}) computes
  sum_r c_r e_r with c_r = #{q admissible : rho(q) == r (mod p)} --
  the FULL residue distribution of rho mod p -- in O(n k p) exact
  integer additions, with checksum sum_r c_r = C(n-1, k-1); in
  particular N_0(p) = c_0, and every additive-character statement
  follows entrywise via the ring homomorphism Z[Z/p] -> Z[psi]. The
  identity is sign-indifferent map-free counting infrastructure: it
  holds for arbitrary weights (in particular for the 3n-1 analog)
  and excludes nothing by itself. [map: cycle-equation side
  (map-free); no orbit dynamics enter]
status: proved
tier: 0
lean: Collatz.L59.claim
depends_on: []
created: 2026-07-23T16:45:00Z
updated: 2026-10-07T20:12:46Z
---

# theory/g0_cycles/L59_unipotent_transfer_matrix_identity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/_proof|_proof]]: Proof of L59: induction over the entry statements (I_j) of the
unipotent bidiagonal product, the pinned specialization, and the
formal transport of the identity to the group ring Z[Z/p], with
the O(nkp) dynamic-program corollary.

[[theory/g0_cycles/L59_unipotent_transfer_matrix_identity/evidence/_index|evidence/]]: Machine evidence for L59: the O(nkp) group-ring DP versus full
enumeration of the residue distribution on the 45 rung-prime pairs
of the reference range (entrywise equality, binomial checksums),
the naive Z[Z/p] matrix product as a third implementation on small
rungs, and the unpinned ring identity over Z with collision-free
arbitrary weights. Exit 0 = green; ~0.1 s quick, ~9 s full.

***

**Significance.** This is the counting backbone of the map-free side
of the cycle question. A nontrivial positive integer T-cycle with k
odd steps among n total steps pins an admissible parity vector q with
rho(q) == 0 (mod D), D = 2^n - 3^k (the cycle-equation frame; L2, the
cycle-equation admissibility claim, holds that reduction). Whether
any admissible q hits a prescribed residue class mod p is therefore
the local obstruction question, and this identity turns its census
from an N = C(n-1, k-1)-term enumeration into an O(n k p) dynamic
program that is EXACT -- the full distribution (c_r)_r, not an
estimate. The shift-twisted symmetrization identities (L84) and the
two-shift normal form (L85) are the structural analysis of the same
sums; this claim is what makes their numerics exact and cheap at the
ladder rungs (n, k) of [[theory/g0_cycles/L46_records_are_rungs/_index|L46]].

**Scope honesty (map-free, sign-indifferent).** No orbit dynamics
enter anywhere: the identity is commutative-ring combinatorics about
nested sums, valid for arbitrary superdiagonal weights -- in
particular verbatim for the 3n-1 twin's system sum -- so it excludes
nothing by itself and cannot prove too much. The Collatz content
enters only at CONSUMPTION: which residue class is forced (rho == 0
mod D on the +1 side) and which primes divide D. It is infrastructure
in exactly the sense a factorization routine is.

**How to verify.** Run `evidence/main.py` (well under a second in
`--quick`, ~9 s full). It re-implements both sides independently: the
group-ring dynamic program of (c), and a brute-force enumeration of
all C(n-1, k-1) admissible vectors reduced mod p; on the reference
range -- rungs (n_min(k), k) and (n_min(k) + 1, k) for 2 <= k <= 14,
every prime p | 2^n - 3^k with p not in {2, 3}, exactly 45
rung-prime pairs -- the two distributions match entrywise and sum to
C(n-1, k-1). On small rungs a third, structurally distinct
implementation (the naive matrix product over Z[Z/p]) agrees with
both, and the unpinned identity (a) is checked over Z with
collision-free arbitrary weights, witnessing weight-independence.

**Standing.** Proved; the proof is a short induction usable over any
commutative ring, and the group-ring transport is formal. The identity's
value is wholly computational-structural; open questions live
downstream, in what the residue distributions are used to exclude (L84,
L85). The declaration named in the `lean:` field, `Collatz.L59.claim`,
exists in the Lean corpus and passes the axiom audit (propext,
Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit
of that declaration are retained (no report, grade or decision record
naming its subject date, paths, scope and verdict), and no other
independent verification record is retained under `evidence/verify/`,
so the card is author-recorded (tier 0); the standing rests on the
proof, the Lean declaration and the evidence named here.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the rung-and-counting stratum: the staircase's unipotent
transfer-matrix identity, exact residue-census infrastructure that
excludes nothing itself]].

## Roadmap

The mathematics is closed; a proved ring identity whose open questions
live downstream, in what the residue distributions are used to exclude
(L84, L85). The open item is the independent verification record.

- [x] Proved over any commutative ring; the group-ring transport is
  formal and the O(nkp) census dynamic program is exact.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [x] Evidence green: DP versus full enumeration on the 45 rung-prime
  pairs of the reference range, a third implementation on small rungs,
  and the unpinned identity over Z with collision-free weights.
