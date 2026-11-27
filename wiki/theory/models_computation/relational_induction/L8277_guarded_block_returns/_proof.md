---
name: theory/models_computation/relational_induction/L8277_guarded_block_returns/_proof
desc: "Native block formulas, periodic suffix selection and exact contracting returns at their full guards."
created: 2026-10-29T13:27:12Z
updated: 2026-10-29T13:27:12Z
---

# theory/models_computation/relational_induction/L8277_guarded_block_returns/_proof

Write E(x)=x/2 and O(x)=(3x+1)/2, with their actual parity guards.
A word W has affine data (A,C,2^L), with A=3^#O(W).
An integer start whose formal affine endpoint is an integer is native
on W: at a first wrong parity the denominator acquires a factor 2,
and every following letter preserves an odd numerator over a positive
power of 2. Thus a wrong parity cannot disappear at the endpoint.

For u+1=2^(3q)z, z positive odd, direct iteration gives the native
prefixes

    9u+2 --(OEO)^q--> X=3^(2q+2)z-7,
    u ------O^(3q)--> Y=3^(3q)z-1.

One can prove the first formula by induction while the remaining
binary exponent is at least three. Each block has native letters OEO
and replaces the factor 2^3 by 3^2. The second is the complete odd
run of u. The word D=EEEEOOEO has data (27,368,256). Its native
residue is 176 modulo 256. Hence the stated congruence is exactly its
guard at X, and its endpoint is

    Z=(27X+368)/256=(3^(2q+5)z+179)/256.

The head residue after its odd run is
183*3^(q-2)-1 modulo 256. Taking its unique native eight-letter word
H_q gives

    Y_q=(3^(3q+h_q)z+C_q-3^h_q)/256.

Eliminating z gives the formula in the statement. For q=1,2,3,4,
the pairs (H_q,h_q,C_q) are respectively

    (EEOOOOEE,4,260), (EOOEOOOE,5,574),
    (EEOEOOOE,4,412), (EOOOEEOO,5,662).

Thus e_q=q+h_q-5 is nonnegative in these four cases, and this is
automatic for q>=5. The offset is an integer: both Y_q and Z are
integers on a nonempty guard, and 3^e_q is an integer. Since
3^64=1 modulo 256, the residue, word, odd count and carry have
period 64. The coefficient and offset themselves need not have period
64. This is a parameterized interface, not a finite set of pairs.

For q=1 the endpoint is Z, giving a merger with the existing head.
For q=2 and q=3 it is 9Z-5; for q=4,5 it is 81Z-55.
Every Y_q exceeds 2: for q>=2 its formula is at least
(3^(3q)-1)/256>2, and for q=1 the factor 3^4 makes the same
bound exceed 2. Therefore these head prefixes occur before its first
visit to 1 whenever that head has a finite certificate.

## Returning to the mixed relation with a strict decrease

Put

    F_R=OOEOOOOOEOEOOEO,
    G_R=EOOOEEOEEEOOEEO.

Exact multiplication of their affine maps gives

    T_(F_R)(Z)=9*T_(G_R)(9Z-5)+2.

Both words are native on Z=27 modulo 32768. At Z=27 their
endpoints are 155 and 17; the binary period preserves their guards.
Alternatively, either complete guard together with the integer
endpoint identity forces the other's native letters.

For q=2 use the complete words

    F_2=OEOOEOEEEEOOEO F_R,
    G_2=OOOOOOEOOEOOOE G_R.

They have length 29 and 18 odd letters. The native head guard and
endpoint are

    u=110412735 modulo 536870912,
    v=T_(G_2)(u)=(387420489u+1032585097)/536870912.

Their coefficients and constants give T_(F_2)(9u+2)=9v+2.
The complete head guard implies that the source endpoint is integral,
so the source is native as well. The slope is less than one and
1032585097/(536870912-387420489)<7. The least positive guarded
u is 110412735, so 0<v<u on the entire guard.

For q=3 use

    F_3=(OEO)^3 EEEEOOEO F_R,
    G_3=O^9 EEOEOOOE G_R.

Both words have length 32 and 20 odd letters. Their guard and head
endpoint are

    u=2007019007 modulo 4294967296,
    v=(3486784401u+8648101265)/4294967296.

Again their affine maps satisfy T_(F_3)(9u+2)=9v+2. The slope
is less than one and the price threshold is less than 11, below the
least positive guarded u. Thus 0<v<u throughout this guard also.

The complete finite word arithmetic is reproduced in the
[[research/models_computation/relational_induction/original_price_clauses/progression_returns/evidence/_index|shared evidence]].
These are returns to the same relation, not paid original calls on v.
If u is a state on a previously paid original's trajectory, so is v;
v need not lie below the original price. The remaining head certificate
loses 29 or 32 letters on these guards. This proves local decrease,
not complete coverage of terminal leaves.
