---
name: theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/evidence
title: "Positive source-bank delay witnesses"
desc: "Five reconstructed positive sources, full input and output envelopes, fifteen first exits, and two exact local height counterexamples."
tags: []
sources: []
created: 2026-10-27T10:00:00Z
updated: 2026-10-27T10:12:17Z
---

# Positive source-bank delay witnesses

[[theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/_index|..]]

[[theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/evidence/main.py|main.py]]: ...

***

Run:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4528_fixed_bank_exit_delay_obstruction/evidence/main.py
~~~

There are no external inputs or output files. The code reconstructs
the exact rational templates and the ordinary sources for
$b=5,8,16,32,64$. Their bit lengths are $55,78,141,264,507$.
All full envelopes use a proved complete horizon, not a truncated
maximum. The first output exits with $D\le6$, measured from
clock four, are respectively

\[
(13,13,13),\ (28,22,22),\ (46,46,46),\
(94,94,94),\ (190,190,190).
\]

All fifteen exits still satisfy $K\le2(n+1)$. This is a finite
test of allowing delayed exits, not a theorem supplying exits for
an arbitrary counterexample. The code also checks the two local
height counterexamples in the proof and the signed/quinary controls.
Failures remain active under Python optimization and return a
nonzero exit.
