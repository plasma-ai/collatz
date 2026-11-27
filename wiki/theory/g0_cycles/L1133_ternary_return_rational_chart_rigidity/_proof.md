---
name: theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/_proof
title: Proof of ternary return and rational chart rigidity
desc: >-
  Complete first-return calculation and classification of rational
  simulations on the two parity classes by pole sets, degree comparison
  and the slopes and translations of forward words.
tags: []
sources: []
created: 2026-10-24T15:48:21Z
updated: 2026-10-24T16:07:02Z
---

# Proof of ternary return and rational chart rigidity

This proves the full statement of
[[theory/g0_cycles/L1133_ternary_return_rational_chart_rigidity/_index|L1133]].
All identities below are over the rationals unless integer inputs are
specified.

## The complete return

A positive $T$-cycle has an odd step: an all-even cycle would give
$n=2^{-N}n$ for some $N>0$. An odd step has output $2$ modulo $3$,
so every cycle meets that section. No cycle state is divisible by $3$.
Indeed, such a state must have an even predecessor, also divisible by
$3$. Continuing backwards around the cycle would make every predecessor
even, contrary to the preceding observation.

Put $h(y)=3y+2$ for $y\geq0$. If $y$ is odd, $h(y)$ is odd and its next
state is again $2$ modulo $3$. If $y$ is even, its first image is $1$
modulo $3$ and its second image is $2$ modulo $3$. Direct substitution
gives the first-return identity

$$
T^{\tau(y)}h(y)=h(S(y)),\qquad
\tau(y)=\begin{cases}1&y\text{ odd},\\2&y\text{ even},\end{cases}
$$

$$
S(y)=\begin{cases}
(3y+1)/2&y\text{ odd},\\
3y/4&y\equiv0\pmod4,\\
(y-2)/4&y\equiv2\pmod4.
\end{cases}                                                    \tag{1}
$$

Every branch has a nonnegative integer value on its stated domain.
The fixed point $0$ represents $2\to1\to2$. Every positive periodic
orbit of $S$ expands to a $T$-cycle containing a section state at least
$5$, and is therefore nontrivial. Conversely, a nontrivial positive
$T$-cycle contains neither $1$ nor $2$, so all its section coordinates
are positive. First return and expansion are inverse on cycles up to
starting point. This proves the cycle correspondence.

## From bounded clocks to rational identities

For a binary word $w$ of length $\ell$ with $k$ odd steps, its formal
affine composition is

$$
F_w(X)=\frac{3^k X+\rho_w}{2^\ell},\qquad \rho_w\geq0.             \tag{2}
$$

Length zero denotes the identity. If $k=0$, the translation is zero.
If $k=1$ with its odd step in position $j$, numbered from zero, the
translation is $2^j/2^\ell$.

The following six infinite progressions fix the source parity, target
parity and affine branch $F$ of $S$:

| Input class | Source chart | Target chart | $F(y)$ |
| --- | --- | --- | --- |
| $0\pmod8$ | $H_0$ | $H_0$ | $3y/4$ |
| $4\pmod8$ | $H_0$ | $H_1$ | $3y/4$ |
| $2\pmod8$ | $H_0$ | $H_0$ | $(y-2)/4$ |
| $6\pmod8$ | $H_0$ | $H_1$ | $(y-2)/4$ |
| $1\pmod4$ | $H_1$ | $H_0$ | $(3y+1)/2$ |
| $3\pmod4$ | $H_1$ | $H_1$ | $(3y+1)/2$ |

There are finitely many words of length at most $L$. For each row, one
actual word occurs for infinitely many inputs in that progression.
The corresponding identity

$$
H_{\rm target}(F(y))=F_w(H_{\rm source}(y))                       \tag{3}
$$

then holds as a rational-function identity, because a nonzero rational
function has finitely many zeros. Different rows may choose different
words. No regularity of their selection is used. The cross rows show
that either both charts are constant or both are nonconstant. The
hypothesis excludes the former case.

## Poles and degree

Consider the two self rows of $H_0$. An equation
$H_0(F(y))=\lambda H_0(y)+\eta$ with $\lambda\ne0$ makes its finite
set of finite complex poles invariant under $F^{-1}$. For $F(y)=3y/4$
the only possible pole is $0$: every other orbit under multiplication
by $4/3$ is infinite. For $F(y)=(y-2)/4$ the only possible pole is
$-2/3$, for the same reason after translation to that fixed point.
The two points differ. Thus $H_0$ has no finite poles and is a
polynomial. A cross row makes $H_1$ a polynomial of the same degree
$d\geq1$.

