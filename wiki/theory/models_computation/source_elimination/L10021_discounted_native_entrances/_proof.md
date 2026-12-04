---
name: theory/models_computation/source_elimination/L10021_discounted_native_entrances/_proof
desc: "Exact original prices, native entrances, the first forced exit and four complete meeting guards."
tags: []
sources: []
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:15:14Z
---

# theory/models_computation/source_elimination/L10021_discounted_native_entrances/_proof

***

The original is the integral family of
[[theory/models_computation/source_elimination/L5511_terminal_companion_switch/_index|L5511, including its original entrance clock]].
The guard extension uses
[[theory/models_computation/source_elimination/L10014_finite_formal_guard_obstruction/_index|L10014's scaled binary parameter isometry]].
Both results are consumed at their author-recorded standing.

## The prescribed original and the omitted price

Use T(x)=(3x+1)/2 on odd integers and T(x)=x/2 on even integers. Keep

    A=121033243190+125524238436*j, j>=0,
    N=3(A-2)/2=181549864782+188286357654*j,
    n=(2^(N+36)+17*2^30)/3^23-5,
    R=n+1, T^(N+36)(n)=x_0=3^A-10.

These are the original and entrance of L5511. In particular N is even,
v3(N)=3, and R is the original canonical rank. For positive x, with odd
part y, rho(x)=(y+1)*(2/3)^v3(y+1). H(R) says that every positive
canonical head below R terminates.

Take m=2^N-5. Since N is even and N-2 is not divisible by 3,

    v3(m+1)=v3(2^N-4)=1+v3(N-2)=1.

Thus its canonical rank and head are

    Q=(2^(N+1)-8)/3,     Q-1=(2^(N+1)-11)/3.

Both are positive and Q is even and 3-free; v2(Q)=3. The native first
odd step of Q-1 reaches m. The following (OOE)^(N/3) reaches

    z_0=3^(2N/3)-5=3^(A-2)-5

after N more steps. These OOE blocks are native: before each block its
value has the form 3^(2h)*2^(N-3h)-5 with N-3h>=3.

This donor is originally affordable. Exact subtraction gives

    3^23*(R-Q)
      =(2^36-2*3^22)*2^N + 17*2^30-4*3^22 > 0.

The coefficient of 2^N is positive, and the whole expression is positive
already at N=6. The original N is much larger. Thus Q<R without resetting
R to a later source rank. A sufficient offset cutoff d<=-3 for c=5 misses
the genuinely affordable d=-2 donor. The displayed head families require
their full canonical prices, not raw head-size bounds.

## Uniform higher compact relation and first exit

Put Y=3^A and W=x+1. Every member has A=2 modulo 4. The source begins
OOOO, while z_0=3^(A-2)-5 begins EE. At terminal-relative clock two,

    x_2=(9Y-85)/4,
    z_2=(Y-45)/36,
    x_2+1=81*(z_2+1).

The donor remains positive. Its head clock is N+3 and the original's head
clock is N+38. More generally, at terminal-relative clock t these clocks
are N+1+t and N+36+t; their difference is always 35.

For the normalized relation

    u*W_z=v*W_x+g,
    u=3^max(-e,0), v=3^max(e,0),

the state is (-4,0). The source's actual first odd run has finite length

    k=v2(3^A-9)=2+v2(A-2)>=4.

Common odd steps preserve (-4,0). Therefore the state is (-4,0) at every
clock 2 through k. The first actual even step gives

    (e,g)=(-4,40),     x_(k+1)=81*z_(k+1)+40.

The source head clock is N+k+37; the donor head clock is N+k+2.
Both clocks refer to the same frozen j and unchanged R.

There is also a uniform next step. From (-4,40), either actual source bit
gives (-4,60), that is x=81z+20. The next two source bits lead to
g in {75,85,105,135}, with e=-4 and g odd. The following actual bit
gives the following eight first-disagreement charts at clock k+5:

| e | g | Source relation |
|---:|---:|---|
| -3 | 37 | x=27z-11 |
| -3 | 42 | x=27z-16 |
| -3 | 52 | x=27z-26 |
| -3 | 67 | x=27z-41 |
| -5 | 234 | x=243z+8 |
| -5 | 249 | x=243z-7 |
| -5 | 279 | x=243z-37 |
| -5 | 324 | x=243z-82 |

All eight occur at positive originals. At k=4, the words
111100000, 111100001, 111100010, 111100011, 111100100, 111100101,
111100110, 111100111 are realized respectively by
j=8,24,16,0,12,28,4,20, with the corresponding table rows determined
by direct native replay. This is a finite list of actual first exits,
not a theorem that later exits stay in this list.

## Exact paid guards using this donor

The following equal-length terminal words have source odd count o and
donor odd count o+2, and the same signed affine constant C. Hence

    2^t*x_t=3^(A+o)+C=3^(A-2+(o+2))+C=2^t*z_t.

Every word pair is native on the entire indicated guard, by the parameter
isometry v2(3^(A0+DA*j)-3^(A0+DA*j'))=4+v2(j-j'). The exact inputs are:

    j=85 mod 2^22, t=26, o=13, C=79582517:
      source 11111010100000010110100101
      donor  00111010110111011011001100

    j=155 mod 2^22, t=26, o=13, C=19753109:
      source 11111111011000100100000001
      donor  00111111011010111100001100

    j=150 mod 2^46, t=50, o=28, C=4291369615095767:
      source 11110110101101000011010011100011010011111000011101
      donor  00110110011110101110111011111001010101010001111100

For the first two guards the head clocks are N+62 and N+27; for the third
they are N+86 and N+51. H(R) pays each guard through Q<R. The bank using
sufficient cutoffs for its four shapes is unpaid through these clocks on the displayed
representatives. No conclusion about all originals outside the guards
follows.


## A different entrance changes the affordable bank

Retain the prescribed original defined above:

    A=121033243190+125524238436*j, j>=0,
    N=3(A-2)/2=181549864782+188286357654*j,
    X=2^N,
    n=(2^36*X+17*2^30)/3^23-5,
    R=n+1, T^(N+36)(n)=3^A-10.

Here n is odd and divisible by three, n=11 modulo16, and R is its
canonical rank. Define actual positive odd heads

    b=(n-5)/2,                h=n/3-2.

They satisfy T(h)=b. Write r=v3(h+1). The canonical rank of h is

    Q_h=(h+1)*(2/3)^r <= h+1=(R-4)/3 < R.

The canonical head Q_h-1 reaches h in r native odd steps. The value r
depends on the original and is not assumed to be zero.

The word

    V=1101101101101101101101101101110110

has length34 and23 odd letters. Direct affine composition gives

    T_V(b)=(3^23*b+341330004343)/2^34=2X-7.

The affine quotient is integral. For any specified shortcut word W of
length m, integrality of its affine expression is equivalent to the
input lying in W's parity class modulo2^m: reduce the numerator modulo2
to recover the first bit, and induct on the remaining word. Hence this
word is native on b. In particular h follows the native35-letter word

    11101101101101101101101101101110110

to2X-7. Its odd count is24.

From2X-7 the word (OEO)^(N/3) O is native. The repeated block fixes the
negative germ -7 and multiplies the positive difference by9/8; the
initial difference2^(N+1) supplies every required binary divisibility.
After N block letters the value is2*3^(2N/3)-7, and the final O gives

    3^(2N/3+1)-10 = 3^(A-1)-10.

Thus b reaches this donor at clock N+35, h at clock N+36, and the
canonical head Q_h-1 at clock N+36+r. The original enters3^A-10 at
clock N+36. At terminal-relative time t, the source and h clocks both
equal N+36+t; the canonical donor clock equals N+36+r+t.

This donor's initial relative state is (e,g)=(-1,-18), equivalently
x=3z+20. It is the terminal value c=10,d=-1 with a different native
entrance from the four specified head formulas. Completeness
for those four entrance formulas does not imply completeness among all
heads reaching their terminal values.

## One complete new paid guard

For j=68 modulo2^27, j>=0, the two terminal words are

    source: 1111001101001011100011001100100
    donor:  1011110110110101011010100010001.

They have length31, source odd count16, donor odd count17, and common
signed affine constant397220071 when started from3^A-10 and3^(A-1)-10.
Consequently both images equal

    (3^(A+16)+397220071)/2^31.

For j=68, A=8656681456838 and the exact congruence is

    3^A = 1025061337 modulo2^31
        = -397220071*3^(-16) modulo2^31.

The parity-word residue lemma proves both words are native. This and

    v2(3^(A0+DA*j)-3^(A0+DA*j'))=4+v2(j-j')

prove the whole binary guard. The source and h meet at their common
head clock N+67, while the canonical donor's clock is N+67+r. For the
representative j=68, r=0; the binary guard does not fix r for all j.
All prices use the same original R. Under H(R), this guard is paid.
The bank with the four specified entrance families, including its
canonically discounted c=5,d=-2 head, is unpaid through31 at j=68.


## Integrality and scope

Each original, both positive donor heads, both native words and every clock
belong to the same fixed ordinary integer j. A different finite binary lift
is a different original. Canonical normalization of h adds r steps; the
binary guard does not fix that ternary valuation throughout its cylinder.
H(R) pays a displayed literal meeting because its donor head has canonical
rank below unchanged R. It supplies no meeting for parameters outside the
guards, nor a general-original entrance.

These entrance words use 3x+1. The original n is 11 modulo16 and both
canonical Q-1 and h are 7 modulo8. Their first images are odd under3x+1
but even under3x-1 or5x+1. Thus the same entrances fail natively in both
controls; their positive cycles prohibit a generic global payment theorem.

The [[research/models_computation/recursive_source_guards/changing_centers/continuation/coupling/entrance_bank/_index|continuation analysis]]
records the still missing pointwise payment and the precise finite-bank scope.
