---
name: theory/g2_divergence/L13900_integral_visitor_records/_proof
desc: |
  First bound every possible odd prime divisor of the index
  using a short relation and a logarithm estimate at two.
  Then exclude each fixed prime by two blocks of monomials.
tags: []
sources:
- de Weger, Algorithms for Diophantine Equations, CWI Tract 65 (1989), Lemma 2.6
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem, Annals of Mathematics 177 (2013), 513-590, equation (1.1)
created: 2026-12-15T17:01:45Z
updated: 2026-12-15T17:01:45Z
---

# theory/g2_divergence/L13900_integral_visitor_records/_proof

[[theory/g2_divergence/L13900_integral_visitor_records/_index|..]]

***

Write $v_p$ for the ordinary prime valuation on nonzero rationals.
Use $h$ for the natural log of the larger of the absolute numerator
and positive denominator in lowest terms. We use first the estimate
of [[theory/g1_tower/L591_linear_forms_import_row/_index|L591(B)]]
and then the argument of
[[theory/g2_divergence/L13899_fixed_visitor_records/_proof|L13899, part 1]].

## Bounding the primes that can divide the index

Fix $d\ge1$, $C_0>0$ and a finite prime set $S$ containing two and
three. Suppose $d$ nonzero rationals $R_j$ satisfy
$$
             v_2(R_j-1)\ge P,\qquad h(R_j)\le C_0P
$$
with $P\ge1$, and the rows $(v_p(R_j))_{p\notin S}$ are independent
over the rationals. Every odd prime $\ell$ at which the rows become
dependent modulo $\ell$ is bounded in terms of $S,C_0,d$ only.

Indeed, take the $\ell$ distinct multiples of a nonzero relation
in the half-open cube $[0,\ell)^d$. Divide each edge into
$\lfloor(\ell-1)^{1/d}\rfloor$ equal parts. Two multiples share
a box. Their difference gives a nonzero relation modulo $\ell$
represented by an integer vector $c$ of sup norm
$O_d(\ell^{1-1/d})$. Set $R=\prod_j R_j^{c_j}$. It is a unit at
two, and
$$
   v_2(R-1)\ge P,\qquad h(R)\ll_{C_0,d}P\ell^{1-1/d}.
$$
Inversion preserves the congruence. Some valuation outside $S$
is nonzero by rational independence. The odd part $e$ of the gcd
of the absolute valuations outside $S$ is divisible by $\ell$.

For each odd $p\in S$, divide $v_p(R)=e a_p+r_p$ toward zero,
so $|r_p|<e$. Divide exactly outside $S$ and put
$$
 w=\operatorname{sgn}(R)
       \prod_{p\notin S}p^{v_p(R)/e}
       \prod_{\substack{p\in S\\p\ne2}}p^{a_p}.
$$
Since $e$ is odd,
$$
          R=w^e\prod_{\substack{p\in S\\p\ne2}}p^{r_p},
       \qquad \ln 3\le h(w)\le h(R)/e.                       \tag{1}
$$
At each prime the exponent in $w^e$ has the weak sign of the one
in $R$ and no greater absolute value. Thus numerator and denominator
divide those of $R$ separately. An odd prime outside $S$ occurs in
at least one of them.

## The logarithm estimate

We claim $v_2(R-1)\ll_S h(w)\ln(2e)$. With no nonzero remainder,
odd powering gives $v_2(R-1)=v_2(w-1)\le1+h(w)/\ln 2$.
Otherwise use L591(B) with the primes having nonzero remainder,
in increasing order, followed by $w$. There are $2\le n\le |S|$
bases. Their field is $\mathbb Q$ and the completion at two is
$\mathbb Q_2$. The degree, ramification index and residue degree are
all one. Every base is a unit there. The product is $R\ne1$ and
the last exponent $e$ has minimum binary valuation zero.

The auxiliary prime $q=3$ does not divide $2(2^1-1)$. The outside
valuations of $w$ have gcd a power of two, so one is prime to three.
A product of powers of these $n$ bases that is a rational cube must
therefore have the exponent of $w$ divisible by three, then likewise
the exponent of each prime base. This still holds for a cube in
$F=\mathbb Q(\zeta_3)$, since taking norms makes the square of the
product a rational cube. Over $F$ the field adjoining the $n$ cube
roots is Galois. Its group embeds in $\mathbb F_3^n$ by the powers
of $\zeta_3$ acting on the roots. A proper subgroup would have a
nonzero annihilator, making the corresponding product of roots fixed
and contradicting the cube test. Thus the degree over $F$ is $3^n$.
The degree over $\mathbb Q$ of adjoining the roots alone is at least
this by base change and at most this by adjoining them successively.

