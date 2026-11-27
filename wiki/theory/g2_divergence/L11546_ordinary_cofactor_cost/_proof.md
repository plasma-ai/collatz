---
name: theory/g2_divergence/L11546_ordinary_cofactor_cost/_proof
desc: Congruence-preserved ordinary originals, exact deposits and the finite-floor bound.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T07:12:31Z
---

# theory/g2_divergence/L11546_ordinary_cofactor_cost/_proof

***

Let P=344373768. The exact congruences

\[
8^P\equiv1\pmod{9^9},\qquad9^P\equiv1\pmod{64},\qquad P\equiv0\pmod4
\]

hold. With \(U=12617649715\), the base r=2 satisfies
\(8^{r+1}U\equiv5\pmod{5\cdot9^9}\) and
\(9^rU-4\equiv\rho(KI)\pmod{64}\), where K=011 and
\(\rho(KI)\) is the native shifted binary cylinder residue.
These guards persist for every r=2+Pt: the mod-5 guard uses P divisible
by four, the mod-9 guard uses the first congruence and the binary guard
uses the second. They imply that Z and N are positive ordinary integers;
also U is 3 modulo 8, so \(d(N-1)=2\).

Direct native composition gives

\[
H(F_{I^8J}(Z))=X_0=8^rU-4,\qquad
F_{I^r}(X_0)=9^rU-4,
\qquad H(z)=(5z+12)/2.
\]

The displayed guards are exactly the input word \(I^8JI^rJ\) and a
following I, not just endpoint congruences without parity constraints.
The source satisfies

\[
F_{11001\,0^{3r-5}}(N)=U+1.
\]

For this word the source odd count is three and its length is 3r. Its
gain is \(27/8^r\). Dividing its endpoint by this entire original
gain gives completion \((U+1)8^r/27\), so

\[
\Delta=\frac{8^r+4}{27},\qquad
\frac{\Delta}{N}=\frac{8^r+4}{8^rU-4}.
\]

The latter is greater than 1/U. It is at most 2/U because
\(8^rU\ge4U+8\), which holds for r at least two and U at least one.
For the fixed U it tends to 1/U. The paired H endpoint grows as \(9^rU\).
This proves the stated failure of every uniform negative-power estimate.

The original source is paid. Both Z and N have depth two, and

\[
\frac{N}{Z+4}
=\frac{(8^rU-4)/27}{(2/45)(8/9)^8(8^{r+1}U-5)}
<\frac5{48}(9/8)^8<\frac13.
\]

Since Z is greater than two, this gives \(N<(Z+4)/3<Z\).
Thus \(J_9(N-1)<J_9(Z-1)\).

For the finite forward floor, I and J blocks grow their positive boundary
values. Inspect their internal phases. The only extra depth-three phase
is the second phase of a J block followed by I; its value is at least
three quarters of that J block's starting shifted value. The first such
phase is after the initial eight I blocks, and

\[
\frac{[(3/4)(9/8)^8]^9}{2^8}>1.
\]

This pays its extra depth relative to the original depth two. Every
later such phase has a larger boundary value. The other phases have no
larger depth and meet the floor directly. This proves the floor throughout
the entire displayed word, uniformly in r.

The fixed integer U+1 reaches the shifted cycle 2,3, as the retained exact
native orbit checks. Each source therefore converges. Different r give
different input/source originals. This is neither a divergent positive
counterexample nor a refutation of an estimate with constants depending on
one fixed original or on a complete-minimum hypothesis. The family tests
the literal plus-ternary formulas; it makes no analogous signed or quinary
exclusion. Author-recorded proof only.
