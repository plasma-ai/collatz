---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/source_clock_selection/paid_selection/source_price_transport/primitive_tail_body/tail_geometry
title: Complete tail prices and the zero-evaluation face
desc: |
  Conditional real convergence, normalized paid duals, exact zero-ray optima and formal first-return capture barriers with rolling repairs.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Complete tail prices and the zero-evaluation face

All arguments here are author-recorded. They feed the
[whole-source sketch](_index.md); they do not supply its upper acquisition
estimate. An ordinary original, a formal word and a signed cycle are
distinguished throughout.

## Real convergence and two projections

Keep \(z=x+1\ge2\), \(a_t=3^{k_t}\),
\(a_tz+E_t=2^tz_t\), \(C_t=E_t/a_t\), \(\rho_t=2^t/a_t\).
On E, C stays fixed and \(\rho\) is multiplied by \(2/3\); on C,
\(C_{t+1}=C_t+\rho_t\), \(\rho_{t+1}=2\rho_t\). Hence at a C time
\[
 z+C_{t+1}=(z+C_t)(1+1/z_t).
\]
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683's author-recorded reciprocal summability assertion for DIV]]
therefore implies \(C_\infty<\infty\), by bounding this product with the
exponential of the reciprocal sum. This implication inherits that
premise's standing; the summability theorem is not reverified here.

Whenever \(C_\infty<\infty\), put \(L=z+C_\infty\) and
\[
 R_t=\sum_{s\ge t,\ C}\frac{2^{s-t}}{3^{k_s-k_t}}.
\]
Directly,
\[
 z_t+R_t=L a_t/2^t,\quad
 R_{t+1}=\begin{cases}3R_t/2&E,\\(R_t-1)/2&C,\end{cases}\quad
 \frac{R_t}{z_t}=\frac{C_\infty-C_t}{z+C_t}\longrightarrow0.
\]
In particular \(R_t\ge1\) at C. If
\(\sigma_t=\sum_{s\ge t,C}1/(z_s+R_s)\), then
\(R_t=(z_t+R_t)\sigma_t=z_t\sigma_t/(1-\sigma_t)\).
None of these identities asserts bounded \(R_t\).

For every infinite word, \(\sum_{s\in C}2^s/3^{k_s}\) converges in
\(\mathbb Z_2\), and its negative is the parity inverse, since
\(z\equiv-C_t\pmod {2^t}\). If its real sum converges and this inverse
is one ordinary integer \(z\ge2\), the word is its actual itinerary.
Such an integer cannot have an all-E tail. Real convergence makes
\(\rho_s\to0\) at C times; between them E decreases \(\rho\), while
the value immediately after C is twice that summand. Thus
\(\rho_t\to0\) everywhere and \(z_t=(z+C_t)/\rho_t\to\infty\).

Consequently, conditional on L683, L528 is equivalent to the absence
of an H2 word with real-convergent series and positive ordinary parity
inverse. This is a whole-target reformulation, not a weaker keystone.
For an eventually periodic real-convergent word, geometric summation
gives the same rational sum in both places, with nonpositive inverse
(negative if any C occurs). The positive cycle, whose real series
diverges, is outside this assertion. A Haar-measure statement about
five-map 2-adic words says nothing about the null set of ordinary integers.

## Normalized paid tail slabs

For an actual bank \(T\le j\le U\), write
\[
 X_j=P_j(z),\quad Y_j=P_{j+1}(z),\quad
 K_j=a_{j+1}+E_{j+1},\quad
 {\cal A}_j=(X_j,a_{j+1},Y_j),\quad \phi(A,B)=C_\infty A-B.
\]
Then \((0,L,-1)\cdot{\cal A}_j=2^{j+1}R_{j+1}\ge0\).
It is not automatically a unit dual: on the real-convergent EEC
word, \(C_\infty=4\) and \(\phi(P_1)=12>K_0=3\).
Its signed ordinary realization is \(z=-4\); a positive matching
finite prefix is not an infinite realization.

Put \(c=C_{T+1}\) and \(D=(C_\infty-c)/(1+c)\). The decreasing
function \((C_\infty-u)/(1+u)\) gives
\[
 0\le\phi(P_{j+1})/K_j\le D,\qquad j\ge T.
\]
Thus \((0,L,-1)/D\) is feasible when \(D>0\). The exact endpoint
norm is
\[
 D^{\rm end}_{T,U}=\max_{T\le j\le U}\phi(P_{j+1})/K_U\le D.
\]
If D vanishes, the functional gives no normalization.

