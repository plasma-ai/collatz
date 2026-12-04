---
name: theory/g0_cycles/shifted_gcd/L10117_universal_boundary_rank/_refutation
title: "Increasing original-source boundary returns"
desc: "Exact bridge, parametric coast and positive ordinary first-H counterexample."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:14:26Z
---

# Increasing original-source boundary returns

***

## Exact coordinates and the 102-row bridge

Work in the ordinary integer cell

    n=14U-5,  n'=(3n+5)/2^e,  e=1 mod 3,
    U'=3U/2^e+(5/14)(1-2/2^e).

The pair S(l,a) is (u,8^l*u-a), ordered by affine slope. Write
B1=S(8,6400640) and let H be the fourteen states in L10115. The two
102-letter words in `evidence/assets/bridge.json`, key `prefix_words`,
give an exact bridge from B1 to S(4,0), with the original high path becoming
the low path. Their exponent sums are 234 and 270. The normalized low map is

    z=(3^102*u+B0)/2^246,
    B0=41282344218794536609538373912131295134720319335802431476871610433930891530.

The other endpoint is 4096z. This finite identity is independently checked
by `evidence/main.py` using physical affine composition. Every intermediate
signature is retained, and none lies in H or a held ordinary consumer. The
bridge consists of exact 41,1,8,48,4-row pieces, through

    B1 -> S(4,14760) -> S(10,383499900) -> S(8,23412060)
       -> S(0,-295) -> S(4,0).

All prefix constraints concern the same root u. They are not independent
choices of compatible-looking edges.

## A return family for every nonnegative common-coast length

After the bridge, take t simultaneous exponent-one rows at S(4,0). Choose
z=2^t*v, where v is odd and

    3^t*v = 873 mod 2^17.

The low endpoint after this coast is w=3^t*v. Append low exponents
(4,1,1,7,4) and high exponents (1,1,1,1,1). The held source supplier
then returns to B1. The first H entry is its penultimate row,
S(7,771840); there is no earlier H entry. Thus the full return has 107+t
rows, and its first H entry occurs at row 106+t.

For each t the condition on z determines one root residue modulo
2^(263+t), since 3^102 is odd. It really gives exact allowed physical rows:
the final low and high U are integers, so their physical numerators are odd
integers; reversing a prescribed row divides only by 3, whereas forward
prefix expressions have only powers of 2 in their denominators. Hence
every intermediate numerator is an integer. Reversing the parity equation
shows it is odd, so every prescribed valuation is exact. Reducing the
reverse equation modulo seven gives n=-5 mod 7, and oddness gives
n=-5 mod 14. Positivity holds because each U map has positive slope and
nonnegative intercept, from a positive starting pair. This verifies one
ordinary input at every row, not just a 2-adic itinerary.

The extra congruence u=731 mod 1215 is compatible by the Chinese remainder
theorem. It gives u=2 mod 243 and u=1 mod 5. Consequently the original
source input

    w_source=873+131072*(u-2)/243

is positive odd, satisfies the held S(4,0) source cylinder, and reaches this
same B1 input in five rows. Every physical numerator on the resulting
finite paths is coprime to five and exceeds five. Thus n/5 is in reduced
common odd form with value greater than one throughout the witness.

Put

    N=11839660693375499763094865902530833059878748532867040171455559530,
    h=N/3^82,
    k=50005/2^17,
    A_t=3^(107+t)/2^(263+t).

The scalar return is exactly

    R_t(u)=A_t*(u+h)+k
          =(P_t*u+C_t)/Q_t,
    P_t=3^(107+t), Q_t=2^(263+t),
    C_t=50005*2^(246+t)+N*3^(25+t).

The bridge identity B0/3^102=h and direct composition check this formula.
Since A_160>1 and A_(t+1)=(3/2)A_t, every t>=160 gives R_t(u)>u for every
positive permitted ordinary input. At the preceding H entry the low value
is (16R_t(u)-5)/3. Its rank 128 times this value exceeds 256u whenever
A_t>3/8; in particular this holds for every t>=158. Its intercept is
positive because 16k-5>0.

## Concrete counterexample to the universal return inequality

The retained t=160 input is

    u=11360572149023167878610803997372173136157642075881006627476499170200137503385885175058483842301600550764683760900429498567655386086.

After 267 permitted equal-clock rows, its normalized B1 output is

    u'=12914781069826802907028175157267463966536254093817650739929943541434907641230193112499734319235872090736050903356816511831052393899.

The first H visit is row 266, at S(7,771840). The first-H rank difference
is strictly positive, as is 256(u'-u). `evidence/main.py` checks each
ordinary physical row, exact exponent, positivity, common denominator,
source supply and all intermediate signatures. It also checks for any
accidental alternate representation of the particular pair by a state in
H. The only H visits are the last two rows. There is no held consumer hit.

This refutes the unconditional finite-positive-ordinary first-H rank
supplier under examination, even restricted to B1 inputs supplied by the original
S(4,0) source. It also refutes unconditional whole-B1-return descent of
any potential depending only monotonically on u at B1, including u/p(B1).
It does not refute the centered theorem, whose strictly positive signed
level hypothesis fails on this bridge. It does not refute a statement
restricted to actual closing cycles, since this path does not close.

The t=160 return can be repeated any finite number m of times: each
normalized return swaps the two original paths, and its odd multiplier
numerator makes the m-fold endpoint-integrality condition one cylinder
modulo 2^(423m). It again meets the source and denominator congruences by
CRT. Positive inputs increase at every return. Direct physical replay of
two and three repetitions is retained in `evidence/assets/repetitions.json`.
An infinite ordinary trajectory does not follow from these nested finite
cylinders. The real fixed point of R_160 is negative.
