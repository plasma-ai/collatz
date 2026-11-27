---
name: research/models_computation/native_source_modules/dyadic_contact
title: "Finite dyadic contact and exact signed excess"
desc: "Complete denominator refunds saturate the finite-congruence floor; exact high contact forces a quantified signed excess at one native source."
tags: []
sources: []
created: 2026-10-29T15:50:00Z
updated: 2026-10-29T15:50:00Z
---

# Finite dyadic contact and exact signed excess

These are author derivations and finite checks supplementing
[the complete native source construction](full_conductor.md). The uniform source tool,
the seven consumers, and all conjecture and pillar claims remain open.
Every constructed prefix keeps its stated positive ordinary source unchanged;
finite tests at different named sources do not assert one common orbit.

## The attempted replacement

Write M=2d, T=2^M and let either complete native representation satisfy
2z_(j+1)=z_j+f_j, z_0=N. Its correction polynomial is
E=sum_(j<M) f_j X^j, with N+E(2)=T z_M. Both ordinary corrections and
odd-normalized corrections lie in Z_(2). For deg A,deg P<=d put
W=N sum |A_j|2^j+sum |P_j|2^j.

Exact contact AE-P=0 mod X^M is the retained native construction.
The attempted repair replaces it by

    v2([X^k](AE-P)) >= M-k, 0<=k<M.                  (D1)

This is membership in I_M=(2,X)^M over Z_(2), not equality modulo X^M.
It still gives T | N A(2)+P(2) after complete clearing. The useful image
is prescribed as A(2)=1, P(2)=T-N, so its primitive ordinary value is T.
The question was whether (D1) improves height while retaining informative
native contact and its complete odd prices.

## Finite congruence relaxation attains the floor

Suppose this prescribed image has any feasible Z_(2) coefficient row
and T>N. It has a feasible row with all coefficients strictly positive,
the same degrees and images, and fully refunded price exactly T.

Here is an explicit density construction, not an image-index assertion.
Starting from (A_0,P_0), add to either component combinations of

    (2^M/H)(X^j-2^j), 1<=j<=d, H any positive odd integer.    (D2)

Every addition has zero evaluation at 2 and belongs to I_M. Since I_M
is an ideal and E is over Z_(2), (D1) is preserved. For either target
evaluation v>0, use the strictly positive real polynomial with coefficient
v/((d+1)2^j). Round its coefficient differences at j>=1 to the grid
2^M/H, and let the constant term enforce the unchanged evaluation.
At every j>=1 the absolute error is at most 2^(M-1)/H. The constant
error is at most (2^d-1)2^M/H. The explicit odd value

    H=(d+1)2^(M+d+2)+1

makes every coefficient positive when v>=1. Apply it to v=1 and T-N.

Let D be the least common coefficient denominator of the resulting row.
It is odd. The integral row has affine evaluations D(1,T-N), whose
entire original content is D. Its coefficient gcd is one: any such gcd
divides D by evaluation, while least clearing forbids cancellation of
a factor of D from every coefficient. Consequently clearing and the
actual affine-content refund give the price W=T, with primitive value T
and exact conductor M. No denominator is discarded or counted as free.

At unit parity orders [[theory/models_computation/L12342_native_full_conductor/_index|the exact unit-order interpolation]] supplies the
initial feasible row. The statement also holds at nonunit orders whenever
the finite congruence class is nonempty; feasibility is not inferred from
the unit theorem there. A separate Hermite image solve establishes it at
N=27,M=8,d=4 in both native representations.

Thus replacing all exact coefficient equations by any finite collection
of such congruences does not retain the exact quotient's strict excess
over the arithmetic floor. A generic perturbation (D2) can also be made
divisible by any fixed additional finite congruence modulus: finite
congruences alone do not repair this density issue when arbitrary odd
clearing is completely refunded. Infinite compatibility or a quantitative
restriction on the admissible denominators is a different hypothesis.

## Repair: allow only the native prime-power budget

The preceding proof might seem to spend unnatural odd primes. There is
also a precise construction with a prescribed odd clearing budget D.
Let Q be a feasible Z_(2) row with images (1,T-N). For each coefficient
of DQ take its least nonnegative residue modulo 2^(M-j). For each
component let S be the weighted evaluation of these residues. Then

    0 <= S < (d+1)T,
    S == D*v mod T, with v=1 or T-N.                 (D3)

The second assertion follows because each coefficient was changed by
an element of I_M. Add Dv-S to the constant coefficient. The evaluation
is now exactly Dv, and (D1) is unchanged. This row is nonnegative
whenever both residual budgets S<=Dv hold. In particular it succeeds if

    D >= (d+1)T and T>N.                            (D4)

Its entire original content is D and its price after that refund is T.
If the coefficient gcd is g, least clearing of the divided rational row
is D/g and its full affine content is D/g. This correctly retains the
possible coefficient gcd; it is not automatically one in this version.

