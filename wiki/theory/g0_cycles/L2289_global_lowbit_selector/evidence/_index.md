---
name: theory/g0_cycles/L2289_global_lowbit_selector/evidence
desc: "Exact pair and triangle refutations, the second word's height-three obstruction, and larger-family certificates delimiting their scope."
tags: []
sources: []
created: 2026-10-26T22:19:00Z
updated: 2026-10-26T22:22:04Z
---

# theory/g0_cycles/L2289_global_lowbit_selector/evidence

[[theory/g0_cycles/L2289_global_lowbit_selector/_index|..]]

[[theory/g0_cycles/L2289_global_lowbit_selector/evidence/main.py|main.py]]: ...

***

The entry point reads the two held exponent words, reconstructs each
cycle exactly and checks every obligation stated on the refutation
page. It also checks the explicit four-point kernel certificates,
four-term unit-coefficient certificates, the second word's
height-five certificate, and the local zero relation. It reads no
cached success output and writes no files. All checks remain active
under Python optimization. The first word is checked by `--quick`;
the full run checks both words and the second word's entire
height-three family. No larger-family absence or uniform selector is
claimed.
