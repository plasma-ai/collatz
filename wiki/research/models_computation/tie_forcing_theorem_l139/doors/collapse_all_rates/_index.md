---
name: research/models_computation/tie_forcing_theorem_l139/doors/collapse_all_rates
desc: |
  Walled strengthening: "weak T-monotonicity forces all per-residue
  rates to zero" is FALSE — A(n) = n [3 | n] is weakly T-monotone,
  eventually per-residue polynomial, and grows linearly on the
  3-divisible classes. Positive growth can survive only on classes
  the flood from the -1 self-loop does not reach; tie location (the
  theorem as stated) is the strongest conclusion at this hypothesis
  level. Walled by the example, argued by hand and machine-checked
  on the claim's evidence.
tags: []
sources: []
status: walled
created: 2026-07-23T17:30:00Z
updated: 2026-10-07T20:52:31Z
---

# research/models_computation/tie_forcing_theorem_l139/doors/collapse_all_rates

[[research/models_computation/tie_forcing_theorem_l139/doors/_index|..]]

***

**The tempting strengthening.** If weak T-monotonicity plus
eventual per-residue polynomiality forces exact ties along halving
cycles, one might hope it forces every class's polynomial to be
constant — or even all constants equal — turning the localized tie
conclusion into a global rate collapse.

**The wall.** The map A(n) = n [3 | n] (A(n) = n when 3 divides n,
else 0) is weakly T-monotone: T(n) == 0 (mod 3) forces n == 0
(mod 3), so off the 3-divisible classes A = 0 = A(T(n)); on them,
even steps halve n (A drops by half) and odd steps leave the
3-divisible set (A drops to 0). It is eventually per-residue
polynomial with modulus 3 (P_0 = x, P_1 = P_2 = 0) and grows
linearly on the class 0 mod 3. So the strengthening is false as
stated: positive rates survive on backward-closed class sets that
the flood from the -1 self-loop never reaches. The proof's Steps
2-5 make the frontier precise — zero degree floods through the
classes forward-reachable from -1 mod P, and constants equalize
exactly around the halving cycles that flood reaches; classes
outside that reach are unconstrained by the mechanism.

**Brick honesty.** The wall is the explicit example. Its weak
monotonicity for every n is the two-line argument above, recorded
in the remarks of
[[theory/models_computation/L139_tie_forcing_theorem/_proof|L139's
proof]]; it is machine-checked exactly by leg 4 of
[[theory/models_computation/L139_tie_forcing_theorem/evidence/_index|L139's
evidence]] (weak monotonicity and the predicted tie families for
n up to 10^6 in full mode). The classification prose (positive
growth can survive only on classes the flood from the -1 self-loop
does not reach) is the proof's Steps 2-5 read contrapositively, not
an additional theorem. Any reopening must strengthen the hypotheses,
narrowing the class (e.g. demand strictness somewhere, or add growth
constraints), not sharpen the conclusion under the same hypotheses.
