---
name: g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence
desc: |
  Aggregate exact entry point for the ladder_step_closure sharpening: 19 core
  checks plus the full PRUNE census, seven phase/order certificates, and the
  702-cell transport-shift corroboration, with every evidence file run and
  exit-gated by main.py.
tags: []
sources: []
created: 2026-07-30T02:45:00Z
updated: 2026-07-31T22:47:40Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/main.py|main.py]]: Aggregate entry point: 19 exact core checks, the seven-certificate phase-order leg, and the full 38-row PRUNE census. Takes `--output-dir`; exit 0 only if every leg and artifact read-back passes.

[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/phase_orders.py|phase_orders.py]]: Complete stdlib exact-integer certificates for the seven predecessor
conductor factorizations, factor primality, local and combined
multiplicative orders of 2, nontrivial cofactor tests, and canonical
beta-zero phase representatives up to sign. Exit 0 only when every
certificate passes; takes `--output-dir`.

[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/prune_census.json|prune_census.json]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/prune_census.py|prune_census.py]]: Full census leg with an exit-determining read-back gate for 38 rows, 14 nontrivial rows, and six deep C1 witness rows.

[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/transport_shift.py|transport_shift.py]]: ...

[[g2_divergence/L568_coset_minimum_reduction/leads/ladder_step_closure/evidence/verify/_index|verify/]]: Preserved second-cycle legs and two-surface candidate verdict record for STEPCL.

***

`main.py` — deterministic, stdlib-only exact arithmetic; 19 named `ok`
checks, exit 0 = green:

- a 228 + 228 cell finite cross-check of the range/transport/drift/bound
  formulas from the sibling
  [[g2_divergence/L419_coset_minimum_reduction/routes/transport_window_induction/_index|transport_window_induction]]
  route. That external tier-0 theorem informs this diagnostic only; it never
  supports this lead and is neither a component nor a premise of STEPCL;
- the two permanent bricks (the beta-zero scalar-substitution
  counterexample `33363*7153 + 2^4 = 47*5077565` with the false forcing
  `389708 > 33363`);
- the fan closed form (F1)/(F2) on the recorded spine and its mode
  sequence;
- (PROJ): `q_m | q_D` for every admissible divisor over all odd
  `D < 1200` with `gcd(D,6) = 1`;
- the turn-quotient refutation at the deep turn `r=(233,147)`,
  `v=(317,200)`, `u=(84,53)`: genuine unimodular turn, (F2) matches the
  direct twist, `q_2593 = 8 > 2` and `q_6791 = 5 > 2` with the twist
  outside `±<2>` at both divisors, so `40 | q_D` and signed closure FAILS;
- bounded (BETA-CL) corroboration at the printed loop ranges, in both modes;
- the closed-form transport shift on exactly 10 turns and 6 straight steps at
  `sigma in {-1,+1}`, `beta in {0,1,2}` (96 exact cells), deepest predecessor
  modulus 3637 bits, no discrete log;
- (PRUNE) spot checks: soundness of the projection, mechanism A
  (`m=23` at `(19,12)→(27,17)`), mechanism B (`7/49/343` force `b` odd
  while `30809` forces `b` even at `(149,94)→(233,147)`), the
  `(317,200)` lane pinning `b ≡ 0 (mod 40)`, and the ground-truth
  consistency of both recorded swap re-entries.

`prune_census.py` — the full (PRUNE) census leg, aggregated by `main.py`.
It writes, reads back, and exit-gates exactly 38 rows, 14 nontrivial rows, and
the six deep C1 witness rows; its filed snapshot is `prune_census.json`. Re-run:

```sh
python3 prune_census.py --out <scratch> --depth 46 --bound 100000 --bound-recorded 1000000
```

Census headline (exact, per listed pair): 38 pairs with an admissible
divisor; the sign-swap lane certified EMPTY at 21; the `s = +1` lane's
beta-mismatch pinned mod `q` at 14; both recorded ground-truth re-entries
permitted. The spine continuation past `(149,94)` is the Stern-Brocot
reconstruction (an inference); each pair's report is unconditional at that
pair.

`transport_shift.py` corroborates the proved closed-form transport shift on
the generated spine to depth 30 — 27 eligible steps at `sigma in {-1,+1}`,
`beta in [-6,6]`, 702 exact cells, deepest predecessor modulus 15230 bits —
with three hypothesis controls that each turn the leg red; it is aggregated
and exit-gated by `main.py`. Re-run it alone from this evidence directory:

```sh
python3 transport_shift.py --output-dir <scratch>
```

`phase_orders.py` is an independent mathematical leg aggregated and
exit-gated by `main.py`. Re-run it alone from this evidence directory:

```sh
python3 phase_orders.py --output-dir <scratch>
```

The factor and `p-1` decompositions use complete trial division, local orders
are reduced prime by prime, global orders are lcms, and every prime divisor of
each resulting order gets a nontrivial cofactor test. The JSON output records
the seven conductor/factor/order/phase rows. This finite certificate says
nothing about later conductors.
