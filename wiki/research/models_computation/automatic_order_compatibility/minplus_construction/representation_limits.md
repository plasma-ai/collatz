---
name: research/models_computation/automatic_order_compatibility/minplus_construction/representation_limits
title: "Limits of scalar conservation and block-shadow shortcuts"
desc: "Exact counterexamples separate scalar conservation, later lexicographic coordinates, automatic orders and literal block tails."
tags: []
sources: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# Limits of scalar conservation and block-shadow shortcuts

These author-recorded arguments delimit shortcuts to the
[[research/models_computation/automatic_order_compatibility/minplus_construction/_index|global comparison construction]].
They do not retire sequential ranks or arbitrary synchronous comparisons.
The local [evidence](evidence/_index.md) reconstructs the numerical
counterexamples, all literal block calibrations and the controls.

## Scalar conservation does not iterate through a lexicographic tuple

For a faithful least-significant-first binary source/target machine, let \(g\) be one scalar
transition difference and include the bounded canonical completion costs.
If every sufficiently large complete integer path has nonnegative scalar
cost, every reachable pumpable cycle has nonnegative cost. A negative
cycle repeated between a fixed prefix and canonical ending would violate
the complete inequality. For the shortcut maps with odd multiplier and
odd offset, binary Haar measure is preserved: on even inputs the quotient
is uniform, and on odd inputs the output is an odd affine function of a
uniform quotient.

This gives zero weighted average scalar drift across reachable bottom
components. Each component has positive entrance probability and positive
stationary flow on all its edges. Decomposing that circulation into cycles
shows its drift is nonnegative, hence zero. Shortest-path potentials make
all its edge costs nonnegative; zero mean with full support then makes
each reduced edge cost zero. Thus the scalar difference is a coboundary
on each such bottom component. This is a first-coordinate constraint.

The step needed to apply this argument to every later coordinate is false:

\[
(1,-K)>_{\rm lex}0\quad\text{for every }K,
\qquad (0,-1)<_{\rm lex}0.
\]

A complete path can retain a positive boundary coordinate that masks a
negative later-coordinate cycle forever. A concrete natural sequential
example is halving \(H(n)=\lfloor n/2\rfloor\), halted at one, with

\[
F(n)=(\operatorname{bitlength}(n),
       (n\bmod2)\operatorname{bitlength}(n)).
\]

In a least-significant-first presentation the first bit selects the second
coordinate's per-digit cost. Both coordinates are finite nonnegative
sequential series. The first decreases on every edge; at
\(n=2(2^k-1)\), the complete difference is \((1,-k)\).
Halving preserves binary Haar measure too. Thus these premises do not
force the later bulk coordinate to vanish.

The valid repair is to restrict later coordinates to **complete paths
on which all earlier differences are zero**, as in
[[theory/models_computation/L7708_finite_lexicographic_path_synthesis/_index|the exact residual-path criterion]].
That restricted language need not carry the uniform input distribution.
There is no inherited Haar conservation equation on it. A full
Collatz-specific sequential exclusion remains unproved here.

## Native ternary scalar flow: the required component argument

The scalar argument has a native ternary formulation. Let \(\mu_G\)
be the stationary uniform-digit scalar mean in a bottom component of the
word machine. In a recurrent source/quotient component the source and
quotient projections are fixed bottom components \(G,H\). The division
carry is uniform on two values. For a length-\(K\) block, the mapping

\[
(c,m)\longmapsto
\left(\left\lfloor(c3^K+m)/2\right\rfloor,
                     (c3^K+m)\bmod2\right)
\]

is a bijection from \(\{0,1\}\times\{0,\ldots,3^K-1\}\) to
\(\{0,\ldots,3^K-1\}\times\{0,1\}\). The quotient block is
uniform. It may be correlated with its starting machine state, but the
uniform infinite-word mean holds outside one common null set for the
finitely many possible starting states. Therefore the component's scalar
mean difference is \(\mu_G-\mu_H\).

To compare components, use basins of **infinite** normalized ternary
significands, not basins decided at one common finite prefix length.
Let \(I_G\subset[1,3)\) be the almost-everywhere basin of \(G\),
under logarithmic measure \(dz/(z\log3)\). The normalized halving map
is \(h(z)=3z/2\) for \(z<2\) and \(h(z)=z/2\) for \(z\geq2\).
In logarithmic coordinates it is a circle rotation and preserves measure.
The finite matrix
\(p_{GH}=\operatorname{measure}(I_G\cap h^{-1}I_H)\)
has equal row and column sums. Every reachable recurrent joint component
has positive flow on its projected edge, since a finite canonical cylinder
reaches it. Every positive edge of a finite balanced flow lies on a
directed cycle. Scalar pumping gives \(\mu_G\geq\mu_H\) on those
edges, so each cycle forces equality. The full-support circulation argument
then gives the scalar coboundary conclusion. A nonzero final trit can be
appended to any pumped middle word, and the odd appended digit contributes
only a bounded completion term.

