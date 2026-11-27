---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/arithmetic_supplier
desc: The uniform ordered-staircase estimate sufficient for L527, its precise source quantifiers, and a failure of height-linear local potentials.
tags: []
sources: []
created: 2026-10-27T15:30:00Z
updated: 2026-10-27T17:53:11Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/arithmetic_supplier

***

The complete proof sketch at [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/_index|phase reassignment]]
reduces the target to an upper supplier uniform in the growing ordered
support. One sufficient proposed statement is the monotone staircase
valuation estimate (MSV). It remains open. No strict weakening of L527,
keystone classification, or dimension-uniform source theorem is asserted.

Let alpha=log2(3), delta_0=1-3alpha/5, and fix epsilon>0.
The proposal asks for A(epsilon) such that for every fixed positive odd
s0 prime to three there is B(epsilon,s0) with

    Phi<=epsilon log H+A m+B

for every positive relation

    z=3^p0 s0+sum_(i=1..m)2^bi 3^pi Ci,
    0=b1<...<bm, p0>p1>...>pm>=0,
    Ci>0, gcd(Ci,6)=1.

Here H and Phi use the entire zero relation including -z. If g* is
the common outside gcd, the distinct q phases imply v3(z)=pm and

    Phi=v2(z)-log s0-sum log Ci+(m+1)log g*,
    log H=log z-alpha pm-log g*.

For fixed m, the held Evertse specialization supplies a constant depending
on m, independent of s0. A linear bound for those source-uniform constants
would suffice, but is not proved equivalent to the weaker formulation
allowing arbitrary B(epsilon,s0). Finite witnesses cannot force a numerical
A because B absorbs any finite set. Broader scope does not establish a
strict logical relation to the target.

## Conditional implication to L527

After [[theory/g1_tower/L3831_paid_toll_normalization/_index|paid normalization]]
on a tail with depths at least two, bounded initial source absorption gives
s0 in a finite set depending only on the original integer. The complete
actual rows have

    Phi>=delta_0 N-O_source(1)-m log 9,
    log H<=alpha N+O_source(1), m=o(N).

If MSV holds for one epsilon<delta_0/alpha, take the maximum B over
that finite source set. Its inequality implies
(delta_0-epsilon alpha)N<=(A+log 9)m+O_source(1)=o(N), a
contradiction. This implication is proved conditionally; its supplier is
unknown. Restricted solely to hypothetical H1 chains it is target-equivalent
by this implication and vacuity, not a weaker named hard step.

The proposed positive even-letter density consequence needs a different
selection before using L3831. Keep maximal odd runs of length at least two.
In the intervening gaps unselected odd letters are isolated, so their count
is at most the even count E. The complete tolls then have
sum log A_i<=(alpha+1)E. There are at most E retained runs, and their
internal depths meet L3831's hypothesis. Normalization costs at most
E log 9. Bounded source absorption and MSV would imply

    (1-epsilon alpha)N
       <=(A+alpha+1+log 9)E+O_source(1).

If there are only finitely many retained runs, isolated odd letters already
give positive even density. Applying normalization directly to arbitrary
unit-letter rows would omit its depth hypothesis and is not justified.

## Thin one-sided formulation and compression scope

On actual H1 prefixes it suffices to prove limsup Phi/N<=0. A
two-sided limit Phi/N=0 on every abstract positive strict thin row is
false: for even N>=2, the row 2^N(2^N+1)=3+(2^N(2^N+1)-3)
has source coefficient one, a single toll, log H/N tending to two,
and Phi/N tending to minus one. This does not affect the one-sided
supplier or provide an actual divergent orbit.

[[theory/g1_tower/L3843_thin_comparison_separation/_index|The geometric separation theorem]]
shows that a uniform O(m) loss to a single fixed-dimensional,
linear-height comparison is stronger than that thin one-sided conclusion:
it fails on a class where the conclusion follows from the held
three-coordinate premise. This does not refute the MSV inequality above,
an H1-only comparison, or a comparison restricted to a fixed positive
linear margin. Any proved o(N) preservation price would suffice for H1.

