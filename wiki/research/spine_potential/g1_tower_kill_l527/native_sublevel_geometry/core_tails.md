---
name: research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/core_tails
desc: "Exact prime-slice tails for the full cores at sources 2386 and 1934, with every peeled block charged."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/core_tails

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

[[theory/g1_tower/L12483_sparse_prime_tail/_index|L12483 supplies the reduced-degree root-tail estimate]]. In particular, its equations (8)-(9) bound d(P) by D log2+d(B_D),
or by D log2+c0 for a unique leading dipole. The four cores below have
d(core)<=2log2+c0. These are exact finite native cuts, with no cofinal
acquisition assertion. Their full prime ledger is retained in the evidence.

Every peeled block remains charged through
[[theory/g1_tower/L12487_private_prime_peeling/_index|L12487's complete peeling inequality (7)]].

### Source 2386, complete return 27 to 36

The cores are heads {0,2,9} at cut 27 and {0,2,9,11} at cut 36.
Their odd marks are respectively 2387,7,1023,3, their head times are
0,3,24,27, and their lengths are 1,8,2,9. Exactly

    2387*768=896*2046, 0+27=3+24,
    c_0 c_11=c_2 c_9.

Put X=c_2/c_0 and Y=c_9/c_0. Conditional on w their exponent vectors
are independent: Q_2/Q_0=2^10/(3^3*11*31) and
Q_9/Q_0=2^25/(3^23*7), so the prime-11 and prime-7 columns
already give rank two. They are actual ratios
of this source's characters, not independently substituted head phases.
At cut 36 the entire core, divided by the unit c_0, is

    a+bX+cY+dXY,
    (a,b,c,d)=(1-w, 1-w^8, 1-w^2, 1-w^9).                     (10)

All four weights are present. Its coefficient determinant is

    ad-bc=-w(1-w)(1-w^7),                                    (11)

and equivalently (10) is
(1+X)(1+Y)-w(1+w^7 X)(1+wY). After two affine integrations using
(5), d(core)<=2log2+c0. The same proof applies to the old three-term
core. For example, the prime-7 coefficient contains heads 0 and 2;
their relative character in the remaining variables is nontrivial and
Haar at fixed w. This gives the same bound without introducing X,Y.
The other eight blocks are retained in (7), not silently deleted from
the complete mass. The binomial determinant does not pay their costs.

### Source 1934, complete return 63 to 70

The cores have 16 and 18 blocks, after 8 and 9 peelings respectively.
In both, prime 7 has exponents {0,1,2}. Its exponent two occurs only in
head 9, at time 17, depth 1, odd part 49. Thus the actual quadratic
slice has leading coefficient unit*(1-w^2). Formula (8), retaining its
linear and constant coefficient polynomials in full, gives again

    d(core)<=2log2+c0.                                       (12)

At cut 63 the 7-bearing head indices are {6,9,11,20}; at cut 70 add
26. All occurrences, original time powers, and the exponent-two term
are in the exact ledger. The complete insertion at times 63,68,69 is
still present: marks 57,2309,1155, depths 4,0,0. The new 2309 block is
private and is charged by the peeling inequality.

Consequently, for each of the four test cores,

    2m(core)<=M(core)<=2m(core)+5log2+2c0.                     (13)

This is an analytic bound, not a numerical quadrature. It closes the
small-value issue on these finite native cores, but the constant is not
claimed for arbitrary cofinal H1 cores: an acquisition theorem for a
bounded (D,k) slice, or another source-paid elimination tree, is absent.
