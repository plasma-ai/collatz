---
name: theory/g0_cycles/L12547_minimal_predecessor_retraction/_proof
desc: "Proof and exact scope of L12547."
tags: []
sources: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# theory/g0_cycles/L12547_minimal_predecessor_retraction/_proof

Since \(2^e\equiv2^a\pmod3\), the number
\(r=(2^aS(x)-1)/3\) is integral and odd. Rearranging the source equation
proves
\[
 x=4^k r+(4^k-1)/3,\qquad 3r+1=2^aS(x).
\]
The last right-hand odd factor is exactly \(S(x)\); hence \(S(r)=S(x)\)
with exponent \(a\). For positive odd \(S(x)\), integrality of the
formula gives \(r>0\); the first identity then gives \(r\le x\).
The exponent at \(r\) is already one or two, so \(R(r)=r\).
Moreover \(r=1\) implies \(2^a S(x)=4\), forcing \(a=2,S(x)=1\).
Conversely \(S(x)=1\) requires even \(e\), and gives \(r=1\).

Writing composition from right to left yields
\[
 SR=S,\quad R^2=R,\quad FR=RS,\quad SF=S^2,
 \qquad F=RS.
\]
If \(C\) is an \(S\)-cycle, the equation \(FR=RS\) makes \(R(C)\)
an \(F\)-cycle. Equal \(R\)-images have equal \(S\)-successors;
because \(S\) permutes \(C\), the map \(R\) is injective on its
phases. Conversely \(SF=S^2\) makes \(S(Z)\) an \(S\)-cycle for
every \(F\)-cycle \(Z\). Equal \(S\)-images have equal \(F\)-images,
so \(S\) is injective on \(Z\). The set identities
\(SR(C)=C\) and \(RS(Z)=F(Z)=Z\) prove the inverse correspondence.
Primitive periods are preserved. The singleton base is fixed by both
maps and is the only cycle mapped to itself through the base.

Every phase \(y\) of a nontrivial ordinary cycle is prime to three,
as follows from the incoming row. Precisely one \(a(y)\in\{1,2\}\)
satisfies \(2^{a(y)}y\equiv1\pmod3\). All its positive odd inverse
images are
\[
 P(y,k)=\frac{2^{a(y)+2k}y-1}{3},\quad k\ge0.
\]
The minimal one is \(R(x)\) for its predecessor \(x\in C\), and
exceeds one since \(S(x)=y>1\). All higher levels strictly increase.
Equal members first have equal actual successors, hence equal \(y\),
and then equal \(k\). Thus different labels are distinct.

After its first literal row, any member remains on \(C\). A member
lying on any closed literal path must therefore belong to \(C\)
itself, and that path traverses the primitive cycle an integer number
of times. No strict primitive-rank descent follows merely from inverse
projection. At ordinary forcing, an endpoint error strictly below two
between odd integers is zero, so the same conclusion applies to a
near-prefix graph with that error window.

For distinct members \(u,v\), stripping all factors two and three
from \(|u-v|\) gives a nonzero positive integer. There is no assertion
that it remains in the same basin, exceeds one, or has a small iterate.
For example, even the induced map is not a literal binary reduction:
\(R(13)=3,R(5)=1,F(3)=1\), whereas \(S(3)=5\).

**Controls.** Replacing 1 by an odd forcing \(c\) gives the same algebra
where the maps and divisions are defined, but positivity of \(R_c\)
must be checked separately. The evidence preserves the signed cycles
through 5 and 17 and the three negative ordinary controls. For multiplier
five the corresponding exponent residue has period four and inverse
levels multiply by 16; its cycles through 13 and 17 are preserved too.
None of these identities excludes a cycle. Their cycle correspondence
is a reformulation of the ordinary target, not a weaker keystone.
