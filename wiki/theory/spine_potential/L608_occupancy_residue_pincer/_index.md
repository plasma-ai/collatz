---
name: theory/spine_potential/L608_occupancy_residue_pincer
desc: |
  L608 (the occupancy-residue pincer): the drift arm of the three-arm
  composition is empty, by an entropy/residue pincer with explicit
  absolute constants — a high-odd parity prefix is entropy-rare and
  residue-thin (N22), so divergent-orbit class occupancy is sublinear
  (`V_k < s_k/k^2`, `k >= 4000`), forcing `sum_i d_i < 6001` and
  `|D_N| < 6003` and making N20.2 effective. All
  divergence-conditioned; H1 consumed nowhere; critical slowness NOT
  excluded; the arm-2 wall untouched. Map: T.
tags: []
sources: []
id: L608
statement: |
  Let `(x_t)` be a positive shortcut orbit, `ell` the length-class
  index (`n_1 = 1`, `n_(k+1) = ceil(3 n_k/2)`, `s_k = ceil(n_k/2)`),
  `W_k = #{i : h_i >= 1 and ell(y_i) = k}` (even passes whose halved
  value `y_i` sits in class `k` and is followed by a positive odd
  run, per N18), `V_k = #{t : ell(x_t) = k}`,
  `d_i` the per-pass drift and `D_N` the offset discrepancy of the
  derivation's conservation law. Then, exactly as recorded on the
  working lead (sections N22, N22.C, N23, N23*, N23**, N23.1), each
  at its stated fence and rung: (N22) the number of binary words of
  length `s` with at least `3s/5` ones is at most `(197/100)^s`, and
  any `L` consecutive integers contain at most `L/2^s + 1` members
  of one length-`s` shortcut parity cylinder (L601 carries the
  residue transfer); (N22.C) the exact certificate family
  (C1)-(C6) at `theta = 49/50`, `K = 4000` in cleared integer
  arithmetic; (N23) every DIVERGENT positive shortcut orbit has
  `W_k < s_k/k^2` for every `k >= 4000`, hence `sum_i d_i` finite
  and N19's arm 3 (the drift arm) EMPTY — the terminal cycle
  witnesses the necessity of the divergence hypothesis (injectivity
  is the load-bearing capacity input, N17); (N23*) unconditionally
  in the visit sense, `V_k < s_k/k^2` for every `k >= 4000` on every
  divergent orbit; (N23**) `sum_i d_i < 6001` and `|D_N| < 6003`
  with ABSOLUTE constants independent of the orbit, so the offset
  word of every divergent orbit is a bounded-remainder sequence with
  an absolute bound, and N20.2 becomes effective:
  `sum_l ||M_l alpha|| < 6033` on every divergent boundary-hit
  orbit (`alpha = 2 - log_(3/2) 2`, N5's rotation number, and `M_l`
  the pass-gap from each excursion exit to the next hit, N20.2);
  (N23.1) every divergent H1-TENDING orbit (H1 the tower horn in
  L577(E)'s TENDING form) lies in N19 arm 1 or arm 2, the
  finite-drift hypothesis of N20.2 is automatic on every divergent
  boundary-hit orbit, and on the finite-hit tail the perturbation
  `s_i = sum_(j>=i) d_j` is defined and tends to zero.
  H1 is consumed nowhere (N23/N23*/N23** hold for every divergent
  positive shortcut orbit); critical slowness is NOT excluded — a
  critically slow divergent orbit could still live in arm 2, and the
  boundary-hit arm is untouched. [map: T]
status: proved
tier: 0
lean: Collatz.L608.claim
depends_on: [L527, L529, L577, L607]
created: 2026-08-01T06:40:00Z
updated: 2026-10-07T22:51:30Z
---

# theory/spine_potential/L608_occupancy_residue_pincer

[[theory/spine_potential/_index|..]]

***

## Significance

This is the transducer program's first arm kill inside
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s three-arm
composition: the drift arm demands non-summable per-pass drift, the
pincer prices a drift-carrying class visit as simultaneously
entropy-rare (the Terras-Everett coefficient device, N22) and
residue-thin (L601's cylinder residue), and the two prices cannot
both be paid on a divergent orbit — so the arm is empty, with
absolute explicit constants and no H1 input. What survives is
exactly arm 1 (finitely many boundary hits, finite drift, walled at
the Z-wall question) and arm 2 (the boundary-hit arm, its pass-gaps
on `alpha`'s approximation ladder), and the recorded wall text there
is untouched: critical slowness is not excluded, and no pass-gap
upper bound is claimed.

## Where the work lives

The full candidate derivation and the evidence battery live in
[[theory/spine_potential/L607_transducer_carry_sustainability/derivation/_index|L607's shared derivation package]]
(sections N22, N22.C, N23, N23*, N23**, N23.1) — this card is the
claim of record for exactly that package at its filed statements;
the shared package is the derivation home. The route context and fences are on
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|afs_tape_dichotomy]].

## How to verify

The pincer legs under the shared package's `evidence/util/` (in-repo paths,
from the repository root; named content predicates; each mutation
rebuilds the certificate in-process from a mutated configuration and
must fail by name):

```
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/occupancy_pincer_check.py --out-dir /tmp/l608-pincer
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/occupancy_pincer_recheck.py
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/occupancy_constants_crosscheck.py
python3 wiki/theory/spine_potential/L607_transducer_carry_sustainability/derivation/evidence/util/occupancy_uniform_constants.py
```

`occupancy_pincer_check.py` P1-P11 carries five mutations firing by
name (`P1_ENTROPY_BASE`, `P3_PARITY_FORCE`, `P6_DIP_CAPACITY`,
`P7_SIGN_SITE_SLACK`, `P8_RESIDUE_CEILING`);
`occupancy_pincer_recheck.py` R1-R12 is the independently written
end-to-end recheck (five mutations firing by name). These two are
exit-determining. `occupancy_constants_crosscheck.py` (the
certificate re-derived, no mutation controls) and
`occupancy_uniform_constants.py` (N23**'s exact head, printed, not
exit-determining) are cross-check legs; `occupancy_mechanism_probe.py`
is CROSS-CHECK ONLY (real-orbit calibration of the pincer's
implications, labeled as such; it certifies nothing).

## Current standing

Tier 0, author-recorded: candidate proofs at their stated fences,
recorded by the authoring chain after its own adversarial audit and
an in-chain independent re-verification pass. Independent
verification beyond tier 0 belongs to the verify channel; nothing
here asserts it.

**Kernel proof.** `Collatz.L608.claim` (in
`lean/Collatz/SpinePotential/L608_OccupancyResiduePincer/`) proves the
Lean rendering of the statement and passes the universal axiom audit on
the standard trio, with no `sorry` and no `native_decide`. The
rendering takes its vocabulary, divergence notion and H1 form from L607
([[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]'s
divergence, [[theory/spine_potential/L527_g1_tower_kill/_index|L527]]'s
H1 in N23.1), states N22, N22.C (C1)–(C6) for every `k ≥ 4000`, N23,
N23\*, N23\*\* with the `6001`, `6003` and `6033` constants, and N23.1,
and proves the residue transfer itself rather than citing L601. No
independent whole-statement fidelity audit is recorded, so the kernel
proof moves no tier.

## Roadmap

- [x] Entropy/residue pincer with exact constant certificates
      (N22/N22.C), the drift-arm kill (N23), the all-visit
      unconditional form (N23*), absolute uniform constants (N23**),
      and the consequence cascade (N23.1)
- [x] Kernel proof of the whole statement's Lean rendering
      (`Collatz.L608.claim`)
- [ ] Independent fresh-context adversarial verification (tier 1 gate)
- [ ] Independent whole-statement fidelity audit of the Lean rendering
- [ ] The surviving arms: a pass-gap upper bound on arm 2 (against
      `alpha`'s ladder), or a critical-slowness exclusion — neither
      claimed here

**Next**

1. The occupancy bootstrap and its running-max/density consequences
   are the strengthening on this axis — see L609.
2. Survive the verify channel (tier 1).
