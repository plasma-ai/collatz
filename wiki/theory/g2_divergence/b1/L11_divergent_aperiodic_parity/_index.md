---
name: theory/g2_divergence/b1/L11_divergent_aperiodic_parity
desc: |
  L11 (divergent orbits have aperiodic parity words): under the
  charter map C, a positive orbit's parity word is eventually
  periodic iff the orbit enters a cycle; divergent orbits therefore
  carry aperiodic words. 3n+1-specifically, an eventually periodic
  word with an expanding repeating block (3^a > 2^e) is realized by
  NO positive orbit at all -- a 2-adic valuation blowup -- while on
  3n-1 the cycle through 5 sits exactly on an expanding fixed point:
  the exclusion is +1-specific. Proved; map: C.
tags: []
sources: []
id: L11
statement: |
  Let C be the charter map (C(n) = n/2 for even n, 3n + 1 for odd
  n) on Z_{>=1}; parity words as in L10; divergent orbits and B_div
  as in L9(c). Along a finite parity block s in {0,1}^p with a ones
  and e = p - a zeros, the p-step action of C is the affine map
  phi_s(x) = (3^a x + rho(s)) / 2^e, where rho(s) in Z_{>=0}
  depends only on s (appending an even step fixes rho; appending an
  odd step maps rho to 3 rho + 2^e), and rho(s) >= 1 as soon as s
  contains a 1. Then:
  (1) the parity word of a C-orbit in Z_{>=1} is eventually
  periodic iff the orbit is eventually periodic (enters a cycle);
  (2) every divergent C-orbit -- in particular every B_div orbit --
  has an aperiodic (not eventually periodic) parity word;
  (3) 3n+1-SPECIFIC SHARPENING: an eventually periodic parity word
  whose repeating block is expanding (3^a > 2^e) is realized by NO
  orbit in Z_{>=1} whatsoever. Calibration, in-statement: on the
  3n-1 cousin, (1) and (2) survive with the adjusted recursion
  rho -> 3 rho - 2^e (rho <= -1 once a >= 1), while (3) correctly
  FAILS there -- the 3n-1 cycle through 5 realizes the expanding
  block 10100 (a = 2, e = 3, 3^2 > 2^3) by sitting exactly on its
  positive fixed point 5 = |rho|/(3^a - 2^e), rho = -5. The +1's
  sign is what forbids positive expanding fixed points for 3n+1.
  [map: C]
status: proved
tier: 0
depends_on: [L9, L10]
created: 2026-07-23T20:35:00Z
updated: 2026-10-07T20:13:35Z
---

# theory/g2_divergence/b1/L11_divergent_aperiodic_parity

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L11_divergent_aperiodic_parity/_proof|_proof]]: Proof of L11 (divergent orbits have aperiodic parity words): the
affine composition along a parity block with the rho recursion;
the contracting case by integer convergence to the affine fixed
point; the expanding case by 2-adic valuation blowup; and the
3n-1 cousin calibration on the cycle through 5.

[[theory/g2_divergence/b1/L11_divergent_aperiodic_parity/evidence/_index|evidence/]]: Machine evidence for L11: the affine block composition and rho
recursion checked against direct C-stepping on all no-11 blocks to
a length, the trivial cycle as contracting fixed point, the
exhaustive expanding-case valuation blowup within the proof's
explicit iterate bound, the contracting integer lock, and the
3n-1 cousin falsifier (rho = -5, fixed point 5).

***

