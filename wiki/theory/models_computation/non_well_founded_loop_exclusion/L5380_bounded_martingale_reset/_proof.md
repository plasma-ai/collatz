---
name: theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset/_proof
desc: "A positive almost-sure martingale limit and finite-dimensional control over all terminal states yield a uniform finite reset."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5380_bounded_martingale_reset/_proof

Let N0,N1 satisfy the hypotheses of the claim. Products are written
in matrix order, with the empty product equal to the identity. We seek
a finite product Z and delta>0 such that Z N_w 1>=delta 1 for all w.

## 1. The normalized state martingale and its limits Let b1,b2,...
be independent fair bits and P_k=N_(b1)...N_(bk). Write x_k=P_k*1.
The fixed-average hypothesis gives E[x_(k+1) | b1,...,bk]=x_k. Uniform
boundedness makes this a bounded vector martingale. It converges almost
surely and in L2 to h=(h_1,...,h_d)>=0, and E[h_i]=1 for every i.
Use the binary coding of [0,1] to view h as a vector of bounded measurable
functions. For s_b(x)=(x+b)/2, the product definition gives

    h(s_b(x))=N_b h(x)       almost everywhere.               (R1)

Only finitely or countably many null sets occur when this is iterated.

## 2. Every component of h is positive almost everywhere Put
Z_i={x:h_i(x)=0}, z_i=Leb(Z_i), and M=max_i z_i. Nonnegativity gives

    z_i=(1/2) sum_b Leb( intersection_(j:(N_b)ij>0) Z_j ).  (R2)

Each intersection is over a nonempty set, by the no-zero-row hypothesis,
and has measure at most M. If z_i=M, both intersections in (R2) must
have measure M. Every state j reached from i by either letter therefore
also has z_j=M; moreover, the intersection equals Z_j modulo null sets.
Thus every state reachable from a maximizing state also maximizes z.

Fix such an i. For every finite binary prefix w, repeated use of (R1)
and the preceding equality of zero sets identifies the function
1_(Z_i)(s_w(x)) with 1_(Z_j)(x) for a reachable maximizing j. Its integral
is M. Hence the conditional expectation of 1_(Z_i) on EVERY dyadic
cylinder is M. The dyadic conditional expectations converge to 1_(Z_i),
so 1_(Z_i)=M almost everywhere. Thus M is 0 or 1. M=1 would imply
h_i=0 almost everywhere, contradicting E[h_i]=1. Therefore M=0, and

    min_i h_i(x)>0       for almost every x.                 (R3)

This maximum argument does not require the row graph to be irreducible.

## 3. Finite dimension controls every remote state at once
Put u=N0*1-1=-(N1*1-1), and let

    W=span{N_v u : v is a finite word}.

The martingale differences are +/-P_k u. Orthogonality of martingale
increments and boundedness give

    sum_(k>=0) E ||P_k u||_2^2 < infinity.                  (R4)

For a fixed word v of length m, conditioning on a suffix of a uniformly
random word gives

    E ||P_k N_v u||_2^2
       <= 2^m E ||P_(k+m) u||_2^2.                        (R5)

The products have the indicated left-to-right matrix order: v is the
fixed RIGHT suffix in (R5). Hence the left side is summable in k.
Choose a finite basis of W among the vectors N_v u. Comparing its
coordinates with the Euclidean norm yields

    E ||P_k restricted to W||_operator^2 -> 0.             (R6)

When W=0 the same statement is immediate. No exponential rate is needed.

Let K be the compact closure of {N_w*1:w finite}. A telescoping product
shows N_w*1-1 is a sum of vectors +/-N_v u, so K-1 is contained in W.
This set is bounded. Equation (R6) therefore gives

    E sup_(x in K) ||P_k(x-1)||_2^2 -> 0.                 (R7)

This is the essential finite-dimensional step. Pointwise convergence
for a chosen terminal state would not justify a supremum over K.

## 4. Failure of every finite reset contradicts positivity Suppose no product Z admits a uniform positive lower bound
for Z N_w 1 over all finite w. Compactness and nonnegativity then give, for each
finite product Z, a point x_Z in K such that Z*x_Z has a zero component.
For every realization of P_k choose one such point. Since P_k*1>=0,

    min_i (P_k*1)_i <= ||P_k(1-x_(P_k))||_2.

The expectation of the square tends to zero by (R7). But x_k converges
in L2 to h, and the minimum of finitely many coordinates is Lipschitz.
It follows that min_i h_i=0 almost surely, contradicting (R3).
Some Z therefore maps all of K into the positive cone. Compactness gives
one strictly positive lower bound delta for all its coordinates, proving
the claimed reset inequality.

## 5. Exact calibrations and missing-hypothesis counterexamples

Take

    N0=((1,1/2),(0,1/2)), N1=((1/2,0),(1/2,1)).

Both matrices are column-stochastic, so every product has infinity
norm at most two, and their average fixes 1. All rows are nonzero.
Yet N0^k 1=(2-2^(-k),2^(-k)), so a uniform lower bound without
an appended reset is false. The product Z=N0 N1 has all entries at
least 1/4. Every terminal state N_w 1 has entry sum two, giving
Z N_w 1>=1/2 entrywise. Thus a finite reset can coexist with raw
states arbitrarily close to the coordinate boundary.

If no-zero-rows is dropped, take

    E0=((1,1),(0,0)), E1=((0,0),(1,1)).

Their average fixes 1 and E_i E_j=E_i, so the semigroup is bounded.
Every nonempty proposed reset has a zero row. The empty reset fails
on E0 1 and E1 1. The positivity argument fails exactly at the
nonempty intersections in Section 2.

If boundedness is dropped, scalar N0=1/2,N1=3/2 have fixed average
and positive rows; a sufficiently long terminal string of N0 defeats
any proposed reset. If the fixed-average hypothesis is dropped,
N0=N1=diag(1,1/2) is bounded with positive row sums but likewise has
no reset. These are exact counterexamples, not finite-search evidence.
