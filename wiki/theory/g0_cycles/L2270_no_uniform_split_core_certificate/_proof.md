---
name: theory/g0_cycles/L2270_no_uniform_split_core_certificate/_proof
desc: "Actual cyclic phase differences, exact valuations from shared contexts, and dyadic separation of two complete counterwords."
tags: []
sources: []
created: 2026-10-26T12:38:12Z
updated: 2026-10-26T12:38:12Z
---

# theory/g0_cycles/L2270_no_uniform_split_core_certificate/_proof

***

This is an author proof with a required finite exact check. It does not use
L328 or assert an integer cycle. Throughout, concatenation is chronological,
F=AB^13, and G=AB^14. An A contributes (v,a)=(12,17), and a B contributes
(10,16).

## Exact words

Let D_k be the binary cyclic word produced by the recursive generator
`debruijn(k)` in [the retained program](evidence/main.py), with binary
0 written F and binary 1 written G. Equivalently the generator concatenates,
in lexicographic order, the binary Lyndon words whose lengths divide k.
The only needed de Bruijn properties are checked exactly at k=14 and k=15:
each cyclic k-letter window occurs once.

The first token word is U=D_14. It has 16384 letters, half F and half G.
The second token word V has 32768 letters. For each cyclic starting position
i of D_15, read its 15-bit window as the nonnegative integer z_i, with F=0
and G=1, and put

    V_i = G if (40503*z_i+17) mod 32768 < 14094,
          F otherwise.

Multiplication by the odd number 40503 permutes residues modulo 32768.
Thus V has exactly 14094 G letters. Its cyclic 31-letter windows are all
distinct; this is a finite premise checked by the program, not an assertion
about all orders of the construction. Both full token words are retained in
`evidence/assets/far_word.txt` and `evidence/assets/near_word.txt`.

Expand F and G into A/B words. The resulting words W_U and W_V have:

| Word | Token count | Macro phases | v | a | Distinct token-context length R |
| --- | --- | --- | --- | --- | --- |
| W_U | 16384 | 237568 | 2408448 | 3817472 | 14 |
| W_V | 32768 | 472846 | 4793996 | 7598304 | 31 |

Distinct cyclic R-letter windows imply that each token word is primitive.
Any period of its expanded macro word must preserve the A positions and their
following B-run lengths, hence induce a token period. Thus the expanded words
are primitive too. Both letters occur. Exact comparison of 2^a and 3^v
gives positive conductors, with W_U far and W_V near:

    D_U > 2^3817471,
    2^7598300 < D_V < 2^7598303.

## All cyclic splits are actual phase differences

For any positive-conductor macro word, let Y_i be its rational fixed orbit
at macro phase i. The cyclic rotation beginning at i has the form
(3^v Y+C_i)/2^a, with C_i an integer, so Y_i=C_i/D.
All C_i are positive integers and

    C_(i+1)=(p_letter*C_i+c_letter*D)/q_letter.

For the cyclic split starting at i and ending at j, write
P=(pY+c)/q and Q=(sY+b)/r. Direct substitution into the fixed-point equation
gives

    kappa(P,Q)=c(r-s)-b(q-p)=D*(Y_j-Y_i)=C_j-C_i.       (1)

Every nonempty proper cyclic split corresponds to two distinct phase indices,
and reversing their order only changes the sign. Thus it suffices to bound
the core of every C_j-C_i.

## The two valuations depend on the common contexts

The conductor is prime to six. If two phases have different next letters,
their admissibility congruences modulo 2^16 give

    nu_2(C_j-C_i)=5,

because

    607537*59049-70025*531441=-59049*22688,
    nu_2(22688)=5.

If they have different previous letters, their images modulo 3^10 give

    nu_3(C_j-C_i)=2,

because

    607537*65536-70025*131072=65536*467487,
    nu_3(467487)=2.

Let H_+ be the longest common future macro string at two distinct phases,
and H_- their longest common past macro string. Primitivity makes both
finite. Under any common macro step their difference is multiplied by
3^v_letter/2^a_letter. Transport to the first mismatch in each direction
therefore gives the exact formulas

    nu_2(C_j-C_i)=5+a(H_+),
    nu_3(C_j-C_i)=2+v(H_-).                            (2)

