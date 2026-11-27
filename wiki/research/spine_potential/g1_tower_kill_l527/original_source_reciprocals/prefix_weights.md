---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights
desc: Positive powers of complete prefix forms, their uniform unweighted H1 loss, and an exact ternary-content weighted repair.
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-28T05:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/prefix_weights

These are author deductions. The target remains the absence of one positive
integer H1 orbit. Finite positive gains below do not supply a cofinal estimate.

## One original source

Keep every letter of each complete gap. At one fixed positive odd bank \(M\),

\[
2^{N_i}m_i=3^{S_i}M+B_i,\qquad
B_{i+1}=3^{D_i}B_i+2^{N_i}A_i,
\]

where \(N_{i+1}-N_i=K_i=G_i+d_{i+1}>0\), \(S_{i+1}-S_i=D_i\),
and \(A_i>0\) is the odd complete-gap toll. Put

\[
g_i=\gcd(3^{S_i},B_i),\quad
U_i(X)=\frac{3^{S_i}X+B_i}{g_i}=a_iX+b_i,\quad H_i=U_i(1).
\]

The \(g_i\) are powers of three; \(U_i\) is primitive, \(a_i\) is odd,
and its coefficients are nonnegative. The integer identity implies
\[
U_i(M)=2^{N_i}n_i,\qquad n_i=m_i/g_i\in\mathbb Z_{>0}\text{ odd}.
\]
This uses integrality of the same original source, not a formal real envelope.

For adjacent prefixes the nonzero determinant is
\[
\Delta_i=a_i b_{i+1}-a_{i+1}b_i
=\frac{2^{N_i}3^{S_i}A_i}{g_i g_{i+1}}>0.
\]

## Content bound for two powers

Let \(U=aX+b,V=cX+d\) be primitive integer linear forms with
\(\Delta=ad-bc\ne0\), let \(e\ge1\), and let \(A,B\) be coprime positive
integers. Then
\[
t=\operatorname{cont}(AU^e+BV^e)\quad\Longrightarrow\quad t\mid e\Delta.
\]

Homogenize in \(X,Y\). The integer directional derivative
\(b\partial_X-a\partial_Y\) annihilates \(U\) and sends \(V\) to
\(-\Delta\). Thus \(t\) divides every coefficient of
\(eB\Delta V^{e-1}\). A power of a primitive polynomial is primitive by
Gauss's lemma, so \(t\mid eB\Delta\). Interchanging the forms gives
\(t\mid eA\Delta\). Coprimality proves the assertion. For arbitrary positive
weights the conclusion is \(t\mid \gcd(A,B)e\Delta\).

For the unweighted prefix pair and even \(e\), \(3\nmid t\). If both leading
coefficients are divisible by three, both constants are units and their
even powers sum to two modulo three. If exactly one leading coefficient is a
unit, the leading coefficient of the sum is a unit; if both are units, it is
two modulo three. This includes \(U_0=X\).

Writing \(\operatorname{out}_p(t)=t/p^{v_p(t)}\), and removing both two and
three in \(\operatorname{out}_6\), we therefore have, for this unweighted pair,
\[
\operatorname{out}_2(t)
\le \operatorname{out}_2(e)\operatorname{out}_6(A_i)\le eA_i.
\]
No resultant raised to degree \(e\) is needed.

## A uniform H1 failure for the unweighted family

Let \(e\ge2\) be any even integer, possibly chosen adaptively at each reset,
and let
\[
G=(U_i^e+U_{i+1}^e)/t.
\]
Distinct roots make \(G\) strictly positive on the entire real line. Its
degree is \(e\), its norm is \((H_i^e+H_{i+1}^e)/t\), and its raw source
valuation is exactly \(eN_i\), since \(N_{i+1}>N_i\). Hence
\[
\eta(G):=\frac{v_2(G(M))-\log_2\|G\|_1}{e}
=N_i+\frac{\log_2\operatorname{out}_2(t)
                 -\log_2(H_i^e+H_{i+1}^e)}e.
\]

Because \(M\ge1\) and the coefficients are nonnegative,
\[
M H_{i+1}\ge U_{i+1}(M)\ge2^{N_{i+1}}.
\]
Consequently
\[
\eta(G)\le\log_2 M-K_i+\frac{\log_2(eA_i)}e.                 \tag{1}
\]

