---
name: theory/g2_divergence/L983_superlogarithmic_even_step_floor/evidence
desc: |
  Exact finite checks of the interfaces of L983's proof: the seed
  identity at the first odd point, the run bound behind the alternation,
  the floor E_t >= N(t) - 1, and a mutated seed exponent that must fail.
  The asymptotic statement rests on the proof and L823.
tags: []
sources: []
created: 2026-11-03T19:56:24Z
updated: 2026-11-03T19:56:24Z
---

# theory/g2_divergence/L983_superlogarithmic_even_step_floor/evidence

[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|..]]

[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/evidence/main.py|main.py]]: ...

***

Run `main.py` using `uv run --no-sync python` from the repository root. The
default run takes a few seconds and writes no files; `--quick` lowers the
start bound to `2^8`. For every start below `2^12` it checks the seed
identity `x_s = -sum_(t<128) w_t 2^t 3^(-O_(t+1))` modulo `2^128` at the
first odd point `x_s`, that every maximal run of `k` odd steps within the
first 400 steps after `s` starts at a value `v` with `2^k` dividing `v + 1`,
and that `E_t >= N(t) - 1` for every `t <= 400`. The mutation with exponent
`O_t` in place of `O_(t+1)` must fail on every start. These checks cover
the finite interfaces only; part (i) is L823's limsup bound and has no
finite certificate.
