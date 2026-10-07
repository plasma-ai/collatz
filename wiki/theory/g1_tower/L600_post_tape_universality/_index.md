---
name: theory/g1_tower/L600_post_tape_universality
desc: |
  L600 (post-tape universality, the finite-window obstruction
  theorem): every finite odd-start parity word — with all the window
  data it determines — is realized on a positive integer orbit
  strictly after tape exhaustion, with access payment exactly 0. No
  finite-window positional conditioning forces a new inverse-cylinder
  bit; pd flags and clearances are NOT window data — they read the
  unbounded future (the clearance fence on the card). Deletes a class
  of proofs, kills nothing. Map: T.
tags: []
sources: []
id: L600
statement: |
  POST-TAPE UNIVERSALITY — the finite-window obstruction theorem; one
  claim with parts (THEOREM 1, LEMMAS A–C, THEOREM 2, COROLLARY).

  SETTING. `T` the shortcut map: `T(x) = (3x+1)/2` for odd `x`, `x/2`
  for even `x`. For a positive integer seed `n` write `x_k = T^k(n)`,
  `ω_k = x_k mod 2`, `O_N = Σ_{k<N} ω_k`. Anchors, depths `d_i`,
  mantissas `m_i`, gaps `g_i`, even exits `e_i = r_i + d_i` as in
  [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]; THEOREM U
  ([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1,
  fenced to the hop identity) is `m' 2^{d'+g} = 3^d m + (2^g − 1)`,
  `g = v_2(3^d m − 1) ≥ 1`.

  THE INVERSE CYLINDER. Composing the shortcut steps gives
  `2^N x_N = 3^{O_N} n + C_N`, `C_0 = 0`,
  `C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`. Reducing mod `2^N` (units) gives
  the unique residue `R_N ≡ −C_N 3^{−O_N} (mod 2^N)` realizing the
  first `N` parity letters, and prefix compatibility gives a unique
  bit `η_N ∈ {0,1}` with `R_{N+1} = R_N + η_N 2^N`. For the actual
  seed `R_N = n mod 2^N`, so `η_N` is the N-th binary digit of `n`
  and vanishes for `N ≥ bitlength(n)`. The access payment of a block
  `J = [s,t)` is `I_J = Σ_{k∈J} η_k`. Say a quantity is positional on
  a window if it is a function of the parity letters in that window
  alone.

  THEOREM 1 (Mersenne post-tape universality). For every `H ≥ 1` and
  every `w ∈ {0,1}^H` with `w_0 = 1` there is an odd `q` with
  `1 ≤ q < 2^H` such that, for `n = 2^{2q} − 1` and
  `y = (9^q − 1)/8`,

  - `T^{2q+3}(n) = y`;
  - the first `H` parities of `y` are exactly `w`;
  - `η_k(n) = 1` for `0 ≤ k < 2q` and `η_k(n) = 0` for `k ≥ 2q`.

  Consequence. No nonempty finite parity-cylinder condition at an odd
  orbit point can force a new unread-tape bit: the prescribed word
  begins three steps after tape exhaustion (time `2q`), four after the
  seed's last nonzero inverse-cylinder bit `η_{2q−1}`.

  LEMMA A (the bank direction is positional). At any anchor hop,
  THEOREM U gives, exactly,
  `m' ≤ m ⟺ (2^{d'+g} − 3^d)·m ≥ 2^g − 1`. In particular if
  `m ≥ 2^g − 1` then `m' ≤ m ⟺ 2^{d'+g} > 3^d`, and
  `2^{d'+g} < 3^d ⟹ m' > m` unconditionally in `m` (equality of the
  powers is impossible for `d ≥ 1`). Since `d`, `g`, `d'` are read
  off the parity word, the bank comparison — hence the regime
  `g = 1 ∧ m' ≤ m`, the regime/exit classification, the exit type A/B
  and the stretch length — is positional on any window containing the
  hop and the next anchor's run, whenever `m ≥ 2^g − 1`. *Measured:*
  over seeds `1 ≤ n < 100000` (1,781,129 anchor hops) the positional
  prediction `sign(2^{d'+g} − 3^d)` agreed with the true bank
  direction at every hop, 0 exceptions (1,255,832 non-increasing /
  525,297 rising).

  LEMMA B (the depth profile, pd and clearance are positional). For
  odd `x` the run law `v_2(T(x)+1) = v_2(x+1) − 1` gives `v_2(x+1) =`
  the number of remaining odd steps, and `v_2(x+1) = 0` for even `x`.
  So `k ↦ v_2(x_k+1)` is positional; hence so are
  `D3(x) = max_{k≥0}(3v_2(T^k x + 1) − 2k)`, the pd predicate
  `D3(x) = 3v_2(x+1)`, and the clearance `Q = D3(x_e)` — on any
  window long enough to contain the attaining index.

  LEMMA C (the 3-adic writes are positional on the Mersenne family).
  From the cylinder identity,
  `m_i = (3^{O_{r_i}} y + C_{r_i} + 2^{r_i})/2^{r_i+d_i}`, so
  `v_3(m_i) = v_3(3^{O_{r_i}} y + C_{r_i} + 2^{r_i})`. On the family
  of THEOREM 1, `8y = 9^q − 1 ≡ −1 (mod 3^k)` as soon as `2q ≥ k`, so
  `y ≡ −8^{−1} (mod 3^k)` is the same residue for all large `q`.
  Each `v_3(m_i)` is eventually constant in `q` (the numerator's
  3-adic limit is nonzero — the stability step on the proof page).
  Hence `v_3(m_i)`, and therefore the corrected write
  `W_3 = max(0, v_3(m') − v_3(m))`, is determined for all large `q`
  by the window word together with that fixed residue.

  THEOREM 2 (extended post-tape universality / access zeroing). Let
  `H ≥ 1`, `w ∈ {0,1}^H` with `w_0 = 1`, and let `q_0` be the odd
  residue mod `2^H` of THEOREM 1. For every `t ≥ 0` put
  `q = q_0 + t·2^H` (odd), `n = 2^{2q} − 1`, `y = (9^q − 1)/8`. Then

  1. `T^{2q+3}(n) = y` and the first `H` parities of `y` are `w` —
     the window `[2q+3, 2q+3+H)` realizes `w` on an actual positive
     integer orbit;
  2. `bitlength(n) = 2q < 2q+3`, so `I_J = 0` for every
     generalized-exit block `J` inside the window;
  3. every mantissa in the window is `≥` a quantity tending to
     infinity with `t`, so for all large `t` the hypothesis of
     LEMMA A holds at every hop, and by LEMMAS A and C every bank
     comparison, regime/exit classification, exit type, stretch
     length and 3-adic write in the window takes its positional
     value — the same values for all large `t`; depths and gaps of
     runs completing inside the window are fixed by `w` itself
     (LEMMA B). (The stability is asymptotic in the representative —
     "for all large `t`" — not immediate.)

  CLEARANCE FENCE (what part 3 does NOT say). No stability —
  eventual or otherwise — is asserted for pd flags or clearances
  read at window anchors: they read the unbounded future (LEMMA B's
  attaining-index qualifier), and eventual constancy in `t` is
  FALSE. Witness family: for `H = 2`, `w = (1,0)` (so
  `q_0 ≡ 1 mod 4`) and any `r ≥ 1`, the longer parity prefix
  `W_r = (1,0,0,1^r,0)` of length `K = r + 4` has a unique residue
  class `q_r mod 2^K` with `q_r ≡ 1 (mod 4)`, so every
  `q = q_r + s·2^K` stays in the original family, realizes `W_r`,
  and — the first window anchor having depth 1 and even exit
  `e = 1`, the anchor at window time 3 having depth `r` — gives
  `Q_0 = D3(x_e) ≥ 3r − 2·2 = 3r − 4` directly from the definition:
  the clearance is unbounded on arbitrarily late representatives of
  this one fixed `(H, w)` family.

  COROLLARY (the exact obstruction class). No theorem of the form

      [any satisfiable condition on a finite window's positional
       anchor-stream data — the parity word, or what it determines:
       depths and gaps of in-window runs, bank comparisons,
       regime/exit types, stretch lengths, 3-adic writes]
          ⟹  I_J ≥ 1

  is true. The antecedent must be a function of the window's parity
  letters — satisfied by some word `w`, which THEOREM 2 realizes
  with `I_J = 0`; THEOREM 2 realizes every parity word, not
  arbitrary conjunctions of derived values. pd flags and clearance
  thresholds are NOT in the conditioning class (the CLEARANCE FENCE
  above): conditioning on them is outside this corollary's reach,
  neither excluded nor licensed by it. Any proof of the surviving
  target must consume at least one input that is NOT positional on
  a finite window:

  - (i) the infinite tail itself — divergence, H1's
    eventually-always quantifier on the infinite pd suffix, or any
    future-reading window functional (pd flags and clearances are
    of this kind — the fence family shows they genuinely read the
    tail);
  - (ii) the seed's own bitlength — i.e. a statement non-uniform in
    the orbit, which is exactly the per-orbit ineffective variant
    [[research/spine_potential/g1_tower_kill_l527/leads/ineffectivity_quantifier_note/_index|ineffectivity_quantifier_note]]
    admits;
  - (iii) archimedean data comparing the orbit to its own seed (`x_N`
    against `n`), which the cross-horn entry-6 fence pre-kills
    through L326.

  SHARPER FORM OF THE SAME FACT. `I_J` is not a function of the block
  at all: the same finite block word has a realization with
  `I_J ≥ 1` (the minimal lift `R_H` — odd since `w_0 = 1`, so its
  bottom bit alone pays; no `≈ |word|/2` estimate is claimed — for
  `w = 1^H` the minimal lift `2^H − 1` pays `H`) and one with
  `I_J = 0` (THEOREM 2). It is a property of *where in the seed's
  binary expansion the block sits*, so an additive per-exit ledger
  cannot carry it as a summand over positional conditioning.
  [map: T]
status: proved
tier: 0
depends_on: [L527, L577, L379, L326]
created: 2026-07-30T05:50:00Z
updated: 2026-10-07T21:08:29Z
---

# theory/g1_tower/L600_post_tape_universality

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L600_post_tape_universality/_proof|_proof]]: Proofs for post-tape universality: THEOREM 1 (the 2-adic
isometry of q -> (9^q-1)/8 composed with parity-cylinder lifting
and the explicit Mersenne prefix), LEMMAS A-C (bank direction,
depth profile, 3-adic writes positional), and THEOREM 2 (access
zeroing with asymptotic stability of the window's bank and
3-adic data; pd and clearance excluded per the statement's
CLEARANCE FENCE).

