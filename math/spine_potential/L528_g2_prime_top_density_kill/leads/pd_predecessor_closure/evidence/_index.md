---
name: spine_potential/L528_g2_prime_top_density_kill/leads/pd_predecessor_closure/evidence
desc: |
  One exact-arithmetic leg. main.py rebuilds the pd predicate from
  L527's definition by backward recursion with cycle relaxation, then
  checks the per-step D3 recurrence, Lemma R (backward pd propagation
  inside a run), the case split, Lemma S and Lemma P with their
  sharpness witnesses, Lemma C's three closure properties
  (predecessor in A_{V+1}, consecutive there, interval within M) at
  V = 0..4, and Lemma H's exact length law for odd-free consecutive
  A_V pairs with the excursion depth and length bounds on the
  odd-carrying ones -- over 20,012 orbits, 1,351,813 preperiod times
  and 799,368 consecutive pd pairs. It also prints the (BRR) quantity
  the route avoids. Exits 0 iff RESULT GREEN.
tags: []
sources: []
created: 2026-07-31T11:29:20Z
updated: 2026-07-31T12:21:32Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/pd_predecessor_closure/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/pd_predecessor_closure/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/pd_predecessor_closure/evidence/main.py|main.py]]: the single leg; standard library only, exact integers throughout.

[[spine_potential/L528_g2_prime_top_density_kill/leads/pd_predecessor_closure/evidence/requirements.lock|requirements.lock]]: ...

***

Run `python3 main.py` (no arguments; about three seconds). It prints one
line per check and exits 0 only if the final line reads `RESULT GREEN`.

Every test orbit is convergent, so the leg exercises the unconditional
lemmas — the spacing law, the backward propagation, the predecessor
bound and the closure properties — and cannot exercise the
divergence-consuming steps of the theorems they feed (L29(i)'s
`x_t -> infinity` in the odd-step clause, and the S-unit injection).
Those are argument, and the leg does not pretend otherwise.

The sharpness witnesses the leg reports are load-bearing for the
statement, not decoration. The slack-0 pair for Lemma S (`n = 27`,
consecutive pd times 44 and 45, `d_{45} = 0`) shows
`2(t'-t) <= 3 d_{t'} + 2` cannot be tightened; the 398,098 equality
cases for Lemma P show `d_t <= d_{t'} + 1` cannot be tightened, hence
that the one-level inflation in Theorem C is not an artifact of the
proof.

The Lemma H lines check an exact equation, not an inequality: every
odd-free consecutive `A_V` pair sits at pd-distance 1 with length
exactly `max(1, ceil(3 d_{t'}/2))`, and every odd-carrying pair obeys
the iterated predecessor depth bound and the summed spacing bound that
the excursion-flight paragraph consumes.
