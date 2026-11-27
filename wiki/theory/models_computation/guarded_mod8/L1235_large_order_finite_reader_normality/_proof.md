---
name: theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_proof
desc: "Character sums and a cyclic Poisson argument prove finite-reader normality for large-order composite tails."
tags: []
sources: []
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:32:00Z
---

# theory/models_computation/guarded_mod8/L1235_large_order_finite_reader_normality/_proof

This author proof extends the hypothesis of L1225, and gives a
finite-state transfer that includes the synchronizing lifts used here.
It does not supply suitable Collatz denominators or boundary relevance.

## Statement

Let p tend to infinity through odd primes, let P=ord_p(2), and suppose

    P / (sqrt(p) (1+log p)) -> infinity.                         (H)

Take ANY numerator c nonzero modulo p and the most-significant-first
periodic binary tail of c/p (either sign, after its finite preperiod).
Fix a finite deterministic reader with transitions f_0,f_1 whose graph
is strongly connected. Repeat the binary period until the reader is on
a joint periodic cycle. Then its state frequencies, and its state plus
any fixed finite forward-window frequencies, converge to their stationary
fair-bit rates, uniformly in c and in the chosen reader cycle.

For example, P>=p^(1/2+epsilon), epsilon>0 fixed, suffices. A bounded
index (p-1)/P also suffices; full multiplicative order is unnecessary.
The conclusion does not hold for an arbitrary reducible reader with a
guessed distribution across its distinct closed classes. Apply it in a
specified strongly connected compatible class instead.

## 1. Uniform window bound on each multiplicative coset

Put H=<2> in F_p^*, |H|=P and index r=(p-1)/P. The normalized reversed
binary carries form a multiplicative coset cH/p. A binary h-window
specifies a half-open dyadic interval of length 2^(-h). For every h,

    delta_h <= 2/p + sqrt(p)(1+log p)/P =: Delta_p,            (1)

where delta_h is the largest absolute frequency error of an h-word.
In particular Delta_p tends to zero under (H), uniformly over cosets.

Here is a derivation of the exponential-sum input. For t nonzero modulo p,
orthogonality over the r multiplicative characters trivial on H gives

    S(t)=sum_(x in cH) exp(2 pi i t x/p)
        =(1/r) sum_(chi trivial on H) chi(c)^(-1)
                     sum_(x!=0) chi(x) exp(2 pi i t x/p).

The trivial character contributes -1. Every other inner sum has squared
absolute value p: substitute x=u y in its squared norm, then the inner
sum over y!=0 is p-1 for u=1 and -1 otherwise, and sum_u chi(u)=0.
Therefore |S(t)|<=(1+(r-1)sqrt(p))/r<=sqrt(p).

For an interval I in {0,...,p-1}, finite Fourier inversion now gives

    |#(cH intersect I)-P |I|/p|
      <= (sqrt(p)/p) sum_(t!=0) |sum_(x in I) exp(2 pi i t x/p)|
      <= sqrt(p) sum_(d=1)^((p-1)/2) 1/d
      <= sqrt(p)(1+log p).

The middle inequality is the geometric-sum bound
|sum_I exp(2 pi i t x/p)|<=p/(2 min(t,p-t)); use
sin(pi d/p)>=2d/p. Replacing |I|/p by the dyadic interval's length
costs at most 2/p. This proves (1), including its normalization by P.
Nothing here averages over different numerator cosets.

For completeness, a negative rational's normalized two-adic division
carry c lies in (-p,0). Its update is

    c'=(c-(c mod 2)p)/2.

Modulo p this is multiplication by 2^(-1). Reversing the carry cycle
therefore gives doubling modulo p, and the bit is the half-interval
indicator of the reversed normalized carry. This proves the dyadic
interval interpretation for the numeral orientation used in the wall
comparison, rather than substituting an unrelated real digit stream.

## 2. A finite-state transfer with no aperiodicity assumption

Let Q=(F_0+F_1)/2 be the reader's stochastic matrix and pi its stationary
probability. For a fixed real state function f with pi(f)=0, choose z
with (I-Q)z=f. Such a z exists even if Q is periodic: its harmonic
functions are constant by the maximum principle on a strongly connected
finite graph, so the image of I-Q is exactly the pi-mean-zero subspace.

