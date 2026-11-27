---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/excursions
desc: Complete-block loss, growing departure, charged restart and zero-center return estimates; exact failure points of entropy and Fourier repairs.
tags: []
sources: []
created: 2026-10-28T19:44:17Z
updated: 2026-10-28T19:44:17Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/excursions

***

Use [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/_index|the one-path conventions]], the conditional [[theory/g1_tower/L3810_actual_word_phase_windows/_index|actual-word phase bounds of L3810]] and [[theory/g1_tower/L3811_phase_funded_fixed_bank_windows/_index|fixed-bank limits of L3811]]. The explicit two-logarithm input below is consumed through [[theory/g1_tower/L3803_uniform_floor_return_price/_index|L3803's return-price inequality]]. All new deductions have author standing. No assertion here excludes arbitrary-length returns or proves PC_h(b).

## Consecutive blocks and the last-edge loss

For a block [b,c), positivity gives

    B_bc = sum_(b<=i<c) 3^(S_c-S_(i+1)) 2^(N_i-N_b) C_i
          >= 2^(N_c-N_b-K_(c-1)) C_(c-1).

Thus its saving is at most the last edge's loss. For a partition into n
consecutive blocks, leaving the source as its own summand, the unprimitive
excess is exactly

    Ex = sum_blocks (block_clock-log block_toll) - log m_b.

Dividing all n+2 equation terms, including their sum, by the full gcd g
changes this excess by exactly (n+1)log g. The gcd is prime to six and
divides every block-boundary bank. On a full prefix it therefore divides
the fixed M. This proves E1 in its stated consecutive-block scope.

Two possible extensions are not justified:

1. E1 does not cover an interleaved grouping in which the bank shares a
   group with some carries. The common outside divisor can then exceed M.
   L1460 already supplies the counterexample, and the exact replay below
   confirms it. The extension to all fixed-dimensional constructions is false
   as an inference from E1; no universal impossibility theorem is obtained.
2. Positive subsums establish Evertse's condition (13). They do not
   establish Ru--Vojta's coefficient-field nondegeneracy. The moving-form page proves sufficient hypotheses in explicit scopes.

These corrections do not refute E1's actual formula.


## A bound uniform over growing departure windows

At a recurrent bank m_e=b put A=K_(e-1). L3811 gives K_e=o(A),
and L3810 gives

    a*zeta_e>=rho*A-1,   D_e>=zeta_e-K_e+2.

For every t>=1, with L_t=N_(e+t)-N_e, positivity gives the exact bound

    log m_(e+t) >= log b+aD_e-L_t
                 >= log b+rho*A-aK_e+2a-1-L_t.        (R1)

Unlike the fixed-r result, this is uniform over growing t. Until the
outgoing clock reaches theta*A, theta<rho, all encountered banks are
at least 2^((rho-theta-o(1))*A) times b.

A return m_f=b therefore requires

    L=N_f-N_e>aD_e>=(rho-o(1))*A,
    N_f/N_e>=1+(rho-o(1))*A/N_e.                      (R2)

The last ratio need not be bounded away from one: the arrival clock A
can be o(N_e). Even when it is bounded away, sufficiently long
excursions are not excluded. This gives a growing-window necessary bound; it does not prove PC_h(b).

## Restart phase price

The actual restarted source is M_e=3^w_e b, with zeta_e=d_e+w_e.
The restarted L3784 source and initial-depth price is at least

    (1+eps)log(M_e+1)+eps*a*d_e
      >= a*w_e+eps*a*zeta_e+(1+eps)log b
      >= a*w_e+eps*rho*A+(1+eps)log b-eps.            (R3)

A normalized bank valley is not automatically a cheap ordinary source.
The balanced-excursion calculations retain w_e and d_e separately.

## Zero-center fixed-bank returns

At m_e=m_f=b the complete normalized toll is

    B=b(2^L-3^T),  2^L>3^T,  g=b,
    Q=2^L-3^T,  W=(M_e+1)Q.

The two-logarithm lower bound retained in L3803 gives

    1-3^T/2^L > ln(2)/(720*T^13.3),
    log W > L+log(M_e+1)-13.3 log T-log(720/ln(2)).   (R4)

Since T<L/a, no fixed fractional price saving is possible at growing
fixed-bank returns with these zero centers. This prices the whole
excursion without assuming U_infinity exists. Fresh source and endpoint
centers remain outside this zero-center restriction.

Only one repeated-bank window occurred in these finite deep controls:
on the 2^25-1 history, [0,9) has b=1, (L,T)=(195,123), and
log W/L=0.980068. This finite saving is compatible with (R4)'s
logarithmic allowance; it does not persist as a linear asymptotic saving.

## Balanced windows

All windows with m_e<=1024 were tested. The exact inequality underlying the balanced-window test was verified without floating point:

    (f-e) 2^L m_f/B_ef
       >= min_(e<=i<f) (2^K_i m_(i+1)/C_i).

There were 29 such windows on phase-four K=6, 47 on K=8, and 27 on
2^25-1. Their counts with a positive balance after every displayed
source/phase/gcd charge but before the unknown C_epsilon were 1,2,9.
The largest respective margins were 1.376780, 3.248059, 8.978709 bits.
The largest K=6 margin is the single departure edge [1,2), not a growing
excursion. These finite margins give no control over C_epsilon and no
cofinal unbounded margin.

The first fixed-dimensional controls and the new growing departure bound
still leave the growing remainder of each excursion unpaid.

## The stronger staircase entropy proposal

The proposed inequality is

    sum_(i<j) log2 C_i >= (1-epsilon)N_j
        -(1+epsilon)log2(M+1)-epsilon log2(m_j)
        -A*j*log2(e*N_j/j)-B(epsilon).

It quantifies over positive normalized prime-to-six banks and tolls with positive integer exponents at least h. The proposed A is independent of the support length j. This is stronger than the same-history selection input; the bank envelope is also needed when using it to contradict the floor. **SMI is open, not proved or refuted.** Interpret its prime-to-six clause
as applying to the banks and C_i, not the summands carrying powers of 2
and 3. Repeating one fixed generalized cycle q times and dividing SMI
by q gives

    (1-eps)N-sum log C_i <= A r log(eN/r).

For eps<.01 this bounds

    (.99N-sum log C_i)/r
      <= -(.01-eps)(N/r)+A log(eN/r),

and the right side has a finite supremum. Thus SMI implies the parked
L3789 filter and a uniform cycle theorem, in addition to the needed
growing-clock exclusion. SMI and the earlier ESI have different written
quantifiers/entropy terms; no universal equivalence is asserted.

SMI is not the same-history supplier targeted here.
It remains a tested stronger candidate with an explicit unpaid cycle
target. The joint-center construction instead stays on the one actual growing-clock history and does not claim that a repeated cycle refutes L3797.

The bounded critical-clock falsification run fixed zeta_0=4, M<=127
prime to six, K=200..320, D=4..min(640,zeta+K-4), and d_next=2.
It scanned 1,337,171 first edges, with 44 passing the arithmetic floor,
one passing the necessary word-phase inequalities, and none passing
actual word membership. The one relaxed edge is from M=31 with
(D,K,C,zeta_next)=(130,211,
1547617453347379455614836780608302241250697022200057259165929,83).
Its score at eps=B=0 is 0.660672. The next beam level has no phase-feasible
edge. This restricted test does not estimate the optimal SMI constant.

The failed word requires G=209, o=207: only its first and last letters
are even. But the actual exit is 3^4*31-1=2510; after its first even
step the integer is 1255, whose next odd run has length 3, not 207.
This is an exact failure of the phase-only candidate, not a putative
Collatz counterexample.

**Baker/Stewart repair: fails at a specified height estimate.** The
natural adjacent-edge linear form is

    Lambda_i = log(2^K_i m_(i+1)/(3^D_i m_i))
             = log(1+C_i/(3^D_i m_i))>0.

Its third algebraic input is the reduced bank ratio m_(i+1)/m_i.
If d_i=gcd(m_i,m_(i+1)), then d_i divides C_i, so

    log H(m_(i+1)/m_i) >= log max(m_i,m_(i+1))-log C_i. (B1)

On the slow-ramp, macroscopic-bank case this is Theta(N_i), while
K_i,D_i,log C_i are o(N_i). A three-logarithm estimate therefore
charges the entire bank height times a logarithmic exponent factor.
It does not charge only the adjacent gap.

Stewart's proof obtains its useful induction because BOTH partial
coefficients have heights controlled by the preceding digit-gap
interval; his (8)-(9) feed that hypothesis into (11). Replacing those
coefficients by the bank ratio does not preserve this input. Factoring
out the bank gcd does not repair it, by (B1). On the exact regular
ramp, the terminal adjacent bank-ratio height is about 1309.826 bits,
against a terminal clock of 44 bits and toll 7.

Using two neighboring smooth summands instead avoids the bank ratio
but loses the small linear form: their ratio need not approach one.
Using a partial sum restores a small form but restores its macroscopic
coefficient height. No induction giving SMI, or a fast-ramp exclusion
of a proposed restricted fast-ramp rate, has been derived. The general
possibility of a different Baker construction remains open.

## Fourier support charge

For q=2^K let C range uniformly over the positive integers at most
H=floor(2^(.951K)) which are prime to six. Its support size is

    s=floor((H+5)/6)+floor((H+1)/6).

With normalized Fourier transform mu_hat, |mu_hat|<=1 and Parseval give

    sum_(xi mod q) |mu_hat(xi)|
       >= sum |mu_hat(xi)|^2=q/s.

The exact H were obtained by integer comparisons H^1000<=2^(951K).
The logarithms of this rigorous L1 lower bound at K=20,30,40,50,60
are approximately 2.565,3.055,3.545,4.035,4.525. A smaller coupled
support gives a larger support-based bound. Thus absolute-L1
bookkeeping itself carries an exponential-in-K toll, rather than
automatic pointwise equidistribution. This test does not rule out
phase cancellation between edge transforms; that would be additional
mathematics. A source-count estimate alone still does not exclude the
one fixed integer.

## Residue-count calibration and its limit

On the fixed-source envelope, a(S_j-N_j)+E_j<=c and E_j>=0, hence S_j<=N_j+c/a. For fixed positive exponents and tolls, one source residue modulo 2^N is forced:

    M=-sum_(i<j)2^N_i C_i 3^(-S_(i+1)) modulo 2^N.

There are at most binom(floor(N+c/a),j) positive ternary-count profiles of total at most N+c/a, and binom(N-1,j-1) positive binary-clock profiles of total N. The floor allows at most 2^(.951N) toll choices. Thus the residue count is at most their product, and its fraction is at most 2^(-.049N+2j log2(eN/j)+O(1)) for fixed c. When K_i tends to infinity, j log(N/j)=o(N). This is an upper density estimate, not a pointwise exclusion of the original ordinary integer or an equality of the coupled and generalized classes.

Random-model calibrations suggested cycle mean losses around 15--17 near edge clock 290, and slowly growing depth profiles with no macroscopic spikes. Neither an optimal entropy shape nor a quotient distribution theorem follows. These heuristics supplied test domains only; the argument does not assume them.
