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
  Exit 0 at adoption.
created: 2026-08-01T07:20:00Z
updated: 2026-08-01T07:20:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence

[[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/lopez_stoll_criticality_import/evidence/ground_checks.py|ground_checks.py]]: ...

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
