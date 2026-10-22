# QP, TW and balanced-word conventions

[cut]

Let QP be the class of germs
> `d = 2 + μ(ξ)` such that, outside a finite set of indices, the zero set
> of `ξ` — or its one set — equals `{m·C(k,2) + a·k + b : k ≥ k₀}` for some
> integers `m ≥ 1`, `a`, `b`, `k₀`.


[cut]

Use the PB4 Padé parameters `(m,a)=(1,2)` and write

    J_n = 3n²+9n+4 ,   V_n = 7J_n/2 ,   D_n = n²+2n ,
    H_n = V_n − D_n log₂243 ,       n≥1 .

`J_n` is even, so the first `J_n` PB4 blocks comprise `J_n/2` balanced
pairs and have completed parity clock `N_(J_n)=V_n`.


[cut]

For an arbitrary infinite depth
> germ `d∈{2,3}^N`, write `ρ_s=log₂(3^{D_s}/2^{N_s})` for its actual prefix
> drift. Suppose it has occurrences
> `d[s:s+J_n]=d*[0:J_n]` for which `H_n−ρ_s` is unbounded above.


[cut]

From the definition in the PB4 statement:

> Let `ξ* := ∏_{n≥1} 1^n 0` and `d* := 2 + μ(ξ*)`.


[cut]

Write `μ(ξ)` for the pair-balancing map `ε_{2n} = ξ_n`, `ε_{2n+1} = 1 − ξ_n`
(the class
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/carry_nonstabilization_principle/_index|carry_nonstabilization_principle]]'s
THEOREM U governs), and `c := (5log₂3 − 7)/2 > 0` (certificate `3^5 > 2^7`).

> **Proposition PB1.** For every `ξ` and every collision `(s,t,M)` of
> `d = 2 + μ(ξ)`,
> `N_{t+M} − D_t·log₂3 = (7/2)M − c·t + θ` with `|θ| ≤ (1+log₂3)/2 < 1.2925`.

*Proof.* Each source letter contributes the depth pair `(2+x, 3−x)` of sum `5`,
so `D_t = 5t/2 + δ_D` and `N_t = D_t + t = 7t/2 + δ_N` with `|δ_D|,|δ_N| ≤ 1/2`.
Substitute. ∎


[cut]
