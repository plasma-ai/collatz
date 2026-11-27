---
name: research/g0_cycles/cyclic_lag_minors/closing_norms/matched_norms
desc: "Paired closing norms with charged cancellation, matched cyclotomic components and their finite repairs."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# research/g0_cycles/cyclic_lag_minors/closing_norms/matched_norms

***

At coprime totals define N2=|Norm f(beta)|, Nmu=|Norm f(alpha)| and
G=gcd(N2,Nmu). Ordinary unit closure requires |D| dividing G. Therefore
G<|D| is sufficient even if both individual norms are large. The 19/5
word has G=gcd(9,91)=1<5, repairing a real single-norm failure.

All 2941 positive necklaces with 2<=K<=9, K<A<2K, gcd(A,K)=1 pass this
exact bound. The beta bound alone passes 585; alpha passes 12. Finite
success is not a uniform estimate.

The shared primes need not come from the actual closing place. For

    w=(2,3,3,2,1,2,1,1), A=15,K=8,
    D=26207=73*359, S=120655,
    N2=82271, N3=5473837840, G=73,

gcd(D,S)=1 but gcd(D,G)=73. Modulo 73 the root of f on z^8=2 is 37,
and the root on z^15=3 is 35. The unique common binomial root is 50,
where f=29, not zero. Thus prime-by-prime equality with gcd(D,S) is
false. This example does not refute G<D; 73<26207.

A derived family gives a more structured first test. For
w=(t+1,1,...,1), length K, gcd(K,t)=1, A=K+t,

    f(z)=sum_(j<K)z^(tj),
    N2=(2^t-1)^(K-1),
    N3=(3^(Kt)-1)/(3^t-1).

These follow by taking norms of the geometric-series numerator and
denominator. Exact resultants confirm them for K<=6. The formulas then
check 2781 pairs K<=80,t<=2K,D>0, all with G<D; the largest ratio is
7/23 at K=2,t=3. The unproved arithmetic is now explicit: control the
common valuations with both K and t moving, and with multiplicity K-1.

No fixed-polynomial gcd estimate is imported as a uniform premise for this
family: its degree, exponent ratio and multiplicity all move. Those costs are
part of the open bound.

## Universal orders and matched components

The universal integer orders retaining the full closure are

    P2(T)=T^K-2^A,
    R2(T)=sum_j 2^B_j T^(K-1-j),
    Pmu(U)=U^A-mu^K,
    Rmu(U)=sum_j mu^(K-1-j) U^B_j.

Quotienting by T-mu or U-2 gives Z/D up to sign, since
R2(mu)=Rmu(2)=S. The first order has the actual label identity

    (T-mu)sum_j 2^B_j x_j T^(K-1-j)=cR2(T) mod P2(T).

These rings may have zero divisors. A positive real value no longer implies
a nonzero norm. The primitive word (3,1,3,3,1,1), A=12,K=6,D=3367,S=7595,
has gcd(P2,R2)=T+4 and zero resultant, with

    R2=T^5+8T^4+16T^3+128T^2+1024T+2048.

This is a rational source and a norm-interface failure, not a counterexample
to L526.

For a monic integer P and integer R, let H=gcd(P,R) be monic and write
P0=P/H, R0=R/H. These are integer polynomials. At a closing integer v,
H(v) is nonzero and divides P(v). Exactly

    P(v)|cR(v) iff P0(v)|cR0(v).

To see the integral quotient explicitly, write
R0=R0(v)+(T-v)Q and P0=P0(v)+(T-v)Ptilde. If
P0(v) divides cR0(v), then cR0/(T-v) in Z[T]/P0 is represented by
cQ-(cR0(v)/P0(v))*Ptilde. Taking its integer multiplication determinant
shows that |P0(v)| divides c^deg(P0)|Res(P0,R0)|. Multiplying by the
retained |H(v)| gives the necessary condition

    |P(v)| divides |H(v)| c^deg(P0) |Res(P0,R0)|.           (C)

The resultant is nonzero because P0 and R0 are coprime; the rank-zero
norm for P0=1 is one. H(v) is retained, not canceled from the conclusion.
This proof works even for reducible P0. Only native factors two and mu
may be removed, since D is prime to both. Literal q-clearing has cost
q^deg(P0), with the actual remaining rank after cancellation.

Applying (C) in both full algebras gives nonzero integers B2,Bmu and
necessary D|gcd(B2,Bmu). On 1389 primitive positive necklaces with K<=8,
K<A<=2K,gcd(A,K)>1, eight defeat the strict bound. Examples are

    (1,1,1,1,1,7): D=3367,G=16807>D;
    (1,1,1,6,1,2): D=3367,S=3145,G=43771=13D,
                       gcd(D,S)=37.

