---
name: wall/chains/L215_vr2_rotation_kill/evidence
desc: |
  Machine evidence for L215: the LTE rotation units and orders of
  Lemma R, the r = 1 rotation kill with its pinned j = 1 refutation
  table, 312 uncapped tower-certified bar-witness rotation
  certificates (max exponent E = 1435), and the mod-3^j Lemma M
  transport with excess-attainment transport in full mode.
tags: []
sources: []
created: 2026-07-23T20:39:16Z
updated: 2026-07-23T20:39:16Z
---

# wall/chains/L215_vr2_rotation_kill/evidence

[[wall/chains/L215_vr2_rotation_kill/_index|..]]

[[wall/chains/L215_vr2_rotation_kill/evidence/main.py|main.py]]: Exact
integer verifier (deterministic, ~0.2 s full): Lemma R(i)'s LTE rotation
units and g_r orders (r <= 8, resp. r <= 4, j <= 3), the r = 1 rotation kill
with both sign families forward-replayed and the pinned j = 1 refutation
table, Lemma R(iii)'s 312 uncapped tower-certified bar-witness certificates
covering every residue mod 3^j (largest exponent E = 1435), and, in full
mode, the mod-3^j Lemma M transport on all 422 primary chains plus the
excess-attainment transport on all 60 in-range (class, sign) pairs.

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green)
checks, in order: Lemma R(i) -- v_3(2^{3^{r-1}} + 1) = r and
v_3(4^{3^{r-1}} - 1) = r exactly for r <= 8, with the order of
g_r mod 3^{r+j} equal to 3^j for r <= 4, j <= 3; the r = 1 rotation
kill -- both sign families forward-replayed, the first 3^j members
realizing every residue mod 3^j exactly once for j <= 3, and the
j = 1 refutation table pinned at both signs; Lemma R(iii) -- for
r <= 4, j <= 3, both signs, the bar witness over the attainment AP
tower-certified and fully replayed, covering every residue mod 3^j
within the first 3^j AP steps, 312 single-word certificates with no
enumeration cap and largest certified exponent E = 1435; and in full
mode the Lemma M transport mod 3^j on all 422 primary chains plus the
excess-attainment transport on all 60 in-range (class, sign) pairs.
