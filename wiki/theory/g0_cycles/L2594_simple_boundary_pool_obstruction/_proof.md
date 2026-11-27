---
name: theory/g0_cycles/L2594_simple_boundary_pool_obstruction/_proof
desc: Exhaustive neighboring-level slope extrema, a compact rational closure, and an explicit weighted inward derivative.
tags: []
sources: []
created: 2026-10-27T16:42:13Z
updated: 2026-10-27T16:42:13Z
---

# theory/g0_cycles/L2594_simple_boundary_pool_obstruction/_proof

***

Write the ordinary prefix values as a_i=alpha_i*31+beta_i,
0<=i<=37, with alpha_i=3^i/2^(e_0+...+e_(i-1)). Its endpoint
is a_37=53. Equal incoming histograms give equal sum residues modulo
three, since y_i=2^(-e_(i-1)) modulo three. Equal outgoing histograms
give equal sum residues modulo 2^(s+1), where s is the least outgoing
exponent: a row with odd successor gives
y_i=(2^e_i-1)/3 modulo 2^(e_i+1). Combining these congruences
gives divisibility by M=3*2^(s+1) on ordinary integer realizations.

Thus every cut in the statement has affine form

    F(x)=A*(x-31)+k*M,       k in Z.

For any finite pool of such forms, choose eta>0 with
|A|*eta<M/2 for every nonconstant form. If 0<epsilon<eta,
|F(31+epsilon)|<M exactly when k=0 or |k|=1 and k*A<0.
Indeed, a zero level stays inside, a boundary level enters exactly
with inward derivative, and levels with |k|>=2 stay outside.

The exact finite computation groups every subset of sizes one through
three among phases 1,...,36 by its cardinality and the two separate
histograms, then by its ordinary sum. In each level it retains the
least and greatest slope. Between levels v and v+M, a negative
difference slope exists exactly when the least slope of the upper
level is below the greatest slope of the lower level. Common support
may be cancelled; the reduced cut is also in the enumerated domain.

The complete computation gives 7806 subsets, 5538 levels, 1308 levels
with more than one subset, and 2296 pairs of adjacent levels. None
has a negative difference slope; all 2296 have a positive difference
slope. This is an exhaustive extrema calculation, not a sample of
pairs. Its retained inputs and code are in the shared evidence.

Let T be the sum of the three largest alpha_i for 1<=i<=36. Every
subset slope lies in [0,T], so every difference slope has absolute
value at most T. The exact bound is

    eta=6/T=4398046511104/168610433279157.

All moduli are at least twelve. It follows that throughout
31<x<31+eta, only ordinary zero levels can be certified. Every
nonempty simple difference has nonzero slope: after clearing the
dyadic denominators, its last support has the unique odd term.
Thus each of these certified forms has unique zero 31.

For closure, write u=alpha_37 and beta=beta_37. An exponent-one
run of length r maps z to (3/2)^r*(z+1)-1. Appending one exponent b
therefore closes at

    lambda=3^(r+1)/2^(r+b),
    x=[lambda*(beta+1)-2/2^b]/[1-lambda*u].

At r=9482,b=5549 exact arithmetic gives lambda*u<1 and
31<x<31+eta. The reduced denominator has 15086 bits. Every prefix
value exceeds one, the exponent-one tail increases, and the last row
closes exactly. Its last exponent is unique, so the word is primitive;
the dimensions are K=9520,E=15089 with gcd one. These checks use
the displayed formula, not a rounded value of x or a stored long tail.

For the repair let H=y_12-y_17 and let C be as in the statement.
The two incidence histograms match separately for each, and their
modulus is twelve. At x=31, C=0 and H=12. Their slopes are

    A=6732582233192751/144115188075855872,
    B=6908733/16777216.

Hence G=H-9*C has slope
-1247675515142823/144115188075855872. On the reconstructed
source, the evidence checks 0<C<12 and 0<G<12 exactly. They obey

    A*G-(B-9*A)*C=12*A>0.

Their affine equations are therefore independent. Integer
multiplicities preserve both incidence congruences, so these two
strict certificates cannot hold on an integer source.
