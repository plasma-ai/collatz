---
name: theory/models_computation/source_elimination/L5295_guarded_paired_return_payments
title: Guarded payments across expanding paired returns
desc: Earlier and later native mergers pay exact original-rank guards; a variable even tail supplies families at every binary
  reserve.
tags: []
sources: []
id: L5295
statement: For T(n)=n/2 on positive even integers and (3n+1)/2 on positive odd integers, write a canonical rank R=2^i w, i>=3,
  gcd(w,6)=1, and U=3^i w. (i) On the initial overlap U=11 mod 64, m=(3U+31)/64, if m is 2469887 or 4007935 modulo 2^22, x=(m-3)/4
  has canonical rank Q=(m+1)/4 and merges with the original at endpoint clock 20 or 19 respectively; Q<R exactly when (256*2^i-3^(i+1))*w>95,
  hence for all such originals with 3<=i<=10 and for none with i>=11 using this Q. (ii) The length 36 word W=EOEEEOEEOOOOOOOOOOEEEOOOEOEEOEEOEEEE
  is native from U-1 exactly on U=66266770059 mod 2^36. At its endpoint z, Q=2(z+1)/3=(3^(i+17)w+28375769375)/2^35 is canonical
  and Q-1 maps to z in one odd step. This Q<R for every guarded 3<=i<=13 and for no guarded i>=14. (iii) Let V be W with its
  final four E letters removed. For every even f>=i, on the complete native guard for V E^f, the endpoint z has positive even
  H=2(z+1)/3, and canonical Q=(2/3)^v3(H)H satisfies Q<R/6 and Q-1 reaches z in v3(H)+1 odd steps. Each such guard contains
  infinitely many ordinary positive originals. Occurrence for every original is not asserted.
status: proved
tier: 0
depends_on: []
created: '2026-10-27T00:00:00Z'
updated: 2026-10-27T19:34:03Z
---

# Guarded payments across expanding paired returns

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5295_guarded_paired_return_payments/_limits|_limits]]: Complete rank-derived finite exclusions and two literal order obstructions delimit the tested source-payment repairs.

[[theory/models_computation/source_elimination/L5295_guarded_paired_return_payments/_proof|_proof]]: Literal paths, complete binary guards and exact rank inequalities establish the three payment families.

***

The [proof](_proof.md) is author-recorded at tier 0. All comparisons retain
the original R. The result gives three explicit guarded source families;
it supplies no universal occurrence or termination assertion.

**Context.** [[theory/models_computation/source_elimination/L5294_expanding_paired_return_recharge/_index|L5294 supplies the expanding-return examples that these guarded mergers address]].
Its restricted direct-fiber and normalization obstructions are compatible
with these additional incoming words. No assertion of L5294 is refuted.

[Scoped limits](_limits.md) retain complete one/two-even-run exclusions
at a specified finite meeting window and the failure of two proposed
induction-order repairs. They do not exclude all incoming words.

## Evidence

Run `uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_payments/main.py`.
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/paired_payments/_index|The exact evidence]]
checks the literal fixtures, complete finite reductions and controls.
The unbounded guarded conclusions use the written algebraic proof.
No independent review or formal verification is claimed.

## Roadmap

The stated guarded payments are complete. The
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/paired_return_payment|whole original-source argument]]
still needs complementary-guard coverage and progress across every later
exit. Choosing a separate source in each residue class is not that supplier.
The later fixed-word and variable-tail clauses already pay by ordinary
forward normalization at their endpoints; their additional content is the
complete guard and original-rank bound, not a new induction operation.
