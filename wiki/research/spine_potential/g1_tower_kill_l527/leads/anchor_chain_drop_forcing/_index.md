---
name: research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing
desc: |
  The anchor-chain non-dropping run bound (candidate proof): DL-6's
  mechanism run on the Φ-anchor chain through the dictionary's empty
  EARLY branch and FLOOR-refined wash — (3/2)((5/3)^m − 1)(h_a − 1) ≤
  24H_a + 30m + C_FLOOR — so depth-DROPPING undercuts are forced.
  Non-dropping strictly exceeds cascades (162 witnesses, 7 strictly
  deeper, seed 308443 audited). N5's drop demand self-audited down
  to an accounting display; two dead routes
  certified; the pose re-aimed at the J > 0 coset event.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-30T12:56:59Z
updated: 2026-10-07T20:55:12Z
---

# research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/anchor_chain_drop_forcing/evidence/_index|evidence/]]: Three exact-arithmetic checks: anchor_chain_drop.py verifies §1's
per-step laws (DL-1, DL-4, the FLOOR bridge, the non-dropping step
law) and the telescoped geometric display on every maximal
non-dropping run, with honest control accounting;
n5_drop_demand.py verifies §2b's per-step law on 8,759 steps and its
telescoped display on 4,908 windows; n2_refuted_verify.py re-hunts
and fully audits §2's non-dropping non-cascade witnesses. main.py
runs all three and exits 0 iff every PASS line prints.

***

**Status: open (tier 0, author-recorded throughout). Ladder labels are
carried exactly as marked — §1 and §2b are candidate proofs awaiting
adversarial audit; nothing here is a claim of record. Vocabulary: the
[[research/spine_potential/g1_tower_kill_l527/leads/undercut_clearance_dictionary/_index|undercut_clearance_dictionary]]
lead (cited below as "the dictionary", blocks (A)–(D)).**

## 1. The theorem (candidate proof awaiting adversarial audit)

Setting and notation as in the dictionary. On a divergent positive
`T`-orbit in the H1-TENDING regime, read at its free Φ-anchors
`p_0 < p_1 < …`, write `h_i = v(x_{p_i})`, `H_i = log2 m(x_{p_i})`,
`k_i` = the L334 repay of `p_i`, `D_i = v(x_{k_i})`. Call step `i`

- **NON-DROPPING** when `h_{i+1} ≥ D_i` — every cascade step
  `p_{i+1} = k_i` is non-dropping, with equality;
- **DROPPING** when `h_{i+1} < D_i`.

**Claim.** For any consecutive run of `m` non-dropping steps starting at
a late deep anchor `p_a`,

```
(3/2)·((5/3)^m − 1)·(h_a − 1)  ≤  24 H_a + 30 m + C_FLOOR ,
C_FLOOR = (24/ln 2) Σ_k 1/x_k  <  ∞   (L683, tier 0).
```

Hence `m = O(log(H_a + C_FLOOR))`: non-dropping runs are FINITE, and
**dropping steps occur infinitely often**.

