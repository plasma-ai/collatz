---
name: theory/spine_potential/L1571_geometric_defect_source_exclusion/_proof
desc: Exact binary complement identities, irrational phase recurrence, a paid positive-source divisibility contradiction, and the finite-kernel obstruction.
tags: []
sources: []
created: 2026-10-29T17:32:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L1571_geometric_defect_source_exclusion/_proof

## Definitions and the binary identity

Put \(\lambda=11/10\), fix \(\kappa>0\), and let
\(D=\{\lfloor\kappa\lambda^k\rfloor:k\geq0\}\), as a set:
repeated floors do not cause repeated flips. Let
\(r_u=(-1)^{\operatorname{popcount}(u\mathbin{\&}(u\!\gg\!1))}\)
and \(s_u=r_u(1-2\mathbf1_D(u))\).

For \(t=2^n\), an even integer \(b\), and \(0\leq u<t\),
the binary concatenation of \(b\) and the \(n\)-digit block of \(u\)
creates no adjacent pair of ones across the boundary. Therefore
\(r_{bt+u}=r_b r_u\). Since \(r_4=1\) and \(r_6=-1\),

\[
r_{4t+u}=-r_{6t+u}\qquad(0\leq u<t).
\]

For \(n\geq5\), all of

\[
i=69t/16,\qquad j=101t/16,\qquad m=13t/32
\]

are integers. The local offsets in these two windows run from
\(5t/16\) to below \(23t/32<t\), so
\(r_{i+u}=-r_{j+u}\) for \(0\leq u<m\).

## Infinitely many clean windows

Suppose one geometric term \(z=\kappa\lambda^k\) satisfies

\[
43/10<z/t<431/100. \tag{1}
\]

The following are strict rational inequalities:

\[
431/100<69/16,\qquad (43/10)\lambda>151/32,
\]

\[
(431/100)\lambda^4<101/16,\qquad
(43/10)\lambda^5>215/32.
\]

Thus \(z<i<i+m<\lambda z\) and
\(\lambda^4z<j<j+m<\lambda^5z\). There is no geometric
term in either real interval between these adjacent terms.
Because the window endpoints are integers, their floors cannot enter
\([i,i+m)\) or \([j,j+m)\). Consequently the two sign windows
remain complementary after every flip on \(D\).

Here (1) occurs for infinitely many \(n\), with a suitable nonnegative
\(k\) for each. Indeed
\(\alpha=\log 2/\log\lambda\) is irrational. If
\(\alpha=u/v\) for positive integers \(u,v\), then
\(2^v10^u=11^u\), impossible by the exponent of the prime 11.
Condition (1), on taking logarithms to base \(\lambda\), asks that
\(n\alpha-\log_\lambda\kappa\) modulo one enter a fixed nonempty
open interval. Its width is
\(\log_\lambda((431/100)/(43/10))\), which lies strictly between
zero and one.

For completeness, an irrational rotation has a dense forward orbit.
Partition the unit circle into arbitrarily short equal intervals and
apply the pigeonhole principle to sufficiently many multiples of
\(\alpha\). This gives a positive integer \(h\) with
\(0<\|h\alpha\|<\varepsilon\). Write this distance as \(\delta\).
The forward multiples \(0,h\alpha,\ldots,
\lfloor1/\delta\rfloor h\alpha\), modulo one, form a circular
\(\delta\)-net: the step is either \(\delta\) or \(-\delta\).
As \(\varepsilon\) is arbitrary, the orbit is dense. Every tail
is a translate of the same forward orbit, hence is also dense, so
each nonempty open interval is visited infinitely often.
The integer \(k\) selected by (1) tends to infinity with \(n\),
and therefore is nonnegative for all sufficiently large selected \(n\).
This proves cofinal acquisition for every fixed real \(\kappa>0\).

## Ordinary integer source and the complete entry clock

Let \(p>q>1\) be coprime and put \(c=p-q\) and \(\rho=p/q\).
Consider an actual positive integer chain

\[
q y_{h+1}=p y_h+c e_h,\qquad e_h\in\{0,1\}.
\]

