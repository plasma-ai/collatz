EFFECTIVE S-UNIT EQUATIONS BEYOND 3 TERMS : NEWMAN’S


CONJECTURE


PRAJEET BAJPAI AND MICHAEL A. BENNETT


Abstract. We show how to effectively solve 5-term S unit equations when the set of primes S
has cardinality at most 3, and use this to provide an explicit answer to an old question of D. J.
Newman on representations of integers as sums of S-units.


1. Introduction


Let K be a number field and S a finite set of places of K, containing the infinite places S∞. We
call u an S-unit if u ν = 1 for all places ν of K lying outside S. A quite remarkable collection
∥ ∥
of number theoretic problems, ranging from classical Diophantine equations, to the determination
of representatives of binary forms of bounded discriminant, to monogenicity of number fields, to
questions in transcendental number theory, may be reduced to that of solving S-unit equations of
the form


(1) a1u1 + a2u2 + . . . + anun = 0, gcd(a1u1, a2u2, . . ., anun) = 1,

where the ai are fixed nonzero elements of a number field K and the ui are S-units of K. For
excellent surveys of such applications, the reader is directed to the classic paper of Evertse, Gy˝ory,
Stewart and Tijdeman [12] and to the more recent monograph of Evertse and Gy˝ory [11]. While
many finiteness results have been established for these equations, they are in general ineffective.
In other words, for an arbitrary S-unit equation, it is often not possible, even in principle, to
provide an upper bound on the height of potential solutions.

Essentially all effective results for S-unit equations are derived from Baker’s bounds for linear
forms in logarithms. Indeed, this method allows for an effective resolution of equation (1) in
case n = 3 (see e.g. [3] for an example where the ui are units, rather than S-units). In general,
however, extending such results to the cases n ≥ 4 remains, in almost every situation, beyond
current technology. Vojta, in his PhD thesis [22] from 1983, however, was able to effectively
solve equation (1) if n = 4 and |S| ≤ 3, via a pigeonhole argument (see also Skinner [19] for
an independent but less general result). While this is quite a strong restriction on the size of
S (in particular it only allows us to solve such equations in number fields of degree ≤ 6 and
of particular signatures), this result nevertheless provided the first effective upper bounds for a
number of Diophantine problems (see e.g. [19], [20], [21] and [23]).

In this paper, we extend this chain of reasoning to equation (1) with n = 5, effectively solving
equation (1) in this case, again under the restriction |S| ≤ 3. The proof is once again based on
a pigeonhole argument, albeit a somewhat subtle one that fully utilizes the strength of bounds
for linear form in logarithms. Let u = (u1, u2, u3, u4, u5) be a solution to (2). By applications of
bounds for linear forms in complex and p-adic logarithms, we know that at least 3 of the ui must
be large at any given place in S - meaning that they are of comparable size to the largest term
at that place. Via the product formula (see Section 2.1), this implies that at least two terms in


Date: August 11, 2023.
2010 Mathematics Subject Classification. Primary 11D61, Secondary 11D45, 11J76.
Key words and phrases. Exponential equation, Baker’s bounds, S-unit equations.
The authors are supported by NSERC.


1


2 PRAJEET BAJPAI AND MICHAEL BENNETT


any solution of large height are in fact of comparable size at every place. In particular, if u1 and
u2 are two such terms, we claim it is then possible to write a1u1 + a2u2 = au with u an S-unit,
such that the new coefficient a has small height compared to u. We term this procedure matching.
Equation (2) then reduces to an S-unit equation with only four terms, which can be solved by
arguing as in [22]. Our main result is the following.


Theorem 1. Let K be a number field and S a finite set of places of K containing all infinite
places, and let a1, a2, . . ., a5 be fixed non-zero elements of K. If S has at most three elements,
then there is an effectively computable upper bound on the heights of nondegenerate solutions of
the equation


(2) a1u1 + a2u2 + a3u3 + a4u4 + a5u5 = 0

when the uj are taken to be S-units. Here, we call a solution to (2) degenerate if aiui + ajuj = 0
for some 1 ≤ i < j ≤ 5 (i.e. if equation (2) has a vanishing subsum).

While this result may appear to be extremely restrictive, it and the argument behind it can
actually be applied to effectively solve a variety of Diophantine problems. While analogues for
simultaneous equations have been applied by the first author [1] and by the first author and
Bugeaud [2], we will concentrate here on applications of Theorem 1 and the machinery behind
it. Specifically, we will apply our matching procedure to address a problem raised by Erd˝os and
Graham in [9]. Let N be a positive integer and write ω(N ) for the number of distinct nonnegative
integer tuples (a, b, c, d) such that

(3) N = 2 [a] 3 [b] + 2 [c] + 3 [d] .


Here, we call two such representations (a1, b1, c1, d1) and (a2, b2, c2, d2) distinct if

{2 [a][1] 3 [b][1], 2 [c][1], 3 [d][1] }̸ = {2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2] }.

An old question of D.J. Newman (see Erd˝os and Graham, page 80 of [9]) is whether ω(N ) is
absolutely bounded. This was settled in the affirmative by Evertse, Gy˝ory, Stewart and Tijdeman
in [12], with their argument subsequently refined by Tijdeman and Wang [21], who proved


Theorem 2 (Tijdeman and Wang, 1988). There exists a constant N0 such that ω(N ) 4 for all
≤
N - N0 (and hence a second constant ω0 such that ω(N ) < ω0 for all N 1).
≥

The proof of this result is, however, ineffective, in that there is no way to extract an explicit
value for N0 or a sharp bound for ω0 in Theorem 2 from their arguments. We will derive versions
of these results with explicit constants. Specifically, we will prove


Theorem 3. Let N be a positive integer. Then



ω(N ) ≤


We have ω(N ) = 9 precisely when










4 if N ≥ 131082,
5 if N ≥ 19700,
6 if N ≥ 2316,
7 if N ≥ 786,
8 if N ≥ 300,
9 if N ≥ 1.



N ∈{41, 83, 89, 113, 137, 161, 227, 299}.

The largest N with ω(N ) = 5, 6, 7 and 8 are given by N = 131081, 19699, 2315 and 785, respectively. There are infinitely many N with ω(N ) = 4, corresponding to the identities

(4) 2 [a] +3 [b] = 2 [a][−][1] 3 [0] +2 [a][−][1] +3 [b] = 2 [a][−][2] - 3+2 [a][−][2] +3 [b] = 2 - 3 [b][−][1] +2 [a] +3 [b][−][1] = 2 [3] 3 [b][−][2] +2 [a] +3 [b][−][2] .


EFFECTIVE S-UNIT EQUATIONS 3


The outline of this paper is the following. In Section 2, we present our primary technical tools
from the theory of linear forms in logarithms, and use them to prove a slight generalization of
Theorem 1. In Section 3, we briefly discuss analogous results for simultaneous equations. Sections
4, 5, 6 and 7 are devoted to the proof of Theorem 3, containing bounds for linear forms in
two logarithms, complex and p-adic, specialized to Newman’s problem, results on 5-term S-unit
equations, a treatment of cases with vanishing subsums, and the final proof, respectively.


2. Five-Term S-Unit Equations


2.1. Technical Preliminaries. Let K be a number field with [K : Q] = D and ν a place
(equivalence class of absolute values) of K. If ν is archimedean, corresponding to an embedding
σ of K in C, we define



x ν =
∥ ∥



σ(x) if Kν = R
| |

- σ(x) if Kν = C,
| | [2]



while if ν is non-archimedean with associated rational prime p, we normalize ν so that
∥· ∥



p ν = p [−][[][K][ν][:][Q][p][]] .
∥ ∥



With these choices, we have the product formula



ν




ν



x ν = 1,
∥ ∥



valid for all non-zero x in K, where ν ranges over places corresponding to each prime ideal in
K and to each real embedding and pair of complex conjugate embeddings (for details, see for
O
example [4]). We let S∞ denote the set of archimedean places of K.



If x = (x0, x1, . . ., xn) P [n] (K), we define the Weil height
∈



H(x) =



ν




ν



max x0 ν, x1 ν, . . ., xn ν
{∥ ∥ ∥ ∥ ∥ ∥ }



with associated logarithmic height h(x) = log(H(x)). For α ∈ K, we define the absolute logarithmic height of α via



D


i=1




i=1



1
D







log |a| +







,



log max{1, |α [(][i][)] |}



where a is the leading coefficient of the minimal polynomial of α over Z, and the α [(][i][)] are the
conjugates of α.

We will have need of bounds for linear forms in complex and p-adic logarithms; results of
Matveev [15] and Yu [25] are applicable in the broadest generality.


Theorem 4 (Matveev, 2000). Let α1, . . ., αn be non-zero elements of K and b1, . . ., bn be integers
such that



Λ = |b1 log α1 + · · · + bn log αn|̸ = 0.

If K R put κ = 1, else put κ = 2. Let B = max b1, . . ., bn and suppose that
⊆ {| | | |}



Then we have



Aj max Dh(αj), log αj, 0.16), 1 j n.
≥ { | | } ≤ ≤


log Λ
| | ≥− κ [1] [(][en][)][κ][ 30][n][+3][n][3][.][5][D][2][ log(][eD][) log(][eB][)][A][1][ · · ·][ A][n][.]



Theorem 5 (Yu, 1998). Let α1, . . ., αn be non-zero elements of K. Denote by p a prime ideal of
the ring K of integers in K, lying above the rational prime p. Let b1, . . ., bn be rational integers
O
such that

Λ = α [b] 1 [1] n

[· · ·][ α][b][n] [−] [1][ = 0]


4 PRAJEET BAJPAI AND MICHAEL BENNETT



and set B max b1, . . . bn, 3 and Aj = max h(αj), log p . Then we have
≥ {| | | | } { }



2(n+1)
(p [D]     - 1) log(e [5] nD)A1 · · · An log B.




ordp(Λ) < 12



6(n + 1)D
√log p




We will say that a solution u = (u1, . . ., un) to equation (1) has a vanishing subsum if



i∈I




aiui = 0 for some non-empty I ⊊ 1, 2, . . ., n,
{ }



i∈I



and term such solutions degenerate (in that they correspond to solutions of S-unit equations in
fewer-than-(n − 1) terms).

A final observation, important for our argument, is that Lemma 2.6 of [22] can be slightly
generalized to allow the ai to vary, provided they remain small in height relative to u. More
precisely, we have the following lemma.



Lemma 2.1. Let ν S and κ1, κ2 be absolute positive constants. Suppose that
∈

u = (u1, u2, u3, u4, u5)


is a nontrivial solution in S-units to the equation


a1u1 + a2u2 + a3u3 + a4u4 + a5u5 = 0,



satisfying log h(u) > 1 and such that the (possibly variable) coefficients ai (1 i 5) satisfy
≤ ≤



H(ai) κ1h(u) [κ][2],
≤



while the S-units uj (1 j 5) are ordered so that
≤ ≤



u1 ν u2 ν u3 ν u4 ν u5 ν.
∥ ∥ ≥∥ ∥ ≥∥ ∥ ≥∥ ∥ ≥∥ ∥



Then there exist positive constants c1 and c2, depending only on S, K, κ1 and κ2, such that



∥u3∥ν ≥ c1∥u1∥ν e [−][c][2][ log][2][ h][(][u][)] .

Proof. The proof is identical to that of Lemma 2.6 in [22] as the arguments using linear forms
in (complex and p-adic) logarithms go through virtually unchanged. We reproduce it here in the
interests of keeping our exposition self-contained.

Case 1: Suppose ν is archimedean and let | · | be the complex absolute value with respect to
the embedding associated to ν. Set



A = max a1, . . ., a5, a1, . . ., a5
{| | | | | | [−][1] | | [−][1] }



and note that our assumption on the heights of the ai implies that A h(u) [c] for a suitable
≪
constant c. We have



a1u1
3A u3 a1u1 + a2u2 = a2u2
| | ≥| | | |   - a2u2

we trivially have the inequalities

����




- 1



.
����



If a1u1 0.9 a2u2, then we trivially have the inequalities
| | ≤ | |



u3 A [−][1] u1 u1 e [−][c][ log][ h][(][u][)]
| | ≫ | | ≫| |



and hence conclude as desired – after changing constants, the same relation holds if we replace | · |
by ν. If instead a1u1 - 0.9 a2u2, then
∥· ∥ | | | |







(5) A u3 A [−][2] u1 log
| | ≫ | | ·




 - a [a] 2 [1]




a2




[u][1]

- u2



for a fixed determination of the complex logarithm. Let w be the number of roots of unity in K,
and let ε1, . . ., εn generate the S-units of K modulo roots of unity. Write u1/u2 as ζα [b] 1 [1] [. . . α] r [b][n]



and let ε1, . . ., εn generate the S-units of K modulo roots of unity. Write u1/u2 as ζα [b] 1 [1] [. . . α] r [b][n]

for rational integers b1, . . ., bn and a root of unity ζ. It remains to consider the linear form



Λ = b1 log ε1 + · · · + bn log εr + bn+1(2πi/w) + log(−a1/a2)


EFFECTIVE S-UNIT EQUATIONS 5


where we can eliminate the discrepancies between log(ε [b] i [i] [)] [and] [b][i][ log][ ε][i] [for] [each] [1] [≤] [i] [≤] [n] [by]

