---
name: theory/g0_cycles/L866_finite_coordinate_return_loops/_proof
desc: Negative rational centers, exact integer CRT lifts and affine permutations construct ascending returns with unchanged finite coordinate data.
tags: []
sources: []
created: 2026-10-21T04:42:46Z
updated: 2026-10-21T04:42:46Z
---

# theory/g0_cycles/L866_finite_coordinate_return_loops/_proof

## An infinite choice of expanding centers

Let $A=110$ and $B=10$. Their maps are

$$
F_A(x)=\frac{9x+5}{8},\qquad F_B(x)=\frac{3x+1}{4}.
$$

For $r\geq3$, the word $W_r=A^rB$ has length $\ell=3r+2$ and map

$$
F(x)=\frac{px+C}{Q},\quad
p=3\cdot9^r,\quad Q=4\cdot8^r,\quad
C=15\cdot9^r-14\cdot8^r.                         \tag{1}
$$

Here $p>Q$ and $C>0$. Its fixed point is

$$
z_r=-\frac{C}{p-Q}
   =-5-\frac{6\cdot8^r}{3\cdot9^r-4\cdot8^r}.     \tag{2}
$$

These negative rational numbers are distinct, increasing to $-5$.
Their denominators are units at 2 and 3, and

$$
\nu_2(z_r+5)=3r+1,\qquad \nu_3(z_r+5)=1.          \tag{3}
$$

Adjoin $X+5$ to the given polynomial list if needed. Every nonzero
polynomial has only finitely many rational roots. Choose $r\geq3$ for
which no polynomial in this augmented finite list vanishes at $z=z_r$.
All valuations

$$
b_{pj}=\nu_p(P_j(z)),\qquad p\in\{2,3\},
$$

are then finite nonnegative integers. If $x$ is $p$-adically closer to
$z$ than depth $b_{pj}$, then $\nu_p(P_j(x))=b_{pj}$: factor
$P_j(x)-P_j(z)$ by $x-z$ and note that the other factor is $p$-integral.

## Exact lifts and return of the residue label

Factor $m=2^a3^b c$ with $(c,6)=1$. The affine map (1) acts modulo $c$
as a permutation, since $p$ and $Q$ are units. Its finite order is some
$R\geq1$; for $c=1$ take $R=1$. In particular $F^R$ is the identity
modulo $c$ on every residue, even if $p-Q$ is not invertible modulo $c$.

Set

$$
L_2=a+1+\max_j b_{2j},\qquad
L_3=b+1+\max_j b_{3j}.
$$

The maximum includes $X+5$, so $L_2>3r+1$. Use the ordinary Chinese
remainder theorem to choose an integer $n$ satisfying

$$
n\equiv z\pmod {2^{R\ell+L_2}},\qquad
n\equiv z\pmod {3^{L_3}}.                         \tag{4}
$$

A rational residue here means inversion of the denominator, which is a
unit at both primes. These conditions give an unbounded arithmetic
progression of positive integers. Choose a member above $H$ and above all
the finitely many thresholds beyond which each nonconstant $|P_j(x)|$
is strictly increasing for positive real $x$.

For every $0\leq t\leq R$,

$$
F^t(n)-z=\left(\frac pQ\right)^t(n-z).             \tag{5}
$$

Its binary valuation is at least $L_2+(R-t)\ell$, and its ternary
valuation is at least $L_3$. The formal endpoint $F^R(n)$ has a
power-of-two denominator and is 2-adically odd, so it is an ordinary odd
integer. The endpoint-integrality argument of
[[theory/g0_cycles/L865_exact_repeated_word_exits/_index|L865]] makes the
entire word $W_r^R$ actual. Equation (5) also shows that the valuations of
every listed polynomial are the prescribed $b_{pj}$ at every word entrance.
By (3) and L865, each such entrance has exactly $r$ consecutive runs of
type $(2,1)$ before its type changes. This includes the final endpoint.

Let $y=F^R(n)$. Both endpoints are congruent to $z$ modulo $2^{L_2}$
and $3^{L_3}$, and $F^R$ is the identity modulo $c$. Hence $y\equiv n$
modulo $m$. Also $P_j(y)-P_j(n)$ is divisible by $2^{L_2}3^{L_3}$ and
by $c$. Dividing by $2^{b_{2j}}3^{b_{3j}}$ retains divisibility by $m$:
there is sufficient precision at 2 and 3, and these two primes are units
modulo $c$. This proves the reduced-quotient congruences.

## Positivity and the climb bound

Each $A$ run starting at a positive integer increases its endpoint, since
$F_A(x)-x=(x+5)/8>0$. Its internal values also exceed its entrance.
After $r$ such runs the first step of $B$ increases the current value,
and the final endpoint is $F(x)>x$ by (1). Therefore every positive-time
value in one copy of $W_r$ exceeds that copy's entrance. Induction gives
the same assertion relative to $n$ across all $R$ copies. The actual
word contains only odd runs of lengths 1 and 2, including its joins.

Finally $y>n$, and the choice of the positive CRT lift makes
$|P_j(y)|>|P_j(n)|$ for every nonconstant polynomial. This finishes the
construction, with arbitrarily large choices of $n$.

## Additional fixed primes

Let $S$ be any fixed finite prime set containing 2 and 3. Choose an integer
$h$ at which none of the polynomials vanishes. For $p\in S\setminus\{2,3\}$,
put $e_{pj}=\nu_p(P_j(h))$ and form

$$
J=\prod_{p\in S\setminus\{2,3\}}p^{1+\max_j e_{pj}}.
$$

Use the affine permutation modulo $cJ$ instead of modulo $c$ to choose
$R$, and append $n\equiv h\pmod J$ to (4). The three CRT moduli are
pairwise coprime. All arguments at 2 and 3, including actual realization
and ascending behavior, are unchanged. At each additional prime, the
initial polynomial valuation is $e_{pj}$ and $y\equiv n\pmod {cJ}$
preserves it. The modulus $cJ$ contains the exponent from $m$ plus more
than the exponent removed from any $P_j$. Together with the available
precision at 2 and 3, this proves congruence modulo $m$ after division
by the entire $S$-part. This argument does not require the rational center
$z$ to be integral at these additional primes.

## Consequence for a specified class of ranks

Fix a finite polynomial list and a modulus. Consider a proposed rank
whose label consists of these polynomial valuations at a fixed finite
prime set, their reduced-quotient
residues, the entrance residue, and the displayed raw type and repetition
count. Suppose that, at a fixed label, the rank is nondecreasing in the
absolute reduced-quotient magnitudes. The constructed return preserves the
whole label and increases every nonconstant magnitude. The rank cannot
strictly decrease on this return. In particular it cannot be nonincreasing
at every intervening transition while strictly decreasing within a run.

The polynomials may be the coordinates $N_w$ of any fixed finite catalogue
of words. Choosing the center (2) outside their zero sets is essential:
the proof does not freeze the coordinate of the word $W_r$ itself, which
vanishes at that chosen center. This identifies the remaining possibility
of an unbounded adaptive catalogue. It does not prove that such a catalogue
has a well-founded rank or that its contracting zero-coordinate cases are
impossible.
