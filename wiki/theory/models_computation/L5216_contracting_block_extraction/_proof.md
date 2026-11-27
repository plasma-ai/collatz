---
name: theory/models_computation/L5216_contracting_block_extraction/_proof
title: "Proof of contracting-block extraction"
desc: "The full odd congruence and an intact minimum block jointly imply integer maximum descent."
tags: []
sources: []
created: 2026-10-27T16:00:49Z
updated: 2026-10-27T16:00:49Z
---

# Proof of contracting-block extraction

***
Fix the notation of the [statement](_index.md). For a word v, composition
of its affine branches gives (A_v z+s N_v)/Q_v, with Q_v=2^length(v)
and A_v=3^ones(v). A positive fixed candidate is s N_v/(Q_v-A_v).

If this candidate is an integer, reduction of the fixed equation modulo 2
gives its prescribed first parity. Its first literal step is an integer
fixed point of the rotated word. Applying the same argument at each rotation
gives every literal parity and every integer phase. All phases are positive
because s>0 and all affine prefixes preserve positivity. Thus full divisor
integrality, once proved, is sufficient; a low-bit match is not substituted.

## Arithmetic transfer

The denominator D is prime to 6. If h_t is the number of ones before cut t,
the prefix equation gives

    N_(rho_t(u)) = 3^h_t * 2^(-t) * N_u modulo D.

For D>1 the inverse of 2 exists; for D=1 there is no condition to check.
Concatenation of r equal-type blocks gives

    D_w = Q^r-A^r,
    N_w = sum_(j=0,...,r-1) A^(r-1-j) Q^j N_(v_j),
    N_w = A^(r-1) (Lambda*N_u + sum_j delta_j) modulo D.

Since D divides D_w, integer closure of the source implies D divides
s N_w. The defect sum vanishes modulo D and A^(r-1)*Lambda is a unit
modulo D. Therefore D divides s N_u. The decoder above gives the entire
positive integer u cycle at unchanged offset s.

## Complete height

Put lambda=A/Q in (0,1) and f_j=s N_(v_j)/D. Each block map is

    F_j(z)=lambda*z+(1-lambda)*f_j.

At cyclic block entry z_j, unwinding one whole block period gives

    z_j = [(1-lambda)/(1-lambda^r)] sum_(a=1,...,r) lambda^(a-1) f_(j-a),

with indices taken modulo r. All weights are strictly positive and sum
to one. Thus, if the f_j are not all equal, every z_j is strictly above
their common minimum. At the intact minimum block b, z_b>f_b.

At any internal phase of this block, the new source label equals the
corresponding phase of the u cycle plus the positive affine prefix slope
times z_b-f_b. The intact block contains all l base phases, including a
phase attaining the base maximum. Hence max(w)>max(u). This uses every
internal phase, not only the block boundaries.

When every block is an exact rotation, all defects are zero. Choosing a
rotation with minimum selected fixed point proves strict descent whenever
the selected fixed points differ; if all agree, the concatenation repeats
the same cycle and has equal maximum. For general defects the minimum must
be taken over the actual modified blocks, as the statement requires.

The type identity E_w=r E_u is immediate. If the source is heavy, so is
the output. At s=1 the terminal cycle has zero excess, so this output is
nonterminal. One may emit u^r when equal total excess is needed: repetition
changes neither its integer labels nor its maximum.