suitably adjusting bn+1. We now apply Theorem 4 to conclude that



where



|Λ| ≥ e [−][C][ log(][eB][)][A][n][+2]



B = max b1, . . ., bn+1, An+2 = max Dh( a1/a2), log( a1/a2), 0.16
{ } {          - |          - | }
and C depends on n, the degree of K and the heights of the generators of the group of S-units
(one may consult, for example, [13] to see how these heights can be bounded). We have that
B h(u1/u2) h(u), and, by our assumption on the heights of the ai, An+2 log h(u). The
≪ ≪ ≪
various implied constants can be absorbed into the single constant C above, and so, inserting this
bound for |Λ| into the relation (5) derived above,



u3 u1 e [−][C][ log][2][ h][(][u][)][−][D][ log][ h][(][u][)] u1 e [−][C] [′][ log][2][ h][(][u][)],
| | ≫| | · ≫| | ·



which implies the same relation (although with new constants) if is replaced by ν.
| · | ∥· ∥



Case 2: Suppose ν is non-archimedean, so ν satisfies the triangle inequality. We have
∥· ∥



ν
����



ζαb11 [. . . α] r [b][n]


u2 ν. By

���� ∥




 - a [a] 2 [1]




a2



u3 ν
∥ ∥ ≫



�e [−][c][ log][ h][(][u][)][�]



u1 ν
∥ ∥




 - 1




,



similar to the previous case. Note that u1 ν = u2 ν. By Theorem 5, we again have
∥ ∥ ∥ ∥
b1
α1 [. . . α] r [b][n] ζ [a][1] 1 e [−][C][ log][ B][·][A][n][+2]

            - a2            - ν ≥

            -            
with B = max b1, . . ., bn, 3 and An+2 = max h( ζa1/a2), log p . Here C depends
{| | | ����| } { ����− }



ζ [a][1]

 - a2




ν

