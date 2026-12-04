---
name: theory/models_computation/L12888_ordinary_context_smoothing/_proof
title: "Proof of L12888"
desc: "Exact scalar guards, context recurrences, ordinary recovery and every intermediate height."
tags: []
sources: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# Proof of L12888

***

## Scalar two-level supplier

Let m>=2 and let positive odd integers x_i form one native cyclic source
with a_i in{1,m+1} and

    2^a_i x_(i+1)=3x_i+1.

Assume its odd presentation has n steps and total E<2n. Write
D=2^E-3^n and X=max x_i. The source is mixed: an all-one word cannot
have a positive fixed point, and an all-(m+1) word has fixed point
1/(2^(m+1)-3), which is not an integer for m>=2.

Choose an integer k with1<=k<m, and put

    T=2^m-1,
    rho=(2^k-1)/(2T),
    J=(2^m-1)/(2^gcd(m,k)-1),
    d_i=0 when a_i=1 and d_i=k when a_i=m+1,
    b_i=a_i-d_i+d_(i+1),
    y_i=((1+rho)x_i+rho)/2^d_i.

Then y is a positive rational cycle with exact positive word b and the
same n,E. It is ordinary if and only if J divides x_i+1 at one source
cut, equivalently at every cut. Whenever it is ordinary it is
nonterminal and every unhalved production3y_i+1 is strictly below
3X+1.

### Recurrence and counts

Define U_i=-(1+rho)x_i-rho. Direct calculation gives

    2^a_i U_(i+1)=3U_i-[(1+rho)+(2^a_i-3)rho].

The bracket is1 at a_i=1 and2^k at a_i=m+1. Hence it is2^d_i and
the formula for y gives2^b_i y_(i+1)=3y_i+1. The b values are among
1,m+1,1+k,m+1-k, all positive. Their sum is E, and their number is n.
The target is positive because rho>0.

### Strict complete height

At a low letter,

    x_(i+1)-y_i=(1/2-rho)(x_i+1)>0.

At a high letter, y_i<x_i is equivalent to

    x_i>1/(2^(m+1)-3),

which follows from x_i>=1. Therefore every target label is less than
X, either by comparison with its own source label or with the next one.
This charges every target production, not just block endpoints.

The same strict rational height statement holds on any mixed positive
rational source. Both source maps increase below the high-letter fixed
point1/(2^(m+1)-3), and both preserve the region above it. A mixed
positive periodic orbit therefore lies strictly above that fixed point.
Rational height alone is not ordinary recovery.

### Exact ordinary recovery

The elementary identity

    gcd(2^m-1,2^k-1)=2^gcd(m,k)-1

shows that rho has reduced denominator2J and odd reduced numerator
coprime to J. Because x_i is odd,

    U_i=-x_i-rho(x_i+1) is an integer iff J divides x_i+1.

An integral U at one cut makes all U integral. Forward transport gives
denominators dividing powers of two; backward transport around the same
closed cycle gives denominators dividing powers of three. Their
intersection is the integers.

Then each y_i=-U_i/2^d_i has only a possible dyadic denominator. The
positive cyclic word b of type(n,E) also gives denominator dividing the
odd D, by its affine fixed-point formula. Thus every y_i is integral.
The equations2^b_i y_(i+1)=3y_i+1 force every y_i odd; since the next
label is odd, b_i is the exact native valuation. Conversely an ordinary
target makes U_i=-2^d_i y_i integral and forces J|x_i+1.

A terminal ordinary target would have every label1 and every exponent2,
including in a repeated presentation, contradicting E<2n. Thus the
ordinary target is nonterminal.

## Source-forced recovery and resonance

Since J divides2^m-1, both source exponent values satisfy2^a_i=2 mod J.
Writing v_i=x_i+1, the actual source equations give

    2v_(i+1)=3v_i mod J.

Cyclic closure implies

    (2^n-3^n)(x_i+1)=0 mod J.

Also E=n+m times the number of high letters, so

    gcd(J,D)=gcd(J,2^n-3^n).

Consequently gcd(J,2^n-3^n)=1 forces J|x_i+1. The whole factor of J
supported on3 is always forced. The nonresonance condition is sufficient,
not necessary; the exact test remains the actual source quotient.

The following are complete ordinary suppliers on the indicated domains:

- For{1,3}, take m=2,k=1,J=3,rho=1/6. The target is
  y_i=(7x_i+1)/(6*2^d_i), with d_i=0 or1.
