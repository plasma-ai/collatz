---
name: theory/models_computation/L9886_uniform_lipschitz_readout_barrier/_proof
desc: "Author-recorded argument, with exact scope and remaining limitations."
tags: []
sources: []
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9886_uniform_lipschitz_readout_barrier/_proof

***

Author argument, not independently examined. This is a certificate-class
obstruction. It does not settle Collatz and does not exclude finite
lexicographic tuples of the nonlinear coordinates below.

## Exact statement

Let T be the halted shortcut 3n+1 map, U its positive ternary units, and

    f(n) = (q(n), bitlen(n), (v2(n-p))_(p in P)),

where q has finite range and P is a finite set of 2-adic centres at which
the displayed features are defined. Let W=(W_1,...,W_r) be finitely many
real additive readouts of complete finite ternary DFAs on canonical words.
Either reading direction is allowed, and boundary weights are allowed.
Suppose the scalar function

    F(n) = Psi(f(n), W(n))

satisfies, for one finite constant Lambda independent of f,

    |Psi(f,u)-Psi(f,v)| <= Lambda ||u-v||_infinity.

There is no delta>0 for which F(n)-F(Tn)>=delta on every n in U above one.
No lower bound on F is needed for this obstruction. In particular it
excludes an integer scalar rank, or a scalar on one fixed discrete lattice,
of this form. Each of finitely many local offsets may be arbitrary:

    max_i (W_i(n) + Phi_i(f(n)))

is 1-Lipschitz in its vector of readouts, uniformly in f. The same applies
to a finite min, compositions of fixed Lipschitz operations, and sums of
such expressions. An f-dependent unbounded Lipschitz constant is excluded
from the theorem's hypotheses.

## Input lemmas and their exact use

The argument uses two author-recorded elementary lemmas with self-contained derivations on [word concentration](word_concentration.md)
and [periodic tails](periodic_tails.md). It does not use Tao mixing or
random Syracuse images.

1. Inside one closed strongly connected component of a complete DFA,
   a free ternary head from a coprime arithmetic progression of modulus
   with log O(s), with log interval width L+O(s), L=ceil(s^(5/4)), has

       W(head) = mu * log_3(interval width) + o_P(s).

   This is uniform over the incoming state. It holds simultaneously for
   finitely many images of ONE free integer parameter; a union bound,
   not independence, supplies a good parameter.
2. For every epsilon>0, choose a FIXED h sufficiently large. A length-j
   ternary tail equal to -2^(-h) modulo 3^j has, uniformly in phase and
   incoming state within that component, cost

       mu*j + error,  |error| <= epsilon*j + O_h(1).

   This follows from the exact period 2^(h-2) and the uniform finite-block
   laws of powers of three modulo 2^h, together with the extremal
   starting-state block bounds. Reverse reading obeys the same estimate.

The finite Markov-chain Poisson equation proves the deterministic block
bound; the periodic statement does not require a synchronizing word.
All constants may depend on the fixed machines, h, and number of blocks.

## Construction

Choose a fixed parity word w of length d that is not an initial parity
word of any centre in P. There is one once 2^d>|P|. The parity-vector
map is a 2-adic isometry: two integers following the same first j parity
letters have their difference multiplied by an odd number and divided
by 2^j. Thus all sources with prefix w have the same finite vector of
centre valuations. Write a for the number of odd letters of w.

Take products of the readout automata separately for MSB and LSB reading,
choose a reachable closed strongly connected component in each, and fix
a finite prefix entering it. The MSB prefix defines an open mantissa
interval. The LSB prefix is a unit residue u modulo 3^r. Choose h as in
input lemma 2, also satisfying -2^(-h)=u modulo 3^r. This is possible
because powers of two run through all units modulo 3^r and h can grow
in that one residue class. If there are no LSB readouts set r=1 and
choose the corresponding unit residue; no machine constraint is needed.

Use M macroblocks

    B_i = w E^(k_i) O^(j_i) E^h.

Let J_i and K_i count all odd and all native steps before endpoint i;
J_0=K_0=0. For a small fixed eta>0 choose integers j_i near R^i*s so
that, after defining

    K_(i+1) = floor(J_(i+1)*log_2(3)),
    J_(i+1) = J_i+a+j_i,
    k_i = K_(i+1)-K_i-d-j_i-h,

one has 0 <= J_(i+1)*log_2(3)-K_(i+1) < eta. A finite eta-net of the
irrational rotation log_2(3) gives j_i=ceil(R^i*s)+O_eta(1), uniformly
in the previous phase. For large s, k_i is positive and is
(log_2(3)-1)j_i+O(1). Hence all endpoint multiplicative factors

    3^(J_i)/2^(K_i)

lie between 1 and 2^eta. In contrast with growing-size blocks, the long even run pays back the size growth, and occurs
BEFORE the final odd run, preserving that run's periodic ternary tail.

