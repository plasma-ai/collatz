---
name: theory/g1_tower/L12483_sparse_prime_tail/_proof
desc: "Author-recorded proof of the stated claim, with its exact scope."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# theory/g1_tower/L12483_sparse_prime_tail/_proof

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

Write c0=integral log^-|1-w|. If the chosen variable has only one
exponent, take g=1 and D=0; the assertion is then the leading-coefficient
identity.

Let a nonzero Laurent polynomial be written,
after removing a unit monomial and replacing z_p^g by a Haar circle zeta,

    P=sum_(j=0)^D B_j zeta^j,  B_D not identically zero.

For fixed other coordinates, factor P=B_D product_(j<=D)(zeta-alpha_j).
For every complex alpha,

    integral log^-|zeta-alpha| <= log2.

Indeed its logarithmic mean is log max(1,|alpha|), whereas its positive
logarithm is at most log2+log max(1,|alpha|). Subadditivity of log^-
and then integration give

    d(P) <= D log2+d(B_D).                                    (8)

Every original power is retained in D=(max e-min e)/g, where g is the
gcd of the exponent differences. Replacing a high-degree slice by an
affine one without this reduction is invalid. No independence of the
coefficient polynomials B_j is assumed. Their zero sets cause no
unjustified division: the leading coefficient is nonzero off a Haar-null
set, and the integer-polynomial logarithmic integrability above applies.

If the top exponent is carried by k blocks, its leading coefficient has
2k distinct unit terms, so m(B_D)>=0 and d(B_D)<=log(2k). Thus

    d(P) <= D log2+log(2k).                                   (9)

If k=1, B_D is one actual dipole and the sharper price is
D log2+c0. This pays the integrated negative tail while preserving all
lower coefficients, including the complete old weight. It is a sufficient
tail condition; it does not give an upper Mahler estimate.

The exact unpaid part can also be read in the same elimination ledger:
Jensen gives m(P)=m(B_D)+integral sum_j log^+|alpha_j|. For a unique
top dipole m(B_D)=0. Thus the missing positive price is the integrated
escape of the actual conditional roots outside the unit disk, with all
lower coefficients still present. This identity identifies the price;
it is not a new bound for it.
