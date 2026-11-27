---
name: theory/g0_cycles/L2531_dyadic_block_maximum_descent/_proof
desc: "All-parameter proof of the block identity, positivity, ordinary integrality and strict maximum descent."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:34:45Z
---

# theory/g0_cycles/L2531_dyadic_block_maximum_descent/_proof

***

An exponent e denotes the affine map $(3x+1)/2^e$. For a word w with
length k and sum a, its composition is
$F_w(x)=(3^kx+\rho_w)/2^a$, where
$\rho_w=\sum_i3^{k-1-i}2^{w_0+\cdots+w_{i-1}}$.
Its unique cyclic point is $\rho_w/(2^a-3^k)$. Every cyclic carry and
the determinant are odd, so the resulting rational cycle has exactly
the specified valuations. These elementary facts also hold for rotated
words and will supply literalness and integrality below.

## Block identities

Write $g=9/8$ and
$\lambda_r=(27/32)g^{r-1}$. Direct composition gives

$$
F_{V_r}(x)=\lambda_r(x+11/3)-5/2.
$$

Every $Q_r$ has the same length $2r+1$ and sum $3r+2$ as $V_r$.
For $r\ge3$ let $q=g^{r-3}$. Starting $Q_r$ at
$H(x)=(71x-177)/32$, its first two edges $(3,1)$ reach
$(639x-1241)/512$. A pair $(2,1)$ sends $z$ to $g(z+7)-7$;
therefore the ensuing $r-3$ pairs reach

$$
p=q(639x+2343)/512-7.
$$

The last five edges $(1,1,2,2,1)$ send p to $(243p+283)/128$.
Substituting the displayed p and $\lambda_r$ gives exactly

$$
F_{Q_r}(H(x))=H(F_{V_r}(x)).
$$

For $r=2$ direct composition gives
$F_{V_2}(x)=(243x+251)/256$ and
$F_{Q_2}(y)=(243y+485)/256$, which satisfy the same identity.
Consequently the substitution respects every block boundary in a
concatenation, including the last-to-first boundary.

## Positivity and actual maxima

Each odd phase of a nontrivial positive ordinary source is at least 3.
For a source block with entry $x\ge3$, its maximum before the next
block boundary is

$$
S_r(x)=\frac94g^{r-1}(x+11/3)-7.
$$

Indeed the initial two ones increase the value, each following $(2,1)$
pair increases its endpoint, its intermediate division by four is
smaller, and the final division by eight ends the block. Thus the
largest included phase is the one immediately before that final edge.

For $r=2$ the five target phases, excluding the next boundary, are

$$
\frac{71x-177}{32},\quad
\frac{213x-499}{128},\quad
\frac{639x-1369}{256},\quad
\frac{1917x-3851}{1024},\quad
\frac{5751x-10529}{4096}.
$$

All are positive for $x\ge3$; direct subtraction shows that the third
is largest. For $r\ge3$ the initial division by eight stays positive,
the subsequent phase $(639x-1241)/512$ is greater than 1, and the
alternating pairs increase their endpoints. Hence $p>1$ and the
peak of the final tail is its phase after the two initial ones:

$$
T_r(x)=\frac{9p+5}{4}
      =q(5751x+21087)/2048-29/2.
$$

The next two divisions by four lower this phase. The tail's final
division by two leads to the next block boundary, which is counted
with the next block. The initial division by eight is below $H(x)$,
and the later pair endpoints are at most p. Finally

$$
T_r(x)-H(x)\ge(1207x+2719)/2048>0
$$

because $q\ge1$. Thus the displayed $T_r$ is the actual peak over all
included phases, not just an upper bound. For both $r=2$ and $r\ge3$
the formulas simplify to

$$
T_r(x)=\frac{71S_r(x)-547}{72}.
$$

Since this is a single increasing affine function of the source peak,
taking maxima over all blocks gives the claimed odd-phase formula.

## Ordinary closure and primitive rank

Each boundary is $H(x)$ for an actual ordinary source phase, and every
intermediate target value is obtained by integer affine maps and
division by powers of two. Thus every target phase is dyadic rational.
The full target word is closed by the block identities. Its determinant
$D=2^A-3^K$ is odd, so the fixed-point formula for every rotation also
puts each target denominator among divisors of D. A dyadic rational
with odd denominator is an integer. The carry parity proves it odd,
and the phase estimates above prove it positive.

At every boundary $H(x)\ge H(3)=9/8>1$. Hence the closed ordinary
target is nontrivial. Its primitive odd period divides the substituted
length K, which is the original source's primitive period, not a
repetition chosen for comparison. If its primitive period is smaller,
the first rank coordinate decreases; if it equals K, the strict
maximum formula decreases the second coordinate.

For a positive shortcut cycle with odd maximum M, the shortcut maximum
is $(3M+1)/2$. Substitution in the odd-maximum formula yields
$(71M_{\rm shortcut}-820)/72$. This proves the same strict rank
inequality in either convention.

## Scope and controls

The integrality step uses one ordinary source and full target closure.
It does not apply to arbitrary dyadic seeds. The identities use unit
forcing and multiplier three; replacing these without rechecking the
identities is not an argument for other maps.

The same numerical law $(71x-177b)/32$ on the ordinary controls for
$3x-1$, $5x+1$, negative $3x+1$, and offset 59 gives no positive
rank-decreasing control target. At the phase 25 in the $3x-1$ cycle
through 17 it gives 61 in the same cycle. None of these controls has
the required source grammar. Coprime totals are included in the checks.

The map H can also be written as $(301x_0-177x_1)/16$ when
$2x_1=3x_0+1$. Thus this restricted success does not contradict
[[theory/g0_cycles/L2392_dyadic_pair_conductor_obstruction/_index|L2392's fixed-source dyadic two-phase obstruction]].
It supplies no uniform construction outside the stated grammar.