Append one further copy of w after the last endpoint to fix its local
valuations too. The complete parity word has length K=O(s), since M
and R are fixed before s tends to infinity. The parity congruence is
one class modulo 2^K. Intersect it with n_0=u modulo 3^r and a fixed
subinterval I_L inside the chosen MSB prefix interval at ternary
length L=ceil(s^(5/4)). CRT gives a nonempty arithmetic progression
with exponentially many representatives in I_L.

Every endpoint comes from that SAME n_0. Additive affine corrections,
and every intermediate iterate, are bounded using the fixed total
parity precision O(s); n_0 has logarithmic size L much larger than s.
Consequently all iterates exceed one. Every iterate is a unit. The
endpoint correction divided by n_0 tends to zero. Shrinking I_L once
and then choosing eta small keeps every endpoint within the same MSB
prefix interval and the same ternary digit length. Their binary lengths
have at most two values, since their size ratio is eventually below two.
No independent endpoint realizer or relaxed source cone has been used.

The final O^(j_i) E^h part of B_i gives the exact congruence

    2^h n_(i+1)+1 = 0 modulo 3^(j_i).

Thus its newest j_i low ternary digits are the controlled periodic tail.
Beyond that tail there are only J_i+a+r older fixed digits. All further
digits form a head, whose AP modulus is 2^(K-K_(i+1)) after removal of
the fixed 3^(J_(i+1)+r) tail. Its logarithmic interval width is

    L - (log_3 2) K_(i+1) + O(1)
      = L - J_(i+1) + O(1).

For LSB reading, the controlled low prefix enters the chosen closed
component before any long tail; for MSB reading, the common high prefix
does so before the head. The head lemma is uniform over its incoming
state. Fixed boundary prefixes and final prices cost O(1).

## Quantitative contradiction

For each readout, combine the head estimate, the newest periodic tail,
and the absolute weight bound on the older tail. Simultaneously for
i=0,...,M, with probability tending to one in the free AP parameter,

    |W(n_0)-mu L| = o(s),
    |W(n_(i+1))-mu L|
       <= epsilon*j_i + C*(J_i+a+r) + o(s) + O_h(1).

These are vector bounds in the maximum norm, after taking the largest
constant over the finitely many readouts. Choose R sufficiently large
that C*J_i <= epsilon*j_i+O(1). Since M is fixed, all o(s) errors can
be made smaller than epsilon*s on one common source. We obtain

    ||W(n_(i+1))-mu L|| <= 3 epsilon*j_i

for all i and the analogous epsilon*s bound at n_0. The intermediate
tuple mu L is only a comparison vector, not the value of an independent
integer.

Let Q be the size of the range of q, and set M=2Q. All M+1 endpoints
have identical valuations and at most two binary lengths. Two endpoints
n_s,n_t with s<t therefore have identical f. Their native separation
D=K_t-K_s is at least j_(t-1). The displayed estimates give, enlarging
s once more if necessary,

    ||W(n_s)-W(n_t)|| <= 8 epsilon*j_(t-1) <= 8 epsilon*D.

Choose epsilon with 8 Lambda epsilon < delta. Uniform Lipschitzness
then gives |F(n_s)-F(n_t)| < delta*D. Summing the supposed native
payment over that one literal segment gives F(n_s)-F(n_t)>=delta*D,
a contradiction.

## Limits of the conclusion

* The result is scalar. Lexicographic payment does not sum to delta*D
  in one scalar coordinate. A finite tuple of unbounded max-form
  coordinates needs a separate argument.
* Polynomial readout interactions, H times a readout, squared centered
  readouts, and f-dependent unbounded slopes are not uniformly
  Lipschitz. They remain outside this theorem.
* No assertion about arbitrary non-smooth recovery of all transition
  counts follows. The finite count-feature search is a separate test.
* This theorem does not require the lower bound, but the proposed rank
  still would need one to imply termination.
* The signed 3x-1 and quinary 5x+1 controls are excluded from strict
  scalar or tuple descent by their exact positive cycles. The proof
  above is stated for ternary readouts of 3x+1; no unproved transfer of
  its ternary-tail calculation to 5x+1 is claimed.

## Finite pivotal test

The native recipe and two exact rational readouts are retained by [[theory/models_computation/L9884_joint_halving_reserve/_index|L9884]].
Its evidence replays every native parity and halt guard of the 24-block,
22810-bit positive source. Measured endpoints 1 through 24 have
(q,H,b)=(1823,22810,0,1,0); both fixed linear readouts increase from
endpoint 1 to endpoint 2, separated by 485 native steps. Hence arbitrary
local offsets cannot repair the maximum of those two pieces. This finite
witness supports the construction but does not replace the analytic
head/tail estimates above.
