---
name: theory/spine_potential/paid_excursion/L11424_nonrational_normalized_survivor/_proof
title: "L11424: Proof"
desc: "A positive coefficient survivor has nonrational normalized state and carry generating series."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11424: Proof

***

## Literal source normalization

For shortcut 3x+1 at one fixed positive integer m, write

    X_n = T^(4n)(m), O_n = number of odd steps before time 4n,
    r_n = O_(n+1)-O_n, p_n = 3^r_n,
    16 X_(n+1) = p_n X_n + b_n.

The entire four-bit parity word determines (p_n,b_n); no state or odd-core
change is identified with another. In lexicographic parity order 0000 to
1111, the exact carries b are

    0,8,4,20,2,14,10,38,1,11,7,29,5,23,19,65.

Thus b determines the whole four-step word, and b!=0 implies 3 does not
divide b. The latter also follows from the last odd step: it adds a power
of two after all earlier contributions have been multiplied by three.
The zero carry means the all-even word. This is a complete 16-word check,
not an extrapolation from sample orbits.

Define, in Q,

    Y_n = X_n/3^O_n,       g_n = b_n/3^O_(n+1).

Then 16Y_(n+1)=Y_n+g_n. Formal generating functions obey

    (16-z)Y(z)=16m+zG(z).

In particular Y is rational if and only if G is rational. This formal
identity is separate from evaluating a series at a real or 2-adic point.

## Rationality forces eventual periodicity

Suppose G is rational. Its coefficients satisfy a homogeneous linear
recurrence over Q of some order d, after a finite prefix. A tail of d
consecutive zero coefficients would force all following g to be zero.
That would make all subsequent steps even, impossible for an infinite
positive-integer trajectory. Consequently every sufficiently late window
(g_n,...,g_(n+d-1)) has a nonzero entry.

Normalize that window by its first nonzero entry g_j. Every nonzero ratio
is

    g_k/g_j = (b_k/b_j) 3^(O_(j+1)-O_(k+1)).

Here b_k,b_j are in the displayed finite list and the exponent has absolute
value at most 4(d-1). There are therefore only finitely many normalized
windows. The recurrence determines the next coefficient, and hence the
next normalized window, from the current normalized window. A repeated
normalized window gives an eventually periodic projective state.

More explicitly, for some N,L and R>0,

    g_(n+L)=R g_n                 for every n>=N.

The one scalar R propagates through the fixed homogeneous recurrence;
this is stronger than simply having a sequence of unrelated scale factors.
Choose a nonzero g_n and iterate the identity. For every prime ell!=3,
nu_ell(g_(n+kL))=nu_ell(b_(n+kL)) is bounded, so nu_ell(R)=0. Hence
R=3^t for an integer t. Every nonzero b is a 3-unit, so comparison of
3-valuations then gives b_(n+L)=b_n. Zero positions also repeat. As b is
injective on the 16 parity words, the actual parity word is eventually
periodic.

An eventually periodic positive-integer shortcut trajectory is an eventual
cycle. To see this without assuming Collatz, let a parity period of length
s have multiplier A=3^r, denominator Q=2^s and carry B>=0. For a state x
at its beginning put D=(A-Q)x+B. After k periods,

    D_k=(A/Q)^k D_0.

Each D_k is an integer and gcd(A,Q)=1, so Q^k divides D_0 for every k.
Thus D_0=0 and the state repeats. Positivity forces A<Q: A>Q would give
the fixed point -B/(A-Q)<=0, and A=Q is impossible for a nonempty period.
Repeating a period with A<Q eventually takes the coefficient below one.

Conclusion: on a hypothetical positive source with sigma(m)=infinity,
G and Y are nonrational. The proof does not say every nonperiodic word is
admitted, and it does not rule out positive cycles after a coefficient dip.
