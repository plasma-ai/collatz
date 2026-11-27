---
name: theory/g1_tower/L11705_fixed_source_profile_twin/_proof
desc: |
  An infinite ordinary positive-source construction preserves valuation data but defeats the useful-vector price.
tags: []
sources: []
created: 2026-10-29T16:10:00Z
updated: 2026-10-29T16:10:00Z
---

# theory/g1_tower/L11705_fixed_source_profile_twin/_proof

***

Verification: author-recorded, tier 0; no independent review or Lean verification. This is a barrier to a
profile-only extension of the useful-vector price, not a counterexample
to the native nonlinear grammar or to L527. The constructed carries are
positive integers, but they are not the native carries and do not satisfy
the H1 clearance inequality.

The counterexample keeps one positive odd ordinary source u_0=7 for
infinitely many rows. It has exactly the same two-prime coefficient
valuations, strict convexity, original denominator bounds and bounded
positive real series as the nonlinear unit-gap grammar. Nevertheless
every nonzero primitive source form has paid gain at most log2(8)=3.
The last-minimum prices cannot follow from these profile properties alone.

## Infinite construction with one source

Put

    d_i=16+i+floor(sqrt(i)),
    k_i=d_(i+1)+1,
    c_i=i(i-1)/2+sum_(j=0)^i floor(sqrt(j)),
    q=2/3, z=2^18/3^17.

Having constructed a positive odd u_i, let a_i be the least nonnegative
residue

    a_i = 2^k_i - 3^d_i u_i (modulo 2^(k_i+1)).

It is odd and nonzero. Take A_i=a_i if 3 does not divide a_i, and take
A_i=a_i+2^(k_i+1) otherwise. Define

    u_(i+1)=(3^d_i u_i+A_i)/2^k_i.                (PT1)

Every u_(i+1) is a positive odd integer; adding the displayed modulus
does not change its parity. Also

    0<A_i<2^(k_i+2),       gcd(A_i,6)=1.          (PT2)

Thus this is an infinite deterministic construction from the same u_0=7,
not a succession of finite realizers. Writing P_N=sum_(i<N)d_i,
K_N=sum_(i<N)k_i and C_(N+1)=3^d_N C_N+A_N 2^K_N gives exactly

    3^P_N u_0+C_N=2^K_N u_N.                     (PT3)

The first four complete algebraic rows (d_i,A_i,k_i) are

    (16,138553,19), (18,44297,20),
    (19,1910075,21), (20,8650631,23).

These are algebraic rows, not complete native Collatz rows. With the
specified gap one, the native carry would be 1. Already the third row
fails positive clearance, since

    1910075^5 > 3^63,

whereas lambda_i>delta k_i would require A_i^5<3^(3k_i), with
delta=1-3log2(3)/5. This explicit failed hypothesis prevents any use of
the construction as a counterexample to H1.

## Identical valuation data and a bounded positive real series

The clocks satisfy

    K_i=c_i+18i,       P_(i+1)=c_i+17i+16.

Consequently

    3^16 C_N/3^P_N = sum_(i<N) f_i z^i,
    f_i=A_i q^c_i,
    v2(f_i)=c_i,       v3(f_i)=-c_i.              (PT4)

The strict convexity and every valuation of a square tail minor are
unchanged from f_i=q^c_i: the unique extremal permutation has the same
valuation, and its multiplied carry units cannot cancel it.

Since k_i+2=20+i+floor(sqrt(i+1))<=21+2i, (PT2) gives

    0<F_real=sum_(i>=0)f_i z^i
       <2^21/(1-4z)<3^16.                        (PT5)

Here q^c_i<=1 and 4z<1. This is an ordinary real bound on a series of
positive terms. The same rational terms converge separately in Q_2.
By (PT3), their 2-adic sum is exactly

    F_2=-3^16 u_0,                              (PT6)

because the difference is 3^(16-P_N)2^K_N u_N, of valuation at least
K_N, and K_N tends to infinity. No real value is assigned to F_2.

## All original coefficient and content costs

