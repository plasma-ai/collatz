---
name: theory/models_computation/source_elimination/L5495_signed_forward_macros/_proof
desc: "Exact positive-power compression, original-source lifts of signed-offset failure, and a short changed-exponent merger on the fractional successor."
tags: []
sources: []
created: 2026-10-27T07:53:00Z
updated: 2026-10-27T07:53:00Z
---

# theory/models_computation/source_elimination/L5495_signed_forward_macros/_proof

***

Use the shortcut map, rank and original family of
[[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_index|L5493]].
In particular A=3431988929960215+12353467925678940*j and B>120.
Every exponent guard below occurs in infinitely many actual originals,
because the step in A has valuation two at two.

## Exact forward macros

Let z be positive odd and P=2^u3^v z+1 with u>=1,v>=0. An OE
block sends 2^e C+1 to2^(e-2)*3C+1 whenever e>=2. Its O and E
are native even when e=2, though the resulting endpoint is then even.
After d=floor(u/2) blocks,

    P0=2^(u mod2)*3^(v+d)*z+1.

For u even, P0 is even. Its next E, compared with z'=T(z), gives

    P'=3^(v+d-1)*z'+(1-3^(v+d-1))/2.

Here v+d-1>=0. For u odd, P0=2*3^(v+d)z+1 has two native
odd letters. Their endpoint instead gives

    P'=3^(v+d+1)*z'+(7-3^(v+d+1))/2.

Both formulas are protected checkpoints: P'>=z' for z'>=1. They
do not assert that the next pair is again in the positive-power form.

There is also a complete exit formula for the neighbor pair X=2z+1.
Put z+1=2^ell w, F=3^ell w-1=2^r U with U odd. If r=1,
source O^ell EO and companion O^(ell+1) EE meet. The additional
odd-endpoint guard in L5494 is needed only for its uniform early-rank
statement. If r>=2, the two clocks instead reach

    source U after ell+r letters,
    companion 3*2^(r-1)*U+1 after ell+2 letters.

This is the first macro with u=r-1,v=1. Folding it gives the complete
successor states

    r odd:  a=(r-1)/2, b=(1-3^a)/2;
    r even: a=(r+2)/2, b=(7-3^a)/2.

All clocks accumulate from the fixed original and its chosen companion.
The formulas give a protected checkpoint, not permanent domination.

## An unbounded next gap at a fixed incoming run length

In L5494's h=2 adapter, impose ell=1. Then

    F=(3^(A+2)-19)/64,
    r=v2(3^(A+2)-19)-6.

For every r>=1, the congruence

    3^(A+2)=19+2^(r+6) mod2^(r+7)

has one exponent class A+2=1 mod4 modulo2^(r+5). The right side
is3 mod16, so the same elementary power-of-three lifting used in
L5494 applies. It forces A=11 mod16 and ell=1, and its valuation
is exactly r+6. The actual original progression meets every such
class. Consequently r and the displayed next exponent a are unbounded
while ell stays one. No bound or strict decrease in the incoming
run length controls this successor alphabet.

Each fixed positive original still has finite r. This construction is
not an infinite orbit, and does not refute a potential that also uses
other actual source data.

## The negative-offset invariant is false

At the terminal switch, write S=3^A-7 and P=3^A-1, the latter
being T(m) for m=2*3^(A-1)-1. For A=19 mod128, the literal
source word EEOEEEEO and companion word EOEEOEOO give

    S'=(3^(A+2)+77)/256,
    P'=(3^(A+4)+437)/256,       9S'=P'+1.

Thus the scaled offset has changed from -6 to+1/9. Their clocks
from n and m are B+63 and9. Every source rank on this suffix is
either (3^(A-1)-1)/2 or (3^A+37)/64, so the rank bound of
L5494 proves nonpayment through this endpoint. Positivity, integrality
and the original guard all survive this counterexample; it is not a
small surrogate source. The positive offset itself is not a failure
of domination: P'=9S'-1>S'. Both signs must remain in the state.

The h=4 adapter in L5494 supplies a tested repair on this larger
A=19 mod64 branch. It changes the companion from exponent A to
A-2 and reaches the neighbor form. Its terminal and nonterminal
guards retain their separate outcomes.

## A different eligible exponent repairs a fractional subguard

For A=71 mod128, choose m_+=2*3^(A+1)-1. From S and m_+,
respectively, the words

    EEOEOEOO,       OEOEOEEEE

meet at the odd integer (3^(A+4)+5)/256. This is a residue
subguard of g=v2(A+1)=3 in the fractional successor of L5493.
Direct affine substitution proves the equality; reducing3^A modulo512
supplies every native parity and the final odd guard.

Here rho(m_+)=2^(A+2). Although larger than2^A, it is still smaller
than2^B<rho(p)<R because B>15 implies A+2<B. The rule may
therefore select m_+ directly when the old p terminates. It is not
claimed to decrease the immediately preceding candidate's rank.