This is an author-recorded scalar argument. It provides no conservation
law for every subsequent lexicographic coordinate, and no scalar
classification of arbitrary ordinary or sparse matrix products. The signed
native boundary appends one; the quinary argument uses base five and
appends three. Neither control can be tested by silently reusing the
ternary append-two boundary.

## Literal exchange and the correct binary tail

For an expanding literal parity block write
\(f(n)=(An+C)/B\), with \(A=3^k>B=2^\ell\), and
\(\rho=C/(B-A)=-a<0\). Its denominator is coprime to both two and
three. Choose integer \(h\geq1\) and \(M\) such that
\((2^M-1)a\) is integral. For \(t\ell\leq M\), set

\[
x=2^M(h+a)-a,\qquad
y=3^{kt}2^{M-t\ell}(h+a)-a.
\]

The congruence \(x\equiv\rho\pmod{2^M}\) realizes the repeated
literal block. Final divisibility recovers every earlier parity guard.
Moreover \(x>2^M\) and \(T(n)\geq n/2\), so no source before
the stated endpoint reaches the halt. Thus \(y=T^{t\ell}(x)\) is
one ordinary integer's actual endpoint, and
\(y\equiv\rho\pmod{2^{M-t\ell}}\) and modulo \(3^{kt}\).

Put \(j=M-t\ell\), let \(r\) be the representative of \(\rho\)
modulo \(2^j\) in \([0,2^j)\), and set \(c_j=(a+r)/2^j\).
After removing the common low \(j\) bits, the exact tails are

\[
X=2^{t\ell}(h+a)-c_j,\qquad
Y=3^{kt}(h+a)-c_j.
\]

Replacing \(c_j\) by \(a\) is false. For \(\rho=-5\), \(h=1\),
\(t=3\), \(\ell=3\), \(k=2\), \(j=8\), the actual pair is
786427 to 1119739, the common residue is 251, and the tails are 3071
and 4373; the incorrect target tail is 4369. A bounded additive change
also need not change a digit statistic by a bounded amount:
the binary popcounts of \(2^M\) and \(2^M-1\) differ by \(M-1\).
No uniform digit-error bound follows from a bounded numeric correction.

## Tested shadows, run statistics and automatic scope

The six exact centres from the literal words
\(1,110,1101,11101,1110110,011\) are
\(-1,-5,-23/11,-73/49,-251/115,-10\). The key
\((\max_\rho v_2(n-\rho),n)\) pays all 18 tested repeated-block
exchange pairs but fails 4775 of the 9999 edges with \(2\leq n\leq10000\),
including 4 to 2 and 5 to 8. Lexicographically listing all six depths
and then \(n\) fails 3750 of those edges, including 2 to 1. These are
well-founded comparisons with failed edge inclusion, not global barriers.

The longest ternary two-run fails strict descent at 4 to 2. Its complement
within word length increases from one to two at the nonterminal edge
7 to 11. With the terminal override, strict descent still fails there.
For even \(N\geq6\), the literal all-odd chain from
\(2^{N+1}-1\) to \(2\cdot3^N-1\) has an endpoint with at least
\(N\) trailing twos, while the source has fewer than \(N\) ternary
digits. This defeats a uniform run-shortening premise. The exact coupled
linear feature failures are filed as
[[theory/models_computation/L7711_run_and_budget_feature_balances/_index|positive feature balances]].

Finally, the ordinary numerical order is a synchronous well-founded
order with longest-chain height \(n-1\), exponential in word length.
A fixed finite natural additive word-weight tuple has each coordinate
\(O(\text{word length})\), hence only polynomially many values on
words of length at most \(L\). It cannot strictly order the exponentially
many integers in that range. Thus automatic well-founded order does not
generically reduce to that rank class. No higher-ordinal classification
or all-automatic obstruction follows. Proposed joint digit-profile,
normality and phase-compatibility hypotheses also remain unproved and
unused: finite digit averages do not settle their asymptotic quantifiers.