(

����



a2




 - 1




≥ e [−][C][ log][ B][·][A][n][+2]



with B = max b1, . . ., bn, 3 and An+2 = max h( ζa1/a2), log p . Here C depends on n, the
{| | | | } {         - }
degree of K, and on the rational prime p associated to the place ν. If B ≤ 3, there are only finitely
many solutions to consider. Otherwise, we note that B h(u) and An+2 log(h(u)) and thus
once again obtain the desired result. ≪ ≪ 
2.2. Proof of Theorem 1. We may assume, without loss of generality, that |S| = 3. Let
S = ν1, ν2, ν3 and suppose that u = (u1, u2, u3, u4, u5) is a non-trivial solution to (2). For each
{ }
1 ≤ i ≤ 3, let (u [(] 1 [i][)][, u] 2 [(][i][)][, u] 3 [(][i][)][, u] 4 [(][i][)][, u] 5 [(][i][)][)] [be] [permutations] [of] [(][u][1][, u][2][, u][3][, u][4][, u][5][)] [satisfying]
u(1i) u(2i) u(3i) u(4i) u(5i), 1 i 3
νi ≥ νi ≥ νi ≥ νi ≥ νi ≤ ≤

i.e. such that the i-th permutation lists the terms u1, . . ., u5 in nonincreasing order of size at νi.

��� ��� ��� ��� ��� ��� ��� ��� ��� ���



u(5i)
νi

in

��� ���



, 1 ≤ i ≤ 3



u(4i)
νi

u1

��� ���



≥



u(3i)
νi

the

��� ���



≥



≥



u(2i)
νi
��� ���



≥



i.e. such that the i-th permutation lists the terms u1, . . ., u5 in nonincreasing order of size at νi.

By Lemma 2.6 of [22] (i.e. by repeating the proof of Lemma 2.1 with constant bounds on the
aj), we have that
(i) (i)
u3 u1
νi [≥] [c][i] νi [h][(][u][)][−][d][i][,]

for positive constants ci, di, for each 1 i 3. Thus at least three terms are large at every

��� ��� ≤ ≤��� ���



(i)
u1
νi [h][(][u][)][−][d][i][,]

3. Thus at

��� ���



for positive constants ci, di, for each 1 i 3. Thus at least three terms are large at every
≤ ≤
place. Moreover, being large at all three places contradicts the product formula unless solutions
are absolutely bounded (as in [22]).

Thus, in the remaining cases, at least four terms must be large at two places each, whence at
least two terms are large at the same two places. Without loss of generality, we may assume that
uj and uk are large at ν1 and ν2, for some 1 j < k 5. We thus have
≤ ≤



uj ν1 c1
∥ ∥ ≥


uk ν1 c1
∥ ∥ ≥



u(1)1
ν1 [h][(][u][)][−][d][1][,] [∥][u][j][∥][ν][2] [≥] [c][2]
���u(1)1 ���

[h][(][u][)][−][d][1][,] [∥][u][k][∥][ν][2] [≥] [c][2]



u(1)1
ν1 [h][(][u][)][−][d][1][,] [∥][u][k][∥][ν][2] [≥] [c][2]
��� ���



u(2)1
ν2 [h][(][u][)][−][d][2]
���u(2)1 ���

[h][(][u][)][−][d][2]



u(2)1
ν2 [h][(][u][)][−][d][2]
��� ���



which in turn implies the inequalities



c h(u) [−][d] uj/uk ν1 c [−][1] h(u) [d]
 - ≤∥ ∥ ≤  


(6)
c h(u) [−][d] uj/uk ν2 c [−][1] h(u) [d],
                           - ≤∥ ∥ ≤                            

6 PRAJEET BAJPAI AND MICHAEL BENNETT



for appropriately chosen positive constants c and d that depend only on S. Since the product
formula yields



−1

uj/uk ν3 = uj/uk ν1 uj/uk ν2,
∥ ∥ ∥ ∥ ∥ ∥

we also have

                     -                     


uj/uk ν3 =
∥ ∥



uj/uk ν1 uj/uk ν2
�∥ ∥ ∥ ∥



(7) c [2] h(u) [−][2][d] uj/uk ν3 c [−][2] h(u) [2][d]

                         - ≤∥ ∥ ≤                         


and thus uj and uk are of comparable size at each place in S.



By the main theorem of Hajdu [13], it is possible to choose fundamental S-units ε1, ε2 of
bounded height and such that the entries of the matrix



A [−][1] =



−1

log ε1 ν1 log ε2 ν1
∥ ∥ ∥ ∥
log ε1 ν2 log ε2 ν2

- ∥ ∥ ∥ ∥ 


satisfy


(8)



�AQ [−] . [1][�]
���



ij




[α] 1 [1] [ε] 2 [α][2] and uk = ζkε [β] 1 [1]



22−s(s 1)!(s 2)! 6d4
≤ - - log
���



log d [,]



where d is the degree of K over Q. Write



uj = ζjε [α] 1 [1]




[β] 1 [1][ε] 2 [β][2][,]



with ζj and ζk roots of unity in K and αℓ, βℓ Z. Further, set
∈



and write



a = ajζj ε [α] 1 [1][−][γ][1]



γ1 = min α1, β1 and γ2 = min α2, β2,
{ } { }




[α] 1 [1][−][γ][1] ε [α] 2 [2][−][γ][2]



a = ajζj ε [α] 1 [1][−][γ][1] ε [α] 2 [2][−][γ][2] + akζkε [β] 1 [1][−][γ][1] ε [β] 2 [2][−][γ][2] and u = ε [γ] 1 [1][ε] 2 [γ][2][.]

Since




[α] 2 [2][−][γ][2] + akζkε [β] 1 [1][−][γ][1]




[β] 1 [1][−][γ][1] ε [β] 2 [2][−][γ][2]




[β] 2 [2][−][γ][2] and u = ε [γ] 1 [1]



max αℓ γℓ, βℓ γℓ = αℓ βℓ,
{                -                - } |                - |
we have



.





- +



i=1,2




log a ν log
∥ ∥ ≤



aj + ak ν
�∥ ∥



i=1,2



αℓ βℓ log max 1, εi ν
|  - | { ∥ ∥ }




Finally, writing v for the column vector (α1 β1, α2 β2) and w for the vector
                  -                   


(log uj/uk ν1, log uj/uk ν2),
∥ ∥ ∥ ∥



we have v = A [−][1] w. Thus, recalling (6) and (8), we see that



log a ν log h(u)
∥ ∥ ≪

for all ν ∈ S. Here the implicit constant depends only on the number field K, the primes in S,
and the heights of the ai.

Thus, by writing a1u1 +a2u2 = au, we have reduced to a four-term S-unit equation with heights
of the coefficients small in terms of h(u). We may therefore move to considering equations


a1u1 + a2u2 + a3u3 + a4u4 = 0



which satisfy H(aj) κ1h(u) [κ][2] (1 j 4) for suitably chosen absolute constants κ1, κ2.
≤ ≤ ≤

[(][i][)] [(][i][)] [(][i][)] [(][i][)]



Again, for each 1 ≤ i ≤ 3, let (u1 [(][i][)][, u][(] 2 [i][)][, u][(] 3 [i][)][, u][(] 4 [i][)][)] [be] [permutations] [of] [the] [u][j] [that] [list] [them] [in]

decreasing order of size at νi. Applying Lemma 2.1 gives



Again, for each 1 i 3, let (u1 [(][i][)]
≤ ≤




[(] 3 [i][)][∥][ν] i [≥] [c][1][∥][u][(] 1 [i][)][∥][ν] i [e][−][c][2][ log][3][ h][(][u][)][,]



u [(] 3 [i][)]
∥



for each 1 i 3, where c1 and c2 are effectively computable positive constants. Now, since there
≤ ≤
are only three primes in S, at least one term uj does not occur as u [(] 4 [i][)] for any 1 i 3. This



are only three primes in S, at least one term uj does not occur as u4 for any 1 i 3. This

≤ ≤
term is consequently large at all three places. However the product formula implies



�i=13

 


i=1



u [(] 1 [i][)]
∥







e [−][3][c][2][ log][3][ h][(][u][)] = c [3] 1 [H][(][u][)][e][−][3][c][2][ log][3][ h][(][u][)][,]



1 =



3


i=1




uj νi c [3] 1
∥ ∥ ≥



1 i

[∥][ν]


EFFECTIVE S-UNIT EQUATIONS 7


and hence that H(u) is absolutely bounded. This completes the proof of Theorem 1.

We remark that we have actually proven the following somewhat stronger result (which will be
of value to us later).


Theorem 6. Let K be a number field, S a finite set of places of K containing all infinite places,
and u = (u1, u2, u3, u4, u5) be a tuple of S-units with log h(u) - 1. Let κ1 and κ2 be positive
constants and suppose that a1, a2, . . ., a5 are non-zero elements of K with

H(ai) κ1h(u) [κ][2],
≤

for 1 ≤ i ≤ 5. If S has at most three elements and we have that

a1u1 + a2u2 + a3u3 + a4u4 + a5u5 = 0,

where aiui + ajuj = 0 for all pairs i, j with 1 ≤ i < j ≤ 5, then there is an effectively computable
upper bound upon H(u), depending only on K, S, κ1 and κ2.


3. Simultaneous equations


In Section 2, we were able to use lower bounds for linear forms in logarithms to deduce that
the three largest terms at each place must be of comparable size. For systems of simultaneous
equations, one can reduce the number of terms in each equation by Gaussian elimination and
thereby win more large terms at each place. Under suitable conditions, this again allows us to
match units. We describe the general argument below, which is based on similar ideas as the proof
of Theorem 1.

Suppose we have a system of m equations in n units u1, . . . un, given by

ai1u1 + ai2u2 + · · · + ainun, 1 ≤ i ≤ m,

and let A = (aij) be the corresponding matrix of coefficients. Suppose also that for every place
νi S we have
∈



νi

[≥] [c]
���



(i)
u1
νi [h][(][u][)][−][d][,]

S

��� ���



(9)



(i)
uk
���



i.e. that k terms are large at every place. We know that if an S-unit u satisfies the above inequality
for |S| − 1 places, then, via the product formula, it is necessarily small at the remaining place
in S. In particular, if two S-units u1 and u2 are large at the same S 1 places, then they are
| | −
essentially the same size at every place in S.

Write αi for the number of places in S for which ui fails to be large (in the sense of (9)). From
the product formula (and using Vojta’s argument), we may assume that none of the units is large
at every place of S. Our assumption (9) thus implies that



(n − k)|S| ≥



n


i=1




i=1



αi,



where the αi are positive integers. If αi = 1 for at most S choices of subscript i, then it follows
| |
that



(n − k)|S| ≥ 2(n −|S|) + |S| = 2n −|S|.

In other words, it follows that if

(10) (n − k + 1)|S| < 2n

then at least S + 1 units are small at only one place each, and consequently two units uj and uℓ
| |
(j = ℓ) are large in the sense of equation (9) at precisely the same |S| − 1 places. Once again, by
the same argument as at the end of Section 2, we can write


ajuj + aℓuℓ = au


8 PRAJEET BAJPAI AND MICHAEL BENNETT


with u a unit and with log a ν log h(u) for all ν S. Thus we have succesfully reduced the
∥ ∥ ≪ ∈
number of units in the system from n to n − 1.

Let us see how to apply this matching argument to the system A = (aij). Fix a place ν S
∈
and without loss of generality assume u1 ν u2 ν . . . un ν. If the leftmost m columns
∥ ∥ ≥∥ ∥ ≥ ≥∥ ∥
of A are linearly independent, then after row-reducing we may assume A has the form







,




A =












a11
∗        - · · ∗
... ... ... ...
amm
∗        - · · ∗



i.e. the leftmost m columns yield a diagonal matrix with each aii non-zero. In particular, so long
as we have

aiiui + ai(m+1) = 0 for some 1 ≤ i ≤ m,
then (by an application of bounds for linear forms in logarithms) at least m + 2 units are large
at ν in the sense of (9). If any choice of m columns of A have rank m, then the above argument
works for all places ν ∈ S. Criterion (11) with k = m + 2, then yields the matching inequality



(11) (n − m − 1)|S| < 2n.



Thus if all the above conditions, including the matching inequality, are satisfied then we can
guarantee that at least two units can be matched with each other. Our next result describes a
situation where matching once is sufficient to guarantee that the resulting system can be solved
effectively.


Theorem 7. Let A = (aij ) be an (n 4) n matrix of elements of a number field K such that
                - ×
any n − 4 columns of A are linearly independent. Let S be a set of places of K containing all
infinite places and satisfying

|S| < 2n/3.
Then the solutions in S-units to the system of equations



ai1u1 + ai2u2 + · · · + ainun 1 ≤ i ≤ n − 4.

can be ‘effectively determined’.



Proof. Fix a place ν and assume without loss of generality that u1 ν u2 ν . . . un ν and
∥ ∥ ≥∥ ∥ ≥ ≥∥ ∥
that A has the form







 .
n



A =








i



a11
∗        - · · ∗
... ... ... ...
amm
∗        - · · ∗



If aiiui + ai(m+1) = 0 for some 1 ≤ i ≤ m, then as above at least n − 2 units are large at ν.

[′]



For any other place ν [′] ∈ S, we rearrange the ui to be in decreasing order of size; correspondingly
we must permute the columns of A to match. The leftmost n − 4 columns of this new matrix are
again of rank n − 4 (by assumption), thus can again be diagonalized. This means we can repeat
the argument above at any ν [′] as well, and thus at least n − 2 units are large at each place of |S|.
The inequality S < (2/3)n is then precisely our matching inequality (11), implying two units uj
| |
and uℓ can be matched.

We combine columns j and ℓ of A accordingly, to obtain a new column of coefficients which
now depend on u, but whose heights are ‘logarithmically bounded’ in terms of h(u). Note that
any n − 3 columns of A [′] contain among them at least n − 4 columns of A, and thus have rank at
least n − 4 (in particular A [′] still has rank n − 4). Furthermore, matching could not have created
a column of zeroes, since any two columns of A are linearly independent.



Finally, we note that
           


(n − 1) − (n − 4) − 2



|S| = |S| < 2n/3 < n − 1



EFFECTIVE S-UNIT EQUATIONS 9


since n > 3. In summary, we have that the new matrix A [′] satisfies all constraints of Theorem 2.13
of [22], with the small modification that the entries are now allowed to vary up to small height.
Vojta’s proof via linear forms in logarithms proceeds exactly the same for A [′], thus showing that
the set of all solutions can be effectively determined.

All that is left is to consider the case where aiiui + ai(m+1) = 0 for all i  - in this case the
columns n − 3, n − 2.n − 1, n yield a system of n − 4 equations in 4 variables. If n = 5, this is
a single equation in four S-units, and the condition |S| < (2/3)n implies that |S| ≤ 3, whence
this sub-system can also be solved effectively (following [22]). If n ≥ 2, then one can row-reduce
again to leave at most 3 non-zero terms in each row and thus we are only left with 3-term S-unit
equations, which can all be solved effectively. 

One can try to apply matching to other systems of equations, under weaker constraints than
|S| < 2n/3. Indeed, as long as the inequality (n− m− 1)|S| < 2n holds, and there are no vanishing
subsums, then matching can help reduce the number of units in the resulting system. However,
we do not in general have a guarantee that m independent equations remain after matching – this
was a crucial ingredient in the proof of Theorem 7. If, in a particular application, m independent
equations can somehow be guaranteed after matching, we note that the inequality (11) gets further
biased in our favour allowing us to match again. This process can be repeated iteratively.

To see an application, let ξ be an algebraic number of degree ≥ 6 such that K = Q(ξ) is Galois
and totally complex, and consider the norm-form equation


NormK/Q(x0 + x1ξ + x2ξ [2] + x3ξ [3] ) = m


to be solved in rational integers x0, x1, x2, x3. This norm-form equation can be reduced to a system
of unit equations satisfying the conditions of Theorem 7, thus in particular Theorem 7 implies
that the heights of solutions can be effectively bounded. Such equations were considered, and
effectively resolved following this argument, in [1]. Moreover, setting X = max x0, . . ., x3, a
{| | | |}
lower bound of the form

NormK/Q(x0 + x1ξ + x2ξ [2] + x3ξ [3] ) ≥ X [δ]

for positive effective δ is demonstrated in [2]. Note that not all systems considered in these two
papers satisfy the criteria of Theorem 7. Nevertheless, various special properties of the specific
equations in question could be gainfully exploited to allow matching to work.

We end this section by noting that there do exist systems of S-unit equations satisfying the
matching inequality (11) that nevertheless remain resistant to our methods. For example, one can
consider the norm-form equation



−7) = 1.



3 + w√



Norm(x + y



√



2 + z√



Any solution to this equation arises from a unit u = x + y√2 + z√3 + w [√] −7 lying in the ring of

integers of the field K = Q(√2, √3, 7). Such a unit necessarily satisfies a system of 4 linear

[√]



Any solution to this equation arises from a unit u = x + y



2 + z√



√



2, √



√



integers of the field K = Q(√2, √3, 7). Such a unit necessarily satisfies a system of 4 linear

[√]                              equations with coefficients in K. Further, our matching inequality is also satisfied, since in this
case S consists of only the infinite places of K so |S| = 4 = n/2. Thus we are guaranteed to be
able to match units, and in fact all the units can be matched in pairs to reduce from 8 terms to 4
in one step. However, if we assume w = 0 then this matching results in several vanishing subsums
and the rank of the system of unit equations drops from 4 to 1 after matching. The remaining
unit equation (in four units and with |S| = 4) corresponds to the norm-form equation



3) = 1.



Norm(x + y



√



2 + z√



This equation appears widely in the literature (see [7], [17], [18]); its effective resolution appears
out of reach of current technology.


10 PRAJEET BAJPAI AND MICHAEL BENNETT


4. Newman’s Conjecture : preliminaries


The remainder of this paper will be devoted to proving Theorem 3. To do this, we will have
need for somewhat more specialized bounds for linear forms in logarithms than those afforded by
Theorems 4 and 5. Specifically, we will appeal to the following results. The first is a state-ofthe-art lower bound for linear forms in two complex logarithms due to Laurent (a special case of
Corollary 2 of [14]) :


Proposition 4.1. Let α1 and α2 be positive, real, multiplicatively independent algebraic numbers,
with log α1 and log α2 positive, and


D = [Q(α1, α2) : Q] .


Let b1 and b2 be positive integers. Define



Further, let


where



Λ = |b2 log α2 − b1 log α1| .



b1
b [′] =
D log A2



b2
+,
D log A1



log Ai max
≥



h(αi), [log][ α][i]

D





[ α][i]

, [1]
D D



D



.




Here, if α is algebraic of degree d over Q, we define the absolute logarithmic height of α via



d


i=1




i=1



h(α) = [1]

d



�log |a| +







,



log max{1, |α [(][i][)] |}



where a is the leading coefficient of the minimal polynomial of α over Z, and the α [(][i][)] are the
conjugates of α. It follows that we have



2

log |Λ| ≥−17.9 D [4] (max{log b [′] + 0.38, 30/D, 1}) log A1 log A2.



The second is a slightly simplified version of Theorem 2 of Bugeaud-p-adic ??


Proposition 4.2. Let p be a prime, x1/y1 and x2/y2 be nonzero rational numbers, define g to be
the smallest positive integer with the property that both νp((x1/y1) [g] 1) and νp((x2/y2) [g] 1) are

                   -                    positive and assume that there exists a real number E such that

νp((x1/y1) [g] 1) E                - 1/(p 1).

            - ≥             
If we define



x2
y2




b2
,




b1

 



Λ =



x1
y1




where b1 and b2 are positive integers, then we have



36.1 g
νp(Λ)
≤ E [3] (log p) [4] [(max][{][log][ b][′][ + log(][E][ log][ p][) + 0][.][4][,][ 6][E][ log][ p,][ 5][}][)][2][ log][ A][1][ log][ A][2][,]


if p is odd or if p = 2 and ν2(x2/y2 1) 2. If p = 2 and ν2(x2/y2 1) 1,
               - ≥                - ≤

ν2(Λ) ≤ 208 (max{log b [′] + 0.04, 10}) [2] log A1 log A2.



Here



b1
b [′] =
log A2



b1 b2
b [′] = +
log A2 log A1

and A1, A2 - 1 are real numbers such that



log Ai max log xi, log yi, E log p, i = 1, 2.
≥ { | | | | }


EFFECTIVE S-UNIT EQUATIONS 11


For our purposes, we will use these two results to derive a number of bounds specifically tailored
to Newman’s Conjecture.



Proposition 4.3. If α and β are two positive integers, with β ≥ 2, then



(12)



2α 3β - max 2α, 3β exp 20 log [2] β

fails −to be satisfied{ for } ·integers�−α, β with

�� ��




- .



Proof. Suppose that (12) fails to be satisfied for integers α, β with β ≥ 2. A short calculation
ensures that β ≥ 100. We thus have, applying Lemma? of Smart,




-,



(13) Λ < 1.1


where



α −β 1.1 2α 3β
2 3 1 = 
  - max 2 [α], 3 [β]

{ }

�� ��
�� ��



max 2 [α], 3 [β] [<][ 1][.][1 exp]
{ }



�−20 log [2] β



Λ = |α log 2 − β log 3| .



We thus have
log 3
log 2 β

[−] [α]

From this, necessarily α/β is a convergent

����



β



1.6
<
β exp

in the infinite�

����



.
20 log [2] β

- simple�



From this, necessarily α/β is a convergent in the infinite simple continued fraction expansion for
log 3/ log 2, say α/β = pi/qi. Since we have



log 3
log 2 qi

[−] [p][i]

quotient in

����



qi



1

 (ai+1 + 2)qi [2]


the infinite

����



i



,



where ai+1 is the (i + 1)-st partial quotient in the infinite simple continued fraction expansion for
log 3/ log 2, it follows that we necessarily have



�20 log [2] β� β [−] i [1] - 2 > 10 [181],



ai+1 - 0.6 exp



since β 100. A routine computation then implies that i 10000 (the largest ai+1 with i < 10000
≥ ≥
is given by a4313 = 8228), so that



(14) α > β q10000 - 10 [5144] .
≥

We will apply Proposition 4.1 with


b2 = α, α2 = 2, b1 = β, α1 = 3, D = 1,


so that log A1 = log 3, log A2 = 1, and

α
b [′] = β +
log 3 [<][ 2][β.]


From (50), we thus have

log Λ ≥−17.9 (1.1 + log β) [2] log 3 > −19.8 log [2] β,

contradicting (13) and (50).


Proposition 4.4. If γ1 and γ2 are odd integers, u > 10 [5] is an integer, and we set


γ = max γ1, γ2, 3,
{| | | | }

then either 3 [u] γ1 = γ2 or we have


ν2(3 [u] γ1 γ2) < 17 log [2] u log γ.
                 





12 PRAJEET BAJPAI AND MICHAEL BENNETT


Proof. Suppose that u > 10 [5], that



(15) ν2(3 [u] γ1 γ2) 17 log [2] u log γ
                 - ≥



and that 3 [u] γ1 = γ2. In case γ = 3, we have



As is well-known, if



3 [u] γ1 γ2 3 [u] 1, 3 [u][+1] 1, 3 [u] 3, 3 [u][+1] 3 .
| - | ∈{ ± ± ± ± }



3 [x] ≡ 1 (mod 2 [y] ),
for y ≥ 2, then x ≡ 0 (mod 2 [y][−][2] ) and hence, in particular, if x > 0,



(16) ν2(3 [x] 1) 2 + [log][ x]

            - ≤ log 2



log 2 [.]



Further, the congruence 3 [x] ≡−1 (mod 2 [y] ) has no solutions for y ≥ 3. If γ = 3, it follows that

17 log [2] (u) log 3 ν2(3 [u] γ1 γ2) 2 + [log(][u][ + 1)],
≤                 - ≤ log 2



contradicting u ≥ 2.

We may thus suppose that γ ≥ 5. We make the observation that either we have ν2 (3 [u] γ1 − γ2) =
1, or



(17) ν2 (3 [u] γ1 − γ2) = ν2 3 [2][u] - (γ2/γ1) [2][�] - 1.

                  
We may thus apply Proposition 4.2 with p = 2,



x1 = 9, y1 = 1, x2 = γ2, y2 = γ1, g = 1, E = 3, b1 = u, b2 = 2,
±



where the sign of x2 is chosen so that x2 y2 (mod 4). We thus have
≡



whence



log A1 = 2 log 3 and log A2 = max log γ, 3 log 2,
{ }



u 1
b [′] =
max log γ, 3 log 2 [+] log 3 [.]
{ }



If γ 5, 7, we thus have ν2(3 [u] γ1 γ2) bounded above by
∈{ }  


2
.
��



log




u 1
3 log 2 [+] log 3




+ log(3 log 2) + 0.4, 18 log 2




72.2 log 3
9(log 2) [3]



max




Combining this with (15) and using that u > 10 [5], we find that



u 1
3 log 2 [+] log 3




+ log(3 log 2) + 0.4




2
.




17 log [2] u log γ < [72][.][2 log 3]
9(log 2) [3]



log




A short calculation reveals, in this latter case, that u < 2.3 × 10 [10] if γ = 5, while u ≤ 42 if γ = 7,
the latter being a contradiction.



If we suppose that γ = 5 then, from u > 10 [5] and (15), necessarily



ν2(3 [u] γ1 γ2) 3200.
                   - ≥

This provides an immediate contradiction modulo 8, if



(γ1, γ2) (1, 5), (3, 5), (5, 5), (5, 1), (5, 3)
∈{± ± ±           - ± ± }

and contradicts (16) and the assumption that u < 2.3 10 [10], if (γ1, γ2) = (5, 5). It follows, then,
× ±
that

(γ1, γ2) (1, 5), (3, 5), (5, 1), (5, 3) .
∈{±           - ±           - ±           - ±           - }
To handle these remaining cases, note that

3 [x] ≡−5 (mod 2 [40] ) ⇒ x ≡ 205450132747 (mod 2 [38] )


EFFECTIVE S-UNIT EQUATIONS 13



and



5 · 3 [x] ≡−1 (mod 2 [40] ) ⇒ x ≡ 69427774197 (mod 2 [38] ),



again contradicting u < 2.3 × 10 [10] .



It follows, then, that γ ≥ 9 and so we have



ν2(3 [u] γ1 γ2) < [72][.][2 log 3]
   - 27(log 2)




[72][.][2 log 3]

27(log 2) [4] [(max][{][log][ b][′][ + log(3 log 2) + 0][.][4][,][ 18 log 2][}][)][2][ log][ γ,]



where now


If we have


then



u 1
b [′] =
log γ [+] log 3 [.]


max{log b [′] + log(3 log 2) + 0.4, 18 log 2} = 18 log 2,

ν2(3 [u] γ1 γ2) < [72][.][2][ ×][ 12 log 3] log γ < 17 log [2] u log γ,
    - (log 2) [2]



since u > 10 [5] . If, on the other hand,

max{log b [′] + log(3 log 2) + 0.4, 18 log 2} = log b [′] + log(3 log 2) + 0.4,



we have


again contradicting u > 10 [5] .



17 log [2] u log γ < 13 (log(u) + 0.3) [2] log γ,




                           

Proposition 4.5. If γ1 and γ2 are integers with gcd(γ1γ2, 3) = 1, u > 10 [5] is an integer, and we
set



then either 2 [u] γ1 = γ2 or we have


Proof. Suppose that u > 10 [5],



γ = max γ1, γ2, 2,
{| | | | }


ν3(2 [u] γ1 γ2) < 10 log [2] u log γ.
   


(18) ν3(2 [u] γ1 γ2) 10 log [2] u log γ
                 - ≥



and 2 [u] γ1 = γ2. If γ 4, then
≤



If



2 [u] γ1 γ2 = 2 [u][+][δ][1] 2 [δ][2], δi 0, 1, 2 .
  - ± ∈{ }



2 [x] ≡ 1 (mod 3 [y] ),



for y ≥ 1, then x ≡ 0 (mod 2 · 3 [y][−][1] ) and hence, if x > 0,



(19) ν3(2 [x] 1) 1 + [log(][x/][2)]

            - ≤ log 3



.
log 3



This immediately contradicts (18) if γ ≤ 4. We may thus suppose that γ ≥ 5. We apply
Proposition 4.2 with p = 3,


x1 = 8, y1 = 1, x2 = γ2, y2 = γ1, g = 1, E = 2, b1 = u, b2 = 3,
        -         
We thus have



whence



log A1 = 2 log 3 and log A2 = max log γ, 2 log 3,
{ }


u 3
b [′] =
max log γ, 2 log 3 [+] 2 log 3 [.]
{ }


14 PRAJEET BAJPAI AND MICHAEL BENNETT


It follows that

36.1
10 log [2] u log γ < 4(log 3) [3] [(max][{][log][ b][′][ + log(2 log 3) + 0][.][4][,][ 12 log 3][}][)][2][ log][ A][2][.]

If γ ∈{5, 7, 8},

36.1
10 log [2] u log γ < 2(log 3) [2] [(max][{][log][ b][′][ + log(2 log 3) + 0][.][4][,][ 12 log 3][}][)][2][,]

so that either u ≤ 330433 and γ = 5, or u ≤ 104543 and γ = 7, or we have

max{log b [′] + log(2 log 3) + 0.4, 12 log 3} = log b [′] + log(2 log 3) + 0.4.

In the last case, we have


36.1
10 log [2] u log γ < 2(log 3) [2] [(log(][u][ + 3) + 0][.][4)][2][,]

contradicting γ ∈{5, 7, 8} and u > 10 [5] . Arguing as in the proof of Proposition 4.4, we contradict
10 [5] < u ≤ 330433 (if γ = 5) and 10 [5] < u ≤ 104543 (if γ = 7), by checking that the smallest
positive integer t for which one of

2 [t] ± 5, 2 [t] ± 7, 5 · 2 [t] ± 1, 5 · 2 [t] ± 7, 7 · 2 [t] ± 1 or 7 · 2 [t] ± 5

is divisible by 3 [15] is t = 509305.



If γ ≥ 10, we have

36.1
10 log [2] u < 4(log 3) [3] [(max][{][log][ b][′][ + log(2 log 3) + 0][.][4][,][ 12 log 3][}][)][2][,]


whence, again from u > 10 [5], we have


36.1
10 log [2] u < 4(log 3) [3] [(log(][u][ + 3) + 0][.][4)][2][,]


once more contrary to u > 10 [5] .


5. Newman’s Conjecture : equations with five or fewer terms







Fundamentally, Newman’s Conjecture amounts to characterizing, for small integers k ≥ 3,
solutions to the equation



(20)



k


i=1




ui = 0,



i=1



where the ui are rational numbers of the shape 2 [α] 3 [β], for α and β integers. Any such k-tuple
±
corresponds to a unique k-tuple of integers (u1, . . ., uk) satisfying (20) with P (ui) 3,
≤



(21) u1 u2 uk−1 uk, gcd(u1, u2, . . ., uk) = 1 and u1 - uk .
≥ ≥· · · ≥ ≥ | |



We will term such a solution to (20) primitive. As previously, if a solution to (20) has the
property that i∈I [u][i] [=] [0,] [for] [each] [proper] [nonempty] [subset] [I] [of] [we] [will] [say] [that]

[{][1][,][ 2][, . . ., k][}][,]
such a solution has no vanishing subsums.

A starting point for us are the following two results.

[�]



property that i∈I [u][i] [=] [0,] [for] [each] [proper] [nonempty] [subset] [I] [of] [we] [will] [say] [that]

[{][1][,][ 2][, . . ., k][}][,]
such a solution has no vanishing subsums.



A starting point for us are the following two results.



Proposition 5.1. There are precisely 4 primitive solutions to (20) in case k = 3, with P (ui) 3,
≤
given by

(u1, u2, u3) = (2, 1, 1), (3, 1, 2), (4, 1, 3) and (9, 1, 8).
               -                -                -                -                -                -                -                

EFFECTIVE S-UNIT EQUATIONS 15


Proposition 5.2. There are precisely 62 primitive solutions to (20) in case k = 4, with P (ui) 3
≤
and no vanishing subsums, given by


(u1, u2, u3, u4) = (3, 1, 1, 1), (3, 1, 2, 2), (4, 1, 1, 2), (4, 1, 2, 3), (4, 2, 3, 3),
          -          -          -          -          -          -          -          -          -          -          -          (6, −1, −2, −3), (6, −1, −1, −4), (6, 1, −3, −4), (8, −2, −3, −3), (8, −1, −3, −4), (8, −1, −1, −6),
(8, 1, −3, −6), (9, −2, −3, −4), (9, −1, −4, −4), (9, −1, −2, −6), (9, 1, −4, −6), (9, 1, −2, −8),
(9, 2, −3, −8), (9, 3, −4, −8), (12, −1, −3, −8), (12, −1, −2, −9), (12, 1, −4, −9), (16, −3, −4, −9),
(16, −1, −6, −9), (16, −1, −3, −12), (16, 1, −8, −9), (16, 2, −9, −9), (18, −1, −8, −9),
(18, −1, −1, −16), (18, 1, −3, −16), (24, 1, −9, −16), (27, −3, −8, −16), (27, −2, −9, −16),
(27, −1, −8, −18), (27, −1, −2, −24), (27, 1, −12, −16), (27, 1, −4, −24), (32, −2, −3, −27),
(32, −1, −4, −27), (32, 1, −9, −24), (32, 1, −6, −27), (32, 3, −8, −27), (32, 4, −9, −27),
(36, −1, −8, −27), (36, −1, −3, −32), (64, −1, −27, −36), (64, −1, −9, −54), (72, 1, −9, −64),
(81, −8, −9, −64), (81, −1, −32, −48), (81, −1, −16, −64), (81, −1, −8, −72), (81, 1, −18, −64),
(96, 1, −16, −81), (128, 1, −48, −81), (144, 1, −64, −81), (256, −4, −9, −243), (256, −1, −12, −243),
(256, 3, −16, −243), (512, 1, −27, −486), (512, 1, −81, −432) and (729, −1, −216, −512).

The first of these is essentially a centuries-old result of Levi ben Gershon, while the second
collects Theorems 1, 2 and 3, and Lemma 5 of Tijdeman and Wang [21], Theorem 3 of Skinner

[19], Theorems 1–5 of Wang [23], and Theorem 3.01 of Brenner and Foster [5].

The main result of this section is the following.


Theorem 8. There are precisely 1431 primitive solutions to (20) in case k = 5, with P (ui) 3
≤
and no vanishing subsums. The largest value of u1 is

u1 = 3 [12] = 531441,


corresponding to one of the tuples

(531441, 2, −243, −6912, −524288), (531441, 432, −1024, −6561, −524288)

or (531441, −16, −576, −6561, −524288).

The full list of these solutions is available at

www.math.ubc.ca/~bennett/Newman-data.
Equation (20), in case k = 5, reduces to 18 families of equations of the shape

(22) 2 [a] 3 [b] + 2 [c] + 3 [d] + 1 = 2 [e] 3 [f],


(23) 2 [a] 3 [b] + 2 [e] 3 [f] + 2 [c] + 1 = 3 [d],


(24) 2 [a] 3 [b] + 2 [e] 3 [f] + 3 [d] + 1 = 2 [c],


(25) 2 [a] + 2 [c] + 3 [b] + 3 [d] = 2 [e] 3 [f],


(26) 2 [a] + 2 [e] 3 [f] + 3 [b] + 3 [d] = 2 [c],


(27) 2 [a] + 2 [c] + 2 [e] 3 [f] + 3 [b] = 3 [d],


(28) 2 [a] 3 [b] + 2 [c] + 3 [d] = 2 [e] 3 [f] + 1,


(29) 2 [a] 3 [b] + 2 [c] + 1 = 2 [e] 3 [f] + 3 [d],


(30) 2 [a] 3 [b] + 3 [d] + 1 = 2 [e] 3 [f] + 2 [c],


(31) 2 [c] + 3 [d] + 1 = 2 [e] 3 [f] + 2 [a] 3 [b],


(32) 2 [a] 3 [b] + 2 [e] 3 [f] + 3 [d] = 2 [c] + 1,


(33) 2 [a] 3 [b] + 2 [e] 3 [f] + 2 [c] = 3 [d] + 1,


16 PRAJEET BAJPAI AND MICHAEL BENNETT


(34) 2 [a] 3 [b] + 2 [e] 3 [f] + 1 = 2 [c] + 3 [d],


(35) 2 [a] + 2 [c] + 3 [b] = 2 [e] 3 [f] + 3 [d],


(36) 2 [a] + 3 [b] + 3 [d] = 2 [e] 3 [f] + 2 [c],


(37) 2 [a] + 3 [b] + 2 [e] 3 [f] = 2 [c] + 3 [d],


(38) 3 [b] + 3 [d] + 2 [e] 3 [f] = 2 [a] + 2 [c]


and

(39) 2 [a] + 2 [c] + 2 [e] 3 [f] = 3 [b] + 3 [d],


where, in each case, the exponents are nonnegative integers. For the final 12 families (where
there are two terms on the right-hand-side of the equation), to avoid vanishing subsums, we may
suppose that no term on the left-hand-side equals one on the right-hand-side. Theorem 8 is
an almost immediate consequence of the following (noting that primitive solutions to (20) may
correspond to several solutions to equations (22)–(39)).


Theorem 9. Equations (22)–(39) have precisely the following number of solutions without vanishing subsums, in tuples of nonnegative integers (a, b, c, d, e, f ) .


Equation # of solutions Equation # of solutions Equation # of solutions
(22) 178 (28) 151 (34) 154
(23) 127 (29) 177 (35) 298
(24) 107 (30) 149 (36) 225
(25) 298 (31) 161 (37) 219
(26) 163 (32) 119 (38) 330
(27) 191 (33) 103 (39) 302


In all cases, we have

max{a, c, e} ≤ 19 and max{b, d, f } ≤ 12.

To prove this result, we treat each of these equations in turn. We will in fact provide full details
for equation (28) which will highlight all the main features of our arguments; analogous work for
the other equations is available for the authors on request.

Suppose that we have a solution to equation (28) in nonnegative integers (a, b, c, d, e, f ) with
cd = 0 (which, in this case, is readily seen to be equivalent to the solution having no vanishing
subsums). Define M1, M2 and M3 such that



3 [d], 2 [c], 2 [a] 3 [b] = M1, M2, M3,
{ } { }



as multisets, with M1 M2 M3. Let M = 2 [e] 3 [f] and suppose that
≥ ≥



(40) log M - 3 × 10 [10] .



It follows that



M1 - [1]

3 [M.]



Applying Proposition 4.3 to M M1,

         


�−20 log [2] (log M )�,



whence



M2 + M3 − 1 > M - exp



(41) M2 - [1]



Since



20 log [2] (log M )
2 [M] [·][ exp] �−



2 [min][{][a,c,e][}] | 3 [d] - 1




- .


and


we deduce the inequalities



EFFECTIVE S-UNIT EQUATIONS 17


3 [min][{][b,d,f] [}] | 2 [c]   - 1,



(42) min a, c, e 2 + [log][ d]
{ } ≤ log 2


and



(43) min b, d, f 1 + [log(][c/][2)] .
{ } ≤ log 3

Suppose first that we have one of min{b, d, f } = d, or min{a, c, e} = c, or both

(44) min{a, c, e} = a and min{b, d, f } = b.

Under these assumptions, it follows from (42) and (43) that

(45) M3 < [6 log][2][ M]

log 2 log 3 [.]


Applying Propositions 4.4 and 4.5 to the forms

M      - (M3 − 1), M1 + (M3 − 1) and M2 + (M3 − 1)

in each case contradicts (40), (41) and (45). By way of example, if we have (44), then

2 [a] 3 [b] 6cd < [6 log][2][ M]
≤ log 2 log 3 [,]

and hence, from (40) and (41), M3 = 2 [a] 3 [b] . Applying Proposition 4.4 to

3 [d] + (2 [a] 3 [b]                   - 1)



and Proposition 4.5 to


we find that



2 [c] + (2 [a] 3 [b] - 1),






,




6 log2 M
log 2 log 3



6 log2 M
log 2 log 3




log



log




(46) min{c, e} < 17 log [2]


and


(47) min{d, f } < 10 log [2]



log M
log 3



log M
log 2




contradicting M = 2 [e] 3 [f], min 2 [c], 3 [d] = M2, (40) and (41). We deduce similar contradictions if
{ }
either min{b, d, f } = d or min{a, c, e} = c (and, in each case, require a rather weaker assumption
than (40)).

We may thus suppose that

(min{a, c, e}, min{b, d, f }) = (e, b) or (a, f ).

In these cases, we can rewrite one of M − 2 [c], M − 3 [d] or M1 + M2 as MM0, where M0 is a positive
rational number of small naive height. To be precise, if say min a, c, e = e and M3 = 2 [a] 3 [b], we
{ }
may apply Proposition 4.4 to either

(2 [e] 3 [f] [−][d]               - 1)3 [d] + 1 or (2 [e]               - 3 [d][−][f] )3 [f] + 1

to conclude from (41) that



log 2 + log [2] (log M ) .
�� 


(48) min{a, c} < 17 log [2]



log M
log 3



18 PRAJEET BAJPAI AND MICHAEL BENNETT


Combining min 2 [c], 3 [d] = M2 with (40) and (41) implies that min a, c = a and hence, applying
{ } { }
Proposition 4.5 to

2 [c] + (2 [a] 3 [b]                   - 1),



(a log 2 + b log 3) .




(49) min{d, f } < 10 log [2]



log M
log 2




With (40), (41), (43) and (49), this is again a contradiction. We argue similarly if min{a, c, e} = a
or if M3 = 2 [a] 3 [b] .

[10]



It remains then to handle the values of M with log M ≤ 3 × 10 [10], where we necessarily have



(50) max{a, c, e} < 4.33 × 10 [10] and max{b, d, f } < 2.74 × 10 [10] .



This requires a reasonably short if somewhat unedifying case-by-case analysis. By way of example,
if, say, (min a, c, e, min b, d, f ) = (e, b) and M1 = 3 [d], it follows from (42) and (43) that e 36
{ } { } ≤
and b ≤ 22. Since 3 [d] - 2 [e] 3 [f] [−][1], we have either d ≤ f, so that d = f and e = 1, or we have
1 ≤ d − f ≤ 22. In the former case,

1 + 3 [f] = 2 [c] + 2 [a] 3 [b],


so that, from Proposition 5.2, (a, b, c, d, e, f ) is one of


(1, 0, 1, 1, 1, 1), (1, 0, 3, 2, 1, 2), (1, 1, 2, 2, 1, 2), (1, 2, 6, 4, 1, 4),

(2, 1, 4, 3, 1, 3), (3, 0, 1, 2, 1, 2) or (3, 1, 2, 3, 1, 3).


In the latter case, 2 [e] - 3 [d][−][f] and we have

(51) (2 [e] - 3 [d][−][f] )3 [f] = 2 [c] + 2 [a] 3 [b] - 1,

so that

(2 [e]                 - 3 [d][−][f] )3 [f] ≡−1 (mod 2 [a] ).

For each pair (e, d − f ) with 2 [e] - 3 [d][−][f], 2 ≤ e ≤ 36 and 1 ≤ d − f ≤ 22, we check via Maple’s
“ModularLog” function that the smallest nonnegative solution to the congruence

(2 [e]                 - 3 [d][−][f] )3 [f] ≡−1 (mod 2 [48] )

corresponds to e = 26, d − f = 1 and f = 64541949951 > 2.74 × 10 [10] . From (50), it follows that
e ≤ a ≤ 47. Looping over e, d − f, a and b, we verify that the smallest positive f for which

(2 [e]                - 3 [d][−][f] )3 [f] ≡ 2 [a] 3 [b]                - 1 (mod 2 [55] )

corresponds to e = 7, a = 35, d − f = 4 and b = 2, where f = 247148451996 > 2.74 × 10 [10] . We
thus have e ≤ c ≤ 54 and, since 2 [c] ≡ 1 (mod 3 [b] ), b ≤ 4.

We now loop over 0 ≤ b ≤ 4, 0 ≤ a ≤ 47 and 1 ≤ c ≤ 54 for which 2 [c] ≡ 1 (mod 3 [b] ) and factor
the right-hand-side of equation (51) to find possible values for f . We then check to see if


2 [c] + 2 [a] 3 [b] 1

              - + 3 [d][−][f]
3 [f]

is, for some 1 ≤ d − f ≤ 22, a power of 2. In this special case, we find precisely the further
solutions with (a, b, c, d, e, f ) one of


(2, 1, 4, 4, 2, 3), (3, 0, 3, 2, 3, 1), (3, 1, 2, 4, 2, 3), (3, 2, 6, 4, 3, 3), (4, 1, 4, 4, 4, 2),
(5, 0, 5, 4, 4, 2), (6, 1, 10, 6, 3, 5), (6, 1, 10, 8, 5, 5), (7, 1, 14, 8, 5, 6) or (7, 2, 6, 8, 5, 5).


We treat the remaining cases in a similar fashion to arrive at Theorem 9; full details of our
computations are again available upon request.


EFFECTIVE S-UNIT EQUATIONS 19


6. Newman’s Conjecture : vanishing subsums


For the remainder of the paper, we will always suppose that a positive integer N has the
property that ω(N ) ≥ 2; i.e.

N = 2 [a][1] 3 [b][1] + 2 [c][1] + 3 [d][1] = 2 [a][2] 3 [b][2] + 2 [c][2] + 3 [d][2],


where the ai, bi, ci and di are nonnegative integers with

{2 [a][1] 3 [b][1], 2 [c][1], 3 [d][1] }̸ = {2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2] }.

It follows that

(52) 2 [a][1] 3 [b][1] + 2 [c][1] + 3 [d][1] - 2 [a][2] 3 [b][2] - 2 [c][2] - 3 [d][2] = 0.

We will say that such an equation has a vanishing subsum if

2 [a][1] 3 [b][1] ∈{2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2], 2 [a][2] 3 [b][2] + 2 [c][2], 2 [a][2] 3 [b][2] + 3 [d][2], 2 [c][2] + 3 [d][2] }.

