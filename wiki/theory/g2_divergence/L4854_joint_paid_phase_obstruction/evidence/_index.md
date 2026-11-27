---
name: theory/g2_divergence/L4854_joint_paid_phase_obstruction/evidence
title: Common-shadow and convergent-completion certificates
desc: Verify the four pole words, six ordinary joint bursts and three symbolic ordinary convergent inputs.
tags: []
sources: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:59:53Z
---

# Common-shadow and convergent-completion certificates

[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_index|..]]

[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` by the command on
[[theory/g2_divergence/L4854_joint_paid_phase_obstruction/_index|the claim card]].
Full and quick modes perform the same exact check, normally within seconds.
All words, fractions and affine maps are in the program. It uses integer
and Fraction arithmetic with the repository Checker, and no external file,
cache, private artifact or discovery search.

Six ordinary finite lifts use r=1,2,5,17,64,257. Every one fixes the
original input and replays all four smaller positive outputs through their
specified pole words and subsequent odd bursts. It checks original payment,
the common envelope lower bound and the input prefix multipliers.

The convergent certificates use r=2,3,7. Their sources are represented
exactly as (2^(M+q)-C_W)/3^s, not expanded or fully iterated. A digitwise
modular logarithm constructs q. An independent modular equality modulo
3^(s+1), a strict integer size bound and the recomputed affine word certify
each ordinary positive source, its residue zero modulo three and its
terminal power of two. The proof explains why these equations give the
complete literal future and full envelope 15. This symbolic check avoids
allocating binary integers whose exponent is already very large; it does
not replace a required numerical check by a timeout or a guessed answer.

The checker also reconstructs the complete twenty-step source formula for
the phase-selection repair on the linked research page. All ten checks
pass under optimized Python. This is author evidence, not independent
verification or an infinite positive realization.
