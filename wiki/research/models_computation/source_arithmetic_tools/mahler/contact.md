---
name: research/models_computation/source_arithmetic_tools/mahler/contact
title: "Source-value contact after common-root removal"
desc: "Common-root contraction and a vertical bound leave a quantitative real-slab escape or source-contact problem at the complete original price."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:16:57Z
---

# Source-value contact after common-root removal

***

Use the complete source, A,Gamma,W,U,V and c=2^11/3^7 from
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the exact conductor construction]].
The fixed original is xi=-(35+cS)/27. Under xi=M, for one
positive ordinary integer M, every form has the same value identity

```text
Z_M=27UM+35U+cV=-c(SU-V).
```

The [[theory/models_computation/L11179_rectangular_weighted_height/_index|uniform first-minimum bound]]
and [[theory/models_computation/L11183_common_root_height_contraction/_index|strict common-root contraction]]
together supply (U,V) nonzero at height Hn^2+O(n+log(n+1)),
with d=ceil(5n/3), J=floor(12n/5). No allowance is lost.
This does not prove Z_M nonzero.

## The exact surviving contact condition

Put F(Z)=sum f_k Z^k and H_l(Z)=sum_(k<l)f_k Z^k. For the
Padé polynomials Q,P defined in L11183 set

```text
N_M(Z)=(27M+35)Q(Z)+cP(Z),
s=min(ord_(Z=1)Q,ord_(Z=1)P),
```

where the zero polynomial has infinite order. Since Q is nonzero,
s is finite. Complete common-root removal divides Q and P by
(Z-1)^s and by the product of the actual integer contents refunded.
The resulting nonzero pair evaluates nonzero at M exactly when

```text
ord_(Z=1)N_M=s.                                  (contact)
```

Its value before the content divisions is N_M^(s)(1)/s!.
Thus the exact remaining supplier is an affordable family satisfying
(contact) at the fixed source. A sufficient alternative supplies
nonzero primitive pairs (a,b) with ab>=0 at the paid height for
unbounded n. Such a pair cannot vanish at any positive M.
Both uniform assertions are open for the actual source.

Dividing N_M alone when Q(1) is nonzero is not another free
common-root operation. The divided difference of F introduces
F'(1), and the finite summation has a nonzero boundary term.
Neither that extra value nor its denominator is supplied by the
unchanged-source consumer.

## Counterexamples delimit the supplier

The [[theory/models_computation/L11184_positive_integer_profile_control/_index|profile control]]
has exactly xi*=1895 on the Thue tape. A retained common-root
quotient at n=10,d=17,J=24 has primitive pair (1,-1895), up to
sign. Its coefficients are nonzero and its value at its own positive
integer original is zero. All the integral contraction assertions
hold. Therefore the generic valuation and denominator profile does
not prove the contact supplier.

Even the actual Thue source refutes an unrestricted positive-cone
assertion for every joint-zero input. A retained vector in
Gamma(7,9,14) has nonzero pair proportional to (1,-1895).
Multiplying both its polynomials by Z-1 and clearing the entire
coefficient vector gives a joint-zero input in Gamma(6,10,14).
Common-root removal returns that same pair. This counterexample
has no asserted affordable height. The actual xi is not identified
with 1895. The required height restriction is therefore essential.

The five explicit fixtures in the
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|retained evidence]]
also include a triple common root and a vector with U=0,V nonzero.
The latter's first quotient row is nonzero, testing the necessary
joint-zero hypothesis directly.

## Finite positive evidence

In the retained 20-case grid, n=3,4,6,8,10, common-root removal
was applied to 68 supplied independent joint-zero vectors. The
three actual tapes are Thue, zero and a retained seeded binary tape;
the fourth case at each n is the profile control on the Thue tape.
All 51 actual-source outputs have ab>0. Eight of the 17 control
outputs do too. These are finite observations, with complete input
vectors retained; they do not prove a uniform cone theorem.

One retained actual Thue quotient, from n=10,d=17,J=24, has

```text
a>0, b>0, gcd(a,b)=1,
v2(a*xi+b)=13333,
max(|a|,|b|)<2^12708.
```