- For{1,7}, take m=6,k=3,J=9,rho=1/18. The target is
  y_i=(19x_i+1)/(18*2^d_i), with d_i=0 or3.
- For{1,5}, take m=4,k=2,J=5. Odd n forces recovery because
  3/2 has order2 modulo5. At even n the actual x_i=-1 mod5 guard
  remains an additional condition.
- For{1,4}, m=3 and either intermediate k give J=7. Recovery is
  forced when6 does not divide n, since3/2 has order6 modulo7.

The first two targets have b_i=(a_i+a_(i+1))/2. Each supplier rules out
its source language for a globally least-complete-maximum nonterminal
cycle. It does not by itself exclude all cycles in that language: a
smaller target can leave the language. The binary alphabet{1,2} is
outside the construction because m=1 admits no intermediate k.

## Complete selector within the scalar family

For fixed m, it suffices to test the primes p dividing m, with

    k=m/p, J_p=(2^m-1)/(2^(m/p)-1).

If g=gcd(m,k)<m, some prime p dividing m has g|m/p. Thus
2^g-1 divides2^(m/p)-1, and J_p divides J_(m,k). Success of any
intermediate shift therefore forces success of one of these prime tests.
Conversely k=m/p realizes J_p. This is an exact finite selector among
all m-1 shifts; it does not prove that an arbitrary ordinary source
passes one of its tests.

## Scalar three-exponent obstruction

An affine function f(t)=At+B mapping three distinct positive powers of
two to positive powers of two is constant or has B=0.

For A>0 write the input exponents a1<a2<a3 and output exponents
b1<b2<b3. Equality of the slopes between successive pairs and their
two-adic valuations gives b1-a1=b2-a2. Therefore b2-b1=a2-a1 and
the first-pair slope is2^(b1-a1), forcing B=0. For A<0 the output
exponents decrease. Equal slope valuations would give
b2-a1=b3-a2, impossible since b2>b3 and a2>a1. A=0 is constant.

For a common scalar kernel U_i=-Kx_i-rho, the necessary digit magnitude
is

    t_a=rho*2^a+(K-3rho).

If three exponent values occur and all t_a are positive powers of two,
the lemma leaves only rho=0 or K=3rho. The first gives y_i=x_i.
The second has rho a positive power of two and gives
y_i=(3x_i+1)/2^a_i=x_(i+1). Both preserve the complete maximum.
Thus a nontrivial scalar supplier cannot add a third exponent value.
Phase-dependent affine offsets and actual-source kernels are outside
this obstruction and remain possible repairs.

## Controls and remaining gap

The coefficient-three recovery uses gcd(D,6)=1. It cannot be transported
as a universal coefficient-five recovery statement. On the ordinary
5x+1 cycle17,43,27 with exponents1,3,3, the analogous scalar smoothing
gives77/3,97/3,61/3 and whole maximum488/3<216. This target is not
ordinary: its source conductor3 shares the new denominator3.

The two positive signed3x-1 control cycles use exponents outside the
two unconditional supplied languages. Terminal repetitions have E=2n
and are outside the nonterminal supplier hypotheses. A successful
descent between distinct existing coefficient-five cycles remains
permitted; no statement here supplies descent from every control cycle.

The unsolved links are the exact quotient condition for remaining
resonant two-level sources, phase-dependent coupling across three or
more exponent values, and a strict ordinary supplier on the remaining
P/Q binary language. None is discharged by the scalar formula or by
rational height improvement. The universal supplier remains equivalent
to L526 under the least-maximum argument.

## Context recovery and height interface

Let positive odd integers x_i form one native cyclic source,

    2^a_i x_(i+1)=3x_i+1,
    n=number of letters, E=sum a_i, D=2^E-3^n>0, E<2n.

Write X=max x_i, so the complete source maximum is 3X+1. Suppose a
context rule gives K,rho_i in Z[1/6] and nonnegative integers d_i such
that

    K+2^a_i rho_(i+1)-3rho_i=2^d_i,
    b_i=a_i-d_i+d_(i+1)>=1.

Then U_i=-Kx_i-rho_i satisfies

    2^a_i U_(i+1)=3U_i-2^d_i.

Each U_i belongs to Z[1/6], while the periodic affine equation gives a
denominator dividing D, which is coprime to 6. Hence U_i is an integer.
The labels y_i=-U_i/2^d_i satisfy

    2^b_i y_(i+1)=3y_i+1.

Their denominators divide both a power of two and the odd number D, so
they are integers. The displayed recurrence with b_i>=1 makes every
y_i odd and every b_i its exact native valuation. In the constructions
below, K and all rho_i are positive, so every y_i is positive.