We will begin our proof of Newman’s conjecture by defining a number of families of integers N
whose corresponding S-unit equations have vanishing subsums. In these cases, we will always
be able to reduce equation (52) to situations where we can appeal to the results of the previous
section.

We will call an integer N type I special if there exist nonnegative integers a and b with N =
2 [a] + 3 [b] . For these integers, the identities (4) guarantee that ω(N ) ≥ 4, at least provide a, b ≥ 2.
We say that an integer N is type II special if there exist nonnegative integers a and b such that
either

(53) N = 2 [a] + 3 [b] c, c ∈{11, 19},

or

(54) N = 2 [a] c + 3 [b], c ∈{5, 7}.

In these cases, the identities



2 [a] + 3 [b] - 11 = 2 · 3 [b] + 2 [a] + 3 [b][+2] = 2 [3] - 3 [b] + 2 [a] + 3 [b][+1] = 2 [5] - 3 [b][−][1] + 2 [a] + 3 [b][−][1],

2 [a] + 3 [b] - 19 = 2 [4] - 3 [b] + 2 [a] + 3 [b][+1] = 2 · 3 [b][+2] + 2 [a] + 3 [b] = 2 [9] - 3 [b][−][3] + 2 [a] + 3 [b][−][3],



and



2 [a] - 5 + 3 [b] = 2 [a][+2] - 3 [0] + 2 [a] + 3 [b] = 2 [a] - 3 + 2 [a][+1] + 3 [b] = 2 [a][−][1] 3 [2] + 2 [a][−][1] + 3 [b]


