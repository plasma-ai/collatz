---
name: research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/delayed_circuits/target_and_lattice
title: Target implication and balanced phase lattice
desc: An eventual-period multiplier gives the exact converse to the cumulative supplier; balanced head quotients identify the correct phase orders.
tags: []
sources: []
created: 2026-10-29T06:39:14Z
updated: 2026-10-29T06:48:52Z
---

# Target implication and balanced phase lattice

The hardest form is precisely

    for every positive integer n, H1(n) implies that there are C(n)<infinity
    and cofinal complete head cuts J with A^R_J<=C(n).              (H)

The constant is source dependent; there is no uniform positive margin or constant across sources.

Here is an explicit converse including its normalization.
A bounded positive integer orbit is eventually periodic. Let K be a
preperiod and p a state period. For h=1-s^p, h(0)=1 and

    ||h||^2=2,   ||h Z_N||^2<=2K+2p   for every N.                (P10)

Indeed the first and last p time rows contribute at most 2p. Every middle
row is chi(v_t)-chi(v_(t-p)), and rows with t>=K+p vanish. There are at
most K remaining middle rows; each has squared character integral zero
or two. If N<p the two shifted copies have total squared norm 2N and
the same bound holds. All rows, including the terminal ones, are counted.
Time Jensen for h and concavity of log therefore give

    M(Z_N)<=log(2+2K+2p),
    A^R_J<=1+log4+log(2+2K+2p)                                  (P11)

at every complete head cut, using the residual comparison and the
less-than-one L11124 tail. This supplies an explicit C(n). Under the
Collatz conjecture one may take p=2 after reaching the native cycle, so
the conjecture implies (H) without another sufficient premise.

More exactly, L527 implies (H): an H1 source which is not divergent must
be bounded. If a deterministic orbit of positive integers repeats a
state, it is eventually periodic; if it never repeats, it eventually
leaves each finite set of positive integers and tends to infinity. This
is where the ordinary integer source, rather than a rational or 2-adic
tape, supplies the bounded/divergent alternative. Apply P10-P11 to the
bounded case. Conversely, (H), the finite residual comparison, and L3752
exclude a divergent H1 source. Thus the universal form (H) is equivalent
to L527, and is implied by the full Collatz conjecture. The full conjecture
is not asserted to follow from this one-pillar form. A route-specific
sufficient estimate could still be stronger; no such estimate is silently
identified with (H).

The periodic construction also works for the positive 3x-1 and 5x+1
control cycles with their actual state periods. P10 is a bounded-orbit
consumer, not the missing ternary H1 supplier. Standing: these implications
and the normalization in P10-P11 are proved here at author standing;
the cofinal bound (H) remains open.

## Full-weight supplier interface

Fix one positive integer n. Write x_t=T^t(n), d_t=v2(x_t+1), and
sigma_t=3d_t-2t. Precisely, H1(n) means that for every D there is t_0
such that every t>=t_0 satisfying sigma_t>=sigma_u for all u>=t has
d_t>=D. Equality is allowed in the future-score comparison.

Let h_0=0 and enumerate every subsequent time immediately after an even
step. Put b_j=h_(j+1)-h_j=d_(h_j)+1. On normalized Haar measure for the
time circle and the full rational-character group, define

    w=s chi(3/2), eta_j=s^(h_j)chi((x_(h_j)+1)/(n+1)),
    B_j=sum_(i<j)eta_i(1-w^(b_i)), P_j=eta_j(1-w^(b_j)),
    W_j=1+|B_j|^2,
    D_j=(W_j+|P_j|^2+sqrt((W_j+|P_j|^2)^2
                         -4|P_j conjugate(B_j)|^2))/2,
    r_j=P_j conjugate(B_j)/D_j.

The exact requested upper inequality is: H1(n) implies that there are
C(n)<infinity and cofinal complete head counts J_l with

    sum_(j<J_l) 2 integral log|1+r_j|
        <= C(n)-sum_(j<J_l) integral log(D_j/W_j).             (H-full)

