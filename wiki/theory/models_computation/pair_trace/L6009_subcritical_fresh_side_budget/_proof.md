---
name: theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_proof
desc: "Disjoint side basins, rare maximizing heads, and orbit-state compression prove a subcritical clock budget."
tags: []
sources: []
created: 2026-10-26T10:34:14Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L6009_subcritical_fresh_side_budget/_proof

***

Use the notation and side predecessors of
[[theory/models_computation/pair_trace/L6008_inverse_clock_calculus/_index|L6008]].
Write \(L_s=x_s/A_s\). Positive affine carry makes \(L_s\) increasing;
the hypothesis gives \(L_s\leq L<\infty\).
In fact L6000 implies this finiteness for every nonrepeating infinite
positive orbit: the factors in \(L_s/n\) are
\(1+1/(3x_j)\) at odd inputs, and their logarithms have a uniformly
bounded sum.

## Disjoint actual sources

For each existing side predecessor \(z_s\), choose a positive source
\(y_s\) and a word of length \(m_s\) attaining \(\kappa(z_s)\).
Append its last edge from \(z_s\) to \(x_{s+1}\). Its clock relative
to \(A_{s+1}\) is exactly \(\beta_s\), so the affine equation gives

\[
 \beta_s y_s\leq L_{s+1}\leq L.                         \tag{1}
\]

No side predecessor lies on the nonrepeating backbone. If
\(z_s=x_j\), then \(x_{j+1}=x_{s+1}\) forces \(j=s\), contrary
to the definition of a side. Any orbit reaching \(z_s\) therefore
has its first backbone entrance at \(x_{s+1}\). It cannot also
reach another side \(z_t\): after its first entrance it follows the
backbone forever. Thus the entire predecessor basins of different
sides are disjoint, and the chosen \(y_s\) are distinct positive integers.

Already (1) implies \(\beta_s\leq L\),
\(\#\{s:\beta_s\geq\epsilon\}\leq\lfloor L/\epsilon\rfloor\),
and \(\sum_s\beta_s^p\leq L^p\zeta(p)\) for \(p>1\).
The improvement below uses the maximizing-prefix constraint.
Nonrepetition of the whole infinite backbone is essential to this
disjointness statement; a merely nonrepeating initial segment can
later enter a cycle through one of its sides.

## Long maximizing words

Put \(\alpha=999/1000\). If \(\epsilon>L\), the desired count is zero.
Otherwise set

\[
 X=L/\epsilon\geq1,\qquad
 k=\left\lfloor\frac{\log_2 X}{25}\right\rfloor.
\]

Every counted side has \(y_s\leq X\). For a maximizing word of length
at least \(k\), L6008 says its first \(k\) symbols have multiplier
at least one. If \(k>0\) and that prefix has \(a\) odd inputs, then

\[
 3^a\geq2^k,\qquad a\geq k\log_3 2>3k/5.
\]

The parity bijection from positive integer residues modulo \(2^k\)
and the binomial bound in L6000 give at most \(2^{39k/40}\)
eligible residue classes. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The relevant integer certificates are

\[
 5^{40}<2^{55}3^{24},\qquad 3^{24}<2^{39}.
\]

For \(k=0\) there is one residue class, with no prefix restriction.
Since \(2^k\leq X\), each class contains at most
\(X/2^k+1\leq2X/2^k\) positive integers at most \(X\).
Distinctness of the \(y_s\) bounds the number of long words by

\[
 2X\,2^{-k/40}
 \leq 2^{1+1/40}X^{999/1000}
 <4X^\alpha.                                           \tag{2}
\]

This counts actual sources once each, however many words or endpoints
one might formally associate to a residue.

## Short maximizing words

If \(m_s<k\), the attained clock is bounded by

\[
 \kappa(z_s)\leq(3/2)^{m_s}\leq(3/2)^k
 \leq X^{3/125}.
\]

Here \((3/2)^5<2^3\), equivalently \(3^5<2^8\), proves the last
exponent comparison. The side formulas and \(1/A_s=L_s/x_s\)
give in both side cases

\[
 \beta_s\leq\frac{3\kappa(z_s)L}{x_s}.
\]

Consequently a counted short word forces

\[
 x_s\leq3X\kappa(z_s)\leq3X^{128/125}.
\]

L6000, applied to arbitrary finite prefixes and then increasing their
length, bounds the number of backbone states at most \(Y\geq1\)
by \(4(2Y)^{39/40}\). Thus the number of these short words is at most

\[
 4\bigl(6X^{128/125}\bigr)^{39/40}
 <24X^{624/625}
 \leq24X^\alpha,                                       \tag{3}
\]

using \((128/125)(39/40)=624/625<999/1000\).
There are no short words when \(k=0\), which is consistent with (3).
Adding (2) and (3) proves the advertised, slightly rounded bound

\[
 N(\epsilon):=\#\{s:\beta_s\geq\epsilon\}
 \leq32(L/\epsilon)^\alpha.                            \tag{4}
\]

The long/short split partitions all attaining words. It imposes no
global bound on length or count.

## Moments and limitations

Since \(0\leq\beta_s\leq L\), nonnegative layer-cake integration yields,
for every \(p>\alpha\),

\[
 \sum_s\beta_s^p
 =p\int_0^L\epsilon^{p-1}N(\epsilon)\,d\epsilon
 \leq \frac{32p}{p-\alpha}L^p.
\]

Using either strict or non-strict level sets changes the integrand at
only countably many values, so it does not affect the identity.
At \(p=1\) the constant is \(32000\); at \(p=1999/2000\) it is
\(63968<2^{16}\).

Both integrality uses are necessary: distinct maximizing positive
sources are counted in their binary residue classes in (2), and
the states of one actual positive orbit are counted in (3).
A density of formal words supplies neither.

For \(3x-1\), L6008's finite inverse maximum fails on the positive
\(5,7,10\) cycle. For \(5x+1\), the condition
\(5^a\geq2^k\) is not a rare upper-half binomial event.
At \(k=40\) its number of words already exceeds \(2^{39}\),
contradicting the bound needed in (2). L6000's compression proof also
does not extend with multiplier five. The argument therefore makes no
corresponding claim for either control.

Finally, (4) is an upper bound. It neither constructs a new side arrival
nor excludes a cycle, and it is not an estimate of the signed annular
energy in the pair-trace problem.
