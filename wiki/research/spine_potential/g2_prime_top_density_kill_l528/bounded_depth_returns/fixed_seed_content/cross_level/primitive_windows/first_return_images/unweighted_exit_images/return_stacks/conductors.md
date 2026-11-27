---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/conductors
title: Reciprocal exit conductors and ordinary phase escape
desc: |
  Exact prime-power denominator rates, the exit-six plateau and a conditional ordinary-DIV root-price lower bound; selected primitive quality remains separate.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Reciprocal exit conductors and ordinary phase escape

***

These are author-recorded arguments and finite exact checks, without independent review or a change to any claim tier. The shared [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/_index|model and open target]] fixes the source, coefficient price and nonzero first-failure requirements.

The input is the exact recurrence and C-column image of
[[theory/g2_divergence/L4916_arbitrary_exit_delayed_c_image/_index|L4916]].
At y=2^e q let b=3^e, K=v2(bq-1), k=e+K and
w=1+(bq-1)/2^K. For K>=n+1 its image has
F_n=(b u,-2^e u+2^k v), u-2v=J_n*tau, with u,tau odd,
and F_0=b*d_n*tau*(X-y). The root multiplier, the complete output
gcd and the price are distinct quantities. The coefficients r_i below
are the triangular coefficients defining that root conductor.

## Exact generating function

Fix an ordinary even exit w>=2 and its actual forward orbit w_s. Set

    b_s=2^s*w_s,  L=2w-1,
    f_0=L,
    f_j=b_(j+1)-3b_j+2b_(j-1)  (j>=1),
    f(t)=sum_(j>=0) f_j t^j.

Let r_i and d_n be the L4916 quantities. Then, as formal rational
power series,

    R(t)=sum_(i>=1) r_i t^(i-1)=(w-1)/f(t),
    d_n=lcm(denominator(r_1),...,denominator(r_(n-1))). (C1)

For n=1 the lcm is one. These coefficients are defined by the exit
alone, whether or not a preceding C window is long enough to realize
every delay. Realizing its C-column image still requires K>=n+1.

Proof: write Delta_s=b_s-(w-1)-2^s, so Delta_1=L. The triangular
equations give

    (sum_(s>=1) Delta_s t^(s-1))*R(t)
        =(w-1)/((1-t)(1-2t)).

Multiplication by (1-t)(1-2t) gives f_0=L and the displayed second
differences f_j. This proves (C1), including all cancellations.

## Bounded prime conductor is exactly an arithmetic phase restriction

Let p^ell be the exact power of an odd prime dividing L. Since
gcd(w-1,L)=1, r_1 has p-denominator p^ell. The following are equivalent:

1. The p-adic denominators of all r_i are bounded.
2. Every f_j for j>=1 is divisible by p^ell.
3. Every E time j of the exit orbit obeys 2^j=1 modulo p^ell.

When they hold, v_p(d_n)=ell for all n>=2.

For 2 -> 1, divide f by p^ell. Its constant coefficient is a p-adic
unit and its reciprocal has integral coefficients. If 1 holds, normalize
both f and R by the minimum p-valuations of all their coefficients.
Those minima exist under the boundedness assumption. Reduction modulo p
in the integral formal power-series ring is multiplicative and has no
zero divisors. Since fR=w-1 is a unit constant, the normalized f must
have a unit constant. Therefore its minimum valuation is ell, proving 2.

For 2 <-> 3, the second differences vanish modulo q=p^ell exactly
when

    b_j=w*(2^(j+1)-1)=2^j-w  modulo q.                 (C2)

The initial values b_0=w,b_1=3w satisfy this because 2w=1 mod q.
A C transition preserves (C2) without a new condition. An E transition
b_(j+1)=3b_j preserves it exactly when 2^j=1 mod q. The same induction
works through any finite prefix; thus the first failure of divisibility
is exactly the first failure of this phase condition.

This is not an assertion of modular aperiodicity for all integer orbits.
For instance w=2 has E times exactly the even indices, and the p=3
condition holds forever. The true DIV implication is below.

## Exact denominator rate from the finite Newton face

If condition 2 fails, define the positive rational number

    lambda_p=max_(j>=1) (ell-v_p(f_j))/j.               (C3)

The maximum is attained: coefficients are integral, so every positive
term is at most ell/j, and one positive term has already been seen.
Consequently it is determined by a finite initial part of the actual
exit orbit. With q_N=max_(0<=i<=N)(-v_p(r_(i+1))),

    lambda_p*(N+1) <= q_N <= ell+lambda_p*N.            (C4)

In particular v_p(d_n)=lambda_p*n+O_w(1), for n>=2.

Here is a proof retaining the possible cancellation among several
extremal coefficients. Write lambda_p=a/b in lowest terms. One may
clear these rational valuation weights by adjoining a symbol pi with
pi^b=p. Substitute t=pi^a s into f and divide by p^ell. All resulting
coefficients have nonnegative valuation, and the reduction modulo pi
is a nonconstant polynomial P(s) with nonzero constant coefficient.
Let j0 be its degree. Only terms on the minimum valuation line survive,
so lambda_p*j0<=ell. The corresponding normalized reciprocal is
p^ell R(pi^a s); its reduction is the nonzero constant w-1 divided by
P(s). Its coefficients cannot have j0 consecutive zeros: the recurrence
from P would make all later coefficients zero, producing a polynomial
inverse of a nonconstant polynomial. Thus among every j0 consecutive
indices there is an i with

    -v_p(r_(i+1))=ell+lambda_p*i.

The upper inequality follows from the nonnegative normalized valuations.
If N<j0-1, q_N>=ell>=lambda_p*(N+1). Otherwise choose such a nonzero
coefficient in N-j0+1,...,N. It gives
q_N>=ell+lambda_p*(N-j0+1)>=lambda_p*(N+1). This proves (C4).
The valued-symbol argument is just a clearing of rational weights;
no external approximation or transcendence estimate is used.