**Significance.** The third boundary condition on a hypothetical
divergent orbit's parity word, completing the profile assembled by
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]]: the word
avoids 11 and is realized prefix-by-prefix by full residue classes
(L10(a)/(a')), its odd density is trapped in [log2/log6, 1/2] with
unbounded drift (L10(c)) -- and, by this claim, it is APERIODIC. The
orbit closure of such a word in {0,1}^N is an infinite subshift, and any
periodic word in that closure is only approximated by the orbit, never
realized. Part (3) also bears on L10(a)'s properness clause: it
supplies a systematic family of no-11 words -- among them
(10)^infinity, the expanding block 10 repeated -- that NO positive orbit
realizes, so infinite-word realization fails while finite-prefix
realization (L10(a')) is complete. L10 proves its properness clause
inline by a residue-class witness for (10)^infinity and does not
consume this claim.

**The mechanism, in one paragraph.** An eventually periodic word forces
the orbit values at period spacing to iterate one affine map
phi(x) = (3^a x + rho)/2^e with rho >= 1. If the block is contracting
(2^e > 3^a), the iterates converge to the fixed point, and an integer
sequence converging to a real is eventually constant: the orbit enters a
cycle. If the block is expanding (3^a > 2^e), integrality of the m-th
iterate demands a 2-adic valuation that grows linearly in m from a
numerator whose valuation is CONSTANT in m -- the 2-adic valuation
blowup -- so no positive integer sustains it: such words have no
realization at all. The +1 enters through the sign of rho: for 3n+1,
rho >= 1 and 3^a > 2^e force the fixed point negative, out of reach of
positive orbits; for 3n-1 the recursion drives rho negative, positive
expanding fixed points exist, and the cycle through 5 sits on one.

**Honesty: what is and is not 3n+1-specific.** Claims (1) and (2) are
cousin-robust -- the identical proof runs for 3n-1 and 5n+1 with the
rho recursion adjusted, as constraint lemmas should be (they assert no
emptiness). Claim (3) is deliberately 3n+1-specific, and its cousin
failure is stated in-statement as calibration: any future argument
leaning on (3) inherits a built-in falsifier gate. Claim (1) is the
integer shadow of the 2-adic fact that rational 2-adics have eventually
periodic parity vectors, but the proof here is self-contained integer
arithmetic -- no 2-adic conjugacy or measure machinery is load-bearing.
The verification floor V is not used anywhere in this claim;
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]] enters
only through "divergent implies pairwise distinct values" (L9(c)), and
[[theory/g2_divergence/b1/L10_parity_words_above_floor/_index|L10]] only
through no-11 admissibility (L10(a), forcing e >= 1 in a
realized period block).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L11 as the aperiodicity leg of its bad-set lane's word-boundary
profile, with a systematic non-realization family for L10's properness
clause]].

**How to verify.** [_proof.md](_proof.md) is the complete argument:
the affine composition and rho recursion by induction along the block,
the contracting case by integer convergence to the fixed point, the
expanding case by the valuation blowup, and the cousin calibration by
exact computation on the 3n-1 cycle through 5. `evidence/main.py`
machine-checks the affine composition against direct orbit stepping on
all no-11 blocks to a length, the trivial cycle as the contracting
fixed point of its own block (x* = 1 for s = 100), the "if" direction
on real cycles, the expanding-case blowup exhaustively (every expanding
no-11 block to a length, every start to a bound, exits Z_{>=1} within
the proof's explicit iterate bound), and the 3n-1 falsifier (rho = -5,
d = 1, phi(5) = 5 exactly).

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md); machine evidence green in quick and full modes.
Recorded by its author (tier 0). This card describes a fresh-context
refutation review -- the statement audited against the row of record
including the exact dependency-consumption spec (L9 distinct-values
only, L10 admissibility only, the affine composition and rho recursion
derived inline, so the sub-clause dependency graph is acyclic), the
proof re-derived hostilely including rotation/concatenation invariance
of expanding-ness, the evidence mutation-tested for teeth, and original
attacks pressed at scale (composition verified on random starts up to
2^70; the proof's valuation bound tested against every expanding block
prefix on real orbits, where the champion n = 2^17 - 1 exactly saturates
it; cousin multiplier and contracting-boundary probes) -- that failed to
refute the claim. The review's one observation, that the evidence's
later legs consume the same recursion its first leg anchors against
direct C-stepping, is recorded here as the anchoring structure of the
harness; the anchor was mutation-verified to have teeth. No record of
that review (subject paths and date, scope, verdict, grade) is retained under
`evidence/verify/`, so it confers no tier. After that review the
proof's cousin calibration was corrected from "the identical proof runs
for 3n - 1" to the same proof with one split in the expanding case,
s_0 = 0 (the orbit sits on the fixed point x* and is periodic) or
s_0 != 0 (the valuation blowup), since
for 3n - 1 the step "v2(3^{am} s_0) = v2(s_0) is constant" fails at
n_{k_0} = x*, as on the 3n - 1 cycle through 5 ([_proof.md](_proof.md),
Cousin calibration); claims (1) and (2) stand as stated.

## Roadmap

Nothing mathematical is open: a self-contained constraint lemma with
its cousin calibration stated in-statement and no funded doors; the
delivered clauses and the described scrutiny are folded into
Standing. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  paths, date and verdict, graded by a separate grader. The review
  described in Standing has none.
