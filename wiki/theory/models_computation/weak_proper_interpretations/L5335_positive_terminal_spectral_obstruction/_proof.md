---
name: theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_proof
desc: "Author proof with exact hypotheses, integral comparisons, and stated limits."
tags: []
sources: []
created: 2026-10-27T00:20:00Z
updated: 2026-10-27T00:20:00Z
---

# theory/models_computation/weak_proper_interpretations/L5335_positive_terminal_spectral_obstruction/_proof

***

## Periodic spectral bound


Assume F,T>=0, alpha>=0 nonzero, beta>0, and every row of T is nonzero.
Discard states not reachable from alpha under F,T. This restriction is
forward closed. Put M=F+T and rho=rho(M)>0. Suppose the corresponding
W(n)=alpha A_b(n) beta is weak.

**Claim.** For every nonempty word v,

    spectral_radius(A_v) <= (rho/2)^|v|.                 (PB)

Use the entry-sum matrix norm. Its logarithm on products is subadditive.
For a shift-invariant digit measure nu define

    Lambda(nu)=inf_r (1/r) integral log ||A_(w_1...w_r)|| d nu.

It is upper semicontinuous: each integrand is locally constant with values
in R union {-infinity}. Under fair Bernoulli, Jensen and nonnegativity give

    Lambda(Bernoulli) <= lim_r (1/r) log(||M^r||/2^r)
                       = log(rho/2).

For a periodic measure, Lambda is the logarithm of the spectral radius of
its period product divided by its period length. Polynomial Jordan factors
do not change this limit. [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|The normal-period result]] therefore
bounds the exponential rate of the middle product in b(x_k) by
log(rho/2)+epsilon, for all sufficiently large fixed t. Beginning and ending
products are fixed when t is fixed and have no effect on the k-rate.

For the opposite bound, take a Perron class of P=A_v with radius r>0 and
a state i in it. Reach i from alpha by a fixed prefix p. Positivity of beta
and the class's positive right Perron vector show

    alpha A_p P^k beta >= c r^k

for every k. The residues of value(1 p v^k) modulo 3 are periodic. Choose an
infinite progression of k with a fixed residue. If it is zero, append a
single 1. This loses at most a fixed multiplicative factor: T beta>=kappa
beta for some kappa>0, because T has no zero row and beta>0. In either case
there is a fixed suffix s, empty or 1, for which n_k is a unit and
W(n_k)>=c' r^k on an infinite progression. [[theory/models_computation/weak_proper_interpretations/L5334_integral_inverse_normal_periods/_index|The inverse-period lemma]] supplies integral
inverse segments. Weakness gives W(x_k)>=W(n_k). Taking k-th roots along
the selected progression and then t arbitrarily large yields
r^(1/|v|)<=rho/2. The zero-radius case is automatic. This proves (PB).

The same argument applies to an arbitrary nonnegative representation of a
series supported on units, provided it is weak on units. In that version
trim both inaccessible and unobservable states, choose a fixed suffix that
observes a Perron component, and use nonnegativity to retain a positive
periodic lower bound. Any positive accepted word is a unit. The extra factor
3 above is essential: without it the inverse source could be divisible by 3.
The spectrum rho in that version is that of the trimmed unit representation,
not that of an untrimmed or masked whole-state system.

## 3. Consequences of the periodic bound

Set R=rho/2>0. Within a strongly connected component D of the union digit
graph, choose for each i,j a fixed return word r_ji with
(A_r_ji,D)_(j,i)=c_ji>0. For any word w,

    (A_w,D)_(i,j) c_ji
       <= (A_(w r_ji),D)_(i,i)
       <= spectral_radius(A_(w r_ji))
       <= R^(|w|+|r_ji|).

Thus all internal products are bounded by C_D R^|w|. A path in the component
DAG crosses at most d-1 intercomponent edges. Summing over their positions
gives the global bound

    ||A_w|| <= C (|w|+1)^(d-1) R^|w|.                  (GB)

An isolated acyclic state contributes only its empty internal segment;
it causes no exception to this decomposition.

If D is critical, rho(M_D)=rho, take its positive Perron vectors u_D,v_D.
The stationary binary Markov-output measure has cylinders

    mu_D([w])=u_D A_w,D v_D / (rho^|w| u_D v_D).

The internal product bound gives mu_D([w])<=C_D 2^(-|w|). Consequently
H_r(mu_D)>=r log 2-log C_D, so its entropy rate is log 2. For a stationary
binary process H_r/r decreases in its infimum to the entropy rate; hence
every H_r equals r log 2 and every r-cylinder is uniform. Therefore

    u_D A_w,D v_D = (u_D v_D)(rho/2)^|w|.             (FLAT)

This uses no carry matrices and no measure-rigidity theorem.

In particular a critical component with only one cyclic output pattern is
impossible. Such a component has a period product with per-letter spectral
radius rho, contradicting (PB). This closes the pattern-component loophole
in the unit-supported variant, at its stated trimmed-unit scope. More generally every
critical component has the maximal-entropy output measure, not merely
positive output entropy.

## 4. Averaging with a positive terminal column

For this section beta>0 is required on every reachable state. This is the
interface that the general unit-masked automaton need not satisfy.

