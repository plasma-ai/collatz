---
name: mint_stage/MARGIN_LEMMAS
desc: |
  ATTACK 21.1: the exact drift ledger (B1a fixed-q, B1b dynamic) and the margin certificate (Lemma B2) with proofs; the six-entry mod-9 steering table. Body verbatim from tmp/attack/; frontmatter added at staging.
created: 2026-07-29T23:51:10Z
updated: 2026-07-29T23:51:10Z
---

# mint_stage/MARGIN_LEMMAS

Outcome rung: **Candidate proof awaiting adversarial audit.** These lemmas are
general exact algebra. Their finite application below covers only the stated
constructor runs and does not close L247's all-rung door.

## Definitions

Write

\[
f(v)=\frac{2v-1}{3}
\]

for a legal odd backstep. This is the backward read of the forward \(+1\).
For a unit \(v\bmod 3\), the constructor uses the least steering gap
\(A(v)\in\{0,1,2,3\}\) for which \(2^{A(v)}v\bmod 9\in\{2,8\}\). Exactly

\[
\begin{array}{c|rrrrrr}
v\bmod 9&1&2&4&5&7&8\\ \hline
A(v)&1&0&1&2&3&0 .
\end{array}
\]

At odd-backstep epoch \(j\), let \(x_j\) be the base state and \(y_j\) its
companion. Put \(a_j=A(x_j)\) and \(\tilde a_j=A(y_j)\). The states after the
odd backstep are

\[
x_{j+1}=f(2^{a_j}x_j),\qquad
y_{j+1}=f(2^{\tilde a_j}y_j).
\]

The initial companion for bump level \(l\) is \(y_0=4^l x_0\).

## Lemma B1a: fixed-\(4^l\) drift ledger

Fix \(q=4^l\) and \(D_j=y_j-qx_j\). Then

\[
D_{j+1}=
\frac{
q x_j(2^{\tilde a_j+1}-2^{a_j+1})
+2^{\tilde a_j+1}D_j+(q-1)}
3. \tag{1}
\]

If the steering gaps agree, this reduces to

\[
D_{j+1}=\frac{2^{a_j+1}D_j+q-1}{3}. \tag{2}
\]

A synchronized doubling sends \(D\mapsto 2D\). Steering differs exactly when

\[
A(y_j\bmod 9)\ne A(x_j\bmod 9),
\]

or, equivalently after substituting \(y_j=qx_j+D_j\), when the two residues
read different entries of the displayed six-entry table.

**Proof.** Before the odd steps the two values are
\(X=2^{a_j}x_j\) and \(Y=2^{\tilde a_j}(qx_j+D_j)\). Subtract
\(qf(X)\) from \(f(Y)\) and collect terms. This gives (1), and (2) is
the case \(a_j=\tilde a_j\). Both sides are integers because both
backsteps are legal; the displayed numerator is their exact thrice-difference.
The doubling identity is immediate. The steering criterion is the definition
of the deterministic mod-9 steering rule. \(\square\)

The formula explicitly handles different steering gaps; requiring equal gaps
would be false on the committed runs (the executed table records tens of
thousands of steering divergences).

## Lemma B1b: dynamic normalized drift ledger

Let

\[
e_j=\operatorname{bitlen}(y_j)-\operatorname{bitlen}(x_j),\qquad
d_j=y_j-2^{e_j}x_j .
\]

This definition permits negative \(e_j\); all powers of two are then exact
rationals. After steering set

\[
e_j^*=e_j+\tilde a_j-a_j,\qquad
d_j^*=2^{\tilde a_j}d_j .
\]

If the two odd backsteps have the same deep/shallow type, then

\[
e_{j+1}=e_j^*,\qquad
d_{j+1}=\frac{2d_j^*+2^{e_j^*}-1}{3}. \tag{3}
\]

**Proof.** Steering adds \(a_j\) and \(\tilde a_j\) to the respective bit
lengths and multiplies the normalized drift by \(2^{\tilde a_j}\). Equal
deep/shallow type means the two odd backsteps lose the same number (zero or
one) of value bits, hence preserve the steered bit-length difference. Finally,
subtract \(2^{e_j^*}f(2^{a_j}x_j)\) from
\(f(2^{\tilde a_j}y_j)\). \(\square\)

## Lemma B2: exact margin certificate

For a base state \(x\) with \(b=\operatorname{bitlen}(x)\), define

\[
H(x)=3\cdot 2^{b-2},\qquad M(x)=|x-H(x)|.
\]

For a companion \(y\), put

\[
e=\operatorname{bitlen}(y)-\operatorname{bitlen}(x),\quad
d=y-2^e x,\quad W(x,y)=\frac{|d|}{2^e}.
\]

If

\[
M(x)>W(x,y), \tag{4}
\]

then \(x\) and \(y\) have the same deep/shallow type. Consequently, if (4)
holds at every common odd-backstep epoch, their deep/shallow itineraries agree
through those epochs, even when their mod-9 steering gaps differ.

**Proof.** The companion's boundary is
\(H(y)=2^eH(x)\), by the definition of \(e\). Therefore

\[
y-H(y)=2^e(x-H(x))+d.
\]

Condition (4), equivalently \(2^eM(x)>|d|\), says the perturbation cannot
change the sign. The sign is precisely the dichotomy: nonpositive is deep and
positive is shallow. Apply this one epoch at a time, using (3) after every
certified same-branch comparison. \(\square\)

Strictness is necessary for this certificate. The executed negative control
\((x,y)=(23,97)\) has \(e=2\), \(d=5\), \(M(x)=1\), scaled slack
\(2^eM-|d|=-1\), and opposite branch types.

## Landing consequence

For a stage pair starting at \(x_0\) and \(4^l x_0\), the initial deficits
differ by \(2l\). Steering doublings preserve each deficit, and every odd
backstep decreases it by one (shallow) or two (deep). Hence, once Lemma B2
certifies a shared deep/shallow word, the existing no-three-deep word lemma
applies verbatim: its skipped deficit levels contain no triple
\(\{v,v+2,v+4\}\), so some \(l\in\{0,1,2\}\) lands. This is the promised
certification upgrade from “no margin event observed” to “the finite stage is
outside its exact divergence window.”

## Sign-site and wall scoping

The \(+1\) enters at the \(-1\) in \(f(v)=(2v-1)/3\). It is exactly the
\(q-1\) term in (1), and the \(2^{e_j^*}-1\) term in (3). At an unsteered
first backstep with \(q=4\) and zero drift, (2) gives \(D_1=1\):
\(f(4v)=4f(v)+1\). For the \(3n-1\) twin the inverse branch is
\((2v+1)/3\), and both constants reverse sign; in particular the corresponding
identity is \(f_-(4v)=4f_-(v)-1\). Thus the ledger is sign-consuming, not a
covariant sign-blind statistic, as required by the L321 separator.

This is a constructor-side combinatorial lemma, not a divergence-only kill, so
the L34 constant-stride ghost is outside its conclusion. It makes no
all-orbits-home or cycle-kill assertion. L260/L261 price the remaining
all-rung inhomogeneous-approximation problem; this draft cites their terrain
but consumes no unproved continuation of their certified ladder.

## Exact limitation

The algebra above is general, but the executed certification is finite. It
does **not** prove that (4) holds for all \(l\in\{0,1,2\}\) on every z-ladder
rung, nor that the z-ladder terminates. Therefore it does not meet either
closing arm of the `margin_events` door. What it establishes is the precise
brick for the next attack: an unresolved event is exactly an epoch with
\(2^eM(x)\le |d|\), where \(d\) evolves by (3) and the steering gaps are the
explicit mod-9 table.

