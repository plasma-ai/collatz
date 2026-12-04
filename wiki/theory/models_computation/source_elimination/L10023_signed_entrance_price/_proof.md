---
name: theory/models_computation/source_elimination/L10023_signed_entrance_price/_proof
desc: "A full-head entrance-price bound outside four integer germs, and an early moving-cut classification."
tags: []
sources: []
created: "2026-10-29T05:20:00Z"
updated: 2026-10-29T05:40:41Z
---

# theory/models_computation/source_elimination/L10023_signed_entrance_price/_proof

***

Use the map and canonical heads of the statement. Write O for a native
odd letter and E for a native even letter; inverse words below are read
from the meeting value back toward the canonical head. No termination
hypothesis is made.

## Positive signed offsets outside the small cycles

Let U(x)=(3x-1)/2 for odd positive x and x/2 otherwise. The set

    S={1,2,3,4,5,7,10}

is forward invariant and contains every positive odd integer below 9.
If c>0 is outside S, every odd U-ancestor of c is at least 9. Thus a
native U word of length l and b odd letters from c_l>0 to c satisfies

    2^l*c >= mu^b*c_l,       mu=26/9.

Indeed at an odd ancestor a>=9 one has 3a-1>=mu*a; an even letter
contributes its exact factor 1/2.

Follow any actual inverse word from y=3^B-c. Through its B-th O,

    x_l=2^l*3^(B-b)-c_l.

An inverse E sends c_l to 2c_l, and an inverse O sends it to
(2c_l+1)/3. Before each of those O letters the homogeneous term is
divisible by 3. The actual inverse divisibility therefore makes c_l an
integer. The shadow step has the required parity and remains positive.
It is a U-ancestor, not an arbitrarily chosen rational.

For b<=B, since 3>mu,

    x_l+1 >= (mu^B/c-1)*c_l+1 >= mu^B/c.

For the last inequality use c_l>=1 when mu^B/c>=1, and actual positivity
when mu^B/c<1. This bounds every endpoint before reserve exhaustion.
After the B-th O, at most e O letters remain. On the actual positive
shifted value W=x+1, inverse O sends W to 2W/3 and inverse E sends W to
2W-1>=W. Consequently the entire word has

    Q >= (2/3)^e*mu^B/c.

This argument includes partial terminal O runs and all letters that
normalize a noncanonical entrance to its canonical head.

## Other signs and the small branches

For c<0 put z=-c. Through reserve the positive integer shadow z_l is a
native 3x+1 inverse ancestor of z, so 2^l*z>=3^b*z_l. It follows that

    x_l=2^l*3^(B-b)+z_l >= 3^B/z+1.

The same full-W argument after reserve proves the stronger bound with
3^B replacing mu^B. Positivity and actual divisibility prevent a zero or
negative shadow ancestor.

For c=0, y is an odd multiple of 3. Its inverse tree consists only of
successive doublings; the only canonical head is y, of price 3^B+1.
For c=3, y is an even multiple of 3 and has no canonical odd ancestor.

For c=4 the inverse O branch gives 2*3^(B-1)-3, an odd multiple of 3.
Its sole canonical price is 2*3^(B-1)-2. The inverse E branch gives
2*3^B-8. The preceding shadow estimate applies to shadow 8 and
homogeneous coefficient 2, with lower bound mu^B/4 through reserve.
There are at most e post-reserve O letters. The dead-branch price
dominates mu^B/4 for B>=3.

For c=2 a nonempty inverse word must first take E, giving 2*3^B-4.
Then O leads to the dead branch 4*3^(B-1)-3, of canonical price
4*3^(B-1)-2; E leads to 4*3^B-8 and bound mu^B/2. The zero-length
endpoint has price 3^B-1. These two explicit prices dominate mu^B/2
for B>=3. The comparisons hold at B=3 and the powers of 3 grow faster
than mu^B. This completes the signed bound.

## Retaining the head at a moving cut

For a native word w of length t and odd count o, let C_w be its affine
numerator. Then

    2^t*x_t=3^(A+o)+kappa_t,      kappa_t=C_w-10*3^o.

Suppose first s>=t. Let v be the final t letters of the donor word,
with odd count b and numerator C_v. Set Y'=T^(s-t)(Q-1). Equality of
the meeting values gives, because A+o>=b,

    Y'=3^(A+d)-c,       d=o-b,
    c=(C_v-kappa_t)/3^b in Z.

An affine t-letter word with b O letters has
0<=C_v<2^t*(3/2)^b. For example this follows by putting the E letters
before all the O letters to maximize C_v. Hence

    |c| < 2^(t-b)+2^(t-o)*3^d+10*3^d,
    max(1,|c|) <= 12*2^t*3^max(d,0).

The original head reaches Y' in at most A+d+e O letters. If c is not
one of the four exceptions, the signed price bound with B=A+d gives

    Q >= (2/3)^e*mu^(A+d)/(12*2^t*3^max(d,0))
      >= (2/3)^e*mu^(A-t)/(12*2^t).

The second inequality uses -t<=d<=t and mu^2>3. It does not replace
Q by the potentially much larger rank of Y'. All its entrance letters
are still counted.

The integer inequality 26^128>9^128*2^195 gives
log2(mu)>195/128. With log2(mu)<2, log2(3/2)<1,
t,e<=A/256 and N=3A/2-3, the last lower bound divided by 2^N has
binary logarithm greater than

    A/128+3-log2(12)>0.

This contradicts Q<R<2^N.

If s<t, every positive step is at most multiplication by 2, so the
donor value is less than 2^(N+t). Meanwhile
x_t>3^(A-1)/2^t. A meeting would imply
3^(A-1)<2^(N+2t). This is impossible from 3^12>2^19,
A>=1024 and t<=A/256. Thus s>=t, completing the classification.

## Scope, controls and finite checks

The four exceptions are necessary. Native critical inverse words at
(c,B)=(1,200),(5,200),(7,201),(10,200), followed by complete canonical
normalization, violate the bound if it is extended to those offsets.
For c=1 the price is 2^200. The other three are the negative-five
shadow cycle. These are positive integral heads, not rational survivors.

The retained test replays 6,831 actual canonical paths with B=3..30
and c=-40..100, including 1,419 with positive excess, and checks all
four exclusions. The universal statements follow from the proof above.

The U comparison uses only ancestor minima and leaves its positive
cycles intact; it asserts no global payment theorem for 3x-1. The
5x+1 map has different inverse multipliers and affine constants. No
step here transfers a global payment conclusion to either control.
The classification supplies a necessary price condition, not a cut,
an affordable donor, or a merger. Later cuts and larger excess remain
outside its stated regime.
