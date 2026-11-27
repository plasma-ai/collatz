---
name: theory/models_computation/guarded_mod8/L1231_reset_column_contraction/window_memory
desc: "The 111-count phase has an exact twist-independent two-step contraction."
tags: []
sources: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:13:28Z
---

# theory/models_computation/guarded_mod8/L1231_reset_column_contraction/window_memory

For the sign (-1)^(number of 111 windows), the two-bit state transfer is

    H=[[1,1,0,0], [0,0,1,1], [1,1,0,0], [0,0,1,-1]].

In TWO steps the new state is exactly the two appended bits (c,d).
There is a unique path from every old state to it. Therefore every
twisted two-step product factors as

    (H^2 tensor I) diag_(c,d)(tau_k(c) tau_(k+1)(d)).

The diagonal factor is unitary even when the twists do not commute.
The Gram matrix of H^2 is

    [[4,4,2,2], [4,4,2,2], [2,2,4,0], [2,2,0,4]].

Its eigenvalues are 0,4,6-2sqrt(5),6+2sqrt(5). Hence

    ||twisted two steps||=1+sqrt(5),
    ||twisted n steps||/2^n
         <= ((1+sqrt(5))/4)^floor(n/2).

The cos(pi/8) upper factor is valid, with the strictly
stronger exact factor (1+sqrt(5))/4. It gives joint phase mixing on
arithmetic progressions at a rate uniform in M, with the same 3^M
conditioning factor. It does not prove the window-ell statement for
every cocycle: larger reset-window products must be examined for their
own invariant subspaces. For a de Bruijn memory of length d, however,
a d-step path is uniquely determined by the appended d-bit word, so
the corresponding block product's norm is independent of all its
letter twists. This supplies a concrete finite matrix test for each
fixed local cocycle, before trying longer blocks.
