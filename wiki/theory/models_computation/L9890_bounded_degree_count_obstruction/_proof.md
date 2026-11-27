---
name: theory/models_computation/L9890_bounded_degree_count_obstruction/_proof
desc: "Author argument with literal-integer compatibility and explicit scope."
tags: []
sources: []
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:00:00Z
---

# theory/models_computation/L9890_bounded_degree_count_obstruction/_proof

***

## Exact scope

Let D be a fixed complete synchronizing DFA reading canonical ternary words
most significant digit first. Let C(n) be its complete transition-count vector.
Let lambda(n) consist of its final state, H(n), L(n), finitely many fixed-center
binary valuations, fixed binary and ternary residues, and a fixed number of
leading ternary digits. Finite exceptional center zeros may be given an infinity
symbol; the witnesses below avoid them.

For each lambda allow an arbitrary real polynomial P_lambda(C), with a degree
bound d independent of lambda. Then R(n)=P_lambda(n)(C(n)) cannot strictly
decrease on every halted shortcut edge with unit source n>1. The same holds for
a fixed finite lexicographic tuple of these functions. No lower bound is used.
Guards depending arbitrarily on C are not part of this statement. Nor are
arbitrary functions of C, growing automata, or the mixed-radix lattice profiles
defined in the mixed-radix reserve construction.

The two essential objects are (i) literal orbit segments with common exact
boundary data, and (ii) a nondegenerate joint Gaussian count limit on those
segments. The latter does not require independence at a fixed number of
halvings.

## 1. A stationary division coupling

Put M=2^b. Take two-sided iid ternary input digits X_t, and a carry C_0 uniform
on {0,...,M-1}, independent of the ENTIRE input sequence. Define forward and
backward, using invertibility of 3 modulo M,

    C_(t+1) = (3 C_t + X_t) mod M,
    Y_t = floor((3 C_t + X_t)/M).

This is the stationary long-division process. For every t, C_t is still uniform
and independent of the entire input sequence: conditional on any input
realization it is an affine permutation of C_0. The marginal carry chain is
irreducible and aperiodic. Indeed after ell steps the added input integer ranges
through [0,3^ell), which hits every residue for 3^ell>=M; state 0 has a loop.

The map (C_t,X_t) -> (Y_t,C_(t+1)) is a bijection between two sets of size 3M.
Inductively the output digits are iid uniform, and the current carry is uniform
independently of preceding output digits. These statements also follow by
counting a whole output block and its final carry.

For a fixed input window x of length h, the output block, as an integer, is

    y = floor((3^h c + x)/M),      0<=c<M.

Each output word gets either floor(M/3^h) or ceil(M/3^h) carries. Thus its
conditional total-variation distance from the uniform ternary h-word is at
most 3^h/(2M). Crucially its conditional law depends only on that input window,
even after conditioning on all input digits. Consequently an input-window
function and an output-window function with DISJOINT index windows are exactly
independent in this stationary coupling. The disjoint-window conclusion is exact only for this stationary coupling.

This construction is a device for a stationary limit. It does not independently
choose an output integer in the native orbit experiment. Section 4 recovers the
finite integer law with its actual initial and terminal carry conditions.

## 2. Synchronizing functionals and cross-covariance decay

Let omega be any reset word of D, of length r. The reset may contain arbitrary
digits; no all-2 reset is assumed. A stationary D-state is a function of past
digits, determined once a reset occurs. The probability that h past digits have
no reset is bounded by

    epsilon_h <= (1-3^(-r))^floor(h/r).

Both input and output enjoy this bound, because both are iid words. It is
uniform in M.

For any bounded transition reward f, let F_t be the stationary reward and
F_t^[h] the reward computed by starting the machine at a fixed state h positions
back. Except when the recent window contains no reset these agree. If |f|<=B,
then |F_t-F_t^[h]|<=2B and the error has probability at most epsilon_(h-1).

