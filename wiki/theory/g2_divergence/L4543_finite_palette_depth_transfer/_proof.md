---
name: theory/g2_divergence/L4543_finite_palette_depth_transfer/_proof
title: "Finite exact palettes transfer the full depth envelope \u2014 argument"
desc: "A synchronous exact palette with N positive unit slopes and offsets gives D_Y(t)<=D_X(t)+5N without word completeness."
tags: []
sources: []
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:40:00Z
---

# Finite exact palettes transfer the full depth envelope — argument

***

The statement is [[theory/g2_divergence/L4543_finite_palette_depth_transfer/_index|L4543]].

Write d(x)=v2(x+1) and D_X(t)=sup_{h>=0}(3d(X_(t+h))-2h)
for a positive integer orbit. The normalized exact rule is

    Y_t=A_t X_t+B_t, e_t=X_t mod2, delta_t=e_t+B_t mod2,
    A_(t+1)=3^(delta_t-e_t) A_t,
    B_(t+1)=(3^delta_t B_t+delta_t-e_t A_(t+1))/2.   (N)

Here A_t is a positive rational 2-adic unit and B_t is 2-adically
integral. The parity delta_t is interpreted in Z/2Z. All displayed
relations are exact branch identities, not merely pointwise fits.

**Finite-palette consumer.** Suppose actual positive orbits X_t,
Y_t satisfy Y_t=A_t X_t+B_t under (N), and the path uses at most N
distinct coefficient pairs, with all A_t>0. Then

    D_Y(t) <= D_X(t)+5N.                            (F)

In particular a divergent H2 X supplies divergent H2 Y. This needs
no word completeness, no input run bound, and no merger classification.

To prove (F), examine an output odd run of length D starting at u.
Along it, A changes to 3A exactly at input zeros, and otherwise stays
fixed. A repeated coefficient state in this run therefore encloses
only input ones. At fixed A, an input/output-one step sends
B to (3B+1-A)/2, whose only finite cycle is B=A-1. Thus within N
steps either the output run ends or a centered state B=A-1 is reached.
At a centered state B is even, so delta=e; while the output run
continues the input is odd and the state stays centered. If D>N,
there is r<=N with d_X(u+r)>=D-r. It follows that

    3D-2(u-t) <= D_X(t)+5r <= D_X(t)+5N.

If D<=N, the same bound follows from D_X>=0. Take the full future
supremum. A finite positive slope bank and bounded offsets also give
Y_t>=A_min X_t-max|B|, proving divergence transfer.

The retained D23 finite graph is a nontrivial restricted control. The proof also explains why finite
parity-count range alone is insufficient: its coefficients may still
have unbounded intercepts, so the repeated-state step would be missing.

**Half-source specialization, proved.** If the same-clock C_t in the identity x_t+1=A_t(y_t+1)+C_t
takes only finitely many values eventually, then the original h is
divergent H2 whenever n is. At an output-even time the pair updates give

    A_t=C_t+1-2C_(t+1)          if the input is even,
    A_t=C_t-(2/3)C_(t+1)        if the input is odd.

So A_t lies in one finite positive set at every sufficiently late
output-even time. There are infinitely many such times for a positive
ordinary h. Between them A can only stay fixed or fall by factors of
three; the even step at the left endpoint can raise it at most by
three. The next even endpoint gives a positive lower bound. Thus A_t
also lies in a finite bank, since A_t=2*3^k. The finite pair path
normalizes to Y_t=a_t X_(t+1)+b_t, with

    a_t=2/(A_t 3^e_t),
    b_t=-(A_t+C_t-1)/A_t-e_t/(A_t 3^e_t),

where e_t is the input parity. This is a finite positive unit-slope
palette, so (F) applies with the one-step clock shift.

Therefore a hypothetical stable minimum must have infinitely many
eventual C values. This does not prove they cannot occur. Bounded real
size with unbounded ternary denominators is still allowed. The new
consumer repairs the future-preservation link of an actually supplied
finite restricted machine; it supplies neither that machine nor an
all-H2 coverage theorem.

The argument about finite output-odd paths is valid for the native
controls with their own odd-run coordinate and centered line. The
specific identity d(x)=v2(x+1), finite complete envelope, and paid
ternary source are not silently transferred to 5x+1 or to a signed
fixed point with an infinite odd tail.