2 [a] - 7 + 3 [b] = 2 [a][+1] - 3 [1] + 2 [a] + 3 [b] = 2 [a] - 3 + 2 [a][+2] + 3 [b] = 2 [a][−][2] 3 [3] + 2 [a][−][2] + 3 [b]



ensure that ω(N ) ≥ 3 for these N, if a and b are suitably large.



Finally, call an integer N type III special if there exist nonnegative integers a and b with



(55) N = 2 [a] + 3 [b] c, c ∈{5, 7, 13, 17, 25, 35, 43, 73, 97, 145, 259},

(56) N = 2 [a] c + 3 [b], c ∈{11, 13, 17, 19, 25, 35, 41, 73, 97, 145, 259},

(57) N = 2 [a] 3 [b] + c, b ∈{1, 2}, c ∈{3, 9},

(58) N = 2 [a] 3 [b] + c, a ∈{1, 2}, c ∈{2, 4},

or

(59) N = 2 [a] 3 [b] + c, c ∈{5, 11, 17, 35, 259}.

The main result of this section is the following.


20 PRAJEET BAJPAI AND MICHAEL BENNETT


Theorem 10. If N is a positive integer with ω(N ) ≥ 2 and there exist two distinct representations
of N such that the corresponding equation (52) has a vanishing subsum, then N is special of type
I, II or III.

If N is type I special, we have ω(N ) ≤ 9 for all N, ω(N ) ≤ 4 for all N ≥ 131082 and ω(N ) = 4,
provided N = 2 [a] + 3 [b] with min{a, b} ≥ 2. The largest type I special N with ω(N ) = 5, 6, 7, 8 and
9 are 131081, 19699, 2315, 283 and 137, respectively.
If N is type II special, then ω(N ) ≤ 9 for all N, ω(N ) ≤ 3 for all N ≥ 532308 and ω(N ) = 3
for all N ≥ 532308 satisfying the additional constraints

a ≥ 1 if c = 5, a ≥ 2 if c = 7, b ≥ 1 if c = 11 or b ≥ 3 if c = 19.

The largest type II special N with ω(N ) = 4, 5, 6, 7, 8 and 9 are 532307, 20483, 6665, 2267, 785 and
299, respectively.
If N is type III special, then ω(N ) ≤ 9 for all N and ω(N ) ≤ 2 for all N ≥ 76546076. The
largest type III special N with ω(N ) = 3, 4, 5, 6, 7, 8 and 9 are 76546075, 4784137, 20995, 19699,
2267, 785 and 299, respectively.


To begin the proof of Theorem 10, observe that if equation (52) has a vanishing subsum, then
one of the following occurs :


(60) 2 [a][1] 3 [b][1] + 2 [c][1] - 2 [a][2] 3 [b][2] = 0, 3 [d][1] - 2 [c][2] - 3 [d][2] = 0,

