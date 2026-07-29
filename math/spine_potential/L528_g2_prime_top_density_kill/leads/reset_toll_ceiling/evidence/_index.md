---
name: spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence
desc: |
  Machine evidence for the reset-toll instrument and its ceiling:
  the anchor frame and hop, L577(C)'s recursion, the local toll and
  its exact-identity branch, the gap window, the global clearance
  cone with the exact (x+1) transfer, the single-charge cone, the
  reduction to L577(C) summed, the
  telescope's absorption, and the H2 bridge through L577(E) -- plus
  two sharpness families, four firing mutations, and the
  grammar/creature controls. Exact int/Fraction; 16 legs, exit 0 =
  green.
tags: []
sources: []
created: 2026-07-29T17:20:00Z
updated: 2026-07-29T17:32:48Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/reset_toll_ceiling/evidence/main.py|main.py]]: ...

***

## How to run

```sh
python3 main.py
```

Standard library only; no third-party dependency, no network, no input file.
Exit 0 means every leg is green; any failure prints its witness and exits 1.
The frozen `output` beside this page is a convenience only — it carries zero
evidentiary weight, and the run is the evidence.

## What each leg decides

Every decision is an exact `int` or `Fraction` comparison. No floating point
appears in any branch, and `log_2 3` is never evaluated numerically: the
statements that mention it are converted to integer comparisons of powers
(`3^{3O}` against `2^{5τ+Q}`, `3^{ΔO}` against `2^{Δt}`, `3^d` against
`2^{d+g}`), and its position is certified by `3^3 < 2^5`, `3^5 < 2^8`, and
`2^3 < 3^2` where a bracket is needed.

- **A-cycle** — the certification premise, checked rather than assumed: every
  recorded orbit ends inside `1 → 2`, so beyond the recorded window depths are
  at most `1`, `3a − 2h ≤ 3 − 2h` is decreasing there, and the recorded window
  provably contains the attained max defining `D3`.
- **A** — the anchor frame from the run law up: exactly `d` odd steps from an
  anchor to its even exit, the exit value `x_e + 1 = 3^d m`, and L577(D)'s hop
  `2^{d'+g}m' = 3^d m + (2^g − 1)` with `g = v_2(A − 1)` and `d' ≥ 1`. The
  clearance `Q_r = D3(x_e) = max_{h≥0}(3v_2(x_{e+h}+1) − 2h)` is computed over
  the recorded orbit with the A-cycle certification.
- **B** — L577(C)'s one-block carry/reset recursion
  `Q_r = max(0, 3d' − 2g, Q_{r'} − 2(d'+g))`, as an exact equality.
- **C**, **D** — the local depth toll and the Archimedean form.
- **E** — the identity branch: `2^{3(d'+g)}(m')^3 = B^3` exactly,
  `θ_r = 2g + q_r − 3d' ≥ 0`, and `θ_r = 0` iff `3d' ≥ 2g`; the slack is
  verified as the exact `Fraction` identity `2^{5g+q_r}(m')^3 = 2^{θ_r}B^3`.
  The printed branch counts are the quantitative content of the deflation.
- **F** — the constant-width gap window, two-sided, at each hop's own tightest
  `V` and `M`.
- **G** — `2^g | A − 1`, hence `2^g ≤ A − 1` and `m' < A/2`, with no
  hypothesis.
- **H** — the cone `3a ≤ 2τ + Q_r` at arbitrary later times, the global toll
  `A^3 3^{3O} < 2^{5τ+Q_r}M^3`, and the exact `(x+1)` transfer
  `2^{τ+a}M = A·3^O·P_{e,k}` multiplied out independently in `Fraction`
  arithmetic with `P_{e,k} > 1` checked separately.
- **I** — the record-return toll on slope-record pairs, with the record
  condition `F(r') ≥ F(r)` decided exactly as `3^{ΔO} ≥ 2^{Δt}`, and the
  consecutive-pair consequence `3^d ≥ 2^{d+g}`.
- **J** — the single-charge cone at every later anchor, with the block layout
  `ρ_i = e + G_i + D_{i−1}` verified as an identity at each index.
- **K** — the ceiling: the window form, the L577(C)-summed bound, and the
  identity showing the toll's `P`-free lower bound *is* that bound.
- **L** — the telescope on strides 1, 2 and 3. The absorption and the `V = 0`
  triviality are printed as arithmetic, not as checks, because they are
  statements about the display rather than instances of it: a kill through the
  telescope needs average sampled depth above `5V/(5 − 2log_2 3)`, and the
  depth toll summed plus slope runaway cap the average depth at that same
  constant.
- **M1**, **M2** — the two sharpness families re-derived from their stated
  rules (never tabulated): the odd-Mersenne family, which lands on the identity
  branch, and the bounded-bank seam family on the `3/5` financing seam.
- **N1**–**N4** — four mutations that must fire: lowering the coefficient of
  `g`, deleting the local demand, tightening the depth toll by one, and shaving
  one bit off the toll exponent. Each prints its refuting witness.
- **N5** — the grammar-stream fence reading: the `(d,g)`-visible depth toll is
  **satisfied** by the witness stream, so that layer excludes nothing there,
  while the Archimedean clause is inapplicable for want of `A` and `m'`.
- **N6** — the wall-blindness control: the affine creature's exact 27-cycle and
  its odd-step law `2y' = 3y + (c−1)`, which defeats the transfer identity at
  every odd step unless `c = 1`.
- **O** — the H2 bridge through L577(E): the pd-iff `5a ≥ Q_r` at every run
  point; every positive-depth pd time sits in a block whose anchor is itself
  pd with `Q ≤ 5a`; depth-0 pd times land on the previous anchor with `Q = 0`;
  and a pd anchor's block realizes the minimum pd depth `ceil(Q_r/5)`
  (`Q_r > 0`) or is all-pd (`Q_r = 0`) — the finite content of
  `H2 ⟺ ∃V:` cofinally many pd anchors with `Q_r ≤ 5V`.

## Scope, stated loud

Finite exact computation. It supports the displayed identities, the window, the
ceiling identity, the H2 bridge, the sharpness families and the falsifiers. It
cannot verify divergence, slope runaway, the true infinite clearance, or any
asymptotic quantifier — the driver prints that limitation itself on its last
line.