Under fair independent bits, started at ANY state x,

    sum_(t=0)^(L-1) f(X_t)
       =z(X_0)-z(X_L)
          +sum_(t=0)^(L-1) [z(X_(t+1))-Qz(X_t)].             (2)

The last summands are martingale differences bounded by 2||z||_infinity.
Their orthogonality gives E|sum f(X_t)|<=2||z||(1+sqrt L).
If the reader has s states, the maximum over all possible starting
states has expectation at most s times this bound. Hence, writing

    B_L(w)=max_x |L^(-1) sum_(t=0)^(L-1) f(f_(w[0:t])(x))|,

we have E_uniform B_L <= C_f/sqrt L, with a constant depending only
on the fixed reader and f. Also B_L<=||f||_infinity.

Now take ANY cyclic bit word with a compatible cyclic state path, and
let nu be its empirical state law over a complete joint period. If all
L-window errors are at most delta_L, cyclic double counting gives

    |nu(f)|
      <= average_(cyclic starts) B_L(window)
      <= C_f/sqrt L + ||f||_infinity 2^L delta_L.             (3)

Each position contributes to exactly L windows, so no noncyclic endpoint
error is needed. Crucially the maximum over starting states handles the
correlation between a window and its ACTUAL prefix state. One cannot
replace that state by an independent stationary draw without this step.

Under (H), choose L=floor((1/2)log_2(1/Delta_p)), after Delta_p<1/4.
Then L tends to infinity and 2^L Delta_p<=sqrt(Delta_p), so (1)--(3)
give the asserted uniform state convergence. When P>=p^(1/2+epsilon),
the resulting bound is O_(reader,epsilon)(1/sqrt(log p)).

For a fixed ell-window, use the finite enlarged reader whose state is
(x,b_0...b_(ell-1)) and whose next fair bit a sends it to

    (f_(b_0)(x), b_1...b_(ell-1) a).

Its graph is strongly connected: after the stored word, a path in the
original reader can steer to any desired new initial state, and the
desired stored word can then be appended. Its stationary measure is
pi(x)2^(-ell), by direct substitution. Its state at a cyclic position
records exactly the original state and the next ell input bits. Apply
(3) to this enlarged reader. Periodic length factors are included;
there is no unjustified spectral-gap assumption for them.

## 3. Consequence for the specified reset comparisons

For any fixed family of bounded unkillable components satisfying the
repaired comparison's structural hypotheses, first restrict to its actual strongly
connected joint state class. The finite ordinary reader and finite
group-lift states form one finite reader. The preceding theorem gives
their joint state and fixed-window frequencies on EVERY nonzero coset.
The top rates used here must already have been identified with the
stationary fair-bit rates of this class; their arithmetic support
identification still consumes the preceding endpoint interfaces.

A fixed common reset word Q has positive fair frequency, so it occurs
in every such tail for sufficiently large p. Thus the required periodic
minimum-ideal entry holds in this setting. A backward minimum column
is determined by a finite future window whenever that window contains
Q; the fair probability of absence decays geometrically. Fix a cutoff,
apply finite-window normality, then let the cutoff increase. This proves
convergence of the finitely many reduced macro rates in the bounded
reset classes. It does not justify an unbounded weighted macro tail.

Suppose, in addition, an infinite sequence of ACTUAL cyclic 111-free
Collatz walls has prime denominator p_j=3^(k_j)-2^(m_j), numerator
nonzero modulo p_j, satisfies (H), and has a fixed growth allowance

    lambda_j=k_j log_2(3)/m_j >= 1+epsilon_0, epsilon_0>0.

For each fixed finite collection of relevant pooled cells with positive
fair rates a_d, their actual frequencies f_(j,d) tend to a_d. Therefore
for all sufficiently large j,

    k_j log_2(3) a_d - m_j f_(j,d)
      =m_j (lambda_j a_d-f_(j,d))>0

simultaneously. This replaces the full-order-prime input by a weaker
large-order-prime input for these conditional wall comparisons.

## 4. Composite denominators: no prime supply is needed in the hypothesis

The same argument has a composite version with an elementary loss. For
odd q>1 write

    P=ord_q(2), A(q)=sum_(d divides q) d^(-1/2).

