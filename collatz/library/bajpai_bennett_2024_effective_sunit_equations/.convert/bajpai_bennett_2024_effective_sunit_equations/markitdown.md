| EFFECTIVE |     | S-UNIT | EQUATIONS |     | BEYOND |     | 3 TERMS | : NEWMAN’S |
| --------- | --- | ------ | --------- | --- | ------ | --- | ------- | ---------- |
CONJECTURE
PRAJEETBAJPAIANDMICHAELA.BENNETT
3202 guA 9  ]TN.htam[  1v26150.8032:viXra
Abstract. Weshowhowtoeffectivelysolve5-termS unitequationswhenthesetofprimesS
hascardinalityatmost3,andusethistoprovideanexplicitanswertoanoldquestionofD.J.
| Newmanonrepresentations |     |     | ofintegersassumsofS-units. |                 |     |     |     |     |
| ----------------------- | --- | --- | -------------------------- | --------------- | --- | --- | --- | --- |
|                         |     |     |                            | 1. Introduction |     |     |     |     |
LetK beanumberfieldandS afinitesetofplacesofK,containingtheinfiniteplacesS ∞ . We
call u an S-unit if u = 1 for all places ν of K lying outside S. A quite remarkable collection
ν
k k
ofnumbertheoreticproblems,rangingfromclassicalDiophantineequations,tothe determination
of representatives of binary forms of bounded discriminant, to monogenicity of number fields, to
questions in transcendentalnumber theory, may be reduced to that of solvingS-unit equationsof
the form
| (1) | a   | u +a u | +...+a | u =0, | gcd(a | u   | ,a u ,...,a | u )=1, |
| --- | --- | ------ | ------ | ----- | ----- | --- | ----------- | ------ |
|     | 1   | 1 2    | 2      | n n   |       | 1   | 1 2 2       | n n    |
where the a are fixed nonzero elements of a number field K and the u are S-units of K. For
|     | i   |     |     |     |     |     |     | i   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
excellentsurveysofsuchapplications,thereaderisdirectedtotheclassicpaperofEvertse,Gy˝ory,
Stewart and Tijdeman [12] and to the more recent monograph of Evertse and Gy˝ory [11]. While
many finiteness results have been established for these equations, they are in general ineffective.
In other words, for an arbitrary S-unit equation, it is often not possible, even in principle, to
| provide an upper | bound | on  | the height | of potential |     | solutions. |     |     |
| ---------------- | ----- | --- | ---------- | ------------ | --- | ---------- | --- | --- |
Essentially all effective results for S-unit equations are derived from Baker’s bounds for linear
forms in logarithms. Indeed, this method allows for an effective resolution of equation (1) in
case n = 3 (see e.g. [3] for an example where the u are units, rather than S-units). In general,
i
however, extending such results to the cases n 4 remains, in almost every situation, beyond
≥
current technology. Vojta, in his PhD thesis [22] from 1983, however, was able to effectively
solve equation (1) if n = 4 and S 3, via a pigeonhole argument (see also Skinner [19] for
| | ≤
an independent but less general result). While this is quite a strong restriction on the size of
S (in particular it only allows us to solve such equations in number fields of degree 6 and
≤
of particular signatures), this result nevertheless provided the first effective upper bounds for a
| number of Diophantine |     | problems | (see | e.g. [19], | [20], | [21] and | [23]). |     |
| --------------------- | --- | -------- | ---- | ---------- | ----- | -------- | ------ | --- |
In this paper, we extend this chain of reasoning to equation (1) with n=5, effectively solving
equation (1) in this case, again under the restriction S 3. The proof is once again based on
| | ≤
a pigeonhole argument, albeit a somewhat subtle one that fully utilizes the strength of bounds
for linear form in logarithms. Let u = (u 1 ,u 2 ,u 3 ,u 4 ,u 5 ) be a solution to (2). By applications of
bounds for linear forms in complex and p-adic logarithms,we know that at least 3 of the u must
i
be large at any given place in S – meaning that they are of comparable size to the largest term
at that place. Via the product formula (see Section 2.1), this implies that at least two terms in
Date:August11,2023.
| 2010 Mathematics | Subject              | Classification. |     | Primary11D61,Secondary                  |     |     | 11D45,11J76. |     |
| ---------------- | -------------------- | --------------- | --- | --------------------------------------- | --- | --- | ------------ | --- |
| Key words        | and phrases.         | Exponential     |     | equation,Baker’sbounds,S-unitequations. |     |     |              |     |
| Theauthors       | aresupportedbyNSERC. |                 |     |                                         |     |     |              |     |
1

| 2   |     | PRAJEETBAJPAIANDMICHAELBENNETT |     |     |     |
| --- | --- | ------------------------------ | --- | --- | --- |
any solution of large height are in fact of comparable size at every place. In particular, if u and
1
u are two such terms, we claim it is then possible to write a u +a u = au with u an S-unit,
| 2   |     |     |     |     | 1 1 2 2 |
| --- | --- | --- | --- | --- | ------- |
suchthatthenewcoefficientahassmallheightcomparedtou. Wetermthisprocedurematching.
Equation (2) then reduces to an S-unit equation with only four terms, which can be solved by
| arguing as | in [22]. Our | main result is | the following. |     |     |
| ---------- | ------------ | -------------- | -------------- | --- | --- |
Theorem 1. Let K be a number field and S a finite set of places of K containing all infinite
places, and let a ,a ,...,a be fixed non-zero elements of K. If S has at most three elements,
|     | 1 2 | 5   |     |     |     |
| --- | --- | --- | --- | --- | --- |
then there is an effectively computable upper bound on the heights of nondegenerate solutions of
the equation
| (2) |     | a u +a | u +a u  | +a u | +a u =0 |
| --- | --- | ------ | ------- | ---- | ------- |
|     |     | 1 1    | 2 2 3 3 | 4 4  | 5 5     |
when the u j are taken to be S-units. Here, we call a solution to (2) degenerate if a i u i +a j u j =0
| for some | 1 i<j | 5 (i.e. if equation | (2) has | a vanishing | subsum). |
| -------- | ----- | ------------------- | ------- | ----------- | -------- |
≤ ≤
While this result may appear to be extremely restrictive, it and the argument behind it can
actually be applied to effectively solve a variety of Diophantine problems. While analogues for
simultaneous equations have been applied by the first author [1] and by the first author and
Bugeaud [2], we will concentrate here on applications of Theorem 1 and the machinery behind
it. Specifically, we will apply our matching procedure to address a problem raised by Erdo˝s and
Grahamin[9]. LetN be apositiveintegerandwriteω(N)forthenumberofdistinctnonnegative
| integer tuples | (a,b,c,d) | such that |     |     |     |
| -------------- | --------- | --------- | --- | --- | --- |
=2a3b+2c+3d.
| (3) |     |     | N   |     |     |
| --- | --- | --- | --- | --- | --- |
Here, we call two such representations (a ,b ,c ,d ) and (a ,b ,c ,d ) distinct if
|     |     |                | 1 1 1 | 1              | 2 2 2 2 |
| --- | --- | -------------- | ----- | -------------- | ------- |
|     |     | 2a13b1,2c1,3d1 | =     | 2a23b2,2c2,3d2 | .       |
|     |     | {              | }6    | {              | }       |
An old question of D.J. Newman (see Erdo˝s and Graham, page 80 of [9]) is whether ω(N) is
absolutelybounded. Thiswassettledintheaffirmativeby Evertse,Gy˝ory,StewartandTijdeman
in [12], with their argument subsequently refined by Tijdeman and Wang [21], who proved
Theorem 2 (Tijdeman and Wang, 1988). There exists a constant N such that ω(N) 4 for all
0
≤
N >N 0 (and hence a second constant ω 0 such that ω(N)<ω 0 for all N 1).
≥
The proof of this result is, however, ineffective, in that there is no way to extract an explicit
value for N 0 or a sharpbound for ω 0 in Theorem2 fromtheir arguments. We will derive versions
| of these results | with explicit | constants.          | Specifically, | we        | will prove |
| ---------------- | ------------- | ------------------- | ------------- | --------- | ---------- |
| Theorem          | 3. Let N be   | a positive integer. | Then          |           |            |
|                  |               |                     | 4 if          | N 131082, |            |
≥
|     |     |     | 5 if | N 19700, |     |
| --- | --- | --- | ---- | -------- | --- |

≥
|     |     |     |  6 i f | N 2 | 3 1 6, |
| --- | --- | --- | --------------- | --- | ------ |
ω(N)
≥
|     |     |     | ≤ 7 i f | N 7 | 8 6, |
| --- | --- | --- | ------- | --- | ---- |
≥
|     |     |     | 8 if | N 300, |     |
| --- | --- | --- | ---- | ------ | --- |
≥

|     |     |     | 9 if | N 1. |     |
| --- | --- | --- | ---- | ---- | --- |
≥
| We have | ω(N)=9 precisely | when                           |     |     |     |
| ------- | ---------------- | ------------------------------ | --- | --- | --- |
|         |                  | N 41,83,89,113,137,161,227,299 |     |     | .   |
|         |                  | ∈{                             |     |     | }   |
The largest N with ω(N) = 5,6,7 and 8 are given by N = 131081,19699,2315 and 785, respec-
tively. There are infinitely many N with ω(N)=4, corresponding to the identities
(4) 2a+3b =2a−130+2a−1+3b =2a−2 3+2a−2+3b =2 3b−1+2a+3b−1 =233b−2+2a+3b−2.
|     |     |     | ·   |     | ·   |
| --- | --- | --- | --- | --- | --- |

|     |     |     |     | EFFECTIVE |     | S-UNIT | EQUATIONS |     |     |     |     | 3   |
| --- | --- | --- | --- | --------- | --- | ------ | --------- | --- | --- | --- | --- | --- |
The outline of this paper is the following. In Section 2, we present our primary technical tools
from the theory of linear forms in logarithms, and use them to prove a slight generalization of
Theorem1. InSection3,webrieflydiscussanalogousresultsforsimultaneousequations. Sections
4, 5, 6 and 7 are devoted to the proof of Theorem 3, containing bounds for linear forms in
two logarithms, complex and p-adic, specialized to Newman’s problem, results on 5-term S-unit
equations, a treatment of cases with vanishing subsums, and the final proof, respectively.
|           |     |                |     | 2. Five-Term |     | S-Unit      |     | Equations  |      |            |     |       |
| --------- | --- | -------------- | --- | ------------ | --- | ----------- | --- | ---------- | ---- | ---------- | --- | ----- |
| Technical |     | Preliminaries. |     |              |     |             |     |            |      |            |     |       |
| 2.1.      |     |                |     | Let          | K   | be a number |     | field with | [K : | Q] = D and | ν a | place |
(equivalence class of absolute values) of K. If ν is archimedean, corresponding to an embedding
| σ of K | in C, we | define |     |     |     |      |     |      |     |     |     |     |
| ------ | -------- | ------ | --- | --- | --- | ---- | --- | ---- | --- | --- | --- | --- |
|        |          |        |     |     |     | σ(x) | if  | K =R |     |     |     |     |
ν
|     |     |     |     |     | x ν = | |      | |   |       |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | ------ | --- | ----- | --- | --- | --- | --- |
|     |     |     |     | k   | k     | (σ(x)2 | if  | K =C, |     |     |     |     |
ν
|     |     |     |     |     |     | |   | |   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
while if ν is non-archimedean with associated rational prime p, we normalize so that
ν
k·k
|            |          |     |      |             |     | p =p−[Kν:Qp]. |     |     |     |     |     |     |
| ---------- | -------- | --- | ---- | ----------- | --- | ------------- | --- | --- | --- | --- | --- | --- |
|            |          |     |      |             | k   | k ν           |     |     |     |     |     |     |
| With these | choices, | we  | have | the product |     | formula       |     |     |     |     |     |     |
|            |          |     |      |             |     | x             | =1, |     |     |     |     |     |
ν
k k
ν
Y
valid for all non-zero x in K, where ν ranges over places corresponding to each prime ideal in
K and to each real embedding and pair of complex conjugate embeddings (for details, see for
O
| example | [4]). We | let S | denote | the | set of | archimedean |     | places of K. |     |     |     |     |
| ------- | -------- | ----- | ------ | --- | ------ | ----------- | --- | ------------ | --- | --- | --- | --- |
∞
| If x=(x | ,x  | ,...,x | ) Pn(K), |     | we define | the | Weil | height |     |     |     |     |
| ------- | --- | ------ | -------- | --- | --------- | --- | ---- | ------ | --- | --- | --- | --- |
|         | 0   | 1      | n        |     |           |     |      |        |     |     |     |     |
∈
|     |     |     | H(x)= |     | max | x   | , x | ,..., x |     |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | ------- | --- | --- | --- | --- |
|     |     |     |       |     |     | 0   | ν 1 | ν n     | ν   |     |     |     |
|     |     |     |       |     |     | {k  | k k | k k     | k } |     |     |     |
ν
Y
with associatedlogarithmic height h(x)=log(H(x)). For α K, we define the absolute logarith-
∈
| mic height | of α | via |     |     |     |     |     |     |     |     |     |     |
| ---------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
D
1
|     |     |     |     |     | log a | + logmax |     | 1, α(i) | ,   |     |     |     |
| --- | --- | --- | --- | --- | ----- | -------- | --- | ------- | --- | --- | --- | --- |
|     |     |     |     | D   | | |   |          |     | { | |}! |     |     |     |     |
i=1
X
where a is the leading coefficient of the minimal polynomial of α over Z, and the α(i) are the
| conjugates | of α. |     |     |     |     |     |     |     |     |     |     |     |
| ---------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
We will have need of bounds for linear forms in complex and p-adic logarithms; results of
| Matveev | [15] and | Yu  | [25] are | applicable | in  | the broadest |     | generality. |     |     |     |     |
| ------- | -------- | --- | -------- | ---------- | --- | ------------ | --- | ----------- | --- | --- | --- | --- |
Theorem 4 (Matveev,2000). Letα ,...,α benon-zeroelements of K and b ,...,b beintegers
|     |     |     |     |     | 1   | n   |     |     |     | 1 n |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
such that
|     |     |     |     | Λ=  | b logα | +   | +b  | logα =0. |     |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | -------- | --- | --- | --- | --- |
|     |     |     |     |     | 1      | 1   | n   | n        |     |     |     |     |
|     |     |     |     |     | |      | ··· |     | |6       |     |     |     |     |
If K R put κ =1, else put κ =2. Let B =max b ,..., b and suppose that
|         |      |     |     |     |      |         | 1      | n      |      |     |     |     |
| ------- | ---- | --- | --- | --- | ---- | ------- | ------ | ------ | ---- | --- | --- | --- |
| ⊆       |      |     |     |     |      |         | {|     | | | |} |      |     |     |     |
|         |      |     | A   | max | Dh(α | ), logα | ,0.16) | , 1    | j n. |     |     |     |
|         |      |     | j ≥ | {   |      | j |     | j |    | } ≤    | ≤    |     |     |     |
| Then we | have |     |     |     |      |         |        |        |      |     |     |     |
1
|     |     | log | Λ   | (en) | κ 30n+3n3.5D2log(eD)log(eB)A |     |     |     |     | A . |     |     |
| --- | --- | --- | --- | ---- | ---------------------------- | --- | --- | --- | --- | --- | --- | --- |
1 n
|     |     |     | | |≥−κ |     |     |     |     |     | ··· |     |     |     |
| --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 5 (Yu, 1998). Let α 1 ,...,α n be non-zero elements of K. Denote by p a prime ideal of
the ring of integers in K, lying above the rational prime p. Let b ,...,b be rational integers
|     | O K |     |     |     |     |     |     |     | 1   | n   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
such that
|     |     |     |     |     | Λ=αb1 |       | αbn | 1=0 |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | ----- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |       | 1 ··· | n − | 6   |     |     |     |     |

| 4       |     |              |      | PRAJEETBAJPAIANDMICHAELBENNETT |       |          |     |              |        |         |           |     |
| ------- | --- | ------------ | ---- | ------------------------------ | ----- | -------- | --- | ------------ | ------ | ------- | --------- | --- |
| and set | B   | max b        | ,... | b ,3                           | and A | =max     | h(α | ),logp       | . Then | we have |           |     |
|         |     |              | 1    | n                              |       | j        | j   |              |        |         |           |     |
|         |     | ≥ {|         | |    | | | }                          |       |          | {   |              | }      |         |           |     |
|         |     |              |      | 6(n+1)D                        |       | 2(n+1)   |     |              |        |         |           |     |
|         |     |              |      |                                |       |          | (pD | 1)log(e5nD)A |        |         |           |     |
|         |     | ord p (Λ)<12 |      |                                |       |          |     |              |        | 1       | A n logB. |     |
|         |     |              |      | √logp                          |       |          | −   |              |        | ···     |           |     |
|         |     |              |      | (cid:18)                       |       | (cid:19) |     |              |        |         |           |     |
We will say that a solution u=(u ,...,u ) to equation (1) has a vanishing subsum if
|     |     |     |     |        | 1   | n              |     |     |           |     |     |     |
| --- | --- | --- | --- | ------ | --- | -------------- | --- | --- | --------- | --- | --- | --- |
|     |     |     |     | a u =0 | for | some non-empty |     | I ( | 1,2,...,n |     | ,   |     |
i i
|     |     |     |     |     |     |     |     |     | {   | }   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i∈I
X
and term such solutions degenerate (in that they correspond to solutions of S-unit equations in
| fewer-than-(n |     | 1) terms). |     |     |     |     |     |     |     |     |     |     |
| ------------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
−
A final observation, important for our argument, is that Lemma 2.6 of [22] can be slightly
generalized to allow the a i to vary, provided they remain small in height relative to u. More
| precisely, | we  | have the | following | lemma. |     |     |     |     |     |     |     |     |
| ---------- | --- | -------- | --------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Lemma 2.1. Let ν S and κ 1 ,κ 2 be absolute positive constants. Suppose that
∈
|                 |     |          |     |         | u=(u     | ,u       | ,u ,u  | ,u )   |           |     |     |     |
| --------------- | --- | -------- | --- | ------- | -------- | -------- | ------ | ------ | --------- | --- | --- | --- |
|                 |     |          |     |         |          | 1        | 2 3    | 4 5    |           |     |     |     |
| is a nontrivial |     | solution | in  | S-units | to the   | equation |        |        |           |     |     |     |
|                 |     |          |     | a 1 u   | 1 +a 2 u | 2 +a 3 u | 3 +a 4 | u 4 +a | 5 u 5 =0, |     |     |     |
satisfying logh(u)>1 and such that the (possibly variable) coefficients a (1 i 5) satisfy
|     |     |     |     |     |     |       |           |     |     | i   | ≤ ≤ |     |
| --- | --- | --- | --- | --- | --- | ----- | --------- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | H(a ) | κ h(u)κ2, |     |     |     |     |     |
|     |     |     |     |     |     | i     | 1         |     |     |     |     |     |
≤
| while | the S-units | u j | (1  | j 5)  | are ordered | so     | that     |       |      |     |     |     |
| ----- | ----------- | --- | --- | ----- | ----------- | ------ | -------- | ----- | ---- | --- | --- | --- |
|       |             |     | ≤   | ≤     |             |        |          |       |      |     |     |     |
|       |             |     |     | u     | u           | u      |          | u     | u    | .   |     |     |
|       |             |     |     | k 1 k | ν ≥k 2      | k ν ≥k | 3 k ν ≥k | 4 k ν | ≥k 5 | k ν |     |     |
Then there exist positive constants c and c , depending only on S,K, κ and κ , such that
|     |     |     |     |     | 1   | 2   |     |     |     | 1   | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
e−c2log2h(u).
|     |     |     |     |     | u       | c u   |       |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------- | ----- | ----- | --- | --- | --- | --- | --- |
|     |     |     |     |     | k 3 k ν | ≥ 1 k | 1 k ν |     |     |     |     |     |
Proof. The proof is identical to that of Lemma 2.6 in [22] as the arguments using linear forms
in (complex and p-adic) logarithms go through virtually unchanged. We reproduce it here in the
| interests | of  | keeping | our exposition |     | self-contained. |     |     |     |     |     |     |     |
| --------- | --- | ------- | -------------- | --- | --------------- | --- | --- | --- | --- | --- | --- | --- |
Case 1: Suppose ν is archimedean and let be the complex absolute value with respect to
|·|
| the embedding |     | associated |     | to ν. Set |     |         |         |         |     |     |     |     |
| ------------- | --- | ---------- | --- | --------- | --- | ------- | ------- | ------- | --- | --- | --- | --- |
|               |     |            |     |           |     |         |         | −1,..., | −1  |     |     |     |
|               |     |            |     | A=max     | a   | 1 ,..., | a 5 , a | 1       | a 5 |     |     |     |
|               |     |            |     |           | {|  | | |     | | |     | |       | | | | }   |     |     |
and note that our assumption on the heights of the a implies that A h(u)c for a suitable
|          |     |            |        |              |      |       |                      | i          |     |          | ≪   |     |
| -------- | --- | ---------- | ------ | ------------ | ---- | ----- | -------------------- | ---------- | --- | -------- | --- | --- |
| constant | c.  | We have    |        |              |      |       |                      |            |     |          |     |     |
|          |     |            |        |              |      |       |                      |            | a u |          |     |     |
|          |     |            |        | 3Au          | a u  | +a u  | = a                  | u          | 1 1 | 1 .      |     |     |
|          |     |            |        | 3            | 1    | 1 2 2 |                      | 2 2        |     |          |     |     |
|          |     |            |        | | |≥|        |      |       | | |                  | | −a       | u   | −        |     |     |
|          |     |            |        |              |      |       |                      | (cid:12)   | 2 2 | (cid:12) |     |     |
|          |     |            |        |              |      |       | inequalitie(cid:12)s |            |     | (cid:12) |     |     |
| If a 1   | u 1 | 0.9a 2 u 2 | , then | we trivially | have | the   |                      | (cid:12)   |     | (cid:12) |     |     |
| |        | |≤  | | |        |        |              |      |       |                      |            |     |          |     |     |
|          |     |            |        |              |      |       |                      | (cid:12)   |     | (cid:12) |     |     |
|          |     |            |        |              | u    | A−1 u | u                    | e−clogh(u) |     |          |     |     |
|          |     |            |        |              | 3    | 1     |                      | 1          |     |          |     |     |
|          |     |            |        |              | | |≫ | | |≫| |                      | |          |     |          |     |     |
andhence concludeasdesired– afterchangingconstants,the samerelationholds ifwereplace
|·|
| by  | . If | instead | a u     | >0.9a | u , then |       |     |      |               |     |     |     |
| --- | ---- | ------- | ------- | ----- | -------- | ----- | --- | ---- | ------------- | --- | --- | --- |
| k·k | ν    |         | | 1 1 | | |     | 2 2 |    |       |     |      |               |     |     |     |
|     |      |         |         |       |          |       |     | a    | u             |     |     |     |
| (5) |      |         |         | Au    |          | A−2 u | log | 1    | 1             |     |     |     |
|     |      |         |         |       | 3        | 1     |     |      |               |     |     |     |
|     |      |         |         |       | | |≫     | |     | |·  | −a 2 | · u 2(cid:19) |     |     |     |
(cid:18)
for a fixed determination of the complex logarithm. Let w be the number of roots of unity in K,
and let ε ,...,ε generate the S-units of K modulo roots of unity. Write u /u as ζαb 1...αb n
|     | 1   | n   |     |     |     |     |     |     |     |     | 1 2 1 | r   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
for rational integers b 1 ,...,b n and a root of unity ζ. It remains to consider the linear form
|     |     | Λ=b |     | logε + | +b  | logε | +b  | (2πi/w)+log( |     | a   | /a ) |     |
| --- | --- | --- | --- | ------ | --- | ---- | --- | ------------ | --- | --- | ---- | --- |
|     |     |     | 1   | 1      | ··· | n r  | n+1 |              |     | − 1 | 2    |     |

EFFECTIVE S-UNIT EQUATIONS 5
where we can eliminate the discrepancies between log(εbi) and b logε for each 1 i n by
i i i ≤ ≤
suitably adjusting b . We now apply Theorem 4 to conclude that
n+1
Λ e−Clog(eB)An+2
| |≥
where
B =max b ,...,b , A =max Dh( a /a ), log( a /a ),0.16
1 n+1 n+2 1 2 1 2
{ } { − | − | }
and C depends on n, the degree of K and the heights of the generators of the group of S-units
(one may consult, for example, [13] to see how these heights can be bounded). We have that
B h(u /u ) h(u), and, by our assumption on the heights of the a , A logh(u). The
1 2 i n+2
≪ ≪ ≪
variousimplied constantscanbe absorbedinto the single constantC above,andso,inserting this
bound for Λ into the relation (5) derived above,
| |
u u
e−Clog2h(u)−Dlogh(u)
u
e−C′log2h(u),
3 1 1
| |≫| |· ≫| |·
which implies the same relation (although with new constants) if is replaced by .
ν
|·| k·k
Case 2: Suppose ν is non-archimedean, so satisfies the triangle inequality. We have
ν
k·k
a
u e−clogh(u) u ζαb1...αbn 1 1 ,
k 3 k ν ≫ k 1 k ν 1 r −a −
(cid:13) (cid:18) 2(cid:19) (cid:13)ν
(cid:16) (cid:17) (cid:13) (cid:13)
similar to the previous case. Note that u
1 ν
= (cid:13)u
2 ν
. By Theorem 5, we(cid:13)again have
k k k(cid:13) k (cid:13)
a
αb1...αbn ζ 1 1 e−ClogB·An+2
1 r − a − ≥
(cid:13) (cid:18) 2(cid:19) (cid:13)ν
(cid:13) (cid:13)
with B = max b
1
,..., b n(cid:13),3 and A
n+2
= max h(cid:13)( ζa
1
/a
2
),logp . Here C depends on n, the
{| | | (cid:13)| } { (cid:13)− }
degreeofK,andontherationalprimepassociatedtotheplaceν. IfB 3,thereareonlyfinitely
≤
many solutions to consider. Otherwise, we note that B h(u) and A log(h(u)) and thus
n+2
once again obtain the desired result. ≪ ≪ (cid:3)
2.2. Proof of Theorem 1. We may assume, without loss of generality, that S = 3. Let
| |
S = ν ,ν ,ν and suppose that u=(u ,u ,u ,u ,u ) is a non-trivial solution to (2). For each
1 2 3 1 2 3 4 5
{ }
1 i 3, let (u(i),u(i),u(i),u(i),u(i)) be permutations of (u ,u ,u ,u ,u ) satisfying
≤ ≤ 1 2 3 4 5 1 2 3 4 5
u(i) u(i) u(i) u(i) u(i) , 1 i 3
1 νi ≥ 2 νi ≥ 3 νi ≥ 4 νi ≥ 5 νi ≤ ≤
(cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13)
i.e. such that the(cid:13)i-th(cid:13)perm(cid:13)utati(cid:13)on list(cid:13)s the(cid:13)terms(cid:13)u
1
,(cid:13)...,u 5(cid:13)in n(cid:13)onincreasing order of size at ν
i
.
(cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13) (cid:13)
By Lemma 2.6 of [22] (i.e. by repeating the proof of Lemma 2.1 with constant bounds on the
a ), we have that
j
u (i) c u (i) h(u)−di,
3 νi ≥ i 1 νi
for positive constants c ,d , for e(cid:13)ach 1(cid:13) i (cid:13)3. (cid:13)Thus at least three terms are large at every
i i (cid:13) (cid:13) (cid:13) (cid:13)
place. Moreover, being large at al(cid:13)l thr(cid:13)ee ≤ plac ≤ es(cid:13)con(cid:13)tradicts the product formula unless solutions
are absolutely bounded (as in [22]).
Thus, in the remaining cases, at least four terms must be large at two places each, whence at
least two terms are large at the same two places. Without loss of generality, we may assume that
u and u are large at ν and ν , for some 1 j <k 5. We thus have
j k 1 2
≤ ≤
u c u(1) h(u)−d1, u c u(2) h(u)−d2
k j kν1 ≥ 1 1 ν1 k j kν2 ≥ 2 1 ν2
(cid:13) (cid:13) (cid:13) (cid:13)
u c (cid:13)u(1)(cid:13) h(u)−d1, u c (cid:13)u(2)(cid:13) h(u)−d2
k k kν1 ≥ 1(cid:13) 1 (cid:13) ν1 k k kν2 ≥ 2(cid:13) 1 (cid:13) ν2
(cid:13) (cid:13) (cid:13) (cid:13)
which in turn implies the inequ(cid:13)alitie(cid:13)s (cid:13) (cid:13)
(cid:13) (cid:13) (cid:13) (cid:13)
c h(u)−d u /u c−1 h(u)d
(6) · ≤ k
j k
k
ν1
≤ ·
c h(u)−d u /u c−1 h(u)d,
· ≤ k
j k
k
ν2
≤ ·

6 PRAJEETBAJPAIANDMICHAELBENNETT
for appropriately chosen positive constants c and d that depend only on S. Since the product
formula yields
−1
u /u = u /u u /u ,
k
j k
k
ν3
k
j k
k
ν1k j k
k
ν2
we also have
(cid:0) (cid:1)
(7) c2 h(u)−2d u /u c−2 h(u)2d
· ≤ k
j k
k
ν3
≤ ·
and thus u and u are of comparable size at each place in S.
j k
By the main theorem of Hajdu [13], it is possible to choose fundamental S-units ε ,ε of
1 2
bounded height and such that the entries of the matrix
−1
log ε log ε
A−1 = k 1 k ν1 k 2 k ν1
log ε log ε
(cid:18) k
1
k
ν2
k
2
k
ν2(cid:19)
satisfy
6d4
(8) A−1 22−s(s 1)!(s 2)! ,
ij ≤ − − logd
(cid:12) (cid:12)
where d is the degree of K ove(cid:12)(cid:0)r Q. W(cid:1) r(cid:12)ite
(cid:12) (cid:12)
u =ζ εα1εα2 and u =ζ εβ1εβ2,
j j 1 2 k k 1 2
with ζ and ζ roots of unity in K and α ,β Z. Further, set
j k ℓ ℓ
∈
γ =min α ,β and γ =min α ,β ,
1 1 1 2 2 2
{ } { }
and write
a=a ζ εα1−γ1εα2−γ2 +a ζ εβ1−γ1εβ2−γ2 and u=εγ1εγ2.
j j 1 2 k k 1 2 1 2
Since
max α γ ,β γ = α β ,
ℓ ℓ ℓ ℓ ℓ ℓ
{ − − } | − |
we have
log a log a +a + α β logmax 1, ε .
ν j k ν ℓ ℓ i ν
k k ≤ k k | − | { k k }
(cid:0) (cid:1) i X =1,2(cid:16) (cid:17)
Finally, writing v for the column vector (α β ,α β ) and w for the vector
1 1 2 2
− −
(log u /u ,log u /u ),
k
j k
k
ν1
k
j k
k
ν2
we have v =A−1w. Thus, recalling (6) and (8), we see that
log a logh(u)
ν
k k ≪
for all ν S. Here the implicit constant depends only on the number field K, the primes in S,
∈
and the heights of the a .
i
Thus,bywritinga u +a u =au,wehavereducedtoafour-termS-unitequationwithheights
1 1 2 2
of the coefficients small in terms of h(u). We may therefore move to considering equations
a u +a u +a u +a u =0
1 1 2 2 3 3 4 4
which satisfy H(a
j
) κ
1
h(u)κ2 (1 j 4) for suitably chosen absolute constants κ
1
,κ
2
.
≤ ≤ ≤
(i) (i) (i) (i)
Again, for each 1 i 3, let (u ,u ,u ,u ) be permutations of the u that list them in
≤ ≤ 1 2 3 4 j
decreasing order of size at ν . Applying Lemma 2.1 gives
i
u(i) c u(i) e−c2log3h(u),
k 3 k νi ≥ 1 k 1 k νi
foreach1 i 3,wherec andc areeffectivelycomputablepositiveconstants. Now,sincethere
1 2
≤ ≤
are only three primes in S, at least one term u does not occur as u(i) for any 1 i 3. This
j 4 ≤ ≤
term is consequently large at all three places. However the product formula implies
3 3
1= u c3 u(i) e−3c2log3h(u) =c3H(u)e−3c2log3h(u),
k j k νi ≥ 1 k 1 k νi ! 1
i=1 i=1
Y Y

|     |     |     |     | EFFECTIVE |     | S-UNIT | EQUATIONS |     |     |     | 7   |
| --- | --- | --- | --- | --------- | --- | ------ | --------- | --- | --- | --- | --- |
and hence that H(u) is absolutely bounded. This completes the proof of Theorem 1.
We remarkthatwe haveactually proventhe followingsomewhatstrongerresult(whichwill be
| of value | to us later). |     |     |     |     |     |     |     |     |     |     |
| -------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 6. Let K be a number field, S a finite set of places of K containing all infinite places,
and u = (u ,u ,u ,u ,u ) be a tuple of S-units with logh(u) > 1. Let κ and κ be positive
|           | 1           | 2 3 4 | 5        |             |     |              |           |          |      | 1 2  |     |
| --------- | ----------- | ----- | -------- | ----------- | --- | ------------ | --------- | -------- | ---- | ---- | --- |
| constants | and suppose |       | that a 1 | ,a 2 ,...,a | 5   | are non-zero |           | elements | of K | with |     |
|           |             |       |          |             | H(a | )            | κ h(u)κ2, |          |      |      |     |
|           |             |       |          |             |     | i            | 1         |          |      |      |     |
≤
| for 1 | i 5. If | S has | at most | three  | elements | and  | we   | have that |     |     |     |
| ----- | ------- | ----- | ------- | ------ | -------- | ---- | ---- | --------- | --- | --- | --- |
| ≤     | ≤       |       |         |        |          |      |      |           |     |     |     |
|       |         |       |         | a u +a | u        | +a u | +a u | +a u      | =0, |     |     |
|       |         |       |         | 1 1    | 2 2      | 3    | 3 4  | 4 5       | 5   |     |     |
where a u +a u =0 for all pairs i,j with 1 i<j 5, then there is an effectively computable
|             | i i j | j 6   |           |     |              | ≤     |           | ≤   |     |     |     |
| ----------- | ----- | ----- | --------- | --- | ------------ | ----- | --------- | --- | --- | --- | --- |
| upper bound | upon  | H(u), | depending |     | only on      | K,S,κ | and       | κ . |     |     |     |
|             |       |       |           |     |              |       | 1         | 2   |     |     |     |
|             |       |       |           | 3.  | Simultaneous |       | equations |     |     |     |     |
In Section 2, we were able to use lower bounds for linear forms in logarithms to deduce that
the three largest terms at each place must be of comparable size. For systems of simultaneous
equations, one can reduce the number of terms in each equation by Gaussian elimination and
thereby win more large terms at each place. Under suitable conditions, this again allows us to
matchunits. Wedescribethegeneralargumentbelow,whichisbasedonsimilarideasastheproof
| of Theorem | 1.      |     |        |        |           |     |         |         |         |     |     |
| ---------- | ------- | --- | ------ | ------ | --------- | --- | ------- | ------- | ------- | --- | --- |
| Suppose    | we have | a   | system | of m   | equations | in  | n units | u ,...u | , given | by  |     |
|            |         |     |        |        |           |     |         | 1       | n       |     |     |
|            |         |     | a i1   | u 1 +a | i2 u 2 +  | +a  | in u n  | , 1     | i m,    |     |     |
|            |         |     |        |        |           | ··· |         | ≤       | ≤       |     |     |
and let A = (a ) be the corresponding matrix of coefficients. Suppose also that for every place
ij
| ν S we | have |     |     |     |     |     |     |     |     |     |     |
| ------ | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i
∈
| (9) |     |     |     |          | u (i)    | c        | u (i)    | h(u)−d, |     |     |     |
| --- | --- | --- | --- | -------- | -------- | -------- | -------- | ------- | --- | --- | --- |
|     |     |     |     |          | k        |          | 1        |         |     |     |     |
|     |     |     |     |          | νi       | ≥        | νi       |         |     |     |     |
|     |     |     |     | (cid:13) | (cid:13) | (cid:13) | (cid:13) |         |     |     |     |
i.e. thatktermsarelargeateveryp(cid:13)lace.(cid:13)Wekn(cid:13)owth(cid:13)atifanS-unitusatisfiestheaboveinequality
|     |     |     |     | (cid:13) | (cid:13) | (cid:13) | (cid:13) |     |     |     |     |
| --- | --- | --- | --- | -------- | -------- | -------- | -------- | --- | --- | --- | --- |
for S 1 places, then, via the product formula, it is necessarily small at the remaining place
| |−
in S. In particular, if two S-units u and u are large at the same S 1 places, then they are
|     |     |     |     |     | 1   | 2   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| |−
| essentially | the same | size | at every | place | in  | S.  |     |     |     |     |     |
| ----------- | -------- | ---- | -------- | ----- | --- | --- | --- | --- | --- | --- | --- |
Write α for the number ofplaces in S for which u fails to be large(in the sense of (9)). From
|     | i   |     |     |     |     |     | i   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the productformula (and using Vojta’s argument), we may assume that none of the units is large
| at every | place of | S. Our | assumption |     | (9) | thus implies |     | that |     |     |     |
| -------- | -------- | ------ | ---------- | --- | --- | ------------ | --- | ---- | --- | --- | --- |
n
|     |     |     |     |     | (n  | k)S |     | α , |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i
|     |     |     |     |     |     | − | | |≥  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i=1
X
where the α are positive integers. If α =1 for at most S choices of subscript i, then it follows
|     | i   |     |     |     | i   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| |
that
|          |        |            | (n   | k)S |      | 2(n   | S )+ | S =2n | S    | .   |     |
| -------- | ------ | ---------- | ---- | --- | ---- | ----- | ---- | ----- | ---- | --- | --- |
|          |        |            |      | −   | | |≥ | −|    | |    | | |   | −| | |     |     |
| In other | words, | it follows | that | if  |      |       |      |       |      |     |     |
| (10)     |        |            |      |     | (n   | k+1)S | <2n  |       |      |     |     |
|          |        |            |      |     |      | −     | | |  |       |      |     |     |
then at least S +1 units are small at only one place each, and consequently two units u j and u ℓ
| |
(j =ℓ) are large in the sense of equation (9) at precisely the same S 1 places. Once again, by
| 6        |          |     |        |        |         |      |        |       | |   | |−  |     |
| -------- | -------- | --- | ------ | ------ | ------- | ---- | ------ | ----- | --- | --- | --- |
| the same | argument | as  | at the | end of | Section | 2,   | we can | write |     |     |     |
|          |          |     |        |        | a       | u +a | u =au  |       |     |     |     |
|          |          |     |        |        |         | j j  | ℓ ℓ    |       |     |     |     |

| 8   |     |     |     | PRAJEETBAJPAIANDMICHAELBENNETT |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- |
with u a unit and with log a logh(u) for all ν S. Thus we have succesfully reduced the
ν
|        |          |        | k      | k ≪  |      |      |     | ∈   |     |     |     |     |
| ------ | -------- | ------ | ------ | ---- | ---- | ---- | --- | --- | --- | --- | --- | --- |
| number | of units | in the | system | from | n to | n 1. |     |     |     |     |     |     |
−
Let us see how to apply this matching argument to the system A = (a ). Fix a place ν S
ij
∈
and without loss of generality assume u 1 ν u 2 ν ... u n ν . If the leftmost m columns
|     |     |     |     |     | k   | k ≥ | k k | ≥   | ≥ k | k   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
of A are linearly independent, then after row-reducing we may assume A has the form
a
11
|     |     |     |     |     |     | ... |     | ∗ . ··· ... | ∗ . |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
|     |     |     |     | A=  |     |     |     | .           | .   | ,   |     |     |
|     |     |     |     |     |    |     |     | .           | .  |     |     |     |
a
mm
|     |     |     |     |     |    |     |     | ∗ ··· | ∗  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
i.e. the leftmost m columns yield a  diagonalmatrix with each a  non-zero. In particular, so long
ii
as we have
|     |     |     | a   | u +a |        | =0  | for | some | 1 i | m,  |     |     |
| --- | --- | --- | --- | ---- | ------ | --- | --- | ---- | --- | --- | --- | --- |
|     |     |     | ii  | i    | i(m+1) |     |     |      |     |     |     |     |
|     |     |     |     |      |        | 6   |     |      | ≤   | ≤   |     |     |
then (by an application of bounds for linear forms in logarithms) at least m+2 units are large
at ν in the sense of (9). If any choice of m columns of A have rank m, then the above argument
works for all places ν S. Criterion (11) with k =m+2, then yields the matching inequality
∈
| (11) |     |     |     |     | (n  | m   | 1)S | <2n. |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
|      |     |     |     |     |     | − − | | | |      |     |     |     |     |
Thus if all the above conditions, including the matching inequality, are satisfied then we can
guarantee that at least two units can be matched with each other. Our next result describes a
situation where matching once is sufficient to guarantee that the resulting system can be solved
effectively.
Theorem 7. Let A = (a ) be an (n 4) n matrix of elements of a number field K such that
ij
|     |     |     |     |     | −   | ×   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
any n 4 columns of A are linearly independent. Let S be a set of places of K containing all
−
| infinite places | and | satisfying |     |     |     |     |     |     |     |     |     |     |
| --------------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
S <2n/3.
| |
| Then the            | solutions | in           | S-units | to the | system | of  | equations |     |     |      |     |     |
| ------------------- | --------- | ------------ | ------- | ------ | ------ | --- | --------- | --- | --- | ---- | --- | --- |
|                     |           |              | a       | u +a   | u +    | +a  | u         | 1   | i   | n 4. |     |     |
|                     |           |              | i1      | 1      | i2 2   | ··· | in n      |     | ≤ ≤ | −    |     |     |
| can be ‘effectively |           | determined’. |         |        |        |     |           |     |     |      |     |     |
Proof. Fixaplaceν andassumewithoutlossofgeneralitythat u 1 ν u 2 ν ... u n ν and
|            |     |      |     |     |     |     |     |     | k   | k ≥k | k ≥ ≥k | k   |
| ---------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | ---- | ------ | --- |
| that A has | the | form |     |     |     |     |     |     |     |      |        |     |
a
11
|     |     |     |     |     |     | ... |     | ∗ . ··· ... | ∗ . |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
|     |     |     |     | A=  |     |     |     | .           | .   | .   |     |     |
|     |     |     |     |     |    |     |     | .           | .  |     |     |     |
a
|     |     |     |     |     |    |     | mm  |       | ∗  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     | ∗ ··· |     |     |     |     |
If a u +a =0 for some 1 i m, then as above at leastn 2 units are large at ν.
| ii i | i(m+1) | 6   |     | ≤   | ≤   |     |     |     |     | −   |     |     |
| ---- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Foranyotherplaceν′ S,werearrangetheu tobeindecreasingorderofsize;correspondingly
i
∈
we must permute the columns of A to match. The leftmost n 4 columns of this new matrix are
−
again of rank n 4 (by assumption), thus can again be diagonalized. This means we can repeat
|     |     | −   | ν′  |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the argument above at any as well, and thus at least n 2 units are large at each place of S .
|     |     |     |     |     |     |     |     | −   |     |     |     | | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
The inequality S <(2/3)n is then precisely our matching inequality (11), implying two units u
|           |             | | | |     |     |     |     |     |     |     |     |     | j   |
| --------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| and u can | be matched. |     |     |     |     |     |     |     |     |     |     |     |
ℓ
We combine columns j and ℓ of A accordingly, to obtain a new column of coefficients which
now depend on u, but whose heights are ‘logarithmically bounded’ in terms of h(u). Note that
A′
any n 3 columns of contain among them at least n 4 columns of A, and thus have rank at
| −   |     |     |     |     |     |     |     | −   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
least n 4 (in particular A′ still has rank n 4). Furthermore, matching could not have created
| −        |            |       |          |             |       | −        |              |           |              |     |     |     |
| -------- | ---------- | ----- | -------- | ----------- | ----- | -------- | ------------ | --------- | ------------ | --- | --- | --- |
| a column | of zeroes, | since | any      | two columns |       | of A     | are linearly |           | independent. |     |     |     |
| Finally, | we note    | that  |          |             |       |          |              |           |              |     |     |     |
|          |            |       | (n       | 1)          | (n 4) | 2        | S =          | S <2n/3<n |              |     | 1   |     |
|          |            |       |          | − −         | −     | −        | | |          | | |       |              | −   |     |     |
|          |            |       | (cid:16) |             |       | (cid:17) |              |           |              |     |     |     |

|     |     |     |     | EFFECTIVE | S-UNIT | EQUATIONS |     | 9   |
| --- | --- | --- | --- | --------- | ------ | --------- | --- | --- |
sincen>3. Insummary,wehavethatthenewmatrixA′ satisfiesallconstraintsofTheorem2.13
of [22], with the small modification that the entries are now allowed to vary up to small height.
Vojta’s proof via linear forms in logarithms proceeds exactly the same for A′, thus showing that
| the set | of all | solutions | can be | effectively | determined. |     |     |     |
| ------- | ------ | --------- | ------ | ----------- | ----------- | --- | --- | --- |
All that is left is to consider the case where a u +a = 0 for all i – in this case the
ii i i(m+1)
columns n 3,n 2.n 1,n yield a system of n 4 equations in 4 variables. If n = 5, this is
|     | −   | −   | −   |     |     | −   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
a single equation in four S-units, and the condition S < (2/3)n implies that S 3, whence
| | | | ≤
this sub-system can also be solved effectively (following [22]). If n 2, then one can row-reduce
≥
again to leave at most 3 non-zero terms in each row and thus we are only left with 3-term S-unit
(cid:3)
| equations, | which | can | all be solved | effectively. |     |     |     |     |
| ---------- | ----- | --- | ------------- | ------------ | --- | --- | --- | --- |
One can try to apply matching to other systems of equations, under weaker constraints than
S <2n/3. Indeed,aslongastheinequality(n m 1)S <2nholds,andtherearenovanishing
| | | |     |     |     |     |     | − − | | | |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
subsums, then matching can help reduce the number of units in the resulting system. However,
wedonotingeneralhaveaguaranteethatmindependent equationsremainaftermatching–this
was a crucial ingredientin the proofof Theorem7. If, in a particular application, m independent
equationscansomehowbeguaranteedaftermatching,wenotethattheinequality(11)getsfurther
biased in our favour allowing us to match again. This process can be repeated iteratively.
To see anapplication,letξ be analgebraicnumber ofdegree 6suchthat K =Q(ξ)is Galois
≥
| and totally | complex, |     | and consider | the | norm-form | equation |       |     |
| ----------- | -------- | --- | ------------ | --- | --------- | -------- | ----- | --- |
|             |          |     |              |     |           | ξ2+x     | ξ3)=m |     |
|             |          |     | Norm         |     | (x +x     | ξ+x      |       |     |
|             |          |     |              | K/Q | 0 1       | 2        | 3     |     |
tobesolvedinrationalintegersx ,x ,x ,x . Thisnorm-formequationcanbereducedtoasystem
|     |     |     |     | 0 1 | 2 3 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
of unit equations satisfying the conditions of Theorem 7, thus in particular Theorem 7 implies
that the heights of solutions can be effectively bounded. Such equations were considered, and
effectively resolved following this argument, in [1]. Moreover, setting X = max x ,..., x , a
{| 0 | | 3 |}
| lower bound |     | of the | form |     |       |          |        |     |
| ----------- | --- | ------ | ---- | --- | ----- | -------- | ------ | --- |
|             |     |        | Norm |     | (x +x | ξ+x ξ2+x | ξ3) Xδ |     |
|             |     |        |      | K/Q | 0 1   | 2        | 3      |     |
≥
for positive effective δ is demonstrated in [2]. Note that not all systems considered in these two
papers satisfy the criteria of Theorem 7. Nevertheless, various special properties of the specific
equations in question could be gainfully exploited to allow matching to work.
We end this section by noting that there do exist systems of S-unit equations satisfying the
matchinginequality(11)thatneverthelessremainresistanttoourmethods. Forexample,onecan
| consider | the | norm-form | equation |                   |     |     |       |     |
| -------- | --- | --------- | -------- | ----------------- | --- | --- | ----- | --- |
|          |     |           |          | Norm(x+y√2+z√3+w√ |     |     | 7)=1. |     |
−
u=x+y√2+z√3+w√
Any solution to this equation arises from a unit 7 lying in the ring of
−
integers of the field K = Q(√2,√3,√ 7). Such a unit necessarily satisfies a system of 4 linear
−
equations with coefficients in K. Further, our matching inequality is also satisfied, since in this
case S consists of only the infinite places of K so S = 4 = n/2. Thus we are guaranteed to be
| |
able to matchunits, andin fact all the units canbe matched in pairsto reduce from 8 terms to 4
inonestep. However,ifwe assumew =0 thenthis matching resultsinseveralvanishingsubsums
and the rank of the system of unit equations drops from 4 to 1 after matching. The remaining
unit equation (in four units and with S =4) corresponds to the norm-form equation
| |
Norm(x+y√2+z√3)=1.
This equation appears widely in the literature (see [7], [17], [18]); its effective resolution appears
| out of | reach of | current | technology. |     |     |     |     |     |
| ------ | -------- | ------- | ----------- | --- | --- | --- | --- | --- |

10 PRAJEETBAJPAIANDMICHAELBENNETT
4. Newman’s Conjecture : preliminaries
The remainder of this paper will be devoted to proving Theorem 3. To do this, we will have
need for somewhat more specialized bounds for linear forms in logarithms than those afforded by
Theorems 4 and 5. Specifically, we will appeal to the following results. The first is a state-of-
the-art lower bound for linear forms in two complex logarithms due to Laurent (a special case of
Corollary 2 of [14]) :
Proposition 4.1. Let α and α be positive, real, multiplicatively independent algebraic numbers,
1 2
with logα and logα positive, and
1 2
D =[Q(α ,α ):Q].
1 2
Let b and b be positive integers. Define
1 2
Λ= b logα b logα .
2 2 1 1
| − |
Further, let
b b
b′ = 1 + 2 ,
DlogA DlogA
2 1
where
logα 1
i
logA max h(α ), , .
i i
≥ D D
(cid:26) (cid:27)
Here, if α is algebraic of degree d over Q, we define the absolute logarithmic height of α via
d
1
h(α)= log a + logmax 1, α(i) ,
d | | { | |}!
i=1
X
where a is the leading coefficient of the minimal polynomial of α over Z, and the α(i) are the
conjugates of α. It follows that we have
log Λ 17.9D4(max logb′+0.38,30/D,1 ) 2 logA logA .
1 2
| |≥− { }
The second is a slightly simplified version of Theorem 2 of Bugeaud-p-adic ??
Proposition 4.2. Let p be a prime, x /y and x /y be nonzero rational numbers, define g to be
1 1 2 2
the smallest positive integer with the property that both ν ((x /y )g 1) and ν ((x /y )g 1) are
p 1 1 p 2 2
− −
positive and assume that there exists a real number E such that
ν ((x /y )g 1) E >1/(p 1).
p 1 1
− ≥ −
If we define
x
b1
x
b2
1 2
Λ= ,
y − y
(cid:18) 1(cid:19) (cid:18) 2(cid:19)
where b and b are positive integers, then we have
1 2
36.1g
ν (Λ) (max logb′+log(Elogp)+0.4,6Elogp,5 ) 2 logA logA ,
p ≤ E3(logp)4 { } 1 2
if p is odd or if p=2 and ν (x /y 1) 2. If p=2 and ν (x /y 1) 1,
2 2 2 2 2 2
− ≥ − ≤
ν (Λ) 208 (max logb′+0.04,10 ) 2 logA logA .
2 1 2
≤ { }
Here
b b
b′ = 1 + 2
logA logA
2 1
and A ,A >1 are real numbers such that
1 2
logA max log x ,log y ,Elogp , i=1,2.
i i i
≥ { | | | | }

|     |     |     |     | EFFECTIVE |     | S-UNIT | EQUATIONS |     |     | 11  |
| --- | --- | --- | --- | --------- | --- | ------ | --------- | --- | --- | --- |
Forourpurposes,wewillusethesetworesultstoderiveanumberofboundsspecificallytailored
| to Newman’s | Conjecture. |     |         |         |          |           |     |      |           |     |
| ----------- | ----------- | --- | ------- | ------- | -------- | --------- | --- | ---- | --------- | --- |
| Proposition | 4.3.        | If  | α and β | are two | positive | integers, |     | with | β 2, then |     |
≥
|      |     |     | 2α            | 3β         |     | 2α,3β |                 | 20log2β |              |     |
| ---- | --- | --- | ------------- | ---------- | --- | ----- | --------------- | ------- | ------------ | --- |
| (12) |     |     |               | >max       |     |       | exp             |         | .            |     |
|      |     |     |               | −          |     | {     | }·              | −       |              |     |
|      |     |     | f(cid:12)ails | b(cid:12)e |     |       | integer(cid:0)s |         | with(cid:1)β |     |
Proof. Suppose that (12) to satisfied for α,β 2. A short calculation
|         |        |      | (cid:12) | (cid:12) |          |        |     |           | ≥   |     |
| ------- | ------ | ---- | -------- | -------- | -------- | ------ | --- | --------- | --- | --- |
| ensures | that β | 100. | We thus  | have,    | applying | Lemma? |     | of Smart, |     |     |
≥
|      |     |       |       |     | 1.1 | 2α  | 3β  |         |           |     |
| ---- | --- | ----- | ----- | --- | --- | --- | --- | ------- | --------- | --- |
| (13) |     | Λ<1.1 | 2α3−β | 1   | =   |     | −   | <1.1exp | 20log2β , |     |
2α,3β
|       |     |     |          | −   | max      | (cid:12){ | }(cid:12) |     | −               |     |
| ----- | --- | --- | -------- | --- | -------- | --------- | --------- | --- | --------------- | --- |
|       |     |     | (cid:12) |     | (cid:12) | (cid:12)  | (cid:12)  |     | (cid:0) (cid:1) |     |
| where |     |     | (cid:12) |     | (cid:12) |           |           |     |                 |     |
|       |     |     |          |     | Λ= αlog2 |           | βlog3     | .   |                 |     |
|       |     |     |          |     | |        |           | −         | |   |                 |     |
We thus have
|     |     |     |     | log3     | α   |          | 1.6     |     |     |     |
| --- | --- | --- | --- | -------- | --- | -------- | ------- | --- | --- | --- |
|     |     |     |     |          |     | <        |         |     | .   |     |
|     |     |     |     | log2     | − β | βexp     | 20log2β |     |     |     |
|     |     |     |     | (cid:12) |     | (cid:12) |         |     |     |     |
|     |     |     |     | (cid:12) |     | (cid:12) |         |     |     |     |
From this, necessarily α/β is a c(cid:12)onvergent i(cid:12)n the infin(cid:0)ite simpl(cid:1)e continued fraction expansion for
|            |     |     |         | (cid:12) |      | (cid:12) |     |     |     |     |
| ---------- | --- | --- | ------- | -------- | ---- | -------- | --- | --- | --- | --- |
| log3/log2, | say | α/β | =p /q . | Since we | have |          |     |     |     |     |
i i
|     |     |     |     | log3     |     | p i       |     | 1     |     |     |
| --- | --- | --- | --- | -------- | --- | --------- | --- | ----- | --- | --- |
|     |     |     |     |          |     | >         |     |       | ,   |     |
|     |     |     |     | log2     | −   | q         | (a  | +2)q2 |     |     |
|     |     |     |     | (cid:12) |     | i(cid:12) | i+1 |       | i   |     |
|     |     |     |     | (cid:12) |     | (cid:12)  |     |       |     |     |
where a is the (i+1)-st partial(cid:12)quotientin(cid:12)the infinite simple continued fractionexpansionfor
|            | i+1        |     |         | (cid:12)    |      | (cid:12) |     |          |     |     |
| ---------- | ---------- | --- | ------- | ----------- | ---- | -------- | --- | -------- | --- | --- |
| log3/log2, | it follows |     | that we | necessarily | have |          |     |          |     |     |
|            |            |     | a       | >0.6exp     |      | 20log2β  | β−1 | 2>10181, |     |     |
i+1
−
sinceβ 100. Aroutinecomputationthen(cid:0)impliest(cid:1)hati 10000(thelargesta withi<10000
i+1
|          | ≥         |         |     |      |     |     |     | ≥   |     |     |
| -------- | --------- | ------- | --- | ---- | --- | --- | --- | --- | --- | --- |
| is given | by a 4313 | =8228), | so  | that |     |     |     |     |     |     |
>105144.
| (14) |     |     |     | α>β |     | q 10000 |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- |
≥
| We will | apply | Proposition |      | 4.1 with |     |       |     |     |       |     |
| ------- | ----- | ----------- | ---- | -------- | --- | ----- | --- | --- | ----- | --- |
|         |       |             | b    | =α, α    | =2, | b =β, | α   | =3, | D =1, |     |
|         |       |             |      | 2        | 2   | 1     |     | 1   |       |     |
| so that | logA  | =log3,      | logA | =1, and  |     |       |     |     |       |     |
|         | 1     |             | 2    |          |     |       |     |     |       |     |
α
b′
|     |     |     |     |     | =β+ |     | <2β. |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
log3
| From (50),    | we   | thus have |       |      |                  |     |     |     |            |     |
| ------------- | ---- | --------- | ----- | ---- | ---------------- | --- | --- | --- | ---------- | --- |
|               |      |           |       |      | (1.1+logβ)2log3> |     |     |     | 19.8log2β, |     |
|               |      |           | logΛ  | 17.9 |                  |     |     |     |            |     |
|               |      |           |       | ≥−   |                  |     |     | −   |            |     |
| contradicting | (13) | and       | (50). |      |                  |     |     |     |            |     |
(cid:3)
Proposition 4.4. If γ and γ are odd integers, u>105 is an integer, and we set
|             |     |     | 1          | 2   |        |     |     |      |     |     |
| ----------- | --- | --- | ---------- | --- | ------ | --- | --- | ---- | --- | --- |
|             |     |     |            |     | γ =max | γ   | , γ | ,3 , |     |     |
|             |     |     |            |     |        |     | 1 2 |      |     |     |
|             |     |     |            |     |        | {|  | | | | | }  |     |     |
| then either | 3uγ | =γ  | or we have |     |        |     |     |      |     |     |
1 2
|     |     |     |     | ν (3uγ |     | γ )<17log2ulogγ. |     |     |     |     |
| --- | --- | --- | --- | ------ | --- | ---------------- | --- | --- | --- | --- |
|     |     |     |     | 2      | 1 − | 2                |     |     |     |     |

12 PRAJEETBAJPAIANDMICHAELBENNETT
Proof. Suppose that u>105, that
(15) ν (3uγ γ ) 17log2ulogγ
2 1 2
− ≥
and that 3uγ =γ . In case γ =3, we have
1 2
6
3uγ γ 3u 1,3u+1 1,3u 3,3u+1 3 .
1 2
| − |∈{ ± ± ± ± }
As is well-known, if
3x 1 (mod 2y),
≡
for y 2, then x 0 (mod 2y−2) and hence, in particular, if x>0,
≥ ≡
logx
(16) ν (3x 1) 2+ .
2
− ≤ log2
Further, the congruence 3x 1 (mod 2y) has no solutions for y 3. If γ =3, it follows that
≡− ≥
log(u+1)
17log2(u)log3 ν (3uγ γ ) 2+ ,
2 1 2
≤ − ≤ log2
contradicting u 2.
≥
Wemaythussupposethatγ 5. Wemaketheobservationthateitherwehaveν (3uγ γ )=
2 1 2
≥ −
1, or
(17) ν (3uγ γ )=ν 32u (γ /γ )2 1.
2 1 2 2 2 1
− − −
(cid:16) (cid:17)
We may thus apply Proposition4.2 with p=2,
x =9, y =1, x = γ , y =γ , g =1, E =3, b =u, b =2,
1 1 2 2 2 1 1 2
±
where the sign of x is chosen so that x y (mod 4). We thus have
2 2 2
≡
logA =2log3 and logA =max logγ,3log2 ,
1 2
{ }
whence
u 1
b′ = + .
max logγ,3log2 log3
{ }
If γ 5,7 ,we thus have ν (3uγ γ ) bounded above by
2 1 2
∈{ } −
72.2log3 u 1 2
max log + +log(3log2)+0.4,18log2 .
9(log2)3 3log2 log3
(cid:18) (cid:26) (cid:18) (cid:19) (cid:27)(cid:19)
Combining this with (15) and using that u>105, we find that
2
72.2log3 u 1
17log2ulogγ < log + +log(3log2)+0.4 .
9(log2)3 3log2 log3
(cid:18) (cid:18) (cid:19) (cid:19)
A short calculationreveals,in this latter case, that u<2.3 1010 if γ =5, while u 42 if γ =7,
× ≤
the latter being a contradiction.
If we suppose that γ =5 then, from u>105 and (15), necessarily
ν (3uγ γ ) 3200.
2 1 2
− ≥
This provides an immediate contradiction modulo 8, if
(γ ,γ ) (1,5), (3,5), (5, 5), (5,1), (5,3)
1 2
∈{± ± ± − ± ± }
andcontradicts(16)andtheassumptionthatu<2.3 1010,if(γ ,γ )= (5,5). Itfollows,then,
1 2
× ±
that
(γ ,γ ) (1, 5), (3, 5), (5, 1), (5, 3) .
1 2
∈{± − ± − ± − ± − }
To handle these remaining cases, note that
3x 5 (mod 240) x 205450132747(mod 238)
≡− ⇒ ≡

|     |     |     |     |     | EFFECTIVE | S-UNIT | EQUATIONS |     |     |     | 13  |
| --- | --- | --- | --- | --- | --------- | ------ | --------- | --- | --- | --- | --- |
and
|                     |     |     | 5 3x  | 1     | (mod 240) |     | x 69427774197(mod |     | 238), |     |     |
| ------------------- | --- | --- | ----- | ----- | --------- | --- | ----------------- | --- | ----- | --- | --- |
|                     |     |     | ·     | ≡−    |           | ⇒   | ≡                 |     |       |     |     |
| again contradicting |     |     | u<2.3 | 1010. |           |     |                   |     |       |     |     |
×
| It follows, |     | then, | that γ | 9 and | so we | have |     |     |     |     |     |
| ----------- | --- | ----- | ------ | ----- | ----- | ---- | --- | --- | --- | --- | --- |
≥
72.2log3
|     |     | (3uγ |      |           |      | logb′+log(3log2)+0.4,18log2 |     |     |     | 2       |     |
| --- | --- | ---- | ---- | --------- | ---- | --------------------------- | --- | --- | --- | ------- | --- |
|     | ν   |      | γ )< |           | (max |                             |     |     |     | ) logγ, |     |
|     | 2   | 1    | − 2  | 27(log2)4 |      | {                           |     |     |     | }       |     |
where now
|     |     |     |     |     |     |      | u 1  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ---- | --- | --- | --- | --- |
|     |     |     |     |     |     | b′ = | +    | .   |     |     |     |
|     |     |     |     |     |     | logγ | log3 |     |     |     |     |
If we have
|     |     |     | max | logb′+log(3log2)+0.4,18log2 |     |     |     |     | =18log2, |     |     |
| --- | --- | --- | --- | --------------------------- | --- | --- | --- | --- | -------- | --- | --- |
|     |     |     |     | {                           |     |     |     | }   |          |     |     |
then
|     |     |     |        |     | 72.2 | 12log3  |      |               |     |     |     |
| --- | --- | --- | ------ | --- | ---- | ------- | ---- | ------------- | --- | --- | --- |
|     |     |     | ν (3uγ |     | γ )< | ×       | logγ | <17log2ulogγ, |     |     |     |
|     |     |     | 2      | 1   | 2    | (log2)2 |      |               |     |     |     |
−
| since u>105. |     | If, on | the                         | other hand, |     |     |                        |     |     |     |     |
| ------------ | --- | ------ | --------------------------- | ----------- | --- | --- | ---------------------- | --- | --- | --- | --- |
|              |     | max    | logb′+log(3log2)+0.4,18log2 |             |     |     | =logb′+log(3log2)+0.4, |     |     |     |     |
|              |     |        | {                           |             |     |     | }                      |     |     |     |     |
we have
<13(log(u)+0.3)2logγ,
17log2ulogγ
| again contradicting |     |     | u>105. |     |     |     |     |     |     |     |     |
| ------------------- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:3)
Proposition 4.5. If γ and γ are integers with gcd(γ γ ,3)=1, u>105 is an integer, and we
|     |     |     | 1   | 2   |     |     | 1   | 2   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
set
|             |     |     |     |         | γ    | =max  | γ , γ ,2       | ,   |     |     |     |
| ----------- | --- | --- | --- | ------- | ---- | ----- | -------------- | --- | --- | --- | --- |
|             |     |     |     |         |      |       | 1 2            |     |     |     |     |
|             |     |     |     |         |      |       | {| | | |       | }   |     |     |     |
| then either | 2uγ | =γ  | or  | we have |      |       |                |     |     |     |     |
|             |     | 1   | 2   |         |      |       |                |     |     |     |     |
|             |     |     |     |         | (2uγ |       | )<10log2ulogγ. |     |     |     |     |
|             |     |     |     |         | ν 3  | 1 γ 2 |                |     |     |     |     |
−
| Proof. | Suppose | that | u>105, |     |     |     |     |     |     |     |     |
| ------ | ------- | ---- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
10log2ulogγ
| (18)    |     |        |     |      | ν (2uγ | γ     | )   |     |     |     |     |
| ------- | --- | ------ | --- | ---- | ------ | ----- | --- | --- | --- | --- | --- |
|         |     |        |     |      | 3      | 1 − 2 | ≥   |     |     |     |     |
| and 2uγ | =γ  | . If γ | 4,  | then |        |       |     |     |     |     |     |
|         | 1   | 2      |     |      |        |       |     |     |     |     |     |
6 ≤
|     |     |     |     | 2uγ | =2u+δ1 |     | 2δ2, |       |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | ---- | ----- | --- | --- | --- |
|     |     |     |     |     | γ      |     | δ    | 0,1,2 | .   |     |     |
|     |     |     |     |     | 1 − 2  |     | ± i  | ∈{    | }   |     |     |
If
|     |     |     |     |     |     | 2x  | 3y), |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
|     |     |     |     |     |     | 1   | (mod |     |     |     |     |
≡
| for y | 1, then | x   | 0 (mod | 2 3y−1) | and | hence, | if x>0, |     |     |     |     |
| ----- | ------- | --- | ------ | ------- | --- | ------ | ------- | --- | --- | --- | --- |
| ≥     |         | ≡   |        | ·       |     |        |         |     |     |     |     |
log(x/2)
| (19) |     |     |     |     | ν (2x | 1)  | 1+  | .   |     |     |     |
| ---- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
3
|     |     |     |     |     |     | −   | ≤ log3 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
This immediately contradicts (18) if γ 4. We may thus suppose that γ 5. We apply
|             |     |      |      |     |     | ≤     |            |       |       | ≥     |     |
| ----------- | --- | ---- | ---- | --- | --- | ----- | ---------- | ----- | ----- | ----- | --- |
| Proposition | 4.2 | with | p=3, |     |     |       |            |       |       |       |     |
|             |     | x =  | 8, y | =1, | x = | γ , y | =γ , g =1, | E =2, | b =u, | b =3, |     |
|             |     | 1    | −    | 1   | 2 − | 2 2   | 1          |       | 1     | 2     |     |
We thus have
|     |     |     | logA | =2log3 |     | and | logA =max | logγ,2log3 |     | ,   |     |
| --- | --- | --- | ---- | ------ | --- | --- | --------- | ---------- | --- | --- | --- |
|     |     |     |      | 1      |     |     | 2         | {          | }   |     |     |
whence
|     |     |     |     |     |      | u          |     | 3     |     |     |     |
| --- | --- | --- | --- | --- | ---- | ---------- | --- | ----- | --- | --- | --- |
|     |     |     |     |     | b′ = |            | +   |       | .   |     |     |
|     |     |     |     |     | max  | logγ,2log3 |     | 2log3 |     |     |     |
|     |     |     |     |     |      | {          | }   |       |     |     |     |

14 PRAJEETBAJPAIANDMICHAELBENNETT
It follows that
36.1
10log2ulogγ < (max logb′+log(2log3)+0.4,12log3 ) 2 logA .
4(log3)3 { } 2
If γ 5,7,8 ,
∈{ }
36.1
10log2ulogγ < (max logb′+log(2log3)+0.4,12log3 ) 2 ,
2(log3)2 { }
so that either u 330433 and γ =5, or u 104543 and γ =7, or we have
≤ ≤
max logb′+log(2log3)+0.4,12log3 =logb′+log(2log3)+0.4.
{ }
In the last case, we have
36.1
10log2ulogγ < (log(u+3)+0.4)2,
2(log3)2
contradicting γ 5,7,8 and u>105. Arguing as in the proof of Proposition4.4, we contradict
∈{ }
105 < u 330433 (if γ = 5) and 105 < u 104543 (if γ = 7), by checking that the smallest
≤ ≤
positive integer t for which one of
2t 5, 2t 7, 5 2t 1, 5 2t 7, 7 2t 1 or 7 2t 5
± ± · ± · ± · ± · ±
is divisible by 315 is t=509305.
If γ 10, we have
≥
36.1
10log2u< (max logb′+log(2log3)+0.4,12log3 ) 2 ,
4(log3)3 { }
whence, again from u>105, we have
36.1
10log2u< (log(u+3)+0.4)2,
4(log3)3
once more contrary to u>105.
(cid:3)
5. Newman’s Conjecture : equations with five or fewer terms
Fundamentally, Newman’s Conjecture amounts to characterizing, for small integers k 3,
≥
solutions to the equation
k
(20) u =0,
i
i=1
X
where the u are rational numbers of the shape 2α3β, for α and β integers. Any such k-tuple
i
±
corresponds to a unique k-tuple of integers (u ,...,u ) satisfying (20) with P(u ) 3,
1 k i
≤
(21) u u u u , gcd(u ,u ,...,u )=1 and u > u .
1 2 k−1 k 1 2 k 1 k
≥ ≥···≥ ≥ | |
We will term such a solution to (20) primitive. As previously, if a solution to (20) has the
property that u = 0, for each proper nonempty subset I of 1,2,...,k , we will say that
i∈I i 6 { }
such a solution has no vanishing subsums.
P
A starting point for us are the following two results.
Proposition 5.1. There are precisely 4 primitive solutions to (20) in case k =3, with P(u ) 3,
i
≤
given by
(u ,u ,u )=(2, 1, 1),(3, 1, 2),(4, 1, 3) and (9, 1, 8).
1 2 3
− − − − − − − −

EFFECTIVE S-UNIT EQUATIONS 15
Proposition5.2. There are precisely 62primitive solutions to(20) in casek =4, with P(u ) 3
i
≤
and no vanishing subsums, given by
(u ,u ,u ,u )=(3, 1, 1, 1),(3,1, 2, 2),(4, 1, 1, 2),(4,1, 2, 3),(4,2, 3, 3),
1 2 3 4
− − − − − − − − − − − −
(6, 1, 2, 3),(6, 1, 1, 4),(6,1, 3, 4),(8, 2, 3, 3),(8, 1, 3, 4),(8, 1, 1, 6),
− − − − − − − − − − − − − − − − −
(8,1, 3, 6),(9, 2, 3, 4),(9, 1, 4, 4),(9, 1, 2, 6),(9,1, 4, 6),(9,1, 2, 8),
− − − − − − − − − − − − − − −
(9,2, 3, 8),(9,3, 4, 8),(12, 1, 3, 8),(12, 1, 2, 9),(12,1, 4, 9),(16, 3, 4, 9),
− − − − − − − − − − − − − − −
(16, 1, 6, 9),(16, 1, 3, 12),(16,1, 8, 9),(16,2, 9, 9),(18, 1, 8, 9),
− − − − − − − − − − − − −
(18, 1, 1, 16),(18,1, 3, 16),(24,1, 9, 16),(27, 3, 8, 16),(27, 2, 9, 16),
− − − − − − − − − − − − −
(27, 1, 8, 18),(27, 1, 2, 24),(27,1, 12, 16),(27,1, 4, 24),(32, 2, 3, 27),
− − − − − − − − − − − − −
(32, 1, 4, 27),(32,1, 9, 24),(32,1, 6, 27),(32,3, 8, 27),(32,4, 9, 27),
− − − − − − − − − − −
(36, 1, 8, 27),(36, 1, 3, 32),(64, 1, 27, 36),(64, 1, 9, 54),(72,1, 9, 64),
− − − − − − − − − − − − − −
(81, 8, 9, 64),(81, 1, 32, 48),(81, 1, 16, 64),(81, 1, 8, 72),(81,1, 18, 64),
− − − − − − − − − − − − − −
(96,1, 16, 81),(128,1, 48, 81),(144,1, 64, 81),(256, 4, 9, 243),(256, 1, 12, 243),
− − − − − − − − − − − −
(256,3, 16, 243),(512,1, 27, 486),(512,1, 81, 432) and (729, 1, 216, 512).
− − − − − − − − −
The first of these is essentially a centuries-old result of Levi ben Gershon, while the second
collects Theorems 1, 2 and 3, and Lemma 5 of Tijdeman and Wang [21], Theorem 3 of Skinner
[19], Theorems 1–5 of Wang [23], and Theorem 3.01 of Brenner and Foster [5].
The main result of this section is the following.
Theorem 8. There are precisely 1431 primitive solutions to (20) in case k = 5, with P(u ) 3
i
≤
and no vanishing subsums. The largest value of u is
1
u =312 =531441,
1
corresponding to one of the tuples
(531441,2, 243, 6912, 524288), (531441,432, 1024, 6561, 524288)
− − − − − −
or (531441, 16, 576, 6561, 524288).
− − − −
The full list of these solutions is available at
www.math.ubc.ca/~bennett/Newman-data.
Equation (20), in case k =5, reduces to 18 families of equations of the shape
(22) 2a3b+2c+3d+1=2e3f,
(23) 2a3b+2e3f +2c+1=3d,
(24) 2a3b+2e3f +3d+1=2c,
(25) 2a+2c+3b+3d =2e3f,
(26) 2a+2e3f +3b+3d =2c,
(27) 2a+2c+2e3f +3b =3d,
(28) 2a3b+2c+3d =2e3f +1,
(29) 2a3b+2c+1=2e3f +3d,
(30) 2a3b+3d+1=2e3f +2c,
(31) 2c+3d+1=2e3f +2a3b,
(32) 2a3b+2e3f +3d =2c+1,
(33) 2a3b+2e3f +2c =3d+1,

16 PRAJEETBAJPAIANDMICHAELBENNETT
(34) 2a3b+2e3f +1=2c+3d,
(35) 2a+2c+3b =2e3f +3d,
(36) 2a+3b+3d =2e3f +2c,
(37) 2a+3b+2e3f =2c+3d,
(38) 3b+3d+2e3f =2a+2c
and
(39) 2a+2c+2e3f =3b+3d,
where, in each case, the exponents are nonnegative integers. For the final 12 families (where
there are two terms on the right-hand-side of the equation), to avoid vanishing subsums, we may
suppose that no term on the left-hand-side equals one on the right-hand-side. Theorem 8 is
an almost immediate consequence of the following (noting that primitive solutions to (20) may
correspond to several solutions to equations (22)–(39)).
Theorem 9. Equations (22)–(39) have precisely the following number of solutions without van-
ishing subsums, in tuples of nonnegative integers (a,b,c,d,e,f) .
Equation # of solutions Equation # of solutions Equation # of solutions
(22) 178 (28) 151 (34) 154
(23) 127 (29) 177 (35) 298
(24) 107 (30) 149 (36) 225
(25) 298 (31) 161 (37) 219
(26) 163 (32) 119 (38) 330
(27) 191 (33) 103 (39) 302
In all cases, we have
max a,c,e 19 and max b,d,f 12.
{ }≤ { }≤
Toprovethisresult,wetreateachoftheseequationsinturn. Wewillinfactprovidefulldetails
for equation (28) which will highlight all the main features of our arguments; analogous work for
the other equations is available for the authors on request.
Suppose that we have a solution to equation (28) in nonnegative integers (a,b,c,d,e,f) with
cd = 0 (which, in this case, is readily seen to be equivalent to the solution having no vanishing
6
subsums). Define M ,M and M such that
1 2 3
3d,2c,2a3b = M ,M ,M ,
1 2 3
{ } { }
as multisets, with M M M . Let M =2e3f and suppose that
1 2 3
≥ ≥
(40) logM >3 1010.
×
It follows that
1
M > M.
1
3
Applying Proposition 4.3 to M M ,
1
−
M +M 1>M exp 20log2(logM) ,
2 3
− · −
whence (cid:0) (cid:1)
1
(41) M > M exp 20log2(logM) .
2
2 · −
Since (cid:0) (cid:1)
2min{a,c,e} 3d 1
| −

|     |     |     |     | EFFECTIVE |     | S-UNIT | EQUATIONS |     |     | 17  |
| --- | --- | --- | --- | --------- | --- | ------ | --------- | --- | --- | --- |
and
|           |                  |     |     |     | 3min{b,d,f} |     | 2c 1, |     |     |     |
| --------- | ---------------- | --- | --- | --- | ----------- | --- | ----- | --- | --- | --- |
|           |                  |     |     |     |             | |   | −     |     |     |     |
| we deduce | the inequalities |     |     |     |             |     |       |     |     |     |
logd
| (42) |     |     |     | min | a,c,e |     | 2+   |     |     |     |
| ---- | --- | --- | --- | --- | ----- | --- | ---- | --- | --- | --- |
|      |     |     |     |     | {     | }≤  | log2 |     |     |     |
and
log(c/2)
| (43) |     |     |     | min | b,d,f | 1+  |      | .   |     |     |
| ---- | --- | --- | --- | --- | ----- | --- | ---- | --- | --- | --- |
|      |     |     |     |     | {     | }≤  | log3 |     |     |     |
Suppose first that we have one of min b,d,f =d, or min a,c,e =c, or both
|             |              |     |            |       | {    | }   |           | {   | }   |     |
| ----------- | ------------ | --- | ---------- | ----- | ---- | --- | --------- | --- | --- | --- |
| (44)        |              |     | min        | a,c,e | =a   | and | min b,d,f | =b. |     |     |
|             |              |     |            | {     | }    |     | {         | }   |     |     |
| Under these | assumptions, |     | it follows | from  | (42) | and | (43) that |     |     |     |
6log2M
| (45) |     |     |     |     | M   | <   | .   |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
3
log2log3
| Applying | Propositions | 4.4 | and | 4.5 to | the forms |     |        |       |     |     |
| -------- | ------------ | --- | --- | ------ | --------- | --- | ------ | ----- | --- | --- |
|          |              | M   | (M  | 1),    | M +(M     |     | 1) and | M +(M | 1)  |     |
|          |              |     |     | 3      | 1         | 3   |        | 2     | 3   |     |
|          |              |     | −   | −      |           | −   |        |       | −   |     |
in each case contradicts (40), (41) and (45). By way of example, if we have (44), then
6log2M
2a3b
|            |           |     |       |          |     | 6cd<     |             | ,   |        |     |
| ---------- | --------- | --- | ----- | -------- | --- | -------- | ----------- | --- | ------ | --- |
|            |           |     |       |          | ≤   |          | log2log3    |     |        |     |
| and hence, | from (40) | and | (41), | M =2a3b. |     | Applying | Proposition |     | 4.4 to |     |
3
|     |     |     |     |     | 3d+(2a3b |     | 1)  |     |     |     |
| --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- |
−
| and Proposition | 4.5 | to  |     |     |          |     |     |     |     |     |
| --------------- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- |
|                 |     |     |     |     | 2c+(2a3b |     | 1), |     |     |     |
−
we find that
|     |     |     |     |     |     | logM |     | 6log2M |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | ------ | --- | --- |
<17log2
| (46) |     |     | min | c,e |     |          | log      |          |          |     |
| ---- | --- | --- | --- | --- | --- | -------- | -------- | -------- | -------- | --- |
|      |     |     | {   | }   |     | log3     |          | log2log3 |          |     |
|      |     |     |     |     |     | (cid:18) | (cid:19) | (cid:18) | (cid:19) |     |
and
|     |     |     |     |     |     | logM |     | 6log2M |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | ------ | --- | --- |
<10log2
| (47) |     |     | min d,f |     |     |          | log      |          | ,        |     |
| ---- | --- | --- | ------- | --- | --- | -------- | -------- | -------- | -------- | --- |
|      |     |     | {       | }   |     | log2     |          | log2log3 |          |     |
|      |     |     |         |     |     | (cid:18) | (cid:19) | (cid:18) | (cid:19) |     |
contradicting M = 2e3f, min 2c,3d = M , (40) and (41). We deduce similar contradictions if
2
|     |     |     | {   | }   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
either min b,d,f =d or min a,c,e =c (and, in each case, require a rather weaker assumption
|     | { } |     | {   | }   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
than (40)).
| We may | thus suppose |     | that |       |      |       |         |           |     |     |
| ------ | ------------ | --- | ---- | ----- | ---- | ----- | ------- | --------- | --- | --- |
|        |              |     | (min | a,c,e | ,min | b,d,f | )=(e,b) | or (a,f). |     |     |
|        |              |     |      | {     | }    | {     | }       |           |     |     |
Inthese cases,wecanrewriteone ofM 2c, M 3d orM +M asMM , whereM is apositive
|     |     |     |     |     |     |     |     | 1 2 | 0 0 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | −   | −   |     |     |     |     |
rational number of small naive height. To be precise, if say min a,c,e = e and M = 2a3b, we
|             |             |      |         |         |          |      |                 | {       | } 3     |     |
| ----------- | ----------- | ---- | ------- | ------- | -------- | ---- | --------------- | ------- | ------- | --- |
| may apply   | Proposition | 4.4  | to      | either  |          |      |                 |         |         |     |
|             |             |      | (2e3f−d |         | 1)3d+1   |      | (2e             | 3d−f)3f |         |     |
|             |             |      |         |         |          | or   |                 |         | +1      |     |
|             |             |      |         | −       |          |      | −               |         |         |     |
| to conclude | from (41)   | that |         |         |          |      |                 |         |         |     |
|             |             |      |         | <17log2 |          | logM | log2+log2(logM) |         |         |     |
| (48)        |             | min  | a,c     |         |          |      |                 |         | .       |     |
|             |             |      | {       | }       |          | log3 |                 |         |         |     |
|             |             |      |         |         | (cid:18) |      | (cid:19)        |         |         |     |
|             |             |      |         |         |          |      | (cid:0)         |         | (cid:1) |     |

| 18  |     |     |     | PRAJEETBAJPAIANDMICHAELBENNETT |     |     |     |     |     |     |
| --- | --- | --- | --- | ------------------------------ | --- | --- | --- | --- | --- | --- |
Combining min 2c,3d =M with (40) and (41) implies that min a,c =a and hence, applying
2
|             |     | {   | }   |     |     |     |     | {   | }   |     |
| ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Proposition | 4.5 | to  |     |     |     |     |     |     |     |     |
2c+(2a3b
1),
−
logM
<10log2
| (49) |     |     | min | d,f |     |          | (alog2+blog3). |     |     |     |
| ---- | --- | --- | --- | --- | --- | -------- | -------------- | --- | --- | --- |
|      |     |     |     | { } |     | log2     |                |     |     |     |
|      |     |     |     |     |     | (cid:18) | (cid:19)       |     |     |     |
With(40),(41),(43)and(49),thisisagainacontradiction. Wearguesimilarlyifmin a,c,e =a
{ }
or if M =2a3b.
3 6
It remains then to handle the values of M with logM 3 1010, where we necessarily have
≤ ×
| (50) |     | max | a,c,e | <4.33 |     | 1010 and | max | b,d,f <2.74 | 1010. |     |
| ---- | --- | --- | ----- | ----- | --- | -------- | --- | ----------- | ----- | --- |
|      |     |     | {     | }     | ×   |          | {   | }           | ×     |     |
Thisrequiresareasonablyshortifsomewhatunedifyingcase-by-caseanalysis. Bywayofexample,
if, say, (min a,c,e ,min b,d,f )=(e,b) and M =3d, it follows from (42) and (43) that e 36
1
|     | {   | }   | {   | }   |     |     |     |     |     | ≤   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and b 22. Since 3d > 2e3f−1, we have either d f, so that d = f and e = 1, or we have
| ≤        |                  |        |        |                    |      |           | ≤   |     |     |     |
| -------- | ---------------- | ------ | ------ | ------------------ | ---- | --------- | --- | --- | --- | --- |
| 1 d      | f 22.            | In the | former | case,              |      |           |     |     |     |     |
| ≤ −      | ≤                |        |        |                    |      |           |     |     |     |     |
|          |                  |        |        |                    | 1+3f | =2c+2a3b, |     |     |     |     |
| so that, | from Proposition |        |        | 5.2, (a,b,c,d,e,f) |      | is one    | of  |     |     |     |
(1,0,1,1,1,1),(1,0,3,2,1,2),(1,1,2,2,1,2),(1,2,6,4,1,4),
|               |       |     | (2,1,4,3,1,3),(3,0,1,2,1,2)or |     |         |          |     | (3,1,2,3,1,3). |     |     |
| ------------- | ----- | --- | ----------------------------- | --- | ------- | -------- | --- | -------------- | --- | --- |
| In the latter | case, | 2e  | >3d−f                         | and | we have |          |     |                |     |     |
|               |       |     |                               | (2e | 3d−f)3f | =2c+2a3b |     |                |     |     |
| (51)          |       |     |                               |     |         |          |     | 1,             |     |     |
|               |       |     |                               |     | −       |          |     | −              |     |     |
so that
|     |     |     |     | (2e | 3d−f)3f |     | 1 (mod | 2a). |     |     |
| --- | --- | --- | --- | --- | ------- | --- | ------ | ---- | --- | --- |
|     |     |     |     |     | −       | ≡−  |        |      |     |     |
For each pair (e,d f) with 2e > 3d−f, 2 e 36 and 1 d f 22, we check via Maple’s
|     |     | −   |     |     |     | ≤ ≤ |     | ≤ − | ≤   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
“ModularLog” function that the smallest nonnegative solution to the congruence
|     |     |     |     | (2e | 3d−f)3f |     | 1 (mod | 248) |     |     |
| --- | --- | --- | --- | --- | ------- | --- | ------ | ---- | --- | --- |
|     |     |     |     |     | −       | ≡−  |        |      |     |     |
1010.
corresponds to e =26, d f = 1 and f = 64541949951> 2.74 From (50), it follows that
|     |     |     | −   |     |     |     |     | ×   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
e a 47. Looping over e,d f,a and b, we verify that the smallest positive f for which
| ≤ ≤ |     |     |     | −   |         |      |     |           |     |     |
| --- | --- | --- | --- | --- | ------- | ---- | --- | --------- | --- | --- |
|     |     |     |     | (2e | 3d−f)3f | 2a3b | 1   | (mod 255) |     |     |
|     |     |     |     |     | −       | ≡    | −   |           |     |     |
1010.
corresponds to e = 7, a = 35, d f = 4 and b = 2, where f = 247148451996> 2.74 We
|           |     |      |      | −        |        |      |      |     | ×   |     |
| --------- | --- | ---- | ---- | -------- | ------ | ---- | ---- | --- | --- | --- |
| thus have | e   | c 54 | and, | since 2c | 1 (mod | 3b), | b 4. |     |     |     |
We now loop ≤ ≤ over 0 b 4, 0 ≡ a 47 and 1 ≤ c 54 for which 2c 1 (mod 3b) and factor
|     |     |     | ≤   | ≤   | ≤ ≤ |     | ≤ ≤ |     | ≡   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the right-hand-side of equation (51) to find possible values for f. We then check to see if
2c+2a3b
1
− +3d−f
3f
is, for some 1 d f 22, a power of 2. In this special case, we find precisely the further
|           |      | ≤ −           | ≤   |        |     |     |     |     |     |     |
| --------- | ---- | ------------- | --- | ------ | --- | --- | --- | --- | --- | --- |
| solutions | with | (a,b,c,d,e,f) |     | one of |     |     |     |     |     |     |
(2,1,4,4,2,3),(3,0,3,2,3,1),(3,1,2,4,2,3),(3,2,6,4,3,3),(4,1,4,4,4,2),
(5,0,5,4,4,2),(6,1,10,6,3,5),(6,1,10,8,5,5),(7,1,14,8,5,6)or (7,2,6,8,5,5).
We treat the remaining cases in a similar fashion to arrive at Theorem 9; full details of our
| computations |     | are again | available |     | upon request. |     |     |     |     |     |
| ------------ | --- | --------- | --------- | --- | ------------- | --- | --- | --- | --- | --- |

|     |     |     |             |     | EFFECTIVE  |     | S-UNIT | EQUATIONS   |     |         |     | 19  |
| --- | --- | --- | ----------- | --- | ---------- | --- | ------ | ----------- | --- | ------- | --- | --- |
|     |     |     | 6. Newman’s |     | Conjecture |     |        | : vanishing |     | subsums |     |     |
For the remainder of the paper, we will always suppose that a positive integer N has the
| property | that | ω(N) | 2; i.e. |     |     |     |     |     |     |     |     |     |
| -------- | ---- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≥
|            |            |            | N           | =2a13b1               | +2c1  | +3d1      | =2a23b2          |     | +2c2     | +3d2, |        |     |
| ---------- | ---------- | ---------- | ----------- | --------------------- | ----- | --------- | ---------------- | --- | -------- | ----- | ------ | --- |
| where      | the a i ,b | i ,c i and | d i are     | nonnegative           |       | integers  | with             |     |          |       |        |     |
|            |            |            |             | 2a13b1,2c1,3d1        |       |           | = 2a23b2,2c2,3d2 |     |          | .     |        |     |
|            |            |            |             | {                     |       |           | }6 {             |     |          | }     |        |     |
| It follows | that       |            |             |                       |       |           |                  |     |          |       |        |     |
|            |            |            |             | 2a13b1                | +2c1  | +3d1      | 2a23b2           | 2c2 | 3d2      |       |        |     |
| (52)       |            |            |             |                       |       |           |                  |     |          | =0.   |        |     |
|            |            |            |             |                       |       |           | −                | −   | −        |       |        |     |
| We will    | say that   | such       | an equation |                       | has a | vanishing | subsum           |     | if       |       |        |     |
|            |            | 2a13b1     |             | 2a23b2,2c2,3d2,2a23b2 |       |           | +2c2,2a23b2      |     | +3d2,2c2 |       | +3d2 . |     |
|            |            |            | ∈{          |                       |       |           |                  |     |          |       | }      |     |
We will begin our proof of Newman’s conjecture by defining a number of families of integers N
whose corresponding S-unit equations have vanishing subsums. In these cases, we will always
be able to reduce equation (52) to situations where we can appeal to the results of the previous
section.
We will call an integer N type I special if there exist nonnegative integers a and b with N =
2a+3b. For these integers, the identities (4) guarantee that ω(N) 4, at least provide a,b 2.
|     |     |     |     |     |     |     |     |     |     | ≥   |     | ≥   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
We say that an integer N is type II special if there exist nonnegative integers a and b such that
either
| (53) |     |     |     |     | N =2a+3bc, |     | c   | 11,19 | ,   |     |     |     |
| ---- | --- | --- | --- | --- | ---------- | --- | --- | ----- | --- | --- | --- | --- |
|      |     |     |     |     |            |     | ∈{  |       | }   |     |     |     |
or
| (54)     |        |                |       |            | N =2ac+3b, |     | c          | 5,7 | .   |                 |     |     |
| -------- | ------ | -------------- | ----- | ---------- | ---------- | --- | ---------- | --- | --- | --------------- | --- | --- |
|          |        |                |       |            |            |     |            | ∈{  | }   |                 |     |     |
| In these | cases, | the identities |       |            |            |     |            |     |     |                 |     |     |
|          | 2a+3b  | 11=2           |       | 3b+2a+3b+2 |            | =23 | 3b+2a+3b+1 |     | =25 | 3b−1+2a+3b−1,   |     |     |
|          |        | ·              | ·     |            |            |     | ·          |     |     | ·               |     |     |
|          | 2a+3b  | 19=24          |       | 3b+2a+3b+1 |            | =2  | 3b+2+2a+3b |     | =29 | 3b−3+2a+3b−3,   |     |     |
|          |        | ·              |       | ·          |            |     | ·          |     |     | ·               |     |     |
|          | 2a     | 5+3b           | =2a+2 | 30+2a+3b   |            | =2a | 3+2a+1+3b  |     |     | =2a−132+2a−1+3b |     |     |
|          |        | ·              |       | ·          |            |     | ·          |     |     |                 |     |     |
and
|        | 2a        | 7+3b | =2a+1     | 31+2a+3b |      | =2a   | 3+2a+2+3b    |     |        | =2a−233+2a−2+3b |     |     |
| ------ | --------- | ---- | --------- | -------- | ---- | ----- | ------------ | --- | ------ | --------------- | --- | --- |
|        |           | ·    |           | ·        |      |       | ·            |     |        |                 |     |     |
| ensure | that ω(N) | 3    | for these | N,       | if a | and b | are suitably |     | large. |                 |     |     |
≥
Finally, call an integer N type III special if there exist nonnegative integers a and b with
| (55) |     | N   | =2a+3bc, |            | c   | 5,7,13,17,25,35,43,73,97,145,259   |       |     |     |     | ,   |     |
| ---- | --- | --- | -------- | ---------- | --- | ---------------------------------- | ----- | --- | --- | --- | --- | --- |
|      |     |     |          |            | ∈{  |                                    |       |     |     |     | }   |     |
| (56) |     | N   | =2ac+3b, |            | c   | 11,13,17,19,25,35,41,73,97,145,259 |       |     |     |     | ,   |     |
|      |     |     |          |            | ∈{  |                                    |       |     |     |     | }   |     |
| (57) |     |     |          | N =2a3b+c, |     |                                    | b 1,2 | , c | 3,9 | ,   |     |     |
|      |     |     |          |            |     |                                    | ∈{    | }   | ∈{  | }   |     |     |
| (58) |     |     |          | N =2a3b+c, |     |                                    | a 1,2 | , c | 2,4 | ,   |     |     |
|      |     |     |          |            |     |                                    | ∈{    | }   | ∈{  | }   |     |     |
or
| (59) |      |           |              | N =2a3b+c, |        |            | c 5,11,17,35,259 |     |     | .   |     |     |
| ---- | ---- | --------- | ------------ | ---------- | ------ | ---------- | ---------------- | --- | --- | --- | --- | --- |
|      |      |           |              |            |        |            | ∈{               |     |     | }   |     |     |
| The  | main | result of | this section |            | is the | following. |                  |     |     |     |     |     |

20 PRAJEETBAJPAIANDMICHAELBENNETT
Theorem10. IfN isapositiveintegerwithω(N) 2andthereexisttwodistinctrepresentations
≥
of N such that the corresponding equation (52) has a vanishing subsum, then N is special of type
I, II or III.
IfN is typeI special, wehave ω(N) 9for all N, ω(N) 4for all N 131082and ω(N)=4,
≤ ≤ ≥
provided N = 2a+3b with min a,b 2. The largest type I special N with ω(N)=5,6,7,8 and
{ }≥
9 are 131081,19699,2315,283and 137, respectively.
If N is type II special, then ω(N) 9 for all N, ω(N) 3 for all N 532308 and ω(N)= 3
≤ ≤ ≥
for all N 532308 satisfying the additional constraints
≥
a 1 if c=5, a 2 if c=7, b 1 if c=11 or b 3 if c=19.
≥ ≥ ≥ ≥
The largest type II special N with ω(N)=4,5,6,7,8 and 9 are 532307,20483,6665,2267,785and
299, respectively.
If N is type III special, then ω(N) 9 for all N and ω(N) 2 for all N 76546076. The
≤ ≤ ≥
largest type III special N with ω(N) = 3,4,5,6,7,8 and 9 are 76546075, 4784137, 20995, 19699,
2267, 785 and 299, respectively.
To begin the proof of Theorem 10, observe that if equation (52) has a vanishing subsum, then
one of the following occurs :
(60) 2a13b1 +2c1 2a23b2 =0, 3d1 2c2 3d2 =0,
− − −
(61) 2a13b1 +2c1 2c2 =0, 3d1 2a23b2 3d2 =0,
− − −
(62) 2a13b1 +2c1 3d2 =0, 3d1 2a23b2 2c2 =0,
− − −
(63) 2a13b1 +3d1 2a23b2 =0, 2c1 2c2 3d2 =0,
− − −
(64) 2a13b1 +3d1 2c2 =0, 2c1 2a23b2 3d2 =0,
− − −
(65) 2c1 +3d1 2a23b2 =0, 2a13b1 2c2 3d2 =0,
− − −
(66) 2a13b1 2a23b2 =0, 2c1 +3d1 2c2 3d2 =0,
− − −
(67) 2c1 2c2 =0, 2a13b1 +3d1 2a23b2 3d2 =0,
− − −
(68) 3d1 3d2 =0, 2a13b1 +2c1 2a23b2 2c2 =0.
− − −
We consider each of these pairs of equations in turn; this argument is carried out in Tijdeman
and Wang, essentially by reducing the problem to Propositions 5.1 and 5.2. We will need to be
somewhat more explicit and to appeal additionally to Theorem 9.
In case (60), necessarily d =0 and hence, from Propositions 5.1 and 5.2,
2
(d ,c ,d )=(1,1,0) or (2,3,0),
1 2 2
and (a ,b ,c ,a ,b ) is one of
1 1 1 2 2
(a ,0,a ,a +1,0),(a ,1,a ,a +2,0),(a ,0,a 1,a 1,1),
1 1 1 1 1 1 1 1 1
− −
(a ,0,a 3,a 3,2),(a ,0,a +1,a ,1),(a ,0,a +3,a ,2).
1 1 1 1 1 1 1 1 1
− −
We thus have, in each case, that either N is type I special or that (57) is satisfied, so that N is
type III special.
Arguing similarly, we find that in case (61), N is necessarily type I special. In cases (62), (64)
and (65), we have N 18, while, in cases (63), (66), (67) and (68), N is either type I special, or
≤
we have equations (58), (59), either (53) or (55), and either (54) or (56), respectively.
If N is type I special, or if equations (57) or (58) are satisfied, then we can appeal to Theorem
9 to solve the equation
N =2x3y+2z+3w

|     |     |     |     | EFFECTIVE |     | S-UNIT | EQUATIONS |     |     |     | 21  |
| --- | --- | --- | --- | --------- | --- | ------ | --------- | --- | --- | --- | --- |
without vanishing subsums; Theorem 10 is immediate in these cases. To handle the remaining
possibilities, we argue as in the proof of Theorem 9. By way of example, consider the equation
(69) N =2a+3bc=2x3y+2z+3w, c 5,7,11,13,17,19,25,35,43,73,97,145,259 ,
|          |        |      |             |                                  |        | ∈{  |             |     |        | }   |     |
| -------- | ------ | ---- | ----------- | -------------------------------- | ------ | --- | ----------- | --- | ------ | --- | --- |
| where we | assume | that |             |                                  |        |     |             |     |        |     |     |
| (70)     |        |      | 2a          | 2x3y,2z,3w,2x3y+2z,2x3y+3w,2z+3w |        |     |             |     |        | .   |     |
|          |        |      | 6∈{         |                                  |        |     |             |     |        | }   |     |
| We have  | that   |      |             |                                  |        |     |             |     |        |     |     |
| (71)     |        |      | 2min{a,x,z} |                                  | 3bc 3w | and | 3min{b,y,w} |     | 2a 2z. |     |     |
|          |        |      |             | |                                | −      |     |             |     | | −    |     |     |
Write
|               |      | M   | =max | 2a,3bc | and     | 2x3y,2z,3w |      | =           | M ,M | ,M , |     |
| ------------- | ---- | --- | ---- | ------ | ------- | ---------- | ---- | ----------- | ---- | ---- | --- |
|               |      |     |      | {      | }       | {          |      | } {         | 1 2  | 3 }  |     |
| as multisets, | with | M   | M    | M .    | Suppose | initially  | that | M satisfies |      |      |     |
|               |      | 1   | ≥ 2  | ≥ 3    |         |            |      |             |      |      |     |
| (72)          |      |     |      |        | logM    | >1020.     |      |             |      |      |     |
LetusassumefirstthatM =2a. ThenwemayapplyProposition4.3toM M =M +M 3bc
|             |      |     |     |     |     |     |     |     |     | − 1 2 | 3 − |
| ----------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
| to conclude | that |     |     |     |     |     |     |     |     |       |     |
M
| (73) |     |     | max | M ,3bc | >   | exp | 20log2(logM) |     | .   |     |     |
| ---- | --- | --- | --- | ------ | --- | --- | ------------ | --- | --- | --- | --- |
2
|              |     |           |     | {    | }      | 3 · | −       |     |         |     |     |
| ------------ | --- | --------- | --- | ---- | ------ | --- | ------- | --- | ------- | --- | --- |
| If, further, | M   | =2z, then | z   | =a 1 | and so |     | (cid:0) |     | (cid:1) |     |     |
1
−
2a−1+3bc=2x3y+3w,
whereby min b,y,w = 0. Writing in each case c = 2α+3β, for α and β nonnegative integers,
{ }
with
(α,β) (2,0),(2,1),(1,2),(2,3),(4,0),(4,1),(4,2),(3,3),(4,3),(6,2),(4,4),(6,4),(4,5) ,
|     | ∈{  |     |     |     |     |     |     |     |     |     | }   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
we thus obtain one of equations (28), (35) or (37) and can once again appeal to Theorem 9 to
| conclude | that N | 16481. |     |     |     |     |     |     |     |     |     |
| -------- | ------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≤
We may thus suppose that M 2x3y,3w . If min a,x,z =x and min b,y,w =b, then we
|     |     |     |     | 1 ∈{ |     | }   | {   | }   |     | { } |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
match 2x3y and 3w, if M = 2z, or 2a and 2z (if M = 2z), writing 2x3y +3w = 3min{y,w}β or
|     |     |     | 3   |     |     |     | 2   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2a 2z =2zβ, respectively. In the first case, from (71), (72), (73) and Proposition 4.4,
−
|      |     |     | <217(loglogM)2log259 |     |     |     | e(loglogM)2 |     | <e67(loglogM)2 |     |     |
| ---- | --- | --- | -------------------- | --- | --- | --- | ----------- | --- | -------------- | --- | --- |
| (74) |     | 0<β |                      |     |     | 1+3 |             |     |                | .   |     |
·
|          |          |         |     |           |         | (cid:16) |      | (cid:17)             |     |     |     |
| -------- | -------- | ------- | --- | --------- | ------- | -------- | ---- | -------------------- | --- | --- | --- |
| But then | applying | Theorem |     | 4 with    | n=3, we | find     | that |                      |     |     |     |
|          |          | log min | y,w | log3+logβ |         | alog2    | >    | 2.2 1011log(ea)logβ, |     |     |     |
|          |          | |       | {   | }         | −       |          | | −  | ×                    |     |     |     |
and so, since
|            |      | 2a       | 3min{y,w}β |          | >2a−1 |         |           |     |       |     |     |
| ---------- | ---- | -------- | ---------- | -------- | ----- | ------- | --------- | --- | ----- | --- | --- |
|            |      |          |            |          |       | min y,w | log3+logβ |     | alog2 | ,   |     |
|            |      |          | −          |          |       | | {     | }         |     | −     | |   |     |
| it follows | that | (cid:12) |            | (cid:12) |       |         |           |     |       |     |     |
|            |      | (cid:12) |            | (cid:12) |       |         |           |     |       |     |     |
|            |      | (cid:12) |            | (cid:12) |       | 2a−1    |           |     |       |     |     |
2z
|     |     |     |     | >   |         |                  |     |     | .   |     |     |
| --- | --- | --- | --- | --- | ------- | ---------------- | --- | --- | --- | --- | --- |
|     |     |     |     |     | exp(2.2 | 1011log(ea)logβ) |     |     |     |     |     |
×
Thus
1011log(ea)logβ
2.2
| (75) |     |     | z   | >a 1 | ×   |      |     | >0.9a. |     |     |     |
| ---- | --- | --- | --- | ---- | --- | ---- | --- | ------ | --- | --- | --- |
|      |     |     |     | −    | −   | log2 |     |        |     |     |     |
where the last inequality is a consequence of (72) and (74). Applying Proposition 4.4 to
|     |     |     |     |     | 3min{y,w}−bβ |     | c,  |     |     |     |     |
| --- | --- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- |
−
| it follows | that |     |     |     |             |     |            |     |     |     |     |
| ---------- | ---- | --- | --- | --- | ----------- | --- | ---------- | --- | --- | --- | --- |
|            |      |     |     | z   | <17log2(min |     | y,w )logβ, |     |     |     |     |
{ }

| 22  |     |     |     |     | PRAJEETBAJPAIANDMICHAELBENNETT |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------------------------------ | --- | --- | --- | --- | --- | --- |
contradicting (72), (74) and (75). If, on the other hand, M =2z, so that 2a 2z =2zβ with
2
−
logM
=2a−z
| (76) |     |     |     |     |     | 0<β | 1<  | ,   |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
− log2
we have
M
|     |     |     |     | 2zβ max | 2x3y,3w | >           |     |                  |     | ,   |     |
| --- | --- | --- | --- | ------- | ------- | ----------- | --- | ---------------- | --- | --- | --- |
|     |     |     |     | | −     | {       | }| 6exp(2.2 |     | 1011log(ez)logβ) |     |     |     |
×
whence
M
2x3y,3w
|          |     |      |     | min  |             | >          |     |                  |      | .   |     |
| -------- | --- | ---- | --- | ---- | ----------- | ---------- | --- | ---------------- | ---- | --- | --- |
|          |     |      |     | {    |             | } 6exp(2.2 |     | 1011log(ez)logβ) |      |     |     |
|          |     | 2x3y |     | 3w,  |             |            | ×   |                  |      |     |     |
| Matching |     |      | and | this | contradicts | (72), (76) | and | Proposition      | 4.4. |     |     |
Similarly,ifmin a,x,z =xandmin b,y,w =y(sothatM =3w),wemayapplyProposition
1
|     | 2a  | 3w  | {           | }    |     | {   | }   |     |     |     |     |
| --- | --- | --- | ----------- | ---- | --- | --- | --- | --- | --- | --- | --- |
| 4.3 | to  |     | to conclude | that |     |     |     |     |     |     |     |
−
|      |        |       |     |      | 3bc,2z |          |         | 20log2(logM) |         |     |     |
| ---- | ------ | ----- | --- | ---- | ------ | -------- | ------- | ------------ | ------- | --- | --- |
| (77) |        |       |     | max  |        | >M       | exp     |              | .       |     |     |
|      |        |       |     |      | {      | } ·      | −       |              |         |     |     |
| If   | M =2z, | since | 3b  | 2a γ | where  |          |         |              |         |     |     |
|      | 3      |       |     |      |        |          | (cid:0) |              | (cid:1) |     |     |
|      |        |       |     | | −  |        |          |         |              |         |     |     |
|      |        |       |     |      |        | =2x3y+2z |         | 2x+13y,      |         |     |     |
0<γ
≤
this, with (71), contradicts Proposition4.5. If M =2z and 3bc 2z, then we match 3bc and 3w,
|     |     |     |     |     |     |     | 2   |     | ≥   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
writing 3w 3bc=3bβ. Using Theorem 4 with n=3 to find a lower bound upon 2a 3bβ , this
|     |     | −   |     |     |     |     |     |     |     | |   | − 2z | 3bc, |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- |
then implies a lower bound for z that, with (72), contradicts Proposition 4.4. If M 2 = >
then we match 2a and 2z, apply Theorem 4 with n =3 to 2z(2a−z 1) 3w to derive a strong
|     |     |     |     |     |     |     |     | |   | −   | − | |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
lowerbound upon3bc, match3w and3bc, andarriveata contradictionuponcombining (72) with
| Proposition |     | 4.5. |     |     |     |     |     |     |     |     |     |
| ----------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Our arguments in the remaining cases (including those where 3bc > 2a) are similar. After all
| is  | said and | done, | we  | are thus | left to | handle the | values | of M with |     |     |     |
| --- | -------- | ----- | --- | -------- | ------- | ---------- | ------ | --------- | --- | --- | --- |
1020.
| (78) |     |     |     |     |     | logM |     |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
≤
As in the previous section, we consider cases separately. By way of example, if
|     |     | min | a,x,z | =x, min | b,y,w | =w, | M =3bc, | (M ,M | ,M )=(2x3y,2z,3w), |     |     |
| --- | --- | --- | ----- | ------- | ----- | --- | ------- | ----- | ------------------ | --- | --- |
|     |     |     |       |         |       |     |         | 1     | 2 3                |     |     |
|     |     | {   |       | }       | {     | }   |         |       |                    |     |     |
then(71)and(78)implythatw 42. Foreachchoiceofc,weuseMaple’s“ModularLog”function
≤
| to  | verify | that | the smallest | positive |     | integer b | w for | which |     |     |     |
| --- | ------ | ---- | ------------ | -------- | --- | --------- | ----- | ----- | --- | --- | --- |
−
|     |     |     |     |     |     | 3b−wc | 1 (mod | 274) |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | ------ | ---- | --- | --- | --- |
≡
eitherdoesnotexistsorexceeds1020,ineachcase,withthesmallestvalue105567241831233586666
| corresponding |     |     | to c=25. | It follows |     | from (71) and | (78) | that x | 73. |     |     |
| ------------- | --- | --- | -------- | ---------- | --- | ------------- | ---- | ------ | --- | --- | --- |
≤
Using
|     |     |     |     |     |     | 3b−1c 2x3y |     | 3b+1c, |     |     |     |
| --- | --- | --- | --- | --- | --- | ---------- | --- | ------ | --- | --- | --- |
|     |     |     |     |     |     | ≤          | ≤   |        |     |     |     |
we have
|     |     |     |     |     |     | c      |      | 3c   |     |     |     |
| --- | --- | --- | --- | --- | --- | ------ | ---- | ---- | --- | --- | --- |
|     |     |     |     |     |     |        | 3y−b | ,    |     |     |     |
|     |     |     |     |     |     | 3 2x ≤ |      | ≤ 2x |     |     |     |
·
andhence foreachpair(x,c), sharpbounds upony band,inparticular,leavesus withprecisely
−
| 1924 | triples | (x,c,y |     | b) to consider. |     | Writing |     |     |     |     |     |
| ---- | ------- | ------ | --- | --------------- | --- | ------- | --- | --- | --- | --- | --- |
−
|     |     |     |     |     |     | 3bc 2x3y | =3min{b,y}β, |     |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | ------------ | --- | --- | --- | --- |
−
and assuming that min b,y w, we thus have that 2min{a,z} 3min{b,y}−wβ 1. For each of the
1792 choices for β, we verify { }≥ via Maple’s “ModularLog” function | that, in each − case
|     |     |     |     |     | 3min{b,y}−wβ |     |     | 281) |     |     |     |
| --- | --- | --- | --- | --- | ------------ | --- | --- | ---- | --- | --- | --- |
1 (mod
≡
implies that min b,y w > 1020. We thus have min a,z 80. We next bound max a,z by
| considering |     |     | {   | }−  |            |     |           | { } ≤ |       |     | { } |
| ----------- | --- | --- | --- | --- | ---------- | --- | --------- | ----- | ----- | --- | --- |
|             |     |     |     |     | 3min{b,y}β | 3w  | 2min{a,z} | (mod  | 290). |     |     |
|             |     |     |     |     |            | − ± |           |       |       |     |     |

|          |        |     |     |     | EFFECTIVE | S-UNIT | EQUATIONS  |     |     |     |     | 23  |
| -------- | ------ | --- | --- | --- | --------- | ------ | ---------- | --- | --- | --- | --- | --- |
| For each | of our |     |     |     |           |        |            |     |     |     |     |     |
|          |        |     |     |     | 1792      | 43 81  | 2=12483072 |     |     |     |     |     |
|          |        |     |     |     | ×         | ×      | ×          |     |     |     |     |     |
cases, we find that necessarily max a,z 91. With these upper bounds in hand, it then follows
|     |     |     |     |     | { }≤ |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
from
|     |     |     |     |     | 2z  | 2a+3w | =3min{b,y}β, |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | ------------ | --- | --- | --- | --- | --- |
−
| that, crudely, |     | min b,y |     | 56. |     |     |     |     |     |     |     |     |
| -------------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|                |     | {       | }≤  |     |     |     |     |     |     |     |     |     |
Tofinishouranalysisofthiscase,wesimplyfindallsolutionsofequation(69)–withorwithout
| vanishing | subsums | –   | modulo | the       | integer |        |                     |     |     |     |     |     |
| --------- | ------- | --- | ------ | --------- | ------- | ------ | ------------------- | --- | --- | --- | --- | --- |
|           |         |     | N      | =gcd(2180 |         | 1,3180 | 1)=439564261361225. |     |     |     |     |     |
180
|     |     |     |     |     | −   |     | −   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
This is computationally fairly straightforward,especially if we first compute solutions modulo
|     |     |     |     | N   | =gcd(236 | 1,336 |     | 1)=23350145. |     |     |     |     |
| --- | --- | --- | --- | --- | -------- | ----- | --- | ------------ | --- | --- | --- | --- |
36
|     |     |     |     |     |     | −   | −   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Sinceourexponentssatisfymax a,b,x,y,z,w <180,itisaroutinemattertocheckwhetherlocal
|     |     |     |     | {   |     | }   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
solutions correspond to actual solutions. In all cases, we find that solutions without vanishing
subsums have
|     |     |     | a 21, | b   | 10, x | 18, | y 10, | z   | 21 and | w 13. |     |     |
| --- | --- | --- | ----- | --- | ----- | --- | ----- | --- | ------ | ----- | --- | --- |
|     |     |     | ≤     | ≤   |       | ≤   | ≤     | ≤   |        | ≤     |     |     |
ThelargestvalueofN =2a+3bcwitharepresentationas2x3y+2z+3w with(70)isN =2099483.
ThiscompletestheproofofTheorem10forthiscase. Theothercasesproceedinasimilarfashion.
|     |     | Newman’s |     | Conjecture |     | : six-term |     | equations |     | and | beyond |     |
| --- | --- | -------- | --- | ---------- | --- | ---------- | --- | --------- | --- | --- | ------ | --- |
7.
In light of Theorem 10, to complete the proof of Theorem 3, it suffices to consider positive
| integers | N for | which | ω(N) | 2, say |     |     |     |     |     |     |     |     |
| -------- | ----- | ----- | ---- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
≥
|           |               |          |                 | N =2a13b1      | +2c1      | +3d1 | =2a23b2          | +2c2 | +3d2,  |     |     |     |
| --------- | ------------- | -------- | --------------- | -------------- | --------- | ---- | ---------------- | ---- | ------ | --- | --- | --- |
| with the  | a i ,b i      | ,c i and | d i nonnegative |                | integers  | for  | which            |      |        |     |     |     |
|           |               |          |                 | 2a13b1,2c1,3d1 |           |      | = 2a23b2,2c2,3d2 |      | ,      |     |     |     |
|           |               |          |                 | {              |           | }6   | {                |      | }      |     |     |     |
| where the | corresponding |          | S-unit          | equation       |           |      |                  |      |        |     |     |     |
|           |               |          |                 | 2a13b1         | +2c1 +3d1 |      | 2a23b2           | 2c2  | 3d2 =0 |     |     |     |
|           |               |          |                 |                |           | −    |                  | −    | −      |     |     |     |
has no vanishing subsums. From work of Evertse [10] (see also van der Poorten and Schlickewei
[16]), this equation has at most finitely many solutions. Unfortunately, we are unable to deduce
| an effective | analogue |     | of this | statement. |     | We will | instead | prove | the following. |     |     |     |
| ------------ | -------- | --- | ------- | ---------- | --- | ------- | ------- | ----- | -------------- | --- | --- | --- |
Theorem 11. If N is a positive integer with ω(N) 3 and N is not special of type I, II or III,
≥
then
| (79)     |          | N       | 274,473,505,1109,1595,1811,2297,2779,4403,20761 |       |         |      |     |         |     |     | .   |     |
| -------- | -------- | ------- | ----------------------------------------------- | ----- | ------- | ---- | --- | ------- | --- | --- | --- | --- |
|          |          |         | ∈{                                              |       |         |      |     |         |     |     | }   |     |
| For each | of these | values, | we                                              | have  | ω(N)=3. |      |     |         |     |     |     |     |
| Let us   | proceed  | by      | assuming,                                       | then, | that    | ω(N) | 3,  | so that |     |     |     |     |
≥
|             |     | =2a13b1 |        | +2c1           | +3d1 =2a23b2 |     | +2c2           | +3d2 | =2a33b3 | +2c3 | +3d3, |     |
| ----------- | --- | ------- | ------ | -------------- | ------------ | --- | -------------- | ---- | ------- | ---- | ----- | --- |
| (80)        |     | N       |        |                |              |     |                |      |         |      |       |     |
| where again | the | a ,b    | ,c and | d are          | nonnegative  |     | integers       | and  |         |      |       |     |
|             |     | i       | i i    | i              |              |     |                |      |         |      |       |     |
|             |     |         |        | 2ai3bi,2ci,3di |              |     | 2aj3bj,2cj,3dj |      |         |      |       |     |
=
|     |     |     |     | {   |     | }6  | {   |     | }   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
for i=j, and, in eachcase, we will suppose that there areno vanishing subsums among the three
| resulting 6 | equations |     | given  | by        |        |     |     |         |     |     |     |     |
| ----------- | --------- | --- | ------ | --------- | ------ | --- | --- | ------- | --- | --- | --- | --- |
| (81)        |           |     | 2ai3bi | +2ci +3di | 2aj3bj |     | 2cj | 3dj =0, | 1   | i<j | 3.  |     |
|             |           |     |        |           | −      | −   | −   |         | ≤   | ≤   |     |     |

| 24  |     |     | PRAJEETBAJPAIANDMICHAELBENNETT |     |     |     |     |     |     |
| --- | --- | --- | ------------------------------ | --- | --- | --- | --- | --- | --- |
Our basic goal will be to reduce one of these three equations to a five-term equation to which we
can apply Theorem 6. As before, note that, if k is a positive integer, we have
|     |     | ν (3k | 1)  | ν (k)+2 | and | ν   | (2k 1) | ν (k)+1. |     |
| --- | --- | ----- | --- | ------- | --- | --- | ------ | -------- | --- |
|     |     | 2     |     | 2       |     | 3   |        | 3        |     |
|     |     |       | − ≤ |         |     |     | −      | ≤        |     |
Since we are assuming that there are no vanishing subsums, it follows from (80) that
|          |            |                   | log d | i d j            |            |                   |      |          | log c i c j |
| -------- | ---------- | ----------------- | ----- | ---------------- | ---------- | ----------------- | ---- | -------- | ----------- |
| (82)     | min a ,a   | ,c ,c             | |     | − |              | +2 and     | min               | b ,b | ,d ,d    | | − | +1,   |
|          | { i        | j i j }≤          | log2  |                  |            |                   | { i  | j i j }≤ | log3        |
| for 1    | i,j 3,i=j, | whereby           |       |                  |            |                   |      |          |             |
| ≤        | ≤          | 6                 |       |                  |            |                   |      |          |             |
|          |            |                   |       | 4logN            |            |                   |      |          | 3logN       |
|          |            | 2min{ai,aj,ci,cj} |       |                  |            | 3min{bi,bj,di,dj} |      |          |             |
| (83)     |            |                   |       |                  | and        |                   |      |          | .           |
|          |            |                   |       | ≤ log3           |            |                   |      | ≤        | log2        |
| We will, | by abuse   | of notation,      | refer | to the           | quantities |                   |      |          |             |
|          |            |                   |       | 2ai,3bi,2ci,3di, |            | 1                 | i 3  |          |             |
≤ ≤
| as monomials | and | to  |     |                 |     |     |     |     |     |
| ------------ | --- | --- | --- | --------------- | --- | --- | --- | --- | --- |
|              |     |     |     | 2ai3bi,2ci,3di, |     | 1   | i 3 |     |     |
|              |     |     |     |                 |     | ≤   | ≤   |     |     |
as terms. From (83), it follows that four of the monomials 2α1,2α2,3β1,3β2 in the set
|     |     |     |     | 2ai,3bi,2ci,3di |     | : 1 | i 3 |     |     |
| --- | --- | --- | --- | --------------- | --- | --- | --- | --- | --- |
|     |     |     |     | {               |     |     | ≤ ≤ | }   |     |
aresmall(inthattheircorrespondingexponentsareboundedbyaconstantmultipleofloglogN).
Sincethemonomials2α1 and2α2 correspondtodifferentrepresentationsofN (asdo3β1 and3β2),
wemayconclude thatwe eitherhavetworepresentationsofN withtwosmallmonomialseach,or
one representationwith two small monomials, while the other two representations have one small
| monomial | each. |     |     |     |     |     |     |     |     |
| -------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
We will show that it is always possible to match two terms from at least one pair of equations
in (80), and thus obtain a 5-term S-unit equation that we can solve effectively, via Theorem 6.
|     |     |     |     | 2ai3bi | +2ci | +3di |     |     |     |
| --- | --- | --- | --- | ------ | ---- | ---- | --- | --- | --- |
Note that a representation of N = having two small monomials immediately
| implies | the existence | of a small | term           | with |         |     |       |           |     |
| ------- | ------------- | ---------- | -------------- | ---- | ------- | --- | ----- | --------- | --- |
|         |               |            |                |      | 4logN   |     | 3logN |           |     |
|         |               | min        | 2ai3bi,2ci,3di |      |         |     |       | <16log2N. |     |
|         |               | {          |                |      | }≤ log3 | ×   | log2  |           |     |
IfwehavetworepresentationsofN,eachwithtwosmallmonomials(andhence atleastonesmall
| term each), | the | corresponding | equation | (81) | can | thus     | be rewritten | as  |     |
| ----------- | --- | ------------- | -------- | ---- | --- | -------- | ------------ | --- | --- |
| (84)        |     |               |          | u +u | +u  | +u +α=0, |              |     |     |
|             |     |               |          | 1    | 2 3 | 4        |              |     |     |
where the u i are 2,3 -units and α is an integer (the sum or difference of the two small S-units)
|     |     | { } |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
with α <16log2N. Such an equation may be effectively solved through appeal to Theorem 6.
| |       | |                 |     |     |                        |     |     |     | =2a13b1+2c1+3d1,withtwosmall |     |
| ------- | ----------------- | --- | --- | ---------------------- | --- | --- | --- | ---------------------------- | --- |
| Suppose | thenthatwehaveone |     |     | representationofN,sayN |     |     |     |                              |     |
monomials, and two other representations with one small monomial each. We may assume that
|     |     | min | 2a23b2,2c2,3d2,2a33b3,2c3,3d3 |     |     |     |     | 16log2N, |     |
| --- | --- | --- | ----------------------------- | --- | --- | --- | --- | -------- | --- |
|     |     |     | {                             |     |     |     | }≥  |          |     |
<16log2N.
or else reduce again to equation (84) with α Without loss of generality, we have
| |
|     |     |     |     | 4logN |     |     | 3logN |     |     |
| --- | --- | --- | --- | ----- | --- | --- | ----- | --- | --- |
|     |     |     | 2a2 |       | and | 3b3 |       | .   |     |
|     |     |     |     | log3  |     |     | log2  |     |     |
|     |     |     |     | ≤     |     |     | ≤     |     |     |
Note that
|     |     |     |     | max 2ai3bi,2ci,3di |     |     | >N/3. |     |     |
| --- | --- | --- | --- | ------------------ | --- | --- | ----- | --- | --- |
|     |     |     |     | {                  |     | }   |       |     |     |
Since we assume that there are no vanishing subsums, the c and d are necessarily distinct so
|     |     |     |     |     |     |     |     | i   | i   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
that,inparticular,3di >N/3foratmostoneindexiand2ci >N/3foratmosttwoindiceswhich
| must differ | by 1. | If we have         | either |         |     |     |                    |     |      |
| ----------- | ----- | ------------------ | ------ | ------- | --- | --- | ------------------ | --- | ---- |
|             |       | max 2a23b2,2c2,3d2 |        | =2a23b2 |     | and | max 2a33b3,2c3,3d3 |     | =3d3 |
|             |       | {                  |        | }       |     |     | {                  |     | }    |

EFFECTIVE S-UNIT EQUATIONS 25
or
max 2a23b2,2c2,3d2 =2c2 and max 2a33b3,2c3,3d3 2a33b3,2c3 ,
{ } { }∈{ }
then we can match terms in equation (81) with (i,j)= (2,3) to obtain an equation of the shape
(84) with
3b2β, β =2a2 3d3−b2, β < 8logN, if 2a23b2,3d3 >N/3,
− | | log3
min 2c2,2c3 , if 2c2,2c3 >N/3,
α= { }
 min
{
2c2,2a3
}
, if 2c2,2a3 >N/3,
2a3β, β =3b3
−
2c2−a3,
|
β
|
< 3
l
l
o
o
g
g
2
N, if 2a33b3,2c2 >N/3, b
3 ≥
1;
in each case, eff
ectively
solvable via Theorem 6. Otherwise, we necessarily have either
max 2a23b2,2c2,3d2 2a23b2,3d2 and max 2a33b3,2c3,3d3 2a33b3,2c3 ,
{ }∈{ } { }∈{ }
or
max 2a23b2,2c2,3d2 =2c2 and max 2a33b3,2c3,3d3 =3d3.
{ } { }
If
4logN 3logN
2c1 and 3d1 ,
≤ log3 ≤ log2
then we reach an equation of the shape (84) with α = 2c1 +3d1 < 8logN. Otherwise, since the
representation N = 2a13b1 +2c1 +3d1 has two small monomials 2e and 3f, we can match the
term max 2a13b1,2c1,3d1 with either max 2a23b2,2c2,3d2 or max 2a33b3,2c3,3d3 in equation
{ } { } { }
(81) with either (i,j)= (1,3) or (i,j)= (2,3) to reduce to a five-term equation to which we can
apply Theorem 6.
Asisapparent,tocarrythisargumentoutinacompletelyexplicitfashion,oneisledtoarather
involved case-by-caseanalysis. It is also by no means obvious that the bounds we achieve will be
small enough to permit us to explicitly solve the resulting equations. We will provide full details
for the case that is the most involved computationally, leading to the largest upper bounds upon
our exponents, and including all the features of our approach. Specifically, we deal with the case
where the three equations in (81) have no vanishing subsums and
min a ,a ,c ,c =a , min a ,a ,c ,c =a , min b ,b ,d ,d =d ,
(85) { 1 2 1 2 } 1 { 2 3 2 3 } 3 { 1 3 1 3 } 1
min b ,b ,d ,d =b , max 2a13b1,2c1,3d1 =2a13b1, max 2a33b3,2c3,3d3 =2a33b3.
2 3 2 3 2
{ } { } { }
To treat (85), we begin by supposing that
(86) logN 1.4 1028.
≥ ×
We consider equation (81) with (i,j)=(1,3) and match the terms 2a13b1 and 2a33b3, noting that
we cannot have a =a . If a >a , since
1 3 1 3
min 2a13b1,2a33b3 >N/3,
{ }
necessarily b b and hence we can write
3 1
≥
2a13b1 2a33b3 =2a33b1 2a1−a3 3b3−b1 =2a33b1β,
− −
where β Z. If β >0, then (cid:0) (cid:1)
∈
4logN
β <2a1−a3 < .
log3
If, on the other hand, β <0, since 2a33b3 <2a13b1+1, we have
8logN
(87) β <3 2a1−a3 2a1−a3 =2a1−a3+1 < .
| | · − log3

26 PRAJEETBAJPAIANDMICHAELBENNETT
Similarly,ifa
3
>a
1
,b
1 ≥
b
3
andwecanwrite2a13b1
−
2a33b3 =2a13b3β,whereagain
|
β
|
< 8
l
l
o
o
g
g
3
N.
Equation (81) with (i,j)=(1,3) thus becomes
(88) 2c1 +3d1 +2a3bβ 2c3 3d3 =0,
− −
where
4logN 3logN 8logN Nlog3
(89) 2a , 3d1 , β < and 3b > .
≤ log3 ≤ log2 | | log3 12logN
Suppose that β >0; the case with β <0 is very similar. Then if
max 2c1,2a3bβ =2c1 and max 2c3,3d3 =2c3,
{ } { }
the fact that d >d contradicts c =c . If
3 1 1 3
6
max 2c1,2a3bβ =2c1 and max 2c3,3d3 =3d3,
{ } { }
then writing
3d3 2a3bβ =3b 3d3−b 2a =3bβ ,
1
− −
we have, from (89), that 0<β 1 < 12 lo lo g g 3 N, and(cid:0)that (cid:1)
2c1 +3d1 2c3 3bβ =0,
1
− −
whence 2c3 β
1
3b−d1 1. Appealing to Proposition4.4, itfollowsthateither b d
1
105,orthat
| − − ≤
c <17log2(b d )log(β ).
3 1 1
−
In the first case, from (89), we find that
Nlog2log3
log <105log3,
36log2N
(cid:18) (cid:19)
whence logN <1.1 105, contradicting (86). In the second case,
×
logN 12logN
c <17log2 log
3
log3 log3
(cid:18) (cid:19) (cid:18) (cid:19)
and hence (88) can be rewritten as
2c1 +β 3bβ =0,
2 1
−
where β
2
=3d1 2c3 satisfies
−
17 logN 12logN
(90) log β < log2 log .
2
| | log2 log3 log3
(cid:18) (cid:19) (cid:18) (cid:19)
In the other direction, we can apply Theorem 4 with n=3 to deduce that
log blog3+logβ c log2 > 2.2 1011log(ec )logβ ,
1 1 1 1
| − | − ×
whereby
2c1−1
(91) β = 2c1 3bβ >2c1−1 blog3+logβ c log2 > .
| 2 | | − 1 | | 1 − 1 | exp(2.2 1011log(ec )logβ )
1 1
×
From (89) and max 2c1,2a3bβ =2c1, we have
{ }
log Nlog3
12logN
c >
1 (cid:16)log2 (cid:17)
andhence,combining(90),(91)and0<β < 12logN,wefindthatlogN <3 1014,contradicting
1 log3 ×
(86).

EFFECTIVE S-UNIT EQUATIONS 27
We may thus suppose that max 2c1,2a3bβ = 2a3bβ. If max 2c3,3d3 = 2c3, we again apply
{ } { }
Theorem 4 with n=3 to deduce a lower bound upon
2a3bβ 2c3 =2a 3bβ 2c3−a .
− −
(cid:12) (cid:12) (cid:12) (cid:12)
Specifically, from (89), (cid:12) (cid:12) (cid:12) (cid:12)
8logN
log 2a3bβ 2c3 >c log2 2.2 1011log(e(c a))log log2.
3 3
− − × − log3 −
(cid:18) (cid:19)
(cid:12) (cid:12)
Since 2a3bβ (cid:12) 2c3 =3d3 2 (cid:12)c1 3d1, it follows from (89) that max 2c1,3d3 is close in size to both
− − − { }
2a3bβ and 2c3. In particular, we can match either 2c1 and 2c3, or 3d3 and 2a3bβ. To be precise, if
max 2c1,3d3 =2c1, then
{ }
2c3 2c1 =2c1 2c3−c1 1 =2c1β ,
3
− −
where (cid:0) (cid:1)
3 2c3 8logN
0<β < · <6exp 2.2 1011log(e(c a))log .
3 2a3bβ 2c3 × 3 − log3
| − | (cid:18) (cid:18) (cid:19)(cid:19)
We thus have from (86) that
(92) logβ <2.21 1011(log(log(N)))2.
3
×
From
3d1 +2a3bβ 2c1β 3d3 =0,
3
− −
since a,d
3
> d
1
, it follows that 3d1 β
3
and hence, applying Proposition 4.5 to 2c1(β
3
/3d1) 1,
k −
either c 105, or we have
1
≤
min b,d d <10log2c log(β /3d1).
3 1 1 3
{ }−
From (89 and (92), it follows that
(93) d <10log2c logβ <2.22 1012(log(log(N)))4
3 1 3
×
and hence the difference
3b−d1β 2c1−a(β /3d1) =2−a(3d3−d1 1)
3
− −
(cid:12) (cid:12)
is small. Appealing once ag(cid:12)ain to Theorem 4 with(cid:12)n=3, we find from
3d3 >2a−13bβ (b d )log3 (c a)log2+log(3d1β/β )
1 1 3
− − −
(cid:12) (cid:12)
and (92), that (cid:12) (cid:12)
1
d > (a 1)log2+blog3+logβ 4.87 1022log(e(c a))(log(log(N)))2 .
3 1
log3 − − × −
(cid:16) (cid:17)
Combining this with (89), (93) and 2c1 <N contradicts (86).
If, on the other hand, max 2c1,3d3 =3d3, we write
{ }
2a3bβ 3d3 =3min{b,d3}β ,
4
−
and arguing as previously again, after a little work, contradict (86).

28 PRAJEETBAJPAIANDMICHAELBENNETT
7.1. Handling smaller values of N. Totreatthe remainingsmallervaluesofN,wemustwork
somewhatharderthan inthe preceding sections, employingrather more sophisticatedarguments.
We may suppose that
(94) logN <1.4 1028.
×
To begin, note that, from (83), 85) and (94), we have
a 95, a 95, d 60 and b 60,
1 3 1 2
≤ ≤ ≤ ≤
and
max 2a13b1,2c1,3d1 =2a13b1 and max 2a33b3,2c3,3d3 =2a33b3.
{ } { }
It follows that
2a13b1−1 <2a33b3 <2a13b1+1
and hence, since we have no vanishing subsums, a =a . We therefore have
1 3
6
log2 log2
(a a ) 1<b b < (a a )+1
1 3 3 1 1 3
log3 − − − log3 −
and hence, for a given pair (a ,a ), precisely two choices for b b .
1 3 3 1
−
To proceed, we will appeal to a result of Baker and Davenport, as it appears in Lemma 5 of
Dujella and Peth˝o [8] :
Proposition 7.1. Suppose that M is a positive integer, and that κ and µ are irrational real num-
bers . Let p/q be a convergent in the infinite simple continued fraction expansion of κ, satisfying
q >6M, and let
ǫ= µq M κq ,
k k− ·k k
where denotes the distance to the nearest integer. If ǫ>0, and A,B are positive real numbers
k·k
with B >1, then there is no solution to the inequality
0<mκ n+µ<AB−m,
−
in integers m and n with
log(Aq/ǫ)
m M.
logB ≤ ≤
For our purposes, if, say, a
1
<a
3
and 3b1−b3 >2a3−a1, from
3d3 2c1 3d1
(3b1−b3 2a3−a1)3b3 2c3−a1 = − − ,
− − 2a1
it follows that
3d3 2c1 3d1
(95) − − >b log3+log(3b1−b3 2a3−a1) (c a )log2.
2c3 3 − − 3 − 1
We note for future reference that if we set
p=599362460113865624518687902158 and q =378155609259623725703103696043,
then p/q is a convergent in the infinite simple continued fraction expansion of log(3)/log(2). If
3b1−b3 2a3−a1 = 1, since q > 1.4 1028 > b , it follows from the theory of continued fractions
3
− ×
that
b log3 2a3−a1) (c a )log2 > qlog3 plog2 > 3.18 1030 −1
3 3 1
| − − − | | − | ×
If, on the other hand, 3b1−b3
−
2a3−a1 > 1, we apply Proposition(cid:0) 7.1 with κ(cid:1) =
l
l
o
o
g
g
2
3, µ =
log(3b1−b3−2a3−a1),
M = 2.02 1028 > logN and q as above. We verify that M qτ < 0.0107
log2 × log2 k k
and that, in each case ǫ > 0. We find further that q/ǫ < 2.77 1031, with the largest value
×
corresponding to a a =68 and b b =43. It follows from Proposition 7.1 that
3 1 1 3
− −
b log3+log(3b1−b3 2a3−a1) (c a )log2> 2.77 1031 −1
3 3 1
− − − ×
(cid:0) (cid:1)

