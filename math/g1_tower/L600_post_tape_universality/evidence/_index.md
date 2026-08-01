---
name: g1_tower/L600_post_tape_universality/evidence
desc: |
  Exact checks for post-tape universality: THEOREM 1 verified
  end-to-end on all 1,023 odd-start words at H <= 10; THEOREM 2 on
  six words at t = 0..3 with access 0; LEMMA A's positional bank
  prediction at 1,781,129 census hops with 0 disagreements; LEMMA C
  residue constancy and the type-B post-tape non-vacuity witness.
tags: []
sources: []
created: 2026-07-30T02:42:00Z
updated: 2026-07-30T16:13:53Z
---

# g1_tower/L600_post_tape_universality/evidence

[[g1_tower/L600_post_tape_universality/_index|..]]

[[g1_tower/L600_post_tape_universality/evidence/extended_post_tape.py|extended_post_tape.py]]: ...

[[g1_tower/L600_post_tape_universality/evidence/extended_post_tape2.py|extended_post_tape2.py]]: ...

[[g1_tower/L600_post_tape_universality/evidence/extended_post_tape3.py|extended_post_tape3.py]]: ...

[[g1_tower/L600_post_tape_universality/evidence/indep_post_tape.py|indep_post_tape.py]]: ...

[[g1_tower/L600_post_tape_universality/evidence/main.py|main.py]]: ...

[[g1_tower/L600_post_tape_universality/evidence/verify/_index|verify/]]: The keeper harness legs of the independent adversarial pass that
adjudicated the pre-repair statement refuted-as-stated -- THEOREM
2's part 3 claimed eventual pd/clearance constancy, and the
refutation leg constructs the unbounded-clearance witness family
behind the statement's CLEARANCE FENCE -- while THEOREM 1, LEMMA A
and zero post-tape access survived: the reproduction leg re-derives
them by a structurally disjoint route (backward closed-formula
cylinder residues, bitwise Hensel lifting of q). The repaired
statement on the card consumed those findings.

***

`main.py` composes the four checks and exits 0 iff every assertion
holds:

- `indep_post_tape.py` — rebuilds the parity-vector bijection by
  exhaustion on every residue mod `2^H`, `H ≤ 10`; verifies THEOREM 1
  end-to-end on the actual integer orbit for all 1,023 odd-start words
  (orbit formula at every step, `v_2(9^q−1) = 3`, `T^{2q+3}(n) = y`,
  the parity word of `y`, and `n` having no bit at index `≥ 2q`).
  Prints `FAILURES: 0`.
- `extended_post_tape.py` — THEOREM 2 on six words, `t = 0..3`, with
  the positional predictions asserted against the true orbit (depths,
  gaps, next depths, THEOREM U, bank direction, `v_3`), and
  `access = 0`. Prints `FAILURES: 0`. (The observational bank/v_3
  stability column can read False at these small `t` — THEOREM 2's
  stability is "for all large t", asymptotic in the representative.)
- `extended_post_tape2.py` — the length-`H` word of `f(q)` depends only
  on `q mod 2^H` (`H ≤ 64`, 0 mismatches); LEMMA A's positional
  prediction against the truth on 1,781,129 census hops, 0
  disagreements, exact criterion asserted at every hop, and the census
  vector itself gated exactly (`{"hops": 1781129, "disagreements": 0}`;
  the `m_hop_count_double` mutation control — run
  `extended_post_tape2.py m_hop_count_double` — doubles the count and
  must exit nonzero); two representatives of one class mod `2^20`
  (3,171 and 3,327,078 bits) giving identical window data.
- `extended_post_tape3.py` — LEMMA C's residue constancy
  (`y mod 3^k` constant, equal to `−8^{−1}`, `k = 1, 4, 8, 16`), and
  non-vacuity: a post-tape window carrying a nonempty stretch-1
  type-B (bank-rise) block with access payment 0.
