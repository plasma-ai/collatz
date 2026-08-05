---
name: g2_divergence/L393_exact_factorization/evidence
desc: |
  Machine evidence for L393: the clause-(a) cell logic (16-mask
  factorization computed from definitions, the (1,0,0,0) clause-(b)
  independence witness), the ledger transfer and tame-value bound
  behind the fake-DIV emptiness, the dip-cost chain P_p >=
  2^{d-W}/x_0 at every scanned tame index, and the Terras-lifting
  fence realizing the all-odd never-tame word by genuine integer
  orbits to 2-adic depth 200. verify/ holds the adopted independent
  steward harness. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T11:54:19Z
updated: 2026-08-05T02:50:54Z
---

# g2_divergence/L393_exact_factorization/evidence

[[g2_divergence/L393_exact_factorization/_index|..]]

[[g2_divergence/L393_exact_factorization/evidence/main.py|main.py]]:
Exact int/Fraction verifier (exit 0 = green, ~1 s): the clause-(a)
cell logic — four-cell partition, FLOOR <=> kill(DIV) AND kill(FD)
over all 16 occupancy masks with every predicate computed from its
definition, the clause-(b) whole-side identification under (b), and
the A-only independence witness (fake-DIV inhabited, equivalence
holds — clause (b) used in neither direction); the ledger transfer
x_p = x_0 P_p R_p and the tame-value bound x_p <= x_0 P_p 2^W
pointwise on four reference orbits (W = 0..8); the dip-cost core
P_p >= 2^{d-W}/x_0 at every scanned tame index; the all-odd word's
never-tame certificate (3^k vs 2^{k+W}, exact); and the Terras
fence: nested residue classes realizing the all-odd prefix by genuine
integer orbits to 2-adic depth 200, plus a pairwise-distinctness
guard on the scanned orbits. Mutation-audited: corrupting the FLOOR
or kill(DIV) definition flips the exit to nonzero at named masks.

[[g2_divergence/L393_exact_factorization/evidence/verify/_index|verify/]]: Independent verify lane for L393: the adopted steward harness verify_l393_ab.py, structurally disjoint from evidence/main.py -- exhaustive Boolean cell-model enumeration over all 16 occupancy masks, raw one-step-T orbit prefixes from its own seed stream, Fraction-only atanh log enclosures with a proved tail bound, and a frozen-byte leg pinning the pre-repair page as the refutation record the repair answers.

***

Run `python3 main.py --quick` (or full) from this folder; both
modes cover every check (~1 s). The adopted harness runs from the
repository root with the complete self-contained invocation recorded
on the verify page (48 seeds, odd-cap 96, w-max 12, dip constant 3,
pin a4704788, plus the remaining bound parameters the harness
requires); exit 0 = green.
