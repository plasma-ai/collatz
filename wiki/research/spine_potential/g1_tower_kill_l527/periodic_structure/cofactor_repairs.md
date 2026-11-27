---
name: research/spine_potential/g1_tower_kill_l527/periodic_structure/cofactor_repairs
desc: |
  Exact failures of pure-power runs and unreduced binomial inverses,
  fixed-support scope, and the binary recurrence left open.
tags: []
sources: []
created: 2026-10-28T23:23:54Z
updated: 2026-10-28T23:23:54Z
---

# research/spine_potential/g1_tower_kill_l527/periodic_structure/cofactor_repairs

***

These repairs address the integer cofactor in the
[[research/spine_potential/g1_tower_kill_l527/periodic_structure/inverse_complements|fresh
complement construction]]. All stated exclusions have restricted hypotheses;
none refutes the unbounded-depth target.

## Pure-power run starts

Write $Q=q^d$, $A=2^h$, $s\in\{1,-1\}$ in the native or control domains.
The run identity is

$$Q^r z-s=2^e(A^{r'}z'-s),\qquad z,z'>0\text{ odd}.$$

If every run has $z=1$, exact valuation forces $e=v_2(q^{dr}-s)$.
For $n=dr$ the elementary factorizations give

$$v_2(3^n-1)=
\begin{cases}1&n\text{ odd},\\2+v_2(n)&n\text{ even},\end{cases}$$

$$v_2(3^n+1)=
\begin{cases}2&n\text{ odd},\\1&n\text{ even},\end{cases}
\qquad v_2(5^n-1)=2+v_2(n).$$

In all three cases $2^e\le4dr$. If $Q/A>8d$, then

$$A^{r'}=s+\frac{Q^r-s}{2^e}>A^r.$$

Indeed $(Q/A)^r/(4dr)>2$: its value at $r=1$ exceeds two and its ratio
at successive $r$ exceeds one. The additive unit cannot erase the resulting
strict gap. Hence $r'>r$ at every transition, impossible around a cycle.
The condition holds, in particular, for $d\ge h+5$ in these three domains:
$3^{h+5}/2^h>8(h+5)$ at $h=1$ and its ratio grows faster than the right side;
increasing $d$ strengthens it. The evidence checks 33536 exact transitions
in the stated finite ranges, while this argument proves the uniform condition.

Allowing fixed primes in $z$ is a distinct repair.
[[theory/g1_tower/L10774_fixed_prime_run_cofactors/_index|L10774]] excludes
unbounded depth when all run cofactors use a single finite prime set $P$,
even with unrestricted run counts and lengths. That proof consumes the
published finite-rank nondegenerate unit-equation theorem, checks every
subsum, and uses a fixed group. A prime set changing with $d$ escapes it;
a cardinality bound alone does not give a height bound.

## Binomial inverse lifts

For the one-run seed put $Y=Q^u$, $B=Q-A$, and $H=2^E$.
An explicit positive-sign lift is

$$z=\frac{(Y-1)^L+1}{Y},\qquad
L\ge1\text{ odd},\qquad E=L v_2(Y-1). \tag{1}$$

Then $Yz-1=(Y-1)^L$, giving the exact binary valuation. Bank integrality
is precisely

$$B\mid(A^u-1)^L.$$

Taking $u$ divisible by the order of $A\bmod B$ suffices.
For the negative sign the corresponding choices are

$$z=\frac{(Y-1)^L-1}{Y}\quad(L\text{ even}),\qquad
z=\frac{(Y+1)^L-1}{Y}\quad(L\ge1), \tag{2}$$

with $E=L v_2(Y-1)$ or $L v_2(Y+1)$, respectively.
Their bank congruences require
$B\mid(A^u-1)^L$ or $B\mid(A^u+1)^L$.

These exact inverses are too large without reduction. For all listed
families with $L\ge3$,

$$z\ge\frac{(Y-1)^3-1}{Y}>\frac{Y^2}{4}>
(Q/A)^{2u-1}.$$

The last comparison follows from $Q A^{2u-1}\ge6$.
It contradicts the universal one-run complement bound in
[[theory/g1_tower/L10773_equal_clock_small_inverse/_index|L10773]].

For positive sign $L=1$ gives $z=1$, and $2^E\le4du$.
The necessary clock window implies $(Q/A)^u<4du$, impossible when
$Q/A>4d$. In the negative families the remaining $L=1,2$ choices have
$2^E\le16d^2u^2$. Their clock window implies
$((Q-1)/A)^u\le16d^2u^2$, impossible when $(Q-1)/A>16d^2$.
For this implication, the quotient of the left side by $u^2$ increases
from $u=1$, as $((u+1)/u)^2\le4$.
Thus no unreduced family in (1)--(2) works at unbounded depth for fixed $h$.
This is not an exclusion of arbitrary modular inverses.

## Reduction removes the large cofactor but also the construction identity

Reduce any lift modulo $2BH$ to the least positive solution $z_0$ of the
two source congruences. This preserves bank integrality and exact valuation;
it need not preserve the identity that made $Yz-s$ a pure power of $Y-1$
or $Y+1$. At a fixed clock it is exactly the same $z_0$ obtained by the
Chinese remainder theorem, with no additional free parameter.

For example $Q=9$, $h=1$, $u=3$, $L=3$ in (1) gives
$E=9$, $z=529257$, and the integer segment $604865\mapsto107653$.
Reduction gives $z_0=5993$ and $6849\mapsto1219$.
The latter source is divisible by three; other positive lifts can alter
that residue but are larger. Neither segment yields an admissible complement
in the numerator interval. Reduction alone is not a closure theorem.

The exact finite first tests cover:

- Positive three at $d=2,\ldots,6$ and positive five at $d=1,\ldots,3$,
  $h\in\{1,2\}$, $Q>A$, with
  $u=\operatorname{ord}_{Q-A}(A)\cdot k$, $k\in\{1,2,4,8,16\}$.
  All clocks in $Q^u<2^N\le(Q+1)^u$ compatible with odd $L\ge3$ in (1)
  are checked: 80 seed choices and 20 clocks.
- Negative three at $d=1,\ldots,6$, the same floors, using the least positive
  $r$ with $A^r\equiv-1\pmod{Q-A}$ and $u=rk$ for
  $k\in\{1,3,5,9,17\}$. All clocks in
  $(Q-1)^u\le2^N<Q^u$ compatible with $L\ge3$ in the plus-base family
  of (2) are checked: 31 seed records, including six without the required
  order condition, and 29 clocks.
- Negative three in the minus-base family, using the full order and
  multipliers $\{1,2,4,8,16\}$ and all compatible even $L\ge2$:
  55 seed choices and 20 clocks.

For modulus one the order convention is one. All 69 listed clocks fail
the numerator interval before decoding. The tests enumerate each declared
clock interval completely, with no period cutoff. This is finite failure
of these parameter choices; no statistical or uniform absence is inferred.

## An exact recurrence and its missing input

Let $a_E$ be the least positive solution in $(0,B2^E)$ of

$$Ya_E\equiv s\pmod{2^E},\qquad A^u a_E\equiv s\pmod B.$$

Define $b_E=((Ya_E-s)/2^E)\bmod2$. Since $B,Y$ are odd,

$$a_{E+1}=a_E+b_EB2^E,\qquad
z_{\mathrm{exact}}(E)=a_E+(1-b_E)B2^E. \tag{3}$$

Adding $B2^E$ toggles the next binary digit and preserves both lower
congruences, which proves (3). The complete identity is checked at
5440 triples of parameters, for both three signs and natural five,
$d=1,\ldots,6$, admissible $h\in\{1,2\}$,
$u\in\{1,2,3,7,16\}$, and $E=1,\ldots,32$.

At native or negative-three depth at least 256, a closing one-run seed
must have $b_E=1$, $a_E<2^E$, and the much smaller upper bound of L10773.
These are rare-value conditions to be forced arithmetically, not a
distribution assertion. The current **open link** is a structural relation
across the changing $u$ and $d$ that supplies those values, satisfies the
clock window, and makes the entire partner numerator decode. Recurrence
(3) is an exact first-tested interface for that next attack. Neither its
finite tests nor the failed binomial ansatz decide the link.
