---
name: theory/models_computation/relational_induction/L8234_post_exit_same_center_refill/_proof
desc: "Proof of L8234, with exact native guards and its stated scope."
created: 2026-10-27T17:33:05Z
updated: 2026-10-27T17:33:05Z
---

# theory/models_computation/relational_induction/L8234_post_exit_same_center_refill/_proof

***

Let K=7r+1. The two displayed congruences have coprime moduli
9 and 2^(11s+3), so they specify infinitely many positive w.
The binary congruence forces w odd and

    u=[3^(K+1)w+19]/2^(11s+2)

to be a positive odd integer. The first congruence makes n a positive
integer divisible by 3; since r>=15 it is also n=3 mod8.

The two affine word identities are

    OOE(x)=(9x+5)/8,
    V(x)=(2187x+2363)/2048.

The first sends n to 3*2^(11r)w-17. Repetition of V, with its
native guard x=-17 mod2048 at each step, gives z=3^K w-17.
The binary congruence further implies z=2 mod4. Therefore EO is
an actual continuation and yields

    (3z+2)/4=(3^(K+1)w-49)/4=2^(11s)u-17.

The next s native V circuits give 3^(7s)u-17.

Every nonempty prefix of OOE and V has homogeneous multiplier greater
than one and positive carry. These facts follow from their respective
prefix multipliers; for V they are

    3/2,9/4,27/8,81/16,81/32,243/64,
    729/128,2187/256,2187/512,2187/1024,2187/2048.

Thus those blocks exceed their incoming positive value at every step.
Writing the first exit relative to n gives

    z=C_r n+(47/3)C_r-17,
    C_r=(9/8)(2187/2048)^r.

The exact integer inequality 9*2187^15>24*2048^15 and monotonicity
in r show C_r>3 for r>=15. Hence z/2>n, and the next odd step
increases the value again. The final V circuits then stay above n.

In particular the exhausted first run can be followed by a run with
any prescribed length s>r. The statement constructs distinct positive
integers through CRT for distinct choices; it does not splice these
finite words into one ordinary infinite trajectory.
