---
name: theory/g0_cycles/L2284_guarded_boundary_gluing/_proof
desc: "Affine transport of absolute congruence classes, exact real guard cells, and boundary equality by ordinary integer spacing."
tags: []
sources: []
created: 2026-10-26T19:00:00Z
updated: 2026-10-26T19:00:00Z
---

# theory/g0_cycles/L2284_guarded_boundary_gluing/_proof

***

This proof is author-recorded. All exponent words have positive integer
entries. For odd q>=3 and odd c, write

\[
 T_w(x)=\frac{q^{|w|}x+C(w)}{2^{E(w)}},\qquad
 E(w)=\sum_{a\in w}a.
\]

Appending a step of exponent a replaces C by qC+c2^E and E by
E+a. In particular

\[
 C(pf)=q^{|f|}C(p)+2^{E(p)}C(f).
\]

The empty word has E=C=0. A literal future word requires each
intermediate division to give an odd integer, so each a is exactly
v_2(qx+c). Positivity is imposed separately by the real guards.

## Absolute mixed-cylinder transport

Put m=|p|, k=|f|, B=E(p), A=E(f). The ordinary integer sources
of the mixed p/f cylinder obey

\[
 x\equiv C(p)2^{-B}\pmod{q^m},\qquad
 x\equiv (2^A-C(f))q^{-k}\pmod{2^{A+1}}.
\]

The second condition is equivalent to the complete literal future f.
Indeed it makes the final affine numerator 2^A times an odd integer;
reducing successively modulo each prefix power of two gives integral
odd intermediate states. Equivalently, reverse from the odd endpoint:
each prescribed inverse division is integral and odd. The first
condition says that the prescribed m predecessors are integers; the
same reverse argument proves this one step at a time. They need not
be positive unless corresponding real guards are included.

The two moduli are coprime, giving one source residue r modulo
M=2^(A+1)q^m. If y=T_f(x), then

\[
 y\equiv C(pf)2^{-(B+A)}\pmod{q^{m+k}},\qquad y\equiv1\pmod2.
\]

For the first congruence substitute the p congruence into
2^A y=q^k x+C(f), and use the concatenation identity. Conversely
this endpoint congruence makes x=(2^A y-C(f))/q^k an integer
in the p class, and reversing the f steps recovers their literal
valuations. Thus T_f gives a bijection between the source cylinder
and the odd past-pf cylinder. If s is the latter's residue, then

\[
 T_f(r)\equiv s\pmod{2q^{m+k}},\qquad
 \frac{q^k}{2^A}M=2q^{m+k}.
\]

For every real source interval I the target interval is exactly T_f(I).
Every intermediate real guard can first be pulled back and intersected
in I. The bijection preserves that intersection. Replacing T_f(I) by
an unrelated binade would discard information and is not justified.

## Complete hole-return cells

Specialize to q=3,c=1. Put

\[
 J=[(4b-1)/3,2b),\qquad W=|J|=(2b+1)/3.
\]

Since b>=1, J lies in [b,2b). A hole is a member of J congruent
to 3 modulo 4. At such a point the next odd exponent is 1.
Cut the given rational cycle at all these holes. A return word w_j
has k_j odd steps; its endpoint is the next hole and none of its
intermediate states is a hole. Cyclic indices and past contexts may
wrap around the full word more than once.

For each intermediate state retain its dyadic binade, the ceiling 4b,
and the connected side of every no-hole guard containing that state.
Pull these half-open intervals back along the positive affine prefix
maps, together with the conditions that both endpoints lie in J.
Their intersection is a half-open interval I_j containing the rational
source. It may have no ordinary integer. Keeping the union of these
cells when the binades are unspecified loses no integer path.

The source gate consists of I_j intersected with the mixed cylinder
whose past contains m odd exponents and whose future is w_j followed
by one extra exponent 1. An integer y_j in the gate follows the
entire w_j literally, stays in all guards, and has integer endpoint
z_j in J. The extra exponent makes z_j congruent to 3 modulo 4.
Thus y_j to z_j is an actual first return. The future exponent is
needed only for the endpoint congruence; its subsequent real image
does not replace any of the retained return guards.

## The endpoints must coincide at sufficient depth

Assume every gate has a representative y_j. By absolute transport,
z_j has the past label formed by concatenating its source past and
w_j. Its last m exponents equal the m-step past at the next cut.
Consequently z_j and y_(j+1) are congruent modulo 3^m. Both are
holes, so their difference is divisible by 4*3^m. Both lie in the
same half-open J, giving

\[
 |z_j-y_{j+1}|<W\le4\,3^m.
\]

The difference vanishes. This uses ordinary integer differences;
the assertion is false for arbitrary nonzero rational differences
in the same congruence classes.

The paths now concatenate into a positive integer cycle with the
given full exponent word. Its affine map has a unique fixed point:
2^E is different from 3^K, since K>=1. Hence its first state,
and then every state, equals the prescribed rational cycle. Conversely
an integral cycle supplies its own representative at every gate.
The width condition is precisely 12*3^m>=2b+1.

## Variable cuts and the affine controls

The spacing argument also works for qx+c. Suppose cut j has base
interval J_j, first exponent a_j, and incoming depth m_j. Require its
source path of length k_j to start in J_j, end in J_(j+1), and obey
the next cut's first exponent as well as all its own exponents and
real guards. Its image and the next chosen source then agree modulo

\[
 2^{a_{j+1}+1}q^{\min(m_j+k_j,m_{j+1})}.
\]

If this modulus is at least the width of J_(j+1), their difference
vanishes. Here J_j denotes the base cut interval; the refined source
guard cell may be narrower. The endpoint condition must use the next
base interval explicitly.

The cycles (5,7) and (17,25,37,55,41,61,91) for 3x-1, and
(13,33,83) and (17,43,27) for 5x+1, supply their own representatives
and remain cycles under this argument. The constants 4 and 3 in the
hole criterion use the 3x+1 hole formula. Neither the general transport
nor ordinary integer spacing supplies a strict exclusion distinguishing
3x+1 from these controls.