If \(e_{i+u}+e_{j+u}=1\) for \(0\leq u<m\), define
\(z_u=y_{i+u}+y_{j+u}+1\). Then
\(qz_{u+1}=p z_u\). All \(z_u\) are ordinary integers, so
\(q^m\mid z_0\), using \(\gcd(p,q)=1\). Positivity gives
\(z_0>0\); it is the required nonzero value, at the same original
source throughout.

Also \(y_{h+1}+1\leq\rho(y_h+1)\). It follows that

\[
q^m\leq y_i+y_j+1<2\rho^j(y_0+1). \tag{2}
\]

For the windows above,

\[
\frac{q^m}{\rho^j}
=\left(\frac{q^{215}}{p^{202}}\right)^{t/32}.
\]

If \(q^{215}>p^{202}\), this tends to infinity along the selected
scales, contradicting (2) for one fixed finite integer \(y_0\).
Both sign codings preserve complementary digits, so both are excluded.
The exact integer comparisons hold at \((p,q)=(9,8)\) and
\((2187,2048)\).

For a fixed suffix beginning at index \(a\), use windows at
\(i-a,j-a\) once \(i>a\). The right side of (2) becomes
\(2\rho^{j-a}(y_0+1)\), which is no larger than the bound already
used. A finite alteration affects no sufficiently late selected window.
Thus both operations preserve the contradiction.

The remaining integer sources cause no exception. If \(y_0\leq-2\),
then \(Y_h=-1-y_h\) is a positive integer chain with digits
\(1-e_h\); this is the opposite coding with the corresponding finite
alteration. If \(y_0=0\), integrality forces \(e_0=0\) and
\(y_1=0\), and induction forces the constant zero word.
If \(y_0=-1\), it forces \(e_0=1\), \(y_1=-1\), and the
constant one word. The cofinal complementary windows supply both
digits arbitrarily late, so neither constant word is possible.

The use of ordinary integrality is precisely \(q^m\mid z_0\)
and the nonzero lower bound for \(z_0\). A 2-adic source lacks the
real upper bound; independently chosen finite cylinder sources do not
keep \(y_0\) fixed.

## Native charts and controls

For the shortcut map \(T(x)=x/2\) on even integers and
\(T(x)=(3x+1)/2\) on odd integers, the two native charts are

| Ratio | Source chart | Words for digits 0 and 1 |
| --- | --- | --- |
| \(9/8\) | \(x=2y-5\) | \(110,101\) |
| \(2187/2048\) | \(y\equiv0\pmod{139}\), \(x=128y/139-17\) | \(11110111000,11110110100\) |

Direct affine composition and substitution give
\(q y'=p y+(p-q)e\) for each pair. These identities apply to
actual guarded paths. Their affine constants are respectively
\((5,7)\) and \((2363,2491)\). The first pair starts at odd
\(x\), so its chart is integral. The second pair shares its first
seven parity digits, which force \(x\equiv111\pmod{128}\);
thus \(y=139(x+17)/128\) is integral and in the stated coset.
Conversely, an integral endpoint of a proposed
length \(\ell\) affine parity word forces every intermediate guard:
the final divisibility modulo \(2^\ell\) reduces modulo two to the
first prescribed parity. After that step, divide out its factor two
and repeat. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) This is also checked for every finite evidence trajectory.
The exclusion of all integer \(y\) in particular excludes the
positive native paths in these charts.

The numerical condition fails at \(243/128\) and \(3/2\).
The signed control has, for example, the positive shortcut cycle
\(5\mapsto7\mapsto10\mapsto5\) under \(3x-1\);
the quinary control has \(1\mapsto3\mapsto8\mapsto4\mapsto2
\mapsto1\) under \(5x+1\). They retain their own word and map
constants. No step acquires the stipulated geometric ordering from
these cycles or from arbitrary \(3x+1\) paths. The argument is a
restricted source exclusion, not a general drift assertion.

## Why a fixed finite polynomial recurrence cannot encode these signs