If the complete gap has \(G_i\) letters and \(o_i\) odd letters, then
\[
A_i<2^{G_i-o_i}3^{o_i}\le3^{G_i}.
\]
To prove the first bound, start with toll zero and bound one at the empty
word. Appending an odd letter multiplies the toll and bound by three.
Appending an even letter replaces the toll by \(A+2^G\), while
\(2^G\le2^{G-o}3^o\), so doubling the bound suffices. Every shallow letter
is retained.

Substitution in (1), using \(K_i=G_i+d_{i+1}\), gives
\[
\boxed{\eta(G)\le\log_2M-d_{i+1}
 -(1-\log_2(3)/e)G_i+\log_2(e)/e
 \le\log_2M-d_{i+1}+\tfrac12.}                            \tag{2}
\]
For even \(e\ge2\), \(1-\log_2(3)/e>0\) and
\(\log_2(e)/e\le1/2\). Thus \(\eta(G)\to-\infty\) along H1 uniformly
over all even degrees. This family cannot be the guarded source supplier.
The conclusion does not cover positive unequal weights, three or more
powers, cross terms, or signed coefficient polynomials.

## What the family does repair

For poles \(Q_j=B_j/3^{S_j}\), \(0\le j\le k\), choose the last adjacent
pair \(s=k-1,t=k\), with \(k\ge2\). The source valuation is
\(eN_s-1\), because \(v_2(\operatorname{cont}(U_s^e+U_t^e))=1\).
It enters the high-source branch exactly when \(eN_s-1\ge N_k\), a
condition not forced by arbitrary gap lengths.

At the poles,
\[
v_2(G(-Q_j))=
\begin{cases}
eN_j,&j<s,\\
eN_s-1,&j\ge s.
\end{cases}
\]
The pole-product order is
\(w_j=\sum_{h<j}N_h+(k-j)N_j\). The full minimal residue multiplier
therefore has binary order
\[
v_2(C_{\min})=\max(0,\max_j(w_j-v_2(G(-Q_j)))).
\]
For the largest even \(e\le k\), this maximum is zero: \(e\ge k-1\);
the early terms are nonpositive, and the last two terms are bounded by
\(\sum_{h<s}N_h+(1-e)N_s+1\le0\).
So positive prefix powers remove the binary pole price and the actual root
at once. Inequality (2) shows why that real repair still fails at full cost.

The odd price is also genuine. If \(p\ne2,3\) and \(-1\) is not an
\(e\)-th power modulo \(p\), equal lowest valuations of the two terms
cannot cancel. Thus
\[
v_p(U_s(-Q_j)^e+U_t(-Q_j)^e)
=e\min(v_p(U_s(-Q_j)),v_p(U_t(-Q_j))).
\]
Such a prime does not divide the polynomial content. If also \(p\nmid
\Delta_s\), the minimum is zero and the entire \(p\)-part of the pole
LCM survives. This gives no universal H1 rate for their product.

## Ternary content with positive unequal weights

Take two primitive prefix forms \(U=aX+b,V=cX+d\) with \(b,d\) units
modulo three and choose
\[
0\le L\le\min(v_3(a),v_3(c)),\quad q=3^L.
\]
For even \(e\), all nonconstant coefficients of \(AU^e+BV^e\) are
divisible by \(q\). The entire polynomial is divisible by \(q\) precisely
when
\[
A b^e+B d^e\equiv0\pmod q,\quad\text{or}\quad
A\equiv xB\pmod q,\qquad x=-d^e(b^e)^{-1}\pmod q.
\]

With \(u=U(1)^e,v=V(1)^e\), define the exact positive-weight price
\[
\mathcal H(q,x;u,v)
=\min_{\substack{A,B\ge1\\A\equiv xB\pmod q}}(uA+vB).
\]
It is the raw coefficient norm with the displayed guaranteed ternary
content. It is not the optimizer of the final primitive gain: extra
content and binary source valuation can vary among competitors.

For an integer height \(H\), the exact number of feasible pairs is
\[
\sum_{B=1}^{\lfloor(H-u)/v\rfloor}
\left(
\left\lfloor\frac{H-(v+ux)B}{uq}\right\rfloor
-\left\lfloor\frac{-xB}{q}\right\rfloor
\right).                                                   \tag{3}
\]
Indeed \(A=xB+qz\); positivity gives
\(z\ge\lfloor-xB/q\rfloor+1\), and the norm inequality gives the upper
floor in (3). Signed Euclidean floor sums evaluate (3) exactly. Binary
search between zero and \(u(x\bmod q\text{ or }q)+v\) finds the minimum,
and interval counts recover a minimizing pair. No search through all \(q\)
residues is required.