The valuation is computed directly modulo one bit beyond its value,
with a rigorous infinite-tail cutoff. It excludes
1<=M<=2^625-1 for this calibration. It is a finite example;
larger finite margins are already recorded in the
[[research/models_computation/source_arithmetic_tools/mahler/construction|original witness set]].

## A quantitative real separation

Let S_inf and T_inf(m) be the real sum and real tail of the same
positive deposits. These real values are not identified with their
dyadic counterparts. Put

```text
B_m=32*z1^m*q^binom(m,2)/(1-z1*q^m),
epsilon_n=(d+1)c B_(J+n)/62.
```

The [[theory/models_computation/L11187_quadratic_vertical_line/_index|vertical-line theorem]]
shows that U=0,V nonzero forces

```text
||W lambda|| >= 2^nu/[3^(D3-7)(d+1)B_(J+n)].
```

The logarithmic threshold has quadratic coefficient
8log_2(3)(beta+1/2)+5. At beta=12/5 it exceeds the
first-minimum coefficient, so a shortest nonzero vector has U nonzero
for all sufficiently large n. This excludes one exact line, not a
neighborhood of it.

For every positive integer M, the
[[theory/models_computation/L11188_positive_source_real_slab/_index|real-slab theorem]]
gives

```text
Z_M=0  ==>  |U| <= epsilon_n ||W lambda||,
log_2 epsilon_n=-(8log_2(3)-10)binom(J+n,2)+O(J+n+log(d+1)).
```

The implication uses the rational zero relation and positive real
deposits. It does not assume xi=M; that extra equality is needed
only to apply the dyadic conductor to this same ordinary original.
Thus an affordable vector outside this M-independent slab would
supply nonvanishing simultaneously for all positive M. The actual
Thue form with pair (1,-1895) lies inside the slab, as the exact
evidence checks, without identifying its dyadic original with 1895.

An affordable rank-two coefficient image would also suffice: two
independent pairs cannot both vanish at the same M. No equivalence
between this condition, slab escape and the odd-coset height bound is
proved. The bottom-coordinate proxy and separated-component first
tests on the [[research/models_computation/source_arithmetic_tools/mahler/failure_limits|failure page]]
do not supply any of them.

## Source-specific inputs for a repair

The actual reduced numerator, independently of the tape, is

```text
N_k=(7*2^(5k+28)-51*3^(3k+15))/5,
N_(k+2)=59N_(k+1)-864N_k.
```

Consequently

```text
h_(k+2)=(z0+z1)r^epsilon_(k+2)h_(k+1)
        -z0*z1*r^(epsilon_(k+1)+epsilon_(k+2))h_k.
```

The [[theory/models_computation/L11189_positive_common_twist_control/_index|common-twist control]]
keeps the same two exponential components and positive deposits with
adjacent ratio strictly greater than 4. Its original is nevertheless
the fixed positive integer 1895 or 8039. It does not preserve the
displayed recurrence for h itself. Thus merely retaining two components,
positivity and an exponential growth allowance does not supply the
required selection. The exact unit twist is one available distinction;
some other unshared property, such as a precise real growth rate,
could also be relevant.

A next attempt is to use this recurrence on the complete coefficient
image modulo the joint-zero sublattice. Its concrete target is two
independent image pairs, or one slab escape, within the full available
height. The first test compares the actual Thue image at n=12,d=20,J=28
with the fixed-1895 common-twist image, retaining all boundary terms,
coefficient heights and individual contents. A recurrence-adapted
image construction achieving this bound is unproved. Separate component
cancellation and a frozen recurrence adjoint have already failed their
stated first tests; they are not this missing quotient-image estimate.
A uniform lower
bound for the [[theory/models_computation/L11185_weighted_odd_dual_distance/_index|full weighted dual distance]]
is a separate unrefuted route to the stronger odd-coset supplier.

Neither route has acquired arbitrary H1 tapes, a native occurrence
theorem, cofinal useful selection, mixed-source stabilization or the
[[research/models_computation/source_arithmetic_tools/mahler/applications|other priced consumer interfaces]].
The signed 3x-1 cycles through 5,17 and the 5x+1 cycles through
13,17 have bounded periodic clocks; the quadratic-clock premise
does not apply to them. The additional fixed-positive-source profile
control tests the arithmetic step within the quadratic shape itself.