The asymptotic variance seminorm of the error tends to zero. Here is a direct
bound, rather than an interchange of an unbounded lag sum. For lags |j|<=h+1,
the error covariance is bounded by a constant times B^2 epsilon_(h-1).
For j>h+1, replace the input past through time 0 by an independent past. The
truncated reward at time j is unaffected. The actual reward can change only
if the intervening digits contain no reset, an event of probability at most
epsilon_(j-1). This event concerns future independent digits. Applying this
coupling to the covariance gives a summable bound of order B^2 epsilon_(j-1).
The negative lags are symmetric. Therefore

    limsup_N N^(-1) Var sum_(t=1)^N (F_t-F_t^[h])
        <= K_D B^2 (h+1) epsilon_(h-1),

with a harmless adjustment of constants and indices. In particular it tends
to zero. The output reward has the identical marginal estimate, independently
of M. Cauchy-Schwarz for finite partial sums, followed by limsup, controls every
cross-covariance containing such an approximation error.

For the two h-window approximations, only 2h-1 overlapping lags contribute to
the asymptotic cross-covariance. The conditional-window bound from Section 1
bounds each contribution by a constant times B^2 3^h/M. It follows that

```text
|Gamma_M(f,g)| <= K_(D,f,g) sqrt((h+1) epsilon_(h-1)) + K_(f,g) h 3^h/M.
```

First fix h, let M=2^b tend to infinity, then let h tend to infinity. This proves
Gamma_M(f,g)->0. Apply it to the finitely many transition indicators to obtain
operator-norm convergence of the complete cross-covariance matrix to zero.

Let Sigma be the asymptotic covariance of D's own count vector and
V=range(Sigma). Sigma is positive definite on V. Hence for all sufficiently
large fixed b the joint covariance is positive definite on V direct-sum V:
its diagonal blocks are Sigma and its off-diagonal blocks tend to zero.
This is the nondegeneracy needed in this obstruction. The proof does NOT certify that
b=1054 is already large enough for the 20916-state machine.

### Fixed-halving covariance is not zero

For the ternary digit sum, which is a linear readout of every complete
transition-count vector, different-lag covariances vanish and the same-lag
covariance is

    E[(X_t-1)(Y_t-1)] = 2/(3M).

The marginal variance is 2/3. Thus the limiting digit-sum correlation is 1/M;
for one halving it is 1/2, not zero. The assertion that halving completely
re-randomizes *every* count is false. The covariance is consistent with the b->infinity lemma. The retained
checker re-derives it and the conditional-window populations for
b=1,2,3,5,8 and h=1,2,3; no sampled covariance matrix is a premise.

## 3. Exact null directions, including transients

A synchronizing DFA has one closed aperiodic class. For a transition reward ell
on that class, let mu be its stationary mean. Solve the finite Poisson equation
for the mean outgoing centered reward. The usual telescoping construction can
be written directly as

    ell(s,d)-mu = h(s)-h(delta(s,d)) + xi(s,d),
    E[xi(s,X) | s] = 0.

The centered path reward is a bounded endpoint difference plus a martingale
sum of xi. Its asymptotic variance is the stationary mean of xi^2. Since every
transition has positive stationary probability, zero asymptotic variance is
equivalent to xi(s,d)=0 on every transition. Thus every ell in V-perp is an
exact constant-plus-coboundary, not merely an O(1) fluctuation.

FORCE the two native endpoint words to share a fixed leading prefix containing
a reset and reaching the closed class. Their transient path and class-entry
state are then literally the same. Also force equal word length and terminal
state. For every ell in V-perp, the two complete count vectors have exactly
the same ell-readout. Equivalently there is a common vector beta such that

    C(e_i) = L rbar + beta + sqrt(L) g_i,    g_i in V, i=0,1,

where beta is the V-perp projection of C(e_i)-L rbar. It is fixed by the common
prefix, terminal state and length. It is not necessary that all transients
have bounded path length. The transient subgraph of the retained D has cycles;
"entry took at most six digits in samples" was not an exact justification.

## 4. Literal same-boundary orbit segments and their conditional CLT

First fix enough binary precision that a residue class avoids each of the
finitely many valuation centers. Every number in that class has the same
finite valuations and prescribed binary residue. Let w be its corresponding
shortcut parity word. The parity-word/residue correspondence follows by lifting
one binary digit at a time: after k prescribed branches the affine numerator
has odd coefficient, so precisely one of the two lifts has the required next
parity. No independent coordinate realizer is used.

