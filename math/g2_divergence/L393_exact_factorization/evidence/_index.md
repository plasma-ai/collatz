---
name: g2_divergence/L393_exact_factorization/evidence
desc: |
  Machine evidence for L393: the clause-(a) cell logic (partition,
  16-mask factorization computed from definitions, the (1,0,0,0)
  clause-(b) independence witness), the ledger transfer and
  tame-value bound behind the fake-DIV emptiness (exact, on
  reference orbits), the dip-cost chain P_p >= 2^{d-W}/x_0 at every
  scanned tame index, and the Terras-lifting realizability fence --
  the all-odd never-tame word realized by genuine integer orbits
  through nested residue classes to 2-adic depth 200. verify/ holds
  the adopted independent steward harness. Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T11:54:19Z
updated: 2026-07-30T15:29:00Z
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

[[g2_divergence/L393_exact_factorization/evidence/verify/_index|verify/]]: ...

`verify/verify_l393_ab.py`:
The adopted independent verify harness (author: the isolated verify
steward `main.collatz.verify_l393a`, its report committed in its node
tree at a6e54796; adopted verbatim at the repair). Structurally
disjoint from main.py: exhausts all 16 abstract occupancy masks,
generates raw one-step-T prefixes from its own seed stream without
repository orbit helpers, and encloses logarithms through a
Fraction-only atanh series with a proved tail bound. Its frozen-byte
leg pins the PRE-repair page at commit a4704788 — it is the
refutation record the repair answers (verdict carrier: the advertised
clause-(b) dependency is refuted by exhaustive cell logic), kept as
provenance; the repaired statement's own watch is main.py's clause-(a)
leg. Teeth: `--mutation partition_overlap`, `--mutation wrong_kill_fd`,
`--mutation assert_b_required`, `--dip-constant 100`,
`--log-terms-cap 1`, or a wrong `--pin` each exit nonzero.

***

Run `python3 main.py --quick` (or full) from this folder; both
modes cover every check (~1 s). The adopted harness runs from the
repository root with the exact invocation recorded in the steward's
report (48 seeds, odd-cap 96, w-max 12, dip constant 3, pin
a4704788); exit 0 = green.
