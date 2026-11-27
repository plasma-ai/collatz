---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_original_preparations
title: "Original-source preparation budgets and changing return centers"
desc: "Least-source scope, replenished odd units, exact repeated-word prices, and the open changing-center H1 preparation budget."
tags: []
sources: []
created: 2026-10-28T08:38:29Z
updated: 2026-10-28T10:43:29Z
---

# Original-source preparation budgets and changing return centers

***

Use T(x)=x/2 for even x and (3x+1)/2 for odd x.
For the paired applications, X_t=T^(t+1)n, Y_t=T^t h,
h=(n-1)/2, a=s_n(t+1)-s_h(t), p=3^max(a,0), q=3^max(-a,0),
and c=q(X+1)-p(Y+1). The general fixed-word price below does not
require the paired application. At actual parities f=X mod2,e=Y mod2,
a'=a+f-e, k=f+min(a,0)-min(a',0), and
c'=[3^k c+q'(1-f)-p'(1-e)]/2. Initially (a,c)=(1,0),
and f=(e+c) mod2. These formulas determine the finite forced words.

Put d_z(t)=v2(T^t z+1) and D_z(t)=sup_(u>=0)[3d_z(t+u)-2u].
H2 means finite liminf D_z; H1 is its complement. The target is to
exclude an ordinary divergent H2 source. The carry and phase consumers
retain their explicit conditional premises.

## One-sided divergence transfer


Use T(x)=x/2 for even x and (3x+1)/2 for odd x. Write

    G_z(t)=3^s_z(t)/2^t,  Z_t=T^t(z)+1.

At odd steps Z'=3Z/2. At even steps Z'=(Z+1)/2. Therefore

    Z_t/G_z(t)=z+1+sum_(j<t, T^j(z) even)1/G_z(j).             (1)

