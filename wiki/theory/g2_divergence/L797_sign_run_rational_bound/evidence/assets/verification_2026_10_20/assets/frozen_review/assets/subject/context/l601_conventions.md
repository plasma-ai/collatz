[cut]

`T` the shortcut map. For a parity word `w = (ω_0, ω_1, …)` put
`O_N = Σ_{k<N} ω_k`, and let `C_N` be the cylinder carry `C_0 = 0`,
`C_{N+1} = 3^{ω_N} C_N + ω_N 2^N`, so that any seed realizing the word
satisfies `2^N x_N = 3^{O_N} n + C_N`. The **2-adic seed** of `w` is

    ν(w) := lim_N (−C_N 3^{−O_N})  ∈ Z_2,

the limit of the cylinder residues `R_N ≡ −C_N 3^{−O_N} (mod 2^N)`; it
exists because the residues are prefix-compatible. Write

    S_N := Σ_{k<N} ω_k 2^k 3^{−O_{k+1}}   (≥ 0, positional),

so that for an integer seed `n ≥ 1`, `x_N = 3^{O_N}(n + S_N)/2^N`.

[cut]

`ν(w) ∈ Z_{≥0}` **iff** its binary expansion terminates — a 2-adic
integer is a non-negative rational integer exactly when it has finitely
many nonzero binary digits.

[cut]
