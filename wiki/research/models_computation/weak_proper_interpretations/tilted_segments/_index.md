---
name: research/models_computation/weak_proper_interpretations/tilted_segments
desc: "Exact tilted finite-segment inequalities, a positive-cone arithmetic estimate, and separate readout, normality and signed-growth gaps."
tags: []
sources: []
created: 2026-10-28T05:10:00Z
updated: 2026-10-28T05:20:51Z
---

# research/models_computation/weak_proper_interpretations/tilted_segments

[[research/models_computation/weak_proper_interpretations/_index|..]]

[[research/models_computation/weak_proper_interpretations/tilted_segments/evidence/_index|evidence/]]: Exact initialized parity and digit-window checks, readout and variance counterexamples, with separate descriptive sampling probes.

***

The target remains the actual weak proper construction in
[[research/models_computation/weak_proper_interpretations/signed_affine_construction|the whole-target sketch]].
This argument is author-derived and unreviewed. It gives corrected
interfaces for an expanding construction or a conditional format exclusion;
it proves neither tilted normality nor the general signed arithmetic lower
bound. The orthogonal subclass is separately excluded by
[[theory/models_computation/weak_proper_interpretations/L8307_orthogonal_carry_martingale_obstruction/_index|the native carry-martingale argument]].

Write mu_p for the 2-adic law whose shortcut parity sequence consists of
independent Bernoulli(p) bits. Only its finite-prefix distribution is used
to weight actual positive integer segments. Let BC(p) say that for each
fixed block length, the Cesaro average of the binary-block laws of mu_p
is uniform. Both BC(p) and its stronger pointwise block version TN1 are
open here. TN2 denotes a separate iid-sized second-moment response claim;
it is not a consequence of these local block laws.

The usable conditional implication is: a positive uniform operator
exponent, the qualified far-end logarithmic lower estimate, and
BC(p) for any p>1/log2(3) contradict a weak affine quadratic value. The
positive-cone class below supplies the lower estimate under explicit
positivity and readout-comparability hypotheses. Arbitrary signed pairs
retain a different arithmetic input.

## 1. The exact finite segment identity

For an odd multiplier a and odd offset c, finite parity prefixes give unique
residues B_v modulo 2^J and

    T_(a,c)^J(2^J m+B_v)=a^o m+d_v.

For 3x+1, the constructive inverse maintains 0<=y_t<3^o_t, so 0<=d_v<3^o.
Indeed, after fixing t source bits, the next source bit contributes the
odd coefficient 3^o_t to the t-th iterate, so precisely one choice realizes
the prescribed next parity. Start with y_0=0; adding that bit adds either
zero or 3^o_t to y_t before the next shortcut update. The displayed bound
then propagates under either parity. This proves the unique residue,
the affine iterate identity and the bound on its actual offset.
For m>=2 every intermediate start is at least four: at time i<J its
coefficient of m is 3^o_i 2^(J-i), with nonnegative remainder. Thus every
positive weighted sum of F(W(source))-F(W(target)) is nonnegative whenever
W is weak on native edges and F is nondecreasing. These facts require no
measure-theoretic assumption. The [exact evidence](evidence/_index.md) replays all parity
words through length nine, m=2,5, for 3x+1, 3x-1 and 5x+1.

## 2. Cyclic visibility is not readout comparability

Take A_b e_r=2 e_(2r+b mod3), s=e_1, q(x)=x_0^2. Then

    z(n)=2^L(n) e_(n mod3), q(z(n))=4^L(n) 1_(3 divides n).

The largest common invariant subspace contained in ker q is zero: if a
vector stays in the kernel under every suffix, each residue coordinate is
zero, since a suitable binary suffix takes that residue to zero. All
products have norm 2^J, and the actual state norm has exponent log 2.
Nevertheless every actual segment ending with an odd shortcut step has
target residue 2 modulo 3, so its q is zero and log W(target)=log L(target).
Such parity words have tilted probability p, not a negligible weight.

Therefore the statement that the common-invariant-kernel quotient automatically supplies
Q-visible growth is FALSE. The far-end logarithmic lower bound is false under
that suggested test. This does not refute a theorem whose far-end estimate
is explicitly an independent hypothesis. It also does not satisfy a
genuinely assumed positive almost-sure exponent for the scalar readout.
In fact the uniform expected log W slope is (2/3)log(2), whereas the log
squared-state-norm slope is 2log(2). The readout-comparability hypothesis
in the existing arithmetic lower bound remains necessary.

As a construction this example fails 5->8: both readouts are zero and the
length increases. More generally a fixed scalar expansion times a finite
residue permutation, with readout weights a_r>=0, is not a repair. For each
odd modulus q and each residue r of an odd n, infinitely many actual n in
that residue have L(Tn)=L(n)+1. W=L+rho^(2L)a_(n modq), rho>1, would force
a_r>rho^2 a_(T(r) modq). The finite functional graph of T on odd-start
residue classes has a cycle, giving a contradiction. Here T(r) denotes
(3r+1)/2 modulo q; the parity of the actual integer is always chosen odd,
which is possible in every residue modulo odd q. If rho<=1 the bounded
correction to L already fails the all-ones segments. This closes the simple
residue mask as a construction, not every phase-dependent matrix readout.

