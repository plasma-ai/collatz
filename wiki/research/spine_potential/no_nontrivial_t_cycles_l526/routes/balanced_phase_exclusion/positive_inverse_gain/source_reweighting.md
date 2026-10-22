---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/source_reweighting
desc: |
  Copying an unchanged inverse word into a sibling branch has a
  doubly exponential depth cost. Superlinear exponential transforms
  of the complete Green potential have divergent rows above an
  explicit threshold. Neither test decides the occupation rate.
tags: []
sources: []
created: 2026-10-21T15:39:19Z
updated: 2026-10-21T15:39:19Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/source_reweighting

***

These are two attempts to supply the complete positive integer
inverse rate in the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|L526
sketch]]. The first tries to create complementary Green mass by a
literal injection. The second tries a root dependence outside the
polynomial envelope of L939. Both retain actual integer branches.
The deductions are Plasma AI author work at tier 0; neither is a
failure theorem for the full occupation method.

## Copying a whole source word

Fix a positive odd root $n$ with $3\nmid n$, an admissible exponent
$a$, and its child $z_0=R_a(n)$. The other children with the same
exponent parity are

\[
 z_k=R_{a+2k}(n),\qquad
 z_k-z_0=\frac{2^a n(4^k-1)}3\quad(k\ge1).             \tag{1}
\]

Suppose an actual inverse word of length $m$ starts at $z_0$.
Write its endpoint as $(2^A z_0-C)/3^m$. The identical word is
integral starting at $z_k$ if and only if $3^m\mid z_k-z_0$.
Necessity follows at its endpoint since $2^A$ is a unit modulo
$3^m$. Sufficiency holds at every prefix of the same word;
positivity and oddness are preserved since $z_k>z_0$ and every
exponent is positive.

The elementary identity

\[
 v_3(4^k-1)=1+v_3(k)
\]

therefore makes the condition precisely $3^m\mid k$. To see the
identity, factor out the power of three in $k$. Cubing a number
congruent to one modulo three raises the valuation of its
difference from one by exactly one, because
$v_3(x^2+x+1)=1$. A remaining exponent prime to three adds no
valuation, by the geometric sum modulo three.

The cheapest nontrivial same-word copy consequently uses $k=3^m$.
All subsequent exponents are unchanged, so the ratio of its
complete $T_s$ path weight to the original path weight is

\[
 4^{-s3^m}.                                          \tag{2}
\]

**Post-mortem.** This direct injection copies every word, but its
guaranteed credit vanishes doubly exponentially in its length.
It cannot by itself turn an arbitrary concentration in long
source words into a depth-independent lower bound on complementary
mass. This does not exclude useful short-word copies, aggregation
by a different injection, or replacement by different words.
The missing improvement would have to change the word while
retaining positive integer incidence and a controlled weight cost.
An equality of residue-class masses does not provide that change.

The evidence constructs actual words through depth six at root
$200009$, copies each at $k=3^m$, and checks that the preceding
shift $k=3^m-1$ fails the endpoint congruence. The all-depth result
is the valuation argument, not this finite replay.

## Exponential transforms of the complete Green potential

Let $s>1$ and let $V_s=\sum_{m\ge0}T_s^m1$, finite at every
positive odd root by
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902]].
Consider a proposed non-polynomial weight

\[
 W(n)=\exp\bigl(\lambda V_s(n)^\gamma\bigr),
 \qquad\lambda>0,\quad\gamma>0.                       \tag{3}
\]

If

\[
 (3/2)^{s\gamma}>3,                                  \tag{4}
\]

then $T_uW(n)=\infty$ for every $u>0$ and every positive odd
$n$ prime to three. Thus in this range the attempt fails before
a drift ratio can be defined.

For the proof, fix such an $n$. The element two generates the
units modulo $3^{t+1}$, with order $2\cdot3^t$. This follows
inductively from $v_3(2^{2\cdot3^j}-1)=j+1$ and the unit group's
size $2\cdot3^t$: its order attains that size. Hence there is
$1\le a_t\le2\cdot3^t$ with

\[
 2^{a_t}n\equiv-2\pmod{3^{t+1}}.
\]

Set $z_t=(2^{a_t}n-1)/3$. It is a positive odd child, and
$3^t\mid z_t+1$. It has $t$ consecutive actual exponent-one
inverse steps, ending at $2^t(z_t+1)/3^t-1>0$. Their one path
alone gives

\[
 V_s(z_t)\ge(3/2)^{st}.
\]

The corresponding term of $T_uW(n)$ has logarithm at least

\[
 u\log3-2u3^t\log2+\lambda(3/2)^{s\gamma t},           \tag{5}
\]

which tends to positive infinity under (4). Also $a_t\to\infty$:
for any bounded collection of exponents, the positive integers
$2^a n+2$ have bounded three-adic valuations. Thus terms along
distinct, arbitrarily large exponents do not tend to zero, proving
divergence of the full row.

For example, $s=3/2$ and $\gamma=2$ give
$(3/2)^{s\gamma}=27/8>3$, for every $\lambda,u>0$.
The evidence replays the modularly chosen children and their
positive exponent-one spines at $n=200003$ for $1\le t\le8$.
The unbounded conclusion uses (5), including its exponent bound.

**Post-mortem.** Exponentiating a power of the Green potential
penalizes concentrated chains at their roots, but very large
exponents can enter another long chain in a single step. Its
exponential reward then outruns the geometric branch weight.
Removing finitely many roots does not fix the divergence, which
holds at every unit root. This test excludes exactly the range
(4); it makes no assertion of convergence or adequate drift in
the complementary range.

For the replacement $s\gamma\le\log3/\log(3/2)$, even row
convergence is unpaid. A sufficient estimate would be, at each
fixed $n$,

\[
 V_s(R_a(n))^\gamma\le ba+B(n),\qquad
 \lambda b<u\log2,                                  \tag{6}
\]

for all admissible $a$. The known identity
$\sum_a(3/2^a)^sV_s(R_a(n))=V_s(n)-1<\infty$ does not give
(6) or exponential integrability. For instance the auxiliary
sequence $v_a=2^{sa/2}$ has a finite geometrically weighted
first moment and divergent geometrically weighted
$\exp(\lambda v_a^\gamma)$ moment for every $\gamma>0$.
This sequence is not asserted to be a Collatz Green sequence.
It identifies the exact missing implication in trying to deduce
row convergence from L902 alone. A construction in this remaining
range must first bound the actual Green values along the positive
progression $R_a(n)$, and must then prove the complete occupation
or drift estimate; neither step is held.
