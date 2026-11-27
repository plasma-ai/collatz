---
name: theory/spine_potential/L1565_shifted_mersenne_shadow_join/evidence
desc: Exact complete suffix residues, positive joining words, original-height floors and finite-shadow exponent lifts for the shifted Mersenne family.
tags: []
sources: []
created: 2026-10-28T06:40:00Z
updated: 2026-10-28T06:57:49Z
---

# theory/spine_potential/L1565_shifted_mersenne_shadow_join/evidence

[[theory/spine_potential/L1565_shifted_mersenne_shadow_join/_index|..]]

[[theory/spine_potential/L1565_shifted_mersenne_shadow_join/evidence/main.py|main.py]]: ...

***

The entry point main.py uses Python integers and the shared tools.Checker.
It checks all 256 parameter residues for the eight-step suffix pair; seventeen
positive exponents from the first twelve members of \(13\bmod32\) and the
first six members of \(13+256h\), \(h\ge1\); every original-prefix height
in the six latter samples; exponent lifts through modulus \(2^{48}\);
and exact carry failures for the native minus-three and plus-five maps.
There are no external inputs or cached success dependencies.

From the repository root:

~~~sh
uv run --no-sync python wiki/theory/spine_potential/L1565_shifted_mersenne_shadow_join/evidence/main.py
~~~

The full default calculation takes a few seconds and has no reduced mode.
The proof, not the finite sample, supplies the infinite exponent quantifiers.
