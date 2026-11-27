---
name: theory/g0_cycles/L2561_fresh_determinant_prime_transfer/_proof
desc: "Target numerator cancellation allows ordinary transfer despite a fresh determinant prime."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2561_fresh_determinant_prime_transfer/_proof

***

The condition rad(D_v) dividing D_w omits primes that cancel inside N_v.
It is at most a sufficient restriction defining a subclass of target
counts, not a necessary condition for mixed local/identity transfer.

There is an exact example on the offset-59 control. Let

    w = (1,3,2,1,1,2,5,1,1,4,7),
    D_w = 268258309 = 59*4546751,  N_w = 4546751.

The normalized first phase is 1/59. Let

    v = (1,1,1,1,1,5),  D_v = 295 = 5*59,  N_v = 665.

Five is fresh: D_w = 4 mod 5. It cancels in N_v. The target's normalized
phase vector is

    (133,229,373,589,913,1399)/59.

For arbitrary odd forcing b, the source has first phase X=b/59 and the
target vector is exactly

    (133X,229X,373X,589X,913X,1399X).

Its complete rows are certified by

    2^v_j c_(j+1) = 3 c_j + 59,

including the last row 32*133=3*1399+59. Thus source integrality
59 dividing b certifies every target phase and its full return. At b=59
both are ordinary, with primitive periods eleven and six. This is a
genuine source-to-target certificate despite a fresh target determinant
prime. At b=1 the source is rational, so it is not a counterexample to
L526 or a solution of the ordinary-only supplier.

For fixed words and variable forcing, the exact integrality-transfer
condition is c(v) dividing c(w), where c is the reduced unit conductor.
Indeed source integrality means c(w) divides b, and target integrality
means c(v) divides b; choosing b=c(w) proves necessity. This says nothing
about the existence of a suitable target chosen from an ordinary source.