A universal positive square-root estimate is false. With \(x=q-1\) and
\(u=v=1\), \(A+B\) is a positive multiple of \(q\), and for \(q\ge2\)
the exact minimum is \(q\). A short signed lattice vector therefore gives
no uniform positive-cone estimate. This example does not assert that an
actual Collatz prefix takes these residues.

## One exact weighted repair at a finite original source

Use depths \((24,25,26,27)\) and the literal gap
\(\mathrm{EEOEEOOEEOEEOEEEEEE}\) three times. The complete data are
\[
\begin{aligned}
M&=162657483236542321863490658886224282742037,\\
N&=(0,44,89,135),\qquad S=(0,29,59,90),\\
B&=(0,531441,118768198075142842665,\\
&\hspace{35mm}73688902321806947242163157824562147),\\
A_i&=531441,\qquad D=(29,30,31).
\end{aligned}
\]
These data satisfy all complete integer rows and the literal ordinary
parity itinerary. They concern a finite prefix, not an infinite H1 orbit.

For \(U=U_2,V=U_3,e=2,L=47\), the positive-weight minimum in (3) is attained by
\[
A=6287460002233878942647,\qquad B=1.
\]
The full content, including two, is
\[
t=425421029743320052604592=16\cdot3^{47}.
\]
The primitive numerator \(G=(AU_2^2+U_3^2)/t\), in increasing coefficient
order, is
\[
\begin{aligned}
G_0&=45193410238024521020132847810830717,\\
G_1&=10705721639913184069793557423783220938761838,\\
G_2&=634010994234017863597362534089458318020264504006117.
\end{aligned}
\]
It is strictly positive everywhere. Direct integer evaluation gives
\[
v_2(G(M))=174,\qquad
\|G\|_1=634011004939739548703956841907536761936333253598672,
\]
with \(2^{168}<\|G\|_1<2^{169}\). Hence
\[
2.5<\eta(G)<3,\qquad \eta(G)\simeq2.61954.
\]
This is positive gain at one fixed finite source; it is far below
\(\log_2 M\), and does not contradict the integer consumer.

The full four-pole residue lift is also retained. For any polynomial \(G\)
of degree at most \(k\), compute
\[
r_j=\frac{G(-Q_j)}{\prod_{h\ne j}(Q_h-Q_j)},\quad
D=\operatorname{lcm}_j\operatorname{den}(r_j),\quad
c_j=\frac{D r_j}{\gcd_h(D r_h)},\quad
\kappa=\frac D{\gcd_h(D r_h)}.
\]
Then \(c\) is primitive integral and
\[
\sum_j\frac{c_j}{M+Q_j}
=\frac{\kappa G(M)}{\prod_j(M+Q_j)}.
\]
For the displayed finite prefix its maximum residue has 192 bits and the
nonzero reciprocal image has base-two logarithm about \(-109.473\).
Thus smallness is computed after the entire residue lift, whose coefficient
cost is not free. The explicit prefix, polynomial and lift formula suffice
to reproduce this value without a private cached result.

## Failure point, controls, and next link

Unweighted positive powers close a tested dead end. Unequal weights
actually restore ternary content and give a finite improvement, so the
unweighted theorem cannot be extended to them without a new argument.
The missing estimate is simultaneous: on cofinal original H1 prefixes,
control the positive-cone price, full primitive content, actual source
valuation, and (if the reciprocal consumer is used) the full residue lift.
Optimizing the raw norm for one guaranteed \(q\), or prescribing a high
binary residue alone, proves none of that cofinal statement.

At source seven the old guard is still
\(\Delta(u)=9(u-7)/4096=9(M-1)/512\), and its actual bank \(M=1\)
remains a root. A different positive polynomial does not alter that fact.
Negation for \(3x-1\) loses the positive-bank/toll premise used in (1).
For multiplier five the quadratic gap coefficient
\(1-\log_2(5)/2\) is negative, so the ternary argument giving (2) does
not transfer. Bounded signed and quinary control cycles have no H1
hypothesis. Finite realizers and compatible two-adic limits are never
substituted for the fixed ordinary \(M\).

The credible repair is source-conditioned positive-weight approximation,
with the exact cone price (3) and full content computed together; signed
cross terms or several prefix pairs are distinct possible enlargements.
The generic cone counterexample says exactly why a dimension-only
short-vector argument is insufficient. No cofinal estimate or weaker-K
claim is supplied.
