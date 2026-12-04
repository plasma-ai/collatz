---
name: theory/g1_tower/L12486_native_local_cost_floor/_proof
desc: "Author-recorded proof of the stated claim, with its exact scope."
tags: []
sources: []
created: 2026-10-29T13:30:00Z
updated: 2026-10-29T13:30:00Z
---

# theory/g1_tower/L12486_native_local_cost_floor/_proof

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

The arithmetic identities above are not character identities for an
additive sum. To test a quantitative conversion, retain the actual two
first complete blocks of an arbitrary positive source. Then

    R_(h_1)=c_0(1-w^L_0),
    R_(h_2)=c_0[(1-w^L_0)+X(1-w^L_1)],
    X=c_1/c_0=w^L_0 chi(Q_1/Q_0).

By (P1), Q_1/Q_0=(1+1/u_0)/3 is a nontrivial positive rational.
The variables w and chi(Q_1/Q_0) have joint Haar distribution on two
circles: w includes the independent time coordinate, and the latter is
a nonzero integer character of the spatial torus. This is an exact
pushforward of the actual native character variables. It makes no
assumption of independence of different head labels or primes.

Let a=|1-w^L_0|^2, b=|1-w^L_1|^2, L=1+a. The affine integration of
[[research/spine_potential/g1_tower_kill_l527/native_sublevel_geometry/ledger|the analytic ledger]] gives the larger root D of
D^2-(L+b)D+ab=0. The quadratic takes values -b at L and ab at
L+b, so L<=D<=L+b. Write D=L+delta. Then

    delta(delta+L-b)=b,  0<=delta<=b,
    delta>=b/L,
    log D-log L >= log(1+b/L^2)
                 >= b/(L^2+b) >= b/29.

Here 0<=a,b<=4, so L^2+b<=29. The average of b is two. Therefore the
fully native, complete two-block insertion has the uniform lower cost

    M(R_(h_2))-M(R_(h_1)) >= 2/29.                         (P11)

No source height appears in this lower bound.

There is also a depth-independent logarithmic Mahler cost if the two
lengths differ. Write f_L(w)=log|1-w^L|. Its mean is zero and

    m(R_(h_2))=(1/2) integral |f_(L_0)-f_(L_1)|.

At Fourier frequency min(L_0,L_1), the difference has coefficient of
absolute value 1/2: the smaller-length logarithm has coefficient -1/2,
and the larger has zero. The coefficient bound by the L1 norm gives

    L_0!=L_1  =>  m(R_(h_2))>=1/4.                         (P12)

For clarity, these Fourier coefficients follow by expanding
log|1-r w^L|=-sum_(k>=1) r^k cos(kL theta)/k and letting r increase to
one. For r>=1/2 its negative part is dominated by
-log|sin(L theta/2)| and its positive part by log2, so the limit in L1
is justified. No external Mahler or S-unit theorem is used.

### Native ordinary sources with arbitrarily deep blocks

These costs are not an artifact of shallow nonnative calibrations.
Given any D,E>=0, choose an odd positive m satisfying

    3^D m+1 == 2^(E+1) (mod 2^(E+2)),
    n=2^D m-1>0.                                         (P13)

The inverse of 3^D modulo 2^(E+2) exists. Adding positive multiples of
2^(E+2) supplies arbitrarily large such m. The unchanged ordinary source
n has first depth D and next head depth E, exactly: its first odd run is
followed by the even input with label 3^D m, and its next head label is
(3^D m+1)/2, whose valuation is E. Every intervening step is retained.

Choose E=D or D+1. As D tends to infinity, the relative positive source
toll 1/u_0=1/(3^D m) tends to zero, while (P11) remains at least 2/29.
For E=D+1, (P12) remains at least 1/4 as well. Consequently each of the
following proposed **uniform local** payments is false:

    Delta M <= A log(1+1/u_0) for an absolute finite A;
    Delta M <= g(min(D,E),u_0), with g tending to zero;
    m(two-block residual) <= g(min(D,E),u_0)
      when the same vanishing g is claimed for unequal lengths.

Formula (P13) and the analytic lower bounds give the counterexamples,
not numerical estimates. The check file retains 48 exact ordinary
sources, with depths through 64 and three sizes for each residue class.
The formula proves the unbounded-depth family.

These are changing originals and finite deep blocks. They do **not**
refute a bound C(n) on one fixed original, an assumption about infinite
H1 behavior, or a supplier charged against a genuinely global source
potential. They also do not assert that the displayed heads are pd in
their complete futures. The precise conclusion is that small positive
tolls or large native depths do not, on their own, make an actual local
insertion cheap. Any proposed global potential must explicitly pay the
old-prefix correlations or a source debit; a local vanished-toll payment
cannot be used in its place.
