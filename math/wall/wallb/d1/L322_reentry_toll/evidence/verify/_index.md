---
name: wall/wallb/d1/L322_reentry_toll/evidence/verify
desc: |
  Second-route checks for L322 from the wall steward's adversarial
  adjudication, sharing no code with the primary: leg A reproduces
  all five acts with fresh machinery (TL0 widened to odd O = 3..45,
  TL1 sign law with rotation controls, TL2 ladder with the ride
  letters-audited, TL3 certificates, SG exclusion); leg B (original
  design) derives TL2's prefix-rigidity pin WITHOUT consuming L261
  via a bit-lift cylinder solver (two-route agreement m = 1..4,
  deep rungs letter-audited). Exit 0 = green.
tags: []
sources: []
created: 2026-07-24T07:19:39Z
updated: 2026-07-24T07:19:39Z
---

# wall/wallb/d1/L322_reentry_toll/evidence/verify

[[wall/wallb/d1/L322_reentry_toll/evidence/_index|..]]

[[wall/wallb/d1/L322_reentry_toll/evidence/verify/leg_a_reproduction.py|leg_a_reproduction.py]]:
independent reproduction of TL0/TL1/TL2/TL3/SG with own affine composition, word
builders, and orbit rider; TL0 widened to odd O in 3..45; ~1 s.

[[wall/wallb/d1/L322_reentry_toll/evidence/verify/leg_b_cylinder_pin.py|leg_b_cylinder_pin.py]]:
original design: TL2's pin derived without consuming L261 -- bit-lift cylinder
solver, two-route agreement m = 1..4, direct letter audit of r_3 (91 letters)
and r_4 (121); ~0.02 s.

***

**Provenance.** Both legs were written by the wall verification
steward during the adversarial adjudication that returned NOT
REFUTED on L322 with both handoff concerns confirmed as fidelity
defects (depends_on omission of L260/L261, both consumed forms
warranted as filed; the build_heads_p6 door desc caveat) -- the
routed fixes are folded into the claim page. Committed here
verbatim, runnable, stdlib-only.

**What they check.** `leg_a_reproduction.py` -- full independent
reproduction: TL0 closed form c_u = 28 3^O - 10 2^N on odd O 3..45
with the anchor replay letter-audited; TL1 sign law re-derived (six
tight cells supercritical, cores negative and non-integral,
composite-constant law, rotation and positivity controls,
subcritical (17, 27) control); TL2 ladder (coprimality, rungs =
page pins, floor identity, budget form, no-self-funding ride with
letters audited); TL3's four certificates + in-vivo bracket; SG
exclusion exhaustive to 3e5 with entry reads at all six cells.
`leg_b_cylinder_pin.py` -- the pin without L261: a bit-lift
cylinder solver (soundness perturbation-checked on 300 random
words) constructs the unique class mod 2^(mN+1) reading
(u(19))^m || 0 and matches -a b^{-1} mod 2^(mN+1) at m = 1..4;
least members equal the rungs; BR0 price 2^(N+1) - 28
congruence-free at every tight O; O = 3 exhaustive brute {2660};
mutation sensitivity (flipping letter 17 moves the class).

**Runtime.** ~1 s (leg A) + ~0.02 s (leg B); no flags.
