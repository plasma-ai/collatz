---
name: theory/g0_cycles/L8661_depth_four_nonliteral_closure
desc: >-
  L8661: A primitive 29-row greatest depth-four subsolution has every
  value at least 31 and a single nonzero closing loss of 32.
tags: []
sources: []
id: L8661
statement: >-
  For the primitive cyclic word
  e=(1,1,1,3,1,2,6,1,1,1,1,2,2,1,2,1,1,2,1,1,1,2,3,1,1,2,1,2,1),
  of length 29 and sum 46, the greatest subsolution in L8660 with
  b=4 and L=3 is
  z=(463,695,1043,1565,587,881,661,31,47,71,107,161,121,91,137,
  103,155,233,175,263,395,593,445,167,251,377,283,425,319).
  Its only nonzero loss is r_28=32. Every phase realizes the prescribed
  next four exact valuations, but z is not a literal unit cycle. The
  same word has an empty depth-five envelope with cutoff three.
status: proved
tier: 0
depends_on: [L8660]
created: 2026-10-28T00:02:33Z
updated: 2026-10-28T00:02:33Z
---

# theory/g0_cycles/L8661_depth_four_nonliteral_closure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8661_depth_four_nonliteral_closure/_proof|_proof]]: The displayed actual path closes with slack 32, survives every depth-four domain, and is removed by exact depth-five projection.

***

This is an explicit obstruction to the inference from shallow exact
itineraries, integer shared values and greatest-subsolution closure to
literal forcing one. It does not refute the positive cycle target or
the use of longer prefixes.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives the
exact check and its retained defining arrays. No independent tier is
claimed.

## How to verify

The
[[research/g0_cycles/shared_integer_values/closed_subsolutions/_index|depth-four countermodel section]]
states every value and label. Its
[[research/g0_cycles/shared_integer_values/closed_subsolutions/evidence/_index|evidence entry point]]
reconstructs the actual path, every rotated prefix congruence, the
greatest envelope and the empty depth-five envelope in both default
and quick modes. The checks remain active under optimized Python.

## Roadmap

The counterexample is complete. A construction with longer adaptive
prefixes still needs an argument forcing emptiness, rather than only
forcing zero loss when the source is already integral.
