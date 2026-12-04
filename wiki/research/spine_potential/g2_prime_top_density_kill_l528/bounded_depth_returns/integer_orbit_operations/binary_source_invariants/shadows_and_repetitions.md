---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/binary_source_invariants/shadows_and_repetitions
title: "Exact shadows, repetition prices and their scope"
desc: "An improved two-sided real shadow and repetition exclusions leave the aperiodic fixed-source obligation open."
tags: []
sources: []
created: 2026-10-28T19:15:00Z
updated: 2026-10-28T19:15:00Z
---

# Exact shadows, repetition prices and their scope

***

Use p=243,q=128,R=115,rho=p/q,lambda=q/p,
alpha=251/115,beta=287/115. All results here are author-recorded.
The main [fixed-source sketch](_index.md) remains open.

## The real shadow retains an integer lattice

GE_bin is equivalent to nonexistence of xi>0 satisfying

~~~text
xi*rho^k in 128Z+{39,91}+[alpha,beta] for all k>=0.
~~~

For an actual source n, take xi=n+sum b_j q^j/p^(j+1), the real
series with the same address. Its shifted tails lie in [alpha,beta].
Conversely, beta-alpha=36/115<1 gives a unique integer x_k at each
window. Its residue is 39 or 91 modulo128, and

~~~text
q x_(k+1)-p x_k in [24257/115,37613/115].
~~~

The prescribed residues allow only deposits 251 or 287 in that
interval. Also x_0> -beta and its allowed residue imply x_0>=39.
Thus the endpoints form one positive ordinary block orbit. The
integer lattice, not real expansion alone, gives this equivalence.

At interior cuts put C=(115/36)xi and phi_k=C rho^k-z_k in [0,1].
Then M_k=(z_k+e_k)/q is integral and

~~~text
(C/q)rho^k-M_k=(phi_k-e_k)/q in [-1/p,1/p].
~~~

This follows from phi_k=(R/p)e_k+lambda phi_(k+1).
The explicit scalar 115/4608 multiplying xi therefore has a
two-sided error interval of width 2/243, less than 1/115. It
refutes any claimed optimum 1/115 over scalar constructions.
The width is still twice 1/243; neither sign may be discarded.
Occurrences of e patterns 011 and 100 force opposite errors
separated by at least

~~~text
2*(1-lambda^2)/p=85330/14348907 > 1/p.
~~~

If both patterns recur arbitrarily late, this scalar cannot fit an
eventual arc of width 1/p. The comparison with the published small-arc
theorems, whose proofs are not imported here, is recorded in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/rational_base_paths/sources|source applicability analysis]].

## A scoped independent-flip obstruction

For nonzero r in Z[1/6] define c_j=36r q^j/p^(j+1), j in Z.
Let phi_j be its centered 3-adic fractional part: phi_j has a
power-of-three denominator, lies in [-1/2,1/2], and c_j-phi_j
is integral at three. These properties specify it uniquely here.
The sequence vanishes far enough to the left and has a summable
nonzero right tail.

Consider only a proposed full-symbolic shadow whose independent
letter flips have circle increments phi_j. If its full range lies
in an arc of width w<1/2, every finite flip cube has uniquely lifted
increments, and its oscillation is the sum of their absolute values.
Consequently sum_j|phi_j|<=w.

This profile cannot have w<=1/p. Let j_0 be the first index with
c_j 2-adically integral. For j>=j_0 write c_j=N_j+phi_j with
integer N_j. The recurrence p c_(j+1)=q c_j gives
p phi_(j+1)-q phi_j integral. Its absolute value is less than one:
use p sum|phi|<=1 and the nonzero remaining tail. Hence it is zero.
As N_j is zero for all sufficiently large j, the homogeneous
recurrence makes every N_j zero for j>=j_0. The right tail sum is
therefore p|c_(j_0)|/R. At j_0-1 the nonzero binary fractional
part has denominator at most q, so

~~~text
|phi_(j_0-1)| >= 1/q-(p/q)|c_(j_0)|.
sum_j |phi_j| >= 1/q+p|c_(j_0)|(1/R-1/q) > 1/q > 1/p.
~~~