(61) 2 [a][1] 3 [b][1] + 2 [c][1] - 2 [c][2] = 0, 3 [d][1] - 2 [a][2] 3 [b][2] - 3 [d][2] = 0,

(62) 2 [a][1] 3 [b][1] + 2 [c][1] - 3 [d][2] = 0, 3 [d][1] - 2 [a][2] 3 [b][2] - 2 [c][2] = 0,

(63) 2 [a][1] 3 [b][1] + 3 [d][1] - 2 [a][2] 3 [b][2] = 0, 2 [c][1] - 2 [c][2] - 3 [d][2] = 0,

(64) 2 [a][1] 3 [b][1] + 3 [d][1] - 2 [c][2] = 0, 2 [c][1] - 2 [a][2] 3 [b][2] - 3 [d][2] = 0,

(65) 2 [c][1] + 3 [d][1] - 2 [a][2] 3 [b][2] = 0, 2 [a][1] 3 [b][1] - 2 [c][2] - 3 [d][2] = 0,

(66) 2 [a][1] 3 [b][1] - 2 [a][2] 3 [b][2] = 0, 2 [c][1] + 3 [d][1] - 2 [c][2] - 3 [d][2] = 0,

(67) 2 [c][1] - 2 [c][2] = 0, 2 [a][1] 3 [b][1] + 3 [d][1] - 2 [a][2] 3 [b][2] - 3 [d][2] = 0,

(68) 3 [d][1] - 3 [d][2] = 0, 2 [a][1] 3 [b][1] + 2 [c][1] - 2 [a][2] 3 [b][2] - 2 [c][2] = 0.

We consider each of these pairs of equations in turn; this argument is carried out in Tijdeman
and Wang, essentially by reducing the problem to Propositions 5.1 and 5.2. We will need to be
somewhat more explicit and to appeal additionally to Theorem 9.

In case (60), necessarily d2 = 0 and hence, from Propositions 5.1 and 5.2,


(d1, c2, d2) = (1, 1, 0) or (2, 3, 0),


and (a1, b1, c1, a2, b2) is one of

(a1, 0, a1, a1 + 1, 0), (a1, 1, a1, a1 + 2, 0), (a1, 0, a1 − 1, a1 − 1, 1),
(a1, 0, a1 − 3, a1 − 3, 2), (a1, 0, a1 + 1, a1, 1), (a1, 0, a1 + 3, a1, 2).

We thus have, in each case, that either N is type I special or that (57) is satisfied, so that N is
type III special.

Arguing similarly, we find that in case (61), N is necessarily type I special. In cases (62), (64)
and (65), we have N ≤ 18, while, in cases (63), (66), (67) and (68), N is either type I special, or
we have equations (58), (59), either (53) or (55), and either (54) or (56), respectively.

If N is type I special, or if equations (57) or (58) are satisfied, then we can appeal to Theorem
9 to solve the equation

N = 2 [x] 3 [y] + 2 [z] + 3 [w]


EFFECTIVE S-UNIT EQUATIONS 21


without vanishing subsums; Theorem 10 is immediate in these cases. To handle the remaining
possibilities, we argue as in the proof of Theorem 9. By way of example, consider the equation

(69) N = 2 [a] + 3 [b] c = 2 [x] 3 [y] + 2 [z] + 3 [w], c ∈{5, 7, 11, 13, 17, 19, 25, 35, 43, 73, 97, 145, 259},

where we assume that

(70) 2 [a] ∈{2 [x] 3 [y], 2 [z], 3 [w], 2 [x] 3 [y] + 2 [z], 2 [x] 3 [y] + 3 [w], 2 [z] + 3 [w] }.

We have that

(71) 2 [min][{][a,x,z][}] | 3 [b] c − 3 [w] and 3 [min][{][b,y,w][}] | 2 [a] - 2 [z] .

Write



M = max 2 [a], 3 [b] c and 2 [x] 3 [y], 2 [z], 3 [w] = M1, M2, M3,
{ } { } { }



as multisets, with M1 M2 M3. Suppose initially that M satisfies
≥ ≥



(72) log M - 10 [20] .



Let us assume first that M = 2 [a] . Then we may apply Proposition 4.3 to M M1 = M2+M3 3 [b] c

                      -                      to conclude that



(73) max M2, 3 [b] c - [M]
{ } 3




- .



If, further, M1 = 2 [z], then z = a 1 and so
              


20 log [2] (log M )
3 [·][ exp] �−



2 [a][−][1] + 3 [b] c = 2 [x] 3 [y] + 3 [w],



whereby min{b, y, w} = 0. Writing in each case c = 2 [α] + 3 [β], for α and β nonnegative integers,
with

(α, β) ∈{(2, 0), (2, 1), (1, 2), (2, 3), (4, 0), (4, 1), (4, 2), (3, 3), (4, 3), (6, 2), (4, 4), (6, 4), (4, 5)},

we thus obtain one of equations (28), (35) or (37) and can once again appeal to Theorem 9 to
conclude that N ≤ 16481.

We may thus suppose that M1 2 [x] 3 [y], 3 [w] . If min a, x, z = x and min b, y, w = b, then we
∈{ } { } { }
match 2 [x] 3 [y] and 3 [w], if M3 = 2 [z], or 2 [a] and 2 [z] (if M2 = 2 [z] ), writing 2 [x] 3 [y] + 3 [w] = 3 [min][{][y,w][}] β or
2 [a] - 2 [z] = 2 [z] β, respectively. In the first case, from (71), (72), (73) and Proposition 4.4,



(74) 0 < β < 2 [17(log log][ M][)][2][ log 259][ �] 1 + 3 · e [(log log][ M][)][2][�] < e [67(log log][ M][)][2] .

But then applying Theorem 4 with n = 3, we find that



But then applying Theorem 4 with n = 3, we find that



log |min{y, w} log 3 + log β − a log 2| > −2.2 × 10 [11] log(ea) log β,



and so, since
2a 3min{y,w}β          - 2a−1 min y, w log 3 + log β a log 2,
         - | { }          - |

it follows that

��� ��� 2 [a][−][1]



it follows that



2 [a][−][1]
2 [z] 


Thus



exp (2.2 10 [11] log(ea) log β) [.]
×



(75) z - a 1 - 0.9a.
              -               - [2][.][2][ ×][ 10][11] log 2 [ log(][ea][) log][ β]


where the last inequality is a consequence of (72) and (74). Applying Proposition 4.4 to

3 [min][{][y,w][}−][b] β − c,

it follows that

z < 17 log [2] (min{y, w}) log β,


22 PRAJEET BAJPAI AND MICHAEL BENNETT


contradicting (72), (74) and (75). If, on the other hand, M2 = 2 [z], so that 2 [a] 2 [z] = 2 [z] β with

                      
(76) 0 < β = 2 [a][−][z] 1 < [log][ M]

              - log 2 [,]



we have


whence



M
min 2 [x] 3 [y], 3 [w] { } 6 exp (2.2 10 [11] log(ez) log β) [.]
×



M
2 [z] β max 2 [x] 3 [y], 3 [w] | - { }| 6 exp (2.2 10 [11] log(ez) log β) [,]
×



Matching 2 [x] 3 [y] and 3 [w], this contradicts (72), (76) and Proposition 4.4.



Similarly, if min a, x, z = x and min b, y, w = y (so that M1 = 3 [w] ), we may apply Proposition
{ } { }
4.3 to 2 [a] - 3 [w] to conclude that



(77) max{3 [b] c, 2 [z] } > M - exp



�−20 log [2] (log M )




- .



If M3 = 2 [z], since 3 [b] 2 [a] γ where
|                 


0 < γ = 2 [x] 3 [y] + 2 [z] ≤ 2 [x][+1] 3 [y],



this, with (71), contradicts Proposition 4.5. If M2 = 2 [z] and 3 [b] c 2 [z], then we match 3 [b] c and 3 [w],
≥
writing 3 [w] - 3 [b] c = 3 [b] β. Using Theorem 4 with n = 3 to find a lower bound upon |2 [a] - 3 [b] β|, this
then implies a lower bound for z that, with (72), contradicts Proposition 4.4. If M2 = 2 [z] - 3 [b] c,
then we match 2 [a] and 2 [z], apply Theorem 4 with n = 3 to |2 [z] (2 [a][−][z] - 1) − 3 [w] | to derive a strong
lower bound upon 3 [b] c, match 3 [w] and 3 [b] c, and arrive at a contradiction upon combining (72) with
Proposition 4.5.

Our arguments in the remaining cases (including those where 3 [b] c  - 2 [a] ) are similar. After all
is said and done, we are thus left to handle the values of M with



(78) log M ≤ 10 [20] .

As in the previous section, we consider cases separately. By way of example, if



min a, x, z = x, min b, y, w = w, M = 3 [b] c, (M1, M2, M3) = (2 [x] 3 [y], 2 [z], 3 [w] ),
{ } { }



then (71) and (78) imply that w ≤ 42. For each choice of c, we use Maple’s “ModularLog” function
to verify that the smallest positive integer b − w for which



3 [b][−][w] c ≡ 1 (mod 2 [74] )



either does not exists or exceeds 10 [20], in each case, with the smallest value 105567241831233586666
corresponding to c = 25. It follows from (71) and (78) that x ≤ 73.



Using



3 [b][−][1] c ≤ 2 [x] 3 [y] ≤ 3 [b][+1] c,
we have
c
3 2 [x] [≤] 2 [3][x][c][,]
                                    - [≤] [3][y][−][b]



and hence for each pair (x, c), sharp bounds upon y − b and, in particular, leaves us with precisely
1924 triples (x, c, y − b) to consider. Writing



3 [b] c − 2 [x] 3 [y] = 3 [min][{][b,y][}] β,



and assuming that min{b, y} ≥ w, we thus have that 2 [min][{][a,z][}] | 3 [min][{][b,y][}−][w] β − 1. For each of the
1792 choices for β, we verify via Maple’s “ModularLog” function that, in each case



3 [min][{][b,y][}−][w] β ≡ 1 (mod 2 [81] )



implies that min{b, y} − w - 10 [20] . We thus have min{a, z} ≤ 80. We next bound max{a, z} by
considering



3 [min][{][b,y][}] β − 3 [w] ± 2 [min][{][a,z][}] (mod 2 [90] ).


EFFECTIVE S-UNIT EQUATIONS 23



For each of our



1792 × 43 × 81 × 2 = 12483072



cases, we find that necessarily max{a, z} ≤ 91. With these upper bounds in hand, it then follows
from



that, crudely, min{b, y} ≤ 56.



2 [z] - 2 [a] + 3 [w] = 3 [min][{][b,y][}] β,



To finish our analysis of this case, we simply find all solutions of equation (69) – with or without
vanishing subsums - modulo the integer

N180 = gcd(2 [180] 1, 3 [180] 1) = 439564261361225.

           -            
This is computationally fairly straightforward, especially if we first compute solutions modulo

N36 = gcd(2 [36] 1, 3 [36] 1) = 23350145.

            -             
Since our exponents satisfy max{a, b, x, y, z, w} < 180, it is a routine matter to check whether local
solutions correspond to actual solutions. In all cases, we find that solutions without vanishing
subsums have

a ≤ 21, b ≤ 10, x ≤ 18, y ≤ 10, z ≤ 21 and w ≤ 13.

The largest value of N = 2 [a] +3 [b] c with a representation as 2 [x] 3 [y] +2 [z] +3 [w] with (70) is N = 2099483.
This completes the proof of Theorem 10 for this case. The other cases proceed in a similar fashion.


7. Newman’s Conjecture : six-term equations and beyond


In light of Theorem 10, to complete the proof of Theorem 3, it suffices to consider positive
integers N for which ω(N ) ≥ 2, say

N = 2 [a][1] 3 [b][1] + 2 [c][1] + 3 [d][1] = 2 [a][2] 3 [b][2] + 2 [c][2] + 3 [d][2],


with the ai, bi, ci and di nonnegative integers for which

{2 [a][1] 3 [b][1], 2 [c][1], 3 [d][1] }̸ = {2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2] },

where the corresponding S-unit equation

2 [a][1] 3 [b][1] + 2 [c][1] + 3 [d][1]             - 2 [a][2] 3 [b][2]             - 2 [c][2]             - 3 [d][2] = 0

has no vanishing subsums. From work of Evertse [10] (see also van der Poorten and Schlickewei

[16]), this equation has at most finitely many solutions. Unfortunately, we are unable to deduce
an effective analogue of this statement. We will instead prove the following.


Theorem 11. If N is a positive integer with ω(N ) ≥ 3 and N is not special of type I, II or III,
then

(79) N ∈{274, 473, 505, 1109, 1595, 1811, 2297, 2779, 4403, 20761}.

For each of these values, we have ω(N ) = 3.


Let us proceed by assuming, then, that ω(N ) ≥ 3, so that

(80) N = 2 [a][1] 3 [b][1] + 2 [c][1] + 3 [d][1] = 2 [a][2] 3 [b][2] + 2 [c][2] + 3 [d][2] = 2 [a][3] 3 [b][3] + 2 [c][3] + 3 [d][3],


where again the ai, bi, ci and di are nonnegative integers and

{2 [a][i] 3 [b][i], 2 [c][i], 3 [d][i] }̸ = {2 [a][j] 3 [b][j], 2 [c][j], 3 [d][j] }

