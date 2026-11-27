---
name: research/models_computation/automatic_order_compatibility/statistical_limits/automaton_transfer
title: "Exact failures in the proposed transfer from local digits to matrix ranks"
desc: "Support parity, polynomial coefficients, and one-way transient growth prevent three generic automaton asymptotics."
created: 2026-10-27T08:54:53Z
updated: 2026-10-27T12:10:11Z
---

# Exact failures in the proposed transfer from local digits to matrix ranks

***

A nonnegative integer matrix representation on a word \(u\) has
the form \(f(u)=\lambda M(u)\gamma\). A whole-target argument
would need to transfer
[[research/models_computation/automatic_order_compatibility/statistical_limits/carry_mixing|local digit mixing]]
to the particular scalar observable and to compatible source/image
states. The following author counterexamples show why several
generic transfers are false. They are not themselves Collatz
Lyapunov functions.

## Exponential norm growth does not give scalar growth

Let \(S\) swap two coordinates and use

\[
 M_0=\operatorname{diag}(1,2I_2),\quad
 M_1=\operatorname{diag}(1,2S),\quad
 \lambda=(1,1,0),\quad\gamma=(1,1,0)^t.
\]

For a word of length \(L\),

\[
 f(u)=1+2^L[\,|u|_1\text{ is even}\,].
\]

This is a trimmed representation, positive on every word and with
no zero product. Its matrix norm exponent is \(g=\log2\), but
under fair iid bits half the words have scalar value one. Hence
\(\mathbb E\log f(u)/L\to g/2\), not \(g\).
Fixing bounded end patches does not repair it: any remaining
middle bit makes total parity uniform. The growing component
is strongly connected, but its products are weighted permutations;
there is no positive product supporting a projective-contraction
argument.

Conditioning on a suitable support class repairs this example.
For a Collatz use the missing input is that actual source/image
pairs occupy suitable compatible classes with enough probability
and with the asserted scalar growth. Local windows do not supply it.

## Polynomial coefficients need not concentrate

The function

\[
 h(u)=(L+1)(1+[\,|u|_1\text{ is even}\,])
\]

is also nonnegative integer rational: tensor a length counter with
the two-state parity automaton and add the unconditioned counter.
A uniform word of fixed total parity has exactly uniform joint
law on every proper subset of positions. For \(r<L\) prescribed
positions, every assignment has \(2^{L-r-1}\) completions.
Nevertheless \(h(u)/L\) tends to two or one according to total
parity; under unconditioned fair bits it has both alternatives.
Even exact local and separated-window independence does not
yield a deterministic polynomial leading coefficient.

A zero typical norm exponent also does not imply a uniform
polynomial bound. The integer rational function

\[
 L+1+2^{\text{length of the initial zero run}}
\]

has typical exponent zero and a pointwise linear lower bound,
but is exponential on \(0^L\). Realize it by a state that doubles
until the first one, transfers into a frozen state, and never
restarts, plus an independent length counter.

An even-strict natural rank, if one existed, would bound the
number of even steps and hence have a logarithmic lower bound
in \(n\). That does not repair either counterexample.
An odd-strict rank can vanish at powers of two; adding a constant
one preserves its differences if positivity is needed.

## Acceptance is not compatible repetition

The strict automatic well-founded order with key
\(((n\bmod2),n)\), compared lexicographically, accepts arbitrarily
large expanding odd-to-even pairs with unrestricted bulk digits.
It cannot repeat that finite first-coordinate decrease.
Thus even substantial acceptance of individually typical expanding
pairs does not produce an infinite chain. The order is not claimed
to contain all Collatz edges. The missing step is compatibility
of successive comparisons, with the exact integer divisibility
budget retained.

Likewise a zero exponent need not make the first coordinate of a
lexicographic key typically constant, and complete or lazy
normalization does not classify every finite-control rewrite
strategy. Correct marginal results in two radices give neither
a joint law nor a scalar-growth theorem.

A conditional typical-set contradiction remains valid if a common
concentrating profile is actually proved for both ends of expanding
literal paths. Membership in that rank-specific typical set is
the open input. There is no theorem here that every surviving
rank must explicitly read future parity density.

## Maxima and asymptotic normality need separate premises

For a binary word of length \(L\), the two-run tropical series
\(\max(|u|_0,|u|_1)\) equals \(L/2+|S_L|/2\), where \(S_L\) is the
sum of the corresponding signs. Under fair independent bits,
\(\mathbb E\exp(itS_L/\sqrt L)=(\cos(t/\sqrt L))^L\to\exp(-t^2/2)\).
Thus the centered square-root fluctuation is absolute-normal, not Gaussian.
A generic Gaussian transfer for maxima over runs is false without additional
hypotheses. This example itself has no asserted Collatz descent property.

Finite conditional digit biases do not refute an existential asymptotic
normality hypothesis. A bias at one length can vanish later, and an ensemble
average does not exclude a suitable subfamily. The
[[research/models_computation/automatic_order_compatibility/statistical_limits/carry_mixing|binary carry and ternary interior arguments]]
give local digit information under their stated parity ensembles. In the
ternary case, cutting below the typical odd-count boundary and then using
concentration controls an arbitrarily large fraction of the bulk. It still
does not supply a rank-specific scalar profile or compatible endpoint colours.

An attempted contradiction from typical expanding paths must specify those
profiles, their error bounds, compatible colours and the comparisons that let
successive profile inequalities compose. None follows from local normality
alone. The all-width result
[[theory/models_computation/L7706_fixed_window_coboundary_rigidity/_index|for additive windows]]
uses an exact cycle and coboundary argument and needs no such premise.
For the automatic-relation alternative,
[[theory/models_computation/L7707_automatic_finite_height_cut/_index|finite longest-chain height is sparse]]
under the all-edge hypothesis and the stated least-significant-first
encoding; it cannot be assumed to give a natural-valued
rank on every input.

## Tests and surviving obligations

The [[research/models_computation/automatic_order_compatibility/ternary_evidence/_index|exact replay]]
checks total-parity conditioning at length ten on all subsets
of sizes one, two, three and nine; the counting proof above
covers every length. A retained finite-state probe enumerates
actual length-\(k\) cylinder pairs
\(n=2^k+r,\ y=3^a+c_r\), weighted by \(3^a/4^k\), for
\(k=4,8,12,16,20\). These weights are exactly Bernoulli
parameter \(3/4\) in parity coordinates. Its finite counts,
including parity and residue-seven observables, neither refute
nor prove a limiting finite-state mixing theorem.

The status is therefore specific: the three generic asymptotics
above are false; versions using additional consequences of all
Lyapunov inequalities remain open. The finite-state source/image
repair, lexicographic transfer, lazy scalar transfer and arbitrary
strategy classification are unproved here. General binary or
ternary matrix ranks and arbitrary synchronous comparisons
remain outside the established obstructions.
