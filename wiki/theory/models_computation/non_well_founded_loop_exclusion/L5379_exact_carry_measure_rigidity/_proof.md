---
name: theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity/_proof
desc: "Row-valued subdivision, a positive-entropy label measure, and published rigidity determine every mixed-cylinder weight."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity/_proof

Put S=F+T and V=A+B+C. Let rho be the Perron root of S and
choose positive Perron vectors l,v with lv=1. Exact carries give VS=SV. Simplicity of
the Perron eigenvalue gives Vv=eta v and lV=eta l. Because V is
nonzero and nonnegative and v>0, Vv is nonzero, so eta>0.
In particular V has positive row sums. No individual ternary
row-sum hypothesis is used below. Let D=diag(v), and set

    X0=D^(-1) F D/rho, X1=D^(-1) T D/rho,
    Y0=D^(-1) A D/eta, Y1=D^(-1) B D/eta,
    Y2=D^(-1) C D/eta, pi=lD.

The sums X0+X1 and Y0+Y1+Y2 are row stochastic and have the common
positive stationary row pi, with pi*1=1. For a ROW of measures mu,
whose component masses are pi, define

    L2(mu)=sum_b (s_b)_*mu X_b, s_b(x)=(x+b)/2,
    L3(mu)=sum_d (t_d)_*mu Y_d, t_d(x)=(x+d)/3.

The side of matrix multiplication matters. In L2 L3 the branch
offset is d+3b and its matrix is Y_d X_b. In L3 L2 it is b+2d and
its matrix is X_b Y_d. Equality of the six coefficients is EXACTLY
the six carries. Thus L2 and L3 commute. Using column measures without
transposing the matrices would give the wrong interface.

Both operators preserve the specified component masses. On component
probability measures mu_i/pi_i, the coefficients of L2 are
pi_j*(X_b)_(j,i)/pi_i. They are nonnegative and sum to one for each i.
Consequently L2 contracts the maximum of the component Wasserstein-1
distances by 1/2. It has a unique fixed row mu on [0,1]. Commutation
and preservation of masses imply L3(mu)=mu as well.

Let nu=sum_i mu_i, regarded on the circle. Pushing its L2 identity
through doubling gives nu again, since (X0+X1)*1=1. The analogous L3
identity gives tripling invariance. The binary cylinder probability for
bits b1...bk is

    pi X_(bk)...X_(b1) 1.

This is the time reversal of the stationary labelled Markov chain with
edge probabilities (X_b)_(i,j). That finite chain is irreducible, so
its stationary shift, its time reversal, and the label factor are
ergodic. A period in the chain does not invalidate shift ergodicity.

Since each binary row sum is positive, there is epsilon>0 such that
the two digit probabilities at every state lie in [epsilon,1-epsilon].
The conditional probability of the next label, given any label past,
is a mixture of these state probabilities. Thus the entropy rate is
at least the positive binary entropy h(epsilon). Time reversal has
the same entropy rate. Cylinder masses are at most (1-epsilon)^k;
the possible two endpoint codings therefore have zero mass. This also
justifies passing between the label factor and the circle without a
coding exception.

Rudolph's theorem now applies: a circle probability measure invariant
under doubling and tripling, ergodic for their semigroup, and of positive
entropy for either generator is Lebesgue measure. Here ergodicity under
doubling alone already supplies semigroup ergodicity. The source is the
published *Ergodic Theory and Dynamical Systems* 10 (1990), 395-406,
[doi:10.1017/S0143385700005629](https://doi.org/10.1017/S0143385700005629).
The
[[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|source extraction states the circle hypotheses and the distinction from the lifted formulation]].
This invokes the published theorem, not the unresolved zero-entropy
x2/x3 classification. No new proof of Rudolph's theorem is claimed.

For any fixed sequence of radix choices, iterating the two fixed-point
identities partitions [0,1] into mixed cylinders of length 2^(-p)3^(-q).
The component-mass formula gives their probabilities by products of
the X and Y matrices in reverse order. Lebesgue measure gives the
stated lengths. Undoing the normalization, with alpha=rho/2 and
beta=eta/3, gives

    l M_w v=alpha^p beta^q

for every mixed word with p binary and q ternary letters.

For example, after the D-gauge let N_b=D^(-1) M_b D/alpha. Then
pi N_w 1=1 for every binary word. With K=1/min_i pi_i,

    1 <= ||N_w||_infinity <= K.

The same identity for powers of a fixed word, with positive pi and 1,
gives rho(N_w)=1. No entrywise lower bound for every N_w is inferred.


The binary label construction and its positive entropy are properties
of this representation, not an assumption about a Collatz orbit.
Using this identity to exclude a strict certificate additionally
requires the positive-integer argument of L5381. The measure interface
remains an author argument requiring focused review.
