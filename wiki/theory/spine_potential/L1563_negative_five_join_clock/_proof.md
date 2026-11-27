---
name: theory/spine_potential/L1563_negative_five_join_clock/_proof
desc: Negative integer shadow clocks, two finite stem certificates, and exact inverse preludes classify the bounded odd-excess donors.
tags: []
sources: []
created: 2026-10-28T01:58:00Z
updated: 2026-10-28T02:33:10Z
---

# theory/spine_potential/L1563_negative_five_join_clock/_proof

***

## Literal negative shadows

Use the same shortcut map on all integers. Put
\[
 A=2^{3r-2}s,\qquad Q=A-1,\qquad n=4Q-1.
\]
Since \(s\) is odd and \(r\geq1\), \(A\geq2\), \(Q\) is odd, and
\(v_2(n+1)=2\). The word \(U=110\) has affine map
\(F_U(a)=(9a+5)/8\). Thus \(U^r\) is literal at \(n\), and ends at
\(y=9^rs-5\). This also follows by applying \(U\) successively to
\(8^rs-5\), reducing the power of 8 each time.

Suppose a positive donor \(m\) has a literal word of length \(u\) with
\(v\leq2r\) odd steps and endpoint \(y\). Its affine equation gives
\[
 m=2^u3^{2r-v}s-z,\qquad
 z=\frac{5\,2^u+C}{3^v}>0,                         \tag{1}
\]
where \(C\geq0\) is its affine carry. The first term is integral, so
\(z\) is an integer. Also \(m\equiv-z\pmod{2^u}\), which forces the
same first \(u\) parity letters. Therefore this is an actual negative
orbit from \(-z\) to \(-5\), not merely a formal affine equality.
Negation gives a literal orbit under
\[
 T_-(a)=\begin{cases}a/2&a\text{ even},\\(3a-1)/2&a\text{ odd},\end{cases}
\]
from \(z\) to 5. Every positive ancestor of 5 is at least 5: the
integers 1 through 4 enter the fixed point 1. Before first arrival at
5, every odd state is at least 7. Hence each odd step has doubled
multiplier at least \(20/7>\sqrt8\). Complete terminal cycles
\(5,7,10,5\) have two odd steps in three steps and multiplier one.
Removing and restoring these cycles proves
\[
 z\leq5\,2^{u-3v/2}.                              \tag{2}
\]

Write \(z-1=2^d b\), \(b\) positive odd. A nonempty word ending at
\(-5\) has \(u>d\). Indeed, if \(u\leq d\), all its letters are
odd and
\(-4=3^u(1-z)/2^u\), which would make \(3^u\) divide 4.
Consequently (1) has shifted depth exactly \(d\).

## No extra odd steps

If \(v=0\), the donor is \(m=2^uy\), which is even, and
\[
 m+1\geq9^rs-4>8^rs-4=4Q.
\]
Thus \(J(m)>J(n)=4Q^9\). Assume \(v>0\), and set
\[
 B=2^{u-d-3r+2}3^{2r-v}.
\]
The donor's odd cofactor is \(q_m=BA-b\). Equation (2), together with
\(z>2^db\), gives
\[
 B>\frac45b\left(\frac3{\sqrt8}\right)^{2r-v}
 \geq\frac45b.                                    \tag{3}
\]
If \(b\geq3\), then
\[
 \frac{q_m}{Q}>
 b\frac{4A/5-1}{A-1}\geq\frac95,
 \qquad
 \frac{J(m)}{J(n)}>\frac14\left(\frac95\right)^9>1.
\]
If \(b=1\), then \(d\geq2\), since \(z\geq5\). The half-integer
\(L=u-3v/2-d+2\) satisfies \(2^L>4/5>2^{-1/2}\), so \(L\geq0\).
Therefore
\[
 B=2^L(3/\sqrt8)^{2r-v}\geq1,
 \qquad q_m\geq Q,
 \qquad J(m)\geq J(n).
\]
Equality requires \(d=2\), \(L=0\) and \(v=2r\), hence
\(z=5\), \(u=3r\), and \(m=n\).

## Price of an extra prelude

An odd step multiplies \(J\) exactly by \(3^9/2\). An even step
strictly decreases \(J\): if \(a=2h\), then
\(J(h)\leq(h+1)^9<(a+1)^9=J(a)\).
Thus leading even steps can be removed from a paid donor. Cut its
remaining word immediately after \(j\) odd steps, for \(j=1\) or 2,
and call that endpoint \(x\). The suffix has \(2r\) odd steps.
Apply (1) to this suffix and write
\[
 x=2^us-z,\quad k=u-3r,\quad
 B_0=2^{k-d+2},\quad E=9k-8(d-2).
\]
In particular \(k\) is integral and
\[
 z\leq5\,2^k,\qquad
 b<\tfrac54B_0,\qquad
 \frac{q_x}{Q}=\frac{B_0A-b}{Q}>
 B_0\left(1-\frac1{4Q}\right)\geq\tfrac34B_0.
\]
It follows that
\[
 \frac{J(x)}{J(n)}>3^9\,2^{E-18}.                  \tag{4}
\]
All ratios here use the unchanged original source \(n\).