For the ternary native budget take D=3^o_M. Exactly

    D/T=x_M/t_M, t_M=2^M x_M/3^o_M.                 (D5)

The finite test succeeds at the original N=27,M=8 fixture with D=2187
in both representations. It also succeeds at N=63728127,M=52. At
N=871,M=48 the residue construction fails in both representations;
this is failure of this chosen coset representative, not a nonexistence
theorem for all native-budget lifts. The complete test has 31 successes
among 42 cases, all at the floor.

Under hypothetical ternary divergence the retained distinct-path argument
gives sum 1/x_M<infinity and bounded t_M<=L(N). Hence
limsup x_M/M=infinity: an eventual upper bound x_M<=C M would contradict
the reciprocal sum. At unrestricted full degree d=M-1, the full-width
source-image construction is available once an interior state is odd,
so (D4)-(D5) give cofinally many floor lifts using only 3^o_M.
This last assertion uses that full-width construction, not balanced
unit-order interpolation. At balanced degree M/2, overlap of affordable
times with the eligible orders remains unproved. Neither version supplies
strict gain. Merely restricting the odd primes is therefore not a repair;
a specific finite exponent restriction can change feasibility but still
needs its own useful consumer.

## Repair: retain exact high contact and use its sign constraints

For the positive ternary map f_j>=0 in both native representations,
and f_j=0 exactly at even states. Exact high contact reads

    sum_(j=0)^d A_j f_(k-j)=0, d+1<=k<2d.           (D6)

If A has nonnegative coefficients, each j with A_j>0 must have a zero
column: f_(d+1-j)=...=f_(2d-1-j)=0. This is a literal even run of length
d-1, starting at s=d+1-j<=d+1. Ordinary positive integrality gives
x_s>=2^(d-1). The elementary ternary ceiling

    x_s+1 <= (N+1)(3/2)^s

therefore implies 4^d < (N+1)3^(d+1). In particular, once

    4^d > (N+1)3^(d+1),                             (D7)

no high column is zero and no nonzero nonnegative head satisfies (D6).
The stated inequality is a convenient sufficient threshold, not the
sharp necessary threshold. It holds eventually for each fixed N because
4>3. It also holds for the positive 3x-1 controls, whose ordinary
corrections remain positive; no positive normalized-tail assertion is
made for their signed normalized corrections. The analogous 5x+1
growth ceiling has 5^(d+1), which supplies no eventual (D7).

There is a fully paid quantitative version. Let

    a_j=2^j A_j, g_i=2^i f_i,
    r_j=sum_(k=d+1)^(2d-1) g_(k-j),
    r_min=min_j r_j, r_max=max_j r_j,
    t_max=max_(0<=j<=d) 2^(M-j) z_(M-j).

Assume every r_j>0 and the exact endpoint quotient is v>0. Summing
2^k times (D6) gives sum a_j r_j=0. If a_+ and a_- are the positive
and negative weighted head masses, then r_min a_+<=r_max a_-.
The full endpoint identity gives

    T v=sum a_j t_(M-j) <= t_max a_+.

Since N A(2)+P(2)=Tv, the excess W-Tv is exactly twice the sum of
the negative weighted masses in N A and P. Therefore

    W >= T v (1+2N r_min/(r_max t_max)).             (D8)

This bound retains the whole endpoint and all signs. At primitive odd
images its rational coefficient price is exactly the completely refunded
price of L12342; (D8) survives that clearing and content operation.
It also bounds the real quotient minimum with v=1.

For the normalized ternary sequence, each nonzero g_i is at least
(1/3)(2/3)^i, because o_(i+1)<=i+1. Thus under (D7),

    r_min >= (1/3)(2/3)^(2d-1),
    r_max <= t_M-N, t_max=t_M,
    W/(Tv)-1 >= 2N (2/3)^(2d-1)/(3 t_M(t_M-N)).      (D9)

On a hypothetical divergent source, replacing t_M by its finite upper
bound L gives a positive source-dependent constant times (4/9)^d.
This is a lower separation bound, not the required contradictory upper
bound and not a proof of divergence exclusion. Ordinary-channel (D8)
is valid with its actual t_max, which can be much larger; it is not
silently given the normalized bound L.

## Third attempt: sparse exact heads and the full inverse problem

The simplest exact repair of a small late correction uses two signed head
terms. This has a stronger source obstruction than the positivity test.
If a nonzero exact head has precisely two terms at j!=h, (D6) says the
two high columns are proportional. If neither column is zero, their
zero/nonzero patterns coincide. The literal parity words of length d-1
starting at d+1-j and d+1-h are therefore equal.

For any two starts following the same L-letter native parity word, the
integer endpoint identity gives 2^L | x_s-x_t: its multiplier is odd.
Here s,t<=d+1. Under (D7) both starting states are smaller than 2^(d-1),
so their divisible difference is zero. Equal states on one deterministic
path imply actual eventual periodicity. Consequently a hypothetical
divergent ternary source has no exact head with one or two terms beyond
(D7). Three or more signed terms are not excluded by this argument.

