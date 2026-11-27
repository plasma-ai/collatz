---
name: theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/_proof
desc: "Full native entrances, a 61-letter affine identity, donor normalization and exact original-price comparisons."
tags: []
sources: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:28:55Z
---

# theory/models_computation/source_elimination/L11115_guarded_long_donor_merger/_proof

Use O(x)=(3x+1)/2 on odd integers and E(x)=x/2 on even integers.
For a word of length t and odd count o its affine map is
(3^o*x+b)/2^t. The recursion is b->b for E and b->3b+2^t for O.
Divisibility of its full numerator by 2^t is equivalent to the
word being native: induction modulo 2 forces the first letter,
and the same argument applies to the remaining numerator.

## The terminal identity

The two words, both of length 61, are

    w_s = OOOOEEEOOOOEEOOOOEEEEOOOOOOOOEEEOEEEEOEOEOOEEOOEEEOOOEOEOEEEE
    w_d = OOOOOOEOOEOEOEOOEEOOOOOOEOEOEEEOEOOOOEEOEEOOOOOOEEOOEOEEEEEEO

They have 32 and 36 odd letters respectively. Exact composition gives

    T_w_s(Y-10)    = (3^32*Y+c)/2^61,
    T_w_d(Y/81-10) = (3^36*Y/81+c)/2^61,
    c = 399312570031966951.

Put Y0=2022413263164742297. Direct modular composition shows that
w_s is native at Y0-10 and w_d is native at Y0*81^(-1)-10 modulo
2^61. Therefore both words are native whenever Y is a positive
integer multiple of 81 and Y=Y0 mod 2^61. The two affine values
coincide because 3^36/81=3^32. The retained word inputs and their
separate coefficient and parity replay are under
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_donors/`.

## The two ordinary entrances

Let N>=6 be divisible by 3 and u be positive odd. The OOE block is
(9x+5)/8 and has fixed point -5. Starting at x=2^(N+2)u-5,
after h such blocks the value is

    3^(2h)*2^(N+2-3h)*u-5.

For h<N/3 the power of 2 has exponent at least 5, so the next
OOE is native. At h=N/3 the exponent is 2, and two O letters
are native. Thus, with Y=3^(2N/3+2)u,

    x -- (OOE)^(N/3) OO --> Y-10

in N+2 steps. The same calculation for
m=2^(N-4)u-5 gives

    m -- (OOE)^((N-6)/3) OO --> Y/81-10

in N-4 steps, including the case of zero OOE blocks. Since N>=6,
Y is divisible by 81. On the stated Y guard the terminal identity
therefore gives

    T^(N+63)(x)=T^(N+57)(m),   m=(x-315)/64.

Set M=m+1=(x-251)/64. For N>=6 and odd u>0, M>=0; equality
is possible only for N=6,u=1. This case is outside the guard
because 3^6 is not Y0 modulo 2^61. Hence M is positive and
even, and m is positive: M is a multiple of 4.

Write M=2^a*3^r*w with a>=1 and gcd(w,6)=1. The canonical
rank Q=2^(a+r)*w=2^r*M/3^r has head Q-1, whose first r odd
steps reach M-1=m. Consequently

    T^(N+63)(x)=T^(N+57+r)(Q-1).

If x+1 is canonical, the identity x+1=64M+252 shows that M is
3-free too. Then r=0 and Q=M=(x+1-252)/64<(x+1)/64.
For an arbitrary actual cut x=T^s(R-1), concatenation gives the
source clock s+N+63. Payment under lower-rank induction still
requires Q<R for the same original R. The inequality Q<x+1
alone supplies no such earlier-original comparison.

## The original 34-letter entrance

Let D=3^23=94143178827 and C0=452462283127. Exact composition
of W0=(OOE)^10 EOOO gives length 34, odd multiplier D and
additive numerator C0-5*2^34. If

    n=(2^(N+36)u-C0)/D

is a positive integer, W0 has integral endpoint
x=4*2^N*u-5, so the full-divisibility criterion makes it native.
This is exactly the x used above. For M=2^(N-4)u-4,

    2^40*M=D*n+C0-2^42.

The fixed integer C0-2^42 has 3-adic valuation 2, whereas
D*n is divisible by 3^23. It follows that v3(M)=2 and
Q=4M/9 is canonical. Positivity follows as above; the possible
M=0 would contradict the displayed valuation. Moreover

    D*(R-M)=(2^40-D)*2^(N-4)*u + 17*2^30 > 0,
    R=n+1,

because 5D-C0=17*2^30 and D<2^40. Therefore Q<M<R.
Adding W0 to the source and the two normalizing O letters to
the donor gives the exact head clocks N+97 and N+59.

The actual-cut identity allows u divisible by 3. The 34-letter
application keeps its additional full-original-divisor condition,
which imposes further congruences on u. Neither application replaces
the chosen original's coefficient.

## The whole exponent guard

Take N=N0+P*j, N0=181549864782, P=2*3^23=188286357654,
j>=0, and u=1. Here N is even and v3(N)=3. The exact modular
identity 2^(N0+36)=C0 mod 3^24, together with
2^P=1 mod 3^24, proves that n is an odd positive multiple of 3
for every j. Thus R=n+1 is canonical. The source bound is
2^(N-3)<R<2^N: use 2^37>D, 1<C0/D<5 and the large N.

Now A=2N/3+2=A0+DA*j, with
A0=121033243190 and DA=125524238436. We have
Y0=3^A0 mod 2^61 and v2(DA)=2. The elementary lifting identity
v2(3^(DA*m)-1)=4+v2(m) proves the terminal guard for every
j=0 mod 2^57, including j=0 directly. Its canonical donor is

    Q=(2^(N-2)-16)/9 < 2^(N-3) < R.

In this family v2(Q)=4. Its full entrance is
OO (OOE)^(N/3-2) OO, of length N-2. Thus the donor needs
N+55 steps after its maximal initial odd run before meeting
at head clock N+59. It is not a bounded post-run donor suffix.
The terminal source shadow is c/2^61>0; no payment while that
shadow is below -1 is asserted.

## Controls and scope

Both source forms are 3 modulo 8 and begin OO under 3x+1.
Their first odd image is even under 3x-1 and under 5x+1, so
the same entrance is not native for either control. The full
integer divisor, canonical normalization, positivity and strict
original price are all essential. Algebraic identities on rational
or 2-adic inputs do not provide the natural-rank induction step.
No occurrence theorem for this guard or its complement is proved.
