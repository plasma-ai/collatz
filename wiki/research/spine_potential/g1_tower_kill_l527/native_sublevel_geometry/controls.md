---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/controls
desc: "Signed and quinary state-period controls and the precise uses of one positive ordinary integer."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/controls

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

The score and pd-transition equations (16)-(22) below refer to
[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/positive_height|the complete positive-height derivation]].
The character consumer and its fixed-source escape argument are rederived in
[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/consumer|the consumer proof]].

All analytic identities, the integer-Hardy lemma, and the boundedness
consumer retain odd a>=3 and c in {+1,-1}, in the positive integer chart
v=(a-2)x+c. Its branches are v -> av/2 and v -> (v+c)/2.
The signed fixed state x=1 has v=0 and is already bounded, outside this
character chart.

When transferring the
**private-prime or low-degree head slice** argument to a general a, the
prime must lie outside the branch-unit primes dividing 2a. For a=5 this
excludes prime 5. Keeping w=s chi(a/2) fixed changes the valuation at a
prime dividing a in every head, so the native rule "p>=5" cannot simply
be reused for that control. The finite generic-realizer exceptional set
likewise contains the primes dividing a, rather than a fixed {2,3}.
The unchanged native a=3 statements use p>=5 correctly.

Exact state-period multipliers h=1-s^p were replayed on these cycles,
with both initial and terminal bands and multiplier norm charged:

| map | source | state period p | complete energy at p,2p,3p |
| --- | ---: | ---: | --- |
| 3x+1 | 1 | 2 | 6,6,6 |
| 3x-1 | 5 | 3 | 8,8,8 |
| 3x-1 | 17 | 11 | 24,24,24 |
| 5x+1 | 13 | 7 | 16,16,16 |
| 5x+1 | 17 | 7 | 16,16,16 |

These are state periods, not head periods. The isolated ternary gain is
kappa>0 in (16), or theta<1 in (19). Its quinary analogue has
5/2^(5/3)>1, so this contraction argument does not silently exclude a
divergent quinary source. The negative value of the quinary kappa means
that this envelope does not guarantee pd attainment or density; it
does **not** prove that quinary sources have no pd structure.

Toll support at one fixed word is unchanged by c -> -c, since Q changes
sign. It supplies no sign distinction by itself. The control cycles have
bounded depths and fail tending-H1, so the maximal-ladder exclusion does
not contradict them.

One ordinary integer is used in (6), (15), (18)-(22), and in the escape
argument below. It is especially essential when the same integer odd
parts must remain positive under repeated contraction. The product and
paired-prime sequences, the staircase word, and the moving least
realizers are explicitly calibrations. None supplies an infinite native
source or an H1 counterexample.