For a literal root row with first output \(g(A,B)\), g its full
positive coefficient content and \((A,B)\) primitive, define
\[
 J_{\rm col}=\sum K_j|c_j|/g,\qquad
 J_{\rm end}=K_U\sum|c_j|/g.
\]
The separate row gcd divides g; cancelling it leaves both prices
unchanged. With every original column and the true endpoint retained,
\[
 |\phi(A,B)|\le D J_{\rm col},\quad
 |\phi(A,B)|\le D^{\rm end}_{T,U}J_{\rm end},\quad
 |A|<J_{\rm col}/(1+c).                           \tag{9}
\]
The strict last inequality follows because all \(X_j>0\), so a
nonzero root row has both coefficient signs. For two independent
primitive outputs, their integer determinant is nonzero, and (9) gives
\[
 J_1J_2>\frac{(1+c)^2}{2(C_\infty-c)}.             \tag{10}
\]
This is a lower price, with no upper acquisition consequence.

For primitive local \((\alpha,\beta)\) and full pullback content G,
\[
 (A,B)=\frac{(\alpha a_t,\alpha E_t+2^t\beta)}G,\quad
 \phi(A,B)=\frac{2^t(\alpha R_t-\beta)}G,\quad
 Az+B=\frac{2^t(\alpha z_t+\beta)}G.               \tag{11}
\]
A small tail error does not control the surviving odd core of the
last expression. [[theory/g2_divergence/L10270_complete_local_signed_price/_index|L10270 supplies its complete content and intrinsic cost translation]].
The same algebra works with 5, so (10) alone cannot exclude three-map
divergence.

## Exact zero-evaluation price

Let T and N be actual E indices, with N after the first C following T.
Put \(a=a_T\), \(b=a_N\), \(c=C_T<d=C_N\),
\(X=2^Tz_T\), \(Y=2^Nz_N\), \(g_0=\gcd(X,Y)\).
The primitive two-column root row is \((Y/g_0,-X/g_0)\). Its output is
\[
 \sigma(1,-z),\qquad \sigma=3ab(d-c)/g_0>0.        \tag{12}
\]
The original valuations of X and Y show that the two row coefficients
are even and odd respectively. The first C deposit has binary order
\(T+v_2(z_T)\), and all subsequent deposits have larger order, so
\(\sigma\) is odd. Its complete output content is \(\sigma\), while
the row gcd is one.

The exact prices of this row are
\[
 J^0_{\rm col}=
 \frac{(1+c)(z+d)+(1+d)(z+c)}{d-c},\quad
 J^0_{\rm end}=
 \frac{(1+d)[(b/a)(z+d)+(z+c)]}{d-c}.              \tag{13}
\]
The first is the minimum over the whole bank, even with free odd
scalars. Indeed
\[
 u=\frac{c+d+2cd}{d-c},\qquad v=-\frac{2+c+d}{d-c}
\]
satisfy \(|u+vC|\le1+C\) for every \(C\in[c,d]\): the endpoint
constraints have opposite equality signs and both sides are affine.
This dual evaluates on \((1,-z)\) to the first expression in (13),
which (12) attains.

At the first return \(N=T+e+K\), \(b/a=3^e\), and
\[
 1\le J^0_{\rm end}/J^0_{\rm col}
 \le3^e(1+d)/(1+c).                              \tag{14}
\]
If \(C_\infty<\infty\), take later E indices with \(d\to C_\infty\)
to obtain the all-tail column infimum. Its comparison with the
first-return price depends on the captured fraction
\(\lambda_T=(d-c)/(C_\infty-c)\). The local representative of the
zero ray is exactly \((1,-z_t)\), of price \(z_t\).
It evaluates to zero and cannot supply a second nonzero good direction.

## General H2 allows an unbounded formal shadow

Consider the formal word
\[
 \prod_{j\ge1}(EEC)^{6j}C^j.                      \tag{15}
\]
Here formal depth means the length of the future E run, not a
valuation of an asserted integer realizer. Stage j has reciprocal
multiplier \((524288/531441)^j\). Stage starts therefore decay as
\((524288/531441)^{j(j-1)/2}\); the EEC deposits are bounded by a
constant times that start, and the C-run deposits by a constant times
that start multiplied by \((524288/531441)^j\).
Their sum converges. Every prefix multiplier is at least one, and
their minima tend to infinity, so each positive formal real trajectory
keeps its original floor and diverges.

