---
name: theory/g0_cycles/L2909_finite_adic_profile_obstruction/_proof
desc: "A finite future fixes the binary residue, a finite past fixes the ternary residue, and the remaining residue coordinates form a permutation extension of an irrational rotation."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2909_finite_adic_profile_obstruction/_proof

***

Write the two ordinary affine maps as

\[
 P(h)=(9h+5)/8,\qquad Q(h)=(27h+19)/32.                 \tag{1}
\]

The corresponding physical words are (1,2) and (1,1,3).
The proof first constructs limiting inequalities using literal integer
returns. It then uses an invariant finite-fiber system to force those
inequalities to be equalities on open intervals. A further literal
integer return within such intervals contradicts strict descent.

## The limiting circle and its exact return geometry

Set

\[
 I=[4/3,16/9),\qquad c=128/81,
 \qquad
 T(z)=\begin{cases}(9/8)z,&z<c,\\(27/32)z,&z\ge c.
 \end{cases}                                                   \tag{2}
\]

In logarithmic coordinates on I, with its endpoints identified, this
is rotation by log(9/8) on a circle of length log(4/3). The quotient
of these two logarithms is irrational: equality to p/q would imply
3^(2q+p)=2^(3q+2p), which is impossible for integers q>0 and p>0.
Every orbit is therefore dense. One elementary proof uses the
pigeonhole principle to obtain arbitrarily small nonzero rotation
increments, whose successive multiples meet every open interval.
Every tail is also dense. Normalized measure dz/(z log(4/3)) is
invariant, since it is uniform measure in the logarithmic coordinate.

For a point z in the interior of the P branch, choose integers h with
h/2^H tending to z and h=27 modulo 32. Then h and P(h) are odd
and 3 modulo four. For sufficiently large H they are in J_H, and
(3h+1)/2 is an odd integer in [2b,4b). The equations in (1)
give exact valuations 1,2. For an interior Q point use h=55 modulo
128. The intermediate values (3h+1)/2 and (9h+5)/4 are odd and
in [2b,4b), and the last division has exact valuation three.
Its two endpoints lie in J_H. The strict branch intervals in (2)
give all these real inequalities with room for the bounded constants.

Thus any additional fixed congruences compatible with these binary
conditions can be imposed by CRT, without losing the limiting geometry.
The intermediates are new odd vertices, so no earlier old hole is met.

## Binary future and ternary past

Write

\[
 M=2^r3^s m,\qquad \gcd(m,6)=1.
\]

It is harmless to increase r to at least seven: a family indexed
modulo M induces a family at a multiple of M by reduction of indices.
Allow s=0 and m=1, with their residue coordinates then singletons.

Outside the orbit of the two branch endpoints, every z has a unique
bi-infinite P/Q itinerary under T. For a label L write its affine map
as (p_L h+c_L)/q_L, with

\[
 (p_P,q_P,c_P)=(9,8,5),\qquad(p_Q,q_Q,c_Q)=(27,32,19).
\]

Define a binary code a_r(z) modulo 2^r from a sufficiently long
future L_0,...,L_(n-1). Start at an arbitrary terminal residue and
apply the inverse affine rows

\[
 h_i=(q_{L_i}h_{i+1}-c_{L_i})p_{L_i}^{-1}pmod {2^r}.           \tag{3}
\]

If the sum of the binary exponents of the q_L is at least r,
the result does not depend on the terminal residue: its coefficient
is divisible by 2^r. Appending more future letters therefore gives
the same code. These compatible codes have the covariance

\[
 p_L a_{r+a}(z)+c_L
       \equiv 2^a a_r(Tz)\pmod {2^{r+a}},
 \qquad q_L=2^a.                                               \tag{4}
\]

