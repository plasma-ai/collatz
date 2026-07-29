---
name: wall/chains/L234_wall_datum_point/evidence
desc: |
  Machine evidence for L234: the coordinate identity at precision
  2^200, the sigma-ray closed form and exact rate, pole separation
  and the forced letter flip, the full selector truth table with
  q >= 5 witnesses, the anchoring census, the port-depth-zero
  legs, the blind first-exit reconstruction, the ord/sigma-phase
  calibration, the twin involution, the anchors-on-the-shell law,
  the tower identity with point = channel evaluation, and the
  closed-chain specialization.
tags: []
sources: []
created: 2026-07-23T21:22:19Z
updated: 2026-07-23T21:22:19Z
---

# wall/chains/L234_wall_datum_point/evidence

[[wall/chains/L234_wall_datum_point/_index|..]]

[[wall/chains/L234_wall_datum_point/evidence/main.py|main.py]]: Exact checks
of the family M_{q,c} against the point p_{q,c} = -c/q at 2-adic precision
2^200: the coordinate identity v_2(x - p) = v_2(qx + c) on odd-x grids, the
sigma-ray closed form and rate, pole separation with the forced letter flip,
the K1-K4 truth tables (anchoring, port depth zero, blind reconstruction), the
ord_{2^j}(3) calibration, the twin involution, the tower identity along
forward segments (q in {3, 5, 9}, both signs), and the closed-chain
specialization on the three small cycles. ~0.2 s quick, ~0.5 s full.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0
= green; ~0.2 s in `--quick` mode, ~0.5 s full) checks, in order:
the coordinate identity v_2(x - p) = v_2(qx + c) on a signed odd
grid at six q values, both signs, precision 2^200; the sigma-ray
closed form sigma^N(x) = 4^N x + (4^N - 1)/3 with its exact rate
v_2(sigma^N(x) + 1/3) = 2N + v_2(x + 1/3); pole separation
|p+ - p-|_2 = 1/2 with the forced letter flip e >= 2 on the shell
and the shell's congruence description at q = 3; the K1 selector
truth table over q in {3, 5, 7, 9, 11, 13} (sharp two-sided flip
iff q < 4, e = 2 ascent and descent witnesses at every q >= 5); the
K2 anchoring census (mirror flip on the mirror shell for x > 1, the
x = 1 fixed-point fence, conjugated covariance); the K3
port-depth-zero legs (static congruence plus pure order arithmetic,
no orbit iteration); the K4 blind reconstruction (closed-form
(3,+1) first exit 3^(v-1) 2u - 1 and blind (3,-1) descent, both
confirmed against the dynamics); the calibration closed forms
(ord_{2^j}(3) = 1, 2, 2, 4, 8, 16 and the sigma-phase formula); the
twin involution with instance-pole distinctness; the
anchors-on-the-shell law; the tower identity with the point =
channel evaluation R(w) = q^(r-1) P_w(1/q) and the alternating
X -> -X bridge at q in {3, 5, 9}, both signs; and the closed-chain
specialization on the three small cycles. FENCES: nothing 3-adic is
checked; F2 is checked only in its pointwise congruence form (the
omega-limit context is L29's); check 8 verifies the closed forms,
not the solved cell data they calibrate against (L50's). `--quick`
shrinks only grid sizes and depths; every identity is checked
exactly in both modes.
