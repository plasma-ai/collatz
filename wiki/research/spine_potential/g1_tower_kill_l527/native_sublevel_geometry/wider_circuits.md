---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/wider_circuits
desc: "The complete five-head rectangle classification and its positive-cost native cores at sources 97 and 146."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/wider_circuits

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

Put u_b=3^d_b m_b. The complete head equation implies
Q_(b+1)/Q_b=(1+1/u_b)/3. After restarting at a head, write
rho_l=2^l(2/3)^(d_1+...+d_l), rho_0=1. The affine forms for Q_i
are, up to a common positive factor, 3^(-i)(u+s_i), with
s_i=sum_(l<i)rho_l. A balanced relation Q_0 Q_(j+k)=Q_k Q_j
therefore gives (c-a)u=a(a+b), where
a=sum_(l<k)rho_l, b=sum_(k<=l<j)rho_l, c=sum_(j<=l<j+k)rho_l.
This is equation (P2); it includes every intervening depth and toll.

[[theory/g1_tower/L12484_quadratic_circuit_width/_index|L12484 bounds fixed-width quadratic circuits]]; [[theory/g1_tower/L12485_four_head_circuit_grammar/_index|L12485 classifies the four-head cubic grammar]]. The following wider test preserves every native coefficient.



The first broader test is Q_0 Q_4=Q_2^2. With
r=2(2/3)^a,t=2(2/3)^b,z=2(2/3)^c, its source equation is

    u=(1+r)^2/[rt(1+z)-1-r].                               (P8)

Positivity implies a<=5,b<=3. If rt-1-r<0, positivity gives a finite
upper bound on c; the complete list has 44 triples. If rt-1-r>0, the
only possibilities are (a,b)=(0,0),(1,0). The denominator cannot vanish,
by its odd numerator. The two unbounded tails are also paid exactly:

    (0,0): u=9*3^c/(3^c+2^(c+3));
    (1,0): u=49*3^(c-1)/(3^c+2^(c+4)).

For the first, c>=1 makes the denominator coprime to three and greater
than one, so u is not an integer; c=0 gives source zero. For the second,
c=0 gives 49/51, c=1 has the forbidden factor 35 in the denominator,
and for c>=2 the denominator exceeds 49 and is coprime to three. It
cannot divide the numerator. The finite list in (P8) therefore leaves
exactly originals 1,2,97,146. The new pair has (a,b,c)=(1,3,0),u=147.
This is a complete classification for (P8), not a search cutoff.

Source 146 has its first five heads

| b | time | shifted label | depth | odd mark |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0 | 147 | 0 | 147 |
| 1 | 1 | 74 | 1 | 37 |
| 2 | 3 | 56 | 3 | 7 |
| 3 | 7 | 95 | 0 | 95 |
| 4 | 8 | 48 | 4 | 3 |

The complete cut is 13. The exact compensated identity is

    147*48=(3/2)^2*56^2,
    Q_0 Q_4=Q_2^2,
    c_0 c_4=w^2 c_2^2.

Heads 1 and 3 are private and remain charged by 2log5 if they are
peeled; the core is {0,2,4}. Conditional on w, X=c_2/c_0 is a uniform
circle coordinate: its spatial ratio is the actual rational 64/567,
not an independent-head replacement. The core, up to a unit, is

    P(w,X)=(1-w)+(1-w^4)X+w^2(1-w^5)X^2.                  (P9)

For source 97 the same spatial ratio and core occur, at complete cut 14,
with first coefficient 1-w^2 and last coefficient w(1-w^5). Its first
depth is one. Source 97 moves to 146 in one odd step. Exact full replay
reaches 1 in 75 and 74 shortcut steps respectively. Neither example is
used as an H1 original or as a counterexample to eventual periodicity.

This is a counterexample to extending the four-head **source list
{1,2,4}**, or its immediate repeated-even-state interpretation, to every
bounded-width circuit. It is not a counterexample to eventual boundedness:
both new originals converge. The general H_K bound allows these finite
states, as it must. Whether a much broader circuit condition can imply
eventual boundedness is not settled by this example.

### The coupled core has a paid tail but a positive root cost

The prime 7 exponents in either three-head core are 2,1,0. Its top
coefficient is one actual dipole, so
[[theory/g1_tower/L12483_sparse_prime_tail/_index|L12483's root estimate]] gives

    d(P)<=2log2+c0.

The Mahler mass is not zero. Integrate first in X. Its leading
coefficient is w^gamma(1-w^5), with logarithmic Mahler mean zero.
At any primitive fifth root w_0 the middle coefficient 1-w_0^4 is
nonzero. In a punctured open arc about w_0 the sum of the two roots,
-(1-w^4)/(w^gamma(1-w^5)), has modulus greater than two. At least one
root therefore has modulus greater than one there. The integrated
root-escape term is strictly positive, and Jensen's exact identity gives

    m(P)=integral sum_(roots alpha) log^+|alpha| >0.         (P10)

This argument is analytic and uses an open arc of positive measure; no
sampled quadrature is being substituted for a bound. The source equations
select the core and permit its exact one-variable elimination, but that
elimination still has a real positive Mahler price. The two peeled heads
are not removed from the full return without their stated charge.