This is a theorem about the stated independent-flip profile. Applying
it to a particular source-dependent shadow requires that profile and
full range to be available on the actual address. It is not a theorem
that every rational scalar on every ordinary orbit has a wide arc,
nor a classification of all linear, nonlinear or multipoint methods.
A nonconstant modular walk at an additional prime alone does not
establish such a theorem.

## Repetition price and low-complexity addresses

For two distinct forward tails at s<t with common prefix length ell,

~~~text
v2(x_t-x_s)=7ell+2.
~~~

At the first differing block the residues differ by 52, of valuation
two; pulling back each equal block adds seven. The difference is a
nonzero ordinary integer because the positive path strictly grows.
For P equal past blocks preceded by a differing block, with both
cuts past their initial block, the analogous formula is
v3(x_t-x_s)=5P+2: the unequal deposits differ by 36 and both earlier
interior integers agree modulo36, after which each common block
adds five. These formulas retain the same original source.

Since x_t<(n+beta)rho^t, every period-v factor of length L>=v
starting at a has bounded score

~~~text
7L-log_2(p)*v-log_2(rho)*a.
~~~

Indeed it gives at least L-v common future blocks at a and a+v,
and the preceding divisibility bounds their positive difference.
Thus arbitrarily long prefix squares are impossible. So are squares
of period v tending to infinity with start a<3v: their score is at
least (7-4log_2(rho))v, whose coefficient is positive.

This excludes subshift words of primitive uniform substitutions on
a binary alphabet, of length m>=2. At scale m^j any such word,
after fewer than m^j initial letters, is an image of a binary
preimage word. To see the decomposition without recognizability,
take progressively longer factors in substitution iterates, choose
a constant boundary residue modulo m^j, and take a convergent
subsequence of the finite preimages. Every binary word of length
four contains a square of period one or two starting by position
two. Its image has period at least m^j and starts before three
times that period. The resulting scores are unbounded. This says
nothing about arbitrary codings of larger-alphabet substitutions.

If P(m) is the address's factor complexity, among the first P(m)+1
starts two length-m blocks agree. Their endpoints differ by a
nonzero multiple of q^m, but their difference is less than
(n+beta)rho^P(m). Consequently

~~~text
liminf_(m to infinity) P(m)/m >= log(q)/log(rho).
~~~

The right side exceeds seven, so Sturmian complexity m+1 is
impossible. This directly recovers the applicable mechanism of
Dubickas's Theorem 3, without assuming all Sturmian words start
with arbitrarily long squares.

## Why these necessary conditions leave a real gap

Formal binary words with bounded repetition score and every finite
factor recurrently do exist. Under independent fair bits, a fixed
period-v factor of length v+d has probability 2^(-d). Put
theta=rho^(-1/7). A union bound over starting position a>=0 and
period v>=1, using the shortest d giving score at least A, yields

~~~text
Prob(score supremum >= A) <= 2^(-A/7)*theta/(1-theta)^2,  A>=0.
~~~

The supremum is finite almost surely, while every finite factor
recurs almost surely. These are formal controls, not ordinary
sources. They defeat universal word restrictions inferred from the
score alone. They do not refute an arithmetic ordinary-source theorem.

Periodic rational approximation with the usual S-adic coordinate
forms gives the same price: dyadic precision 7(a+L) competes with
height proportional to p^(a+v). For a rational target n the integer
separation is simply 2^precision<=|nQ-P| when the numerator is
nonzero. No extra place of smallness is supplied by a positive n
and negative periodic approximants. This diagnoses that form choice,
not every possible Subspace Theorem application.

Finally, swapping M0 and M1 sends the 2-adic source N to
-N-538/115. It takes every integer to a noninteger rational.
An invariant using the ordinary lattice need not exclude those
rationals. Neither the swap nor pairwise valuation identities are
an exhaustion theorem for arithmetic methods. The surviving question
is still the [all-depth same-source obstruction](_index.md).
