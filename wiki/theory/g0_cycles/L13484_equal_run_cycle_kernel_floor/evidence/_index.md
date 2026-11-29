---
name: theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence
desc: |
  Exact checks of each step of the kernel floor's proof, the seed
  identity, the integer of a kernel vector with its size and valuation,
  the no-carry step and rigidity, and of both claims in the form they
  take on integer cycles of the maps 3x+d, with one control.
tags: []
sources: []
created: 2026-11-29T07:15:20Z
updated: 2026-11-29T08:18:16Z
---

# theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_index|..]]

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/verify/_index|verify/]]: Independent verification records for L13484: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-29 (verdict refutation-failed; grade pass, tier 1
asserted on its conditions), the record L13484's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/evidence/main.py

The full run takes about 20 seconds; `--quick` runs smaller ranges in
about 5 seconds. Exit status 0 means every check passed.

**Why the maps `3x+d`.** No positive cycle of the shortcut map is known
in the family of [the claim](../_index.md). The last section of
[the proof](../_proof.md) states the form every step takes for the maps
`x -> (3x+d)/2` on odd x with d odd and positive, and those maps have
integer cycles with the same circuit structure. On such a cycle claim
(i) holds with `d (2r+1) 2^(z_(2r))` in place of `(2r+1) 2^(z_(2r))`,
and claim (ii) with `d (2r+1) 4^r` in place of `(2r+1) 4^r`.

**What is checked.** All arithmetic is exact: integers, rationals, and
integer lattice reduction.

1. The chain of the proof, on sampled gap words (run lengths up to 32,
   periods up to 30, drawn with a fixed seed), from the least circuit
   start and the start of index m // 2 (one start when they coincide),
   at levels 1 to 10, for every vector of a reduced basis of the
   kernel lattice: the seed identity in closed form; membership in the
   kernel lattice; integrality and the bound (G) of the `gamma_n`;
   integrality of `I_0`; the size bound (A); the valuation floor (F);
   rigidity, that vanishing of every `gamma_n` forces `I_0 = 0` and
   `2r >= m / gcd(m, m1)`; the no-carry step, that `Gamma(q) < 2^lam`
   with some nonzero `gamma_n` forces `I_0 != 0`, with `v2(I_0)` equal
   to the valuation of the first nonzero term; claim (i) wherever its
   hypotheses hold; and that some kernel vector meets the pigeonhole
   bound.
2. Claim (ii), in the exact integer form the proof derives it from, on
   every primitive gap word of length 3 to 13 with a positive cycle,
   for run lengths 6 to 9 and every level the claim allows (51146
   cases; the rotations of a word give the same case, and up to
   rotation there are 4296).
3. Rigidity of the series alone, on every primitive gap word of period
   2 to 14 (32474 words, 2536 up to rotation): the reduced denominator of
   `A(Y) / (1 - 2^(m1) Y^m)` has a degree that is a positive multiple
   of `m / gcd(m, m1)`. In 136 of them the degree is below m, so the
   lower bound `m / gcd(m, m1)` that the rigidity step proves for this
   degree cannot be raised to m. This does not show that the claim would
   fail with m in place of `m / gcd(m, m1)`.
4. A control: among kernel vectors with `Gamma(q) >= 2^lam` some
   evaluations have `I_0 = 0` or `v2(I_0)` different from the valuation
   of their first nonzero term. So the hypothesis `Gamma(q) < 2^lam` is
   used, and the no-carry check is not vacuous.

**Scope.** These are finite checks of the steps of a proof that holds
for all run lengths and all cycle lengths. They do not prove the claim.
The lattice reduction finds kernel vectors to test; the proof's short
vector comes from the pigeonhole lemma, not from the reduction. On the
cycles checked, each inequality checked as claim (i) in item 1 or as
claim (ii) in item 2 holds by the term with the factor d alone, and
also by the term with `x_0` or `x_min` alone. Those two checks are
consistency checks: they cannot detect an error in the steps of the
proof, which the other checks test.
