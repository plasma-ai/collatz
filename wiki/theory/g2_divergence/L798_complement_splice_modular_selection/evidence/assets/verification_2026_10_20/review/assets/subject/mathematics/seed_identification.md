# Deposit ledger and consumed seed identification

[cut]

## 0. Setting

Depths `d_j = 2 + ε_j ∈ {2,3}`, unit gaps, `W_ε = 1^{d_0}0 1^{d_1}0 ⋯` for
`ε ∈ {0,1}^ℕ`. Exclusive sums `N_j = Σ_{i<j}(d_i+1)`, `D_j = Σ_{i<j} d_i`, and
the even-step position `p_j = N_j + d_j = D_{j+1} + j`. Write
`λ = log_2(3/2)` and `ρ_j = D_j λ − j`, so `2^{ρ_j} = 3^{D_j}/2^{N_j}`.

"Admissible code" means a code in this block grammar. It does **not** mean a
positive integer realizes the infinite word; every finite prefix is an honest
nonempty parity cylinder, and positive realizability of the infinite code is
the open issue.

Only L601's *definitional* vocabulary is consumed — the cylinder carry `C_t`,
the prefix residues `R_t`, the seed `ν(w) = lim R_t`, the endpoint
`y_t = (3^{O_t}R_t + C_t)/2^t`, and the elementary fact

  (0.1)  `ν` has finitely many nonzero binary digits ⟺ `ν ∈ Z_{≥0}`.

L601's PROPOSITION is load-bearing nowhere on this page.

## 1. THEOREM I — the deposit ledger and the identification

**I.1 (the ledger).** For every code `ε`, in `Z_2`,

  `ν(W_ε) = −1 − Σ_{j≥0} 2^{p_j} 3^{−D_{j+1}}`,   `p_{j+1} − p_j = d_{j+1}+1 ∈ {3,4}`.

*Proof.* In `z = x+1` coordinates an odd step is `z ↦ (3/2)z` and the even step
is `z ↦ (z+1)/2`, so a block is `z_{j+1} = (3^{d_j}z_j + 2^{d_j})/2^{d_j+1}`.
Unrolling gives `2^{N_J}z_J = 3^{D_J}z_0 + B_J` with `B_{J+1} = 3^{d_J}B_J +
2^{p_J}`, hence `B_J = Σ_{j<J} 3^{D_J−D_{j+1}}2^{p_j}`. Since `v_2(z_J) = d_J`
is bounded and `N_J → ∞`, `2^{N_J}z_J → 0` in `Z_2`, so
`z_0 = −Σ_j 2^{p_j}3^{−D_{j+1}}` and `ν = z_0 − 1`. The spacing is
`(N_j + d_j + 1 + d_{j+1}) − (N_j + d_j)`. ∎

**I.2 (the seed-bit recursion).** With `R_{t+1} = R_t + b_t 2^t`,

  `b_t ≡ y_t + ω_t (mod 2)`,  `y_{t+1} = (3^{ω_t}y_t + ω_t + 3^{O_{t+1}}b_t)/2`.

*Proof.* Substituting into the cylinder identity gives
`2y_{t+1} = 3^{ω_t}y_t + ω_t + 3^{O_{t+1}}b_t` in both parity cases; both
powers of 3 are odd, so integrality forces the congruence. ∎

**I.3 (the block cylinder packet).** `R_{N_{j+1}} = R_{N_j} + 2^{N_j}H_j` with

  `H_j = [3^{−D_j}(2^{d_j} − y_{N_j} − 1)]_{2^{d_j+1}}`,  `0 ≤ H_j < 2^{d_j+1}`,

whose binary digits low-to-high are `b_{N_j},…,b_{N_{j+1}−1}`.

*Proof.* A lift `R_{N_j} + 2^{N_j}h` has endpoint `y_{N_j} + 3^{D_j}h`, and a
value `x` runs exactly `v_2(x+1)` odd steps before its even step, so the lift
follows `1^{d_j}0` iff `v_2(y_{N_j}+3^{D_j}h+1) = d_j`, i.e.
`y_{N_j}+3^{D_j}h+1 ≡ 2^{d_j} (mod 2^{d_j+1})`. The odd coefficient `3^{D_j}`
is invertible, giving the unique `H_j`. ∎

**Consequence (the pre-kill respected).** A length-`J` code prefix fixes **one**
cylinder mod `2^{N_J}`, not a supply of independent choices. No counting of
admissible paths against seed supply occurs anywhere on this page.

**I.4 (seed determines code).** If a positive odd seed realizes the family and
`z_j = 2^{d_j}a_j` with `a_j` odd, then `z_{j+1} = (3^{d_j}a_j+1)/2` and

  `d_{j+1} = v_2(3^{d_j}a_j + 1) − 1`.

So `ε` is a property of the seed, never an adaptive choice along an orbit.


[cut]

## I.5: consumed seed-to-realizer step

*Proof.* By (0.1) a finite-support `ν` is a non-negative integer; it is not `0`
because the word begins with an odd letter, and by cylinder uniqueness it is
*the* positive realizer of `W_ε`.


[cut]

    z_{j+1} = ((3/2)^{d_j} z_j + 1)/2 ,   d_j = v₂(z_j) ∈ {2,3}      (P5.1)

**Exact derivation from the shortcut orbit.** Put `x = z − 1`. If `x` is
odd and `d = v₂(x+1)`, then during each of the next `d` odd shortcut steps
`x + 1 ↦ (3/2)(x+1)`. After exactly `d` such steps the new `z` is odd and
the corresponding `x` is even. One even shortcut step sends
`z ↦ (z+1)/2`. Their composition is (P5.1). If its output has depth two or
three, then the new `x = z − 1` is odd, so the intervening zero-run has
length exactly one. Thus every infinite P5 path realizes the parity word

    W_d = 1^{d_0} 0 1^{d_1} 0 1^{d_2} 0 ⋯ ,   d_j ∈ {2,3} ,          (P5.2)

and conversely a positive realization of (P5.2) obeys (P5.1). There are no
spurious paths and no lost quantifiers.


[cut]

Conventions: `d ∈ {2,3}^ℕ` is a steady-drift depth word;
`z_{i+1} = (3^{d_i}z_i + 2^{d_i})/2^{d_i+1}` the unit-gap plus-lane block map;
`N_t = Σ_{i<t}(d_i+1)` the parity clock, `D_t = Σ_{i<t}d_i` the ternary
weight, `ρ_t = D_t log₂3 − N_t` the drift;
`δ = 3log₂3 − 4 = log₂(27/16)`, `κ_* = 3/δ = 3.9741020…`,
`C_n = log₂((n+1)e²)`. A *realizer* is a positive integer `n` with
`z_0 = n+1` whose block depths are exactly `d`.


[cut]
