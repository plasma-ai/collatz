---
name: theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit
desc: |
  Exact effective discharges of L10347 (a >= 88 + 40*2^(2^150) for L10343
  tail) and sharpened minimal-n = 5 discharge of L10321 (explicit 7-variable
  bounding box b + c <= 80*2^(2^150) + 120 for L10318) from L13637 (provably
  sharpest across L13636, L13637, L13638, and L13669), plus ABC-RAD
  discharge and four concrete obstructions blocking DEN(c, C) against (H68).
tags: []
sources: []
id: L13681
statement: |
  CONDITIONAL ON PROVISIONAL ALPOGE STATEMENTS (L13636, L13637, L13638, L13668, L13669, L13653, L13674, L13655, L13639, L13645).
  Put T_2 := tower(2, 150) = 2^(2^150).
  (a) EXACT EFFECTIVE DISCHARGE OF L10347 (TAIL OF OPEN L10343) FROM L13637:
  Instantiating L13637 at n = 5 (1 + 1/(n + 1) = 7/6, kappa = tower(3, 150) = 2^(T_2))
  discharges L10347 directly: for every integer tuple a, b >= 1, e >= 2 and
  odd r, v >= 1 with 3^(a + 1)*r + 2^(e - 1) - 1 = 2^(b + e)*v and
  U = 2^(3*b)*(3^(b + 1)*v + 1)^3 / (2^(6*a + 6)*r^10), we have
  U^175 < 2^(720*T_2 + 2634 - 18*a - 525*e)*r^(-265) <= 2^(720*T_2 + 1584 - 18*a),
  and consequently U < 1 for every tuple with a >= 88 + 40*2^(2^150).
  Moreover, on the uniform log_2(kappa) scale for C <= kappa*rad(A*B*C)^(7/6),
  L13637 (2^(2^150)) is strictly sharpest across L13637, L13669 OverRationals
  (n = 35, > (41/36)*2^(2^570)), L13638 SlopeOne / L13636 Conjunct 3
  ((1/ln 2)*2^(2^458752)), and L13636 Conjunct 2 ((1/ln 2)*2^(2^(24^160 * 49))).
  (b) SHARPENED MINIMAL-n = 5 DISCHARGE OF L10321 (EXPLICIT 7-VARIABLE BOX
  FOR OPEN L10318) FROM L13637: In L10321, n = 5 (eps = 1/6, kappa = tower(3, 150))
  is the exact minimal integer giving positive b-slack
  (s_{b,5} = 1 - (5/8)*log_2 3 = 0.009398... > 0, whereas n = 4 fails with
  s_{b,4} < -0.01890 < 0). Every tuple (a, b, c, e, f) with a, b, c >= 1,
  e, f >= 2, b + c > 2*a, and associated cofactors (v_0, v', w) violating
  L10318 (v_0^2 < (3/2)^(b + c - 2*a)) lies in the explicit 7-variable
  bounding box:
  b + c <= S_max := 80*T_2 + 120, a <= 40*T_2 + 59,
  log_2 v_0 < (2925/10000)*S_max, e <= floor(1 + a*log_2 3 + log_2 v_0),
  v' < (1/2)*3^a*v_0, f <= floor(1 + b*log_2 3 + log_2 v'), and
  w < (1/2)*3^b*v'. In particular, every tuple with b + c >= 80*2^(2^150) + 121
  satisfies v_0^2 >= (3/2)^(b + c - 2*a).
  (c) ABC-RAD DISCHARGE AND DEN(c, C) OBSTRUCTION AUDIT:
  (c1) Applying L13637 to the coprime triple (3^K, Delta, 2^n) with
  Delta = 2^n - 3^K > 0 yields, for every integer n_0 >= 0 (eps = 1/(n_0 + 1),
  K_{n_0} = tower(3, 12*n_0 + 90)),
  rad(Delta) >= (1/(6*K_{n_0}^(1/(1 + eps))))*2^(n/(1 + eps)), hence
  Delta/rad(Delta) <= 6*K_{n_0}^(1/(1 + eps))*2^(eps*n/(1 + eps)),
  discharging the abc premise of ABC-RAD.
  (c2) Four obstructions block proving DEN(c, C) against the (H68) threshold
  from L13636-L13638, L13668-L13669, L13653, L13674, or L13655/L13639/L13645:
  (1) maximal radical (prime Delta) does not force q(w) > 1 (witnessed by
  the 3x - 1 cycle through 17 at (n, K) = (11, 7) with prime |Delta| = 139
  and rho(w_17) = 17*139, q = 1, and shallow r_j = 1 circuits 3*y_j = 2^s + 1);
  (2) growing circuit count m = Theta(K) breaks L13653 and L13674;
  (3) L13655 + L13639 + L13645 remain blocked by L73(vi), thin-sequence
  sparsity, and L13572; and (4) all explicit constants exceed (H68) thresholds
  by multiple exponentiation levels. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13636, L13637, L13638, L13668, L13669, L13653, L13674, L13655, L13639, L13645, L73, L328, L10321, L10347, L13572, L13628]
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/_proof|_proof]]: Complete proof of L13681: n = 5 L13637 discharge of L10347 with 4-way
optimality hierarchy, sharpened minimal-n = 5 zero-O(1) discharge of
L10321 yielding an explicit 7-variable bounding box, and ABC-RAD discharge
plus four concrete DEN(c, C) obstructions.

