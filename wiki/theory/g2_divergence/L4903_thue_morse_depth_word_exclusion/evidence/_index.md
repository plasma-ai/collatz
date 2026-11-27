---
name: theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/evidence
title: Exact Thue-Morse prefix checks
desc: Deterministic integer checks of the ten half-macro lengths 1 through 512 at powers of two, with their complete literal realizers.
tags: []
sources: []
created: 2026-10-27T06:09:17Z
updated: 2026-10-27T06:09:17Z
---

# Exact Thue-Morse prefix checks

[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/_index|..]]

[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/evidence/main.py|main.py]]: ...

***

`main.py` regenerates all inputs from the exact rule
tau(i)=popcount(i) modulo 2 and k=2^j for j=0,...,9. It checks grouping
the first 4k depth blocks, the complementary macro halves, complete affine
deposits, odd cancellation, positivity, the height bound, and divisibility at
the same ordinary seed. The least legal shifted seed z>=2 is rebuilt by
inverting the odd affine coefficient modulo 2^(14k), and every shortcut
branch is checked literally. No external data or cached output is read.

From the repository root, run

```sh
uv run --no-sync python -O wiki/theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/evidence/main.py
```

The dependencies are the standard library and the repository's `tools`
package. Arithmetic is exact. The default command runs the full stated
domain, needs only a small amount of memory and ordinarily finishes within
a few seconds. It writes no files and exits nonzero on any failed check,
including with Python optimization enabled.

These checks preserve the finite calibration inputs and test its arithmetic.
They are author checks and do not establish an independent tier or the
infinite theorem by sampling; the latter rests on
[[theory/g2_divergence/L4903_thue_morse_depth_word_exclusion/_proof|the uniform written proof]].