for i = j, and, in each case, we will suppose that there are no vanishing subsums among the three
resulting equations given by

(81) 2 [a][i] 3 [b][i] + 2 [c][i] + 3 [d][i] - 2 [a][j] 3 [b][j] - 2 [c][j] - 3 [d][j] = 0, 1 ≤ i < j ≤ 3.


24 PRAJEET BAJPAI AND MICHAEL BENNETT


Our basic goal will be to reduce one of these three equations to a five-term equation to which we
can apply Theorem 6. As before, note that, if k is a positive integer, we have

ν2(3 [k] 1) ν2(k) + 2 and ν3(2 [k] 1) ν3(k) + 1.

        - ≤         - ≤

Since we are assuming that there are no vanishing subsums, it follows from (80) that




[d][i][ −] [d][j][|] + 2 and min bi, bj, di, dj

log 2 { } ≤ [log][ |] log 3 [c][i][ −] [c][j][|]



(82) min ai, aj, ci, cj
{ } ≤ [log][ |] log 2 [d][i][ −] [d][j][|]



+ 1,
log 3



for 1 ≤ i, j ≤ 3, i = j, whereby

(83) 2 [min][{][a][i][,a][j] [,c][i][,c][j] [}] and 3 [min][{][b][i][,b][j] [,d][i][,d][j][}]
≤ [4 log] log 3 [ N] ≤ [3 log] log 2 [ N] [.]

We will, by abuse of notation, refer to the quantities



as monomials and to



2 [a][i], 3 [b][i], 2 [c][i], 3 [d][i], 1 ≤ i ≤ 3



2 [a][i] 3 [b][i], 2 [c][i], 3 [d][i], 1 ≤ i ≤ 3
as terms. From (83), it follows that four of the monomials 2 [α][1], 2 [α][2], 3 [β][1], 3 [β][2] in the set

{2 [a][i], 3 [b][i], 2 [c][i], 3 [d][i] : 1 ≤ i ≤ 3}

are small (in that their corresponding exponents are bounded by a constant multiple of log log N ).
Since the monomials 2 [α][1] and 2 [α][2] correspond to different representations of N (as do 3 [β][1] and 3 [β][2] ),
we may conclude that we either have two representations of N with two small monomials each, or
one representation with two small monomials, while the other two representations have one small
monomial each.

We will show that it is always possible to match two terms from at least one pair of equations
in (80), and thus obtain a 5-term S-unit equation that we can solve effectively, via Theorem 6.
Note that a representation of N = 2 [a][i] 3 [b][i] + 2 [c][i] + 3 [d][i] having two small monomials immediately
implies the existence of a small term with



min 2 [a][i] 3 [b][i], 2 [c][i], 3 [d][i]
{ } ≤ [4 log] log 3 [ N]




[ N] [3 log][ N]

log 3 × log 2



< 16 log [2] N.
log 2



If we have two representations of N, each with two small monomials (and hence at least one small
term each), the corresponding equation (81) can thus be rewritten as


(84) u1 + u2 + u3 + u4 + α = 0,


where the ui are 2, 3 -units and α is an integer (the sum or difference of the two small S-units)
{ }
with |α| < 16 log [2] N . Such an equation may be effectively solved through appeal to Theorem 6.

Suppose then that we have one representation of N, say N = 2 [a][1] 3 [b][1] + 2 [c][1] + 3 [d][1], with two small
monomials, and two other representations with one small monomial each. We may assume that



min{2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2], 2 [a][3] 3 [b][3], 2 [c][3], 3 [d][3] } ≥ 16 log [2] N,



or else reduce again to equation (84) with |α| < 16 log [2] N . Without loss of generality, we have



2 [a][2] and 3 [b][3]
≤ [4 log] log 3 [ N] ≤ [3 log] log 2 [ N] [.]



Note that

max{2 [a][i] 3 [b][i], 2 [c][i], 3 [d][i] } > N/3.
Since we assume that there are no vanishing subsums, the ci and di are necessarily distinct so
that, in particular, 3 [d][i] - N/3 for at most one index i and 2 [c][i] - N/3 for at most two indices which
must differ by 1. If we have either

max{2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2] } = 2 [a][2] 3 [b][2] and max{2 [a][3] 3 [b][3], 2 [c][3], 3 [d][3] } = 3 [d][3]


EFFECTIVE S-UNIT EQUATIONS 25


or

max{2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2] } = 2 [c][2] and max{2 [a][3] 3 [b][3], 2 [c][3], 3 [d][3] } ∈{2 [a][3] 3 [b][3], 2 [c][3] },

then we can match terms in equation (81) with (i, j) = (2, 3) to obtain an equation of the shape
(84) with



α =












3 [b][2] β, β = 2 [a][2] - 3 [d][3][−][b][2], |β| < [8 log] log 3 [ N] [,] [if] [2][a][2] [3][b][2][,][ 3][d][3] [> N/][3][,]
min{2 [c][2], 2 [c][3] }, if 2 [c][2], 2 [c][3] - N/3,
min{2 [c][2], 2 [a][3] }, if 2 [c][2], 2 [a][3] - N/3,
2 [a][3] β, β = 3 [b][3] - 2 [c][2][−][a][3], |β| < [3 log] log 2 [ N] [,] [if] [2][a][3] [3][b][3][,][ 2][c][2] [> N/][3][,] [b][3] [≥] [1;]



in each case, effectively solvable via Theorem 6. Otherwise, we necessarily have either



or


If



max{2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2] } ∈{2 [a][2] 3 [b][2], 3 [d][2] } and max{2 [a][3] 3 [b][3], 2 [c][3], 3 [d][3] } ∈{2 [a][3] 3 [b][3], 2 [c][3] },


max{2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2] } = 2 [c][2] and max{2 [a][3] 3 [b][3], 2 [c][3], 3 [d][3] } = 3 [d][3] .


2 [c][1] and 3 [d][1]
≤ [4 log] log 3 [ N] ≤ [3 log] log 2 [ N] [,]



then we reach an equation of the shape (84) with α = 2 [c][1] + 3 [d][1] < 8 log N . Otherwise, since the
representation N = 2 [a][1] 3 [b][1] + 2 [c][1] + 3 [d][1] has two small monomials 2 [e] and 3 [f], we can match the
term max{2 [a][1] 3 [b][1], 2 [c][1], 3 [d][1] } with either max{2 [a][2] 3 [b][2], 2 [c][2], 3 [d][2] } or max{2 [a][3] 3 [b][3], 2 [c][3], 3 [d][3] } in equation
(81) with either (i, j) = (1, 3) or (i, j) = (2, 3) to reduce to a five-term equation to which we can
apply Theorem 6.

As is apparent, to carry this argument out in a completely explicit fashion, one is led to a rather
involved case-by-case analysis. It is also by no means obvious that the bounds we achieve will be
small enough to permit us to explicitly solve the resulting equations. We will provide full details
for the case that is the most involved computationally, leading to the largest upper bounds upon
our exponents, and including all the features of our approach. Specifically, we deal with the case
where the three equations in (81) have no vanishing subsums and

(85) min{a1, a2, c1, c2} = a1, min{a2, a3, c2, c3} = a3, min{b1, b3, d1, d3} = d1,
min b2, b3, d2, d3 = b2, max 2 [a][1] 3 [b][1], 2 [c][1], 3 [d][1] = 2 [a][1] 3 [b][1], max 2 [a][3] 3 [b][3], 2 [c][3], 3 [d][3] = 2 [a][3] 3 [b][3] .
{ } { } { }

To treat (85), we begin by supposing that

(86) log N ≥ 1.4 × 10 [28] .

We consider equation (81) with (i, j) = (1, 3) and match the terms 2 [a][1] 3 [b][1] and 2 [a][3] 3 [b][3], noting that
we cannot have a1 = a3. If a1 - a3, since

min{2 [a][1] 3 [b][1], 2 [a][3] 3 [b][3] } > N/3,



necessarily b3 b1 and hence we can write
≥



2 [a][1] 3 [b][1] - 2 [a][3] 3 [b][3] = 2 [a][3] 3 [b][1][ �] 2 [a][1][−][a][3] - 3 [b][3][−][b][1] [�] = 2 [a][3] 3 [b][1] β,

then



where β ∈ Z. If β - 0, then



β < 2 [a][1][−][a][3] < [4 log][ N]



log 3 [.]



If, on the other hand, β < 0, since 2 [a][3] 3 [b][3] < 2 [a][1] 3 [b][1][+1], we have

(87) β < 3 2 [a][1][−][a][3] 2 [a][1][−][a][3] = 2 [a][1][−][a][3][+1] < [8 log][ N]
| |                    -                    - log 3 [.]


26 PRAJEET BAJPAI AND MICHAEL BENNETT


Similarly, if a3 - a1, b1 ≥ b3 and we can write 2 [a][1] 3 [b][1] - 2 [a][3] 3 [b][3] = 2 [a][1] 3 [b][3] β, where again |β| < [8 log] log 3 [ N] [.]

Equation (81) with (i, j) = (1, 3) thus becomes

(88) 2 [c][1] + 3 [d][1] + 2 [a] 3 [b] β − 2 [c][3] - 3 [d][3] = 0,

where



(89) 2 [a] [3][d][1]
≤ [4 log] log 3 [ N] [,] [≤] [3 log] log 2 [ N]




[ N] [8 log][ N]

log 2 [,] [|][β][|][ <] log 3




[8 log][ N] and 3 [b] - [N][ log 3]

log 3 12 log N [.]



Suppose that β - 0; the case with β < 0 is very similar. Then if

max{2 [c][1], 2 [a] 3 [b] β} = 2 [c][1] and max{2 [c][3], 3 [d][3] } = 2 [c][3],

the fact that d3 - d1 contradicts c1 = c3. If

max{2 [c][1], 2 [a] 3 [b] β} = 2 [c][1] and max{2 [c][3], 3 [d][3] } = 3 [d][3],



then writing



3 [d][3] 2 [a] 3 [b] β = 3 [b][ �] 3 [d][3][−][b] 2 [a][�] = 3 [b] β1,

 -  
1 < [12 log] log 3 [ N] [,] [and] [that]



we have, from (89), that 0 < β1 < [12 log] log 3 [ N]



log 3 [,] [and] [that]



2 [c][1] + 3 [d][1] 2 [c][3] 3 [b] β1 = 0,

   -    


whence 2 [c][3] β13 [b][−][d][1] 1. Appealing to Proposition 4.4, it follows that either b d1 10 [5], or that
|          -          - ≤



c3 < 17 log [2] (b d1) log(β1).
      


In the first case, from (89), we find that



< 10 [5] log 3,




log



N log 2 log 3
36 log [2] N




whence log N < 1.1 × 10 [5], contradicting (86). In the second case,



12 log N
log 3








log




c3 < 17 log [2]


and hence (88) can be rewritten as



log N
log 3




where β2 = 3 [d][1] 2 [c][3] satisfies

     


2 [c][1] + β2 3 [b] β1 = 0,
    


12 log N
log 3




.




log




17
(90) log β2 <
| | log 2 [log][2]



log N
log 3




In the other direction, we can apply Theorem 4 with n = 3 to deduce that



whereby



log |b log 3 + log β1 − c1 log 2| > −2.2 × 10 [11] log(ec1) log β1,



