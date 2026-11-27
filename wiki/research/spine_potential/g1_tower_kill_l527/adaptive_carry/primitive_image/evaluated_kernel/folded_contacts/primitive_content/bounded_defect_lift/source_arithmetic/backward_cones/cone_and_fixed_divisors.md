---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/backward_cones/cone_and_fixed_divisors
desc: "Positive backward cones, full primitive pullback, and the finite-word fixed-divisor allowance."
tags: []
sources: []
created: 2026-10-29T12:19:17Z
updated: 2026-10-29T12:19:17Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/backward_cones/cone_and_fixed_divisors

***

Standing: author-recorded elementary arguments. No independent review and no
unconditional H1 selection are claimed. All variables below refer to one
complete original prefix; no earlier deposits are deleted.

## The positive-cone supplier implication

For a shortcut 3x+1 word of length t, let s be its odd count and c its
ordinary carry, so

    2^t x_t = D M + c,       D=3^s.

For a nonempty prefix containing an odd letter, c>0. Let xi be the unique
two-adic source of a compatible infinite continuation. Define

    Gamma_t = {(a,b) in Z^2 : a c + 2^t b = 0 mod D},
    ell_t = the shortest nonzero Euclidean length in Gamma_t,
    Theta_t = 2^t ell_t / (D+c+2^t).

The lattice has index D, since 2^t is invertible modulo D.

**Proved.** There is a positive-coefficient primitive affine polynomial P_t
at the original source with

    v2(P_t(xi)) - log2 ||P_t||_1 >= log2 Theta_t - log2 6.

Zero source values may be interpreted as having infinite valuation. The
positive coefficients guarantee P_t(M)>0 for every positive integer M.
Consequently, a cofinal sequence with Theta_t tending to infinity supplies
guarded certificates and excludes a positive integer source. This is a
sufficient selection condition, not a proved property of H1 words.

**Proof.** A shortest vector of length ell extends to a lattice basis.
Reduce the second basis vector by the first. Its parallel component has
absolute value at most ell/2; its perpendicular component is D/ell.
The elementary pigeonhole bound ell^2<=2D therefore gives

    ||b1|| <= 2D/ell,       ||b2|| <= sqrt(2)D/ell.

The centered basis parallelogram has covering radius less than
R=2D/ell. Rounding the basis coordinates of (2R,2R) gives a lattice
point (a,b) with 0<a,b<3R=6D/ell. Put

    v = (a c + 2^t b)/D,       F(X)=a X+v.

Both coefficients are positive integers, and

    a+v <= 6(D+c+2^t)/ell.

The complete affine identity, applied in Z_2 to the compatible source,
gives

    F(xi) = (2^t/D)(a x_t(xi)+b),

so v2(F(xi))>=t. Write g=gcd(a,v), and P=F/g. Then

    v2(P(xi)) - log2 ||P||_1
      >= t - v2(g) - log2((a+v)/g)
       = t - log2(a+v) + log2 odd(g)
      >= log2 Theta_t - log2 6.

Thus the complete coefficient gcd is paid exactly, including its binary
part. The result needs no source-value rank assumption and no unknown root
guard. It does need the separate growth bound on Theta_t. Since the degree
is one, any fixed evaluation bound B costs only log2 B. QED.

**The missing input is sharp on actual positive integer orbits.** If the
prefix is realized by the one integer M>=1, then (1,-x_t) belongs to Gamma_t.
Hence ell_t<=sqrt(1+x_t^2)<=x_t+1 and

    Theta_t <= (D M+c+2^t)/(D+c+2^t) <= M.

Thus proving Theta_t unbounded on integer H1 orbits would indeed prove
L527. This is not an unconditional estimate, a strict weakening of L527,
or a way to deduce the missing growth from rank and covolume. It exposes
the exact first-minimum estimate that this construction requires.

## The backward cone is an original-source sector

Every positive backward affine form aY+b with
a c+2^t b divisible by D pulls back, after the known D-content is
removed, to

    aX+v,        v=(a c+2^t b)/D>0.

