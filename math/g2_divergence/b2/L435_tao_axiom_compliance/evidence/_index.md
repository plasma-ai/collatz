---
name: g2_divergence/b2/L435_tao_axiom_compliance/evidence
desc: |
  Machine evidence for L435: exhaustive tight joint box counts for
  genuine T, T_minus (error <= 3) and S_W (error <= 7) at sampled
  (k, m); the theta = id evolution; the T_3 orbit facts; and the S*
  ghost certificates -- forced phase v3 identity, box membership,
  envelope, C4 = 13 slack, and the concentration floors -- all in
  exact arithmetic.
tags: []
sources: []
created: 2026-07-23T22:49:18Z
updated: 2026-07-24T00:56:00Z
---

# g2_divergence/b2/L435_tao_axiom_compliance/evidence

[[g2_divergence/b2/L435_tao_axiom_compliance/_index|..]]

[[g2_divergence/b2/L435_tao_axiom_compliance/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.1 s, full ~0.4 s at N = 3*10^4): exact
checks of the theta = id evolution along T_b orbits (b in {1, -1, 5}),
exhaustive joint box counts for genuine T and T_minus (worst error <= 3) and
S_W (<= 7) at sampled (k, m), the T_3 orbit facts behind the impossibility
proof, the S* ghost-ray certificates (envelope, forced phase, box membership,
C4 = 13 slack, concentration floors), and the S_W order isomorphism, conjugacy,
and F-track floor.

[[g2_divergence/b2/L435_tao_axiom_compliance/evidence/verify/_index|verify/]]:
Second-route check for L435, preserved from the fresh-context adversarial
verification round: an all-N joint-box extremal sweep (exact deviation extremes
over every N <= 20000 at three (k, m) pairs for genuine T, T_minus, and S_W),
ghost certificates recomputed via exact rationals, and the Ax4^M algebra probed
directly on the mixed (1, 7) menu. Exit 0 = attack fails to kill.

***

One entry point. `main.py` verifies the verdict table's load-bearing
computations in exact integer/rational arithmetic (no floats): the
theta = id evolution along T_b orbits (b in {1, -1, 5}); exhaustive
joint box counts -- all words and residues within each sampled
(k, m) pair -- for genuine T and T_minus (worst error 5/6 <= 3 at
N = 3*10^4) and for S_W (worst 4/3 <= 7); the T_3 orbit facts and
constraint replay behind the impossibility proof; the S* ghost ray
by exact ceil recursion with the envelope 2^i (d_i + 2) <= 6 * 3^i,
the forced-phase valuation v3(theta(g_i) + 1) = i (mod 3^45,
i <= 40), box membership iff i >= m (m <= 12), the stabilized value
-1, the C4 = 13 slack certificate (count_G(N) + 3)^2 <= 169 N, and
the concentration floors as exact power comparisons; and the S_W
order isomorphism, track invariance, conjugacy, and F-track floor
spot-checks. Runtime ~0.1 s (--quick) / ~0.4 s (default,
N = 3*10^4); deterministic; exit 0 iff every check passes.
