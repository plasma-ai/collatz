---
name: theory/g0_cycles/L8599_mixed_block_response/_proof
desc: "Exact mixed-source block response and stride-eight small-ball separation. Author argument."
tags: []
sources: []
created: 2026-10-28T11:08:15Z
updated: 2026-10-28T11:08:15Z
---

# theory/g0_cycles/L8599_mixed_block_response/_proof

***

Let the support labels be p_i and write mu_i=3^p_i/2^E_<p_i.
The closing numerator gives dx0/dc_B=nu_B*rho/(1-rho). A label above
the block also receives mu_i*nu_B directly; a label below it does not.
Adding these contributions proves the response formula below. Its
coefficients depend only on the fixed types and the fixed support-block
permutations, proving joint affinity. At most six support blocks are lost
for a gap of two canonical forms.

Fix the types, proposed integer coefficients, proposed units and the
permutations in every block containing an interior support label. At most six
blocks are lost this way. For any remaining free block beginning at q, let

```text
mu_i = 3^p_i / 2^E_<p_i,
Lambda = sum c_i mu_i,
Lambda_<=r = sum_(p_i <= q) c_i mu_i,
nu_B = 2^E_<q / 3^(q+4),
R_r = Lambda/(1-rho) - Lambda_<=r.
```

Then

```text
dZ/dc_B = nu_B R_r.
```

This follows directly from the closing numerator and the direct forward
offset above B. It is affine jointly in the unexposed block constants.
The proposed recipe is retained as an event; actual heights and valuations
are not conditioned on. **Proved at author standing.**

The stronger sentence "D*x_q is affine in the independent block constants for
every row q" is **false** if the permutation of q's own block is varied.
The normalized-gap evidence's `block_response` leg recomputes four exact values at row 1 and unequal
successive slopes in c_B. Conditioning on support-containing blocks is the
repair, and is sufficient for the small-ball argument.

The forward normalized offset bound `delta<=6` is also **false**. Five
consecutive 3111 blocks give

```text
delta = (179/17)*(1-(64/81)^5) > 6.
```

At complete block boundaries, 179/17 is a valid uniform bound, since a free
block contracts the normalized-offset remainder by 64/81 and a fixed block
contracts faster. For the tail condition no upper bound on delta is needed:

```text
nu_B = (x_0 + delta_B)/(64*x_(q+4)),  delta_B >= 0
```

implies, from |nu_B R_r|<28/25,

```text
|x_0 R_r| < (1792/25)*x_(q+4) < 72*x_(q+4).
```

Use this inequality. Replace the comparison using 1-6/x0 by the exact
factor x0/(x0+delta_B), or its bound using 179/17. Include the bounded
endpoint corrections in exponent-span estimates.

BRL-2's stride-eight dissociation survives. With R=(81/64)^8,
the first differing letter dominates its tail by

```text
24 - 114/(R-1) > 3.59.
```

Thus separated usable amplitudes >=28/25 give projected separation greater
than four. After conditioning on unselected blocks, the interval |Z|<2
contains at most one selected string. **BRL-3 is proved with the conditioning
correction above.**

For the union bound one can use a polynomial in K throughout. Literal
numerators, canonical coefficients and nonzero D*T have O(K) bits; hence
all actual normalizer exponents are O(K), including aligned forms. There
are polynomially many proposed label/height/unit recipes. The class with
at least C log K usable blocks in a gap is paid for a sufficiently large
fixed C. A polynomial-in-J count for *all* aligned branches is not needed.
