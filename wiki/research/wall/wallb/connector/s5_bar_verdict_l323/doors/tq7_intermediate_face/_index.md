---
name: research/wall/wallb/connector/s5_bar_verdict_l323/doors/tq7_intermediate_face
desc: |
  Open door: the graded intermediate faces between TQ7's two. For
  2(t-1-K)/3 < d < 2(t-1)/3 the class m == -3^{-(t-2)} + 2^d mod
  2^{d+1} has exhaustion depth exactly d and responds at least
  3d - 2(t-1-K), a bound strictly inside (0, 2K): the two faces
  are the endpoints of a graded staircase, and the graded classes
  exponentially outnumber the saturated face. Scope-bound: the
  bound is per-class from the exhaustion slot alone; tail slots
  are unpinned, so no full-spectrum claim exists.
tags: []
sources: []
status: open
created: 2026-07-23T23:50:00Z
updated: 2026-10-07T21:11:56Z
---

# research/wall/wallb/connector/s5_bar_verdict_l323/doors/tq7_intermediate_face

[[research/wall/wallb/connector/s5_bar_verdict_l323/doors/_index|..]]

***

**The observation.** TQ7 exhibits the response values 0 and 2K at
the same (t, K); it never claims {0, 2K} exhausts the spectrum —
and elementary arithmetic inside TQ7a shows it does not. Fix
(K, t) with t >= K + 8 and any integer d with
2 (t - 1 - K)/3 < d < 2 (t - 1)/3. The residue class

m == -3^{-(t-2)} + 2^d (mod 2^{d+1})

forces 3^{t-2} m + 1 == 3^{t-2} 2^d mod 2^{d+1}, so the exhaustion
depth is exactly d and the exhaustion term inside D3_7(x_K) is
3 (1 + d) - 2 (t - 1 - K) — by TQ7(a)'s max-only-grows argument
verbatim, the response is at least 3d - 2 (t - 1 - K), which the
range of d places strictly inside (0, 2K). The two-face dichotomy
is the endpoint pair of a graded staircase; a member of the
staircase quantizes the sign read into a depth meter stepping at
the rate-2/3 line — the same escalation rate the anchored depth
law [[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]]
forces at deep anchors. The graded classes (measure 2^{-(d+1)}
each) exponentially outnumber the saturated face's class (measure
2^{-v_ex}).

**Scope bounds (binding).** Everything above is exhaustion-slot
arithmetic, and its limits are part of the door's content:

1. The staircase bound is a LOWER bound per class: D3_7 is a sup
   over all future slots, and the post-exhaustion tail slots are
   not pinned by any window lemma here. No full-family spectrum
   statement follows without a tail argument, and none is made.
2. "Strictly below 2K" is per member where certified (the V1
   evaluator on realized members), not class-wise: a tail
   coincidence on a finer sub-class could saturate a member whose
   exhaustion term alone would not.
3. The verdict is unthreatened a fortiori: every response on the
   family lies in [0, 2K], so Lemma AB's window beta_7 <= 5/272
   absorbs every intermediate face by the same arithmetic that
   absorbs the saturated one.

**What would advance it.** A filed intermediate-face lemma — the
graded classes with constructive membership, per-member exactness
by the certified evaluator on a committed grid, and the spectrum
corollary scoped to below-depth-t members — turns the binary sign
flag into a quantized depth meter. Its value beyond an instrument
refinement is a coupling: whether the meter's graded responses
price against the deep-ladder undercut calculus
([[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]],
[[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]])
is prospective — no coupling lemma exists, and the door stays open
on exactly that question.
