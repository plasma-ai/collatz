---
name: g2_divergence/b2/L49_two_track_witness/evidence
desc: |
  Machine evidence for L49: exact-integer certification of the
  relabeling maps g, h, phi_G, phi_F with displacement bounds, track
  invariance and both cycles for all three witnesses, the
  itinerary-equals-parity-word identity, the Terras bijection,
  exhaustive Ax3 word counts (uniform C2 = 2 for S_W and S_W(m),
  8 for S_W-prime), Ax2 in integer form, Ax-P, the bad-set counts,
  and an exact-rational certificate for the logarithmic density.
tags: []
sources: []
created: 2026-07-23T20:50:00Z
updated: 2026-07-24T00:56:00Z
---

# g2_divergence/b2/L49_two_track_witness/evidence

[[g2_divergence/b2/L49_two_track_witness/_index|..]]

[[g2_divergence/b2/L49_two_track_witness/evidence/main.py|main.py]]: Exact
integer/rational verifier (no floats; ~0.1 s quick, ~1 s full): the relabeling
maps g, h, phi_G, phi_F with their displacement bounds, track invariance and
both cycles for all three witness systems, the itinerary-equals-parity-word
identity, Lemma T's parity-word bijection mod 2^k, Ax2 in integer form, the
exhaustive Ax3 word counts within budget, Ax-P, the bad-set counts, and the
logarithmic-density certificate (e^8 >= 2000 in integers, H_2000 >= 8 in
exact rationals). Default adds m = 7 and the N = 10^4 sweeps over `--quick`.

[[g2_divergence/b2/L49_two_track_witness/evidence/verify/_index|verify/]]:
Second-route check for L49, preserved from the fresh-context adversarial
verification round: an independent construction of S_W / S_W' / S_W(m) with an
exhaustive all-N extremal sweep (every N <= 30000, k <= 13, m in {3, 4, 13}), an
analytic residue-formula recount with zero orbit simulation, small-N boundaries,
and the integer Ax2 form to 10^6. Exit 0 = attack fails to kill.

***

One entry point. `main.py` re-runs every load-bearing computation of
the proof in exact integer/rational arithmetic (no floats anywhere):
the relabeling maps g, h, phi_G, phi_F checked against their defining
enumerations with the displacement bounds |4g(n) - 5n| <= 4,
|4h(n) - 5n| <= 8, |phi_G(n) - 2mn| <= 4m,
|(2m-1) phi_F(n) - 2mn| <= 2(2m-1); forward invariance of both tracks
and the four cycle transitions for each of S_W, S_W', S_W(m); the
itinerary-equals-parity-word identity on every track; Lemma T's
parity-word bijection on Z/2^k; Ax2 in the integer form
|2T(x) - x| <= 2 C1 resp. |2T(x) - 3x| <= 2 C1 at C1 = 4, 6, 11m;
exhaustive all-words Ax3 counts within the uniform C2 = 2 (S_W and
S_W(m)) and C2 = 8 stated / 3 observed (S_W'); Ax-P on S_W' and
S_W(m); the floor(N/5) and (1 - 1/(2m)) N - 4m bad-set counts; and
the logarithmic-density certificate e^8 >= 2000 (integers) plus
H_2000 >= 8 (exact rationals). The m = 3 instance runs end-to-end
always; --quick drops m = 7 and the N = 10^4 count sweeps. Runtime
~0.1 s (--quick) / ~1 s (default); deterministic; exit 0 iff every
check passes.
