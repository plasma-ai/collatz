---
name: theory/models_computation/L9488_additive_binary_cost_obstruction/_proof
title: "Proof: Fixed-denominator obstruction to additive binary costs"
desc: "Uniform finite-word bounds, balanced rational tails, correlated arithmetic progressions and literal expanding blocks yield the arbitrary-state obstruction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof: Fixed-denominator obstruction to additive binary costs

Standing: complete author argument, not independently examined. The
finite probes below test its literal construction and counting estimates;
they do not replace the limiting proof. The conclusion concerns a certificate
class, not the truth of the Collatz conjecture.

## Statement

Let A(m) be the odd part of 3m+1, for positive odd m. Let W be the saturated
resolved invariant of L9487: its odd elements are forty fixed integers and
the four families (c*4^t-1)/3, c in {4,10,34,52}. No finite deterministic
binary readout with nonnegative rational transition and terminal costs,
reading the LSB-first canonical word of m with its initial 1 omitted, has

    h(m) >= h(A(m)),
    h(m) >= h(A(m))+1 if m == 3 mod 4,

for every positive odd unit m>1 whose two endpoints lie outside W.

Strict rational inequalities can be scaled to the displayed unit margin.
The argument permits arbitrary state structures, multiple closed components,
and permutation components. It does not assume a regular graph of h or of its
comparison. Nor does it treat a family of abstract paths as an integer orbit.

## 1. Uniform finite words inside one closed component

Choose a reachable closed strongly connected component C of the readout.
Choose a fixed odd binary prefix u, of b bits, whose normalized run enters C;
write a for its integer value, so a is odd, 0<a<2^b. The last bit of a prefix
need not be 1. Let M bound the absolute transition weights. Under fair binary
input the state chain restricted to C is finite and irreducible. Its stationary
mean transition cost is mu>=0. Different closed components may have different
means; no equality between them is used.

Here is the precise uniform-word estimate, including permutation machines.
Write P for the transition matrix, g(q) for the mean outgoing weight and pi
for the stationary distribution. Since pi(g-mu)=0, the finite Poisson equation

    (I-P)f = g-mu

has a solution. One justification is that the kernel of I-P consists of the
constants, by the maximum principle on a strongly connected graph; its rank
is therefore |C|-1, so its range is exactly the vectors with pi-mean zero.
Along a uniform word, the increments

    w(q,bit)-mu + f(next q)-f(q)

are bounded martingale differences. Orthogonality gives a second moment
O(ell) for their sum over ell bits, uniformly in the initial state. The
endpoint potential is bounded. Consequently

    E |W_q(U_ell)-mu*ell| = O(sqrt(ell)).

Put A_ell(w)=min_q W_q(w), B_ell(w)=max_q W_q(w), with q in C. Finiteness of
C and the preceding estimate imply

    E A_ell(U_ell), E B_ell(U_ell) = mu*ell + O(sqrt(ell)).       (1)

Every actual readout path in C on a concatenation of ell-bit blocks is
bracketed by the sums of A_ell and B_ell on those blocks, independently of
the correlations between its incoming states and the words. Aperiodicity,
synchronization and state independence are unnecessary.

## 2. Long periodic tails with a fixed 3-power denominator

For d>=1 the binary period of -1/3^d has length P_d=2*3^(d-1). The elementary
identity v3(4^(3^j)-1)=j+1, proved inductively by binomial expansion, shows
that 2 generates all units modulo 3^d. A reduced rational z with denominator
3^d has, after a finite initial segment, a rotation of this period.

For completeness, a purely periodic rational can be represented by a numerator
r in (-3^d,0), with 3 not dividing r. Reading one binary digit sends r to
(r-bit*3^d)/2. Its residues traverse all the units modulo 3^d. An ell-bit
block is r*(3^d)^(-1) modulo 2^ell. Counting the units in this integer interval
in one residue modulo 2^ell differs from P_d/2^ell by at most two: count all
integers in the residue and subtract its multiples of three. Thus the cyclic
ell-block distribution approaches the uniform distribution as d grows,
uniformly in phase, with total variation at most 2^ell/P_d.

Any rational with the same reduced denominator eventually enters this
representative interval under the digit recurrence: outside it the distance
shrinks by a factor of two up to a fixed additive term. This also proves the
assertion about a finite initial segment.

