---
name: theory/g0_cycles/L866_finite_coordinate_return_loops
desc: Arbitrarily high ascending cap-two orbit segments preserve any fixed finite list of polynomial valuations and reduced-quotient residues, obstructing finite-coordinate monotone exit ranks.
tags: []
sources: []
id: L866
statement: |
  For the shortcut Collatz map T, let P_1,...,P_s be any finite list of
  nonzero polynomials in Z[X], m a positive integer, and H>=3 an integer.
  There exist integers r>=3, R>=1 and arbitrarily large positive odd n>H
  with actual parity word W_r^R, where W_r=(110)^r10, and odd endpoint
  y=T^((3r+2)R)(n), such that every positive-time value in this segment
  exceeds n, and every odd climb in the segment has length at most two.
  Moreover y is congruent to n modulo m; for each j and p in {2,3},
  P_j(n) and P_j(y) are nonzero and have the same p-adic valuation v_pj;
  and the integer quotients P_j(n)/(2^v_2j*3^v_3j) and
  P_j(y)/(2^v_2j*3^v_3j) are congruent modulo m. For every nonconstant
  P_j one can also require |P_j(y)|>|P_j(n)|. At each entrance to a copy
  of W_r, including the final endpoint, the actual run type is (2,1)
  and its maximal repetition count is exactly r. The construction is
  of orbit segments; it asserts no positive cycle or infinite survivor.
  More generally, for any fixed finite set S of primes containing 2
  and 3, the same construction can preserve every S-valuation and the
  residue modulo m of P_j divided by its full S-part.
status: proved
tier: 0
depends_on:
  - L865
created: 2026-10-21T04:42:46Z
updated: 2026-10-21T04:42:46Z
---

# theory/g0_cycles/L866_finite_coordinate_return_loops

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L866_finite_coordinate_return_loops/_proof|_proof]]: Negative rational centers, exact integer CRT lifts and affine permutations construct ascending returns with unchanged finite coordinate data.

[[theory/g0_cycles/L866_finite_coordinate_return_loops/evidence/_index|evidence/]]: Literal orbit witnesses for failed exit ranks and exact CRT controls preserving polynomial valuations and quotient residues.

***

**Conventions.** A run type and a climb use the shortcut convention of
[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865]]. Valuations
are of absolute values, while the reduced quotients in the statement keep
their signs. A finite polynomial list is fixed before constructing the
segment. The integers $r,R,n$ may depend on that list and on $m,H$.

**Significance.** A finite list may contain the affine coordinates of any
fixed catalogue of return words. Thus adding finitely many such coordinates,
their exact 2-adic and 3-adic valuations, and any fixed precision of their
reduced quotients cannot by itself supply a rank that decreases on every
surviving return and is nondecreasing in the remaining magnitudes. The
precise rank consequence is in [_proof.md](_proof.md).
The finite-prime extension also prevents repairing this class of ranks
merely by adjoining a fixed finite collection of other prime valuations.

**Scope.** The result does not rule out ranks depending on the unrestricted
integer quotient in a nonmonotone way, a catalogue chosen from an unbounded
orbit history, or a certificate restricted to states reachable from one
specified starting integer. It does not refute bounded-climb descent or
[[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526]].

**How to verify.** Read [_proof.md](_proof.md). From the repository root,
run `uv run --no-sync python wiki/theory/g0_cycles/L866_finite_coordinate_return_loops/evidence/main.py`.
The evidence reconstructs the named integer counterexamples and CRT
constructions, checking their literal shortcut steps. The all-list and
all-modulus assertions rest on the proof, not on the finite controls.

**Standing.** Proved by Plasma AI at author tier 0, using L865 at author
tier 0. No independent review or formal verification is asserted.

## Roadmap

The finite-coordinate obstruction is proved. Its
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/bounded_climb_exit_rank/cyclic_returns|adaptive return-word alternative]]
still owes a well-founded cross-word argument and an integer closure step.
