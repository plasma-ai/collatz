---
name: theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/maximal_order
desc: Exact maximal moment weights, their reduced denominator, and complete-word source controls.
tags: []
sources: []
created: 2026-10-28T01:33:20Z
updated: 2026-10-28T01:33:20Z
---

# theory/g1_tower/L3885_fixed_source_reciprocal_moment_price/maximal_order

These are author arguments at the signed supplier for L527, with no
independent standing or whole-target conclusion. The proposed construction
uses compatible complete-prefix poles to annihilate the first k reciprocal
moments and seeks a small nonzero image after full coefficient clearing.
Its nonzero image is constructed exactly, but its required ordinary
smallness fails with a fixed earliest pole. The stronger bank-dependent
repair is in [[theory/g1_tower/L3886_paid_bank_residue_norm/two_row_image|bank clearing residues]]; the closed-graph and marked-pole
repairs are in [[theory/g1_tower/L3888_balanced_reciprocal_divisor/_index|reciprocal graph elimination]]. All retain one original
integer and all shallow letters.

## One source, all clocks, and compatible poles

Keep the raw rows

\[
2^{K_i}m_{i+1}=3^{D_i}m_i+A_i,
\qquad M=m_0>0,
\]

where the complete gap starts and ends E, hence $A_i>0$ is odd. Define

\[
N_0=S_0=B_0=0,
\quad N_{i+1}=N_i+K_i,
\quad S_{i+1}=S_i+D_i,
\quad B_{i+1}=3^{D_i}B_i+2^{N_i}A_i.
\]

Then

\[
2^{N_i}m_i=3^{S_i}M+B_i,
\quad Q_i=B_i/3^{S_i},
\quad z_i=M+Q_i,
\quad R_i=1/z_i.
\tag{1}
\]

Thus $Q_0=0<Q_1<\cdots$. These are compatible complete-prefix
negative first-hit shadows, measured from the same original $M$. For

\[
B_{ij}=\sum_{\ell=i}^{j-1}
 2^{N_\ell-N_i}3^{S_j-S_{\ell+1}}A_\ell,
\]

one has

\[
Q_j-Q_i=2^{N_i}B_{ij}/3^{S_j},
\qquad B_{ij}>0\text{ odd},
\qquad v_2(Q_j-Q_i)=N_i \quad(i<j).
\tag{2}
\]

The first term of $B_{ij}$ is odd and every later term is even. This
binary valuation uses complete words; no shallow letter or ternary conductor
has been discarded.

## Canonical integer barycentric coefficients

Take the first $k+1$ poles. Let $H=3^h$ be their least common
denominator, put $a_i=H Q_i\in\mathbb Z$, and define

\[
P_i=\prod_{j\ne i}(a_i-a_j),
\qquad V=\operatorname{lcm}_{0\le i\le k}|P_i|,
\qquad c_i=V/P_i.
\tag{3}
\]

These are primitive integer coefficients: for every prime, some $P_i$
attains the largest valuation in the LCM, so that prime does not divide all
$c_i$. They satisfy

\[
\sum_i c_i Q_i^r=0\quad(0\le r<k).
\tag{4}
\]

Conversely, the Vandermonde matrix of these $k$ moment equations has
rank $k$. Its rational kernel is one-dimensional. Primitivity therefore
implies that **every integer solution of all these moment equations is an
integer multiple of $c$**. There is no smaller nonzero integer rescaling
hidden in (3).

The divided-difference identity is

\[
\mathcal R_k(M):=\sum_{i=0}^k\frac{c_i}{M+Q_i}
 =\frac{(-1)^k V}{H^k\prod_{i=0}^k(M+Q_i)}\ne0.
\tag{5}
\]

For example, partial fractions of $1/\prod_i(X+Q_i)$ prove (5).
It is a genuine nonzero signed auxiliary, unlike the two-edge zero syzygy.
Its nonvanishing requires no claim about an original-source guard.

The coefficient cost defeats the proposed full-history smallness. From (2),

\[
v_2(P_i)=\sum_{j<i}N_j+(k-i)N_i.
\]

These quantities increase up to the equal last two values, giving

\[
v_2(V)=\sum_{j=0}^{k-1}N_j,
\qquad
v_2(c_0)=\sum_{j=1}^{k-1}N_j.
\tag{6}
\]

The exact source comparison is especially simple:

\[
|\mathcal R_k(M)|
 =\frac{|c_0|}{M}\prod_{j=1}^k\frac{Q_j}{M+Q_j}.
\tag{7}
\]

Put $r_1=Q_1/(M+Q_1)>0$. Positivity and monotonicity of $Q_j$
give

