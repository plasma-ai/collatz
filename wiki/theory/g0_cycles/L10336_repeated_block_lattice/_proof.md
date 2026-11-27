---
name: theory/g0_cycles/L10336_repeated_block_lattice/_proof
desc: "Exact repeated-block charges retain a denominator factor; endpoint congruences, not coarse charge integrality alone, recover the integer lattice."
tags: []
sources: []
created: 2026-10-29T20:32:00Z
updated: 2026-10-29T20:32:00Z
---

# theory/g0_cycles/L10336_repeated_block_lattice/_proof

***

## Affine identity and the exact charge

Write the literal row as $2^e y=mx+c$. A nonempty word has
$T_\pi(x)=(Ax+cN)/B$, with $A=m^\ell$, $B=2^f$, and $N$ odd.
Thus $Q=A-B$ is odd and nonzero. The shifted fixed-point identity is

$$
Qz+cN=(A/B)^j(Qx+cN),\qquad
k=\frac{Qx+cN}{2B^j},\qquad
x=\frac{2B^jk-cN}{Q},\quad z=\frac{2A^jk-cN}{Q}.       \tag{1}
$$

For reduced endpoints $x=p/q$, $z=p'/q$, put $U=Qp+cNq$.
Both $U$ and $Qp'+cNq$ are even. Equation (1) and
$\gcd(A,2B)=1$ imply $2B^j\mid U$. Dividing by this power of two
does not change its gcd with the odd $q$, while
$\gcd(U,q)=\gcd(Qp,q)=\gcd(Q,q)$. Therefore

$$
\operatorname{den}(k)=\frac{q}{\gcd(q,Q)}.                 \tag{2}
$$

For an integer $k$, the congruence

$$
2B^jk\equiv cN\pmod{|Q|}                                \tag{3}
$$

is precisely integrality of $x$. Its numerator and denominator are odd,
so $x$ is odd. Since $Q\mid A^j-B^j$, (3) also makes $z$ an odd
integer. Conversely integral endpoints give (3). This statement concerns
the endpoints of a prescribed rational itinerary; the intermediate literal
rows must also be retained when using a free block description.

The reduced denominator is common at all phases of a rational cycle:
it divides $2^E-m^K$, is prime to $2m$, and no row cancels any of its
odd prime factors. Every phase numerator is odd, since its affine
numerator and the full-cycle denominator are odd before reduction.
Consequently, for any fixed partition,

$$
\text{all }k_i\in\mathbb Z
\quad\Longleftrightarrow\quad q\mid\gcd_i Q_i.            \tag{4}
$$

## A connected literal-unit counterexample to coarse integrality

The native offset-five cycle starting at 187 has odd vertices

$$
(187,283,427,643,967,1453,1091,1639,2461,1847,2773,2081,
781,587,883,1327,1993).
$$

Its exponent word is
$(1,1,1,1,1,2,1,1,2,1,2,3,2,1,1,1,5)$.
Divide each vertex by five. This is a connected, primitive, positive
rational cycle with literal offset one and denominator five.
Partition at phases $0,2,4,9,13,15,17$, taking $j_i=1$.
The triples $(Q_i,N_i,k_i)$ are

$$
(5,5,24),\ (5,5,54),\ (115,287,88),\
(-175,133,-126),\ (5,5,74),\ (-55,5,-114).
$$

All charges are integers and all literal junctions hold. Yet the first
source is $(2\cdot4\cdot24-5)/5=187/5$. The six residues in (3)
are respectively $2,2,46,105,2,33$, all nonzero. Thus the defect is
the omitted endpoint congruence, not a changed offset in the junctions.
Refining the first four ascents to base $(1)$, $j=4$, gives charge
$6/5$; grouping them as base $(1,1)$, $j=2$, gives integral charge $6$.
Block choice therefore matters to the coarser test.

## Positive charges and cyclic junctions

If the actual endpoints are integers, $Q>0$, $c>0$, and $x>0$,
then $k$ is a positive integer. Hence

$$
Qx+cN\ge2B^j,\qquad x\ge\frac{2B^j-cN}{Q}.              \tag{5}
$$

For $m=3$, base $(1)$ gives $Q=N=1$ and
$x\ge2^{j+1}-c$. Clearing a rational unit cycle's denominator $q$
multiplies the charge by $q$ and changes the literal offset to $q$.
It does not preserve unit charge integrality.

For consecutive blocks, equality of the same boundary value gives

$$
2Q_{i+1}A_i^{j_i}k_i-2Q_iB_{i+1}^{j_{i+1}}k_{i+1}
=c(Q_{i+1}N_i-Q_iN_{i+1}).                              \tag{6}
$$

Dividing by $Q_iQ_{i+1}$ and summing gives only
$\sum_i2(A_i^{j_i}-B_i^{j_i})k_i/Q_i=0$, the telescoping sum
of endpoint differences. No strict sign follows from this linear sum.

If $\gcd_i Q_i=1$, integral charges do imply $q=1$. A primitive
ascent base $(1)$ at multiplier three already has $Q=1$.
Any positive unit rational cycle with every vertex above one has an
ascent, because all exponents at least two would strictly decrease
every vertex. Full endpoint congruences or these refined charges thus
recover integer cycle membership. They do not exclude that membership.

## Controls and remaining use

All eight native controls satisfy (1), (3), and (6) with their own
$m,c$: the unit fixed point; $3x-1$ through 5 and 17; $5x+1$
through 13 and 17; offset five through 187 and 347; offset 59 through
217. The offset-five and offset-59 normalizations can have fractional
primitive charges, or integral coarse charges with failed congruences.
The trivial unit fixed point has zero charge for its full word.
The positive estimate (5) does not assert positivity for contracting
blocks or negative offsets. At multiplier five $A=5^\ell$.

The evidence also checks (2) on all 15,871 two-block splits of words
over $\{1,2,3\}$ of lengths two through seven with $2^E>3^K$;
60 have nontrivial cancellation. This finite count makes no primitivity
claim about that enumerated family. The displayed 17-cycle is primitive.

## Roadmap

The unresolved step is a strict inequality on the closed literal-unit
integer system, with these same endpoints and their source bounds.
Equations (3) and (6) recover the original divisibility condition;
neither supplies its nonvanishing or a deficient source cut.