In particular no difference vanishes. This uses the full valuations,
including factors arising from both sides of a cut.

Suppose all cyclic token windows of length R are distinct. The repeated
macro string H_-H_+ contains at most R A letters: R+1 A letters would
identify R complete successive B runs and hence two identical length-R
token windows at different starting positions. It contains at most
14(R+1) B letters, since all B runs have length at most 14. Consequently

    v(H_-)+v(H_+) <= 152R+140.

Use a(H_+)<=(8/5)v(H_+) and 3^5<2^8. The entire removed factor in (2)
satisfies

    2^[5+a(H_+)] * 3^[2+v(H_-)]
       < 2^[(1216R+1161)/5] <= 2^M,
    M=ceil((1216R+1161)/5).                           (3)

Here M=3637 for W_U and M=7772 for W_V. The bound applies to every
pair, including cuts inside B runs, overlapping contexts, and cyclic wrap.

## Exact separation of every real phase

The retained computation uses only integers and dyadic rational enclosures.
At precision h=512 set S=2^h. If [l/S,u/S] encloses Y, then the map
(pY+c)/2^e sends it into

    [floor((p*l+c*S)/2^e)/S,
     ceil((p*u+c*S)/2^e)/S].                         (4)

Write W(Y)=rho*Y+tau. Iterating (4) from zero encloses tau by
[t_l/S,t_u/S]. Compute r_l=floor(S*3^v/2^a) and r_u=r_l+1; both
words have r_u<S. Since the positive fixed point is tau/(1-rho), it lies
in the dyadic interval with integer endpoints

    l_0=floor(t_l*S/(S-r_l)),
    u_0=ceil(t_u*S/(S-r_u)).                          (5)

Propagate (4) around the whole word from (5), retaining one interval per
phase. Sort by lower endpoint and check that the next lower endpoint
minus the preceding upper endpoint is at least S/2^g. This simultaneously
proves that the intervals are disjoint, that their order is correct, and
that every pair of distinct exact phases is separated by at least 2^-g.
No floating-point comparison or cached summary supplies a bound.

The complete computation gives:

| Word | Every distinct phase gap is at least | M | Every core K is greater than |
| --- | --- | --- | --- |
| W_U | 2^-19 | 3637 | 2^3813815 |
| W_V | 2^-14 | 7772 | 2^7590514 |

For example, (1), (3), and D_U>2^3817471 give
K>D_U*2^-19/2^3637>2^3813815. The other row is identical.
The exact small-word leg separately checks every dyadic enclosure against
its full rational phase and checks both valuation formulas on every phase
pair. These are author checks of the implementation; the displayed
derivation is the mathematical bridge from the finite checks to all splits.

## Failure of the proposed certificate

The certificate is equivalent to

    K < 2^(95v/60)/(720*v^15).

For W_U, 95v/60=3813376, below the all-core lower exponent 3813815.
For W_V, 95v/60=7590493+2/3, below 7590514. Thus every actual split
fails the certificate in both words, even if the factor 720*v^15 were
removed. This proves the claimed counterexamples without a transcendence
premise. It is not an assertion that every member of the parametric
construction fails.

## Integrality and the scope of the obstruction

If a macro word closes at an ordinary integer Y, every intermediate macro
value is an integer. Indeed closure at a cut gives
s(pY+c)+bq=qrY; since s is odd and q is a power of two, q divides pY+c.
Therefore D divides every nonzero difference C_j-C_i, and remains a divisor
after removal of all factors of two and three. This is where ordinary
integrality enters the arithmetic consumer.

The displayed witnesses are rational, not ordinary integer cycles. The
[[research/g0_cycles/small_seed_return_composition/split_certificate_failure|retained repair]]
finds two distinct phases less than one apart in each, computes K<D at
specified cuts, and verifies that the rotated initial numerator is not
divisible by D. The separate delayed-tail estimate excludes every recursive
descendant of those chosen seeds under the qualified L328 consequence.

The general cut identity accepts positive 3x-1 cycles through 5 and 17,
5x+1 cycles through 13 and 17, and negative 3x+1 cycles through -1, -5
and -17. The word alphabet, mismatch valuations, and numerical exponent
bound used above are specific to the displayed positive 3x+1 macros. No
sign or multiplier replacement is assigned these hypotheses.
