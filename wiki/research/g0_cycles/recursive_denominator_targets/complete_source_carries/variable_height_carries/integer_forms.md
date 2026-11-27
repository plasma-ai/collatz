---
name: research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/integer_forms
desc: "Actual cancellation repairs pair tests, but fixed-window height and adaptive nonvanishing remain separate obligations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/integer_forms

***

The [[research/g0_cycles/recursive_denominator_targets/complete_source_carries/variable_height_carries/_index|whole-source sketch]]
allows a complete-source contradiction as well as a rank-decreasing
target. This page records exact certificate repairs and their remaining
inputs. All statements are author-recorded; the finite witnesses do
not prove uniform selection.

## Comparison with a periodic point

Let an actual ordinary source phase $x$ and a rational periodic
comparison point $z=N(Z)/D(Z)$ share $\alpha$ future exponents of
sum $A_\alpha$ and $\beta$ past exponents. The integer

\[
J=D(Z)x-N(Z)
\]

is divisible by $2^{A_\alpha+1}3^\beta$. To see the extra factor
two, transport through the common future: $3^\alpha J$ is
$2^{A_\alpha}$ times the difference of $D(Z)$ times an odd integer
and an odd rotated numerator. Through the common past, the affine
constants cancel, leaving $3^\beta$ times an integer divided by a
power of two. Since $D(Z)$ is prime to six, both divisibilities hold.
If the exact infinite itineraries differ, $J\ne0$.

A triangle estimate $|J|\le |D(Z)|x+N(Z)$ can demand more shared
context than the comparison period. That is a limitation of the
estimate, not of actual cancellation. With source112222 and
comparison122 at the indicated cuts,

\[
x=221/59,\quad z=23/5,\quad \alpha=1,\quad\beta=2,\quad
J=-252/59,
\]

and $0<|J|<18$, while the triangle expression is $2462/59>18$.
The context length is exactly the comparison period three. The source
is rational; the strict bound would exclude an ordinary realization
of this particular complete word. Thus excess repetition is not
necessary for every such certificate. Also, a logarithmic estimate
derived from $|\rho-1|<2/m$ must retain $-\log(1-2/m)$ on the
$\rho<1$ side; replacing that expression by $2/m$ is not justified.

For two phases of one complete ordinary source, the corresponding
certificate is

\[
x_i-x_j\in2^{A_\alpha+1}3^\beta\mathbb Z.
\]

The [[research/g0_cycles/dyadic_hole_lifting/absolute_contexts|existing absolute-context transport]]
identifies the exact equality

\[
\frac{|x_i-x_j|}{2^{A_\alpha+1}3^\beta}
=\frac{|x_{i+\alpha}-x_{j+\alpha}|}{2\cdot3^{\beta+\alpha}}.
\]

It retains actual real placement; it is not an independent second
congruence. [[theory/g0_cycles/L9077_strong_binary_pair_selector/_index|The strong binary pair obstruction]]
shows that its normalized size hypotheses alone do not select a
submodulus difference.

## Four values repair the fixed pair obstruction

On the exact306-step word of L9077, put

\[
V=x_{40}+x_{51}-x_{49}-x_{266}.
\]

The full literal recursion gives $1/1000<V<1/999$. Ordinary phases
would make $V$ an even integer, so this is a valid exclusion
certificate for that word. It does not come from treating phase
values or pair sums as independent samples.

Indeed all 46665 sums $x_i+x_j$, $i<j$, are distinct. One sufficient
pigeonhole test would take $q$ phases in a real interval of width
$W$ and require $\binom q2-1>W$; then two of their distinct pair
sums would differ by less than two, contradicting odd integrality.
For every $q$ and every consecutive $q$-point interval in the sorted
phase list, this test fails. The best ratio
$(\binom q2-1)/W$ occurs at the first83 phases and is below one.
The evidence regenerates that full finite comparison. This rules out
that sufficient density explanation of the witness, not other
four-value selectors.

Real size is a separate charge. Pull $V$ back to the phase266 anchor
through the literal91-row window containing its support. Exact affine
composition gives $V=\alpha x_{266}+\beta$, with $\alpha<0$.
The interval on which $0<V<1$ has exact endpoints $l,u$ satisfying

\[
113448<l<u<114700<2^{71}.
\]

The checker computes $\alpha,\beta,l,u$ as rational numbers from the
word, rather than assuming a universal real bound. This fixed window
therefore does not supply a certificate at arbitrary actual height.
No external computational floor is used as a premise in this argument.

## An adaptive repair makes the missing nonvanishing exact

Suppose a complete word begins12 and its phases are $x,y,z$. Then

\[
y-x=(x+1)/2,\qquad z-y=(1-3x)/8.
\]

For $r\equiv11\pmod{16}$, let

\[
a=(1-3r)/16,\qquad b=-(r+1)/4.
\]

Both coefficients are integers and direct substitution gives

\[
a(y-x)+b(z-y)=(x-r)/8.
\]

Choose the nearest $r\in11+16\mathbb Z$. Then the absolute value is
below one. Equality with a midpoint would make $x\equiv3\pmod{16}$
an integer, which cannot have the exact exponent prefix12. On L9077's
phase0, $r=9451$ and the coefficients on $x,y,z$ are
$(1772,591,-2363)$, giving a nonzero subunit value.

But every actual ordinary realization of prefix12 has
$x\equiv11\pmod{16}$, so the adaptive choice is $r=x$ and the
form is zero. Conversely, zero makes $x=r$ an integer. For a
complete cyclic word, one integral phase is equivalent to $D\mid N$,
by the full rotation identities. Thus nonvanishing of this particular
adaptive form is equivalent to failure of the whole ordinary admission
condition. It has solved the height problem by leaving exactly that
missing nonvanishing input. It is not an ordinary-source exclusion.

The exact evidence checks arbitrarily scalable ordinary zero examples
$x=11+16j$ with $j=0,1,10,2^{100}$, the native signed control
$(5,7,5)$ for $3x-1$, all native cycles specified in the carry
account, and the word22 unit boundary. A uniform source-conditioned
integer-form method would still need its own nonzero and real-size
selection theorem; the failure of this adaptive choice does not rule
out all such methods.