The target has the same n and E. It cannot be terminal, even as a
repeated presentation, because a terminal presentation has E=2n. A bound
y_i<X at every phase therefore supplies the required smaller ordinary
nonterminal cycle and bounds every unhalved production, 3y_i+1<3X+1.
This is where ordinary integrality enters; rational profiles alone do
not supply the least-maximum argument.

## Isolated fives, including the resonant quotient classes

Suppose a_i belongs to {1,5} and no two fives are consecutive, cyclically.
Set K=5/4 and

    rho_i=7/4 if a_i=5, and rho_i=1/4 otherwise;
    d_i=2 if a_i=5 or a_(i+1)=5, and d_i=0 otherwise.

At an ordinary low letter, a low letter immediately before a five, and
a five, the kernel identity is respectively

    5/4+2(1/4)-3(1/4)=1,
    5/4+2(7/4)-3(1/4)=4,
    5/4+32(1/4)-3(7/4)=4.

The native target exponents are positive. A low letter has target
exponent 1 or 3; a five has target exponent 3 or 5. The formulas for
the target are

    regular low:       y_i=(5x_i+1)/4,
    low before five:   y_i=(5x_i+1)/16,
    five:              y_i=(5x_i+7)/16.

At a regular low letter, x_(i+1)-y_i=(x_i+1)/4>0. At the other two
types, y_i<x_i follows respectively from x_i>1/11 and x_i>7/11.
Both hold for every positive ordinary source. This proves strict
complete-height descent at every phase. The common recovery argument
uses only dyadic coefficients here.

Unlike the common scalar {1,5} formula, this supplier requires no
condition on x_i+1 modulo 5 and no parity condition on n. It therefore
includes the resonant quotient classes within
this source language. It excludes this language for a globally least
complete-maximum source, not all nonminimal cycles in the language.

## Runs of one or two fives

Suppose the source is cyclically concatenated from blocks

    1^s 5^r, with s>=4 and r in {1,2}.

Take K=167/96. Every low letter except the last four before a run of
fives has d=0 and rho=71/96=K-1. Assign the last four low letters and
the following high run using this table, in source order:

| Source core | d values | Numerators of rho, denominator 96 |
| --- | --- | --- |
| 11115 | 1,1,1,2,3 | 71,119,191,299,557 |
| 111155 | 1,1,1,5,7,3 | 71,119,191,299,1901,557 |

After either core the offset returns to 71/96. A regular low letter
preserves that offset. Thus these assignments give a recurring cyclic
kernel for every concatenation in the stated grammar; they are not
merely transient paths. Direct substitution in each row gives

    K+2^a rho_next-3rho=2^d.

The target exponent inequalities hold at every core edge. On the first
core the internal exponents are 1,1,2,2; its last exponent is at least
2. On the second core they are 1,1,5,3,1; its last exponent is at least
2. Regular low edges give exponent 1 or 2. If there are exactly four
lows between high runs, the next core starts with digit 1; this only
increases the preceding high letter's target exponent relative to a
digit-zero exit. Counts still telescope to the same n,E.

### Every intermediate height

Let H be the first high source label of a core. For a low position j
steps before it,

    x=(2/3)^j(H+1)-1.

The second high label, when present, is (3H+1)/32. Substitution in
y=(Kx+rho)/2^d gives the following exact gaps, in source order:

| Core | H-y at each core phase |
| --- | --- |
| 11115 | (805H+319)/972, (481H-5)/648, (265H-221)/432, (409H-365)/576, (601H-557)/768 |
| 111155 | (805H+319)/972, (481H-5)/648, (265H-221)/432, (4441H-365)/4608, (12121H-1901)/12288, (8025H-5997)/8192 |

Every numerator is positive for H>=1. Every core target is therefore
strictly below H<=X. At a regular low position, at least the next two
source exponents are 1, and

    y=K(x+1)-1 < (9/4)(x+1)-1=x_(i+2),

because K=167/96<9/4. This covers all phases, not just the high labels
or block boundaries. The common recovery argument applies because
96=2^5*3, and supplies ordinary positive closure with exact native
exponents and full-height decrease.

## Exact limit of the displayed recurring state

The K=167/96 rule does not extend to a run of three fives by inserting
arbitrarily many low letters while retaining its pure-low state
rho=K-1 and digit zero. This has an exact decoder obstruction.