When ell=1 and t_p is the first index with p not dividing f_(t_p),
the maximum is 1/t_p and its attaining positive index is unique. The
inverse coefficient at every index a*t_p has valuation -1-a. Hence

    v_p(d_n)=ceil((n-1)/t_p),  n>=2.                  (C5)

If no such index exists, the exponent is constantly one instead.

Two specializations hold for every delay:

- For w=6, f_1=-22,f_2=f_3=0,f_4=48 and L=11. Thus
  d_n=11^ceil((n-1)/4), including d_2=d_3=11. The plateau is real,
  finite, and repeated in a precisely controlled way.
- If w is divisible by four, the first two steps are E and
  f_1=2w is coprime to L. For every p^ell||L, the unique maximum
  is ell at j=1. Thus d_n=L^(n-1) for all n, regardless of the later
  exit word. J_n=M^n still needs the separate long-E hypothesis;
  this strengthening concerns d_n only.

## A uniform conductor-growth consequence of ordinary DIV

For w>=4 define m(w) as the least positive integer such that

    3^m*(w-3)<4^m,    R(w)=2m(w).

An actual positive orbit with no consecutive E steps through the first
2m transitions obeys, for each consecutive pair,

    w_(t+2) <= (3/4)*w_t+3/4.

Indeed its only two-letter possibilities are EC, CE and CC. Iteration
gives w_(2m)<=3+(3/4)^m(w-3)<4. Positivity and integrality put it in
{2,3}, hence on the actual trivial cycle. Therefore a DIV exit has an
EE pair within R(w) letters. The case w=2 is already cyclic.

For each odd p|L, two consecutive E indices cannot both satisfy
2^j=1 modulo p. By the finite version of (C2), some f_j with
1<=j<=R(w) is a p-adic unit. Consequently
lambda_p>=ell/R(w). Applying (C4) to every prime factor of L gives

    d_n >= L^((n-1)/R(w)),       n>=2, on DIV exits.    (C6)

For a simple source-independent constant, m(w)<=log_(4/3)(w)+1,
and 2/log2(4/3)<5. Since w>=4, R(w)<=6log2(w) and L>w.
Thus

    d_n >= 2^((n-1)/6).                               (C7)

This is a conditional theorem on one actual ordinary exit, not a
comparison between varying finite realizers. It also explains why no
infinite bounded conductor can be inferred from the exit 6 plateau.
It uses ordinary positivity and integrality when w_(2m)<4 forces the
trivial cycle. That step is unavailable for an arbitrary 2-adic word.

For a genuinely realized preceding C window, combine it with L4916:

    B(c)>=Rw*d_n*|tau|
         >=Rw*2^((n-1)/6)*|tau|,  provided K>=n+1.     (C8)

Here Rw=(2^K(w-1)+1)/(2^K-1). It is a price lower bound. It supplies neither growing K on H2 nor a
useful primitive-height upper bound. Those remain explicit obligations.

## Best attempt to turn the rate into a supplier; exact failure

The attempted implication was: conductor growth, or its cancellation by
new return columns, forces additional primitive quality. Its direct
version is false. On the SAME source 38 window e=1,K=3,w=8, use the
primitive target f=(1,26), f(38)=64, Q=64/27. At delays one and two:

| n | d_n | J_n | full output | full content | original price |
|---|---:|---:|---|---:|---:|
| 1 | 1 | 29 | (87,2262) | 87 | 311 |
| 2 | 15 | 841 | (2523,65598) | 2523 | 13447 |

The original vectors are respectively

    (0,-144,-16,132,19),
    (0,-6728,5916,740,-63).

Every required earlier evaluation is zero, both final evaluations are
nonzero, and full division gives exactly the same primitive f. Thus the
new root-conductor rate must not be reported as a quality rate. This
does not exclude a different selection depending on DIV+H2.

**Post-mortem:** the reciprocal series successfully controls an actual
exit invariant, including plateaus; it controls the cost of earlier
zeros. The primitive output still depends on a different same-row
combination, (L*u-J*tau)/2 and gcd(m*u,C*u+D*v). Repairing the inference
requires a joint estimate on that combination and both coordinates,
or charged extra-return directions. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/unweighted_exit_images/return_stacks/joint_images|The coupled image construction]] carries out the latter representation and its first tests. No common root conductor is
substituted for the selected output gcd.

## Controls

The ternary signed control retains zero-form exclusion. Its fixed
point z=0 permits vanishing forms and is outside the nonzero consumer.
The z=-4 word (EEC)^infinity in the positive-offset chart corresponds
to the positive 3x-1 cycle 5,7,10; The repetition consumer admits its equal-state alternative. No repetition argument here excludes it.

For E(w)=p*w/2,C(w)=(w+beta)/2 the reciprocal calculation uses
L_p=(p-1)w-beta and numerator w-beta, with the same second differences
b_(j+1)-3b_j+2b_(j-1). At signed ternary beta=-1 the phase statement
has L_p=2w+1 and a coprime numerator. The ordinary positive ternary
finite no-EE proof specifically enters {2,3}; it is not asserted to
give that tail for signed orbits.

In the native quinary lattice w=1 modulo 3,
gcd(4w-1,w-1)=3. That common factor must be removed before the
denominator analysis. The E-phase condition also carries the factor
p-2=3, so the unreduced ternary criterion cannot be copied. Moreover
EE-free two-step growth can be 5/4 instead of 3/4. The ternary no-EE
contraction and its DIV conductor constant therefore do not transfer.
These are explicit points where the attempted control kill fails,
not a claim of quinary convergence.