Choose a fixed ternary suffix nu containing a reset word and ending in digit
1 or 2. Enlarge its length m if necessary. Its last m digits force a common
terminal state and the desired fixed ternary residue on both endpoints.

There is a parity word u with at least m odd letters that forces its output
modulo 3^m to equal nu. For a constructive existence proof, start from a large
unit z congruent to nu. From each unit z choose an exponent e between 1 and 6
such that 2^e z=1 mod 3 but 2^e z is not 1 mod 9. Then

    p=(2^e z-1)/3

is an odd positive unit and follows the actual block O E^(e-1) to z.
Iterate this backward construction m times. In the resulting forward word u,
the coefficient of its input is divisible by 3^m; its output residue is the
one just prescribed. Take z large enough to keep every inverse value above 1.

Choose integers a,b with a log_2(3)-b arbitrarily close to zero, b arbitrarily
large, and enough odd and even letters to contain w and u. Integer
approximations exist by pigeonholing fractional parts of multiples of
log_2(3); arbitrarily large choices follow from its irrationality. Fill a
middle word so that B=w middle u has a odd letters and b letters in total.
The number b can be beyond the nondegeneracy threshold of Section 2. Both a
and b-a grow, so the fixed prefix and suffix requirements cause no problem.

Require that x realizes B followed by w, and x=nu mod 3^m. The two compatible
congruences give one arithmetic progression of actual positive integers.
Every prescribed parity holds on every sufficiently large member. Unit
forward invariance supplies every interior unit guard, and sufficiently large
members keep every interior value above the halt. Its actual endpoint is

    y=T^b(x)=(3^a x+c_B)/2^b = rho x + d_B,
    rho=3^a/2^b close to 1.

Only d_B=O_B(1) is needed. There is no uniform O(b) affine-error assertion for
arbitrarily arranged blocks.

Fix a canonical top prefix v containing a reset and long enough to include the
leading-digit datum. Take a smaller real interval strictly inside its ternary
cylinder. Choose rho sufficiently close to 1 that multiplication by rho keeps
this smaller interval inside the cylinder. Dyadic thresholds split that small
interval in at most a bounded number of places. A finite choice of still
smaller ternary cylinders supplies, at each word length, a subcylinder avoiding
those thresholds with a fixed positive margin. Pass to an infinite sequence of
lengths using one such subcylinder. At those lengths, every sufficiently large
source in it and its actual endpoint share H, L, the prefix v, the terminal
state, all fixed residues, and all fixed valuations. The source's additional
leading digits can differ from the target's additional leading digits; only
the common prefix v is used for the exact boundary calculation.

Each
chosen length has one exact common local datum lambda_L on the whole source
experiment, so coefficients depending arbitrarily on H and L cause no
conditioning ambiguity.

For completeness, the conditional count CLT is a finite-matrix argument:

1. Read the free ternary digits in this canonical source cylinder. Keep its
   residue modulo 2^(b+|w|), the input D-state, and the D-state of the output
   of division by 2^b. The final binary residue is a terminal carry condition;
   the fixed ternary suffix is imposed as fixed last input letters.
2. The carry chain is primitive. Its stationary two-sided input/carry process
   is mixing. Each D-state is determined by its respective last reset, with
   geometric error tails. Thus the enlarged finite chain has a unique mixing
   stationary law: any stationary law has the same carry/input law, and both
   D-states are almost surely determined by that law's past. The mixing factor
   description rules out a periodic closed class. Transient starting states
   only supply bounded or geometrically tailed initial errors.
3. For any linear combination of the two count vectors, multiply each
   transition probability by exp(i t times its reward). The resulting finite
   matrix P(t) is analytic. The eigenvalue 1 of P(0) is simple on the closed
   class; all others have modulus below 1. The simple root of its
   characteristic polynomial and its spectral projection are analytic near
   zero. Its distinguished eigenvalue has expansion

       log lambda(t) = i mu t - sigma^2 t^2/2 + O(t^3).

   Differentiating the finite-word characteristic function identifies mu and
   sigma^2 with the stationary mean and asymptotic variance. Evaluating at
   t/sqrt(L) proves the scalar CLT. The same calculation for every linear
   combination proves the vector CLT.
