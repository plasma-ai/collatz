---
name: theory/g0_cycles/L2453_double_one_window_descent/_proof
desc: "Nine complete rows, a one-block cyclic state law, exact exit saving, and a target phase below the source minimum."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2453_double_one_window_descent/_proof

Use shortcut bits P=110, Q=11010, O=1. For a bit word w write
A=|w|, K=sum w, Delta=2^A-3^K, and

    f_w(x)=(3^K x+N(w))/2^A.

The chronological numerator recurrence appending bit e at position i
is N -> 3^e N+e 2^i. An exit is a cyclic bit pair 10.

Put sigma_s(x)=(31x+c)/3^d for s=(d,c), and set

    a=(2,32), b=(3,14), c=(3,20).

The complete dictionary is

| State | P target, next | Q target, next | POOQ target, next |
| --- | --- | --- | --- |
| a | 100, c | 10010, b | 1001111101, a |
| b | 101, c | 10110, b | 1011111101, a |
| c | 110, c | 11010, b | 1101111101, a |

Each row is the exact affine identity sigma_next f_source=f_target sigma_s.
It also follows bit by bit from

    f=(e+c) mod2, d'=d+e-f,
    c'=(3^e c-31e+3^d' f)/2.

The finite table keeps all carries. The evidence independently checks
both affine coefficients and realizes every row on ordinary positive
source and target paths using the dyadic cylinder and the 3-adic guard.

Every P ends at c, every Q at b and every W at a. Assign the state at
each macro boundary from its preceding macro, including across the
cyclic cut. This assignment closes after exactly one original source
turn. It is a complete construction for every assumed parsing.

Every target row begins with 1, so a macro boundary contributes no
target exit. The P and Q rows have respectively one and two internal
exits. A W row has two; its source has three. Thus the complete target
has precisely E-n presented exits.

At a closed boundary the composed identity gives

    3^d N(target)=31 N(source)+c Delta.

One ordinary source supplies Delta>0 and Delta dividing N(source).
Since Delta is prime to six, it divides N(target). A target cyclic
rotation satisfies 2 n_next=3^e n+e Delta, so divisibility propagates
to every target vertex. Every fixed point of a shortcut bit word is
literal in rationals with odd denominator: using a wrong parity branch
introduces an even denominator which subsequent branches cannot remove.
The transferred vertices are therefore positive ordinary integers with
exact prescribed parities. This is where ordinary cyclic integrality
enters; the row realizations alone do not supply it.

All source macros have A<2K. The same holds for the target, so it cannot
be a presentation of the trivial cycle. Passing to its primitive root
can only further lower the presented exit count.

For the additional minimum comparison, P and O increase every positive
input. The intermediate odd vertices inside Q exceed its input. The
whole W increases its input, so the global source minimum cannot occur
at its final Q endpoint. A minimum m is consequently just after a
standalone Q, in state b. Positive periodicity with a P or O implies
m>23/5: all macro maps preserve the interval above 23/5, while a point
at or below it cannot return after a strictly increasing P or O.
The macro after the minimum cannot be Q, which would decrease it.
Both remaining possibilities, P and W, emit a prefix 10 from state b.
After those two target steps its value is

    (3 sigma_b(m)+1)/4=(31m+23)/36<m.

This vertex is positive and ordinary by the preceding transfer.

The multiplier and forcing enter the table and the threshold 23/5.
The ordinary 3x-1 cycles through 5 and 17, and 5x+1 cycles through
13 and 17, are replayed separately by the evidence. Their rows are
not subjected to this dictionary. No claim of path order, bounded
open continuation or bounded source height is used.