All summands are nonnegative. For an ordinary divergent source, its
states never repeat. [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000's finite reciprocal estimate]] applies to every
finite prefix, so the reciprocal sum is finite. The identity

    T^t(z)/G_z(t)
      =z product_(j<t, T^j(z) odd)(1+1/(3T^j(z)))

has a finite positive limit. Thus G_z(t) tends to infinity. This
re-derives the consumed part of L4880 directly from the written L6000
proof; it does not promote either result's standing.

For n odd, h=(n-1)/2, and

    a_t=s_n(t+1)-s_h(t),

the multiplier identity is

    G_h(t)=2*3^(-a_t)*G_n(t+1).                               (2)

If a_t<=K eventually and n diverges, equations (1)-(2) give

    Y_t+1 >= (h+1)G_h(t)
            >= 2(h+1)3^(-K)G_n(t+1) -> infinity.

The symmetric lower bound on a transfers divergence from h to n.
The half-source relation is not needed for this comparison of two
ordinary orbits; it supplies the particular sources used by this route.

### A control-compatible proof without a ternary completion estimate

For the positive shortcut map with any odd multiplier m>=3, the same
one-sided transfer is valid. If the alleged nondivergent companion were
bounded, it would be eventually periodic. On a positive cycle of length l
and weight r,

    1=(m^r/2^l) product_(cycle odd x)(1+1/(m x)),

so r/l<log_m 2. If x_t tends to infinity, its exact logarithmic product
has additive correction o(t), because log(1+1/(m x_t)) tends to zero.
Consequently

    s_x(t) >= t log_m 2-o(t).

It cannot have an eventually bounded-above odd-count discrepancy from
that periodic companion. This proves the transfer by contradiction and
does not assume a quinary analogue of L6000.

This matters for the controls: the transfer alone is not a
3x+1-specific exclusion mechanism, and gives no quinary convergence.

## 2. Least divergent source: PROVED, with its horn retained

Suppose any positive ordinary orbit diverges and let N be the least such
source. It is odd. If N=1 mod4 and N>1, then

    T^2(N)=(3N+1)/4<N

would be a smaller divergent source. Since 1 is periodic, N=3 mod4.
Its half-source H=(N-1)/2 is smaller and nondivergent.

For this deterministic map on positive integers, nondivergence implies
eventual periodicity: failure to tend to infinity gives infinitely many
visits to a finite set; a repeated value then gives an eventual cycle.
There is no third unbounded-but-nondivergent ordinary behavior.

Let the companion cycle have length l and odd weight r. Its product
identity gives 3^r<2^l, hence

    s_H(t)=(r/l)t+O(1).

Using G_N(t+1), one obtains the exact asymptotic identity

    a_t=t(log_3 2-r/l)+log_3 G_N(t+1)+O(1).                  (3)

The coefficient of t is positive and G_N tends to infinity. Thus a_t
tends to positive infinity at least linearly. A direct o(t) version of
the preceding argument also proves the linear escape without L6000.

Every iterate of N is at least N. Both that assertion and the eventual
periodicity of H use ordinary integrality and minimality. They are not
properties of a freely chosen word or positive real affine shadow.

### What this does, and does not, do for L528

Let n instead be the least divergent H2 source, as the brief requires.
Its smaller h is either eventually periodic or divergent H1. If h is
divergent H1, the least divergent N exists below n and is itself H1.
The preceding theorem puts N, not the original H2 source n, on the
periodic-companion branch.

Accordingly:

* Excluding the configuration of every least divergent N, irrespective
  of its horn, is equivalent to L529.
* Excluding a least divergent H2 source with periodic half-companion is
  equivalent to L528 conditional on L527.
* Without L527, that exclusion leaves the actual possibility that n has
  a smaller divergent H1 companion. Nothing proved here turns the smaller
  H1 N into an H2 source.

The first two reductions are proved. The inference that the H1 preparation
branch is unnecessary for the commissioned L528 argument is unsupported.
It would require L527 or an additional horn-preserving reduction, neither
of which is available. No actual divergent Collatz counterexample is
asserted to establish this logical scope correction.

## 3. Periodic companion: exact elimination PROVED, exclusion OPEN

After Y enters its cycle, Y_t and s_h(t) are determined by the finite
cycle and its phase together with t. At a_t>=0,

    c_t=(X_t+1)-3^a_t(Y_t+1),
    c_t = X_t+1 mod 3^a_t.                                   (4)

Thus the pair's carry variables can be expressed using the original
input orbit and fixed finite companion data. The periodic boundary
identity in the carry argument is consistent with this elimination.

That algebra does not prove that no useful inequality, congruence, or
source-preserving operation can use those data. In particular, the
integral relationship h=(n-1)/2 and the fact that h's actual history is
periodic remain predicates on the original n. Eliminating a variable
does not prove that all estimates involving it are redundant.

The carry argument's earlier warning still applies: relative equivalence to
L528 or cancellation in a subtraction is not an impossibility theorem
for arithmetic repairs. GAP C remains open. Its equivalence at the
stated scopes is not an independent keystone ruling.

### T2: the whole original ladder

Write n+1=2^d u with u odd. The literal lower rungs

    n_k=2^k u-1, 0<=k<d, n_k>0,

satisfy

    T^k(n_k)=3^k u-1.                                        (5)

For a least divergent N, each lower rung is eventually periodic, and
so is its endpoint in (5). The union of all these finite ordinary
histories is finite, because there are only d lower rungs. A divergent
input eventually lies above the maximum of that union. Consequently
the direct attempt to force a collision with this finite bank adds no
cofinal collision supplier. It would need a new operation producing
additional related sources or a separate quantitative bound.

For a least H2 n, lower rungs need not all be periodic; a divergent
lower rung must instead be H1. Assuming their periodicity here would
again import the missing horn exclusion.

First tests replayed the full ladders of 27, 23547, 17023, and
2^d-1 for d=8,12,16,24,32. Every tested rung reaches 1 and every
identity (5) holds exactly. These are fixed complete finite histories.
They do not turn the finite-bank collision attempt into an asymptotic
theorem, and do not rule out arithmetic operations beyond that attempt.

## 4. the inverse-tree inference fails at source-conditioned windows

For a positive endpoint x, let B_H(x) contain its positive ordinary
predecessors reachable through paths whose values are at most H. The
predecessors are 2x and, when x=2 mod3, (2x-1)/3.

**Record-window lemma.** If x=T^q(n) is a record high on one actual
history, then n belongs to B_x(x): reverse the actual prefix, whose
every value is at most x. If n is least in its common-future class,
the minimum of B_x(x) is exactly n. A divergent orbit has cofinally
many record highs x with x/n tending to infinity.

This is a direct proof. It uses the original prefix that the random
endpoint sample omitted. For a hypothetical least bad n the equality
of the backward minimum with n follows from minimality; it does not
produce a predecessor below n.

There is also a fully explicit family of finite ordinary controls:

    n_d=2^d-1,
    x_j=3^j 2^(d-j)-1, 0<=j<=d,
    T(x_j)=x_(j+1),  x_d=3^d-1.

Every step is odd and the values strictly increase. Hence

    min B_(x_d)(x_d) <= 2^d-1,
    x_d/(2^d-1) -> infinity,
    limsup log(min B_(x_d)(x_d))/log x_d <= log_3 2.

This refutes any universal version of the proposed large-endpoint
minimum barrier with exponent above log_3 2. It does not refute a
carefully stated probabilistic prediction for randomly selected endpoints.

Complete deterministic inverse trees were enumerated at cap factors
1,4,16. Some of the exact rows are:

| Endpoint | Cap factor | Minimum | States in the complete tree |
| --- | --- | --- | --- |
| 41 | 1 | 27 | 2 |
| 242 | 1 | 27 | 33 |
| 4616 | 1 | 27 | 1171 |
| 4616 | 16 | 27 | 17885 |
| 6560=3^8-1 | 1 | 255 | 54 |
| 531440=3^12-1 | 1 | 4095 | 185 |
| 531440 | 16 | 4095 | 2570 |

All fifteen searched trees completed below the 300000-state limit.
In the complete original history of 27, 4616 is the record at clock
45. The source-conditioned check includes the complete histories of
23547 and five additional originals, with the last original retained
from L4887's two-burst construction.

Consequences for GAP D:

* The inference that late exact descent is plausible only within a
  bounded factor of the original is not justified by an unconditioned random endpoint
  sample. Its deterministic strengthening is false by the family above.
* No strict descent is supplied. The required missing event is an
  ordinary predecessor or paid coupled source BELOW n, preserving the
  relevant future. Recovering n itself is automatic and insufficient.
* No larger random census is needed to resolve this flaw. The exact
  record-window proof already identifies the missing conditioning.

L4280's fixed finite-block hypothesis and L4281's continuous universal
preservation hypothesis still do not classify this orbit-restricted
operation. No such classification was inferred here.

## 5. Attack on the fixed-original H1 preparation gap

On consecutive actual companion runs, let

    Y_(t_j)+1=2^ell_j u_j,

with u_j positive odd and b_j intervening even steps. Exact iteration,
retaining the same original h, gives

    3^ell_j u_j+2^b_j-1=2^(b_j+ell_(j+1))u_(j+1).            (6)

Writing the complete original affine prefix as (3^s h+C_j)/2^t,

    2^(t_j+ell_j)u_j=3^s(t_j)h+C_j+2^t_j.                   (7)

These identities do not choose fresh units. With
eps_j=(2^b_j-1)/(3^ell_j u_j), their cumulative ledger is

    sum_(j<J)[b_j+ell_(j+1)-log_2(3)ell_j]
      =log_2 u_0-log_2 u_J+sum_(j<J)log_2(1+eps_j).           (8)

The attempted source budget was to charge new congruence precision to
unused original bits or a depleted odd unit. The charge is false:
at n=17023, h=8511, t=27, all 15 original bits are already fixed and

    Y=8191, ell=13, u=1, b=1, ell_next=1,
    u_next=398581, 3^13+1=4*398581.

The actual paired state there is X=73711, a=2, c=-16. It keeps the
displayed input floor through the burst and ends at t=40 with
(X,Y,a,c)=(177110,1594322,-2,-324). The unit has been replenished
by actual arithmetic, without choosing another source.

Complete-source tests find 26 preparations after the last original bit
on n=17023, totaling 113 next-congruence digits. On n=23547 the
corresponding figures are 24 and 95. The literal 79-bit original
590938707794285061734395 has 98 such preparations and 382 digits.
These quantities deliberately test the naive digit charge; they are
not a claim that those dependent congruences are independent information.
All seven tested pairs converge.

### Repair attempt: charge the finite normalized mass

On an eventually negative escaping carry tail write E=c/q, C=-E>0,
z=C/G, and k=J/(qG), where J=q(1-f)-p(1-e). The exact recurrence is

    z_(t+1)=z_t-k_t.                                         (9)

At an inward event its expenditure in L4885 is k_t/z_t. Ordinary
completion bounds sum |k_t| on a bounded-lag tail. Under Delta=0,
however, z_t tends to zero. Absolute summability cannot be substituted
for relative summability. The exact scalar control

    z_t=1/(t+1), k_t=1/((t+1)(t+2))

has sum k_t=1 and sum k_t/z_t=infinity. L4887 supplies the analogous
phenomenon inside its formal integer-carry interface, but supplies H2
on both tracks rather than the required H1 companion.

Ordinary divergence makes sum log(1+eps_j) in (8) finite by
completion, but neither bounds log u_J nor gives the left side a
useful positive sign. Thus the second repair also stops at an exact
missing inequality. It is not a counterexample to the desired fully
coupled source-dependent theorem.

The remaining input is a bound on the relative inward expenditure,
or a cofinal bounded carry/potential subsequence, for one actual least
H2 n and its actual H1 h. It must use the complete input quiet envelope
and both original prefixes to control the replenishment in (6)-(8).
Finite normalized mass, a source bit count, and freely prescribed
formal units do not supply that input.

## 6. Controls and integrality

For 3x-1, 5->7->10->5 has multiplier 9/8 per circuit. In the
native coordinate x-1 the even kick is negative. In particular the
normalized shifted coordinate falls from 4 to 32/9 over this cycle;
the positive lower bound used in (1) does not transport.

This is a counterexample to transporting the positive-kick inequality,
NOT a counterexample to a divergence-only transfer lemma: the cycle is
not divergent. It therefore supplies no counterexample to the
divergence-transfer statement. No divergent 3x-1 counterexample to that
statement is supplied here. The cycle product inequality also reverses sign.

L4280's native inverse-sign control remains valid:
(2/3)^j(y+1)-1 eventually becomes negative for fixed positive y,
while (2/3)^j(y-1)+1 stays positive for y>=1.

For 5x+1, the homogeneous odd coordinate is x+1/3, or the integral
coordinate 3x+1. Its even kick is positive. The direct periodic-cycle
proof in section 1 establishes the one-sided transfer, so this lemma
alone gives no quinary exclusion. The initial half-source defect in
the fractional coordinate is 5/3, independent of n; it cannot be
removed by a congruence on n. More generally that defect for (m,sigma)
is m(m-2-sigma)/(2(m-2)), zero for (3,1), three for (3,-1).

Ordinary integrality is used in finite-set recurrence, the existence of
a least bad source, L6000's distinct-state residue count, and the
original prefixes (5)-(7). The finite tree and unit tests keep every
source fixed through its entire tested future. No freely chosen word,
2-adic control, or varying completion is substituted for one infinite
ordinary orbit. H1 of an ordinary hypothetical companion is used only
with its additional divergence and actual pairing, not inferred from
any finite sample.


## Occupation and original repetition prices

Suppose eventually |a_t|<=K and |c_t| tends to infinity. Write N_j for
the number of times with 2^j<=|c_t|<2^(j+1). Since |J_t|<=3^K,

    sum_t max(0,-J_t/c_t) <= 3^K sum_j N_j/2^j

apart from a finite initial segment. Thus a source-dependent bound
N_j<=C(n,K)2^((1-delta)j), with delta>0, would contradict
[[theory/g2_divergence/L4885_escaping_carry_inward_mass/_index|L4885's necessary infinite inward mass]] on
the zero-defect branch. This is a sufficient target, not an established
estimate or a claim that it is strictly weaker than the win.

Ordinary endpoint distinctness does not imply carry-state distinctness.
On the complete ordinary pair from n=17023, h=8511, there are returns

    t=26: (X,Y,a,c)=(147422,16382,2,-24),
    t=28: (X,Y,a,c)=(110567,12287,2,-24);

both words are 01, with multiplier 3/4. There is also a return of
(a,c)=(1,-9) between t=12 and t=69. The minimum displayed X value
through these respective returns is 25535 and 18935, both above n.
Thus even the entire displayed input floor does not make the carry
projection injective. Neither example is an H1 divergent companion.

Standing: the implication from a summable occupation estimate is PROVED;
the distinct-carry shortcut is FALSE; a useful occupation estimate for
the actual hypothetical H1 companion is OPEN.

## A paid finite loop family

The first expanding loop found on n=5535 has companion word 101 and
input word 011 at t=25. It fails the displayed floor: an intervening
X value is 5327<5535. Retain this failed test rather than presenting
it as a paid descent configuration.

One common initial odd step repairs that finite-floor problem. Starting
with (a,c)=(1,0), use the literal companion prefix

    v = 11111001111010001111111011

of length 26, then (101)^R. Force the input bits by f=(e+c) mod 2
and the carry recurrence. At the end of v the state is (-1,-21),
and one pair of loop words has states

    (-1,-21) -> (-2,-27) -> (-1,-14) -> (-1,-21).

The input loop is 011. Both words have length 3 and weight 2, so
their common multiplier is 9/8. The inward expenditure of one loop
is exactly 1/7: its successive J values are 3,-1,0, and only the
first contributes to max(0,-J/c).

For each finite R, prepend the original source's first odd bit to the
forced input word, and choose the unique odd residue n_R modulo
2^(27+3R) realizing that word, represented in [1,2^(27+3R)). Then
h_R=(n_R-1)/2 realizes the prescribed companion word. This is one
fixed ordinary source for each finite test. It is not a choice of a new
source during an orbit.

Every homogeneous multiplier of the original input prefix through the
first loop is at least one; this is an exact finite check on the displayed
literal word. Subsequent whole loops multiply by 9/8, and have the same
partial factors 1/2,3/4,9/8. They cannot lower that prefix minimum.
Positive affine additions therefore give T^j(n_R)>=n_R throughout
the entire displayed prefix, for every finite R. The construction has
R visits to the same carry shell and inward expenditure R/7.

Seven exact runs at R=1,2,4,8,16,32,64 give six distinct originals:
R=1 and R=2 both give n=357917631. All six complete pairs reach the
1,2 cycle. Their original bit lengths are respectively
29,29,38,51,75,123,219. The source and companion histories have
lengths (159,158), (159,158), (330,283), (335,334), (375,371),
(711,710), (1280,1382), under the checker's explicit final-cycle
convention. At the first loop cut every checked pair has the full
future envelopes D_X=4 and D_Y=3. The numbers of loop cuts satisfying
D_X<=6 are respectively 1,1,4,7,15,32,64.

The arbitrary-R assertion concerns finite realizability, the floor, and
the exact loop cost. The complete-envelope and convergence assertions
concern only the listed finite samples. No arbitrary-R full-future quiet
theorem is inferred. The corresponding formal infinite periodic tail
has both words H2, and its original is a negative rational as computed in L4889. It is neither an ordinary positive infinite example nor an H1
companion. This family excludes a source-independent visit budget based
only on this finite configuration and the displayed floor; it does not
exclude the desired source-dependent budget on the hypothetical branch.

[[theory/g2_divergence/L4889_original_return_word_price/_index|L4889 bounds repetitions using one fixed original]]. Its full-prefix center is kappa=1116403817/387420489. The fixed form is 387420489*n+1845387145, divisible by 2^(27+3R). The formal infinite original is -1845387145/387420489. The inverse-insertion candidate has negative ternary valuation for every positive number of insertions.

## Changing actual windows

Test whether subtracting two distinct return identities removes the
changed center. The n=17023 returns displayed above are two actual windows
of the same complete source, with the full original prefixes included.
Their parameters are

| t | L | r | s | kappa |
| --- | --- | --- | --- | --- |
| 26 | 2 | 1 | 17 | 14585003/14348907 |
| 12 | 57 | 34 | 10 | 2328099828316114796101/2508362279502534050949 |

After dividing each full-prefix integer form by its odd coefficient
gcd, the forms are

    M1=14348907*h+14585003,             2^28 divides M1,
    M2=2508362279502534050949*h
       +2328099828316114796101,        2^69 divides M2.

For coefficients A_i,B_i in these displayed primitive forms, let
g=gcd(A1,A2). Eliminating the actual h gives

    (A2/g)M1-(A1/g)M2
      = (A2/g)B1-(A1/g)B2
      = 161498930468292426465280.                           (13)

This nonzero integer has binary valuation exactly 28 and bit length
78. The center difference is

    kappa1-kappa2
      =161498930468292426465280/1828596101757347323141821.

The lengths differ by 55, and 2^57-2^2 is a ternary unit. That fact
does not cancel the different original-prefix multipliers and boundary
terms. The only precision forced on (13) by these instances is
min(28,69)=28, and it is attained exactly. The two windows overlap;
no independence or additive accounting is claimed. They both retain
the displayed input floor. This finite test supplies no cofinal
occurrence theorem and does not refute all possible two-window repairs.

Standing: the full-prefix subtraction and its nonzero residual are
PROVED and checked. The proposed free cancellation of changing centers
is FALSE at this scope. Selecting useful cofinal pairs with a controlled
residual remains OPEN, including the precise source of any increasing
ternary divisibility needed by the original brief.

The minimum-valuation conclusion for a primitive eliminant requires unequal
input valuations. Equal valuations can cancel: actual paired return windows
at(n,t,L)=(17023,11,61),(17023,69,4) have valuations73,73 and nonzero
eliminant valuation74. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_coupled_blocks|coupled-block and two-center argument]]
retains the exact counterexample, the remaining height gap and the conditional
formal control. [[theory/g2_divergence/L4891_two_return_operation_domains/_index|L4891 extends the single-center inverse price to exact domains and finite candidate tests for two return operations]].

## Remaining link and evidence

The fixed-word price does not sum over changing original centers.
A finite set of local words need not give a finite set of pulled-back
centers, because the original prefix changes. The inverse-loop repair
lowers a positive rational source on the expanding family but fails
ordinary integrality. These are scoped failures, not a classification
of source-preserving arithmetic operations.

The open supplier must couple changing centers using the full input
quiet envelope and H1 of its actual companion, or give a summable
carry-occupation estimate. Useful cofinal windows must be selected on
that same ordinary source. Completion-defect selection, recurrence,
unbounded lag and periodic-companion exclusion remain separate gaps.

The [[theory/g2_divergence/L4889_original_return_word_price/evidence/_index|exact finite evidence]] replays the
ordinary histories, literal loop words, original-prefix forms, inverse
rational joins, and native controls. All retained conclusions are at
author standing; neither an independently verified keystone nor a
solution of L528 is asserted.