Use the same m=3r, n=2r, E, h_j, H, H_Q, G and weights W as in
[[theory/g1_tower/L11704_pade_flag_ternary_content/_proof|the exact-content proof]], with this F instead of the unit-carry series. Thus

    E=m(m+1)/2+mn+18(m+n+1),
    Q(X)=sum_(j=0)^n 2^(mj)a_j X^j/3^h_j,
    P(X)=[Q(X)F(X)]_(degree<=m),
    W(a)=sum_(j=0)^n |a_j| 2^((m+18)j)/3^(h_j+17j),
    Araw=3^(H+16)Q(z),        Braw=3^H P(z).

Write alpha=log2(3) and T=E-alpha[n(m+17)+1].

All these integer denominator clearings remain valid. Every A_i is an
integer unit at two and three. All binary coefficient obligations and
the endpoint precision have the same sufficient valuation bounds as
before. A vector in Lambda_bin therefore gives

    v2(Araw*u_0+Braw)>=E.                         (PT7)

This also follows by applying the polynomial identity to (PT6). In a
finite prefix it follows from the two full residuals in (PT3); neither
residual is removed. Positivity and (PT5) give

    max(|Araw|,|Braw|)<=3^(H+16) W(a).            (PT8)

Indeed |Q(z)|<=W, while |P(z)|<=F_real W<3^16 W.

The binary lattice may have different residue units and a different
shape; equality of valuation profiles is not equality of lattices. It
still has power-of-two index. The exact ternary image calculation of
[[theory/g1_tower/L11704_pade_flag_ternary_content/_proof|the exact-content proof]] applies unchanged: its determinants have unique
extremal terms, all new factors A_i are ternary units, and each
partial-sum column has the same unique last term of least ternary
valuation. Thus, for F_S=Lambda_bin intersect V_S, k=n+1-S,

    rank F_S=k,
    nu_S=v3(ell(F_S))=H-max_(j>=S)H_j<G.          (PT9)

In particular the source functional a -> Araw*u_0+Braw is nonzero on
F_S. An element attaining Braw-order nu_S has source value of that
same ternary order, since its Araw-order is at least G.

## A lower bound opposing the proposed price

Every a in F_S gives an integer source value after dividing both raw
columns by 3^nu_S. If that value is nonzero, (PT7), (PT8) and u_0=7
imply

    2^E <= 8*3^(H+16-nu_S)*W(a).

Thus every vector with

    W(a)<2^[E-log2(3)(H+16-nu_S)-3]

lies in the kernel of the source functional. By (PT9) this kernel has
rank k-1. It follows for every r and every 0<=S<=n that

    lambda_k(F_S;W)
       >=2^[E-log2(3)(H+16-nu_S)-3].             (PT10)

Hence the corrected price in the last-minimum extraction theorem cannot
hold with an unbounded surplus on this twin. Its additional factor
max(1,k/2) cannot repair the contradiction.

The full-contact lattice Lambda_G has the analogous lower bound. All
its pairs are divisible by 3^G, and the source functional on that
full-rank lattice is nonzero (a sufficiently divisible positive multiple
of the first coordinate has positive source value). Therefore

    lambda_(n+1)(Lambda_G;W)
       >=2^[E-log2(3)(H+16-G)-3]
        =2^[T+log2(3)-3].                       (PT11)

This directly contradicts the profile-uniform extension of the full-contact price with
an unbounded surplus. It does not contradict that estimate on the
specified unit-carry grammar.

These inequalities do not forfeit any primitive refund. If g is the
entire gcd of a raw pair, both its height and precision are divided by
the appropriate parts of g. For every resulting nonzero pair (A,B),

    v2(7A+B)-log2 max(|A|,|B|)<=3.               (PT12)

The source-zero pairs B=-7A remain zero, regardless of their formal
coefficient rank or valuation precision.

## Consequence for the live route

The two-prime valuation profile, strict convexity, complete algebraic
source identities, bounded positive real evaluation, the binary index
and the exact ternary image ideal do not suffice for the useful-vector
price. This is an exact failed generalization, not just poor lattice
reduction in a finite sample. A proof for the native nonlinear grammar
must use the actual coefficient units (all 1 there), or an additional
native restriction not shared by this twin. A full H1 proof must still
acquire that restriction on its actual complete carries. Positive
clearance and native carry realization are not supplied by this example.

The negative-toll and multiplier-five cycles are not excluded: PT10--12
are ordinary integer size statements about a fixed source. The native
quinary congruence 2^d u=1 modulo 3 is not replaced by these algebraic
rows. Both full residuals and the existing source-zero fixture at u_0=7
remain necessary controls.
