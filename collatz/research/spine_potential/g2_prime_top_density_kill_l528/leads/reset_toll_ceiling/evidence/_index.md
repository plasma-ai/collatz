---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence
desc: |
  Machine evidence for the reset-toll instrument and ceiling: the
  anchor frame and hop, L577(C)'s recursion, the local toll and
  exact-identity branch, the gap window, the global clearance cone
  with (x+1) transfer, the single-charge cone, the summed L577(C)
  reduction, the telescope's consecutive-tail obstruction and
  cofinal falsifier, and the L577(E) H2 bridge -- plus sharpness
  families, the bank-sign counterinput, firing mutations,
  grammar/creature controls. Exact int/Fraction; 16 legs, exit 0.
tags: []
sources: []
created: 2026-07-29T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/reset_toll_ceiling/evidence/verify/_index|verify/]]: Preserved structurally disjoint verifier leg from the independent
refutation cycle this lead survived (refutation-failed verdict):
autonomous anchor hops generated backwards, the inclusive max-plus
recursion over bounded integer boxes, block-level anchor chains,
and suffix-score dynamic programming -- exact integers and
Fractions throughout, no shortcut-T orbit enumeration.

***

## How to run

```sh
python3 main.py
```

Standard library/_index.md only; no third-party dependency, no network, no input file.
Exit 0 means every leg is green; any failure prints its witness and exits 1.
No transcript is retained beside this page: the run is the evidence, and
`python3 main.py` prints the full transcript (redirect it to a scratch
path to keep a disposable copy).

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
  arithmetic with `P_{e,k} > 1` checked separately; the retained-bank form
  `A^3 3^{3O}P_{e,k}^3 ≤ 2^{5τ+Q_r}M^3` is then checked directly.
- **I** — the record-return toll on slope-record pairs, with the record
  condition `F(r') ≥ F(r)` decided exactly as `3^{ΔO} ≥ 2^{Δt}`, and the
  consecutive-pair consequence `3^d ≥ 2^{d+g}`.
- **J** — the single-charge cone at every later anchor, with the block layout
  `ρ_i = e + G_i + D_{i−1}` verified as an identity at each index.
- **K** — the ceiling: the window form, the exact slack identity
  `slack = 2^{ΣQ−S1}P^3`, and the L577(C)-summed bound checked
  **independently**. The counterinput `(S1,ΣQ,P)=(1,0,4/3)` makes the slack
  `32/27 > 1` while `ΣQ ≥ S1` is false, so the bank cannot be dropped in that
  direction.
- **L** — the telescope on strides 1, 2 and 3, followed by a native
  quantifier-seam leg. The two periodic max-plus words
  `(d,g)=((9,2,2,2,2),(1,1,1,1,1))` and
  `((9,1,2,2,2,2),(2,1,1,1,1,1))` satisfy the cofinal-selected premise and
  falsify the claimed absorption at `V=1` and `V=0`; the exact seed-63 finite
  window corroborates the same index substitution. The obstruction passes
  when scoped to a **consecutive anchor tail** because neither word has
  tailwise bounded clearance. A live mutation changing that scope back to
  “cofinal selected anchors” must fail.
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
  and a pd anchor's block realizes the minimum positive pd depth
  `ceil(Q_r/5)` when `Q_r > 0`, while the `Q_r=V=0` bridge uses the pd even
  exit of depth zero — the finite content of
  `H2 ⟺ ∃V:` cofinally many pd anchors with `Q_r ≤ 5V`.

## Scope, stated loud

Finite exact computation. It supports the displayed identities, the window, the
ceiling identity, the H2 bridge, the sharpness families and the falsifiers. It
cannot verify divergence, slope runaway, the true infinite clearance, or any
asymptotic quantifier — the driver prints that limitation itself on its last
line.
