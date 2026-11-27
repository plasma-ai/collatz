---
name: theory/spine_potential/L1562_fixed_arithmetic_signature_obstruction/_proof
desc: "Finite CRT neighborhoods of distinct negative rational centers preserve fixed arithmetic features along expanding literal record words."
tags: []
sources: []
created: 2026-10-27T15:48:00Z
updated: 2026-10-27T15:48:00Z
---

# theory/spine_potential/L1562_fixed_arithmetic_signature_obstruction/_proof

***

The construction is the polynomial and finite-prime variant of
[[theory/models_computation/L7705_finite_colour_core_obstruction/_index|L7705's finite ordinary shadow mechanism]]. All steps used here are rederived.

Let $D_\Phi$ be the domain in the [statement](_index.md). The two native
first-record blocks are

$$
A(x)=\frac{3x+1}{2}\quad(x\text{ odd}),\qquad
B(x)=\frac{9x+10}{8}\quad(x=6\pmod8).
$$

For $B$ the proper intermediate values are $x/2$ and $(3x+2)/4$,
both at most $x$ on its positive domain. Its endpoint exceeds $x$.
The block $A$ is immediately a strict record on every positive odd input.

Add 2, 3 and all prime factors of the chosen residue moduli to the
finite prime set. For each selected prime $p\ne2,3$, the nonzero
residue $3/2$ has finite multiplicative order modulo $p$. Let $L$ be
a positive common multiple of these orders; take $L=1$ if there are none.
For positive multiples $d$ of $L$, the chronological word $w=A^d B$ has

$$
T_w(x)=\frac{a x+b}{D},\qquad
 a=3^{d+2},\quad D=2^{d+3},\quad b=9\,3^d+2^d.
$$

Its negative fixed point is $-\kappa_d=-b/(a-D)$. The denominator
$a-D$ is a unit at every selected prime. This is immediate at 2 and 3;
at another selected prime it is congruent to $2^d(9-8)$.
Writing $t=(3/2)^d$ gives $\kappa_d=(9t+1)/(9t-8)$.
These positive centers are distinct and decrease to one. A nonzero
polynomial has finitely many rational roots, so choose $d$ for which
none of the selected polynomials vanishes at $-\kappa_d$.

Fix the requested finite repetition count $r\ge1$ and write
$\ell=d+3$. The center is $p$-integral for every selected prime.
For each selected polynomial $P$ its valuation
$e_{p,P}=v_p(P(-\kappa_d))$ is finite and nonnegative. Polynomial
congruence shows that any $p$-integral $z$ satisfying
$v_p(z+\kappa_d)>e_{p,P}$ has the same valuation of $P$ as the
center. Sufficient closeness also fixes all required residue classes.

Choose integers $K_p$ exceeding every such valuation and the exponents
of $p$ in the required residue moduli. At 2 add the margin $r\ell$.
The ordinary Chinese remainder theorem supplies an arbitrarily large
positive integer $x$ with $x=-\kappa_d\pmod{p^{K_p}}$ for all these
primes. Choose it larger than every positive integer root of the selected
polynomials as well. At each full word boundary the exact affine identity is

$$
T_w^j(x)+\kappa_d=(a/D)^j(x+\kappa_d),\qquad 0\le j\le r.
$$

At 2, closeness loses exactly $j\ell$ digits; the chosen margin pays
for this. At 3 it improves, and at all other selected primes it is
preserved. Every boundary therefore has the same selected polynomial
valuations and residues, as well as the required residues of the integer.

The binary margin also makes the endpoint of the full repeated affine
word integral. Here endpoint integrality enforces every prescribed
shortcut parity: reduce its affine numerator modulo two to determine
the first bit, divide by two, and induct on the remaining word. The
coefficient of the first step's numerator is odd, while later additive
terms have a factor two, so this induction applies to every shortcut
word. Thus all the $A$ and $B$ blocks are literal. Each is a strict
first-record edge and keeps its intermediate values positive. All its
record vertices exceed the chosen initial $x$, so they avoid every
positive polynomial root. The entire record path lies in $D_\Phi$.

We have consequently constructed $y=T_w^r(x)>x$ with
$\Phi(y)=\Phi(x)$. Strict increase of $H$ gives $W(y)>W(x)$.
Nonincrease on every record edge of this finite path would instead give
$W(y)\le W(x)$, a contradiction.

The construction uses one positive integer for each whole finite path.
Increasing the requested count may change that integer. The negative
rational fixed point is only a finite congruence selector; it is never
an ordinary counterorbit. The argument does not constrain a rank required
to decrease only on the paths from a fixed original cohort, or one using
unbounded word data or an additional original-source label.

The map controls also retain their exact scope. The word 011 with native
domain $x=6\pmod8$ does not have the same guards for $3x-1$ or $5x+1$.
For $3x-1$, the positive word $011$ starting at 10 closes the cycle
$10\to5\to7\to10$ and is not a strict record edge. This proof makes
no claim that a generic affine-word argument excludes positive cycles.
