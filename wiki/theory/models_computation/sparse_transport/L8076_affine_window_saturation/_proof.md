---
name: theory/models_computation/sparse_transport/L8076_affine_window_saturation/_proof
title: "Affine window saturation and its source-dependent bound — proof"
desc: "Proof of affine window saturation and its source-dependent bound."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:01:35Z
---

# Affine window saturation and its source-dependent bound — proof

Suppose the lattice of all augmented windows were proper. There is a
prime p and a nonzero linear functional over F_p annihilating it;
rank deficiency also admits such a functional. Its digit coefficients
cannot all be zero, since every last coordinate is one. Let e be the
last nonzero digit coefficient. The affine relation determines each
next digit from the preceding e binary digits. If e=0 the code is
constant; otherwise a finite set of 2^e states forces eventual
periodicity. This contradicts the hypothesis. Finite generation of
Z^(w+1) gives a finite primitive prefix, without a bound on its length.

For a finite proper prefix the same argument gives a deterministic
affine recurrence on its N windows. If e=0, the N digits are constant
b in {0,1}; then Y_i+db follows B U_(i+1)=A U_i, so B^N divides
the positive integer Y0+db<=Y0+d. The claimed bound follows.
If e>=1 and N<2^e it is immediate. Otherwise among the binary
e-states choose equal states at a<b<=2^e and put p0=b-a.
The digits from a through N+e-1 are p0-periodic. Thus

    B^(N+e-a-p0) divides Y_(a+p0)-Y_a > 0,
    Y_(a+p0)-Y_a <= rho^(a+p0)(Y0+d).

Taking logarithms gives
N<=(1+log2(rho)/63)(a+p0)+log2(Y0+d)/63-e, which implies the
stated inequality. The binary alphabet supplies 2^e independently
of the modulus. An enlarged-alphabet control does not inherit it.

## Why counting lattice changes is insufficient

There are at most w+(w/2)log2 w strict enlargements in the ordinary
width-w window lattice chain. Choose each row that increases rational
rank, and let L_i be their lattice and Gamma_i that of all seen rows.
A rank increase preserves [Gamma_i:L_i]; a dependent enlargement
multiplies it by an integer at least two. At final rank h, projection
to h independent coordinate columns bounds [Gamma_i:L_i] by a
nonzero h by h binary determinant, at most h^(h/2). This proves the
count, including interleaved rank increases. It pays neither the
positions of those changes nor the required representation coefficients.

For an augmented prefix primitive modulo a prime dividing M, a
nonsingular (w+1)-row minor and its last-column cofactors give a
window relation whose coefficient sum is nonzero modulo that prime.
The generic bound H<=(w+1)w^(w/2) retains the logarithmic loss per
width. Neither this nor the exponential saturation time proves L8078.