|            |               |     |     | EFFECTIVE |     | S-UNIT | EQUATIONS |     |     | 29  |
| ---------- | ------------- | --- | --- | --------- | --- | ------ | --------- | --- | --- | --- |
| and hence, | in all cases, |     |     |           |     |        |           |     |     |     |
|            |               |     |     | 2c3       |     | 1031   | 3d3.      |     |     |     |
< 2.77
×
| From         |      |      |        |     | (cid:0) |          | (cid:1)        |     |     |     |
| ------------ | ---- | ---- | ------ | --- | ------- | -------- | -------------- | --- | --- | --- |
|              |      | 2c3  | +3d3   | 2c1 | 3d1     | =(3b1−b3 | 2a3−a1)2a13b3, |     |     |     |
|              |      |      |        | −   | −       |          | −              |     |     |     |
| we therefore | have |      |        |     |         |          |                |     |     |     |
| (96)         |      | 2.77 | 1031+1 |     | 3d3     | >(3b1−b3 | 2a3−a1)2a13b3. |     |     |     |
|              |      |      | ×      |     |         |          | −              |     |     |     |
Thisprovidesastronglow(cid:0)erboundupon(cid:1)d b . Intheworstcase(whena =0anda 1,3 ),
|     |     |     |     |     | 3   | 3   |     |     | 1 3                  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | -------------------- | --- |
|     |     |     |     |     | −   |     |     |     | or3b1−b3 <2a3−a1. ∈{ | }   |
forexample,wehaved 3 b 3 65. Weobtainsimilarboundsincasea 1 >a 3
− ≥−
| To finish,   | we simultaneously |     | match  | the    | terms | 2a13b1,               | 2a33b3   | and 3d3, write |     |     |
| ------------ | ----------------- | --- | ------ | ------ | ----- | --------------------- | -------- | -------------- | --- | --- |
|              |                   |     | 2a13b1 | 2a33b3 |       | 3d3 =3min{b1,b3,d3}β. |          |                |     |     |
|              |                   |     |        | −      | −     |                       |          |                |     |     |
| For example, | if                |     |        |        |       |                       |          |                |     |     |
| (97)         |                   |     | a <a   | , d    | <b    | and 3b1−b3            | >2a3−a1, |                |     |     |
|              |                   |     | 1      | 3      | 3 3   |                       |          |                |     |     |
then
|     |     |     | β   | =(3b1−b3 |     | 2a3−a1)2a13b3−d3 |     | 1   |     |     |
| --- | --- | --- | --- | -------- | --- | ---------------- | --- | --- | --- | --- |
|     |     |     |     |          | −   |                  |     | −   |     |     |
which, with (96), provides precisely 64134 values for β, assuming (97). Note that
|     |     |     | 3min{b1,b3,d3}β+3d1 |     |     |     | =2c3 | 2c1. |     |     |
| --- | --- | --- | ------------------- | --- | --- | --- | ---- | ---- | --- | --- |
(98)
−
| Appealing | to Maple’s | “ModularLog” |     | function, |     | we find | that  | the congruences |     |     |
| --------- | ---------- | ------------ | --- | --------- | --- | ------- | ----- | --------------- | --- | --- |
|           |            |              |     | 3xβ       |     | 1 (mod  | 2112) |                 |     |     |
≡−
have, for each possible choice of β, no positive solutions x with x < 1.4 1028. We may thus
×
| conclude | that min c | 1 ,c 3 | 111. | Finally,     | we  | consider | the congruences |       |     |     |
| -------- | ---------- | ------ | ---- | ------------ | --- | -------- | --------------- | ----- | --- | --- |
|          | {          | }≤     |      |              |     |          |                 |       |     |     |
|          |            |        | 2x   | =2min{c1,c3} |     | 3d1      |                 | 371), |     |     |
(mod
±
1028,
finding that we necessarily have either x 2 or x > 2.02 whereby we may conclude that
|     |     |     |     |     | ≤   |     | ×   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
max c ,c 2, orthat min b ,b ,d 70. In either case,we conclude,after a little work,that
| { 1            | 3 }≤        |     | { 1         | 3 3 }≤   |      |         |       |      |     |     |
| -------------- | ----------- | --- | ----------- | -------- | ---- | ------- | ----- | ---- | --- | --- |
| (99)           |             |     |             | max      | a ,b | ,c ,d   | <180. |      |     |     |
|                |             |     |             |          | { 1  | 1 1 1   | }     |      |     |     |
| As previously, | we consider |     | the general | equation |      |         |       |      |     |     |
|                |             |     | 2a13b1      | +2c1     | +3d1 | =2a23b2 | +2c2  | +3d2 |     |     |
moduloN 180 ,findingallsolutions(onceagain,withandwithoutvanishingsubsums). Wecheckto
seewhichifanyofthesecorrespondtoactualvaluesofN with,additionallyathirdrepresentation,
no corresponding vanishing subsums, and satisfying (85). It turns out that there are no such
values of N, in this case. carrying out this argument for the remaining cases completes the proof
| of Theorem | 11 (and | hence | of Theorem |               | 3). |     |         |     |     |     |
| ---------- | ------- | ----- | ---------- | ------------- | --- | --- | ------- | --- | --- | --- |
|            |         |       |            | 8. Concluding |     |     | remarks |     |     |     |
The results ofTijdemanandWang (specifically Theorem4 of[21])actuallydealwith the more
general problem of representing rational numbers N as in (3), where now the variables a,b,c,d,
while still integers, are allowed to be negative. The arguments of the paper at hand apply also in
this more general situation, though some of the technical details are more involved.

| 30  |     | PRAJEETBAJPAIANDMICHAELBENNETT |     |     |     |
| --- | --- | ------------------------------ | --- | --- | --- |
References
| [1] P.Bajpai,Effectivemethodsfornorm-Formequations,Math. |     |     | Ann.Toappear. |     |     |
| -------------------------------------------------------- | --- | --- | ------------- | --- | --- |
[2] P. Bajpai and Y. Bugeaud, Effective approximation to complex algebraic numbers by algebraic numbers of
| boundeddegree,arXiv | preprinthttps://arxiv.org/abs/2302.05445 |     |     |     |     |
| ------------------- | ---------------------------------------- | --- | --- | --- | --- |
[3] A. Baker, Contributions to the theory of diophantine equations I. Onthe representation of integers bybinary
forms,Philosophical Transactionsof theRoyalSocietyofLondon. SeriesA,MathematicalandPhysical Sciences
| 263(1968), | 173–191. |     |     |     |     |
| ---------- | -------- | --- | --- | --- | --- |
[4] E. Bombieri and W. Gubler, Heights in Diophantine Geometry, New Mathematical Monographs, Cambridge
UniversityPress,2006.
[5] J.L.BrennerandL.L.Foster,Exponential diophantineequations, Pacific J. Math. 101(1962), 263–301.
[6] Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre puissances de nombres
| alg´ebriques,J. | Number Theory | 61(1996), 311–342. |     |     |     |
| --------------- | ------------- | ------------------ | --- | --- | --- |
[7] P. Corvaja and U. Zannier, Applications of Diophantine approximation to integral points and transcendence,
Vol.212CambridgeUniversityPress,2018.
[8] A.DujellaandA.Petho˝, Ageneralizationofatheorem ofBaker andDavenport, Quart. J. Math. Oxford Ser.
| (2),49(1998), | 291–306. |     |     |     |     |
| ------------- | -------- | --- | --- | --- | --- |
[9] P.Erd˝osandR.L.Graham,Oldandnew problemsandresultsincombinatorialnumber theory,Monographie
| No.28del’EnseignementMath´ematique, |     | Kundig,Gen`eve, | 1980. |     |     |
| ----------------------------------- | --- | --------------- | ----- | --- | --- |
[10] J.-H.Evertse,OnsumsofS-unitsandlinearrecurrences,Compositio Math.53(1984), 225–244.
[11] J.-H.EvertseandK.Gyo˝ry,UnitEquationsinDiophantineNumberTheory,CambridgeStudiesinAdvanced
Mathematics,CambridgeUniversityPress,2015.
[12] J.-H. Evertse, K. Gyo˝ry, C. L. Stewart and R. Tijdeman, S-unit equations and their applications, in : New
| Advances | inTranscendence | Theory,ed.: A.Baker,CambridgeUniv.Press,1988. |     |     |     |
| -------- | --------------- | --------------------------------------------- | --- | --- | --- |
[13] L.Hajdu,AquantitativeversionofDirichlet’sS-unittheoreminalgebraicnumberfields,Publ.Math.Debrecen
| 42(1993), | 239–246. |     |     |     |     |
| --------- | -------- | --- | --- | --- | --- |
[14] M.Laurent, Linear formsintwo logarithmsand interpolation determinants. II, Acta Arith. 133(2008), 325–
348.
[15] E.Matveev,Anexplicitlowerboundforahomogeneousrationallinearforminlogarithmsofalgebraicnumbers.
| II,Izv. Math.64(2000), | 1217–1269. |     |     |     |     |
| ---------------------- | ---------- | --- | --- | --- | --- |
[16] A.J.vanderPoortenandH.P.Schlickewei,Thegrowthcondiitionsforrecurrencesequences,MacquarieUniv.
Math.Rep.82-0041,NorthRyde,Australia,1982.
| [17] W.M.Schmidt,Normformequations,Ann. |     |     | of Math. (2)96.3(1972), | 526–551. |     |
| --------------------------------------- | --- | --- | ----------------------- | -------- | --- |
[18] W.M.Schmidt,DiophantineapproximationandDiophantineequations,Springer(1996).
| C.M.Skinner,OntheDiophantineequationapx+bqv |     |     | =c+dpzqw,J. |                        |          |
| ------------------------------------------- | --- | --- | ----------- | ---------------------- | -------- |
| [19]                                        |     |     |             | Number Theory35(1990), | 194–207. |
[20] R. Tijdeman and Mo Deze, Exponential diophantine equations with four terms, Indag. Mathem. 3 (1992),
47–57.
[21] R.TijdemanandL.X.Wang,Sumsofproductsofpowersofgivenprimenumbers,PacificJ.Math.132(1988),
177–193.
[22] P.Vojta,IntegralPointsonVarieties,Dissertation,HarvardUniversity,1983.
[23] L.X.Wang,Fourtermsequations.Nederl. Akad. Wetensch. Indag. Math.51(1989), no.3,355–361.
[24] B. M. M. de Weger, Algorithms for Solving Diophantine Equations, CWI-Tract 65, Centr. Math. Comput.
Sci.,Amsterdam,1989.
[25] KunruiYu,P-adiclogarithmicformsandgroupvarietiesI,Journalfu¨rdiereineundangewandteMathematik
| 502(1998), | 29–92. |     |     |     |     |
| ---------- | ------ | --- | --- | --- | --- |
Departmentof Mathematics,University of British Columbia,Vancouver,B.C., V6T1Z2 Canada
| Email address: | prajeet@math.ubc.ca |     |     |     |     |
| -------------- | ------------------- | --- | --- | --- | --- |
Departmentof Mathematics,University of British Columbia,Vancouver,B.C., V6T1Z2 Canada
| Email address: | bennett@math.ubc.ca |     |     |     |     |
| -------------- | ------------------- | --- | --- | --- | --- |