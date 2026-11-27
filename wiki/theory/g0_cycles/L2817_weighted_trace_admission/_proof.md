---
name: theory/g0_cycles/L2817_weighted_trace_admission/_proof
desc: "Literal word admission, weighted half equations, full conductor cancellation and original-period decrease."
tags: []
sources: []
created: 2026-10-28T20:12:26Z
updated: 2026-10-28T20:12:26Z
---

# theory/g0_cycles/L2817_weighted_trace_admission/_proof

For a positive-exponent word w, repeated substitution gives the affine map

\[
 F_{w,d}(x)=\frac{3^{|w|}x+dC(w)}{2^{\sum w}},\qquad
 C(pq)=3^{|q|}C(p)+2^{\sum p}C(q).
\]

Its closed anchor is dC(w)/D(w). Every nonempty carry and determinant is
odd, and D(w) is coprime to 3. If w starts with e and w' is its cyclic
rotation, then

\[
 2^e C(w')=3C(w)+D(w).
\]

Thus D(w) divides dC(w) if and only if it divides the carry times d at
every phase. At odd integer d the resulting integers are odd. The
displayed equations therefore have exactly the indicated valuations:
2^e times the next odd integer is 3 times the present odd integer plus d.
There is no separate parity assumption. When d,D(w)>0, all rotated
anchors are positive. Consequently q(w) divides d exactly when the
whole literal orbit is integral. This uses full divisibility, including
prime powers. At unit forcing the rational phases have odd numerator
and denominator, so the same literal valuations are meaningful.

Write a=3^t and b=2^R. For the source W=uv, its determinant is DE and
its carry is aC(u)+b2^h C(v). Since D,E are coprime, reducing the carry
modulo each gives aSigma and aDelta, respectively. Both factors are
coprime to a. This proves the stated factorization of q(W).

The two half-boundary equations are

\[
 dC(u)=2^{R+h}y-ax,\qquad dC(v)=2^{R-h}x-ay.
\]

Addition and subtraction after weighting the second equation give

\[
 D(x+2^h y)=d\Sigma,\qquad E(2^h y-x)=d\Delta.
\]

The hypotheses imply

\[
 z=\frac{dC(f)}D
   =\frac{x+2^h y+\kappa d}{2^s}.
\]

Solving this equation together with 2^h y-x=dDelta/E gives both inverse
formulas. Moreover,

\[
 \gcd(D,C(f))=\gcd(D,\Sigma+\kappa D)=\gcd(D,\Sigma),
\]

because D is odd. Full E cancellation now gives q(W)=q(f). The literal
rotation argument proves admission and positivity in both directions at
the same d. Keeping the source word and distinguished phase reconstructs
every source row. The inverse is not asserted on arbitrary undecorated
targets or on words that fail the hypotheses.

If W is primitive, its actual odd period is 2t. A word describes the
unique literal parity sequence of its anchor, so a smaller orbit period
would make its word a repetition. The target's actual period is at most
t. A constant target has one exponent e at every position, so R/t=e is
an integer; no such integer lies strictly between log2(3) and 2. Hence
the target is nonconstant and strictly lowers the original lexicographic
rank (actual odd period, odd maximum), without any condition on the new
maximum.

The proof never asserts the existence of kappa or a word f with the
required carry. Integer offsets can change the anchor; they do not by
themselves supply word membership.
