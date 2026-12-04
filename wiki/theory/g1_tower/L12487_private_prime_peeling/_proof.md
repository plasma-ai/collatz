---
name: theory/g1_tower/L12487_private_prime_peeling/_proof
desc: "Author-recorded proof of the stated claim, with its exact scope."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# theory/g1_tower/L12487_private_prime_peeling/_proof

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

The prime-sharing core is obtained by deleting any block owning a
prime p>=5 private among the remaining blocks. Let P_J be the number deleted
and C_J the complete residual of the final core. Any two sets in which
each occurring prime p>=5 is shared have a union with that property, so the
maximal core and P_J do not depend on deletion order.

The peeling equivalence follows as below. In one deletion write
R=A+z_p^e B, |B|^2=b<=4 and E b=2. The affine formula gives
0<=M(R)-M(A)<=log5. If M(A)<=C, put K=exp(4C)-1. Outside an exceptional
set of measure at most 1/4, |A|^2<=K, so E[b 1_(|A|^2<=K)]>=1.
Algebra gives D-(1+a)>=b/(K+5) on that set. Compare log(D/(1+a)) to
log(1+x0), x0=b/((K+5)(K+1))<=4/5, and then use log(1+x0)>=x0/2.
It is this **lower comparison x0**, not necessarily the actual relative
increment, which is at most 4/5. Therefore each deletion costs at least

    c(C)=1/[2 exp(4C)(exp(4C)+4)].

The case C=0 follows directly since A=0 almost everywhere. Iteration gives

    M(R)<=C => P_J<=C/c(C), M(C_J)<=C,
    M(R)<=M(C_J)+P_J log5.                                     (7)

For completeness, if U blocks have cut-private primes, condition on every
other coordinate and write R=c+sum_(b<=U)y_b a_b with independent circle
y_b and |a_b|^2=|1-w^L_b|^2. With S=sum|a_b|^2 and T=|c|^2+S,
E|R|^2=T and E|R|^4<=2T^2. Cauchy-Schwarz on the event |R|^2>T/2
gives probability at least 1/8. In w, ES=2U and ES^2<=6U^2, so
P(S>=U)>=1/6. Thus M(R)>=log(1+U/2)/48, exactly the claimed mass floor.
