---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/local_costs
desc: "Uniform local cost floors and nonzero Mahler fees on the native test cores."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/local_costs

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

[[theory/g1_tower/L12486_native_local_cost_floor/_index|L12486 proves the local mass floor 2/29 and unequal-length Mahler floor 1/4]]. Its exact deep-source congruence refutes a vanishing local toll payment.
Neither floor is an additive bound for arbitrary later returns.

## Leading coefficients of the complete native cores



For 2386 at both cuts, the leading coefficient in prime 7 contains heads
0 and 2 with lengths 1 and 8. After removing their common unit, their
relative character is nontrivial in the remaining prime variables, even
conditional on w. For 1934 at both cuts, use the leading prime-13
coefficient: heads 8 and 16 have lengths 1 and 4, and the actual prime-5
exponent distinguishes their relative phase. Hence (P12) applies to
these **retained whole coefficients**, giving Mahler mean at least 1/4.
One-variable Jensen then gives

    m(core)>=1/4

on all four specified cores. Combined with (13), they have

    1/2<=M(core)<=2m(core)+5log2+2c0.

This is a lower fee and a tail bound, not the missing upper bound on
m(core). It does not show that every full return has a positive
increment, or that fees on different faces add. Those conclusions would
discard the old weight. In particular, no sign for the complete
2386 return's Mahler increment has been inferred from a face bound or
from a quadrature sample. Source-conditioned vanishing of (15) has not
annihilated the analytic price it was supposed to pay.


The use of (P12) here is the unequal-length estimate in L12486. The
core-tail inequality (13) is established in [[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/core_tails|the exact core analysis]].
