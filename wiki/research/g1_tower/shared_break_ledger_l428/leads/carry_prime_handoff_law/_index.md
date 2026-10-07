---
name: research/g1_tower/shared_break_ledger_l428/leads/carry_prime_handoff_law
desc: |
  Word-oracle payment-column vocabulary at explicit moduli (candidate,
  exactly verified): gcd(m, m') = gcd(m, 2^g − 1) — novelty is a
  source-coset functional; the mod-3 landing class is word-determined;
  the 3-part novelty schedule is a pure word functional,
  self-quenching; p ≠ 3 carriers do not quench. Claims no floor
  (ghost-evading); used alone it is accounting-only — walled; the
  licensed consumer is the word-oracle payment column.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T13:32:36Z
updated: 2026-10-07T20:48:21Z
---

# research/g1_tower/shared_break_ledger_l428/leads/carry_prime_handoff_law

[[research/g1_tower/shared_break_ledger_l428/leads/_index|..]]

***

**Status: open (tier-0 vocabulary candidate; bounds nothing by
itself).** Exact verification suite:
`../finite_modulus_closure_wall/evidence/` (sections E/F/G/H of the
congruence-forcing check script — gcd equality and the novelty menu,
mod-3 handoff, self-quenching on genuine orbits and the empty two-hop
both-pay prescription over all 125,000 mantissas m ≡ 7 (mod 8) below
10^6, and the creature replay). The p = 7 no-quench witness (seed 87:
hops `(3, 11) → (1, 19) → (3, 1)`, gap 3 both times, 7 dividing
neither 11 nor 19) is stored in that folder's witness file and is not
replayed by the script; no run log is retained there.

**The law (candidate; THEOREM U mod p).** At every anchor hop
`m'·2^{d'+g} = 3^d m + (2^g − 1)`
([[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] tier read live,
coordinates [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]):

1. `gcd(m, m') = gcd(m, 2^g − 1)` — novelty is a source-coset
   functional; forced novelty is exactly a divisor of `2^g − 1`, and
   `log2(novelty) < g` always: the channel is a gap-divisibility
   constraint, never an independent injection.
2. Mod 3: even gap ⟹ `m' ≡ 0`; odd gap ⟹ `m' ≡ (−1)^{d'+g}` — the
   landing's mod-3 class is word-determined with zero freedom.
3. Hence past the seed hop the 3-part novelty schedule is the pure word
   functional `[g_{k−1} odd ∧ g_k even]`, self-quenching: a 3-payment at
   one hop forces `3 | m'` and refunds the next — no two consecutive
   payments; a window's total is its odd→even transition count.
4. For `p ≠ 3`, `p | 2^g − 1` (ord-condition `ord_p(2) | g`): the
   mod-`p` class stream is affine-deterministic in `(seed class mod p,
   word)` and payments do NOT quench (p = 7 witness: seed 87) — the
   quench is special to the map's own multiplier.

**Explicit moduli:** 3, and the odd carriers `2^g − 1`.

**The +1 site, named.** The forcing lives in the carry residue: erase
the carry and the hop identity degenerates — both gates vanish, and the
ghost lane `E ≡ 0` has no cofactor object at all. On the `g ≡ 1` face
the carry's odd part is trivial and the law correctly degenerates to
"consecutive mantissas coprime, landing class `(−1)^{d'+1}`".

**Ghost test, passed honestly.** Finite-modulus, hence
ghost-satisfiable; the law claims NO floor — it is vocabulary in L577's
sense (bounds nothing), so the L34 ghost evades it transparently. Any
consumer claiming a floor must show its own integrality or magnitude
input at the closure wall's reopening conditions (see
[[research/g1_tower/shared_break_ledger_l428/leads/finite_modulus_closure_wall/_index|finite_modulus_closure_wall]]).

**Walled-lane honesty.** Used alone as a ledger this is
accounting-only — that lane is walled and stays walled. The licensed
consumer is
[[research/g1_tower/shared_break_ledger_l428/routes/burned_seed_word_oracle/_index|the
word-oracle route]]: a PAYMENT COLUMN on word functionals (matching that
route's own fence that synthetic comparators must be word-level), where
demand word × payment word coupling is combinatorial and priced by the
seed floor, never by congruences.

**Creature datum (inhabited-pole discipline, verified — and a sharper
fact).** The law is `3x + q`-covariant. On the creature
`q = 2^27 − 3^17 = 5077565` (word `(1023, 17, 10)`) the q-hop identity
`1023·2^27 = 3^17·1023 + q·(2^10 − 1)` holds, the even-gap handoff
holds (`3 | m' = 1023`), and the law excludes no q-object. Sharper: the
creature's unique hop is EXACTLY SATURATED — `gcd(m, m') = 1023 =
2^g − 1`, novelty 1 — a genuine cycle inhabits the saturated coset in
twin arithmetic, so any display forcing novelty > 1 across a class
covering the saturated face would exclude a living cycle: the
inhabited-pole discipline independently enforces
[[theory/g1_tower/L597_saturated_flat_family/_index|L597]]'s narrowed wall
from the q-side.

**H2/do-not-weaken status.** Per-hop and per-word identities; no size,
rate, or tending claim; any depth-quantified use carries the H2 flag
(∃-per-coset entries, never eventually-always).

**What would sharpen this.** A one-page adversarial walk of parts 1–3
(each is elementary from the hop identity); then the word-level
coupling: whether the payment column's self-quenching schedule, coupled
to a demand word through the word-block pigeonhole, prices anything the
seed floor does not already price — that question belongs to the
word-oracle route and is the only licensed consumption shape.
