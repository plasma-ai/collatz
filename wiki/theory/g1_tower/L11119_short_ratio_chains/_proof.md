---
name: theory/g1_tower/L11119_short_ratio_chains/_proof
desc: The frozen head clock, exact word decoding and an exhaustive bounded short-lag calculation give an integer chain obstruction and its precise binomial consequence.
tags: []
sources: []
created: 2026-10-29T01:30:58Z
updated: 2026-10-29T01:30:58Z
---

# theory/g1_tower/L11119_short_ratio_chains/_proof

***

All orbits in the integer statements are of one original positive
integer. Frozen coordinates are rational numbers, not Haar characters;
their real convergence is used only to restrict exact multiplicative relations.
Write v_t=x_t+1, Z_N=sum_(t<N)s^t chi(v_t), w=s chi(3/2),
A=1-w and E_N(h)=||h||_2^2+||h Z_N||_2^2.

## Late head-index balance

Number complete heads by j=0,1,..., at times h_j; let d_j be the run depth.
There have been j even steps at h_j. For native a=3,c=1 put

    Y_j=2^h_j v_(h_j)/3^(h_j-j),
    Q_j=(2/3)^h_j v_(h_j)=Y_j/3^j,
    z_j=(3/2)^d_j v_(h_j),

where z_j is the positive odd shifted value at that block's even input.
The exact identities are

    Y_(j+1)/Y_j=1+1/z_j,
    v2(Y_j)=h_(j+1)-1.

Under divergence, [[theory/g1_tower/L3756_frozen_shifted_limit/_index|L3756 proves the native finite limit]]: Y_j increases to a finite positive xi_n.
Choose j0 with xi_n/Y_j0<sqrt(3). Any quadratic timed head relation among
indices i,j,k,l>=j0 implies Q_i Q_j=Q_k Q_l, hence

    3^(i+j-k-l)=Y_i Y_j/(Y_k Y_l) in (1/3,3).

The integer exponent must vanish. Thus

    i+j=k+l,     Y_i Y_j=Y_k Y_l,
    h_(i+1)+h_(j+1)=h_(k+1)+h_(l+1).                   (HC)

This is a genuine consequence of the ternary limit and needs no block-clock
rate or arithmetic classification of xi_n. Early heads participate in only
O_n(J^2) quadratic endpoint coincidences: fix the early head, two other
heads and the four endpoint choices; the time equation fixes the fourth
endpoint. Thus any super-quadratic supply must occur in the late region
where (HC) applies.

Sort a nontrivial balanced pair relation by its outer and inner indices.
It gives two equal ratios Y_(i+ell)/Y_i over the same head lag ell.
For ell=1, equality forces z_i=z_j and repeats an actual even state,
which divergence forbids. This excludes the adjacent-head case exactly.


## Exact window toll and word decoding

At a head and at its following even input, the frozen coordinate has
the same value. The following indexing therefore refers to the same
clock, with even times making its two-adic valuation simpler.

Use successive even-input marks z_i=x_(e_i)+1, which are positive odd
integers. Put d_(i+1)=v2(z_i+1)-1. One compressed step is

    z_(i+1)=(3/2)^(d_(i+1)) (z_i+1)/2,

of duration d_(i+1)+1. At this even time the frozen coordinate is
Y_i=2^(e_i)z_i/3^(o_(e_i)), so v2(Y_i)=e_i and
Y_(i+1)/Y_i=1+1/z_i. For a window of ell even inputs put

    C_(d_1,...,d_(ell-1))
      =1+sum_(k=1)^(ell-1) 2^k(2/3)^(d_1+...+d_k).

The exact actual-window identity is

    Y_(i+ell)/Y_i=1+C/z_i.                              (P-toll)

The recursion C_(d,word)=1+2(2/3)^d C_word also proves word injectivity.
Every toll is two-adic odd, so v2(C-1)=d+1 recovers its first depth;
division recovers the rest. A fixed ratio r fixes L=v2(r), the actual
time length. The next ell depths sum to L-ell, so there are at most
binomial(L-1,ell-1) intermediate words. Each word fixes z=C/(r-1),
visited at most once by a distinct integer orbit. This is an explicit
fixed-ratio bound, not a uniform bound as r and L change.

A uniform word-local multiplicity bound is false. For k>=1 set
q=2^(2*3^k)-1. Induction with u^3-1=(u-1)(u^2+u+1) gives v3(q)=k+1.
For every 0<=d<=k+1,

    z_d=q[1+2(2/3)^d]

is a positive odd integer and v2(z_d+1)=d+1: q+1 has valuation
2*3^k>d+1. Each actual finite source z_d-1 therefore realizes the same
lag-two ratio (q+1)/q, with a different depth. The evidence additionally checks k=1,2,3,4; the preceding algebra proves the family for every k.
These are different integer sources; they do not give one orbit with
growing multiplicity or refute the same-source repetition estimate.

Source 97 supplies a literal same-source test. Its even marks begin
147,111,189,95,243,183,207,... . The two consecutive lag-two windows
starting at 147 and 189 both have ratio 64/63; the next has 736/729.
Lag-two collisions thus cannot be excluded on a positive integer orbit.


## Exhaustive short-lag integer exclusion

For ell in {1,2,3,4,5}, three consecutive equal lag-ell ratios

    Y_(i+ell)/Y_i=Y_(i+2ell)/Y_(i+ell)
                =Y_(i+3ell)/Y_(i+2ell)

on a positive native integer orbit force z_(i+ell)=z_i. This is a
declared finite-lag theorem, not a classification of all mixed relations.
For ell=1 the assertion follows immediately from 1+1/z.

