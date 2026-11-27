---
name: theory/models_computation/source_elimination/L12340_centered_inverse_template_limits/_proof
title: "Complete centered inverse-template limits: proof"
desc: "Finite native-lift certificates exclude nine single-center and specified two-center languages at all their exponent parameters on two fixed originals."
tags: []
sources: []
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:30:00Z
---

# Complete centered inverse-template limits: proof

***

## Conventions and fixed originals

Use T(n)=n/2 for even n and T(n)=(3n+1)/2 for odd n. Shifted
inverse letters are E(H)=2H-1 and O(H)=2H/3, read in written order.
Native means every division gives an integer with physical state H-1>0.
A canonical rank is positive, even and not divisible by3. Payment always
means Q<R against the unchanged original.

For j in {25,j_star}, define

    j_star=j*=1459496671757834122103436258709470307111638647474261862182822545006511862668855,
    D=3^23=94143178827, C0=452462283127,
    N=181549864782+188286357654*j,
    n=(2^(N+36)-C0)/D, R=n+1,
    H0=2^(N+2)-4, B=(2^(N+7)-209)/81.

These ordinary sources and the actual entrance are established in
[[theory/models_computation/source_elimination/L11642_finite_departure_endpoint_decoder/_index|L11642]].
They satisfy 2^(N-3)<R<2^N, R=12 modulo16, R=1 modulo3,
B=24 modulo27 and 2R<B<2^(N+1). The direct native inverse entry
O^4 E at H0 equals B. The original source reaches H0-1 at clock34.
The exact shared input is
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/assets/fixed_source.json`.

## Single-center language

From B use an E retuning followed by a contracting inverse cycle. The two
negative physical cycles through -5 and -17 give these even shifted phases:

| h | inverse C | rho |
| --- | --- | --- |
| -4 | EOO | 8/9 |
| -6 | OEO | 8/9 |
| -16 | EEEOOOEOOOO | 2048/2187 |
| -24 | OEEEOOOEOOO | 2048/2187 |
| -36 | OOEEEOOOEOO | 2048/2187 |
| -54 | OOOEEEOOOEO | 2048/2187 |
| -40 | EOOOOEEEOOO | 2048/2187 |
| -60 | OEOOOOEEEOO | 2048/2187 |
| -90 | OOEOOOOEEEO | 2048/2187 |

The words are reconstructed from the negative ordinary cycles in the
evidence. If p=o(C), ell=length(C), then

    F_C(X)=h+rho(X-h), rho=2^ell/3^p,
    W=O^4 E^(b+1) C^k O^r,
    Qr=(2/3)^r [h+rho^k(2^b(B-1)+1-h)],
    b,r>=0, k>=1.                                 (5)

The full native tail guard, with no spare trit imposed, is

    2^b(B-1) = h-1-h*3^(pk)*2^(-ell*k)
                    modulo 3^(pk+r).              (6)

The direct guard is the reduction of (6) modulo 3^(pk). End integrality
is enough for all previous O divisors. A canonical endpoint requires the
final extra trit to be nonzero; the exclusions below do not even need to
assume canonicality until using its positive binary height.

Here is the finite reduction that closes **all** b,k,r on both j* and j25.

* If b>=k+r, then 2^b rho^k(2/3)^r>1 because rho>1/2. The constant part
  of Qr is greater than h, so Qr>B-1+h>R. A payer must have b<k+r.
* Direct admission implies 3^(pk) divides the positive integer
  Cb=2^b(B-1)+1-h<2^(N+b+2). Since p>=2 and 3>2,
  2k<N+b+2.
* The final endpoint is divisible by 2^(r+1), because C ends O. Payment
  Qr<R<2^N forces r<=N-2. Using rho>3/4 gives

      2^b rho^k(2/3)^r > (27/16)*3^((b-N)/2).

  If b>=N this exceeds 1 and again Qr>B-1+h>R. Thus every payer has b<N.

For any unit target modulo 3^m there is a unique exponent class modulo
2*3^(m-1), because v3(4^t-1)=1+v3(t). Lifting from m to m+1 chooses
one of b,b+2*3^(m-1),b+4*3^(m-1); least nonnegative representatives are
nondecreasing. First lift the direct guard until its least b reaches N.
This cuts off all larger k. For each earlier k, the right side of (6)
is fixed as a 3-adic target, so lift it in r until its least b reaches N.
This cuts off all larger r. At earlier r, only representatives b<k+r
can pay. The exact test finds **none**.

There are 421 inner cutoff certificates, with largest r cutoff 187.
The outer cutoffs at j* are k=95 for the two -5 phases, 28 for h=-16,-36,
and 27 for the other five phases; at j25 they are 14 or 4/5. The retained driver recomputes these from the original source and
does not trust cached success.

Consequently every native word in (5), for all b,r>=0,k>=1, is unpaid on
both specified inputs. This includes every admissible larger exponent
representative and every final O normalization. It does not exclude a
different entry, an intervening E insertion or a changing center.

The bound b<N and nested cutoff proof include every larger
representative. Their use of positivity is essential: an actual positive input
cannot equal a negative fixed center or acquire an ordinary zero endpoint.

## Two centers with no intervening E run

To get outside the preceding exclusion, use C1=EOO at h1=-4 and
C2=EEEOOOEOOOO at h2=-16, in either order, and allow all parameters in

    W=O^4 E^(b+1) C1^k C2^l O^r,
    b,r>=0, k,l>=1.                                (7)

This requires its own full test; it is not an inferred consequence of (5).
Write Kc=k+l and rho_i=2^ell_i/3^p_i. The endpoint has coefficient
sigma=2^b rho1^k rho2^l(2/3)^r on B-1. Its constant is a convex
combination of 1,h1,h2, and then 0 after tail scaling, so is at least -90.
If b>=Kc+r, sigma>1 and the original price fails. A payer needs b<Kc+r.

Both cycle admission integers are positive and less than 2^(N+b+2):
the first is E^b(B)-h1, and the second is F_(C1^k)(E^b(B))-h2.
The second value is smaller than E^b(B) before subtracting h2, since
rho1<1 and h1<0. Hence 2k<N+b+2 and 2l<N+b+2, or Kc<N+b+2.
As before r<=N-2. Therefore

    sigma > (81/64)*(3/2)^b*2^(-N).

For b>=2N this exceeds 1, so every payer has b<2N.

These bounds give three nested monotone cutoffs. Divide the following
targets by B-1, using modular inverses of powers of 2:

    first:  h1-1,
    second: h1-1+(h2-h1)*3^(p1*k)*2^(-ell1*k),
    final:  beta/u-1,

where (u,beta,d) are the coefficients of C1^k C2^l. The moduli are
respectively 3^(p1*k), 3^(p1*k+p2*l), and 3^(p1*k+p2*l+r).
At fixed earlier parameters each target is fixed, and the least exponent
is nondecreasing in the next parameter. Reaching 2N cuts off all later
values. In the remaining ranges test exactly all representatives
b<k+l+r and their full native price.

All four source/order cases finish. The inner certificate counts are
1222 and 1221 on j*, and 19 and 20 on j25: 2482 total. There is no
representative satisfying the necessary price bound in any remaining case.
Thus (7) is unpaid for all its parameters, in both chosen orders on both
unchanged inputs. No third center, other phase order or intervening retuning
is excluded by this statement.

The failure mechanism is precise: a single entrance exponent is forced
outside the region that could retain the original price, even when the
contracting center changes once. More repetitions and a longer final O run
in these languages cannot repair it.


## One or two E letters between the centers

For each c=1,2 include all four ordered pairs drawn from
C_A=EOO and C_B=EEEOOOEOOOO, including equal centers. The word is

    O^4 E^(b+1) C1^k E^c C2^l O^r,
    b,r>=0, k,l>=1.

The constant is no longer convexly bounded independently of c. The full
[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/center_retuning|positive-admission argument for inner retuning]]
proves directly, for S=b+c and Kc=k+l, that every payer must satisfy

    sigma=2^S*rho1^k*rho2^l*(2/3)^r<2,
    S<=Kc+r, S<2N.

Its proof uses A0-h1=3^(p1*k)*m1 with m1 a positive integer,
(X-1)/(X-h1)>=3/8, and the exact amplified-constant identity. It does
not assume the single-center conclusion to obtain these weaker bounds.
The sharper mixed-center bound S<3N/4 is available but not needed here.

The direct first-cycle target for 2^b is (h1-1)/(B-1). At fixed k,c
the second target is

    [h1-1+((h2-1)*2^(-c)-(h1-1))*3^(p1*k)*2^(-ell1*k)]/(B-1),

modulo3^(p1*k+p2*l). At fixed k,l,c the final target is
(beta/u-1)/(B-1), modulo3^(p1*k+p2*l+r), where (u,beta,d)
are the coefficients of C1^k E^c C2^l. These targets are fixed when
the next parameter increases. Lift the least b until it reaches 2N;
then no later parameter in that lift can pay. Before that cutoff,
explicitly include every exponent representative with b+c<=k+l+r.

The retained exact computation closes all sixteen source/pair/c cases.
It produces 14586 innermost cutoff certificates and finds zero
representatives in the necessary price range. Thus no native endpoint
in these languages is cheaper than R. This includes all larger exponent
representatives and all final O normalizations. It says nothing about
c>=3, a third center, another entry or arbitrary inverse words.

## Exact finite certificate and control scope

The driver recomputes the 421 single-center, 2482 switched-center and
14586 inner-retuning cutoff certificates from the shared source. Each
outer termination is witnessed by a least-root lower bound at least N
or2N as required, not by a loop cap. Fixed-target least roots are
nondecreasing because each next root equals the previous root plus zero,
one or two times the old period. Values returned after early termination
are lower bounds only. Every earlier admissible representative in the
necessary price range is included.

Ordinary positivity is essential to the admission-size and binary-height
bounds. The 3x-1 words fix positive shifted centers6 and18; their
admission integer can vanish there, so the argument cannot exclude those
control cycles. The 5x+1 map uses a different divisor and different
positive cycle centers. The shared check replays the complete controls.
All finite certificates are author evidence, without an independent tier.