For a finite source word a of length n and total E, let

    c(a)=sum_(i=0)^(n-1) 3^(n-1-i) 2^(a_0+...+a_(i-1)),
    D_a=2^E-3^n.

A same-type affine target returning to the same pure-low state must
have numerator C=K c(a)+(K-1)D_a. Such a numerator determines at most
one positive exponent word: subtract 3^(n-1), take the exact positive
two-adic valuation as its first exponent, divide by that power of two,
and repeat. The final numerator must be 1; the last exponent is fixed
by E and must be positive.

For a=1^s555 and K=167/96 this necessary target numerator is

    C=3^(s+3)+418427*2^(s-4).

At s=5, C=843415. The successive proposed exponents are
2,1,1,5,2,3,1, and the final numerator is 23, not 1. Each additional
leading low letter, s>=6, peels off as exponent 1 and leaves the same
failure. Thus every padding s>=5 fails in this fixed recurring state.
This does not refute a different slope, another state, or a
source-dependent global kernel.

The simplest isolated-five slope K=5/4 similarly fails a double-five
cluster: its positive numerator peeling ends at 17. The K=167/96
construction is a genuine repair of that first failure, but the
triple-five failure remains unsupplied.

## Controls and the remaining source selector

For the matched coefficient-five source 33,83,13 with exponents 1,5,1,
the analogous two-position construction with digit 2 at the pre-high
and high phases has K=41/20 and offsets 7/20,37/20,7/20. It gives the
existing ordinary cycle 17,43,27, with word 1,3,3 and complete maximum
216<416. With digit 1 the analogous coefficients instead give
67/3,169/3,53/3, word 1,4,2 and complete maximum 848/3<416. That
target is not ordinary. Its denominator 3 divides the source
conductor; the smooth recovery premise is absent. Thus neither
rational success nor one genuine descent is mistaken for a universal
coefficient-five cycle exclusion.

For the signed coefficient-three fixed point x=1, the isolated-five
rule's all-low formula reads (5x-1)/4=1, a tie. The plus sign is used
in the strict low-letter comparison. Terminal positive repetitions
have exponent 2 and E=2n, outside the source hypotheses.

The open links are a source-forced selection across longer high runs,
short gaps and mixtures of exponent heights; the binary P/Q language;
and the unrestricted alphabet complement. No argument forces an
ordinary source into either supplied grammar. The universal supplier
remains equivalent to L526 under least maximum and vacuity.

## Finite boundary for a common pure-low reset

Consider a correction whose relative digit is zero outside a finite
tail immediately before and including a single high exponent m+1.
The outside offset is K-1. Let d_j be the digit j low steps before the
high letter. Native positivity and immediate reset force

    m>=d_0>=...>=d_(L-1)>=1.

Summing the forcing through this tail gives

    K=1+sum_(j=0)^(L-1) (3/2)^j(2^d_j-1)/(2(2^m-1)).

Every tail offset is at least K-1: at a low letter its excess over
K-1 evolves as delta_next=(3delta+2^d-1)/2. If H is the high source
label, the source j positions before it is (2/3)^j(H+1)-1. Therefore
strict comparison of every target to H requires

    K<min((3/2)^L,min_j 2^d_j(3/2)^j).

Equality already fails: at the unmodified predecessor it gives H
exactly, while at a modified phase the offset lower bound places the
target above H. A larger slope also fails for positive H. In particular,

    (3/2)^(L-1)<2(2^m-1)^2.

For m=2 this bounds L by 8, so only 44 monotone tails need checking.
Exactly nine pass the strict slope inequalities. None decodes an
isolated five with the same K and pure-low state:

| K | Failure of positive numerator peeling at an isolated five |
| --- | --- |
| 7/6 | Final numerator 3 |
| 17/12 | Final numerator 3 |
| 7/4 | Final numerator 11 |
| 43/24 | Numerator 3 with two letters still required |
| 17/8 | Final numerator 7 |
| 21/8 | Final numerator 23 |
| 43/16 | Numerator 1 with two letters still required |
| 51/16 | Final numerator 13 |
| 63/16 | Final numerator 41 |

For source 1^s5 the numerator to peel is
3^(s+1)+2^s(30K-32). Taking s=v_2(denominator K)+3 suffices to expose
each listed failure; every further leading low peels as 1. For m=4
the same length bound leaves 4844 initial tails and 887 strict tails.
The evidence reconstructs these finite domains and every table entry.
The conclusion concerns this nonnegative pre-high-tail reset class;
different states, negative relative digits and overlapping corrections
are outside it. It supplies no unrestricted ordinary-source exclusion.
