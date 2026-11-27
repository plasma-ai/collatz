---
name: theory/g0_cycles/L2722_full_u_physical_pair_obstruction/evidence
desc: "Exact author replay of the complete 612-letter input, full U, all physical and S differences, strict repairs, and integer controls."
tags: []
sources: []
created: 2026-10-28T15:35:00Z
updated: 2026-10-28T15:37:58Z
---

# theory/g0_cycles/L2722_full_u_physical_pair_obstruction/evidence

[[theory/g0_cycles/L2722_full_u_physical_pair_obstruction/_index|..]]

[[theory/g0_cycles/L2722_full_u_physical_pair_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2722_full_u_physical_pair_obstruction/evidence/main.py
```

The complete exponent list in `assets/word.json` is the sole mathematical
input. It was obtained by exact replacements of integer U-anticycle segments,
including relocation of compatible self-loop edges. The checker does not
trust or replay that discovery procedure. It evaluates the defining closed
word sum at every physical rotation, then checks the stated finite properties
with integer and Fraction arithmetic. It uses only the standard library and
the repository's Checker and evidence_parser.

The default is the full check: all physical pairs, all half-period S pairs,
the named strict repairs, the actual minimum-root interval, both same-source
closure identities and the native integer controls. Expected runtime is under
a minute, with less than 512 MiB. The driver writes no files and its checks
remain active under Python optimization. It proves no uniform supplier and
claims no independent verification.
