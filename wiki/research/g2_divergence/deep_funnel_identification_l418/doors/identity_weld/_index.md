---
name: research/g2_divergence/deep_funnel_identification_l418/doors/identity_weld
desc: |
  Open door (the N3 bridge): [[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]]
  proves the f = 1 identity only at the power-of-three conductor
  3^{2k_1}; the funnel weld to L419's S-unit-conductor family remains
  citable only as residual NAMING until a conductor-transport or
  index-3 descent claim is filed.
tags: []
sources: []
status: open
created: 2026-07-24T12:10:00Z
updated: 2026-10-07T21:07:34Z
---

# research/g2_divergence/deep_funnel_identification_l418/doors/identity_weld

[[research/g2_divergence/deep_funnel_identification_l418/doors/_index|..]]

***

**Status: open.** On 2026-10-07 the transport paragraphs below were
restated: the conductors divisible by \(3^{2k_1}\) are S-unit conductors
\(2^A-1\), not shown to be conductors of L419's recursively generated
family, and the transport is about events of that family's kind.

**The certified scope.** The pointwise strata floors, refuted as worded,
stand in repaired form as
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]]. On the
\(f=1\) stratum, F1 identifies the kernel-pointwise object with the
corresponding coset-segment minimum at the power-of-three conductor
\(3^{2k_1}\). This is an identity at that conductor, but it supplies no lower
bound for the minimum.

**Recorded obstruction (the direct weld only).**
[[theory/g2_divergence/L548_pointwise_strata_floor_repair/_index|L548]] proves that,
for \(k_1\ge1\), \(3^{2k_1}\) is never of the form
\(|2^A-3^K|\), and that \(\langle8\rangle\) has index 3 in
\(\langle2\rangle\). Thus a transport-free inference from F1 to L419's
S-unit-conductor family is unavailable: the funnel weld remains citable only
as residual NAMING. (L419 is refuted as written, on its blanket
no-card predicate; its family of \(\langle2\rangle\)-cosets at S-unit
conductors is named here as an object, not spent as a warrant; the qualified
successor is
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]].) This theorem obstructs the direct route, not every bridge,
so the door remains open.

**Ways in.** A discharge requires a conductor-transport step from
\(3^{2k_1}\) or an index-3 descent from \(\langle8\rangle\) to
\(\langle2\rangle\), landed as its own claim — neither exists in this corpus.
Either bridge must also preserve the windowed minimum and its quantitative
normalization — this door's own prose judgment, not part of L548's
statement. Without such a claim, no consumer may spend F1 as an identity
with L419's family.

**Candidate mechanism (author-recorded; not independently audited).** The
index-3 step is a constant-factor comparison, subject to a load-bearing edge
hypothesis. Fix \(M=3^{2k_1}\), let
\(\operatorname{rep}_M(z)\) be the least positive representative of a unit
modulo \(M\), and split a block
\[
  W=\{a,a+1,\ldots,a+3L-1\}
\]
of consecutive exponents into its three residue classes modulo \(3\). Put
\[
  m_r=\min_{\substack{e\in W\\e\equiv r\pmod 3}}
       \operatorname{rep}_M(2^e),
  \qquad m_*=\min_r m_r,
\]
and choose an exponent \(e^*\) attaining \(m_*\). If
\(e^*+1,e^*+2\in W\), then
\[
  m_*\le m_r\le4m_*\qquad(r\in\mathbb Z/3\mathbb Z).
\]
Indeed, for \(z=\operatorname{rep}_M(2^e)\),
\(\operatorname{rep}_M(2z)\le2z\): it is \(2z\) when \(2z<M\), and
\(2z-M<z\) otherwise. Chaining this inequality twice from \(e^*\) reaches
the other two residue classes. Consequently, a lower bound \(m_r\ge B\) on
any one class gives \(m_s\ge B/4\) for every class \(s\). L548's points
\(2^{-1}8^{-k_2}=2^{-1-3k_2}\) occupy one of these three classes, so, under
the stated edge hypothesis, passage from its \(\langle8\rangle\)-window to
the aligned \(\langle2\rangle\)-window costs at most the factor \(4\).
The edge hypothesis is part of the candidate claim: if the minimizing
exponent is one of the final two points of \(W\), this paragraph supplies no
factor-4 conclusion.

For the one-coset-to-full-window direction needed here, one endpoint of
padding removes that edge condition. Align the F1 class as
\[
  E=\{a,a+3,\ldots,a+3(L-1)\}\subset W
\]
and put
\[
  m_{\mathrm{F1}}^+
   =\min_{0\le j\le L}\operatorname{rep}_M(2^{a+3j}),
\]
adding only the next F1 exponent \(a+3L\). From any exponent attaining
\(m_*=\min_{e\in W}\operatorname{rep}_M(2^e)\), the next exponent congruent
to \(a\pmod3\) is at distance at most two and lies in this padded set.
Therefore
\[
  m_{\mathrm{F1}}^+\le4m_*,
  \qquad\text{hence}\qquad
  m_*\ge\frac14m_{\mathrm{F1}}^+.
\]
Thus a lower bound that covers the one-point-extended F1 segment transfers
to the aligned full window with factor \(4\), even when the unpadded
same-length comparison hits its terminal edge. The extension hypothesis is
explicit: this paragraph asserts no transfer from an unpadded bound that
does not cover the added endpoint. Located in L548's own indexing, the
added point is the F1 exponent of index \(k_2=c-1\) for a segment running
over \(k_2\in[c,c+L-1]\), since the exponents \(-1-3k_2\) decrease in
\(k_2\). So for every interior segment (\(c\ge1\)) the padding point is
itself an F1 point and the transfer costs only one index of slack; at the
family boundary \(c=0\) it is the exponent \(2\), outside the \(k_2\ge0\)
family, and there the padded bound is not free.

