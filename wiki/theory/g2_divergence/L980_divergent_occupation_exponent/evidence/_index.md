---
name: theory/g2_divergence/L980_divergent_occupation_exponent/evidence
desc: |
  Exact finite checks of L980's lemmas and constants: the parity-class
  bijection, the affine cap, the exceptional count of the one-step
  recursion, the binomial tail, interval enclosures of eta*, C* and the
  reciprocal-sum bound, two mutations that must fail and the
  terminal-cycle control. The infinite statement rests on the proof.
tags: []
sources: []
created: 2026-11-03T17:53:12Z
updated: 2026-11-03T17:53:12Z
---

# theory/g2_divergence/L980_divergent_occupation_exponent/evidence

[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|..]]

[[theory/g2_divergence/L980_divergent_occupation_exponent/evidence/main.py|main.py]]: ...

***

Run `main.py` using `uv run --no-sync python` from the repository root. The
default run takes about five seconds and writes no files; `--quick` shortens
every range. It checks Terras's bijection and the class counts for lengths
`N <= 12`, the affine form and its cap for every start up to `2^13` and every
length up to `26`, with the cap attained for every `(N, O)` with `N <= 10`,
and, for every `N <= 17` at `V = 2^N`, `3 * 2^(N-1)` and `2^(N+1) - 1`, both
the size bound `T^N(n) < 3^(O+1)` on all starts up to `V` and the exceptional
count of part (a) at `W = V/3`. The binomial tail of Lemma 3 is checked at
every length up to `400` and every fiftieth length up to `4000`, against an
interval enclosure of `z^2 2^(N h)`.

The constants are enclosed in mpmath interval arithmetic at forty digits:
`eta*` in `(0.0500444, 0.0500445)`, `h < 19/20`, `C*` in `(9.0222, 9.0223)`,
both induction closures (constant `9.03` with exponent `h`, constant `10` with
exponent `19/20`) and the reciprocal-sum bound below `171`. The two mutations
must fail: class multiplicity one in place of two, and the size bound `3^O` in
place of `3^(O+1)`. The cycle `1 <-> 2` is the control: there the charge of
part (a) to values overcounts the exceptional set, so value injectivity, which
divergence supplies, cannot be dropped.
