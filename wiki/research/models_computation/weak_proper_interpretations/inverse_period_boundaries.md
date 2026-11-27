---
name: research/models_computation/weak_proper_interpretations/inverse_period_boundaries
desc: "Exact failed rigidity shortcuts, the direction of the repaired arguments, and surviving construction interfaces."
tags: []
sources: []
created: 2026-10-27T00:20:00Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/inverse_period_boundaries

***

## Integral comparison replaces unjustified regularity

The common mechanism of [[theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_index|the positive-terminal theorem]],
[[theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_index|the max-plus theorem]] and [[theory/models_computation/weak_proper_interpretations/L5337_signed_quadratic_algebra_obstruction/_index|the quadratic theorem]]
is [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|an actual inverse orbit with an increasingly normal binary period]].
An observable periodic pump cannot have rate larger than the fair-Bernoulli
rate. The rest of each argument is specific to its value class. No
polynomial-growth conclusion is inferred merely from masked orientation.
The theorem statements and proofs are author-recorded, not independently
verified solutions of the boundedness target.

## False intermediate assertions and their repairs

1. A nonzero nonnegative carry sum need not have positive spectral radius.
   Take F=T=2I and every B_c=N=((0,1),(0,0)). All six carry relations are
   exact, but S=3N is nonzero nilpotent. This is not a full certificate:
   the initial and terminal conditions were not imposed. A Perron
   argument must establish observability of the carry action or avoid it.

2. A coordinate with the largest growth order need not dominate its
   descendants' local spectral radius. Take M=((8,1,0),(0,1,4),(0,0,4)),
   F=T=M/2, alpha=e_1, and all carries equal to I. The positive left
   8-eigenvector is (1,1/7,1/7), so every coordinate has order 8^N,
   while the middle local radius 1 reaches radius 4. The repaired AP
   proof chooses the end of a longest critical-component chain. Its
   late-entry bound restricts the graph to ancestors of that component;
   deleting the component from unrelated branches is insufficient.

3. Even-step weakness alone does not remove a joint length/residue phase.
   The regular sequence U(n)=1 when n=2^floor(log_2 n) modulo 3 and zero
   otherwise has U(2n)=U(n). Its unit mass sits in residue 1 at even
   length and residue 2 at odd length. It need not be odd-step weak or
   proper. The repaired theorem obtains flat stationary output from
   every periodic product bound, not from even weakness alone.

4. Properness of a polynomial series need not occur in its highest-degree
   part on every word. For b(n)=w, the value |w| plus the number of
   scattered 01 pairs is uniformly proper. Its degree-two part vanishes
   on 0^N. It fails weakness at 3->5. Thus degree-preserving properness
   cannot be assumed when attempting the still-open critical polynomial
   regime.

5. Nonzero exact carries do not ensure a nonzero carry eigenvalue on the
   observed Perron space. F=diag(2,2), T=diag(3,2), B_c=diag(0,1)
   obey the six equalities. With the observed first coordinate, rho=5,
   every carry vanishes there, and the digit-zero mass is 2/5. Finite
   variation of a profile does not create the missing carry invariance.
   The elementary inverse-period proof needs no measure-rigidity premise.

6. Max-plus missing edges prevent a global lower bound at the maximal
   cycle slope without further reasoning. Let F=diag(1/2,1) in max-plus
   arithmetic and T=((1/2,1),(-infinity,1)), with initial state zero and
   terminal weights zero. The value on 0^N is N/2, while after the first
   1 its remaining digits contribute at slope 1. The value is proper but
   fails 3->5. L5336 obtains a zero-path cylinder, then two return words
   for arbitrary terminal support; it never assumes the global lower
   bound this example contradicts.

7. The purported 5x+1 odd family 2^K(q+1)-1 -> 5^K(q+1)-1 is false.
   At K=2,q=1, the actual trajectory is 7->18->9, not 49. For the odd
   map (5n+1)/2, choose r_K with 3r_K+1=0 modulo 2^K instead. The source
   is n=r_K+2^K q and its image is
   5^K q+(5^K(3r_K+1)/2^K-1)/3.
   These are actual integer segments when q is large enough. They imply
   no divergence statement. The normal-period arguments above explicitly
   use the primitive-root property of 2 modulo powers of 3 and are not
   silently transported to multiplier five.

The nilpotent, phase, coordinate and carry-eigenvalue controls are checked
by L5335's evidence; L5336's evidence checks the sparse control. The
claims' universal proofs identify the repair actually used. None of
these partial algebraic tuples is represented as a full weak certificate.

## Exact structural filters on retained signed pairs

The row-convention transpose of the rational L5317 pair generates the
full 2 by 2 matrix algebra. A basis is I,F,T,FT, of rank four modulo
1000003. Each of the two distinct L5325 pairs generates the full 4 by 4
matrix algebra. A basis of sixteen word products is

    empty,0,1,00,01,10,11,000,001,010,011,100,101,110,111,0001.

The same prime gives full rank. L5337 retains exact matrix inputs and
recomputes these ranks. Consequently no positive definite quadratic
readout on these pairs can give global weakness and properness. This
consequence uses the universal theorem, not the finite rank check alone.
Their six exact carry systems additionally have ranks 12,48,48
modulo the same prime, so each has only the zero carry solution. This
is a fixed-input fact, not an algebra-wide obstruction.
The singular-odd control F=((0,-1),(1,0)), T=diag(1,0) has full algebra
and sum_(j=0)^1 F^j T T^T (F^T)^j=I, testing the suffix-observability
step without assuming T invertible.

## Remaining construction and first tests

The [[theory/models_computation/weak_proper_interpretations/L5339_algebraic_min_plus_infinite_control/_index|clipped algebraic example]]
retains its exact role: compact normalized control need not be finite.
It fails 3->5, and changing its weights cannot evade the
[[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|real min-plus exclusion]].
The [[research/models_computation/weak_proper_interpretations/bounded_defect_and_support|bounded-defect and support note]]
states why the actual terminal configuration must replace the globally
cheapest-component shortcut, and how fixed-suffix comparisons do so.

The counter construction uses a length clock and nonnegative counters with
signed mixed min/max updates. Its
[[research/models_computation/weak_proper_interpretations/counter_construction|exact first tests]]
retain all four actual comparison rows and the required orbit controls. No
counter parameters and invariant sets exist for it:
[[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]]
excludes every floored counter of this format. Reducible quadratic
algebras, semidefinite readouts, general signed linear series, terminal
zeros, and critical-rate polynomial properness remain unclassified at
their stated scope.