\[
|\mathcal R_k(M)|
 \ge \frac{2^{\sum_{j=1}^{k-1}N_j}r_1^k}{M}
 \ge \frac{2^{k(k-1)/2}r_1^k}{M}
 \longrightarrow\infty.
\tag{8}
\]

Here $K_i\ge1$, hence $N_i\ge i$. The one fixed original integer
is essential: $r_1$ and $M$ are fixed before $k\to\infty$.
Separately selected CRT sources do not instantiate this limit.

Equation (8) does not need H1, good normalized rows, a source-series limit,
or a bank-growth estimate. It is an exact obstruction to making this
maximal-order, primitive-integer, full-history divided difference small.
Any other integer solution of the same moments is at least as large in
absolute value. Rational rescaling pays the reciprocal scale in the
coefficients' common denominator; it supplies no better rational spacing.

The same argument applies to growing supports with a fixed earliest pole
$Q_a$: replace $M$ by $M+Q_a$, the other poles by $Q_j-Q_a$,
and the clock exponent in (6) by

\[
\sum_{j=a+1}^{b-1}(N_j-N_a).
\]

Moving the earliest pole with the horizon is a different case. It does not
inherit a fixed positive $r_1$, and is not excluded by (8). Its original
clock price remains in the next calculation.

## Exact reduced denominator and the good-row simplification

Write $w_i=v_3(m_i)$, $n_i=m_i/3^{w_i}$, $e_i=S_i-w_i$,
and $V_*=V/(2^{v_2(V)}3^{v_3(V)})$. All $n_i$ are positive and
prime to six. Let

\[
\xi=v_3(V)+\sum_{i=0}^k e_i-kh,
\qquad G=\gcd\left(V_*,\prod_{i=0}^k n_i\right).
\]

Substitution in (5), using (6), gives the completely reduced form

\[
\mathcal R_k=
\frac{(-1)^k3^{\max(\xi,0)}(V_*/G)}
 {2^{N_k}3^{\max(-\xi,0)}(\prod_i n_i/G)}.
\tag{9}
\]

In particular,

\[
v_2(\operatorname{den}\mathcal R_k)=N_k,
\qquad
D_{\rm out}=\frac{\prod_i n_i}
 {\gcd(\prod_i n_i,V_*)}.
\tag{10}
\]

Equivalently, the exact valuation of the nonzero auxiliary itself is
$v_2(\mathcal R_k)=-N_k$. No binary precision beyond the final original
prefix clock survives primitive integer normalization.

The product in (10) is legitimate because the exact numerator is known;
its gcd pays repeated banks and all cancellation. The resulting
$D_{\rm out}$ automatically divides the bank LCM from the linear-sum
formula. It is not a claim that independent denominators multiply without
cancellation.

On a good normalized window $a,\ldots,b$, let

\[
2^{N_j-N_i}n_j=3^{e_j-e_i}n_i+C_{ij}
\quad(i<j),
\]

with $e_a<\cdots<e_b$. All $C_{ij}$ are positive and prime to
six. Define

\[
W=\operatorname{lcm}_{a\le i\le b}
 \prod_{j\ne i} C_{\min(i,j),\max(i,j)}.
\]

The canonical coefficients are exactly

\[
c_i=(-1)^{b-i}
 2^{\sum_{r=i+1}^{b-1}(N_r-N_i)}
 3^{\sum_{r=a+1}^{i-1}(e_i-e_r)}
 \frac{W}{\prod_{j\ne i}C_{\min(i,j),\max(i,j)}}.
\tag{11}
\]

This follows by taking the binary, ternary, and other-prime valuations of
the products in (3). The same calculation gives

\[
\mathcal R_{a,b}
 =\frac{(-1)^{b-a}3^{e_a}W}
 {2^{N_b}\prod_{i=a}^b n_i}.
\tag{12}
\]

Thus a late window retains the **original** ternary clock $3^{e_a}$,
not a newly restarted source clock. Formula (9) applies when strict growth
of the normalized ternary exponents is unavailable.

## Source-root insertion and Cauchy alternatives

For a polynomial $P$ of degree at most $k$, equations (4) imply

\[
\sum_i\frac{c_iP(Q_i)}{M+Q_i}=P(-M)\mathcal R_k(M).
\tag{13}
\]

Indeed, $(P(Q)-P(-M))/(M+Q)$ has degree at most $k-1$.
All rational coefficients $P(Q_i)$ must still be cleared. For example,
the integer residues $d_i=c_i(a_i+H)$ give

\[
\sum_i d_iR_i=H(1-M)\mathcal R_k(M).
\tag{14}
\]

At the seed-seven chart $u=8M-1$, the prescribed guard is

\[
\Delta(u)=9(u-7)/4096=9(M-1)/512.
\]

