---
name: research/g1_tower/shared_break_ledger_l428/routes/burned_seed_word_oracle
desc: |
  The burned-seed reduction: on every divergent anchor tail the
  mantissa stream eventually equals an explicit word functional, so
  the g ≡ 1 coset demand becomes a seed-free family of valuation
  identities with an effective, growing seed floor per mismatch —
  H1 realizability as a pure word problem. Serves gap g1. Posed
  sub-problem: mint the reduction (pin, collapse, oracle, floor)
  and attack the word-block pigeonhole it opens at unbounded bank.
tags: []
sources: []
status: open
created: 2026-07-29T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g1_tower/shared_break_ledger_l428/routes/burned_seed_word_oracle

[[research/g1_tower/shared_break_ledger_l428/routes/_index|..]]

***

**Status: open route (tier-0 throughout; nothing here is a claim of
record). Serves gap g1 of
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|the
map of record]].**

## The mechanism

Setting: consecutive-anchor hops of a positive shortcut-T orbit, THEOREM U
per hop ([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]], tier 0;
coordinates per [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]],
tier 0 read live). Write `D_N = Σ_{k<N} d_k`,
`A_N = Σ_{k<N}(d_{k+1} + g_k)`, and the carry sum
`C_{N+1} = 3^{d_N}·C_N + 2^{A_N}·(2^{g_N} − 1)`, `C_0 = 0`. Four legs:

1. **(P) The full-precision 3-adic pin.** Unrolling THEOREM U:
   `m_N·2^{A_N} = 3^{D_N}·m_0 + C_N` exactly, hence
   `m_N ≡ 2^{−A_N}·C_N (mod 3^{D_N})` — the seed vanishes at full
   odd-step precision. Define `R_N` as the representative of
   `2^{−A_N}C_N` in `[0, 3^{D_N})` (the residue can be 0 before the
   collapse horizon, so the closed interval convention is the correct
   one; past the horizon `R_N = m_N > 0`).
2. **(S) The size collapse.** By the bank telescope
   ([[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi)) with
   value-distinctness from L29(i): `m_N < 3^{D_N}` eventually always on
   every divergent tail, with explicit horizon `N ~ (1/2)·log2 m_0`.
   Past the horizon `m_N = R_N(word)`: the mantissa stream is an
   explicit function of the depth/gap word alone.
3. **(O) The seed-free oracle.** For a word `(d_n, g_n)`, the two per-hop
   identities `v_2(3^{d_N} R_N − 1) = g_N` and
   `v_2(3^{d_N} R_N + 2^{g_N} − 1) = d_{N+1} + g_N` (plus `R_N` odd) hold
   eventually for every divergent orbit realizing the word, and
   conversely any word satisfying them from some `N_0` is realized by the
   explicit integer `2^{d_{N_0}}·R_{N_0} − 1`. Composed with L577(E), H1
   is realizable iff some word with tending clearance satisfies the
   identities eventually always — orbit freedom eliminated.
4. **(F) The effective seed floor.** A mismatch at hop `N` forces any
   realizing orbit to have `log2 m_0 > A_N − log2(N+1)`: every fixed word
   is finitely refutable, with the floor growing without bound as the
   computation extends — a semi-decision instrument denominated in the
   ledger (`A_N` = halvings), never window length.

## Evidence (exact integers, inlined)

An exact check of (P), the pin, collapse persistence, and both oracle
identities over 3,065 seeds (odd `x < 5001` plus the `2^N − 1/−3/−5`
skeleton families through `N = 200`, 200 hops per seed): 125,294
identity/pin checks, 114,048 collapse checks, 113,735 oracle checks, zero
exceptions and no collapse reversal; the carry-sign and off-by-one
(`A_N + 1`) mutation controls fire. On the rank-1 door's escape schedule
(`d_n = n + 2`, `g ≡ 1`, all-pd, `Q_n → ∞`) identity (ii) mismatches at
all 200 stages computed; at `N = 200`, `A_200 = 20,700` and the exact
strict seed floor has 20,693 bits. (A weaker mutation — lowering the pin
modulus to `3^{D_N − 1}` — is NOT a sound control: the true congruence
implies the weaker one.)

## Lens

Completion pair: R (the telescope/budget side — the collapse is an
archimedean size statement) × Z_2/Z_3 jointly (the demanded valuations and
the pin). The `+1` enters at the Mersenne carries `2^{g_k} − 1` building
`C_N` (erase it and the pin degenerates to `m_N ≡ 0`, false) and at the
`v_2(x+1)` oracle site; the one-sidedness of the telescope error is the
plus-lane sign. Ghost input: THEOREM U's exact carry arithmetic and the
integrality of every iterate — absent on
[[theory/g2_divergence/b2/L34_ghost_ray_divergence/_index|L34]]'s ghost. The
reduction itself bounds nothing (like L577, it is vocabulary): any rate
law built on it must show where the TENDING form is consumed — the honest
candidate sites are L578(e)'s canonical next-pd windows and the φ(Q)
denomination — or file as cross-horn.

## Posed sub-problem and first probe

Mint the reduction as its own carrying claim (the four legs, with the
`[0, 3^{D_N})` convention and the sound control set), then attack the
**word-block pigeonhole**: past the horizon, hop data at depth budget `j`
is a word functional with a finite block alphabet regardless of bank size;
recurrences of a block force pin-congruences mod `3^j` — 2-power twists of
one residue — feeding L579(i)'s LTE step at UNBOUNDED bank. Named risk:
L579(i)'s subtraction consumes exact type equality; whether the valuation
step absorbs the congruence-only error against heights `2^A` is the
claim-sized work. First probe: fix `j <= 12`, enumerate blocks on long
orbits, test the separation display in exact integers — a clean toy-scale
law motivates the proof attempt; a violated display routes the program to
the mod-8 gate chain instead.

What a landing yields: with the blocks spaced `~3^j` apart in `A`-mass at
depth budget `j ~ Q/5` inside disjoint canonical windows, the per-window
cost lands in the door's own currency — the φ(Q) shape of gap g1.

## Standing debts

Novelty (checked against the preprints already examined — neither anticipates the
anchor-clearance frame — but not yet against the Bernstein 1994 /
Wirsching 3-adic lineage or Chang's companion arXiv 2603.11066): the pin
is the N-term truncation of the classical 2-adic/3-adic conjugacy; the
proposed novel composite is the eventual POINTWISE collapse and its
corollaries (oracle, floor). If the composite is found published, the
route degrades to transcription-and-cite and its value collapses to the
oracle instrument and the pigeonhole program.
