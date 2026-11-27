---
name: theory/g2_divergence/L4527_guarded_d23_affine_companions/evidence
title: "Complete D23 affine transition tables"
desc: "Exact checks of every language edge, all-one output path bounds, initial guards and cousin-map failures."
tags: []
sources: []
created: 2026-10-27T09:55:00Z
updated: 2026-10-27T10:12:17Z
---

# Complete D23 affine transition tables

[[theory/g2_divergence/L4527_guarded_d23_affine_companions/_index|..]]

[[theory/g2_divergence/L4527_guarded_d23_affine_companions/evidence/language_checks.py|language_checks.py]]: ...

[[theory/g2_divergence/L4527_guarded_d23_affine_companions/evidence/machines.json|machines.json]]: ...

[[theory/g2_divergence/L4527_guarded_d23_affine_companions/evidence/main.py|main.py]]: ...

***

Run:

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/L4527_guarded_d23_affine_companions/evidence/main.py
~~~

The input `machines.json` is the full finite mathematical table,
not a cached success report. Each row is $(c,b,q)$, representing
$y=u3^cx+b/2187$. The entry point recomputes every allowed
transition and its output parity, checks closure and the absence
of all-one cycles, then checks the exact initial guarded formulas
and the cousin-map failures. It writes no files and all failures
remain active under Python optimization. No search executable or
disposable source file is required.

The supplementary `language_checks.py` recomputes the unique cyclic
component of each of the four tables, its partial reset word, and
its products with the output languages D23, D24 and D34. Every
cyclic product component is a simple cycle with input a rotation
of $110$ or $1110$. The same entry point enumerates the sixty
integral targets furnished at clocks nine through fourteen of
$n=15775$ and checks that the complete forward closure of every
smaller positive source avoids them. These are controls on the
specified finite tables and source, not a classification of
all affine machines or arbitrary H2 inputs.
