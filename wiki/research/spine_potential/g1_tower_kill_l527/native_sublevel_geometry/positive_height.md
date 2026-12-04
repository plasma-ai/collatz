---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/positive_height
desc: "Exact present-dominated transition costs and the integrality obstruction to maximal deep ladders."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/positive_height

***

Use the shortcut map T(x)=x/2 on even inputs and (3x+1)/2 on
odd inputs, starting from one positive ordinary integer n. Write v_t=x_t+1.
A head is time zero or the time immediately after an even input. At head
tau_b write v_(tau_b)=2^d_b m_b with m_b odd, and L_b=d_b+1. Put

    chi(q)=product_p z_p^v_p(q), w=s chi(3/2),
    Q_b=v_(tau_b)(2/3)^tau_b, c_b=w^tau_b chi(Q_b),
    R_(h_J)=sum_(b<J)c_b(1-w^L_b),
    M(P)=integral log(1+|P|^2), m(P)=integral log|P|,
    d(P)=integral log^-|P|.

All circles have normalized Haar measure. Every head, time power and
endpoint belongs to that unchanged source. The complete derivation and
integer-polynomial Jensen argument are in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]].

For every time put d_t=v2(v_t), sigma_t=3d_t-2t. A time is pd if
sigma_t>=sigma_u for every future u; ties count. H1 asserts that the
depths of all sufficiently late pd times tend to infinity.

First retain the exact ternary input. Since v_(t+1)<=(3/2)v_t,

    sigma_t<=3log2(n+1)-kappa*t, kappa=5-3log2(3)>0.           (16)

Thus future maxima are attained. The future maximum decreases by at
most five at one time, since sigma_(t+1)>=sigma_t-5. Summing its drops
gives a lower density kappa/5 of pd times (ties can only add pd times).
There is no assumption that every late time has a strictly larger future
score. Such an assumption would contradict attained future maxima.

Let r be a pd head of depth d. Within its run, pd times form an initial
segment r,...,r+j. Suppose its last pd time has positive depth e=d-j,
and let q be the next pd time. It is a head: if it lay inside an odd run,
that run's earlier head would already be pd. Write

    q=r+d+1+g, g>=0,
    Delta=sigma_(r+j)-sigma_q.

The first non-pd time r+j+1 has score sigma_(r+j)-5 and a strictly
larger future score. Ties are allowed between the two pd times, so

    Delta in {0,1,2,3,4},
    3d_q=5e+2g+2-Delta.                                    (17)

This is the exact form of the pd recursion. Under H1, e as well as
d_q tends to infinity at late such transitions. The run itself changes
its odd part by 3^j between its first and last pd times; that cost cannot
be omitted when going back to the head r.

Retain the actual odd part m_r and every intervening connector. At the
first head after the run v=(3^d m_r+1)/2. Bounding the next g actual
steps by their maximal multiplier 3/2 gives the paid inequality

    2^(d_q+g+1)m_q <= 3^g(3^d m_r+1).                       (18)

Put delta=5/3-log2(3)>0 and theta=3/2^(5/3)<1. Combining (17)-(18),

    m_q <= 3^j theta^(e+g) 2^(-(5-Delta)/3)
                  *m_r*(1+1/(3^d m_r)).                   (19)

Equivalently, using the odd part m_last=3^j m_r at the last pd time,
the right side is theta^(e+g)2^(-(5-Delta)/3)
*(m_last+3^(-e)). This is a genuine same-source archimedean contraction
between the last pd time of one run and the next pd head. Returning to
head-to-head bookkeeping costs the displayed 3^j.

Over several such transitions, positive integrality gives

    log2(3) sum j >= delta sum(e+g) + sum(5-Delta)/3
       -sum log2(1+1/(3^d m_r))-log2(m_initial).             (20)

The endpoint m_final>=1 is what supplies this lower source bill.
Equation (20) controls a balance, not either sum separately. H1 gives
large e; it supplies no upper bound on sum j small enough to contradict
(20). The density threshold obtained from its leading terms is
delta/(log2(3)+delta)=kappa/5, consistent with (16), not a new
contradiction. In particular, deleting the factor 3^j would be a false
descent argument.

The exact code checks (17)-(18) on 45 transitions from four unchanged
ordinary sources, using their complete periodic tails to decide pd times.
At source 2386 the head r=27, d=8 has j=7, e=1, q=36, d_q=1,
Delta=4; its odd part grows from 3 to 4921. The earlier pd head r=3
has d=7, j=6, e=1, g=1 and next odd part 957 from initial 7. These are
not late high-H1 samples: their last pd depth is one. Their role is to
check the full factor and prevent reading a single deep pd head as the
whole H1 condition.

### First test of maximal-ladder stabilization

Consider depths saturating the upper pd window with g additional
zero inputs after each deep run:

    d_(i+1)=ceil((5d_i+2g)/3), d_0>=3,
    word blocks 1^d_i 0^(g+1).

Retaining all these zero connectors gives, at successive deep heads,

    2^(d_(i+1)+g+1)m_(i+1)=3^d_i m_i+(2^(g+1)-1).             (21)

For every d>=3, 2^(5d/3)-3^d>=5 (the difference increases from d=3).
Consequently, with A=3^d, B=2^(g+1)-1 and
D=2^(d_next+g+1), D>2(A+B). Since m_i>=1, (21) gives

    m_(i+1) <= ((A+B)/D)m_i < m_i/2.                         (22)

No positive ordinary source can realize infinitely many such rungs.
For any finite realization, m_0>=product_i D_i/(A_i+B_i), a fully paid
source-height lower bound. This is an analytic non-stabilization proof
for that prescribed grammar, not an inference from changing realizers.

The linear-time exact residue construction and complete replay gave:

| g | rungs | specified bits | least positive source bits | lower bound on log2(m_0), approximately |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 4 | 36 | 36 | 4.997 |
| 0 | 8 | 294 | 293 | 22.083 |
| 0 | 12 | 2264 | 2264 | 123.412 |
| 1 | 12 | 3073 | 3069 | 181.625 |
| 2 | 12 | 3768 | 3768 | 231.951 |

The evidence retains the exact integers and every depth for all 18 tests.
These finite sources never replace one infinite original. In fact this
maximal ladder has only one pd time per long run; it already conflicts
with (16) for any fixed n. It is not an unexplained hard residual instance.

Why the repair does not cover H1: the formal staircase 1^1 0 1^2 0 ...
has, in its block of depth d, j=floor((2d-1)/5), so its last pd depth
tends to infinity while the pd string grows proportionally to d.
Its head scores are -d^2+2d+2; comparison with the next head proves the
displayed j formula and H1 directly. This is a word-level counterexample
to an acquisition rule making j bounded or negligible from H1 alone;
it is not claimed to be an ordinary infinite integer orbit. General H1
also permits shallow connector runs. Thus neither (22) nor a special
residue computation acquires the native windows the whole target needs.

This positive-height repair does use positivity and the exact ternary factor;
its failure for the whole target is the unpaid pd-string factor 3^j,
and the absence of a relation between the paid balance (20) and native
prime-circuit/Mahler cost. Repeating the same maximal ladder at more
rungs would not address that gap.
