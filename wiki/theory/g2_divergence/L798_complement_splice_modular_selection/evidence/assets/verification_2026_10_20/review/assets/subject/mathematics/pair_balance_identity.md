# Pair balance and THEOREM U

[cut]

Throughout, `μ` is the Thue–Morse morphism read as an operator on codes:

  `μ(ξ)_{2n} = ξ_n`,  `μ(ξ)_{2n+1} = 1 − ξ_n`.

Its image is exactly the **pair-balanced** codes, `ε_{2n} + ε_{2n+1} = 1` — an
uncountable subfamily of the `{2,3}` grammar, of 1-density exactly `1/2` (mean
depth `5/2`), containing Thue–Morse itself as the fixed point `μ(t) = t`.


[cut]

**Sign-site.** Each deposit `2^{p_j}3^{−D_{j+1}}` is the image of the even-step
`+1` in `z ↦ (z+1)/2`; deleting the `+1` deletes the whole sum and leaves the
homogeneous seed `−1`.


[cut]

## 2. THEOREM U — the universal pair-balance collapse

For a binary word `ξ` write `T_ξ(z) = Σ_{n≥0} (−1)^{ξ_n} z^n`, and
`α = 128/243` (so `v_2(α) = 7` and `T_ξ(α) ∈ Z_2` converges, a 2-adic unit
`≡ (−1)^{ξ_0} (mod 2^7)`).

> **THEOREM U [cut].** For **every** `ξ ∈ {0,1}^ℕ`, in `Z_2`,
>
>   `ν(W_{μ(ξ)}) = −269/115 − (2/27)·T_ξ(128/243)`.
>
> Moreover `ξ ↦ ν(W_{μ(ξ)})` is injective: if `ξ ≠ ξ'` first disagree at
> `n_0` then `v_2(ν(W_{μ(ξ)}) − ν(W_{μ(ξ')})) = 2 + 7n_0` exactly.

*Proof.* Write `ε = μ(ξ)`, `S_{j+1} = Σ_{i≤j} ε_i`. Pair-balance gives
`S_{2n} = n` and `S_{2n+1} = n + ξ_n`. By I.1 and `p_j = D_{j+1} + j`,
`D_{j+1} = 2(j+1) + S_{j+1}`,

  `−ν − 1 = Σ_j 2^{p_j}3^{−D_{j+1}} = Σ_j 2^j(2/3)^{D_{j+1}}
          = (4/9)·Σ_j x^j c^{S_{j+1}}`,  `x = 8/9, c = 2/3`.

Split by parity of `j` (legal: the series converges 2-adically with term
valuations `p_j` strictly increasing, and any partition of a null-termed
series may be resummed in `Z_2`): `j = 2n` contributes `Σ_n α^n c^{ξ_n}` and
`j = 2n+1` contributes `cx·Σ_n α^n`, with `α = cx² = 128/243`. Using
`c^{ξ} = (1+c)/2 + ((1−c)/2)(−1)^{ξ}` for `ξ ∈ {0,1}`,

  `Σ_j x^j c^{S_{j+1}} = [(1+c)/2 + cx]/(1−α) + ((1−c)/2)·T_ξ(α)`.

At `c = 2/3, x = 8/9`: `(1+c)/2 + cx = 77/54`, `1−α = 115/243`, and
`(4/9)(77/54)(243/115) = 154/115`, `(4/9)(1/6) = 2/27`; so
`ν = −1 − 154/115 − (2/27)T_ξ(α) = −269/115 − (2/27)T_ξ(α)`.

Injectivity: if `ξ, ξ'` first disagree at `n_0`, then
`T_ξ(α) − T_{ξ'}(α) = ±2α^{n_0}(1 + Σ_{k≥1} d_kα^k)` with `d_k ∈ {0,∓1}`; the
bracket is `≡ 1 (mod 2^7)`, a unit, so the difference has valuation exactly
`1 + 7n_0`, and the seed difference `−(2/27)(T−T')` has valuation exactly
`2 + 7n_0`. ∎


[cut]

**Evidence.** `evidence/resolve_battery.py` section B: for 14 words (the two
Thue–Morse codes, paperfolding, three periodic controls, eight seeded-PRNG
words) the seed is computed three independent ways — parity-vector inversion
on honest integers (knowing nothing of deposits), the I.1 ledger from the
code, and the closed form from `ξ` alone — and agrees mod `2^k`,
`k ∈ {96, 288, 576}`; likewise at `(D,m) ∈ {(3,1),(2,2),(4,3)}` mod `2^240`.
Exact rational controls: `ν(μ(0^∞)) = −287/115`, `ν(μ(1^∞)) = −251/115`,
`ε ≡ 0` (not pair-balanced) gives `−5`, and the `3x−1` twin's zero code gives
`+5` by the twin parity inversion. Mutations rejected: pair-balance broken
(doubling instead of complementing) and wrong `α` each break the identity.
Section C: the injectivity valuation `2 + 7n_0` at `n_0 ∈ {0,3,17}` and on a
dense-disagreement pair.


[cut]