Every integral retains the entire old character weight. No shallow block,
following even input, or terminal term is dropped. Equivalently, up to a
source-independent error below one, use the retained finite expression

    A^R_J=sum_(j<J) [integral log(D_j/W_j)
            +2 Re sum_(k=1)^(K_j) (-1)^(k+1) integral r_j^k/k],

where K_j is the least integer with3^K_j>=12(j+1)^2 2^K_j. This is the
tail schedule of L11124. There is no uniform C over sources, averaging
over original integers, replacement by finite realizers, or additional
assumed frequency of circuits.

For the literal residual R=(1-w)Z/chi(n+1), let G_R be the positive-at-zero
time outer factor with |G_R|^2=1+|R|^2. The multiplier

    h=(1-w)exp(M(R)/2)/G_R

satisfies integral_chi log|h(0,chi)|=0 and
||h||^2+||hZ||^2<=4exp(M(R)). Both complete norms are charged. Pointwise
h(0,chi)=1 and analyticity in both original bidisk variables are not asserted.
Any sufficient source theorem replacing H-full must state its additional
hypotheses and implication explicitly. Periodic positive3x-1 and5x+1
controls retain their state-period multipliers. H-full remains open.

## Balanced phase lattice

For native heads at times t_j define the frozen positive rationals
Q_j=(x_(t_j)+1)(2/3)^t_j. Eliminating w from the joint time/prime lattice
subtracts t_j times its prime vector, so L3753 and L11121 use

    q_j=order of Q_j/Q_0 modulo <Q_i/Q_0:1<=i<j>.                (P12)

In an equivalent relation Q_j^m=product_(i<j) Q_i^(k_i), the exponents
must sum to m. Without that condition one obtains the different order
in the unnormalized lattice. Quotient orders and fibre vanishings must
use P12. Multiplying the entire graph by a unit head character leaves
the pointwise quantities |B|, |P| and P conjugate(B) invariant, hence
also the total mass increment and the integrated signed term. An order
from the larger unnormalized old lattice can miss exact cancellations
which appear after the remaining old phase is integrated.

An independent integer Hermite calculation, using factor valuations of
Q_j and Q_j/Q_0, gives the following exact comparison. The head index
is zero based; time is a separate column.

| source | head index | time | mark | unnormalized order | balanced order |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 27 | 14 | 47 | 1155 | 119 | infinite |
| 27 | 23 | 63 | 41 | 1 | 27 |
| 97 | 15 | 46 | 912 | 122 | infinite |
| 97 | 17 | 52 | 1155 | 1 | 89 |
| 871 | 19 | 46 | 96 | 958 | infinite |
| 871 | 20 | 52 | 365 | 1 | 367 |

For example, the exact relation

    Q_14^119=Q_0^111 Q_1^(-265) Q_5^119 Q_8^8 Q_10^119

at source27 has exponent sum92. Its fourteen old unnormalized columns
are independent. The unique rational expression of Q_14 in those columns
therefore cannot acquire exponent sum one by choosing another relation.
This proves infinite order in P12, as the independent computation confirms.
The balanced old rank is13 and becomes14 when this head is inserted.

The retained L11121 evidence already subtracts the valuations of v_0 from
every head and includes w with time coordinate one. Its source871 time52
order367 certificate is valid in P12. Direct elimination of w confirms
its existing relation and the Hermite order367. Time52 is head20, whereas
the newly free head in the table is head19 at time46. There is no conflict.
Likewise the new source2386 relation has exponent balance two:

    2387*768=896*2046,   0+27=3+24,

so eta_11=eta_2 eta_9 after normalization by the original head. Its earlier
rank check used those relative vectors. No retained premise or numerical
increment in the disconnected construction changes. The complete supplier (H)
remains open, and this lattice calculation supplies no sign or cumulative payment.