**Proof.** (1) L334(DL-1) gives `3D_i ≥ 5h_i − 2`, so on a non-dropping
step `h_{i+1} − 1 ≥ D_i − 1 ≥ (5/3)(h_i − 1)`. (2) L334(DL-4) with
(DL-0) gives `24 H(x_{k_i}) ≤ 24 H_i + 31 − h_i`. (3) `Λ = 39a + 24H`
exactly, and the FLOOR-refined wash (the dictionary's (C)) gives
`39h_{i+1} + 24H_{i+1} < 39D_i + 24H(x_{k_i}) + b(x_{p_{i+1}})`; on a
non-dropping step `h_{i+1} ≥ D_i`, so
`24H_{i+1} < 24H_i + 31 − h_i + b(x_{p_{i+1}})`. (4) Telescope, use
`Σ_{i=a}^{a+m−1}h_i ≥ (3/2)((5/3)^m − 1)(h_a − 1) + m`, `H ≥ 0`, and
`Σ b ≤ C_FLOOR`. The left side is geometric in `m`, the right linear. ∎

**Exactly what is new.** The mechanism is L334(DL-6)'s verbatim. DL-6
applies it to the REPAY chain and concludes cascades are finite; this
applies it to the Φ-ANCHOR chain and concludes a strictly larger class
of runs is finite. Two inputs make that possible, neither of them in
DL-6: the dictionary's (A), which proves the EARLY branch empty so the
two chains interleave in exactly one way; and the dictionary's (C),
which turns the undercut's `Λ`-step into a SUMMABLE-error bridge via
L683 so the headroom recursion survives crossing a non-cascade step.
**Net content: DL-6's forcing sharpens from "undercuts are forced" to
"DEPTH-DROPPING undercuts are forced."**

**Killed-lane check, run before filing.** This does NOT reopen the
walled H-REC/H-DROP lane
([[research/g1_tower/recycling_funnel_l427/routes/moving_threshold_bridge_height/_index|moving_threshold_bridge_height]],
the `t_{i+1} < 102 t_i + 89` / drop-floor pair) and does not resurrect
the retracted
[[research/g1_tower/break_rewrite_dissolved_l379/doors/terminal_depth_drop_bit/_index|terminal_depth_drop_bit]]
door on L379: no increment sign is assumed anywhere and no extra
per-return bit is minted. Every sign used is an exact identity or a
verified inequality (DL-1, DL-4, the dictionary's (C)).

**Scope.** Not a kill; opens no door on its own; asserts nothing about
whether divergent orbits exist.

## 2. The class is non-empty: "every undercut drops" is DISPROVED

On the 1,523-seed battery the non-dropping class and the cascade class
coincide exactly (`nondrop = 574 = cascade`, `drop = 1145 = undercut`),
which invites the conjecture that every undercut target is strictly
shallower than its repay. **It is false.** Over every odd seed below
400,000 plus `2^N − c` and `3·2^N − c` skeletons (`N = 20…300`,
`c ∈ {1,3,…,13}`), 30,638 undercuts scanned:

- **162 counterexamples** with `h(p') ≥ D(k*)`;
- of which **7 have the target STRICTLY DEEPER than the repay** —
  genuine non-dropping NON-CASCADE steps;
- `D − h(p')` histogram (lowest values):
  `-1: 7, 0: 155, 1: 6520, 2: 9440, 3: 6951, 4: 3912, 5: 1762, …`;
- the first counterexample is at seed 6139, past the battery's
  small-seed range, which is why the battery missed the class entirely.

Fully audited witnesses
([evidence/n2_refuted_verify.py](evidence/n2_refuted_verify.py)), e.g.
**seed 308443**: `p = 0 (h=2, x=308443)`, `k* = 3 (D=3, x=346999)`,
`p' = 17 (h'=4, x=138959)`, `K = 32`, anchor list `[0, 17, 29, 32]`;
`p'` is the next anchor after `p`; all three points pd;
`Φ(p') < Φ(k*)`; the first pd time after `p` is exactly `k* = 3` as
§1's dictionary requires. Also seeds 162471, 324943, 365561, 370671
(two distinct orbit configurations, several seeds each).

**Consequence for §1: N1 is non-vacuous and strictly stronger than
DL-6.** The class §1 finitizes is demonstrably larger than the cascade
class. And §1's recursion is exercised on that class: on every
strictly-deeper witness, DL-1 (`3D ≥ 5h−2`), DL-4 in exact integer power
form, the FLOOR bridge as a strict rational inequality, and §1's
non-dropping step law were each verified to hold.

Residual quantitative shape (computational evidence only): non-dropping
steps are rare, 162 of 30,638 ≈ 0.53%. No density bound is proved.

## 2b. The globally additive depth-drop demand (N5)

Dropping the non-dropping restriction from §1's step 3 gives, for every
`N`,

```
39 · Σ_{i<N} (D_i − h_{i+1})  >  Σ_{i<N} h_i − 31 N − 24 H_0 − C_FLOOR ,
```

and since non-dropping steps contribute `≤ 0`, the DROPPING steps alone
supply it. Under H1-TENDING `h_i → ∞`, so the right side grows
superlinearly in `N`: **the anchor chain must give back, in depth, at
least about `1/39` of its own accumulated depth.** Proof: the same three
ingredients as §1 (`Λ = 39a + 24H` exact; the FLOOR-refined wash; DL-4),
telescoped with `H_N ≥ 0` and `Σ b ≤ C_FLOOR`.

**Sharpened dichotomy.** Split the drop total by whether the target lies
inside the repay block (`h_{i+1} ≥ ⌈Q_{t_i}/5⌉`) or beyond its exit. An
internal drop is paid in actual Φ at rate `δ_13` per unit of depth
(L332(AW-2) on the climb steps, the dictionary's (D) mechanism) and must
be replenished pre-repay because `Φ(p_i) ≤ Φ(p_{i+1})`; and an internal
drop satisfies `D_i − h_{i+1} ≤ J_i`. Hence: either `ΣJ_i = ∞`, and the
internal drops each cost `δ_13` of pre-repay replenishment; or
`ΣJ_i < ∞`, and the EXTERNAL drops must supply the whole divergent
demand. On realized terrain the external share of the total drop is
about 16% (1,824 of 11,571 units over 20,023 seeds).

**Self-audit on N5, applied before this goes anywhere (it downgrades the
framing).** N5's derivation closes by imposing `H_N ≥ 0` — the bank
cannot go negative. **N4 shows that exact input is the tautology
`d ≤ log2 y`.** So N5 is an ACCOUNTING consequence, and it inherits N4's
wall: by itself it cannot produce a toll, and it is inside the
[[research/spine_potential/g1_tower_kill_l527/leads/record_drop_is_free/_index|record_drop_is_free]]
/ accounting-only fence. What N5 legitimately is: a correct additive
BOOKKEEPING DISPLAY that localizes the demand onto the external branch
and makes the attack's qualitative dichotomy quantitative. What it is
NOT: a new resource constraint. Anyone composing it must supply a
genuinely non-accounting input — the same requirement N4 states.

Concretely, the driver of N5's right-hand side is DL-4's per-step bank
loss `h_i − 31`, accumulated over the chain; the drops refund it at 39
units of bank per unit of depth dropped. Nothing in that exchange is
short of what the orbit can pay, which is why the display is satisfiable
and why no contradiction follows. The arithmetic of the exchange was
checked rather than a mismatch assumed, and there is no mismatch.

Ladder label: **candidate proof awaiting adversarial audit**;
machine-checked per step on 8,759 steps and telescoped on 4,908 windows
([evidence/n5_drop_demand.py](evidence/n5_drop_demand.py), prints
`N5 DROP-DEMAND CHECK PASS`).

## 2c. Two dead routes, certified — do not re-run

1. **L578(e)'s pd-anchor score telescope** `Σ(5δ_n − Q_n) = S_a − S_b`
   carries no rate information: `3 log2(3/2) = 1.7548... < 2` forces
   `S_n = 3δ_n − 2p_n → −∞` on EVERY orbit unconditionally, so the sum
   diverges with no hypothesis.
2. **The bank telescope cannot become a toll.** L579(vi)'s telescope is
   logically the exact `y`-value accounting
   `log2 y_{r_N} − log2 y_{r_0} = (L3−1)O_N − E_N + Σε_n`
   (a strict sharpening of L334(DL-2), whose even-step bound
   `y' ≤ (2/3)y` gives only `−(L3−1)E`). Since
   `log2 m_N = log2 y_{r_N} − d_N`, "bound the bank above" is literally
   "make the depth track the log-value", i.e. H1's own open content. The
   inequality one extracts by imposing `m_N ≥ 1` —
   `Σ(L3 d_n − d_{n+1}) ≥ E_N − log2 m_0 − Σε_n` — is, after
   substitution, exactly the tautology `d_N ≤ log2 y_{r_N}`. **So no
   refinement of the telescope's error term, including the FLOOR repair,
   can turn it into a toll**; the FLOOR repair is a correct
   strengthening but it does not weaken the accounting-only wall by one
   bit. Any pre-repay supply bound must come from outside the bank
   accounting.

## 3. The pose this generates (the successor question, in the door's currency)

Compose §1 with the dictionary's (D) saturated branch. At a saturated
repay (`J_i = 0`, i.e. `D_i = ⌈Q_{t_i}/5⌉`) a forced dropping step
reads, in the CLEARANCE currency,

```
⌈Q_{s_{i+1}}/5⌉ = h_{i+1} < D_i = ⌈Q_{t_i}/5⌉ ,
```

i.e. the target block's clearance falls strictly below the repay
block's, infinitely often — while H1-TENDING demands `Q → ∞` eventually
always along pd anchors (L577(E)), and the dictionary's (A)
`3D_i = Q_{s_i} + 2τ_i` escalates the repay's clearance by a factor
≥ 5/3 across every window. So an H1 orbit in the saturated branch must
repeatedly finance a ≥5/3 clearance RISE across `[e_{s_i}, r_{t_i}]`
and then GIVE PART BACK before the next source.

**POSE.** Denominate rise and give-back in L578(e)'s currency — even
steps `E_n` and bank increments `|Δ log2 m|` on the CANONICAL NEXT-PD
witness windows, which are pairwise disjoint and therefore additive —
and decide whether the two budgets are compatible on a divergent
H1-TENDING orbit.

Why this is inside the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door's bar rather than outside it: the currency is globally additive by
construction. Why the near-neutral obstruction (the near-neutral
schedule family, exercised in the dictionary lead's evidence) does not
pre-kill it: that family refutes a UNIFORM LOCAL toll as a function of
source clearance; it says nothing about a GLOBAL rise/give-back budget
over disjoint windows.

**Instrument gap, named.** The rise side is available (the dictionary's
(A) exact `3D_i = Q_{s_i} + 2τ_i`, plus L578(b)/(c)'s financing caps).
The give-back side needs a LOWER bound on the cost of a clearance drop,
and every instrument currently on the front is an identity or an upper
bound.

**Dead routes already certified for this pose: see §2c.**

**The successor re-aim (conjecture-with-reduction-target).** The
arithmetic injection site is the `J > 0` event: an over-deep landing is
a 2-adic coset event (THEOREM U's coset reading, L428, an open row)
whose score cost is free but whose COSET cost is unpriced; the pd-block
chain telescope (the dictionary's clause (v)) guarantees the event
stream — rate `(c/5)ΣD`, sizes `→ ∞` — against one fixed 2-adic seed.
Price the coset cost of forced over-depth — through the C2–C6 admission
filter — or wall it.

**The successor pose is answered — walled.** The `J > 0` coset cost is
priced on the
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]
door by two obstruction records: the coset re-read is dead (forced
over-depth has zero additional coset codimension — `J > 0` cuts no
residue class beyond the word cylinder), and the one clean surviving
currency, first-occurrence prime support, is rate-class slack, with
exact reopening conditions. The surviving successor is the density-form
fresh-event rate law those records name.

## Runnable check

[evidence/main.py](evidence/main.py) runs the three checks with the
running interpreter and exits 0 only if each prints its PASS line.

- [evidence/anchor_chain_drop.py](evidence/anchor_chain_drop.py)
  (imports the definitions from `independent_converge_check.py` in the
  same directory; standard library only, exact integer/`Fraction`
  arithmetic) verifies on the 1,523-seed battery: DL-1 escalation
  (1,719/1,719); DL-4 as the exact integer power form
  `m(k_i)^24 2^{h_i} ≤ m(p_i)^24 2^31` (1,719/1,719); the FLOOR bridge
  as an exact rational strict inequality at all 1,145 undercuts; the
  non-dropping step law at all 574 non-dropping steps; and the
  telescoped geometric display on every maximal non-dropping run.
  Printed first line: `ANCHOR-CHAIN DROP CHECK PASS`.
- [evidence/n5_drop_demand.py](evidence/n5_drop_demand.py) verifies
  §2b's per-step law on every step and the telescoped display on every
  window's full chain, and splits the drop total into its internal and
  external parts. Prints `N5 DROP-DEMAND CHECK PASS`.
- [evidence/n2_refuted_verify.py](evidence/n2_refuted_verify.py)
  re-hunts §2's witness class (via the shared generator in
  `n2_hunt.py`) and audits every strictly-deeper witness in detail,
  asserting DL-1, DL-4, the FLOOR bridge, and §1's non-dropping step
  law on each. Prints
  `N1 step law holds on every strictly-deeper witness.`

**Control honesty, carried into this filing.** Two of four planted
mutations fire (tightening DL-1's `5h−2` to `5h+1`; reversing the FLOOR
bridge's direction). Two do NOT: deleting the `+31` allowance, from DL-4
and from the non-dropping step law, still holds on every battery
instance, because that allowance is never consumed on realized battery
terrain. Those two controls are therefore
**uninformative on this battery, not failed falsifiers** — the script
says so in its own output rather than asserting a firing it cannot get.