At the last E in the final EEC of each stage, depth is one; the next
depth is zero and every later depth is at most two. The full-pd
inequalities follow for all future times. The next \(j+1\) C letters
give \(R_T\ge(2/3)(2^{j+1}-1)\). Thus formal DIV, real convergence,
H2 and the formal original floor do not bound R. No ordinary positive
integer realization of (15) is asserted.

## Vanishing first-return capture and the delayed repair

Use macro blocks A=EEC and B=EC. Starting with \(\rho_0=1\), set
\(\tau_n=32^2/[2(n+32)^2]\); choose A if \(\rho_n\ge\tau_n\),
otherwise B. Their reciprocal multipliers are \(8/9,4/3\); their
deposits are \(d_n=(4/9)\rho_n,(2/3)\rho_n\). Induction gives
\[
 \frac{4\cdot32^2}{9(n+32)^2}\le\rho_n
 \le\frac{32^2}{(n+32)^2},\qquad
 \frac{16\cdot32^2}{81(n+32)^2}\le d_n
 \le\frac{2\cdot32^2}{3(n+32)^2}.                 \tag{16}
\]
For the upper induction use \(((n+33)/(n+32))^2<9/8\);
an A step starts above its threshold and a B step expands the lower
bound. The literal prefixes also have \(\rho\le1\).
Consequently the formal real orbit has a permanent original floor,
DIV and finite \(C_\infty\). Its last E in each macro is a full-pd
depth-one cut, with first return EC. If \(S_n=\sum_{r\ge n}d_r\),
integral comparison in (16) gives
\[
 S_n\ge\frac{16\cdot32^2}{81(n+32)},\qquad
 d_n/S_n\le\frac{27}{8(n+32)}\longrightarrow0.     \tag{17}
\]
Thus constant-fraction first-return capture fails at this formal scope.

A block window from n to m capturing half the tail must have
\(m-n\ge4(n+32)/27\). The first half-tail m is \(O(n)\), by the
upper tail bound from (16). The spanning E pair has multiplier ratio
at least \(3^{m-n}\): (13) gives exponential endpoint cost, whereas
its column cost is of order n and the current state of order \(n^2\).
Column and endpoint prices cannot be identified.

This does not force every endpoint row to be exponentially expensive.
Select instead the last E of block \(m-1\) and the first E of block m.
Their ratio is 3, \(d_{m-1}=\rho_m/2\), and (13) gives an endpoint
price at most \(8(1+C_m)y_m\), where \(y_m=(z+C_m)/\rho_m\).
For any earlier column in block \(i=m-h\),
\[
 \frac{a_{j+1}}{a_m}\le3^{-(h-1)},\qquad
 C_m-C_{j+1}\le\frac{2h\,32^2}{3(i+32)^2}.
\]
Since \(h(1+h)^2\le6\,3^{h-1}\), (16) bounds the whole-bank
finite-tail endpoint norm by \(3\rho_m/(1+C_m)\).
Its objective on \((1,-z)\) is \(z+C_m\), so every such endpoint
price is at least \((1+C_m)y_m/3\). The repaired optimum is of state
order. In this formal coefficient problem arbitrary nonzero integer
clearing scalars are allowed; no odd-scalar ordinary realization of
the infinite word is asserted. The zero evaluation remains unusable.

For the binary 110/101 language, at E positions \(R_T\le9\) and first
returns have \(e\le3,K=1\). Thus
\(\lambda_T=(2/3)^e/R_T\ge8/243\). Its ordinary finite fixture has
shifted source
28530565462277566066460971672646708010761098525803633287276
and 195 prescribed letters; it checks 126 full-price zero rows.
A formal EEC tail prices the comparison, without claiming it is the
source's actual continuation. This binary success still supplies no
nonzero second direction.

## Checked scope

The [evidence](evidence/_index.md) checks actual original rows, both
contents, all intermediate dual slabs, independent determinants and
whole-future pd labels when an eventual ordinary cycle is known.
The slow-tail check uses 2,048 macros and rigorous infinite tail
intervals. Signed-three cycles have \(z+C_\infty=0\), so no
positive-source asymptotic blow-up is applied to them.
The ordinary-source cofinal acquisition gap remains open after all
these normalized, delayed and rolling repairs.
