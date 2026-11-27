---
name: research/g0_cycles/integral_return_folding/strip_entropy
desc: "Exact abstract strip-language entropy and the limited numerical information of raw context spacing."
tags: []
sources: []
created: 2026-10-27T15:17:26Z
updated: 2026-10-27T15:17:26Z
---

# research/g0_cycles/integral_return_folding/strip_entropy

***

Put theta=log_2 3, alpha=theta-1, beta=2-theta, and D=1+d with
0<d<1. Let p_D(l) count the positive exponent words of length l for
which the path z_j=j theta-A_j, 0<=j<=l, has range less than D.
This is the abstract physical strip language, not the language of a
single ordinary source. Its exact exponential rate in base two is

    h(D)=lim_(l->infinity) log_2(p_D(l))/l
        =d+max(d-alpha,0)log_2(3/4).                 (1)

The proof and the numerical-input consequence below are author-recorded.
They do not bound every folded language or every source-dependent
context construction.

## Exact count and evidence

The [[theory/g0_cycles/L2444_raw_strip_entropy/_index|abstract entropy
formula]] is proved by lifting a path to phi_j+b_j, where
phi_j={t+j theta} and b_j is zero or one. If B positions allow one
and C edges forbid the adjacent pair (0,1), those edges are disjoint
and the exact fixed-phase count is 2^(B-2C)3^C. Uniform rotation
discrepancy supplies the limiting B/l and C/l; phase variation and
coding multiplicity change the count only subexponentially.
The [[theory/g0_cycles/L2444_raw_strip_entropy/_proof|full argument]]
retains strict strip boundaries and all phase patterns.

The finite combinatorics are checked at 400 rational-rotation
instances, including interval endpoints, by an independent two-state
path count. This check does not replace the irrational asymptotic
proof. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/integral_return_folding/evidence/strip_entropy.py
```

## What raw spacing can and cannot conclude

Suppose an ordinary source in a spread band X<=rho m satisfies the
raw strip packing inequality

    K <= p_D(l)(1+(X-m)/(2*3^l))                     (3)

for each context length at which its error allowance is justified.
The harmonic bracket is

    K/(3X+1) < Lambda < K/(3m).                     (4)

If p_D(l)<=C 2^(h l) uniformly and the allowed length includes
l=floor(log_3(X-m))+1, then (3) forces X at least a constant times
K^(theta/h). Equation (4) gives a corresponding upper rational
approximation to theta with exponent theta/h. An entropy limit alone
does not supply a uniform bound at its exact limiting exponent;
any slightly larger exponent is available, with a constant, and a
finite exclusion needs those constants and all remaining periods.

The asymptotic crossing h(D)=theta/2 occurs at

    rho_2=2^(1+theta/(2alpha)-beta).

For any rho>rho_2 with rho<4, choose h_1 between theta/2 and
h(log_2 rho), and put gamma=h_1/theta. Then 1/2<gamma<1 and
p_(log_2 rho)(l)>=c 3^(gamma l) for all l>=1, after decreasing c.
Take infinitely many actual upper convergents A/K of theta, so
0<Lambda<log2/K. For a fixed 1<q<rho, choose an odd m nearest to
K/(3q Lambda) and take X to be the greatest odd integer at most rho m.
Then

    m asymptotic to K/(3q Lambda),    X asymptotic to rho m.

They satisfy (4), and B=X-m is at least a positive constant times K^2.
For all l, split according as 3^l>=B or 3^l<B. In either case,

    3^(gamma l)(1+B/(2*3^l)) >= B^gamma/2.

Hence the right side of (3) exceeds K for all l at sufficiently large
convergents. These are scalar models of the inequalities, not cycles,
whole exponent words, or simultaneous endpoint placements. Every lower
bound on Lambda valid at those actual approximants remains satisfied.
Thus only the raw language cardinality, its upper-envelope packing
constraint, and the harmonic bracket cannot exclude this band.
Larger bands contain one of these sub-bands, so this limited conclusion
also applies when rho>=4 without using formula (1) beyond D<2.

The exponent 17/3 crossing is rho=2^(1+3theta/17), since its entropy
threshold lies below alpha. These exact expressions correspond to
approximately 3.836306920... and 2.427883614..., respectively. A fixed
error inflation such as 385/384 must remain in the effective strip
width until a vanishing error estimate replaces it. No all-period
exclusion up to the latter crossing is supplied here.

This numerical limitation leaves the
[[research/g0_cycles/integral_return_folding/_index|ordinary folding
sketch]], simultaneous inverse cells, source-correlated residues and
folded languages untouched. The
[[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|retained
spread exclusion]] still supplies its stated 12/5 bound; a stronger
finite-effective band is a separate unfinished argument. Rational
sources and the 3x-1 and 5x+1 controls receive no ordinary-cycle
exclusion from the abstract count (1).
