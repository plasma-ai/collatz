---
name: theory/models_computation/L5872_balanced_deletion_prime_obstruction/_proof
title: "Proof of L5872"
desc: "An explicit period-1819 rational cycle defeats every balanced odd-deletion denominator transfer and every batch of a seven-deletion gadget."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof of L5872

***

Write \(F_v(x)=(3^kx+B(v))/2^n\) and \(D(v)=2^n-3^k\).
Both \(A\) and \(u\) have positive conductors, hence all their nonempty
concatenations do. Their exact data are

\[
 D(A)=5077565,\quad x(A)=410819791/5077565,\qquad
 D(u)=781=11\cdot71,\quad x(u)=29/71.
\]

Deleting positions \({6,9,10,12,13,21,24}\) from \(A\), indexed from
zero, yields \(u^2\). Thus this particular deletion really shortens the
least period from 27 to 10 and preserves denominator divisibility, since
\(71\mid5077565\). The obstruction below concerns extension of this
successful finite gadget.

Modulo 71, both affine multipliers are 1, while

\[
 F_A(x)\equiv x+21,\qquad F_u(x)\equiv x+13.
\]

Thus a concatenation of \(a\) copies of \(A\) and \(b\) copies of \(u\)
is integral at 71 only if \(21a+13b\equiv0\), equivalently
\(a+4b\equiv0\pmod{71}\). Order does not affect this requirement.

For \(W=A^{67}u\), its length and one count are \((1819,1144)\), and
it has 675 zeros. The following exact integer identities give the finite
certificate. They are recomputed from the displayed word by the shared
evidence; the gcd identities use the Euclidean algorithm, with no
factoring assumption or external input.

\[
 \begin{split}
 D&\equiv923=13\cdot71\pmod{5041},\\
 B&\equiv1704=24\cdot71\pmod{5041},\\
 \gcd(D,4^{675}-3^{675})&=71,\\
 q&\equiv13\pmod{71},\qquad \gcd(q,4^{675}-3^{675})=1.
 \end{split}
\]

In particular both \(D\) and \(B\) have exactly one factor 71, which
cancels from the source denominator. Full rational orbit reconstruction,
checking the prescribed parity at every phase, gives \(18<\min x_i<19\).
The least period is 1819: any repetition count divides both 1819 and
1144, which are coprime. The necessary nonterminal integer-cycle count
bound holds by the exact inequality \(2^{1819}3^{1144}<10^{1144}\).
For an actual nonterminal integer cycle this bound follows by multiplying
the branch equations and using each odd state \(y\ge3\):
\(2^n/3^k=\prod(1+1/(3y))\le(10/9)^k\).

For a batch replacing \(j\ge1\) of the \(A\) blocks by \(u^2\), its
translation modulo 71 is

\[
 21(67-j)+13(1+2j)\equiv5j\not\equiv0\pmod{71},\qquad j\le67.
\]

Its conductor is divisible by 71 but its numerator is not, so the
output denominator has a factor absent from \(q\). This proves the
assertion for every ordering and every permitted batch.

Deleting exactly 469 odd letters leaves counts \((1350,675)\). Every
such output still contains an old occurrence of 00. Its denominator
divides \(D'=4^{675}-3^{675}\). If it also divided \(q\), coprimality
would make it integral. It is positive, because its conductor is positive.
For a positive integer cycle the product identity

\[
 2^{n'}/3^{k'}=\prod_{\text{odd }y}(1+1/(3y))\le(4/3)^{k'}
\]

is an equality when \(n'=2k'\), forcing every odd state to be 1.
Its word must then alternate. The retained 00 contradicts this. This
argument covers all 469-element deletion subsets without enumerating them.

Finally, all cyclic concatenations of \(A,u\) can be excluded from the
integer lattice directly. Their block maps are increasing contractions
whose fixed points lie in \([29/71,410819791/5077565]\subset(0,81)\).
In a closed composition, every boundary value lies between the least and
greatest block fixed points: a boundary maximum above that interval cannot
be reached from its predecessor under an increasing contraction, and the
same argument applies to a boundary minimum below it. The parity cylinders
of \(A,u\) have least positive integer representatives

\[
 r_A=33554427\pmod{2^{27}},\qquad r_u=635\pmod{2^{10}}.
\]

They follow by solving \(3^k r+B\equiv0\pmod{2^n}\). Both representatives
exceed 81. No integer boundary value in the forced interval can realize
either block, proving the whole-language exclusion.

**Scope and controls.** \(W\) is a rational calibration, not a positive
integer countercycle. The conclusion rules out a proposed extension on
that rational domain, even with a large minimum and admissible counts.
It does not exclude an integer-only selector or different target counts.
The prime-71 translations and the terminal product bound use coefficient
3 and offset +1. The native \(5x+1\) cycles admit integer simultaneous
deletions with coprime source and target conductors, as the evidence checks;
no general prohibition on joint cancellation is claimed.