[[theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/evidence/_index|evidence/]]: Exact int/Fraction and 256-bit flint.arb verification suite for L13681:
L10347 exponent algebra and 4-way optimality hierarchy, L10321 minimal
n = 5 slack and explicit box constants (< 80, < 121), concrete L10321
tuple check, and DEN(c, C) negative controls (prime conductor |Delta|=139
and shallow r_j = 1 abc vacuity).

***

## Significance and scope

This card delivers the sharpest conditional effective discharges of two open three-ascent cycle-cost problems (`L10343` via `L10347` and `L10318` via `L10321`) from the provisional rational abc inequality `L13637`, while establishing why neither `abc` nor the remaining statements in the archive yield `DEN(c, C)` or full `L526`:

- **Sharpest constant across the archive:** At `n = 5` (`1 + eps = 7/6`, `kappa = tower(3, 150)`), `L13637` beats `L13669`, `L13638`, and `L13636` on the uniform `log_2(kappa)` scale, immediately discharging `L10347` for `a >= 88 + 40 * 2^(2^150)`.
- **Minimal `n = 5` sharpening of `L10321`:** Replaces `L10321`'s original `eps = 1/20` (`tower(3, 318)` with uncomputed `O(1)`) by the exact minimal integer `n = 5` (`tower(3, 150)`) and an explicit 7-variable bounding box `b + c <= 80 * 2^(2^150) + 120`.
- **Honest `DEN(c, C)` audit:** Discharges `ABC-RAD`'s squarefull-excess cap while documenting four concrete obstructions (including prime conductor `|Delta| = 139` with `q = 1` on `3x - 1`) that prevent closing `L526`.

## Dependency roles

- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]] ([[../library/alpoge_2026_diophantine_statements/abc_inequality_rationals|library result page]]) supplies the primary rational abc bound `tower(3, 12n + 90)` used in Clauses (a), (b), and (c1).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13636_abc_inequality_fields/_index|L13636]] ([[../library/alpoge_2026_diophantine_statements/abc_inequality_fields|library result page]]), [[theory/spine_potential/alpoge_2026_diophantine_statements/L13638_abc_inequality_relative/_index|L13638]] ([[../library/alpoge_2026_diophantine_statements/abc_inequality_relative|library result page]]), [[theory/spine_potential/alpoge_2026_diophantine_statements/L13668_szpiro_conjecture/_index|L13668]] ([[../library/alpoge_2026_diophantine_statements/szpiro_conjecture|library result page]]), and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13669_szpiro_conjecture_sharp/_index|L13669]] ([[../library/alpoge_2026_diophantine_statements/szpiro_conjecture_sharp|library result page]]) are compared on the uniform `log_2(kappa)` scale in Clause (a) and audited in Clause (c2).
- [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] ([[../library/alpoge_2026_diophantine_statements/effective_subspace|library result page]]), [[theory/spine_potential/alpoge_2026_diophantine_statements/L13674_vojta_conjecture/_index|L13674]] ([[../library/alpoge_2026_diophantine_statements/vojta_conjecture|library result page]]), [[theory/spine_potential/alpoge_2026_diophantine_statements/L13655_extended_riemann_hypothesis/_index|L13655]] ([[../library/alpoge_2026_diophantine_statements/extended_riemann_hypothesis|library result page]]), [[theory/spine_potential/alpoge_2026_diophantine_statements/L13639_artin_holomorphy/_index|L13639]] ([[../library/alpoge_2026_diophantine_statements/artin_holomorphy|library result page]]), and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13645_dedekind_conjecture/_index|L13645]] ([[../library/alpoge_2026_diophantine_statements/dedekind_conjecture|library result page]]) are audited in Clause (c2).
- [[theory/g0_cycles/L10347_conditional_first_cost_tail/_index|L10347]] and [[theory/g0_cycles/L10321_abc_three_ascent_cost/_index|L10321]] supply the conditional three-ascent cost reductions discharged in Clauses (a)–(b); [[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]], [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], [[theory/g0_cycles/L13572_cofactor_fence/_index|L13572]], and [[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]] supply the divisor-lattice, Rhin, cofactor-fence, and `(H68)` cycle-margin benchmarks in Clause (c2).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g0_cycles/L13681_abc_three_ascent_discharges_and_den_audit/evidence/main.py
```

Both default and `--quick` runs complete in under 2 seconds.

## Current standing

Proved, tier 0 — **provisional conditional theorem**. Depends on the unreleased statements-only imports listed in the statement from `statements_only.tar.gz`, treated as proved for conditional research while their proofs remain unreleased. The deductions in this card survived independent fresh-context hostile verification.

## Roadmap

- [ ] Upgrade standing if and when proofs for `L13637` and the compared imports are released and independently verified.
- [ ] Full `L10343` and `L10318` remain open because the remaining finite boxes (`a < 88 + 40 * 2^(2^150)` and `b + c <= 80 * 2^(2^150) + 120`) lie far beyond computational exhaustion.