Let \(d_j=\mathbf1_D(j)\). Repeated floors occur only finitely
often, since \(\kappa\lambda^{k+1}-\kappa\lambda^k\) eventually
exceeds one. Therefore

\[
\#\{j\in D:j<2^n\}
=\frac{\log2}{\log\lambda}n+O(1). \tag{3}
\]

A regular language with \(O(n)\) words of length at most \(n\)
has a rational linear counting slope. To prove this, trim a deterministic
automaton to vertices on accepting paths. A cyclic strongly connected
component that is not a simple directed cycle has a vertex with two
distinct outgoing edges inside that component. Returning from each gives
two distinct loops starting with different letters. Taking powers makes
their lengths equal, and their arbitrary concatenations give exponentially
many accepted words of bounded length. This is impossible here.
An accepting path passing through two cyclic components permits two
independent nonnegative loop counts and gives quadratically many words,
also impossible. Every accepting path therefore traverses at most one
simple cycle. The finitely many entry paths, exit choices and final paths
decompose accepted paths into finitely many disjoint families
\(uv^kw\), and finitely many paths with no cycle. Each infinite family
contributes \(n/|v|+O(1)\). Determinism makes distinct accepting paths
distinct words. The sum of the slopes is rational.

If \(d\) were 2-automatic, the canonical binary representations of
its support would form such a regular language. Their count through
length \(n\) is (3), up to the convention at zero. Its slope is
irrational by the prime-11 argument above, a contradiction.
The identities \(r_{2j}=r_j\) and
\(r_{2j+1}=(-1)^j r_j\) give a finite binary kernel for \(r\)
(the four signed states \(r,-r,((-1)^j r_j),-((-1)^j r_j)\)
suffice). If \(s\) had a finite kernel as well, their product
and \(d=(1-rs)/2\) would have one, using pairs of states.
An automatic sequence has a finite kernel: appending a fixed binary
suffix to the digits of an index changes only the output function
on the finite state set, and only finitely many such functions exist.
Conversely a finite kernel gives the selector automaton described
below. Thus \(s\) is not 2-automatic either.

Finally suppose a vector of formal power series over \(\mathbb Q\)
satisfies \(F(X)=A(X)F(X^2)\), where the finite polynomial matrix
\(A\) has degree at most \(M\). Let \(V\) be the rational span
of all \(X^jF_i\), \(0\leq j\leq M\). Each binary coefficient
selector \(\Lambda_e(\sum a_jX^j)=\sum a_{2j+e}X^j\)
maps \(V\) into itself: applying it to a term
\(X^{j+k}F_i(X^2)\) yields zero or
\(X^{(j+k-e)/2}F_i(X)\), whose exponent is again between zero
and \(M\).

Finitely many coefficient evaluations distinguish all vectors in the
finite-dimensional space \(V\). For a component with coefficients in
a finite alphabet, every repeated selector image has that alphabet
at these positions, so only finitely many such images can exist.
They form a finite automaton reading binary digits from the least
significant end, with constant coefficient as output. Reversing the
regular input languages gives the usual binary convention.
Every finite-alphabet component is therefore 2-automatic. This rules
out both \(d\) and \(s\) in any such fixed finite polynomial system.
No conclusion about arbitrary rational matrices or varying systems
is asserted.

## The hard-ratio limitation of clean windows

For consecutive sufficiently large defects
\(d_k=\lfloor\kappa\lambda^k\rfloor\), one has
\(d_{k+1}<\lambda(d_k+1)\). A late integer interval
\([j,j+m)\) with no defect lies after some \(d_k\) and ends
at or before \(d_{k+1}\). Hence

\[
m< (\lambda-1)j=(1/10)j.
\]

Allowing endpoint conventions only weakens this to \(m\leq j/10+O(1)\).
Since \(128^{11}<243^{10}\), such a clean window cannot make
\(128^m/(243/128)^j\) tend to infinity. In particular, changing
the clean-window search does not by itself pay the hard native ratio.
This is a limitation of that construction; it does not prove the
existence of an integer source for the geometric ordering.
