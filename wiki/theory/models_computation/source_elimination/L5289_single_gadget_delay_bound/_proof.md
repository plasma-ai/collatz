---
name: theory/models_computation/source_elimination/L5289_single_gadget_delay_bound/_proof
title: "Proof: A delay bound for unpaid single-gadget repairs"
desc: "A paying single complete gadget either already descends forward or needs more than 2^i/37 preceding even steps."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Proof: A delay bound for unpaid single-gadget repairs

Verification record: author-recorded. The proof below is for all stated
parameters; three native witnesses and exact identities are executable.

Use E(a)=(a+1)/2, O(a)=3a/2, U=3^i w and R=2^i w as in
[[theory/models_computation/source_elimination/L5288_adaptive_word_repair_composition/_index|L5288]].
Write P(x)=(3^p x+C)/2^j, j>=1. Set

    K=i+p, H=3^(K-2), c=(2^(a+2)-1)/3,
    D=2C+2^j c.

Assume the alternate input U'=(3^K w-D)/3^(p+1) is positive,
integral, odd and divisible by 3, and that its canonical rank Q is less
than R. This is the complete endpoint interpretation of one gadget.

## A small prefix offset already pays forward

In every paying case D>H. If v3(D)>=K, positivity of D proves this.
Otherwise write h=K-v3(D)>=1. If h=1, D>=3^(K-1)>H. If h>=2,
the exact rank inequality gives

    D>3^K[1-2(2/3)^h]w>=3^(K-2)w>=H.          (1)

The actual shift y at the end of O E^a and its denominator are

    y=1+(3^(K+1)w+3C-2^(j+1))/A,
    A=2^(j+a+1)=(3D-6C+2^j)/2.                (2)

If C<=H/4, then A>3H/4, whereas the numerator in (2) is at most
27Hw+3H/4. Consequently

    y<36w+2<=38w<64w<=R.                      (3)

Since r>=1, the next actual letter is O and y is even. The actual
positive odd head y-1 has canonical fiber rank kappa(y)<=y<R.
This is an ordinary forward merger, already at this cut. Extra ternary
cancellation in U' was included in the first case of (1).

## The elapsed E count

Suppose instead that no canonical fiber of an actual odd head through
this cut has rank below R. Every earlier actual shift a_h is then at
least R. To see this, if a_h is even, the current physical state a_h-1
is an odd head of rank at most a_h. If a_h is odd, its even physical
state halves repeatedly until an odd head is reached. This happens no
later than the displayed cut, whose physical state y-1 is odd, and the
resulting rank is at most a_h. Either case contradicts the supposition
when a_h<R. This argument uses positive integers and a finite actual
halving run, not an arbitrary adic prefix.

Let e be the number of E letters in P. Multiplying the relative
additive correction at exactly those letters gives

    1+C/(3^p U)=product_(E positions h in P)(1+1/a_h).       (4)

For O the relative correction is unchanged; for E it is multiplied
by (a_h+1)/a_h, proving (4) by induction. By the first part C>H/4,
so

    1/(36w)<C/(3^p U)<=(1+1/R)^e-1.                        (5)

If e<=2^i/37, then e/R<=1/(37w)<1. The binomial expansion and
binomial(e,k)<=e^k imply

    (1+1/R)^e<=1/(1-e/R),
    C/(3^p U)<=e/(R-e)<=1/(37w-1)<=1/(36w),

contradicting (5). Therefore e>2^i/37.

## Nonvacuity and limits

For i=6,7,8, take P=E, a=3^(i-1)-1 and r=1. The exact binary
guard chooses a positive ternary-unit w, and hence a native input,
with v3(D)=i-1 and a paying endpoint. The actual cut is already below
R, as the theorem predicts. The retained evidence recomputes these
integers, all native guards, the literal meeting, (2), and (4).

The conclusion is necessary only for this one complete endpoint
replacement. It excludes neither sufficiently long prefixes nor
multiple, overlapping or signed edits, changed meeting clocks, or
legal inverse suffixes. It asserts no upper bound on delay and no
coverage of the unpaid set.

The positive product (4), the sign of D, and the 3-versus-2 rank ratio
are used explicitly. For 3x-1 the additive correction has the opposite
sign. For 5x+1 the gadget identity is different. The four native control
cycles retained with L5288 remain; the theorem does not claim that
they have a paying gadget. The well-ordering and ordinary forward
payment interpretations apply to one positive integer, not to a word
family or a density.