## 3. Only a one-sided block-normality consequence is needed

Let M0,M1 be a finite pair whose every product is nonzero, so every finite
block log norm is defined. Put

    a_k=2^-k sum_(u in {0,1}^k) log||P_u||,
    lambda=inf_k a_k/k=lim_k a_k/k.

The equality follows directly from subadditivity and division into blocks.
Assume only BC(p): for every fixed k, the Cesaro mean over positions of the
k-bit block law of B~mu_p tends to the uniform k-bit law. TN1 implies BC(p),
but no mixing or matrix-valued normality assumption is included.

Split a J-bit product into blocks of length k. Submultiplicativity bounds
its log norm by the sum of block log norms plus O(k) for the boundary.
Average this inequality over all k alignments. BC(p) gives

    limsup_(J->infinity) J^-1 E_p log||P_B|| <= a_k/k.

Taking the infimum over k proves

    limsup J^-1 E_p log||P_B|| <= lambda.                  (B)

This is enough to contradict the required rate lambda*p*log2(3) whenever
lambda>0, p>1/log2(3), and the correctly qualified far-end lower bound holds.
An equality of Lyapunov exponents and exponential mixing are unnecessary
for (B). Zero products
require separate extended-log conventions. Full affine homogenizations have
norm at least one; positive products also never vanish, even when some of
them have norm below one.

The near-end upper estimate on full homogenizations also needs only the
definition of lambda. Since ||P_B||>=1 and ||P_m||>=1,

    log W(2^Jm+B) <= 2log||P_B||+2log||P_m||+O(log(l+J)).

With l=C0 J fixed in proportion to J, its average is
2lambda*l+2E_p log||P_B||+o(J). No O(log l) convergence rate for general
random matrix products is assumed or needed for this upper estimate.

Precisely, the remaining far-end condition for full affine homogenizations
with lambda>0 is: for l=C0 J with some fixed sufficiently large C0,

    E_m log W(3^o m+d_v) >= 2 lambda*(l+o log2(3))-o(J),

uniformly over every J-bit parity word v and its actual offset d_v.
Here m is uniform on [2^l,2^(l+1)); W=L+Q(z) and its states are initialized
by the same actual leading one. Combining this lower estimate with the
near-end upper estimate and averaging over Bernoulli(p) parity words gives

    limsup J^-1 E_p log||P_B|| >= lambda*p*log2(3).

Together with (B), this contradicts lambda>0 when p>1/log2(3).
The lower estimate is an independent hypothesis for general signed maps,
not a consequence of cyclic observability or an invariant-kernel quotient.

## 4. Arithmetic window distributions are elementary; signed growth is not

Let m be uniform on [2^l,2^(l+1)), C odd positive, 0<=d<C, N=Cm+d. The k-bit
window starting at position t is exactly uniform if t+k<=l, since C is
invertible modulo 2^(t+k). For the remaining positions, direct lattice
counting gives the safe total-variation bound

    TV <= C/2^t + 2^(t+k+1)/(C 2^l) + 2^(k+1)/2^l.       (A)

For each window value, intersect [C2^l+d,C2^(l+1)+d) with the intervals of
length 2^t carrying that value, separated by 2^(t+k). Counting a lattice of
spacing C in each interval differs from its length divided by C by at most
two; the two endpoint fragments give the second term. Summing the resulting
errors over the 2^k values gives (A). The bound is intentionally loose.

If l exceeds log2 C by a positive multiple of J, k,R=o(J), all positions
except O(k+R) top/boundary positions are either exactly uniform or have
TV=O(2^-R). There is no need to assert independence of the entire high and
low parts: they contain only l random input bits, while their combined
length is l+log2 C+O(1). the [exact evidence](evidence/_index.md) verifies (A), including exact low
uniformity, on every parity word through length five, l=10 and k=1,2,3.

This supplies a far-end estimate for cocycles with a uniformly local
logarithmic increment. In particular, take strictly positive real matrices
A0,A1, a strictly positive seed, zero translations, positive uniform
operator exponent lambda, and a quadratic readout comparable to the squared
state norm. The following elementary argument derives that case.

Let alpha and beta be the least and greatest entries of the two matrices.
In logarithmic projective coordinates, the derivative of x->log(A_b exp x)
has stochastic rows. Any two rows have pointwise probability ratios at
least (alpha/beta)^2. Their oscillation contraction is at most
theta=1-(alpha/beta)^2<1. Integrating along the line between logarithmic
vectors proves uniform projective contraction. One positive step puts every
normalized vector in a set of finite projective diameter.

The increment log||A_b x||_1 for a normalized positive x is uniformly
Lipschitz in projective distance. Replacing the incoming direction by one
computed from only the preceding k digits changes it by O(theta^k).
Thus log||z(n)||_1 is a sum of bounded (k+1)-bit local functions with error
O(k+L(n)theta^k). Their uniform means tend to lambda with the same
exponential error, and lambda also equals the operator-norm exponent:
a positive seed compares ||P s||_1 and ||P||_1 by fixed positive constants.