For ell>=2 write the common ratio r>1 and L=v2(r). All three windows
have the same length L and slope A_L=3^(L-ell)/2^L. Their even marks
are z,theta z,theta^2 z,theta^3 z, with theta=r A_L. Their three tolls
are C,theta C,theta^2 C. If theta=1, an actual state repeats. Otherwise
they form a nontrivial geometric progression in the toll set.

Every toll satisfies 1<C<=M=2^ell-1. If theta>1 then theta^2<M; if
theta<1 then A_L<theta<1. In either case

    3^(2(L-ell)) < (2^ell-1) 2^(2L).                   (P-cap)

This yields the complete finite enumeration below. Every intermediate
word has ell-1 nonnegative depths of sum at most L_max-ell.

| ell | L_max | maximum sum | words | nontrivial toll progressions |
| --- | --- | --- | --- | --- |
| 2 | 6 | 4 | 5 | 0 |
| 3 | 10 | 7 | 36 | 0 |
| 4 | 14 | 10 | 286 | 1 |
| 5 | 17 | 12 | 1820 | 0 |

The retained evidence helper util/toll_chains.py enumerates every pair C_0<C_1 and tests membership of
C_1^2/C_0, so no progression is omitted. For lag two there is also an
unbounded-depth proof: C_d=1+2(2/3)^d has v3(C_d)=-d for d>=1.
A progression among three such tolls would force equally spaced depths,
contradicting strict convexity of log(1+2(2/3)^d). If the smallest depth
is zero, v3(C_0)=1 forces depths 0,b,2b+1. The equality then reduces
to (2/3)^b=1/2, impossible for an integer b>=1.

The sole lag-four progression has words (1,4,1),(0,5,0),(1,2,0),
values 2597/729,371/81,53/9, and ratio 9/7. Thus the stronger guess
that every fixed-length toll set is progression-free is false. Ordinary
integrality repairs this precise failure. For both orientations, test
every ell<=L<=L_max, require each word sum<=L-ell, and require
r=theta/A_L>1. Solving z=C/(r-1) leaves exactly these candidates:

| theta | L | r | z |
| --- | --- | --- | --- |
| 9/7 | 10 | 1024/567 | 18179/4113 |
| 9/7 | 11 | 2048/1701 | 18179/1041 |
| 7/9 | 10 | 7168/6561 | 38637/607 |

None is an integer. All three do realize their three ratios under the
positive odd-denominator rational shortcut map. The checker follows all
twelve even-input transitions and their actual parity depths. This
locates exactly where an ordinary integer, rather than a rational or a
compatible two-adic word, is essential. No infinite rational or integer
H1 conclusion is drawn from these finite windows.


## Complete binomial correction bound

At a complete-head cut write R_N=H_N-U_N, with H_N=sum_j eta_j and
U_N=sum_j eta_j w^(d_j+1). Marks in U_N are 3z_j/2, of two-adic
valuation -1; marks in H_N have nonnegative valuation. Let
m=s^L chi(q), L>0, be a ratio of two tail terms. Then v2(q)=0, so
multiplying by powers of m preserves these distinct valuation layers.
For h=A(1-alpha m), therefore,

    E_N(h)>=||U_N(1-alpha m)||^2
           =J(1+|alpha|^2)-2 I Re(alpha),               (P-binomial)

where J counts complete heads and I counts translated pairs of tails.
This drops positive terms only in a lower bound, never an upper bound.

On the divergent native tail, L3756 puts all late Y values in
(xi/sqrt(3),xi). A pair of tail terms matched by m satisfies

    q(2/3)^L=3^(-ell)Y_(j+ell)/Y_j.

The intervals 3^(-ell)(1,sqrt(3)) are disjoint. Thus the induced head
lag ell is the same for all late pairs, uniformly even when m changes
with the cut. If ell<=5, the short-lag theorem forbids three consecutive matching edges
unless a state repeats. Every edge component has at most three vertices,
so I<=2J/3+O_n(1); the fixed early heads account for the exceptional
edges. Minimizing P-binomial over alpha gives

    E_N(A(1-alpha m))>=5J/9-O_n(1).                     (P-short)

This excludes the stated short-lag binomial repair. It does not exclude
arbitrary polynomials in m: skipped powers in a frequency coset are not
excluded by a bound on consecutive edges. L11120, with its explicit published unit-equation premise when used,
addresses low-rank arbitrary-degree classes. Multiple translations and their joint signs remain outside this
short-lag estimate. This does not exclude a general source-dependent correction.

The physical first test uses source 97 and m=s^6 chi(9/7). Cuts 9 and
14 contain its globally present-dominated depth-four head and its entire
following return. The exact scalar optima are

    h_9=A(1-m/10), E_9=99/10,
    h_14=A(1-m/6), E_14=35/3,
    E_14-E_9=53/30>0.

Carrying h_9 costs 293/25 at cut 14. Both separate norms and every
product term through final time 20 are checked directly. There is a
real finite saving from the two matching edges, but no local payment.


## Controls and remaining scope

The compressed positive-toll formula specializes to a=3,c=+1. The
finite cutoff uses r>1; the enumeration uses the ternary toll set; the
lag-four exclusion uses ordinary integrality. A repeated state is allowed,
so positive cycles are not excluded. The divergent-tail step uses exactly
L3756, not an assumed signed or quinary analogue. The native, signed and
quinary periodic multipliers are checked by [[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/circuit_prices/evidence/_index|the complete exact evidence]].

For a fixed ratio, word injectivity does not give a uniform count when the
ratio and its valuation grow. The separate-source family above cannot
replace one original source. The sum over repeated ratios of all long,
possibly disconnected windows remains uncontrolled. The two-edge example
from 97 is the minimal obstruction to excluding all lag-two repetitions.
No frozen-limit rate or arithmetic classification of its limit is inferred.