For one extra odd step, payment and (4) imply
\(2^{E-17}<1\), so \(E\leq16\), equivalently \(9k\leq8d\).
Since \(z\geq5\), \(k\geq0\). Depths zero and one would force
\(k=0\), incompatible with their possible \(z\). Thus \(d\geq2\),
and \(k<d\), so
\(b<5\,2^{k-d}\leq5/2\). Oddness forces \(b=1\).
The clock bound then gives \(k\geq d-2\), and hence \(d\leq18\).
Only the 17 sources \(z=2^d+1\), \(2\leq d\leq18\), remain.

For two extra odd steps, payment and (4) imply
\[
 2^E<3^9\,2^{16},\qquad E\leq30,\qquad 9k\leq8d+14. \tag{5}
\]
The middle implication uses \(3^9<2^{15}\). For \(d\geq2\),
\(k\geq d-2\) still follows from \(z\geq2^d+1\); hence \(d\leq32\).
The complete candidate list is
\[
 0\leq d\leq32,\quad b\geq1\text{ odd},\quad
 5\leq z=1+2^db\leq5\,2^{\lfloor(8d+14)/9\rfloor}. \tag{6}
\]
It has 63 distinct members and maximum \(2^{32}+1\).

## Complete finite stem classification

The retained certificate gives the entire native minus trajectory of
every source in (6) up to its first arrival at 1, 5 or 17. It also
verifies the disjoint terminal cycles through those three values.
Every listed source reaches one of them; no unclassified or truncated
trajectory is accepted. The one-extra list is a subset of these inputs.
For a first-hit trajectory with length \(u_0\) and odd count \(v_0\),
terminal padding adds \((3,2)\), so it preserves
\(k=u_0-3v_0/2\) and \(E\). A suffix with \(2r\) odd steps requires
\(v_0\) even and \(v_0\leq2r\).

The one-extra list has exactly two stems reaching 5: 5 and 9. For the
two-extra list, all stems reaching 5 with even \(v_0\) and \(E\leq30\)
are precisely:

| \(z\) | \(d\) | \(b\) | \(u_0\) | \(v_0\) | \(k\) | \(E\) | Suffix input \(x\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5 | 2 | 1 | 0 | 0 | 0 | 0 | \(n\) |
| 9 | 3 | 1 | 7 | 4 | 1 | 1 | \(2n+1\), requiring \(r\geq2\) |
| 10 | 0 | 9 | 1 | 0 | 1 | 25 | \(2n\) |
| 19 | 1 | 9 | 5 | 2 | 2 | 26 | \(4n+1\) |

The nonempty first-hit paths to 5 in this table are tails of
\(9,13,19,28,14,7,10,5\). The empty stem at 5 receives at least one
terminal cycle because \(r\geq1\). The
[[theory/spine_potential/L1563_negative_five_join_clock/evidence/_index|certificate checker]]
reconstructs (6), checks every supplied transition, rejects missing
inputs, and computes this table with exact integer arithmetic.

## One and two extra odd steps

Assume now \(3\nmid Q\). In the one-extra case the only possible
suffix inputs are \(x=n\) and \(x=2n+1\). An odd predecessor
\((2x-1)/3\) requires \(3\mid x+1\). In either case this would give
\(3\mid Q\), a contradiction.

For two extra odd steps, remove leading even steps and call the odd
donor \(m\). Its prelude is \(1\,0^e\,1\), \(e\geq0\). Put
\(t=e+1\geq1\). Exact inversion gives
\[
 m=\frac{2^t(2x-1)-3}{9}.                         \tag{7}
\]
Again integrality requires \(3\mid x+1\), excluding \(x=n,2n+1\).
For \(x=2n\) or \(4n+1\) and \(t\geq2\), equation (7) has
\(v_2(m+1)=1\) and
\[
 q_m\geq\frac{8n+1}{9}>2Q,
 \qquad J(m)/J(n)>2^8>1.
\]
Thus \(t=1\). The two possibilities are
\[
 m_0=\frac{8n-5}{9},\qquad m_1=\frac{16n-1}{9}=2m_0+1. \tag{8}
\]
Each is integral exactly when \(9\mid2n+1\), equivalently
\(9\mid s\). Their depths are respectively 2 and 3, and their
common odd cofactor is \((2n+1)/9=(8Q-1)/9\). Consequently
\[
 \frac{J(m_0)}{J(n)}=a^9,
 \qquad \frac{J(m_1)}{J(n)}=2a^9,
 \qquad a=\frac{8Q-1}{9Q}<\frac89.
\]
Both ratios are less than one, since \(2\cdot8^9<9^9\).
Their literal words to \(y\) are respectively
\[
 (110)^{r+1},\qquad 1110010(110)^{r-1}.
\]
For the latter, \(T^5(m_1)=T(n)\); its remaining word is the
original suffix \(10(110)^{r-1}\). Both words have \(2r+2\) odd
steps. Positivity follows already from \(n\geq3\).

Finally no leading-even version of (8) pays. The first doubling of
\(m_0\) is even and has
\(2m_0+1=m_1>n+1\), so \(J(2m_0)>J(n)\).
Larger powers of two and the larger base \(m_1\) increase this
even-input height. This completes the classification for all positive
donors, not only odd donors.

## Three-extra-odd repairs

Suppose \(r\geq2\) and \(Q\equiv22\pmod{27}\). Then
\(27\mid16Q-1=4n+3\), and
\[
 m=\frac{32n-3}{27}>0,\qquad
 m+1=8\frac{4n+3}{27}.
\]
The shifted depth of \(m\) is 3, and its first three letters are
\(111\), ending at \(x=4n+2\). The native minus path
\[
 18,9,13,19,28,14,7,10,5
\]
has word \(V=01110010\) and affine plus-map identity
\(F_V(a)=-5+(81/256)(a+18)\). Consequently
\[
 F_V(4n+2)=81\,8^{r-2}s-5,
 \qquad F_{U^{r-2}}(F_V(4n+2))=y.
\]
Every endpoint is integral, so the entire word
\(11101110010(110)^{r-2}\) is literal. It has \(2r+3\) odd steps.
Its original-source price is
\[
 \frac{J(m)}{J(n)}
 =2\left(\frac{16Q-1}{27Q}\right)^9
 <2\left(\frac{16}{27}\right)^9<1.                 \tag{9}
\]
This cell has \(9\nmid s\), so the bounded classification above
rules out every paid donor with fewer odd steps at the same endpoint.

In fact the original prefix \(U^r\) never lowers \(J\), for any
positive odd \(s\). At the boundary after \(j<r\) copies of \(U\),
the state is \(9^j8^{r-j}s-5\), whose shifted depth is 2 and whose
odd cofactor is at least \(Q\). Its next two odd steps increase
\(J\). The terminal state \(y\) is even with \(y+1>4Q\), and so
also has greater height. Thus (9) supplies a genuine different-prefix
donor, rather than a height saving already present on that prefix.

For \(r=2\), one whole source progression is
\(n=3003+3456h\), \(h\geq0\), with donor \(3559+4096h\).
This progression has shifted depth 2 and residue 195 modulo 216.
It is disjoint from the five concrete families in
[[theory/spine_potential/L1559_guarded_proper_height_cylinders/_index|L1559]]:
four require shifted depth at least 3, and the remaining family has
residue 3 modulo 216. It is also outside the \(9\mid s\) family
in (8). This is a comparison with those specified cells, not with
every possible common-future construction.

A second cell covers original sources coprime to 3. Suppose \(r\geq3\)
and \(Q\equiv5\pmod{27}\). Then
\[
 m=\frac{256n+293}{27},\qquad
 m+1=64\frac{4n+5}{27}=64\frac{16Q+1}{27}.
\]
The guard makes this a positive integer of shifted depth 6. After
three odd steps it reaches \(x=32n+39\). The native minus path
\[
 121,181,271,406,203,304,152,76,38,19,28,14,7,10,5
\]
has word \(V_1=11101000010010\) and affine plus-map identity
\(F_{V_1}(a)=-5+(729/16384)(a+121)\). Thus
\[
 F_{V_1}(32n+39)=729\,8^{r-3}s-5,
 \qquad F_{U^{r-3}}(F_{V_1}(32n+39))=y.
\]
The full literal word \(11111101000010010(110)^{r-3}\) has
\(2r+3\) odd steps, and
\[
 \frac{J(m)}{J(n)}
 =16\left(\frac{16Q+1}{27Q}\right)^9
 \leq16\left(\frac{17}{27}\right)^9<1.             \tag{10}
\]
Here \(n\equiv1\pmod3\), and \(v_3(s)=1\), so \(9\nmid s\).
The bounded classification again makes three extra odds necessary at
this endpoint. At \(r=3\), the progression is
\(n=1531+27648h\), with donor \(14527+262144h\).
It has shifted depth 2 and residue 19 modulo 216, so it too is
disjoint from the five specified L1559 families and the two-extra cell.
The original-prefix price argument above applies unchanged.

## Controls and scope

Oddness of \(s\) is essential for the stated height conclusion:
\(r=1,s=4\) gives \(n=27,y=31\), and the empty donor word at 31
has smaller \(J\). The extra congruence is essential for the one-extra
exclusion: \(r=1,s=5\) gives \(n=35,Q=9\), and donor 23 reaches
40 with three odd steps and smaller \(J\).

The minus map's positive cycle through 5 is used explicitly; it is
not contradicted by this endpoint classification. For shortcut
\(5x+1\), the word \(110\) has affine map \((25x+7)/8\) and fixed
point \(-7/17\), so the integral negative-five reduction does not
apply. There is no claim of convergence for either control map.
Ordinary integrality enters (1), the full literal-word congruence,
and the inverse divisibilities in (7). Arbitrarily long shadows may
use different positive sources; no infinite positive shadow is inferred.