[[theory/g1_tower/L600_post_tape_universality/evidence/_index|evidence/]]: Exact checks for post-tape universality: THEOREM 1 verified
end-to-end on all 1,023 odd-start words at H <= 10; THEOREM 2 on
six words at t = 0..3 with access 0; LEMMA A's positional bank
prediction at 1,781,129 census hops with 0 disagreements; LEMMA C
residue constancy and the type-B post-tape non-vacuity witness.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the
record-increment program this obstruction theorem closes]].

## Significance

The finite-window obstruction theorem of the record-increment design.
The COROLLARY is the exact obstruction class the rank-1 door consumes
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]):
no finite-window positional conditioning forces a new inverse-cylinder
bit, so any proof of the surviving target must consume (i) the
infinite tail, (ii) the seed's own bitlength, or (iii) archimedean
orbit-vs-seed data — and (iii) is pre-killed through
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]] by the
cross-horn entry-6 fence. The conditioning class excludes pd flags and
clearances — the statement's CLEARANCE FENCE: they read the unbounded
future and are unbounded over the representatives of a fixed word, so
a theorem consuming them is neither excluded nor licensed here. An
obstruction theorem: it deletes a class of proofs and proves nothing
else (the fence below). The door-facing
lead this row was minted from
([[research/spine_potential/g1_tower_kill_l527/leads/post_tape_universality/_index|post_tape_universality]])
keeps the obstruction class as the door consumes it.