In L591(B.1) take $B_0=B_n=B'=B=e$, $W=\ln(2e)$ and the logarithms
of the ordered primes as the first $n-1$ height bounds. Take
$V_n=h(w)$. Equation (1) checks these choices, including the lower
bound $\ln 2$ and the ordering of the first $n-1$ heights.
The extra logarithm in (B.2) involves $V_{n-1}^+$, bounded in
terms of $S$. The table for $n\ge8$ uses $a_1=8\exp(1)/3$ and
$C_1(2,n)=2770008$. Thus the claimed estimate follows in both
size ranges. The constants can depend on every deleted prime.

Consequently, since $\ln(2t)/t$ decreases for $t\ge3$,
$$
  1\ll_{S,C_0,d}\ell^{1-1/d}\frac{\ln(2e)}{e}
        \le \ell^{-1/d}\ln(2\ell).
$$
This proves the asserted bound.

## One fixed prime

Use the clocks and coordinates of L13899, part 1. Fix a prime
$\ell$. If the asserted rows are dependent modulo $\ell$ infinitely
often, pass to one nonzero relation with coefficients in
$\{0,\ldots,\ell-1\}$. Give the two factors $B-C-La_u,B-La_u$
in (1) of that proof their respective multiplicities from the
relation, the same multiplicity per pair for product rows.
Append $L^a$ with $0\le a<\ell$ to make total degree $\ell m$.
All valuations of the value outside $S$ are multiples of $\ell$.
A sign and complementary exponents below $\ell$ at the primes
in $S$ complete an integral $\ell$th power. Fix this multiplier on
a subsequence. The result is
$$
               R^\ell=F(B,C,L),\qquad q=F(0,0,1)\ne0 .
$$
Here $R$ is a new integer. Some linear factor has multiplicity
between one and $\ell-1$, since the factors are pairwise
nonproportional. On an eventual cycle make the binary substitution
of L13899 at a fixed recurring site. The least selected $a_u$
and larger of the two distinct positive slopes give a unique
smallest positive root with multiplicity between one and $\ell-1$.
Thus in either case $F$ is not an $\ell$th power in the rational
function field even after extension of constants.

We give the changes to the two blocks of monomials in L13899.
Take the splitting field of $X^\ell-q$ and use all places over
infinity, two and three. At each place over two take a branch of
$$
     q^{1/\ell}\left(1+\frac{F(b,c,1)-q}{q}\right)^{1/\ell}
$$
at $(b,c)=(B/L,C/L)$, or after the binary substitution.
The coefficient of degree $j$ has binary valuation at least
$-O_{F,\ell}(j+1)$ by the binomial formula and $v_2(j!)\le j$.
The series converge for late dates. At each place their values
exhaust the roots, so choose the branch giving $R/L^m$ and fix
all choices on a subsequence.

Keep just the degree $D$ monomials and $R$ times the degree $D-m$
monomials. The size bound on $R$ is unchanged since the degree of
$F$ and the root order scale together. At three use integrality as
before. At two the numbers of conditions per order are unchanged.
On a cycle, with $n=2D-m+2$, the sum of orders is at least
$n(n-1)/2$. On escape the weight count with $\lambda,\mu$ from
L13899 gives the same upper bound on the average log product per
coordinate in units of $\log_2 L$,
$$
       D(1+\mu-2\sqrt{2\lambda\mu})/3+O_m(1)+o(1).
$$
The leading term is strictly negative on the stated range.
In each case take $D$ large and fixed first. Equation (1.1) of
Evertse and Ferretti gives a relation $A+RA'=0$ as in L13899.
Expanding in a rational basis gives rational coefficients.
The eliminating polynomial $A^\ell-(-1)^\ell F(A')^\ell$ is
nonzero by the selected multiplicity. On a cycle it contradicts
the distinct ratios $W/L$. On escape the second relation and
three-powers steps of L13899 apply without change. They use only
the nonzero homogeneous polynomial in $B,C,L$ and the same clocks.
This excludes infinitely many failures for the fixed prime.

## The simultaneous conclusion

Enlarge $S$ by all prime factors of the finitely many starts $u$.
Replace each factor $D_t(u)$ by $-D_t(u)/(3^t u)$ and multiply
the replacements for a product row. This preserves all outside
valuations. Each ratio is one modulo $2^{H_i}$ where $H_i$ is the
elapsed clock from $z$. Its logarithmic height is $O(H_i)$ since
$t=i+n_u$ or $i+n_u+1$, $i\le H_i$, and
$2^{G_t}x_t=u\prod_{j<t}(3+1/x_j)\le4^t u$.

L13899 gives independence modulo two for the enlarged set at
all sufficiently late eligible dates, hence rational independence.
The bound just proved with $P=H_i$ leaves finitely many possible
odd primes. The fixed-prime proof excludes each eventually.
The columns have full rank and span modulo every prime. A proper
finite-index subgroup would fail to span modulo a prime dividing
its index, by Smith normal form. Thus the columns generate the
entire integer lattice, also upon restoring the additional primes.
Pairing the columns with any integer vector gives the stated gcd
identity.