Let (e,rho) be the largest growth order reached from alpha, so

    ||alpha M^N|| <= C (N+1)^e rho^N.

Choose a critical component D at the end of a longest chain of e+1 critical
components. Use only paths whose endpoint is in D. They have total weight
at least c (N+1)^e rho^N. Because beta_D>0, it dominates a positive multiple
of v_D. Replace beta_D by v_D for a lower bound and call this subseries V_D.

Here is a precise AP averaging argument including entrance times. Decompose
each path ending in D at its first entrance time t. It never subsequently
leaves D. For each entrance prefix p, let y_p>=0 be its row on D. Its
continuation defines a measure on the binary cylinder p by

    rho^(-t) mu_y_p,  mu_y_p([w])=y_p A_w,D v_D/rho^|w|.

Let nu_N be the sum of these measures over t<=N. It is a positive measure,
nu_(N+1)>=nu_N, and

    nu_N([0,1)) = rho^(-N) sum_(|w|=N) V_D(1w)
                 >= c (N+1)^e.                    (ENT)

Each mu_y is a finite linear combination of the d fixed basis-row measures.
By (FLAT) and u_D,v_D>0, it has a density bounded by a constant times yv_D.
For fixed odd Q, residue a modulo Q and any interval I, periodic selection
of level-L dyadic cells satisfies

    mu_y(I intersect selected_cells)
      = Q^(-1) mu_y(I) + o_L(1) yv_D,

uniformly in I,a and y>=0. Approximate the finitely many basis-row densities
in L1 by dyadic step functions; cell counting proves the assertion for the
step functions uniformly in the interval endpoint, and L1 controls the
remaining error.

Apply this to the continuation after every entrance prefix. For t<=N-L0
the relative error is at most epsilon_L0, uniformly over prefixes and their
induced residues. The total normalized entrance mass for t>N-L0 is
o(N^e): for e>=1 its time-t bound is O((t+1)^(e-1)), and for e=0 it decays
exponentially, since no critical component precedes D. These bounds follow
from the strictly shorter critical chains in the graph with D removed and
restricted to vertices that can reach D. Unrelated branches are not counted
in the entrance mass and need not have shorter critical chains.
First take N to infinity with L0 fixed, then L0 to infinity. Thus

    sum_(m in level N, m mod Q=a, mantissa in I) V_D(m)
      = rho^N [Q^(-1) nu_N(I)+o(N^e)],              (AP)

uniformly in I, for each fixed Q. This is not an exchange of growing Q with
N: Q is held fixed throughout the limit.

For K fixed and 2^N<=q<2^(N+1), put

    n_q=2^K(q+1)-1,  m_q=3^K(q+1)-1=C^K(n_q).

Their K-step segments are all odd. Let P=floor(K log_2 3), gamma=3^K/2^P.
The m_q occupy residue -1 modulo Q=3^K in levels L=N+P and L+1, in
complementary mantissa intervals [gamma-1,1) and [0,gamma-1). Up to bounded
endpoint shifts, (AP), nu_(L+1)>=nu_L, rho>=1, and (ENT) give

    liminf_N sum_q W(m_q)/(N^e rho^N) >= c rho^P / 3^K.             (LB)

The constant c does not depend on K. A bounded number of displaced endpoint
cells is negligible by (GB): its normalized size is polynomial in N times
2^(-N). The same observation handles canonical leading-digit boundaries.

The source sum and (GB) give

    sum_q W(n_q)=alpha M^N T^K beta
      <= C N^e rho^N (K+1)^(d-1) (rho/2)^K.         (UB)

Weakness, (LB) and (UB) therefore imply, for every K,

    rho^floor(K log_2 3) / 3^K
        <= C (K+1)^(d-1) (rho/2)^K.

If rho>2, the quotient of the exponential terms grows like
[(2/3) rho^(log_2(3/2))]^K with base greater than one. A fixed polynomial
cannot dominate it. This is the contradiction.

**Conclusion.** For a nonnegative representation with beta>0 and no zero
row of T, canonical weakness forces rho(F+T)<=2 on the part reachable from
alpha. In particular the L5327
row-growth condition F1,T1>=lambda 1, lambda>1, forces rho>=2lambda>2 and
is impossible. This excludes the whole L5327 format, including reducible
and singular moving-image tuples. The carry inequalities are unnecessary
for this stronger exclusion.

Both boundary qualifications are real. F=T=diag(1,100), alpha=e_1 and
beta=(1,1)^T give the weak constant value 1 with an unreachable spectral
radius 200. Also W(n)=1+n*1_(3 divides n) is a weak nonnegative rational
series: even steps preserve divisibility by 3 and decrease n, while every
odd image is a unit of value 1. Its block-sum radius is 4. It is represented
by the ordinary affine numeral matrices tensored with the three-state
remainder automaton, plus a constant state. The terminal column has zeros.
Thus the positivity-of-terminal interface cannot simply be dropped. This
value is not proper on units and is not a boundedness certificate.

For the lower critical-chain bound, restrict each exit time to an
admissible residue class of its component period. There are a constant
times N^e such choices; the final irreducible component absorbs the
remaining length because endpoints are summed against its positive
Perron column. Thus periodicity changes constants, not the bound for
all sufficiently large N. The AP limits hold with Q fixed before N grows.

This is an author proof; it has not received independent examination.
