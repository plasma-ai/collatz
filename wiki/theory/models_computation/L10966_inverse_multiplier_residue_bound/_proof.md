---
name: theory/models_computation/L10966_inverse_multiplier_residue_bound/_proof
title: "Inverse multiplier contraction has an exponential residue bound: argument and scope"
desc: "Exact inverse-word congruences yield a Haar union bound, without a bit-length or specified-orbit conclusion."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# Inverse multiplier contraction has an exponential residue bound: argument and scope

***

**Standing.** Author-recorded, tier 0. No independent adversarial
review or formal verification is claimed. Finite computations have the
explicit scope below; they do not establish an unbounded density theorem.

For j>=1 and a positive valuation vector a_1,...,a_j, write A=sum a_i. The literal
inverse composite is

    x=(2^A y-B)/3^j,
    B_0=0,  B_i=2^(a_i) B_(i-1)+3^(i-1).

It determines exactly one class y=B*2^(-A) mod 3^j. That class is a unit.
Successive divisibility follows from the final congruence; each intermediate
target is a unit because it has a following inverse step. The last ancestor
is allowed to be divisible by 3 in this count. Every vector is realized by
large enough odd positive representatives, with all vertices above one.
Thus it is an upper bound for the stricter all-unit count as well.

For an integer H>=0 there are binomial(H,j) positive vectors of length j
and total at most H, with the binomial coefficient zero when H<j.
The normalized unit-class proportion is therefore at most

    (3/2) * 3^(-j) * binomial(H,j).                 (1)

`evidence/util/ancestor_count.py` replays all vectors for j=2,...,10 and
H=floor(log_2(3^j))-s, s=1,2,3, using only integer predicates, and lifts each
vector to an ordinary positive chain. The evidence retains exact word counts
and distinct-class counts, and checks them against the exhaustive replay.

Limits of the count:

* The predicate in that table is 2^A/3^j <= 2^(-s). It is not equivalent
  to a bit-length drop of s. For example, the ordinary unit inverse 11->7
  has multiplier 2/3 but drops one bit. Affine corrections and the position
  within a binary shell matter.
* The root alpha*=1.64179... of alpha*H_2(1/alpha)=log_2(3) is where this
  first-moment bound ceases to decay exponentially. It supplies a lower
  bound in probability on optimal valuation cost. It does not prove that
  the optimal cost is asymptotic to alpha*j, or that typical overhead is
  exactly 0.05683 bits per step.
* A residue-density estimate says nothing by itself about a specified
  deterministic run-shift family. Counting at most (2T+1)^r possible
  residues does not show that T must grow exponentially in s. The assertion
  that bounded-break steering is thereby impossible is unsupported.

One useful strengthening of (1) does follow. For 1<lambda<2 put

    beta=3^(lambda-1)/(2^lambda-1) < 1.

Markov weighting of the valuation vectors and a union over all j gives,
for Haar measure on the 3-adic units,

    P(some finite inverse path has multiplier <=2^(-s))
       <= (3/2) * beta/(1-beta) * 2^(-lambda*s).       (2)

Indeed the indicator A<=j log_2(3)-s is bounded by
2^(lambda*(j log_2(3)-s-A)). Summing this over all positive vectors and
multiplying by 3^(-j) gives 2^(-lambda*s)*beta^j.
The unit normalization is 3/2. For example lambda=3/2 is admissible.
Equation (2) is a measure statement, not an exclusion of any prescribed
ordinary integer or periodic family.

The inequality beta<1 is elementary. The function
log(2^lambda-1)-(lambda-1)log(3) is strictly concave on [1,2] and is zero
at both endpoints, hence is positive in the interior. All counting uses
finite valuation vectors. The measure bound does not identify a particular
ordinary orbit and supplies no ordinary-positive infinite-survivor exclusion.
