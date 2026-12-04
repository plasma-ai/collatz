---
name: theory/models_computation/L9598_finite_centered_winding_search/_proof
title: "Proof of L9598"
desc: "Source valuations bound all initial scales; fewer than M ordinary labels decide every direct orbit, and an exact period-doubling certificate separates one traversal from all windings."
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T15:45:00Z
---

# Proof of L9598

Every phase of a nonterminal unit cycle exceeds 1. Otherwise the
cycle contains 1 and is terminal. For an expanding centered trial,
Y=1+2^m(X-1) is an integer and Y<M exactly when
2^m(X-1)<M-1. For a contracting trial, Y=1+(X-1)/2^m is integral
exactly when m<=v2(X-1). These conditions give finite lists at every
one of the source's actual phases, without any assumed residue
independence.

Iterate each trial by its native parity. Among the M-1 positive labels
below M, the trajectory either exits, returns to Y, or repeats a label
after a nonempty tail. A purely periodic partner must return to Y
itself; a tail ending in another cycle is not such a partner. Thus at
most M-1 distinct labels decide each trial.

For a surviving cycle of least period q and odd count l, equal density
means lp=kq. Take L=lcm(p,q) and r=L/p. Repeating the target to
length L gives type (L,rk), the type of w^r. Put D_L=2^L-3^(rk).
The fixed-point equations are

    S(w^r)=D_L X, S(v)=D_L Y.

Substituting Y=1+a(X-1) proves

    S(v)=aS(w^r)+(1-a)D_L.                             (1)

This is the whole edited numerator and divisor. Conversely a literal
same-type partner of any repeated display at that trial has exactly
this native orbit. Its least q divides that display length and satisfies
lp=kq; the finite procedure therefore finds it. The chosen r obeys
r<=q<=M-1. If increased displayed length is required even when r=1,
repeat the accepted output again; this leaves its phases unchanged.

For the source, multiplying its odd-step factors gives
2^p=product_j(3+1/x_j)<4^k, since every odd x_j>1. Hence p<2k.
The density condition gives q<2l, whereas a terminal display has q=2l.
Every accepted output is nonterminal.

This proves completeness, not a successful trial. Exiting the height
range, a nonempty tail, or a different odd density each remains a
possible reason for rejection. The ordinary integer label set and
valuations are precisely where integrality is used.

## Genuine period doubling at a native offset

Let

    w=0110011111101000,
    v=11010000111100011111011011010010.

The source has p=16,k=9, Q=65536,A=19683,D=45853,S(w)=89806.
At offset s=45853 its initial phase is X=89806. Let R=Q+A=85219.
Literal composition gives

    D_2=Q^2-A^2=R D=3907546807,
    S(v)=R(2S(w)-D)=11398808221,
    Y=sS(v)/D_2=2X-s=133759.

Iterating every prescribed native bit gives complete maxima 927362
and 839090. All sixteen source phases and all thirty-two target phases
are distinct, so the least periods are exactly 16 and 32. These words,
all phase reconstructions, and the integer identities are retained in
the evidence; no discovery output is required.

Across the first source traversal the centered scale changes from
2 to 2/3, and across the second it returns to 2. The target halves
have eight and ten ones. Their total agrees with two source traversals,
even though neither individual half preserves the source odd count.

At each native source cut, write the trial as Y=s+a(X-s). For a=2^(-m),
integrality bounds m by v2(X-s); for a=2^m, the strict bounds 0<Y<M
cut off the monotonically expanding distance from s. For every trial,
decode the exact candidate numerator aS(rotation(w))+(1-a)D at type
(16,9). Its leading bit is forced by numerator parity; remove a zero
by dividing by 2, or remove a one by subtracting 3^(k-1) then dividing
by 2. A negative remainder or exhausted odd count rejects; success
requires zero final remainder and zero remaining odd count.

The complete finite calculation has 49 admissible cut/scale trials,
with largest exponent 5. None decodes to a cycle with smaller complete
maximum. Thus the two-traversal success cannot be recovered by any
one-period dyadic centered descent at any source cut. This is an exact
native-offset example, not a unit source obtained by division.
