---
name: theory/g0_cycles/L11665_local_run_carry_obstruction/_proof
desc: "Exact argument and limitations of L11665."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11665_local_run_carry_obstruction/_proof

***

Matching here means word maps at the same forcing d, or unit-forcing
maps after dividing every coordinate by d. It does not mean changing
the literal forcing on the integer Z coordinates from d to 1.

The first h_i-1 exponents are 1. Iterating them and the terminal
exponent k_i+1 gives the exact macro row

    2^(k_i+h_(i+1)) Z_(i+1)=3^h_i Z_i+d(2^k_i-1).

A positive cycle cannot consist solely of ones, so these runs partition it.
Thus sum h_i=K and sum k_i=A-K. A positive h-letter word has carry at
least 3^h-2^h>=2^h-1. Matching the displayed coefficient of Z_i and the
coefficient of d therefore requires 2^k_i-1>=2^h_i-1, or k_i>=h_i. Summing would
give A>=2K, contrary to the hypothesis.

After Y_i=3^beta_i Z_i, coefficient matching requires length
ell_i=h_i+beta_(i+1)-beta_i and carry
3^beta_(i+1)(2^k_i-1). Every positive-word carry is a 3-adic unit: its last
term is a power of 2 and all earlier terms are multiples of 3. Hence
beta_(i+1)=-v3(2^k_i-1). The matched carry is consequently at most
2^k_i-1, and the same lower bound forces ell_i<=k_i. Closure of the beta
states yields sum ell_i=K, again impossible. Failure of integrality of a
rescaled coordinate or positivity of ell_i is an additional failure.

This excludes the specified local formal matching scheme. Grouping runs,
nonlocal word decoding and identities valid only at the actual fixed point
are outside its hypotheses; the signed-carry language supplies such a
nonlocal repair. The positive forcing, exact run coordinates and strict
slope guard are not interchangeable with the negative or multiplier-five
controls.
