---
name: theory/wall/foundations/L29_divergence_dichotomy/evidence
desc: |
  Machine evidence for L29: the bounded-horn dichotomy shadow, the
  exhaustive congruence bridge of the degenerate-point criterion at
  every level j <= 18, per-level realizability to j = 60, the
  most-recent-odd valuation bookkeeping along thousands of orbits,
  the funnel-point identities for -1/3, and the {-1, -2} cycle
  under the residue-branch formula.
tags: []
sources: []
created: 2026-07-23T20:08:23Z
updated: 2026-09-18T07:48:21Z
---

# theory/wall/foundations/L29_divergence_dichotomy/evidence

[[theory/wall/foundations/L29_divergence_dichotomy/_index|..]]

[[theory/wall/foundations/L29_divergence_dichotomy/evidence/main.py|main.py]]: ...

[[theory/wall/foundations/L29_divergence_dichotomy/evidence/verify/_index|verify/]]: Independent verification records for L29: refutation_review_cf5c9132f/
holds the fresh-context refutation-charge whole-claim review at subject
revision cf5c9132f -- the reviewer's report (verdict refutation-failed
on all four clauses) with its two runnable legs, the separate grader's
grade (PASS, tier 1 asserted) with its spot-check, and a further
fresh-context grader's ruling that the read-set exposure was
immaterial -- the record of L29's tier-1 standing.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s, full ~0.3 s) checks, in order: the bounded-horn
dichotomy shadow (every 2 <= n_0 <= 10^5 dips below its start, so by
ascending induction every orbit in range reaches 1; quick mode sweeps
to 10^4) with the trivial cycle 1 -> 4 -> 2 -> 1; the congruence
bridge of the degenerate-point criterion, exhaustively at every level
j <= 18 (all odd residues mod 2^j: v_2(3u + 1) >= j iff u == -1/3 mod
2^j; quick j <= 14); realizability (an explicit odd u > 0 with
v_2(3u + 1) exactly j for every j <= 60); the most-recent-odd
valuation bookkeeping along every orbit with n_0 <= 2000 plus large
starters through 2^100 + 27 (quick: n_0 <= 500); the funnel-point
identities for -1/3 (odd, 3x + 1 == 0, coherent truncations,
N = 8..256); and the {-1, -2} cycle under the residue-branch formula.
The unbounded horn of the dichotomy has no computational shadow; the
deductive clauses (ii)-(iii) are warranted by the proof alone.
