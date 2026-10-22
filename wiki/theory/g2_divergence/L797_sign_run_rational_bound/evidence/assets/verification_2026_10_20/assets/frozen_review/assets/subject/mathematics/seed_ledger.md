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

[cut] the cylinder carry `C_t`,
the prefix residues `R_t`, the seed `ν(w) = lim R_t`, the endpoint
`y_t = (3^{O_t}R_t + C_t)/2^t`, and the elementary fact

  (0.1)  `ν` has finitely many nonzero binary digits ⟺ `ν ∈ Z_{≥0}`.

[cut]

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

[cut]
