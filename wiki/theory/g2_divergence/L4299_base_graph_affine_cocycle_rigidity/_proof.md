---
name: theory/g2_divergence/L4299_base_graph_affine_cocycle_rigidity/_proof
title: "Affine recodings on the sixteen-state filter graph \u2014 proof"
desc: "Exact argument, hypotheses, computational reduction and remaining scope."
tags: []
sources: []
created: 2026-10-26T14:43:13Z
updated: 2026-10-26T14:43:13Z
---

# Affine recodings on the sixteen-state filter graph — proof

Let F=-1-X^2+X^4+X^5+X^6+X^7-X^8. The graph has the eight-bit vertices
42,74,82,84,85,86,90,106,149,165,169,170,171,173,181,213. From s append
a bit e; retain the edge if t=(2s+e) mod 256 is a listed vertex and F
evaluated on the nine input bits lies in {0,1}. The graph output is that
value. Its eighteen edges are reconstructed and checked against this rule
by the shared evidence, before any linear algebra.

For a chain with digit lambda_e, an affine recoding w_j=rho v_j+b_(s_j)
with a binary output delta_e must obey, for every edge e:s->t,

    128b_t-243b_s+(lambda_e-9)rho=delta_e-9.       (1)

There are seventeen real unknowns (rho and sixteen potentials) and eighteen
rows. For each of the two specified input labellings, the coefficient
matrix has rank seventeen. Choose seventeen independent rows and invert
them over the rationals. This expresses every unknown as a rational linear
function of those seventeen binary output values minus nine.

The omitted row supplies one integer left-kernel constraint. If c_e are
the coefficients of that kernel vector, the necessary and sufficient
condition on the entire eighteen-bit output is

    sum_e c_e delta_e=9 sum_e c_e.               (2)

The evidence checks the kernel identity in each matrix column. It enumerates
all 2^18 binary output assignments exactly by splitting the edges into two
sets of nine and matching their subset sums. Each matching assignment is
then substituted into every row of (1). Rank seventeen ensures that no
real solution is omitted and that each output has at most one solution.
There is no bound on the coefficients and no numerical optimization premise.

With graph-output input labels, exactly 514 solutions remain. Exactly one
has all coefficients dyadic; it is the identity. The least positive slope
is 1, and the next is 72057594037927936/804341908383071. In particular,
none has a positive slope below one.

With input labels given by the LEADING bit of the source vertex, exactly
514 solutions remain, of which 140 have all coefficients dyadic. Exactly
one has slope in (0,1), namely

    rho=804341908383071/72057594037927936=F(243/128).

The next positive slope is 1. The unique contraction is the original
filter expressed in this state representation. The appended bit would
be a different labelling and is not silently substituted here.

The shared evidence utility graph_affine_completion.py reconstructs both
matrices and all solutions. Its entry point checks the stated counts,
positive-slope ranges and dyadic counts afresh. Generated solution lists
are disposable output, not premises or independent verification records.

This class has one potential per base vertex and a common slope. It does
not include larger state graphs, varying slopes or clocks, nonlinear maps,
or operations defined only on a particular integer's smaller language.
It rules out a second contraction in this precise repair class, not an
adaptive H2 descent theorem. No infinite ordinary integer is assumed in
the finite classification, and it does not exclude any quinary or signed
integer orbit.