The second also disproves sufficiency of divisibility by the two aggregate
norms. All eight exact witnesses are in `evidence/util/matched_components.py`.

### Repair: pair the same cyclotomic closing factors

Put g=gcd(A,K), a=A/g,k=K/g. With homogeneous cyclotomic Phi_d(X,Y),
for every d|g define

    P2,d(T)=Phi_d(T^k,2^a),
    Pmu,d(U)=Phi_d(U^a,mu^k),
    D_d=|Phi_d(2^a,mu^k)|.

Their products are P2,Pmu and their closing evaluations both have absolute
value D_d. Apply (C) separately to each matched pair, retaining each H
and rank, and remove only native factors. Write G_d=gcd(B2,d,Bmu,d).
Every ordinary source necessarily satisfies

    D_d | G_d for every d|g.                                (M)

Thus G_d<D_d suffices, or more generally D_d not dividing G_d. The latter
is a necessary-divisibility test, not a small-height bound. The factor
degrees are k*phi(d),a*phi(d), summing to K,A. Every coefficient, factor,
scalar forcing exponent and cancellation value belongs to the charge.
The original complete word supplies all inputs, including both seams;
no maximal-order or uncharged discriminant assumption is used.

The exact rotation identities are

    2^a_0 R2,rot(T)=T R2(T)-P2(T),
    U^a_0 Rmu,rot(U)=mu Rmu(U)+Pmu(U).

They hold modulo each paired factor. The root variables have only native
norms there, so common polynomial factors and nonnative resultant parts
are unchanged by rotation. This justifies one phase per necklace. It
does not justify substituting unrelated words or independent prime residues.

Seven of the eight aggregate-height failures have a strict matched bound.
The eighth, (1,1,1,1,4,4), gives

    (D_1,G_1)=(1,1), (D_2,G_2)=(7,7),
    (D_3,G_3)=(37,91), (D_6,G_6)=(13,343).

It refutes a universal strict component-height bound as well. Nevertheless
37 does not divide 91, and 13 does not divide 343, so (M) excludes it.
The mandatory 5/7 word has pairs (1,1),(7,1). The zero-norm word has
(1,1),(7,7),(37,1),(13,1). Thus charged cancellation can preserve a
useful test when the uncorrected determinant vanishes.

All 31 native/cleared controls satisfy (M) in every component. The native
negative source through seventeen has original field-norm gcd 139=|D|;
the two multiplier-five sources have gcd 3=|D|. The 19/5 clearing has
forced field-norm gcd 125, divisible by D=5. Signs and forcing are retained.

The open input is now precise: force a defect of (M) on every hypothetical
nontrivial primitive positive ordinary unit source, or derive a sufficient
structural condition
that supplies another certificate when (M) gives none. The p=73 example
already prevents identifying shared norm primes with the actual closing
place prime by prime. No uniform estimate of the discrepancy is established.
This is a live tested repair, not a declared impossibility.

## Ramified primitive inputs

A possible failure would be a primitive rational unit cycle whose reduced
denominator lies in the overlap of the matched closing factors: every D_d
could divide S without their product D dividing S. The repeated word
(3,3,3,3,3) demonstrates this without primitivity; the
[[theory/g0_cycles/L2998_closing_resultant_pencil_content/_index|pencil content bound accounts for its ramified factor five]].

The retained inputs contain 245 actual positive 3x+c cycles, including scaled
duplicates, found with odd c prime to three between 5 and 101 and additional
c=121,125,169,245,343,625. Discovery used odd seeds below 10001, or 50001
for c=5,7,25,49,125,343; ceilings were 10000 rows, 120 label bits and
600000 memoized states. These are discovery limits, not coverage claims.
The verifier reconstructs every retained cycle from its minimum, forcing and
full word; it does not assert that this list exhausts those search boxes.

None of these 245 inputs realizes the overlap-only failure. The 109 distinct
nonordinary primitive unit words obtained by removing duplicates and ordinary
unit cases all fail the matched divisibility test. The exact input list is
`evidence/assets/offset_cycles.json`. This is a first test of the mechanism,
not a uniform primitive-source theorem or an implication from the conjecture
to a statement about every rational word.

[[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/_index|The exact evidence declares its finite inputs and arithmetic]] recomputes the small necklace domains, all retained overlap inputs and all 31 native controls.