There is no division by two modulo 2^r in this argument. Equation
(4) retains the extra a input digits needed to fix the output digits.
The compatible future codes at consecutive physical odd steps are
odd: inverting a row h=(2^e h'-1)/3 with e>=1 makes h odd.
Since the next state is also odd, its specified exponent is exact.
Every block begins with exponent one, so its start is 3 modulo
four. In particular the first block and the next block give exactly
the P and Q congruences used above.

Define a ternary code b_s(z) modulo 3^s from a sufficiently long
past. Start at an arbitrary residue before that past and use

\[
 h_{i+1}=(p_{L_i}h_i+c_{L_i})q_{L_i}^{-1}pmod {3^s}.            \tag{5}
\]

Once the sum of the ternary exponents of p_L is at least s,
the coefficient of the initial residue vanishes. This gives
compatible codes with

\[
 b_s(Tz)=(p_L b_s(z)+c_L)q_L^{-1}pmod {3^s}.                    \tag{6}
\]

Modulo three a P image is one and a Q image is two. Consequently
all these ternary codes are units when s>=1. We may increase s
to one if necessary, which proves the prime-to-three version too.

Each finite code depends on finitely many past or future labels.
It is therefore constant on each open cell of a finite partition
of I. The excluded endpoints are finitely many iterates of the
branch cut and seam. Add more such endpoints when source and
target codes of different precisions are being considered.

## Limiting inequalities on a finite-fiber system

For t modulo m let R(z,t) be the CRT residue modulo M with components
a_r(z), b_s(z), and t. Define

\[
 g_t(z)=f_{R(z,t)}(z),\qquad
 \pi_L(t)=(p_Lt+c_L)q_L^{-1}pmod m.                             \tag{7}
\]

The map pi_L is a permutation, since p_L and q_L are units modulo m.
The functions g_t are bounded and continuous on each open coding cell;
they may jump at its finitely many endpoints.

Fix an interior point z, its label L, and t. Impose on h the CRT
conditions a_(r+a)(z) modulo 2^(r+a), b_s(z) modulo 3^s, and
t modulo m. For every sufficiently large H there is such an h
within a fixed bounded distance of 2^H z. The exact P or Q
return from h has an integer endpoint w. By (4)--(6), its residue
modulo M is R(Tz,pi_L(t)); its source residue is R(z,t).
Both endpoints are prime to three. Applying the hypothesized
strict inequality and taking H to infinity gives

\[
 g_{\pi_L(t)}(Tz)\le g_t(z).                                    \tag{8}
\]

Only non-strict inequality survives this limit. All subsequent
strictness comes from an actual finite-level integer edge.

The transformation

\[
 (z,t)\longmapsto(Tz,\pi_L(t))                                  \tag{9}
\]

preserves the product of normalized logarithmic measure and uniform
measure on the m residues. Indeed T preserves the first measure,
and each pi_L permutes the second. Integrating (8), the difference
has integral zero and is nonnegative. It follows that (8) is an
equality almost everywhere, for every t.

At a point avoiding the finite source and target cell boundaries,
both sides are continuous on a neighborhood. A strictly positive
difference there would have positive integral. Hence equality holds
at every such point.

## Why equality makes the profiles locally constant

Sort the finite vector (g_t(z)) into nondecreasing order. Because
pi_L is a permutation, equality in (8) makes this sorted vector
invariant under T away from the stated finite boundaries.

Choose an orbit avoiding all forward and backward iterates of those
boundaries; this omits only a countable set. The sorted vector is
constant along this orbit. The orbit is dense and the sorted vector
is continuous inside every coding cell, so it takes the same fixed
vector at every point of every open cell.

On a connected open cell, each g_t is continuous and takes values
in the finite set of entries of this fixed vector. It is therefore
constant on that cell. Equality (8) matches the constant on a source
cell to the constant on its corresponding target cell. Neither
ergodicity of the finite extension nor equality between all residue
components has been assumed.

Choose z in one P branch cell such that Tz is in an open target
cell, and choose any t. Use the same CRT construction as before.
For sufficiently large H, h/b lies in the source cell and w/b
lies in the target cell. Their residues are the corresponding
R values. Local constancy and (8) now give the exact equality

\[
 f_{w\bmod M}(w/b)=f_{h\bmod M}(h/b),                            \tag{10}
\]

on a literal ordinary P return. This contradicts the proposed
strict decrease. Such a source cell exists because only finitely
many points have been removed from a nonempty open P interval.

This proves the theorem for every fixed M, including M=1 and
arbitrary fixed binary and ternary precision.

## Integrality, controls, and remaining scope

The contradiction uses CRT-selected positive integers with exact
odd-step valuations and literal intermediate values. It does not
replace them by a density, a rational cycle, or a 2-adic orbit.
The binary and ternary codes are tools for choosing those integers.
The invariant limiting object is used only to constrain the proposed
continuous profiles.

This is an obstruction to strict rankings, not to cycles. In
particular it makes no inference excluding the 3x-1 or 5x+1
controls. The exact checker retains their ordinary cycles and
the corresponding dyadic normalization. A different sign or
multiplier would require its own physical return words and codes.

The theorem does not apply to functions changing with H. Nor does
it apply when the residue precision increases with H: the fixed
open coding cells and the fixed CRT modulus in the last step would
then change during the limit. Complete cycle inequalities and
nonlocal forest information remain outside its hypotheses.
