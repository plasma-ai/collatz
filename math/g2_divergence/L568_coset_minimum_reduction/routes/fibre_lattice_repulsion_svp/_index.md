---
name: g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp
desc: |
  Open route (lead): the k=2 digit-fibre upper bound as a repulsion
  statement for the u-twisted corner lattice, now probed. The naive-box
  short-vector ABSENCE instantiation is falsified with exact
  certificates on 13/14 decided rows; at the 46075 calibration row the
  certified near-period's whole translation family misses the
  zero-anchored fibre while |V_2| = 10 clears — the obstruction is
  location/anchoring, not absence-of-relations. Successors named:
  zero-anchor coupling or the frequency-side prefix condition; the l1
  fair-share reduction (measured, all fifteen rows) is the positive
  half, with a provable-now transfer-matrix half.
tags: []
sources: []
status: open
created: 2026-07-31T16:05:00Z
updated: 2026-07-31T16:08:17Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp

[[g2_divergence/L568_coset_minimum_reduction/routes/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/fibre_lattice_repulsion_svp/evidence/_index|evidence/]]: The executed fourteen-row SVP/LLL probe record: FORMULATION.txt
(pre-registered, byte-exact, sha256
6c0d9a7e10b9463e9c9da4e9add160cc367a84a7c4e87aa89bd295248ef3c4ee),
the proved-mode driver (svp_probe.py, fpylll 0.6.4, exits 1 by design
on falsification — verdict fields are the record), the independent
stdlib re-verifier (verify_certificates.py), and the exhaustive 46075
reconciliation driver (reconcile_46075.py); outputs under output/.

***

**Status: open.** Lead language throughout — author-recorded navigation
serving the upper-bound half of
[[g2_divergence/L568_coset_minimum_reduction/leads/digit_fibre_count_estimate/_index|digit_fibre_count_estimate]]
(`|V_2(q)| ≤ C·q·2^{−2L}`, absolute C; the lower-bound/supply half is
out of scope here). Wall pricing unchanged (L260/L261 tier 2, L321
tier 1 — ledger rows); sign-site: the +1 enters at the fibre carry
`u = −q mod 2^{kS}` with q riding `3^Δ − 2^S`; the page's unit-falsity
witness (u = +1 admits `2^Δ − 1` members, u = −1 exactly zero) is the
exhibit that no unit-invariant assembly can close the bound.

**The reduction (the route's positive half, measured).** After the
transferable Maynard-template kit (position-dependent transfer
matrices; two block-matrix spectral bounds, mechanical, absolute
constants — an obligation, never an assumption), the k=2 ask reduces to
ONE quantity: the ℓ1 fair share of the unit-orbit prefix,
`T_π(N/q) = Σ_{0<|h|≤N/q} |Â_2(uh)|` against its unit-free
full-modulus value `N·λ_π²` (the full-modulus ℓ1 is unit-free
identically). Measured on all fifteen calibration rows: the fair share
clears the criterion budget — exact at the tightest row
(`C_fourier ≥ 13.6` vs `C_max = 64.01`, full Fejér window enumerated),
model `C_model = 2λ_π²4^L/q` within 7%, the two period-8 rows tight
(489/538, 70/77) and named as sharpness calibrators.

**The probed obstruction form and its verdict.** The enemy set of the
fair share is the bounded-height relation lattice
`Λ_u = {(x,ν) : Σ_i x_i·(u·2^{e_i} mod 2^{2S}) ≡ ν (mod 2^{2S})}` in
dimension 2L+1. The pre-registered probe (evidence/, formulation
sha-pinned) ran proved-mode LLL/SVP on the naive box
(`|x_i| ≤ D_i − 1`, `|ν| ≤ ⌊q/2⌋`) at the twelve decided order-import
rows plus the period-20 row at r = 0, 1: **naive-box short vectors
exist on 13 of 14 rows** (exact-integer recovery, direct congruence and
bound verification per vector, independent stdlib re-verification of
every geometry; the row M = 57646027 is unresolvable-from-rows — its
shortest vector sits on the forbidden boundary). The absence heuristic
is dead at any fidelity in this box form.

**The reconciliation that names the surviving mechanism.** At the
calibration row (π = 122222, q = 46075) the certified short vector
COEXISTS with `|V_2| = 10 < q/4096`: exhaustively, none of the 186,624
common translations of the certified difference has an endpoint in the
zero-anchored fibre `(0, q)` — minimum circular distance from zero
250604 > 5q (evidence/output/reconcile_46075.json; the tracked
order-import gate re-run green including the two-way `|V_2| = 10`
check). A difference vector supplies no basepoint condition: the
lattice detects closeness somewhere on the circle, the fibre is
anchored at zero. **The bound's obstruction is location/anchoring, not
absence-of-relations** — this is the mechanism candidate for the
measured 43×–10⁸× margins on the page's fourteen-row block.

**Posed sub-problem (the route's open ask).** State and prove the
location-aware repulsion the probe isolates: either (a) couple the
near-period to the zero-anchored interval — a basepoint condition on
the translation family — or (b) return to the frequency-side condition
`h ≤ 2^{2S}/q` the fair-share sum actually uses, bounding
`T_π(N/q) ≤ C(S)·(fair share)` with C(S) polynomial (or `2^{εL}`);
a multiplicity-graded near-resonance form stays open. Two supporting
legs, both concrete: prove the transfer half (the position-dependent
t = 1 pressure bound with explicit λ_π, uniform over π); run the exact
full-window sums at the two period-8 calibrators (84095, 588665;
H ≈ 2·10⁸ kernel evaluations each, compiled arithmetic) to decide
whether the model's ~10% margins are real. The named foreign pricer
for the uniform ask: Baker-effective two-log bounds on
`|q·h − ν·2^{2S}|` in the restricted regime.

**What a landing buys.** The periodic core's count-versus-order
obligation on the decided hard classes ([T3]/[PC] disjunction) gets its
upper-bound half at constant factor; conclusion-only import into the
periodic core; nothing supplied to the out-of-scope lower half.