At a unit order the exact high-contact kernel is two-dimensional. If
Q0,Q1 are its image-coordinate basis, all possible decreases of head
support occur at the finitely many directions u Q0_j+v Q1_j=0. Grouping
their exact projective directions computes the true minimum head support;
checking a handful of random short rows is unnecessary. The accompanying
probe enumerates every such breakpoint, preserves source-zero directions
as source-zero, and prices useful directions with their actual primitive
conductors, including even heads and extra valuation of v.

The source-support test does not give a bound for a signed lift of growing
support. A prospective upper bound on the selected inverse must use more
than compactness, positive corrections and integral original states.
Indeed the fixed ceiling path c_0=1, c_(j+1)=ceil(3c_j/2) has

    z_j=c_j/3^j, f_j=(c_j mod2)/3^(j+1),
    1 <= 2^j z_j < 2.

It is strictly increasing. Eventual parity periodicity would force zero
integer differences by unlimited powers of 2, so its parity is not
eventually periodic and unit Hankel orders are cofinal. The same even-run,
two-column and sign-balance arguments apply. In particular (D9) has the
explicit lower bound (1/3)(2/3)^(2d-1). Thus a compact-boundary argument
that supplied a smaller asymptotic upper excess from only those inputs
would falsely exclude this fixed ordinary source. Its precise missing
native property is the even rule: its denominator exponent is j, not
the native odd count o_j. The ceiling path is not a Collatz orbit or a
counterexample to the conjecture.

The next native filtration has also had its first algebraic test. For a
normalized high row k, multiply by 3^o_(k+1). Every nonzero entry is
3^(o_(k+1)-o_(k-j+1)), and the most recent odd position is its unique
unit entry modulo 3. The reduced rank is therefore the number of distinct
unit-column positions. All 60 tested normalized native/control spaces
satisfy this statement (with prime 5 for the quinary controls). At d=40
the ranks modulo 3 are 5,4,4 at sources 27,871,63728127. The common
coefficient clearing of the two full image-basis rows has respective
3-parts 3^4,3^6,3^6 and prime-to-3 parts of 252,203,202 bits.

These are exact finite descriptions, not a price estimate. In particular
that entire clearing is refunded at a coprime odd image; its large
prime-to-3 part is not an extra bill on top of F_d. Neither small rank
modulo 3 nor the moving unit position controls the rational signed norm.
The ceiling control also has a unique most-recent-odd unit after its
least row clearing. The potentially native information is the complete
exponent difference o_(k+1)-o_(k-j+1), not that unit pattern alone.
Controlling a useful inverse through the higher valuation layers and
actual rational coefficient ratios remains open.

## Exact failure point and next link

The finite-congruence route breaks as a useful height discriminator:
even complete native-prime payment can produce equality without informative
exact contact. Retaining exact contact restores a positive excess and
rules out the first sparse repairs. This does not close the space of
signed heads with growing support, source-conditioned filters, different
degree allocations or other generation rules.

The next input must control a useful signed inverse direction while
retaining the actual law f_j=e_j/3^o_(j+1). One sharpened sufficient
form is an upper excess o((4/9)^d) on cofinal normalized unit orders;
(D9) would contradict it. Universally conditional on ternary divergence,
this supplier is L529-equivalent by the contradiction and vacuity, not a
strictly weaker K. The acting tool remains a source-conditioned inverse
estimate, now with a quantified sign-separation benchmark. No such upper
estimate has been proved here; its ordinary-channel or coupled analogue
would require its own complete price and transfer.

All seven application suppliers remain separate. This beta=2 calculation
does not give GE root credit or the other two fixed-ratio exclusions, an
actual H1/reset height bound, mixed-source stabilization, an originally
paid re-entry/merger, common-endpoint family constants, or admissible form
occurrence on every forbidden orbit including cycles.

## Reproduction and scope

The [evidence entry point](evidence/main.py), through `util/dyadic_contact.py`,
reconstructs every native prefix,
both correction channels, every denominator, finite congruence, original
image, entire content, price and support test. It includes the exact
3x-1 cycles through 5 and 17 and 5x+1 cycles through 13 and 17. No hash,
cached success or external premise is needed. Its disposable output reconstructs complete finite witnesses. The finite computations test the displayed algebra and
the proposed repairs; they do not test an infinite hypothetical source or
warrant independent standing. All required inputs are the explicit finite domains in the retained code.

The completed check covers 42 relaxed positive lifts, 31 successful
native-prime residue lifts among those same 42, 553 source-support and
parity-window cases, 13 ceiling quotient minima, 120 exact head-support
spaces, and the 60 normalized prime filtrations within those spaces.
All predicates use exact integers or rational numbers and remain active
under optimized Python. These are author checks, not independent examination.
[The exact-offset continuation](exact_offset.md) gives fixed-source controls
retaining the native odd-count normalization and all specified finite prime
depths, and isolates the continuous inverse price still missing.