## How to verify

[_proof.md](_proof.md) carries all five proofs: THEOREM 1 via the
LTE-at-2 isometry of `q ↦ (9^q − 1)/8` composed with the
parity-cylinder bijection and the explicit Mersenne prefix; LEMMAS
A–C; THEOREM 2; the COROLLARY's contradiction shape. Consumed rows:
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1,
fenced — THEOREM U hop identity only, consumed by LEMMA A),
L527's own definitions (`D3`, pd —
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]),
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s anchor
setting, and
[[theory/g2_divergence/div/L326_mod3_sieved_packing_cap/_index|L326]]
(tier 0 in the live ledger — it read tier 1 until it was lowered on
2026-09-18; consumed by the COROLLARY's item (iii): the archimedean
input class is pre-killed through it). Classical, statement-level,
untranscribed: the parity-vector
bijection (Terras/Everett; Lagarias's 2-adic conjugacy); lifting the
exponent at 2. Nothing here consumes L305, L328, L378, L381 or L521.
`evidence/main.py` composes the four checks and exits 0 — THEOREM 1
end-to-end by exhaustion on all 1,023 odd-start words at `H ≤ 10`;
THEOREM 2 on six words at `t = 0..3` with positional predictions
asserted against the true orbit and access 0; LEMMA A's prediction
against the truth on 1,781,129 census hops with 0 disagreements plus
the class-invariance and identical-window legs; LEMMA C's residue
constancy and the non-vacuity witness (a post-tape window carrying a
nonempty stretch-1 type-B — bank-rise — block with access payment 0,
at both a 3,171-bit and a 3,327,078-bit representative).
`evidence/verify/` preserves the adversarial pass's two independent
legs runnable, with exact bounded rerun commands on its README: a
structurally disjoint reproduction of THEOREM 1 and the cylinder
boundary data (backward closed-formula residues, bitwise Hensel
lifting of `q`), and the CLEARANCE FENCE's witness construction
(compatible `W_r` classes with certified lower bounds `Q_0 ≥ 3r − 4`
on arbitrarily late representatives).

## What this does NOT establish

It proves nothing about any divergent orbit, and nothing about H1 or
L527. It is an obstruction theorem: it deletes a class of proofs.
Every seed it constructs is an ordinary (convergent, as far as
anything here shows) positive integer. It is explicitly NOT an L527
kill.

## Current standing

Proved, tier 0 — author-recorded. An independent fresh-context
adversarial pass adjudicated the pre-repair statement
refuted-as-stated: THEOREM 2's part 3 falsely asserted eventual
constancy of pd flags and clearances on a fixed finite word (the
CLEARANCE FENCE's witness family is that pass's counterexample), and
the pre-repair COROLLARY consequently misclassified clearance as
finite-window positional data. THEOREM 1, LEMMA A, LEMMA B's
qualified depth-run statement, LEMMA C (whose nonzero-3-adic-limit
stability step, on the proof page, that pass supplied), and the
zero post-tape access components survived the pass at full strength,
as this card records; the pass's report is not retained, and the
retained `evidence/verify/` index names only THEOREM 1, LEMMA A and
zero post-tape access as surviving. The statement on this card is the
repaired one and claims exactly what the surviving proof forces. The
repaired statement is author-recorded — not tier 1; its own
fresh-context re-verification is owed. The pass's two independent
harness legs are preserved runnable under `evidence/verify/`. A later
batch fresh-context pass on the evidence as it stood on 2026-08-01,
filed with its accepted grade at
[[theory/g1_tower/L600_post_tape_universality/evidence/verify/census_gate_record|evidence/verify/census_gate_record]],
found the 1,781,129-hop census count ungated and named no mathematical
defect on the statement; the live `extended_post_tape2.py` carries the
adjudicated exact-count gate. No novelty is claimed (standing
embargo; the components are classical and named as such — the
parity-vector bijection Terras/Everett with Lagarias's 2-adic
conjugacy, lifting the exponent at 2 — and the inverse-cylinder
construction is published in substance). The statement's SETTING
gloss "L379, tier 1" records the standing L379 held until it was
lowered on 2026-09-17; L379 has since returned to tier 1 on the
record filed under its `evidence/verify/refutation_review/`. On
2026-10-07 the statement's THEOREM 1 Consequence was corrected from
"begins three steps after the seed's last nonzero inverse-cylinder
bit" to "begins three steps after tape exhaustion (time `2q`), four
after the seed's last nonzero inverse-cylinder bit `η_{2q−1}`": the
last nonzero bit is `η_{2q−1}` and the word starts at time `2q + 3`
(THEOREM 1's first and third bullets; the bitlength count closing
THEOREM 1's proof on [_proof.md](_proof.md)).

## Known consumers

- [[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
  — the door's obstruction class is this claim's COROLLARY.
- [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]] — its
  positionality inventory derives the bank criterion inline from
  THEOREM U and reads LEMMA A's measured census as corroboration (a
  bare-id read, not a declared edge).
- [[research/spine_potential/g1_tower_kill_l527/routes/record_financing_map/_index|record_financing_map]]
  — its entry-7 fence ("not a finite-window positional law at all")
  reads this row.
- The tail-consuming instrument record — its kill test reads the
  COROLLARY.
- [[research/spine_potential/g1_tower_kill_l527/leads/surplus_demand_law/_index|surplus_demand_law]]
  — the surplus demand law's constant `c = log₂(3(M+1)H_∞)` is a
  seed-bitlength-dependent route-(ii) object in this card's trichotomy
  (tier 0, candidate).

## Roadmap

- [x] Statement, proofs, and runnable evidence minted from the
  door-facing lead (which points here).
- [x] Independent fresh-context adversarial pass — pre-repair
  statement adjudicated refuted-as-stated (THEOREM 2 part 3's
  pd/clearance eventual constancy; the COROLLARY's clearance
  misclassification); repaired: false clause excised, the CLEARANCE
  FENCE added with the pass's witness family, the COROLLARY and
  sharper form rescoped to what the surviving proof forces, the
  L326 edge declared, and the pass's harness legs adopted under
  `evidence/verify/`.
- [ ] Fresh-context re-verification of the repaired statement.

**Next:**

1. Re-verification of the repaired statement.