For each unit numerator, the window bound becomes

    delta_h <= 2/q + sqrt(q) A(q)(1+log q)/P =: Delta_q.       (4)

Thus the prime assumption above can be replaced by

    P / (sqrt(q) A(q)(1+log q)) -> infinity.                 (HC)

Here q is the REDUCED denominator of the actual rational center. Using
A(q)<=tau(q) gives a more conservative entirely rational divisor bound.
For every fixed epsilon>0, P>=q^(1/2+epsilon) suffices as q tends to
infinity: tau(q)<=C_eta q^eta for every eta>0. An elementary proof of
the latter is to use a+1<=2^a<=p^(eta a) for all sufficiently large
primes p, and absorb sup_a (a+1)/p^(eta a) for the finitely many small
primes into C_eta.

Here is a derivation of (4), including imprimitive characters and
nonunit Fourier frequencies. For a multiplicative character chi of
U(q), let

    G_chi(t)=sum_(x in U(q)) chi(x) exp(2 pi i t x/q).

For unit t, substitution shows |G_chi(t)|=|G_chi(1)|. Parseval over ALL
additive t gives sum_t |G_chi(t)|^2=q phi(q), so the phi(q) unit terms
already imply |G_chi(1)|<=sqrt(q). No primitivity assumption occurs.

For arbitrary nonzero t, put d=gcd(t,q), q'=q/d. The reduction
U(q)->U(q') is onto, with every fiber of size kappa=phi(q)/phi(q')<=d.
Surjectivity follows by choosing a lift avoiding the primes that divide
q but not q'; each residue class modulo q' has d lifts, which also
proves kappa<=d. If chi is nontrivial on its kernel, the sum over each
fiber vanishes. Otherwise chi factors through U(q'), and

    |G_chi(t)|=kappa |G_chi'(t/d)|<=kappa sqrt(q')<=sqrt(q d).

Orthogonality in the finite abelian group U(q), for its subgroup <2>,
now implies the same bound |S(t)|<=sqrt(q gcd(t,q)) for the additive
sum over any unit coset c<2>. Fourier inversion for an interval I gives

    |#(c<2> intersect I)-P |I|/q|
      <=sqrt(q) sum_(1<=t<=q/2) sqrt(gcd(t,q))/t
      <=sqrt(q) sum_(d divides q) d^(-1/2)
                         sum_(1<=j<=q/(2d)) 1/j
      <=sqrt(q) A(q)(1+log q).

The second line uses sqrt(gcd(t,q))<=sum_(d divides gcd(t,q)) sqrt(d).
The dyadic interval rounding term is again at most 2/q. This proves
(4). The finite-state transfer in Section 2 is unchanged, so all of
Section 3 holds under (HC) for actual reduced composite denominators.
The fair-bit stationary law has no extra factor phi(q)/q: the interval
count is normalized by the coset size P, not by the number of all units.

## 5. Counterexample checks, remaining input and limits

* Reducibility is essential: f_0=f_1=identity on two states preserves
  its starting state on every normal input. There is no uniform law
  across the two closed classes.
* One-letter balance is insufficient even for an irreducible reader:
  if both letters flip two states, the cyclic word 01 has balanced
  digits but its (state,bit) law occupies only two of the four atoms.
  The proof uses normality of increasingly long windows.
* Merely calling a period long is insufficient. At p=127, P=7, one
  nonzero carry coset has a period with one 1 and six 0s. It is not
  close to the fair law. This example fails the large-order scale.
* The finite failure at p=9492289, index 32, is compatible with this
  asymptotic theorem. Its bound and reader constants do not certify
  any positive bracket at that particular p.

An unbounded sequence of admissible walls with the displayed large-order
condition on reduced denominators and fixed growth allowance is UNKNOWN HERE.
The composite extension removes the prime restriction but does not
prove this order supply. It also supplies neither common-boundary
positive relevance nor a comparison for accepted unbounded weighted
components. The arithmetic and relevance gaps remain separate.

The finite-state and character-sum arguments concern arbitrary finite
bit words and do not themselves distinguish the Collatz controls.
Only the subsequent actual positive guarded wall comparison uses the
Collatz map. Both positive control cycles remain uncertified, and no
statement about an infinite positive Collatz orbit follows from a
negative rational center.
