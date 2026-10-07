---
name: research/models_computation/m3_survival_upper_bound_l498/doors
desc: |
  Doors of L498: the dormant tighten_the_relaxation program (deeper
  convergents improve the endpoint bound down to the entropy floor
  2^{H(log_3 2)} and no further; a bound below it must re-consume
  prefix constraints) and the dormant limit_existence program
  (upgrade the two-sided pinning to an exact-rate statement via
  uniquely ergodic cocycle machinery), whose limit an author argument
  at L47's sharp_survival door already proves equal to that floor.
tags: []
sources: []
created: 2026-07-23T16:31:07Z
updated: 2026-10-07T22:47:23Z
---

# research/models_computation/m3_survival_upper_bound_l498/doors

[[research/models_computation/m3_survival_upper_bound_l498/_index|..]]

[[research/models_computation/m3_survival_upper_bound_l498/doors/limit_existence/_index|limit_existence/]]: Dormant door: prove that lim N3(k)^(1/k) exists. The counts are
iterates of a two-matrix cocycle driven by an aperiodic Sturmian
word, so the growth is a Lyapunov-type quantity, not a Perron
root; the natural route is unique ergodicity of the irrational
rotation plus subadditive/multiplicative ergodic machinery, with
the failure points recorded here. An author argument at L47's
sharp_survival door already proves the limit equals 2^{H(log_3 2)}.

[[research/models_computation/m3_survival_upper_bound_l498/doors/tighten_the_relaxation/_index|tighten_the_relaxation/]]: Dormant door: push the certified upper rate below r3. Deeper
convergents lower the endpoint-relaxation bound only to the floor
2^{H(log_3 2)}, H the binary entropy, so any bound below that
floor must re-consume prefix constraints of the survival
condition -- the cocycle layer itself. An author argument at L47's
sharp_survival door puts the true rate at that floor, so no
exponential rate below it exists if that argument stands.
Candidate mechanisms and the honesty constraint are recorded here.

***

Two dormant programs: tightening the certified upper rate (deeper
convergents of the endpoint mechanism improve it down to the entropy
floor 2^{H(log_3 2)} and no further; only a bound below that floor
must re-consume prefix constraints) and proving that the growth
rate exists as a limit (uniquely ergodic cocycle machinery, with
the discontinuity failure point named). The
[[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival author argument]]
proves N3(k) = Theta(k^(-3/2) 2^{H(log_3 2) k}) at author standing:
the limit exists and equals the entropy floor, so no certified upper
rate below that floor is possible if the argument stands. Corrected
on 2026-10-07: this page said any strictly better upper rate must
re-consume prefix constraints, which L498's filed review (Finding 1)
showed false at the convergent 306/485.