Apply (1) to the cyclic block laws. Average the upper and lower block
partitions over all ell possible offsets. For a long actual path in C on a
periodic word, the boundary error is O(ell), whereas the averaged sum is the
sum of all sliding ell-block extremal costs divided by ell. It follows that
the upper and lower limiting cost rates lie within

    O(ell^(-1/2)) + O(M*2^ell/P_d)

of mu. This is uniform over phase and initial state in C. Choose ell large
first, and then d large. In particular, for every eps>0, all sufficiently
large d have the following property: every long prefix of every reduced
3^d-denominator tail, read in C, has weight at most

    (mu+eps)*length + O_d(1).                                (2)

The constant may depend on the fixed rational and the fixed machine.
The order of limits is essential: d is fixed before the word length grows.

## 3. Mean head costs in a coprime arithmetic progression

Let X be uniform on the integers in [A,A+N) congruent to r0 modulo m,
where m is odd, N>=2m, and A/N stays between positive fixed constants.
For the ell-bit window starting at position t, put P0=2^(t+ell). Its total
variation distance from a uniform ell-bit word is at most each of

    2*m*P0/N,
    8*m/2^t + 4*P0/N.                                     (3)

The first bound follows by counting complete periods of the progression
index modulo P0: odd m permutes these residues. For the second, partition the
interval into cells of length 2^t, on each of which the window is constant.
The AP count in each cell differs from length/m by less than two; normalization
costs at most 8m/2^t. A uniform real point in the interval differs from its
full-period window distribution by at most 4P0/N. These bounds also cover cut
cells and the integer-count normalization.

Suppose H=log2 N=R^(5/4)+O(R), log2 m=O(R). Set
ell=ceil(R^(2/3)), w=ceil(10 log2 R). Discard O(ell+w) high bits. Every remaining
ell-window has error O(2^-w): either P0<=N/(m*2^w), when the first bound
applies, or t>log2 N-log2 m-w-ell, so 2^t>=m*2^w for large R and the second
bound applies. The inequalities hold because H dominates 2 log2 m+ell+2w.

There are O(H/ell) blocks. Bracketing every path by A_ell and B_ell and taking
expectations, using (1) and (3), gives

    E W(head) = mu*H + O(H/sqrt(ell)+ell+w+H*2^-w)
              = mu*H + o(R),                               (4)

uniformly over its incoming state in C, even if that state depends on the
head. Only expectations and one-window counting were used; there is no
independence assertion, rare-event conditioning or two-window variance
estimate. The variable canonical top and any finite terminal cost contribute
only to the discarded boundary. A fixed binary low prefix can be removed
first to make the remaining AP modulus odd.

## 4. A single integer with the prescribed component and long expansion

Take the prefix u entering C. Choose a finite valuation word
P=(v1,...,vp) whose exact odd-branch cylinder lies in n=a modulo 2^b. Such a
word exists: start from an ordinary odd integer with that prefix and continue
the unhalted odd-part formula until the sum of its valuations is at least b.
Using the formula at 1 here only chooses a cylinder. The integers constructed
below are large and do not encounter the halt. Inverse branches of any odd
2-adic endpoint have the same first sum(v_i)+1 binary bits, so the whole
cylinder has the required prefix.

Append k copies of valuation 2. For the resulting fixed block let d=p+k,
S=sum(v_i), and define B by

    3^d*n + B = 2^S*z,
    B = sum_(i=0 to d-1) 3^(d-1-i)*2^(v1+...+v_i).

Put C0=2^S+B. The last valuation is 2, so
C0 == 2^(S-2)*(4+1) modulo 3, which is nonzero. The backward image
z0=-C0/3^d of -1 therefore has reduced denominator exactly 3^d. It lies
in the prescribed prefix cylinder. Choose k once and for all so large
that (2) holds with eps=1/4 for this component and denominator.

For a variable R define Z=S+R+1. Choose positive ordinary y and put

    n0 = (2^Z*y-C0)/3^d,
    z  = 2^(R+1)*y-1,
    n1 = 2*3^R*y-1.                                        (5)

Impose two congruences on this SAME parameter y:

    2^Z*y-C0 == 2*3^d modulo 3^(d+1),
    y == ((a+1)/2)*3^(-R) modulo 2^(b-1).                  (6)