The leading coefficients in the $(y-2)/4$ self row give
$3^k/2^\ell=4^{-d}$. Unique factorization forces $k=0$ and $\ell=2d$.
The word therefore has zero translation. Set $z=y+2/3$ in the
polynomial equation. Comparing powers of $z$ in
$P(z/4)=4^{-d}P(z)$ shows that

$$
H_0(y)=a(y+2/3)^d,\qquad a\ne0.                                 \tag{4}
$$

In the $3y/4$ self row the leading slope is $(3/4)^d$. If $d\geq2$,
comparison of coefficients of $y^{d-1}$ in that row and (4) gives

$$
ad\frac23\left(\frac34\right)^{d-1}
=ad\frac23\left(\frac34\right)^d,
$$

which is impossible. The affine target translation is constant and
cannot affect this coefficient. Hence $d=1$.

## Classification of the affine charts

Now $H_0(y)=ay+2a/3$. Its $3y/4$ self row has $k=1$ and $\ell=2$.
The only two words are $10$ and $01$, with translations $1/4$ and
$1/2$. The identity requires translation $a/6$. Consequently

$$
H_0(y)=\frac{A(3y+2)}2,\qquad A\in\{1,2\}.                      \tag{5}
$$

Write $H_1(y)=by+c$. Its odd self row has slope $3/2$, so its word
has length one and is odd. Comparing constants gives $c=b-1$.
With $B=2b$, this is

$$
H_1(y)=\frac{B(y+1)}2-1.                                        \tag{6}
$$

The cross row from $H_0$ to $H_1$ using $(y-2)/4$ requires the word
slope and translation

$$
\lambda=\frac{B}{12A},\qquad \eta=\frac B6-1.                    \tag{7}
$$

The cross row from $H_1$ to $H_0$ using $(3y+1)/2$ has slope
$9A/(2B)$. Multiplying these slopes gives $3/8$. Unique factorization
therefore makes the two word lengths sum to $3$ and their odd counts
sum to $1$. This bounds these clocks without fixing $L$ in advance.

If the word in (7) has no odd step, then $\eta=0$, so $B=6$.
Otherwise its length $\ell$ and odd position $j$ satisfy

$$
1\leq\ell\leq3,\quad 0\leq j<\ell,\qquad
B=\frac{36A}{2^\ell},\quad 2^j=6A-2^\ell.                       \tag{8}
$$

For $A=1$, testing $\ell=1,2,3$ leaves only $(\ell,j)=(2,1)$.
For $A=2$, it leaves only $(3,2)$. Both give $B=9$. Equations
(5)--(6) are exactly the four pairs in the claim. Unused row conditions
cannot add candidates; the next calculation verifies every remaining
pair with actual parities.

## Realization and preservation of the cycle

Each pair has the form

$$
H(y)=T^{\epsilon(y)}h(y),
$$

where $\epsilon(y)$ is independently $0$ or $1$ on even and odd inputs.
The choice $\epsilon=1$ gives $(3y+2)/2$ on even inputs and
$(9y+7)/2$ on odd inputs. All values are positive integers. Define

$$
\ell(y)=\tau(y)+\epsilon(S(y))-\epsilon(y).                      \tag{9}
$$

This lies between $0$ and $3$. Since
$\ell(y)+\epsilon(y)=\tau(y)+\epsilon(S(y))$, the first-return
identity proves $T^{\ell(y)}H(y)=H(S(y))$ using actual forward
iteration. Thus all four candidates satisfy every row, and globally.

Around an $S$-cycle, the $\epsilon$ terms in (9) telescope. The
total number of forward steps is exactly $\sum\tau$, the original
$T$-period. Every sampled value $H(y)$ lies on that same cycle, and
expanding the forward paths traverses the entire cycle, with its same
maximum. This remains true when an individual clock in (9) is zero.
The traversal assertion uses these realizing clocks; it is not an
assertion about every other possible clock choice at a periodic point.
For example, at the fixed point of $S$, a zero clock also realizes the
simulation but does not traverse the two-state $T$-cycle.
Finally, the two lists of chart polynomials intersect only at $3y+2$,
which proves the single-formula conclusion.

The use of infinitely many integer inputs in (3) is essential to this
argument's scope. A condition only on the finitely many states of an
unknown cycle gives no rational-function identity. Nor do the two pole
constraints classify rules with further residue classes or unbounded
clocks. The proof asserts neither an exclusion outside this class nor
an exclusion of positive $S$-cycles.