Applying (A) to these functions, then taking k,R growing logarithmically
with J and l=C0 J with C0>log2(3), gives, uniformly for every parity word,

    E_m log||z(3^o m+d)||_1
       =lambda*(l+o log2(3))+o(J).                        (P)

For these unhomogenized positive products, choose C0 larger if necessary
to control the near-end clipping by L: if a>0 is the least column sum,
log||P_B||_1>=J log a. Replacing one input bit changes log||P_m s||_1 by at
most log(beta/alpha), by entrywise comparison of positive products. The
Doob variance bound is therefore O(l), so mean absolute fluctuation is
O(sqrt(l)). Choose lambda*C0+min(log a,0)>0. Then the source log of L+Q
has the claimed upper estimate with an o(J) clipping error. In this
positive-cone/comparable-readout class, the log-averaging contradiction is
conditional only on BC(p), for one p above the climb threshold.

This repair does not prove the far-end condition for general strongly irreducible proximal
signed pairs. The missing input is a uniform lower estimate for the
logarithm of the reached readout on the arithmetic progressions, including
small projective angles and the actual dependent top state. Ordinary
uniform-word regularity does not by itself establish that arithmetic input.

## 5. TN1 does not supply the proposed critical-variance assertions

Let U be M independent fair bits and form the 2M-bit word UU. Every fixed
k<=M contiguous block, including a block crossing the join, is exactly
uniform: it reads k distinct coordinates of U. Nevertheless its signed digit
sum has variance 4M=2*(2M). For U followed by its bitwise complement, that
sum is exactly zero. Concatenating independent such pairs with M tending
to infinity gives actual infinite processes with eventually uniform law
for each fixed block and, at the pair endpoints, variance twice the iid
variance or zero. Hence TN2 cannot be inferred from TN1 or BC(p).

A reciprocal diagonal example shows why a centered-normal limit cannot be assumed.
For A0=diag(2,1/2), A1=A0^-1 and s=(1,1),

    ||P_B s||^2=4^D+4^-D,

where D is the zero/one imbalance. Its log norm has a folded-normal,
not centered-normal, fluctuation. For the one-coordinate scalar example
the positive-part formula can hold instead. Neither shape nor the needed
arithmetic/tilted covariance follows from merely saying lambda=0.
The diagonal pair itself is not a candidate: with W=L+||z||^2 its even
slack at 6->3 is -5/4. A zero-exponent affine stationary branch without a
nondegenerate CLT also requires a separate argument. These examples do not
classify every zero-exponent cocycle.

## 6. Fourier attempt and its exact stopping input

For the stationary measure mu_p, let F_t(xi) be its Fourier coefficient at
xi/2^t. The inverse branches give the exact recurrence

    F_t(xi)=(1-p) F_(t-1)(xi)
      +p exp(-2pi i xi*3^-1/2^t) F_(t-1)(xi*3^-1),

where inverses and arguments use the displayed dyadic moduli. On primitive
characters the immediate triangle bound is only M_t<=M_(t-1). A proof of
decay needs quantitative phase separation along the inverse-three orbit;
the Markov recurrence alone gives none. Fourier inversion of a half-block
has l1 coefficient norm O(t), so M_t=o(1/t) would already suffice for the
single-bit test. Arbitrary polynomial decay is stronger than necessary.

The proposed dual-Syracuse Monte Carlo test used 30000 independent parity
samples per p, 32 fixed odd frequencies through 63, and t through 200.
The largest sampled amplitudes at t=200 were about 0.0124, 0.0127, 0.0118
for p=0.5,0.75,0.9; this is the sampling floor of a maximum, not a bound
on all characters. Exhaustive weights and a floating FFT at p=3/4 through
t=18 found the largest primitive coefficient about 0.1812, at xi=19683,
while xi=1 was about 0.01065. This directly shows why the fixed-low-frequency
test does not verify a uniform Fourier estimate. These computations concern
the truncated inverse-parity residue with a final zero parity bit; it must
not silently be identified with the stationary law one level deeper.

The retained residue/normality probe uses J=1500, 1200 independent parity samples per
p. Eight-bit empirical entropies were near eight bits throughout; the mod-7
16-bit block chi-squares were 14.40 at p=0.5, 10.52 at p=0.75 and 2.03 at
p=0.9. Sample-level errors on
the digit-one means were about 0.0004. All chi-square figures are descriptive;
no independence of different blocks within a sample is assumed. No residue
reward cocycle or run-reward test supplied a certified parity-aware gain.

The positive combination of actual segments is sound. A
single universal tilted-normality premise does not settle all branches: automatic visibility is false,
the signed arithmetic lower bound is still separate, the critical branches
need different data, and TN2 is strictly stronger than local block laws.
The usable expanding repair is (B) plus a genuinely proved or hypothesized
far-end estimate, with (P) supplying a nonempty dominated positive class.
