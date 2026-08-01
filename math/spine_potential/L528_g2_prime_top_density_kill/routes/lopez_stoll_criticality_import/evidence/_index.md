---
name: spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence
desc: |
  Exact grounding suite for the criticality-import route:
  ground_checks.py — six exact-integer legs including the steering
  family with its (110)^J parity words and least representatives
  12*8^J - 5 (check B), the criticality inequality 2/3 > log_3(2)
  via 9 > 8 (check C), the Terras bijection at j = 6 (check D), the
  band-criticality identity 1/(1+log2(3/2)) = log_3(2) (check E),
  and the exhaustive Rozier Lemma 2.4 replication j <= 14 (check F).
  Plus the Lemma-24 adjudication legs: diagonal_unit_gap.py (the
  brick's five-witness 2-adic unit gap), prescribed_accumulation.py
  (the Theorem-1 step counterexample's distinct bounded suffix
  values), and lemma24_statement_refutation.py (the cycle-grafted
  hybrid witness killing both printed conventions). Exit 0 each.
created: 2026-08-01T07:20:00Z
updated: 2026-08-01T13:26:19Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence/diagonal_unit_gap.py|diagonal_unit_gap.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence/ground_checks.py|ground_checks.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence/lemma24_statement_refutation.py|lemma24_statement_refutation.py]]: ...

[[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence/prescribed_accumulation.py|prescribed_accumulation.py]]: ...

***

- `ground_checks.py` — the exact-integer grounding suite (stdlib,
  seconds): (A) the depth-two zero-run law over 25000 terminals;
  (B) the steering family — exponent law, `(110)^J` parity words,
  least representatives `12·8^J − 5`, least-J law {3, 31, 255};
  (C) `2/3 > log₃2` certified by `9 > 8`; (D) the Terras parity
  bijection at `j = 6`, exhaustive; (E) the band-criticality
  identity `1/(1+log₂(3/2)) = log₃2`; (F) Rozier Lemma 2.4
  (`min I0(j,q) = 2^{j−2q}`, `2q ≤ j`) exhaustive through `j = 14`.
  Legs B/C ground the route page's inline arithmetic (block parity
  words and the strict supercriticality of depth-{2,3} words); leg F
  is the published-floor replication the baseline lead cites.
- `diagonal_unit_gap.py` — the brick correction's leg (stdlib,
  seconds): for each of the five T15 witnesses, the 2-adic diagonal
  `(Φ_ℝ(u^{(ℓ)}) mod 2^ℓ)_ℓ` differs from `ζ` by a 2-adic unit at
  every tested `ℓ` (`v₂(diagonal − ζ) = 0`), so the two disagree
  already mod 2 — the "forward identification" fails as printed.
- `prescribed_accumulation.py` — the second-locus leg (stdlib,
  ~a minute): for each witness, 4000 block-start
  suffix-`Φ_ℝ` values are pairwise distinct and lie in the negated invariant
  interval `[−29/4, −5]`, grounding the Bolzano–Weierstrass
  accumulation-point antecedent while `ζ ∈ Q_odd`.
- `lemma24_statement_refutation.py` — the adjudication note's leg
  (stdlib, ~a minute): the hybrid witness `v = u·u·w`, `u = 00111111`,
  `ζ = −2660/473` — the exact fixed-point identity, the engineered
  prescribed repeats at indices 0/8/16, the strictly increasing
  `w`-part denominator 2-valuations (only the engineered repeats
  exist), the genuine 8-cycle, and the parity-vector departure at
  index 16, all in exact rational arithmetic.