It vanishes at $M=1$, and so does (14). The nonzero identity (5)
does not make this guard nonzero; interpolation merely carries a deliberately
inserted source polynomial through to its exact root. For $k\ge2$, the
residues in (14) also sum to zero.

There are two different determinant proposals:

* The reciprocal divided-difference kernel is
  \[
  \frac{R_i-R_j}{Q_j-Q_i}=\frac1{z_i z_j}.
  \]
  It has rank one. Every minor of order at least two is identically zero.
* A genuine Cauchy matrix $1/(M+t_r+Q_j)$, with distinct shifts $t_r$,
  has nonzero determinant
  \[
  \det\left(\frac1{M+t_r+Q_j}\right)
  =\frac{\prod_{r<s}(t_s-t_r)\prod_{i<j}(Q_j-Q_i)}
   {\prod_{r,j}(M+t_r+Q_j)}.
  \]
  Its new denominators include the prime-to-six parts of
  $2^{N_j}m_j+3^{S_j}t_r$. They are additional source factors, not
  cancelled joining banks. Integer shifted banks at all selected prefixes
  require $2^{N_k}\mid t_r$, and retaining odd terminal banks requires
  $2^{N_k+1}\mid t_r$. These shifts also enter the Vandermonde numerator.

The latter identity is not ruled out universally here. No estimate paying
those factors and yielding a useful original-source guard has been derived.

## Exact first tests

The finite tests use exact
integers and fractions, follows every ordinary letter, checks each anchor
bank, and checks the compatible negative first hits in the localized
ternary ring for multiplier three. It checks every moment, the primitive
coefficient gcd, (5), (6), the exact outside denominator, (14), the rank-one
minor, a genuine Cauchy minor, and the attainable two-row lattice image.
The six complete fixtures passed at author-check standing.

The first three fixtures are exactly those in `joining_bank_quotients.md`:
Unit depths $(6,7,8,9)$ with gaps E; Shallow depths
$(18,33,48,63)$ with gaps $(EOO)^7E,(EOO)^{14}E,(EOO)^{21}E$;
and Core one depths $(24,25,26,27)$ with the word
(0010011001001000000), where $0=E,1=O$. Each finite fixture retains
one original integer; their CRT sources are chosen separately.

| Fixture | $N_k$ | $v_2(c_0)$ | Largest coefficient bits | Reduced numerator bits | $D_{\rm out}$ bits | Full reduced denominator bits |
|---|---:|---:|---:|---:|---:|---:|
| Unit | 27 | 25 | 48 | 46 | 125 | 152 |
| Shallow | 273 | 201 | 572 | 708 | 1102 | 1375 |
| Core one | 135 | 133 | 194 | 192 | 503 | 638 |

For Unit and Shallow, $D_{\rm out}$ equals the whole bank LCM exactly.
For Core one, cancellation is genuine: its bank LCM has 505 bits but
$D_{\rm out}$ has 503 bits. This is why (10), rather than a blanket
no-cancellation assertion, is necessary.

For Unit the canonical residues are exactly

\[
(-237330497536,\ 20212679979520,\ -249967135356345,
\ 229991785874361),
\]

and

\[
\mathcal R_3=
-\frac{39889588586815}
 {3170895581164212040740655641100826283687804928}.
\]

This is small at this finite test. It does not contradict the fixed-source
eventual growth theorem (8).

## Controls and remaining tool

At the seed-seven chart u=8M-1, M=1, the deliberately inserted source
factor in (14) is zero, exactly as 9(u-7)/4096. The nonzero bare
interpolant does not discharge that source-root condition. The negative
3x+1 bank cycle 8(-1)=9(-1)+1 violates the positive-M premise in
(8), and the positive 3x-1 chart instead has negative tolls. The
5x+1 cycle has 32=25+7 in y=3x+1 and a constant bank. Both controls
obey the algebra and have bounded depths. No multiplier-three closing
margin is transferred to multiplier five.

Increasing full-history interpolation order cannot repair the tested
small-value consumer: the unique primitive moment vector has the growth
in (8) and valuation -N_k. The divided-difference matrix has rank one.
A genuine shifted Cauchy matrix retains additional source factors and
pays any shifts needed for original-prefix membership. The specific
failure is neither a ban on all signed auxiliaries nor a proof that
moving windows fail.

The surviving construction is an adaptive, lower-order signed residue
with original-prefix precision, full outside denominator, ordinary
coefficient norm and actual nonzero evaluation controlled together.
Its exact two-row source-root reduction is in [[theory/g1_tower/L3886_paid_bank_residue_norm/two_row_image|bank clearing residues]].
The full H1-restricted useful-supplier statement remains equivalent to
L527 by the closing consumer and vacuity. No strictly weaker K or
unconditional source estimate is supplied here.