Their moduli are coprime, so they define one AP of fixed modulus
M0=3^(d+1)*2^(b-1). The first makes n0 a positive integral unit, n0=2 mod 3.
The second makes n1=a mod 2^b. The cylinder construction makes n0 have that
same prefix as well. Inverse branch identities give exactly the fixed block
from n0 to z, and then R consecutive expanding odd steps

    z_i=2^(R+1-i)*3^i*y-1,  i=0,...,R,

ending at n1. Every source in these R steps is 3 mod 4. Every intermediate
is an ordinary unit. Taking y large makes every intermediate greater than
one. These are one source's actual orbit steps, not separately lifted ends.

The low Z bits of n0 are the fixed prefix

    a_R = -C0*3^(-d) modulo 2^Z

of the rational z0. Write n0=a_R+2^Z*t. Then

    y = 3^d*t+c_R,
    c_R = (C0+3^d*a_R)/2^Z,

with integer c_R bounded independently of R for large R. As y varies over
(6), t varies in an AP of modulus 3*2^(b-1). Its low b-1 bits are fixed;
remove them, leaving a head AP of odd modulus 3. The source's run has
already entered C in its fixed prefix u.

For the target write n1=a+2^b*t1. Its head t1 varies in an AP of odd
modulus 3^(R+d+1), and its run too starts in C after u.

## 5. Contradiction by comparing means

Choose y uniformly in its AP inside [Y,2Y), where Y=2^ceil(R^(5/4)). Put
H=log2 Y. Formula (2), followed by (4) on the source head, gives

    E h(n0) <= (mu+eps)*R + mu*H + o(R).                    (7)

All terms depending on d,S,b are constants, and the head width is
Y/(3^d*2^(b-1)). The target head width is 3^R*Y/2^(b-1), so (4) gives

    E h(n1) = mu*(H+R*log2 3) + o(R).                     (8)

The large target modulus satisfies log2 m=O(R), exactly the regime of (4).
The two endpoints need not be independent: subtraction of expectations is
valid because both are functions of the same y.

There are O(H+R) odd members of W below the largest target, whereas there
are order 2^H/M0 choices of y. Discard the y with n1 in W. Nonnegative
finite word costs are bounded by O(H+R), so this deletion changes either
expectation by o(1). Forward invariance of W then ensures that the entire
block avoids W, not just the two endpoints. Thus the assumed inequalities
would telescope on EVERY retained y to

    h(n0)-h(n1) >= R.                                     (9)

But (7)-(8), with eps=1/4, imply

    E(h(n0)-h(n1))
       <= [1/4 - mu*(log2 3-1)]*R+o(R)
       <= R/4+o(R),                                      (10)

contradicting (9). This proves the stated obstruction. It also covers mu=0
without a separate case. Positivity of mu was never assumed.

## Verification record and finite scope

`evidence/util/probe.py` exactly checks 384 ordinary source/target pairs in 96
parameter cases, including every intervening valuation, both prefix guards,
integrality, units, the halt and W avoidance. It checks 405 one-window AP
distributions against (3), and all cyclic blocks through length five for
3-power periods through d=9. A six-state permutation machine tracking
(value modulo 3, binary position modulo 2) has the predicted periodic mean
5/6 at every tested d and entry state. This is a group-component control,
not an assumption that all group components behave identically at finite d.

L9487's evidence supplies the exact 35-, 291- and 332-state closure products,
fixed rational cost exclusions, the eight-expanding-step unit path, and the
four native cousin cycles. Its large five-/four-state census is not a
premise of this proof; its quick mode explicitly omits those larger bounds.

The analytic argument uses elementary finite Markov-chain linear algebra,
integer remainder counts and expectation bounds, all derived above. The block-extrema technique avoids any mixing assumption; no external normality theorem is a premise. The construction reverses the role of the periodic tail: a fixed
contracting prefix puts a binary-typical tail BEFORE a long expanding run.

The native 3n-1 cycles through 5 and 17, and 5n+1 cycles through 13 and 17,
already forbid weak all-edge costs strict on growing edges by telescoping.
The obstruction here is compatible with those controls. It proves no
convergence or divergence statement about either them or 3n+1.

The claim remains author-recorded and should receive a targeted adversarial
reading before large downstream decisions depend on it. The natural points
to attack are the block-extrema averaging, the uniform one-window AP bound,
the two compatible congruences (6), and the order of limits k fixed before R.

The full analytic proof is author-recorded. The executable checks calibrate its literal integer families and counting bounds; they do not prove the asymptotic estimates by finite sampling. No independent review or external mathematical premise is asserted.