Conversely, an integer pair (a,v) with a>0, Dv>=ac, and

    Dv-ac = 0 mod 2^t

gives the backward form with b=(Dv-ac)/2^t>=0. The congruence is precisely
a xi+v=0 mod 2^t. Hence the backward cone is the sector v/a>=c/D of the
original congruence lattice. It is a useful explicit guard and an exact
computational operation; it is not independent information about the source.
This observation prevents interpreting the finite gains as an all-H1 proof.

The exact original norm before primitive division is

    a+v = (1+c/D)a + (2^t/D)b.

The two endpoint coordinates therefore have different prices. Charging
the norm a+b and then using that price as if it were the primitive original
norm loses this distinction.

## Finite-word ternary precision after primitive pullback

Let Q(Y) be an integer polynomial of degree d and put

    F(X)=2^(td) Q((3^s X+c)/2^t),
    g=content(F),       P=F/g.

F is integral, P is primitive, and, for any actual realizer M,

    v3(Q(x_t)) = v3(g)+v3(P(M)).

The first term is coefficient content and is removed by full original
normalization. It is not an extra precision dividend.

**Proved.** If a finite parity word alone guarantees v3(P(M))>=J for every
positive integer realizer M of that word, then

    J <= v3(d!).

Every finite parity word has exactly one residue class modulo 2^t of
integer realizers. That class is dense modulo every power of three:
positive representatives of r+2^t k cover all such residue classes.
Therefore the guaranteed divisibility holds for every integer input.

For any primitive integer polynomial of degree d, its fixed divisor
divides d!. Indeed, if f divides every P(n), every forward difference
Delta^j P(0) is divisible by f. Newton interpolation expresses
P(X)=sum_j Delta^j P(0) binom(X,j). Multiplication by d! makes every
coefficient divisible by f. Primitivity then gives f|d!.
The same argument works on a parity cylinder because its step is a
three-adic unit. This proves the bound.

The factorial allowance is necessary: X(X-1)(X-2) has primitive
coefficients but every integer value is divisible by three. It cannot
be silently identified with coefficient content. On a degree-N family,
v3(N!)<=N/2 supplies only O(N) bits. Such a finite-word ternary dividend
alone cannot pay an existing negative cubic price.

This is a scoped statement about divisibility forced uniformly by a finite
word. Additional congruences derived using an infinite H1 hypothesis are
not covered; none is proved here. It also does not obstruct the positive
cone construction: that construction uses backward congruence to select an
original polynomial and gains binary precision after normalization.

## The reverse-residue dynamics has no hidden extra digit source

Put r_t=c_t 2^(-t) mod 3^(s_t), chosen in [0,3^(s_t)). For the next word
letter w_t in {0,1}, set D'=3^(s_t+w_t), and choose delta_t in {0,1}
to make the numerator below even:

    r_(t+1) = (3^(w_t) r_t+w_t+delta_t D')/2.

The resulting number is already the canonical residue. Define

    R_t=(2^t r_t-c_t)/3^(s_t).

Then R_0=0 and R_(t+1)=R_t+delta_t 2^t. Also
R_t=-c_t 3^(-s_t) mod 2^t in [0,2^t). Consequently the delta_t are
exactly the binary digits of the original two-adic source. On an actual
positive integer source they are eventually zero.

Trying to prove that reverse lifting must keep producing corrections under
H1 is therefore a concrete restatement of the source-arithmetic problem.
The recurrence itself provides no lower bound on the frequency of corrections
and no lower bound on ell_t. An integer-specific H1 estimate is still needed.

For a general odd multiplier a and sign eta, replace 3^w r+w by
a^w r+eta w and use D'=a^(s+w); the same lift/source-bit identity holds.
The positive-cone norm estimate above uses c>0, as supplied by 3x+1 and
5x+1. Under the negative sign one must retain the sign of c and check the
original intercept; the old seed-seven root is not removed by transport.
