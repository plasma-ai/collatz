---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/full_word_contact/evidence
desc: Exact finite two-point contact determinants, saturated integer kernels, original-source prices, order transfers and center-shift controls.
tags: []
sources: []
created: 2026-10-28T13:29:20Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/full_word_contact/evidence

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/full_word_contact/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/full_word_contact/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) replays the finite domain stated in its docstring
using exact integers and rational numbers. The mathematical owner gives every
depth and gap formula. Sources are reconstructed from the final odd-bank
congruence and the complete ordinary parity word is checked. Source values,
full coefficient content, determinant identities and all quoted size signs
are exact. Floating logarithms are diagnostic output only.

The replay checks 49 rational-basis fixtures, 30 full integral-kernel
fixtures, 60 saturated kernels at orders 1 through 12 and their 55 normal
transfers, 15 center shifts, and four signed, quinary or positive controls.
Each integral-kernel transfer pass independently checks that the gcd of all
two-row minors of the coefficient kernel is one. Center shifts are checked
against the newly constructed past and future coefficient equations, as well
as against the original source value. All obligations remain active with
Python optimization enabled.

The quotient continuation additionally checks sixty normal kernels and all
330 grouped transfers at i=32, an explicit mismatched source flag and its
exact precision filters, eighteen rectangular integral kernels, and all
15,624 bounded-coefficient root controls. Modular Hermite calculations use
proved determinant multiples. Every rectangular image has complete integral
lifts, its index is checked against all two-row minors, and its entire
zero-image kernel is checked by multiplication by 3^d w-2^d. Fixed-source
canonical flags retain their ordinary roots. No discovery output is read.

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/full_word_contact/evidence/main.py
```

The full replay takes under a minute with the repository environment;
there is no reduced mode and no cached input. It neither verifies an infinite
ordinary H1 source nor proves normality or a height estimate beyond the
specified finite domain. The universal identities have written proofs in the
owning mathematical page. These are author checks, not independent review.

`util/README.md` describes the files in `util/`.
