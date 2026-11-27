---
name: theory/g0_cycles/L2121_whole_block_transport_lattice/_proof
desc: "Exact additive transport defects, ordinary closure propagation, minimum comparison and the exceptional coordinate quotient."
tags: []
sources: []
created: 2026-10-26T20:13:56Z
updated: 2026-10-26T20:13:56Z
---

# theory/g0_cycles/L2121_whole_block_transport_lattice/_proof

***

Use unreduced affine coordinates: the word T acts as
(p_T X+d*c_T)/q_T. Its multipliers are p_T=p^m*s^n and
q_T=q^m*r^n, and its positive ordinary fixed point is d*c_T/D.
Since T contains A, c_T>0 in either coordinate, hence D>0.
Also D is coprime to 6. Cyclic rotations have the same conductor.

## Complete-block transport

The geometric sums give

    A^k(X) = (p^k X+d*c_A E_k)/q^k,
    B^l(X) = (s^l X+d*c_B H_l)/r^l.

Composition, in chronological word order, gives

    c_(B^l A^k)-c_(A^k B^l)
      = c_A E_k*(r^l-s^l) + c_B H_l*(p^k-q^k)
      = kappa E_k H_l.

Both geometric sums are positive for positive indices. Here
kappa=6487K in W and kappa=288K in Y, so every nonzero move has a
positive defect. Inside B^g A^k, move its final l Bs past A^k. The
preceding B^(g-l) contributes r^(g-l) to the prefix denominator.
If P,Q are the original exterior prefix and suffix, the full-word
defect is therefore

    delta(l) = kappa E_k H_l q_P r^(g-l) p_Q.

Different blocks have unchanged linear parts and lengths. The affine
offset is linear in each block offset, with coefficient the exterior
prefix denominator times suffix numerator. Thus these defects add
exactly, even when several blocks are edited: c_T-c_new=kappa*z>0.
No complementary-subset formula is asserted for nonlinear H_l.

## Literal integrality and the minimum

The old fixed point is ordinary, so the new fixed point

    x_new = x_old - d*kappa*z/D

is ordinary exactly when D divides d*kappa*z. Every edited cyclic
phase has denominator dividing the odd D, by its cyclic fixed-point
formula. Starting at the integral edited cut, the affine maps express
each phase with a denominator that is a power of two. These two facts
force every phase to be ordinary. Each rotated offset is positive,
so all edited phases are positive as well. This is a proof of global
closure and integrality, not a selection assumption.

In W, A strictly increases positive values and B strictly decreases
them. The relation

    6487Y=288W+70025d

intertwines both maps. For any positive Y closure, its associated W
fixed point is positive because its offset and D are positive. Thus
B decreases and A increases on the Y closure too. A minimum follows
B and precedes A, so the required cut exists. Its initial block begins
with the distinguished B; l_1=0 retains it. The old value just after
that B is the old global minimum. Since B is strictly increasing as a
function, applying it to x_new<x_old gives an edited value below that
old minimum. The edited global minimum is at most this value. This
proves strict minimum decrease without identifying its new location.

No claim about the original physical primitive period follows from
preserving macro letter counts and decreasing the macro minimum.

## Exact coordinate lattice

At unit forcing the rational fixed points in both coordinates have
denominators dividing D. If Y is ordinary, the displayed coordinate
relation gives W a denominator dividing 288 as well; gcd(D,288)=1
forces W ordinary. If W is ordinary, Y has denominator dividing
6487. Hence gcd(D,6487)=1 forces Y ordinary. The argument applies to
each cyclic phase.

Now 6487=13*499 and gcd(K,6487)=1. Modulo either prime r=s and p,q,s
are units, so that prime divides D exactly when (q/p)^m=1. The ratio
q/p is 6 modulo 13, of order 12, and 222 modulo 499, of order 166.
Indeed 6^6=-1 and 6^4 is not 1 modulo 13; and 222^83=-1,
222^2 is not 1 and 222^166=1 modulo 499. Consequently

    g=gcd(D,6487)=13^[12 divides m]*499^[166 divides m].

Both divisibility indices are even, proving g=1 for odd m.
Now start with an ordinary Y closure, so its W closure is also ordinary.
For a transport sum z the exact unit edit-integrality tests are
D dividing 288K*z in Y and D dividing 6487K*z in W. Cancelling the
known gcd, without dividing by an unproved unit, gives

    M_Y=D/gcd(D,K),  M_W=D/gcd(D,6487K),  M_Y=g*M_W.

Writing a W-integral z as M_W*b, the Y test becomes g dividing b.
This does not require g coprime to M_W and does not supply b.
For a W-only source with nonintegral Y, the Y congruence instead says
that the Y difference is integral; it cannot be interpreted as target
integrality. The ordinary Y source premise is necessary for that use.

## Controls and missing supplier

For gaps (12,13,14,17), take four As and the indicated B-gaps, with
forcing d=D/7. Both coordinates have effective defect modulus seven.
Modulo seven r=2,s=4 and H_1=1,H_2=6,H_3=0. Therefore a three-B
move at a noninitial A-run supplies an integral descent, although the
one-B complete-run subsets have only the empty and full zero subsets.
The [checker](evidence/main.py) tests all 2730 protected choices,
including zero, and finds 404 nonzero ordinary descents in each
coordinate. The same numbers hold for gaps (12,13,14,20); its odd
macro length supports the one-orbit control in L2122.

The exceptional coordinate factors also occur. For A^m B^n choose
forcing d_W=D/gcd(D,c_W). At (m,n)=(12,162), all W phases are
ordinary but Y has denominator 13. At (166,2241), its denominator
is 499. The checker derives both from the stated words, checking all
W phases. These are scaled controls, not ordinary unit sources.

The congruence consumer is complete. A global unit source has not
been shown to supply a protected nonzero z satisfying it. The
counterexamples to weaker suppliers do not assert that this missing
unit-source input is false.
