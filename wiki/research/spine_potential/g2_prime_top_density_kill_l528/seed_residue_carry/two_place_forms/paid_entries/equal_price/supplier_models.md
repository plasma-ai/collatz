---
name: research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/equal_price/supplier_models
title: Averaged inverse prices and literal source operations
desc: The formal inverse-word average has an exact tail exponent, but neither that average nor finite digit and carry tests supplies the conditional ordinary source needed at a potential minimum.
tags: []
sources: []
created: 2026-10-29T03:15:00Z
updated: 2026-10-29T03:15:00Z
---

# Averaged inverse prices and literal source operations

***

The [[theory/g2_divergence/L4721_positive_potential_minimum/_index|attained minimum]]
also exists inside each divergent class of ordinary sources whose tails
meet. At such a minimum, M(x_t)=P_t. This is the desired contradiction
interface, not an obstruction to a merger argument: a construction of a
source with Q>P_t would disprove compatibility of that normal form with
the specific tail arithmetic. No step requires a second component.

## Exact averaged word count

For odd multiplier A=3 or 5, a length-L word with k odd letters has
equation 2^L x=A^k m+B. If k>=1, its last odd contribution makes B
a unit modulo A. Inverse integrality therefore selects one residue
of x modulo A^k. Averaging endpoints over a complete residue period
gives weight A^(-k). Conditional on x being a unit modulo A, this
weight is A^(1-k)/(A-1). Sufficiently large representatives make
all paths of any fixed finite depth positive. Summing the binomial
number of words gives

    E sum_(length L) Q^s = phi_A(s)^L,
    phi_A(s)=(1+A^(s-1))/2^s.

The evidence checks complete residue periods for A=3,5 and L=1,...,6.
No independence between different words is needed for this first moment.
For thresholds P>1, conditioning on units multiplies the mean paid
count by A/(A-1), since the all-even word does not contribute.

Define the formal unconditioned sum

    F_A(P)=sum_(L>=1)sum_(k=0..L)
           binom(L,k)A^(-k) 1[A^k/2^L>P].

For phi_A(s)<1, termwise Markov and the geometric series give

    F_A(P)<=P^(-s) phi_A(s)/(1-phi_A(s)).

The upper roots of phi_A(s)=1 are alpha_3=2 and alpha_5=1.
There is an interval just below each upper root on which phi<1.
Put u=A^(alpha-1)/(1+A^(alpha-1)) and g=u log A-log 2>0.
Then u=3/4 for A=3 and u=1/2 for A=5. Choose
L=(log P)/g+O(1), k=uL+O(1), increasing the bounded rounding
constant so that A^k/2^L>P. The elementary binomial entropy
bounds give

    log[binom(L,k)A^(-k)]
      =L[H(u)-u log A]+O(log L)
      =-alpha log P+O(log log P).

For completeness, the entropy bounds follow by taking p=k/L: the
kth binomial probability is a mode, between 1/(L+1) and 1.
The last equality uses phi_A(alpha)=1. This single term supplies
the lower bound. Letting s approach alpha from below in the upper
bound proves F_A(P)=P^(-alpha+o(1)) for this defined formal sum.

It is not a theorem about a fixed ordinary endpoint. At fixed x,
positive forcing gives Q*m<x whenever the word contains an odd step;
there are no sources with Q>=x. Its count is eventually zero as P
grows. Passing between endpoint size, inverse depth and threshold
therefore needs a justified order of limits. At an actual GE source,
the endpoint, its past, its full price and its inverse optimality are
correlated. No conditional residue law is proved. Even a finite
expected count in a different ensemble would not imply zero.

Geometric price growth holds for the GE blocks. It is not supplied
by arbitrary H2 alone. The
[[theory/g2_divergence/L4706_drop_charged_occupancy/_index|distinct-integer occupancy bound]]
does give sum 1/P_t<infinity for a divergent ternary orbit, since
x_t/P_t has a finite positive limit and sum 1/x_t converges.
That still gives no inverse-tree distribution. No quinary convergence
premise is assumed.

## Exact digit operations and finite failures

For a normalized GE head write y=115v+106, so

    128y'=243y+115 epsilon.

Changing only K initial digits and retaining the same block clock
and future changes y by

    -115 sum_(j<K) Delta_epsilon_j 128^j/243^(j+1).

Its absolute value is less than one. Two ordinary integer sources
therefore have zero change. Reducing the cleared finite numerator
modulo 128 and repeating forces each digit difference to vanish.
This excludes same-clock finite digit surgery, not different-length
earlier words. Full complementation sends y to -1-y, negative for
positive y, and changes coset 106 to coset 8 modulo 115.

On all least positive K-survivors, for K=2,4,8,12, none of
floor(v/243), ceil(v/243),128v survives K+1 blocks. The lift
v+128^K succeeds in 0,0,6,56 of the respective 4,16,256,4096
cases. It increases and changes the source; it gives no descent or
fixed infinite survivor. Multiplication by 128 fails immediately
for every v since the next numerator is 106 or 107 modulo 128.
The other negatives are only the declared finite tests. The source
v=2706 realizes 00, while 11 and 12 fail immediately and
2706+128^2 fails at its third block.

## Affine potential ratios still need literal histories

Write lambda_v=v+S_v, with 106/115<S_v<107/115 on an infinite
positive GE source. If lambda_w=(a/b)lambda_v, then D=bw-av is
an integer in the finite open interval

    (106a-107b)/115 < D < (107a-106b)/115,

and it obeys

    128D'=243D+106(b-a)+b epsilon_w-a epsilon_v.

The [[research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/paid_entries/comparisons|paired-head comparison analysis]]
studies that graph at its stated scope. A live graph alone supplies
neither integral w nor its compatibility with one actual input tape.
The whole original entry requires (a/b)P_entry<1.

For the third complete original in the exact inputs, the candidates
(a,b,D)=(1,576,-535),(27,8192,-7597) are integral. They remain in
GE for only one and zero blocks. Their complete ordinary histories
first meet the original at 20, at its shortcut time 1542, beyond its
retained GE endpoint at time 256. Actual relative gains are
2^449/3^278 and 2^456/3^283; they are not the proposed
1024/3 and 131072/729. The evidence reconstructs the sources from
(av+D)/b and replays all counts. These are finite convergence
calibrations, not persistent GE companions or forced infinite mergers.