## Failed local potential and tested calibration

Consider a local edge 2^k u'=3^r u+c with r,k>=1 and u,u',c
positive odd integers prime to three. A possible telescoping supplier is

    k-log c<=epsilon alpha r+A+F(u)-F(u').

It is false for every F(u)=a log u+o(log u) when epsilon<1.
Take u=c=1 and odd r tending to infinity. Then k=2,
u'=(3^r+1)/4, forcing a<=epsilon. Instead take r=c=1,
even k not divisible by three, u=(2^k-1)/3 and u'=1; this forces
a>=1. Both integer families meet all local hypotheses. Keeping only
v2(u), v3(u) or log out(u) does not repair the contradiction.
It defeats this uniform local potential class, not MSV. A viable potential
would need arithmetic fluctuations of order log u or a joint estimate.

Exact retained beam witnesses use source one, |c|<=31 prime to six,
phase increments 1..60 and total phase budget 960. They include both
positive and signed coefficients. At support counts 8,16,24,32 the
positive values of (Phi-(delta_0/alpha)log H)/m are approximately
8.5622,8.7470,8.8723,8.7905, and the signed values are
9.3491,9.4304,9.5156,9.5394. Prefix witnesses use the full search
budget 960, not a separate budget of thirty times their prefix count.
These are finite nonexhaustive calibrations. They supply no bound on A
and no evidence that an eventual linear upper estimate holds.
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/joint_transport/evidence/_index|exact evidence]] retains their actual step
sequences and recomputes the full primitive rows.

## Integer source versus a compatible word

At the unit-letter level the complete positive chart identity is

    2^t y_t=3^O_t y0+sum_(even e<t)2^e 3^(O_t-O_e).

Divide by 3^O_t. For a sequence with infinitely many even letters,
index those letters by k>=1 and let O_k be the odd count before the
k-th one. Taking the two-adic limit gives

    -y0=sum_(k>=1)2^(k-1)(2/3)^O_k.

Each contribution has increasing two-adic valuation, so the series
converges. A compatible two-adic word supplies such a source, but it
does not supply an ordinary positive integer or an archimedean bound.
The live supplier uses a fixed ordinary s0 and real height. Defining
MSV over arbitrary two-adic sources by the same real logarithms would
be ill-posed, not a proved counterexample to the integer statement.

## Other structural first tests

In base six the positive chart obeys 6y'=9y at an odd letter and
6y'=3y+3 at an even letter. For O_t the odd count before t, direct
composition yields

    6^t y_t=3^(t+O_t)y0
               +sum_(even e<t)6^e 3^(t-e+O_t-O_e).

The low digits of y_t are digits at positions t onward in this entire
integer sum. Their distance from the top depends on the ordinary bank
height. The identity by itself gives no bounded local window independent
of that height; a useful base-six mechanism still needs a new locality
or arithmetic input. This calculation is not a general impossibility
result for digit methods.

Likewise, invariance alone cannot exclude a proposed empirical limiting
measure with an atom at the two-adic fixed point -1. Whenever nu is an
invariant probability measure, theta delta_(-1)+(1-theta)nu is invariant
for 0<=theta<=1. Thus even a separately established exit-subsequence
atom of mass at least 2/5 would not yield a contradiction from invariance
alone. No assertion that such a measure is realized by an integer H1
orbit is made. An integrality restriction on possible orbit limits is
an additional open input.

The negative-toll chart has signed coefficients, so the positive MSV
hypothesis does not transfer to it. The positive-five analogue of the
H1 lower coefficient is negative. Ordinary height and the finite source
set are used throughout; arbitrary two-adic word realizations do not
supply them. The controls and seed-seven affine zero remain intact.