4. Initial prefixes and fixed final carry conditions multiply the leading
   eigenvalue term by analytic factors. The final condition has positive
   stationary probability (each carry residue has positive mass); after
   division by that probability, the factors tend to 1 at t/sqrt(L).
   Hence the conditioned law has the same Gaussian limit. A fixed suffix
   changes the terminal accepting vector but not the limiting exponent.
5. Replacing floor(x/2^b) by the actual endpoint
   (3^a x+c_B)/2^b appends a fixed number of input digits and makes a fixed
   additive change before division. For fixed B, all but O_P(1) bottom
   positions are unchanged: a carry or borrow of length j requires a fixed
   length-j extreme-digit cylinder, of probability O(3^(-j)) under the
   endpoint-conditioned law, with a constant depending on B. Padding zeros at
   the top and canonical initialization likewise affect O_P(1) positions up
   to a reset. These errors vanish after division by sqrt(L). The exact
   canonical boundary equality itself was already forced separately.

The marginal count covariance is Sigma in each coordinate. Multiplication by
3^a shifts the alignment by a fixed number of digits, so it does not change the
sum over all covariance lags. The off-diagonal block is Gamma_(2^b) from
Section 2. Thus (g_0,g_1) converges to a Gaussian with full support on V x V.
All randomization is over literal positive sources; every output is their
actual composed shortcut iterate.

## 5. Uniform sign reversal for the polynomial and finite tuples

On each experiment lambda_L is fixed. Restrict the polynomial

    Q_L(g)=P_lambda_L(L rbar+beta+sqrt(L)g)
               -P_lambda_L(L rbar+beta)

to V. It has degree at most d and no constant term. If it is identically zero,
the endpoint R-values are exactly equal. If it is nonzero, normalize its
coefficient vector in any fixed monomial basis of the finite-dimensional
polynomial space. The normalized polynomials lie on a compact sphere.

For a full-support Gaussian (G_0,G_1), every nonconstant Q has
P(Q(G_0)<Q(G_1))>0: take two points with different Q-values and small open
neighborhoods of them. The zero set of the nonzero polynomial Q(u)-Q(v) has
Lebesgue, hence Gaussian, measure zero. This elementary zero-set statement
follows by induction on the number of variables, slicing along a variable in
which the polynomial is nonconstant. Therefore the strict-inequality
probability is continuous on the normalized coefficient sphere and has a
positive minimum there.

More directly, if uniform sign reversal failed along arbitrarily large
lengths, take a convergent subsequence of the normalized polynomials. Weak
convergence of the count vectors, convergence of the polynomial coefficients,
and the zero-boundary fact give a positive limiting reversal probability,
a contradiction. Consequently for every sufficiently large length and EVERY
nonzero restricted Q_L, some actual source gives R(x)<R(y).

Strict decrease on each native edge would imply R(x)>R(y), contradicting this
source. If Q_L is zero the exact equality already contradicts strict decrease.

For a lexicographic tuple, its first coordinate must be weakly decreasing
along every such segment. Uniform sign reversal therefore forces its
restricted polynomial to be identically constant for every sufficiently large
chosen length. Exact boundary equality then makes the first coordinate equal
on ALL pairs of that experiment. Repeat for the next coordinate. There are
finitely many coordinates, so beyond a common length all coordinates are equal,
contradicting strict lexicographic decrease. This is not an argument that
conditions a second CLT on a random zero set.

## 6. What survives and what does not

The native return construction, exact null-direction argument, conditional
CLT, cross-covariance estimate and compactness argument establish
the stated obstruction as an author proof. The retained machine's all-2 reset
is a convenient concrete certificate, not an assumption needed for the general
version. No numerical correlation measurement is a premise.

The mechanism also works for 3x-1 with the corresponding affine constants and
borrow guards. It does NOT apply verbatim to 5x+1 while keeping ternary word
counts: 5^a is not a ternary shift. A separate version with base-5 word counts
has the analogous proof. For the requested controls no generalization is
needed: the exact positive signed-ternary and quinary cycles telescope every
total proposed reserve to zero. They preclude strict payment and do not
conflict with this impossibility result.

A fixed finite set of mixed-radix lattice counts is not a DFA count vector by
anything proved here. Height-dependent lattice profiles, piecewise guards on
C, and arbitrary discontinuous functions of C remain outside the statement.
Their failure needs its own witness or argument.