This prices the index-3 leg as a constant factor rather than a second
asymptotic obstruction: it costs factor \(4\) and at most one endpoint of
window slack. The live obstruction is conductor transport:
the comparison stays at the fixed modulus \(3^{2k_1}\), whereas L419's
family uses conductors \(|2^A-3^K|\), and L548's N3 arithmetic shows that
the two conductor families do not meet. Nothing here supplies a lower bound
for even one coset minimum. The weld therefore remains citable only as
residual NAMING, and this door remains open.

**Conductor transport: the mechanism, its exact reach, and its limits
(author-recorded; not independently audited).** The remaining debt has a
mechanism, and it is elementary. Write \(\operatorname{rep}_N(x)\) for the
least positive representative of \(x\) modulo an odd \(N\).

*Transport along divisibility.* If \(M\mid D\) with both odd, \(b\) is
coprime to \(D\), and \(W\) is any set of exponents, then
\[
  \min_{i\in W}\operatorname{rep}_D(b2^i)\;\ge\;
  \min\Bigl(M,\ \min_{i\in W}\operatorname{rep}_M(b2^i)\Bigr).
\]
Indeed, put \(s=\operatorname{rep}_D(b2^i)\); since \(M\mid D\),
\(\operatorname{rep}_M(b2^i)=s\bmod M\), which equals \(s\) whenever
\(s<M\). Hence any lower bound \(B\le M\) at the modulus transfers verbatim
to the conductor. Reduction mod \(M\) carries the coset
\(b\langle2\rangle\bmod D\) onto \((b\bmod M)\langle2\bmod M\rangle\) and
carries an index window to the same window, so this is a statement about
offset-windowed events of the kind
[[theory/g2_divergence/L419_coset_minimum_reduction/_index|L419]] reduces to,
at any conductor \(D\) divisible by \(M\).

*Exact reach.* For \(K\ge1\), \(3\nmid|2^A-3^K|\), because
\(|2^A-3^K|\equiv\pm2^A\not\equiv0\pmod3\). For \(K=0\),
\(v_3(2^A-1)=0\) when \(A\) is odd and \(1+v_3(A/2)\) when \(A\) is even,
by lifting the exponent at \(3\mid4-1\). Hence the S-unit conductors
\(|2^A-3^K|\) divisible by \(3^{2k_1}\) are exactly the \(D=2^A-1\) with
\(2\cdot3^{2k_1-1}\mid A\) — the reaching exponent being
\(\operatorname{ord}_{3^{2k_1}}(2)\) — so the least reachable conductor is
\(2^{2\cdot3^{2k_1-1}}-1\), exponentially deep in \(k_1\). Taking \(A\)
minimal recovers L548's N3 without its mod-8 branch: the least S-unit
conductor divisible by \(3^{2k_1}\) already exceeds \(3^{2k_1}\), so none
equals it. Nothing here shows that any of these conductors carries a coset
of L419's recursively generated family.

*Limits.* Nothing descends: at \(M=9\), \(D=63\), \(b=1\) and window
\(\{3,4\}\) the conductor minimum is \(8\) while the modulus minimum is
\(7\), so a bound at \(D\) gives none at \(M\).

*And the coprime branch is closed to comparison outright.* Let \(M,D\) be
coprime and odd. The window minimum at \(M\) depends on the coset label
\(b\) only through \(b\bmod M\), and the one at \(D\) only through
\(b\bmod D\); since \(\gcd(M,D)=1\), the Chinese Remainder Theorem makes
\(b\mapsto(b\bmod M,\,b\bmod D)\) a bijection
\((\mathbb Z/MD)^*\to(\mathbb Z/M)^*\times(\mathbb Z/D)^*\). The two minima
therefore range over the full cartesian product of their achievable sets,
so fixing either excludes no value of the other. Because every family
member with \(K\ge1\) is coprime to \(3^{2k_1}\), no bound at one conductor
transports to the other for that whole branch, uniformly in \(b\). This
bars a METHOD, not the door: L419's object is one recursively generated
family of labels obeying the ladder law, not all \(b\), and a transport
using that recursion is not barred here.

*What is still owed.* This prices the debt; it does not discharge it.
Nothing here supplies a lower bound for any coset minimum, and L419 needs
the whole recursively generated family, whereas the transport above reaches
only an exponentially sparse set of S-unit conductors, none shown to be a
conductor of that family. The obligation is therefore sharp: either supply
the lower bound at \(3^{2k_1}\), after which transport hands over the
\(3\)-divisible conductors \(D=2^A-1\) for free, or find a
non-comparison bridge to the \(K\ge1\) conductors. The weld remains citable
only as residual NAMING and this door remains open.

*One fact, two hats.* L548's N3 pair — non-representability and
\([\langle2\rangle:\langle8\rangle]=3\) — are both consequences of \(2\)
being a primitive root modulo \(3^n\), i.e.
\(\operatorname{ord}_{3^n}(2)=2\cdot3^{n-1}=\varphi(3^n)\). The index is
that of the cubes in a cyclic group of order divisible by \(3\); the
reaching exponent above is that same order. This is why both the
factor-\(4\) pricing and the transport reach turn on \(2\cdot3^{2k_1-1}\).

**Sign-site.** The factor-4 comparison itself is sign-blind. The \(+1\)
enters upstream through L548's plus-map F1 affine carry, which is what lands
the pointwise object at the pure power-of-three conductor \(3^{2k_1}\).
The transfer pinches where that conductor fails N3 against L419's S-unit
family; the sign-blind fixed-modulus comparison does not cross that pinch.
