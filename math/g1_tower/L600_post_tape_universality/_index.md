---
name: g1_tower/L600_post_tape_universality
desc: |
  L600 (post-tape universality, the finite-window obstruction
  theorem): every finite word of positional anchor-stream data —
  parities, depths, gaps, bank comparisons, regime/exit types,
  stretch lengths, 3-adic writes, pd flags, clearance thresholds —
  is realized on a positive integer orbit strictly after tape
  exhaustion, with access payment exactly 0. No finite-window
  positional conditioning forces a new inverse-cylinder bit; deletes
  a class of proofs, kills nothing. Map: T.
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
  [[g1_tower/L577_anchor_clearance_reduction/_index|L577]]; THEOREM U
  ([[g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 1,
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
  begins three steps after the seed's last nonzero inverse-cylinder
  bit.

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
  Hence `v_3(m_i)`, and therefore the corrected write
  `W_3 = max(0, v_3(m') − v_3(m))`, is determined by the window word
  together with that fixed residue.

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
     LEMMA A holds at every hop, and by LEMMAS A–C every bank
     comparison, regime/exit classification, exit type, stretch
     length, 3-adic write, depth profile, pd flag and clearance in
     the window takes its positional value — the same values for all
     large `t`. (The stability is asymptotic in the representative —
     "for all large `t`" — not immediate.)

  COROLLARY (the exact obstruction class). No theorem of the form

      [any finite window of positional anchor-stream data — parity
       word, depths, gaps, bank comparisons, regime/exit types,
       stretch lengths, 3-adic writes, pd flags, clearance
       thresholds]
          ⟹  I_J ≥ 1

  is true. Any proof of the surviving target must consume at least
  one input that is NOT positional on a finite window:

  - (i) the infinite tail itself — divergence, or H1's
    eventually-always quantifier on the infinite pd suffix;
  - (ii) the seed's own bitlength — i.e. a statement non-uniform in
    the orbit, which is exactly the per-orbit ineffective variant
    [[spine_potential/L527_g1_tower_kill/leads/ineffectivity_quantifier_note/_index|ineffectivity_quantifier_note]]
    admits;
  - (iii) archimedean data comparing the orbit to its own seed (`x_N`
    against `n`), which the cross-horn entry-6 fence pre-kills
    through L326.

  SHARPER FORM OF THE SAME FACT. `I_J` is not a function of the block
  at all: the same finite block word has a realization with
  `I_J ≈ |word|/2` (the minimal lift `R_H`) and one with `I_J = 0`
  (THEOREM 2). It is a property of *where in the seed's binary
  expansion the block sits*, so an additive per-exit ledger cannot
  carry it as a summand over positional conditioning. [map: T]
status: proved
tier: 0
depends_on: [L527, L577, L379]
created: 2026-07-30T05:50:00Z
updated: 2026-07-30T05:50:00Z
---

# g1_tower/L600_post_tape_universality

[[g1_tower/_index|..]]

[[g1_tower/L600_post_tape_universality/_proof|_proof]]: Proofs for post-tape universality: THEOREM 1 (the 2-adic
isometry of q -> (9^q-1)/8 composed with parity-cylinder lifting
and the explicit Mersenne prefix), LEMMAS A-C (bank direction,
depth profile, 3-adic writes positional), and THEOREM 2 (access
zeroing with asymptotic window stability).

[[g1_tower/L600_post_tape_universality/evidence/_index|evidence/]]: Exact checks for post-tape universality: THEOREM 1 verified
end-to-end on all 1,023 odd-start words at H <= 10; THEOREM 2 on
six words at t = 0..3 with access 0; LEMMA A's positional bank
prediction at 1,781,129 census hops with 0 disagreements; LEMMA C
residue constancy and the type-B post-tape non-vacuity witness.

***

**Area frame.** [[g1_tower/_index|The g1_tower chapter frames the
record-increment program this obstruction theorem closes]].

## Significance

The finite-window obstruction theorem of the record-increment design.
The COROLLARY is the exact obstruction class the rank-1 door consumes
([[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]):
no finite-window positional conditioning forces a new inverse-cylinder
bit, so any proof of the surviving target must consume (i) the
infinite tail, (ii) the seed's own bitlength, or (iii) archimedean
orbit-vs-seed data — and (iii) is pre-killed through L326 by the
cross-horn entry-6 fence. An obstruction theorem: it deletes a class
of proofs and proves nothing else (the fence below). The door-facing
lead this row was minted from
([[spine_potential/L527_g1_tower_kill/leads/post_tape_universality/_index|post_tape_universality]])
keeps the obstruction class as the door consumes it.

## How to verify

[_proof.md](_proof.md) carries all five proofs: THEOREM 1 via the
LTE-at-2 isometry of `q ↦ (9^q − 1)/8` composed with the
parity-cylinder bijection and the explicit Mersenne prefix; LEMMAS
A–C; THEOREM 2; the COROLLARY's contradiction shape. Consumed rows:
[[g1_tower/L379_break_rewrite_dissolved/_index|L379]] (tier 1, fenced
— THEOREM U hop identity only, consumed by LEMMA A), L527's own
definitions (`D3`, pd —
[[spine_potential/L527_g1_tower_kill/_index|L527]]), and
[[g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s anchor
setting. Classical, statement-level, untranscribed: the parity-vector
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

## What this does NOT establish

It proves nothing about any divergent orbit, and nothing about H1 or
L527. It is an obstruction theorem: it deletes a class of proofs.
Every seed it constructs is an ordinary (convergent, as far as
anything here shows) positive integer. It is explicitly NOT an L527
kill.

## Current standing

Proved, tier 0 — author-recorded. Warrant honesty: THEOREM 1 carries
one non-author within-chain pass; THEOREM 2 and LEMMAS A–C are
author-recorded with within-chain machine verification; not tier 1;
the independent fresh-context adversarial pass is commissioned (the
standing verify docket). No novelty is claimed (standing embargo; the
components are classical and named as such — the parity-vector
bijection Terras/Everett with Lagarias's 2-adic conjugacy, lifting the
exponent at 2 — and the inverse-cylinder construction is published in
substance).

## Known consumers

- [[spine_potential/L527_g1_tower_kill/doors/break_ledger_rate/_index|break_ledger_rate]]
  — the door's obstruction class is this claim's COROLLARY.
- [[g1_tower/L601_tape_infinitude_form/_index|L601]] — its
  positionality inventory cites LEMMA A for the bank direction.
- [[spine_potential/L527_g1_tower_kill/routes/record_financing_map/_index|record_financing_map]]
  — its entry-7 fence ("not a finite-window positional law at all")
  reads this row.
- The tail-consuming instrument record — its kill test reads the
  COROLLARY.

## Roadmap

- [x] Statement, proofs, and runnable evidence minted from the
  door-facing lead (which now points here).
- [ ] Independent fresh-context adversarial verification
  (commissioned).

**Next:**

1. The commissioned fresh-context verification pass.