2 [c][1][−][1]
(91) β2 = 2 [c][1] 3 [b] β1 - 2 [c][1][−][1] b log 3 + log β1 c1 log 2 | | |       - | |       - | exp (2.2 10 [11]



From (89) and max{2 [c][1], 2 [a] 3 [b] β} = 2 [c][1], we have

log

c1                     


N log 3
12 log N
�log 2 


exp (2.2 10 [11] log(ec1) log β1) [.]
×



and hence, combining (90), (91) and 0 < β1 < [12 log] log 3 [ N] [, we find that log][ N] [<][ 3][×][10][14][, contradicting]

(86).


EFFECTIVE S-UNIT EQUATIONS 27


We may thus suppose that max{2 [c][1], 2 [a] 3 [b] β} = 2 [a] 3 [b] β. If max{2 [c][3], 3 [d][3] } = 2 [c][3], we again apply
Theorem 4 with n = 3 to deduce a lower bound upon



Specifically, from (89),



��2a3bβ − 2c3�� = 2a ��3bβ − 2c3−a�� .



log



2a3bβ 2c3 - c3 log 2 2.2 1011 log(e(c3 a)) log 8 log N
   -   - ×   - log 3

                �� ��

[c][3] [d][3] [c][1] [d][1] [c][1] [d][3]




 - log 2.




Since 2 [a] 3 [b] β − 2 [c][3] = 3 [d][3] - 2 [c][1] - 3 [d][1], it follows from (89) that max{2 [c][1], 3 [d][3] } is close in size to both
2 [a] 3 [b] β and 2 [c][3] . In particular, we can match either 2 [c][1] and 2 [c][3], or 3 [d][3] and 2 [a] 3 [b] β. To be precise, if
max{2 [c][1], 3 [d][3] } = 2 [c][1], then



where



3 2 [c][3]
0 < β3 < 


2 [c][3] 2 [c][1] = 2 [c][1][ �] 2 [c][3][−][c][1] 1 = 2 [c][1] β3,

 -  -  


.
��



2 [a] 3 [b] β 2 [c][3] [<][ 6 exp]
| - |



8 log N
2.2 10 [11] log(e(c3 a)) log
×   - log 3

- 


We thus have from (86) that


(92) log β3 < 2.21 10 [11] (log(log(N ))) [2] .
×

From



3 [d][1] + 2 [a] 3 [b] β 2 [c][1] β3 3 [d][3] = 0,
     -      


since a, d3 - d1, it follows that 3 [d][1] β3 and hence, applying Proposition 4.5 to 2 [c][1] (β3/3 [d][1] ) 1,
∥                either c1 10 [5], or we have
≤



min{b, d3} − d1 < 10 log [2] c1 log(β3/3 [d][1] ).



From (89 and (92), it follows that


(93) d3 < 10 log [2] c1 log β3 < 2.22 × 10 [12] (log(log(N ))) [4]

and hence the difference


3b−d1β 2c1−a(β3/3d1) = 2−a(3d3−d1 1)
               -               
is small. Appealing once again�� to Theorem 4 with ��n = 3, we find from



and (92), that


1
d3    log 3



(a 1) log 2 + b log 3 + log β 4.87 10 [22] log(e(c1 a)) (log(log(N ))) [2][�]
  -  - ×  



3 [d][3] - 2 [a][−][1] 3 [b] β (b d1) log 3 (c1 a) log 2 + log(3d1β/β3)
��                    -                    -                    - ��



.



Combining this with (89), (93) and 2 [c][1] < N contradicts (86).



If, on the other hand, max{2 [c][1], 3 [d][3] } = 3 [d][3], we write

2 [a] 3 [b] β 3 [d][3] = 3 [min][{][b,d][3][}] β4,
                 
and arguing as previously again, after a little work, contradict (86).


28 PRAJEET BAJPAI AND MICHAEL BENNETT


7.1. Handling smaller values of N . To treat the remaining smaller values of N, we must work
somewhat harder than in the preceding sections, employing rather more sophisticated arguments.
We may suppose that

(94) log N < 1.4 × 10 [28] .

To begin, note that, from (83), 85) and (94), we have



and



a1 95, a3 95, d1 60 and b2 60,
≤ ≤ ≤ ≤



max{2 [a][1] 3 [b][1], 2 [c][1], 3 [d][1] } = 2 [a][1] 3 [b][1] and max{2 [a][3] 3 [b][3], 2 [c][3], 3 [d][3] } = 2 [a][3] 3 [b][3] .
It follows that



2 [a][1] 3 [b][1][−][1] < 2 [a][3] 3 [b][3] < 2 [a][1] 3 [b][1][+1]



and hence, since we have no vanishing subsums, a1 = a3. We therefore have



log 2 [<] [log 2]
log 3 [(][a][1][ −] [a][3][)][ −] [1][ < b][3][ −] [b][1] log 3



log 3 [(][a][1][ −] [a][3][) + 1]



and hence, for a given pair (a1, a3), precisely two choices for b3 b1.
                          
To proceed, we will appeal to a result of Baker and Davenport, as it appears in Lemma 5 of
Dujella and Peth˝o [8] :


Proposition 7.1. Suppose that M is a positive integer, and that κ and µ are irrational real numbers . Let p/q be a convergent in the infinite simple continued fraction expansion of κ, satisfying
q - 6M, and let

ǫ = ∥µq∥− M                - ∥κq∥,
where ∥·∥ denotes the distance to the nearest integer. If ǫ > 0, and A, B are positive real numbers
with B - 1, then there is no solution to the inequality



in integers m and n with



0 < mκ − n + µ < AB [−][m],



log(Aq/ǫ)

m M.
log B ≤ ≤

For our purposes, if, say, a1 < a3 and 3 [b][1][−][b][3]  - 2 [a][3][−][a][1], from

(3 [b][1][−][b][3] 2 [a][3][−][a][1] )3 [b][3] 2 [c][3][−][a][1] = [3][d][3] [−] [2][c][1] [−] [3][d][1],

         -          - 2 [a][1]

it follows that

3 [d][3] 2 [c][1] 3 [d][1]
(95) - - - b3 log 3 + log(3 [b][1][−][b][3] 2 [a][3][−][a][1] ) (c3 a1) log 2.

2 [c][3]          -          -          
We note for future reference that if we set


p = 599362460113865624518687902158 and q = 378155609259623725703103696043,



then p/q is a convergent in the infinite simple continued fraction expansion of log(3)/ log(2). If
3 [b][1][−][b][3] 2 [a][3][−][a][1] = 1, since q - 1.4 10 [28] - b3, it follows from the theory of continued fractions

  - ×
that



|b3 log 3 − 2 [a][3][−][a][1] ) − (c3 − a1) log 2| > |q log 3 − p log 2| >



3.18 10 [30][�][−][1]
×

- 7.1 with κ



If, on [b] [−] the [b] [a] other [−][a] hand, 3 [b][1][−][b][3] - 2 [a][3][−][a][1] - 1, we apply Proposition 7.1 with κ = log 2log 3 [,] [µ] [=]



log(3 [b][1][−][b][3] −2 [a][3] [−][a][1] )



log 2 [b][3] −2 [a][3] [−][a][1] ), M = 2.02 10 [28] - loglog 2 N
×



log 2, M = 2.02 × 10 [28]     - log 2 [and] [q] [as] [above.] [We] [verify] [that] [M] [∥][qτ] [∥] [<] [0][.][0107]

and that, in each case ǫ - 0. We find further that q/ǫ < 2.77 × 10 [31], with the largest value
corresponding to a3 a1 = 68 and b1 b3 = 43. It follows from Proposition 7.1 that
        -         


b3 log 3 + log(3 [b][1][−][b][3] - 2 [a][3][−][a][1] ) − (c3 − a1) log 2 >



2.77 10 [31][�][−][1]

- ×


and hence, in all cases,


From


we therefore have


(96)



EFFECTIVE S-UNIT EQUATIONS 29


2 [c][3] < �2.77 × 10 [31][�] 3 [d][3] .

2 [c][3] + 3 [d][3] - 2 [c][1] - 3 [d][1] = (3 [b][1][−][b][3] - 2 [a][3][−][a][1] )2 [a][1] 3 [b][3],



�2.77 × 10 [31] + 1 d� 33 [d][3] b>3. (3In the worst case (when [b][1][−][b][3] - 2 [a][3][−][a][1] )2 [a][1] 3 [b][3] .



This provides a strong lower bound upon d3 b3. In the worst case (when a1 = 0 and a3 1, 3 ),
                    - ∈{ }
for example, we have d3 b3 65. We obtain similar bounds in case a1 - a3 or 3 [b][1][−][b][3] < 2 [a][3][−][a][1] .
           - ≥−
To finish, we simultaneously match the terms 2 [a][1] 3 [b][1], 2 [a][3] 3 [b][3] and 3 [d][3], write



2 [a][1] 3 [b][1]              - 2 [a][3] 3 [b][3]              - 3 [d][3] = 3 [min][{][b][1][,b][3][,d][3][}] β.

For example, if


(97) a1 < a3, d3 < b3 and 3 [b][1][−][b][3] - 2 [a][3][−][a][1],


then

β = (3 [b][1][−][b][3]             - 2 [a][3][−][a][1] )2 [a][1] 3 [b][3][−][d][3]             - 1

which, with (96), provides precisely 64134 values for β, assuming (97). Note that

(98) 3 [min][{][b][1][,b][3][,d][3][}] β + 3 [d][1] = 2 [c][3] - 2 [c][1] .

Appealing to Maple’s “ModularLog” function, we find that the congruences

3 [x] β ≡−1 (mod 2 [112] )

have, for each possible choice of β, no positive solutions x with x < 1.4 × 10 [28] . We may thus
conclude that min c1, c3 111. Finally, we consider the congruences
{ } ≤

2 [x] = 2 [min][{][c][1][,c][3][}] ± 3 [d][1] (mod 3 [71] ),

finding that we necessarily have either x ≤ 2 or x - 2.02 × 10 [28], whereby we may conclude that
max c1, c3 2, or that min b1, b3, d3 70. In either case, we conclude, after a little work, that
{ } ≤ { } ≤

(99) max a1, b1, c1, d1 < 180.
{ }

As previously, we consider the general equation


2 [a][1] 3 [b][1] + 2 [c][1] + 3 [d][1] = 2 [a][2] 3 [b][2] + 2 [c][2] + 3 [d][2]


modulo N180, finding all solutions (once again, with and without vanishing subsums). We check to
see which if any of these correspond to actual values of N with, additionally a third representation,
no corresponding vanishing subsums, and satisfying (85). It turns out that there are no such
values of N, in this case. carrying out this argument for the remaining cases completes the proof
of Theorem 11 (and hence of Theorem 3).


8. Concluding remarks


The results of Tijdeman and Wang (specifically Theorem 4 of [21]) actually deal with the more
general problem of representing rational numbers N as in (3), where now the variables a, b, c, d,
while still integers, are allowed to be negative. The arguments of the paper at hand apply also in
this more general situation, though some of the technical details are more involved.


30 PRAJEET BAJPAI AND MICHAEL BENNETT


References


[1] P. Bajpai, Effective methods for norm-Form equations, Math. Ann. To appear.

[2] P. Bajpai and Y. Bugeaud, Effective approximation to complex algebraic numbers by algebraic numbers of

bounded degree, arXiv preprint https://arxiv.org/abs/2302.05445

[3] A. Baker, Contributions to the theory of diophantine equations I. On the representation of integers by binary

forms, Philosophical Transactions of the Royal Society of London. Series A, Mathematical and Physical Sciences
263 (1968), 173–191.

[4] E. Bombieri and W. Gubler, Heights in Diophantine Geometry, New Mathematical Monographs, Cambridge

University Press, 2006.

[5] J. L. Brenner and L. L. Foster, Exponential diophantine equations, Pacific J. Math. 101 (1962), 263–301.

[6] Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres

alg´ebriques, J. Number Theory 61 (1996), 311–342.

[7] P. Corvaja and U. Zannier, Applications of Diophantine approximation to integral points and transcendence,

Vol. 212 Cambridge University Press, 2018.

[8] A. Dujella and A. Peth˝o, A generalization of a theorem of Baker and Davenport, Quart. J. Math. Oxford Ser.

(2), 49 (1998), 291–306.

[9] P. Erd˝os and R. L. Graham, Old and new problems and results in combinatorial number theory, Monographie

No. 28 de l’Enseignement Math´ematique, Kundig, Gen`eve, 1980.

[10] J.-H. Evertse, On sums of S-units and linear recurrences, Compositio Math. 53 (1984), 225–244.

[11] J.-H. Evertse and K. Gy˝ory, Unit Equations in Diophantine Number Theory, Cambridge Studies in Advanced

Mathematics, Cambridge University Press, 2015.

[12] J.-H. Evertse, K. Gy˝ory, C. L. Stewart and R. Tijdeman, S-unit equations and their applications, in : New

Advances in Transcendence Theory, ed. : A. Baker, Cambridge Univ. Press, 1988.

[13] L. Hajdu, A quantitative version of Dirichlet’s S-unit theorem in algebraic number fields, Publ. Math. Debrecen

42 (1993), 239–246.

[14] M. Laurent, Linear forms in two logarithms and interpolation determinants. II, Acta Arith. 133 (2008), 325–

348.

[15] E. Matveev, An explicit lower bound for a homogeneous rational linear form in logarithms of algebraic numbers.

II, Izv. Math. 64 (2000), 1217–1269.

[16] A. J. van der Poorten and H. P. Schlickewei, The growth condiitions for recurrence sequences, Macquarie Univ.

Math. Rep. 82- 0041, North Ryde, Australia, 1982.

[17] W. M. Schmidt, Norm form equations, Ann. of Math. (2) 96.3 (1972), 526–551.

[18] W. M. Schmidt, Diophantine approximation and Diophantine equations, Springer (1996).

[19] C. M. Skinner, On the Diophantine equation ap [x] + bq [v] = c + dp [z] q [w], J. Number Theory 35 (1990), 194–207.

[20] R. Tijdeman and Mo Deze, Exponential diophantine equations with four terms, Indag. Mathem. 3 (1992),

47–57.

[21] R. Tijdeman and L. X. Wang, Sums of products of powers of given prime numbers, Pacific J. Math. 132 (1988),

177–193.

[22] P. Vojta, Integral Points on Varieties, Dissertation, Harvard University, 1983.

[23] L. X. Wang, Four terms equations. Nederl. Akad. Wetensch. Indag. Math. 51 (1989), no. 3, 355–361.

[24] B. M. M. de Weger, Algorithms for Solving Diophantine Equations, CWI-Tract 65, Centr. Math. Comput.

Sci., Amsterdam, 1989.

[25] Kunrui Yu, P-adic logarithmic forms and group varieties I, Journal f¨ur die reine und angewandte Mathematik

502 (1998), 29–92.


Department of Mathematics, University of British Columbia, Vancouver, B.C., V6T 1Z2 Canada
Email address: prajeet@math.ubc.ca


Department of Mathematics, University of British Columbia, Vancouver, B.C., V6T 1Z2 Canada
Email address: bennett@math.ubc.ca


