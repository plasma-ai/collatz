---
name: theory/models_computation/L9888_guarded_pattern_energy_barrier/fixed_pattern_energy
desc: "A fixed PSD energy either detects a native dyadic flow or reduces to finite boundary data."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9888_guarded_pattern_energy_barrier/fixed_pattern_energy

***

Author argument and exact finite linear algebra; not an independent review.

For a fixed k, let C_k(n) be the vector of counts of all contiguous
length-k blocks in the canonical ternary word of n, and let l be its
length. For l>=k put

    Z_k(n) = C_k(n) - (l-k+1) * 1 / 3^k.

The finitely many shorter words may have any override. Let Q be one fixed
positive semidefinite matrix, independent of n and q(n). Consider

    F(n) = Z_k(n)^T Q Z_k(n) + a^T Z_k(n) + Phi(f(n)),

with the same arbitrary finite-range q and finite-centre local data f as
in L9886. Assume F takes values in one fixed discrete
lattice (in particular, a natural rank is covered).

For each k=1,...,6 this form cannot strictly pay every halted unit edge.
The theorem does NOT cover a state-dependent Q_q or Q_f, an indefinite
quadratic form, general complete-DFA readout energies, or a maximum of
quadratic pieces. Those are different hypotheses.

## Exact periodic rate span

The counts of k-block d in the real ternary period of 1/2^h, h>=3, are
the counts of integers x in

    [ceil(d*2^h/3^k), ceil((d+1)*2^h/3^k)-1]

with x congruent to 1 or 3 modulo eight. Its period length is P_h=2^(h-2).
These are counts in two arithmetic progressions, not enumerated long
words. Powers of three visit exactly that remainder set, which proves
the formula. Put

    D_h = 3^k * (period count vector) - P_h * 1.

These vectors have zero sum and zero divergence on the ternary de Bruijn
graph of order k-1. The space V_k of such vectors has dimension
3^k-3^(k-1): the graph is strongly connected, its divergence equations
have rank 3^(k-1)-1, and the total-count equation is independent.

L9885’s evidence checks the count formula against explicit expansions
for h<=9, checks every flow equation, and computes the rank over the
integers/rationals for h=11,...,10+2*3^(k-1). Using ONLY the {1,3} coset,
the ranks for k=1,...,6 are respectively

    2, 6, 18, 54, 162, 486.

They equal dim V_k. The second coset in the output is an extra check and
is not needed for this conclusion. No conjecture that these ranks hold
for every k is used. The exact rank is recomputed from the interval formula; no cached
summary is used.

## Why a detected positive energy increases on one literal chain

If Q does not annihilate V_k, positive semidefiniteness and the full
span give some fixed h with D_h^T Q D_h>0. Set

    v = D_h/(3^k P_h),    c = v^T Q v > 0.

Use the balanced descent/climb construction from L9886
with this h. Only MSB k-block readouts are needed. The value of h need
not be large or depend on the source. The newest length-j_i tail has
centered count vector j_i*v+O_h,k(1). Its phase changes only this bounded
error. The controlled free head has centered counts o(s), and the older
tail has length O(J_i). Therefore on one jointly selected integer,

    Z_k(n_0)=o(s),
    Z_k(n_(i+1))=j_i*v+O(J_i)+o(s)+O(1).

Choose the fixed escalation R large enough to make the older-tail error
small relative to j_i, in the seminorm defined by Q. For all sufficiently
large s, the energy at endpoint i+1 lies between
(c/2)j_i^2 and 2c j_i^2. Take R>3 as well. These energies then strictly
increase from every earlier measured endpoint to every later one. The
linear term a^T Z is O(j_i)+o(s), and cannot reverse those quadratic
increases.

There are more endpoints than the number of possible local f values
(the valuations are fixed and H has at most two values). At a repeated
f, the Phi contribution cancels exactly. F has increased over a literal
forward orbit segment, contradicting payment. This needs no lower bound
on Phi and no assumption that the independently fitted q and valuations
can be realized together: every endpoint is evaluated on that one source.

## The undetected case is bounded boundary data

If Q annihilates V_k, the vector Z_k(n), modulo V_k, is determined by
its initial and terminal (k-1)-blocks. Its sum is zero; its divergence
is the difference of the two endpoint indicators. There are finitely
many such boundary classes. Thus Z_k(n)^T Q Z_k(n) is a finite-range
function of those boundary words. Absorb that value and the boundary
words into the finite part of f. The remaining scalar is an additive
pattern readout plus an arbitrary local function, and the uniformly
Lipschitz obstruction applies. This proves the stated discrete-rank
exclusion for k<=6.

## Native checks and scope

L9883 retains simpler literal feature-and-pattern returns for k=1,2,3.
They are separate exact obstructions to any function of those features.
Full dense-machine count energies retain unbounded state history, and the
present finite-width theorem does not exclude them.
