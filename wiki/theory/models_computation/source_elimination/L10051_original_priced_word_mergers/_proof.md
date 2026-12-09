---
name: theory/models_computation/source_elimination/L10051_original_priced_word_mergers/_proof
desc: Complete fixed-original inputs, native endpoint reduction, exact word identities and sharp binary guards.
tags: []
sources: []
created: 2026-10-28T17:30:31Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10051_original_priced_word_mergers/_proof

Use the shortcut map and canonical rank of
[[theory/models_computation/source_elimination/L10050_native_meeting_cells/_index|L10050's original-priced consumer]].
The two integers, written as uninterrupted decimal strings, are

```text
j_r = 79263382284438508735224004088978672501558425580518032074380658378817084824458051594619645690753691454818572449389504832513240192017822780677955768243261165454130064646048349172147777201982732309602377648324070372374769330601034712
j_e = 30747191900041354511818395074525467649780737545621262976285282190502992553008773896779695414858489018865830865104158794820378315639234830945321790898224254853990846645396789623701987025995280908812908923520430723909367866419282904
```

They are also retained as the `j` fields in `calibrations.json`, named
`r75` and `EOE`. Those names identify inputs, not a choice of a lift.
Throughout, N,A,n and R are calculated from that same j.

## Native original heads

Put N0=181549864782, DN=188286357654=2*3^23 and DA=2*DN/3=4*3^22.
The congruence 2^(N0+6)+17=0 modulo 3^23 proves integrality of K for
every j>=0. The period of powers of 2 modulo 3^24 divides DN, so K
has the same residue modulo 3 throughout the progression. Computing at
N0 gives K!=1 modulo 3. Since n is odd and n+1=2^30*K-4, this proves
3 does not divide n+1 and rho(n)=n+1=R. These small-modulus calculations
are repeated in the evidence.

The first 30 letters are (OOE)^10, the native cycle of the offset -5.
Until that clock the unused power of 2 in the leading term fixes parity
to that of the offset. Therefore

\[
T^{30}(n)=3^{20}K-5=\frac{2^{N+6}-118}{27}.
\]

Write M=N+6. The rational offset -118/27 follows EOOO to -5. The
remaining M-4=N+2 letters consist of full OOE cycles followed by OO,
because N is divisible by 3. The offset ends at -10 and this M-letter
word has A+3 odd letters. Before each of these letters the leading
summand has positive remaining 2-adic valuation; its odd denominator
does not change parity. The word is thus native for the positive
original, and

\[
T^{N+36}(n)=3^A-10.
\]

The donor original h=2^(A+3)-1 has A+3 native O letters, ending at
3^(A+3)-1. Its complete canonical price is Q=2^(A+3). The progression
has A+3<N-3, and 3^23<2^37 gives
R>2^(N-1)-4>2^(N-3). Hence Q<R. Neither the source endpoint's rank nor
the donor endpoint's numerical size is substituted for the original
price.

## Finite exact certificates

For each input let x0=3^A-10 and z0=3^(A+3)-1. The initial integral
pair state is e=3,c=269. For t steps write the two independently
composed affine expressions as

\[
x_t=\frac{3^o3^A+C_x}{2^t},\qquad
z_t=\frac{3^{p+3}3^A+C_z}{2^t}.
\]

The witness consists of both complete binary words. The checker obtains
them from powers of 3 modulo 2^(t+65), validates every forced companion
bit, and separately composes their constants. It establishes:

| input | t | o | p | state and source bit before absorption | source original clock | donor original clock |
| --- | ---: | ---: | ---: | --- | --- | --- |
| j_r | 902 | 506 | 503 | (-1,-1,0) | N+938 | A+905 |
| j_e | 13955 | 7026 | 7023 | (1,1,1) | N+13991 | A+13958 |

In both rows o=p+3 and C_x=C_z, so the formal affine expressions and
the actual positive endpoints agree. No earlier same-clock formal
absorption occurs for this donor. The full words, odd counts, gates and
physical clocks are data checked against the recomputation, not success
summaries. Only a modest modulus is evaluated; neither 3^A nor 2^N is
materialized.

For j_e the intermediate states at clocks 770,1192,1200,1203 are
(3,92),(-4,1),(-4,1),(-4,10). These express z=27x+92, then
81z=x+1, its E^6OO return, and the EEO exit to 81z=x+10.
The actual source bits from 1192 through 1202 are `00000011001`.
The source bit after clock 13955 is odd. This fixes the same original
through its actual exit and continuation.

## Guards and their sharpness

For every nonzero integer h with both exponents defined, the elementary
2-adic power valuation gives

\[
v_2(3^{DAh}-1)=4+v_2(h).
\]

For negative h the same identity follows by inversion of an odd unit.
Thus the first t native source letters are exactly fixed by j modulo
2^(t-4), for t>=4 within this progression. Equivalently, powers 3^(DAj)
run once through all residues congruent to 1 modulo 16 at that precision.
The native-word residue bijection in L10050 identifies equality of these
residues with equality of the t-letter words. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) The companion word is then
forced by the unchanged initial state e=3,c=269.

Taking t=902 or 13955 gives the claimed full guards. Adding an odd
multiple of the half-modulus preserves the first t-1 source letters
and flips the last one. It therefore fails the stated final gate and
the same-clock formal identity. This is sharpness of these word guards,
not exclusion of other words or later payments at the altered inputs.

Under induction on the unchanged R, these literal meetings pay the
originals. Without that induction hypothesis the proposition asserts
the exact eligible meetings; it does not independently prove that the
huge donor reaches 1.