The exact source ranks on the suffix are

    (3^(A-1)-1)/2,
    (3^(A+1)-1)/16,
    (3^(A+2)+29)/64.

All exceed R by the same B>120 coefficient bound in L5494.
The original source and m_+ clocks are B+63 and9. Thus the repair
is an early literal merger with full original-rank eligibility.

## A fixed checkpoint cannot always be reset to a positive-power pair

On A=187 mod256, the source word EEOEEOEEO and the original
exponent-A companion word OEOEEOOEOO reach

    Z=(3^(A+3)+199)/512,        P=9Z-1.

Here Z is odd. Their clocks from n,m are B+64 and10. The source
ranks are (3^(A-1)-1)/2, (3^A+5)/16 and
(3^(A+1)+79)/128, all exceeding R. This is the ell=1,r=2
nonterminal neighbor exit followed by the power-pair fold.

There is no affine identity on this exponent cylinder that sends any
new m_(A+d)=2*3^(A+d-1)-1 by a forward word to2^u Z+1,
for any integers d and u>=1. This statement concerns affine cylinder
identities; it does not exclude isolated integer equalities or later
source meetings.

Indeed coefficient comparison forces a candidate word's length to be
t=10-u and its odd count to be o=4-d. Thus 1<=u<=10. Let C_t
be its constant numerator from starting value -1: C_0=-1, and
at position i an E leaves C unchanged whereas an O sends C to
3C+2^i. The desired constant identity is

    C_t=398+2^t.

Every C_t is nonzero modulo three. Hence even t are impossible. For
t>=2 its largest possible value, over all words, is3^(t-1)-2^t:
to maximize the affine value, use E first, either letter next, and
then O, since the two maps are increasing and O(x)-E(x)=x+1/2.
This maximum excludes t<=6 (t=0,1 are immediate).

For t=7 the target is526. A final E would require C_6=526>179.
A final O requires C_6=154; at position5 an O gives residue2
modulo three, so that last letter must be E, requiring C_5=154>49.
For t=9 the target is910. A final E requires C_8=910, whose last
letter must again be E by its residue, giving C_7=910>601. A final
O instead requires C_8=218. Its last O would give C_7=30, impossible
modulo three; its last E gives C_7=218, which cannot end in O
and would require C_6=218>179. All cases are exhausted.

Thus the successful exponent adapters cannot be promoted to a reset
at every such checkpoint. Advancing the source to a different meeting
or continuing the full signed pair remains necessary here.

## A maximal finite return with the same companion

For any positive odd Z and P=9Z-1, let v=v2(5Z-1). The native
word pair OEE/EEO returns to P'=9Z'-1 with Z' odd precisely when v>=4;
equivalently Z=13 mod16. Direct substitution gives

    Z'=(3Z+1)/8,       5Z'-1=3*(5Z-1)/8.

It therefore strictly decreases the actual integer valuation by three
and the actual source value. The exact maximal number of these consecutive
returns with odd source endpoints is q=floor((v-1)/3). Both clocks advance3q and the same
eligible companion is retained. At the endpoint Y,

    v2(5Y-1) is one of1,2,3,       P=9Y-1.

The odd-endpoint qualification is essential: Z=5 gives a native OEE/EEO
step from(5,44) to(2,17), outside the odd-source state. That step
belongs to the valuation-three exit below.

This is a finite block for each positive integer, with no adic exception:
5Z-1 is a nonzero positive integer. Its exits have the complete table:

| Endpoint valuation | Source advance and value | Companion advance and value |
| --- | --- | --- |
| 1 | O to U=(3Y+1)/2, odd | E to3U-2, odd |
| 2 | OE to U=(3Y+1)/4, odd | E^(r+2) to(3U-1)/2^r, where r=v2(3U-1) |
| 3 | OE^g to U=(3Y+1)/2^(g+1), g=v2(3Y+1)-1>=3 | EE O^(g-1) to3^g U-1 |

The middle row can lose domination; the last row has an unbounded
exponent. Neither exit is discarded or asserted to return. The local
valuation decrease ranks only the consecutive OEE/EEO block, not
transitions through other states.

All positive v occur on actual A=187 mod256 original guards.
Indeed prescribe Z=(1+2^v)/5 modulo2^(v+1), and lift
3^(A+3)=512Z-199 modulo2^(v+10). The right side is9 mod16,
so the same power-of-three lifting in the coset A+3=2 mod4
applies. The resulting exponent retains A=187 mod256 and meets
the original progression. This shows the return block is genuinely
unbounded without claiming an infinite return for a fixed source.

All these reassignments conserve the original4/R^2 atom. The native
plus-three OO entry excludes both control maps, whose complete
nonabsorbing cycles retain positive mass. None of these finite or
parameterized macros supplies a global fixed-source exhaustion theorem.
