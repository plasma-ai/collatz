arXiv:2308.05162v1 [math.NT] 9 Aug 2023

EFFECTIVE S-UNIT EQUATIONS BEYOND 3 TERMS : NEWMAN’S CONJECTURE

PRAJEET BAJPAI AND MICHAEL A. BENNETT

Abstract. We show how to eﬀectively solve 5-term S unit equations when the set of primes S has cardinality at most 3, and use this to provide an explicit answer to an old question of D. J. Newman on representations of integers as sums of S-units.

1. Introduction

Let K be a number ﬁeld and S a ﬁnite set of places of K, containing the inﬁnite places S∞. We call u an S-unit if u ν = 1 for all places ν of K lying outside S. A quite remarkable collection of number theoretic problems, ranging from classical Diophantine equations, to the determination of representatives of binary forms of bounded discriminant, to monogenicity of number ﬁelds, to questions in transcendental number theory, may be reduced to that of solving S-unit equations of the form

- (1) a1u1 + a2u2 + ... + anun = 0, gcd(a1u1,a2u2,...,anun) = 1,


where the ai are ﬁxed nonzero elements of a number ﬁeld K and the ui are S-units of K. For excellent surveys of such applications, the reader is directed to the classic paper of Evertse, Gy˝ory, Stewart and Tijdeman [12] and to the more recent monograph of Evertse and Gy˝ory [11]. While many ﬁniteness results have been established for these equations, they are in general ineﬀective. In other words, for an arbitrary S-unit equation, it is often not possible, even in principle, to provide an upper bound on the height of potential solutions.

Essentially all eﬀective results for S-unit equations are derived from Baker’s bounds for linear forms in logarithms. Indeed, this method allows for an eﬀective resolution of equation (1) in case n = 3 (see e.g. [3] for an example where the ui are units, rather than S-units). In general, however, extending such results to the cases n ≥ 4 remains, in almost every situation, beyond current technology. Vojta, in his PhD thesis [22] from 1983, however, was able to eﬀectively solve equation (1) if n = 4 and |S| ≤ 3, via a pigeonhole argument (see also Skinner [19] for an independent but less general result). While this is quite a strong restriction on the size of S (in particular it only allows us to solve such equations in number ﬁelds of degree ≤ 6 and of particular signatures), this result nevertheless provided the ﬁrst eﬀective upper bounds for a number of Diophantine problems (see e.g. [19], [20], [21] and [23]).

In this paper, we extend this chain of reasoning to equation (1) with n = 5, eﬀectively solving equation (1) in this case, again under the restriction |S| ≤ 3. The proof is once again based on a pigeonhole argument, albeit a somewhat subtle one that fully utilizes the strength of bounds for linear form in logarithms. Let u = (u1,u2,u3,u4,u5) be a solution to (2). By applications of bounds for linear forms in complex and p-adic logarithms, we know that at least 3 of the ui must be large at any given place in S – meaning that they are of comparable size to the largest term at that place. Via the product formula (see Section 2.1), this implies that at least two terms in

Date: August 11, 2023. 2010 Mathematics Subject Classiﬁcation. Primary 11D61, Secondary 11D45, 11J76. Key words and phrases. Exponential equation, Baker’s bounds, S-unit equations. The authors are supported by NSERC.

1

any solution of large height are in fact of comparable size at every place. In particular, if u1 and u2 are two such terms, we claim it is then possible to write a1u1 + a2u2 = au with u an S-unit, such that the new coeﬃcient a has small height compared to u. We term this procedure matching. Equation (2) then reduces to an S-unit equation with only four terms, which can be solved by arguing as in [22]. Our main result is the following.

- Theorem 1. Let K be a number ﬁeld and S a ﬁnite set of places of K containing all inﬁnite

places, and let a1,a2,...,a5 be ﬁxed non-zero elements of K. If S has at most three elements, then there is an eﬀectively computable upper bound on the heights of nondegenerate solutions of the equation

(2) a1u1 + a2u2 + a3u3 + a4u4 + a5u5 = 0

when the uj are taken to be S-units. Here, we call a solution to (2) degenerate if aiui + ajuj = 0 for some 1 ≤ i &lt; j ≤ 5 (i.e. if equation (2) has a vanishing subsum).

While this result may appear to be extremely restrictive, it and the argument behind it can actually be applied to eﬀectively solve a variety of Diophantine problems. While analogues for simultaneous equations have been applied by the ﬁrst author [1] and by the ﬁrst author and Bugeaud [2], we will concentrate here on applications of Theorem 1 and the machinery behind it. Speciﬁcally, we will apply our matching procedure to address a problem raised by Erdo˝s and Graham in [9]. Let N be a positive integer and write ω(N) for the number of distinct nonnegative integer tuples (a,b,c,d) such that

(3) N = 2a3b + 2c + 3d. Here, we call two such representations (a1,b1,c1,d1) and (a2,b2,c2,d2) distinct if

{2a

1

3b

1

,2c

1

,3d

1

} = {2a

2

3b

2

,2c

2

,3d

2

}.

An old question of D.J. Newman (see Erdo˝s and Graham, page 80 of [9]) is whether ω(N) is absolutely bounded. This was settled in the aﬃrmative by Evertse, Gy˝ory, Stewart and Tijdeman in [12], with their argument subsequently reﬁned by Tijdeman and Wang [21], who proved

- Theorem 2 (Tijdeman and Wang, 1988). There exists a constant N0 such that ω(N) ≤ 4 for all N &gt; N0 (and hence a second constant ω0 such that ω(N) &lt; ω0 for all N ≥ 1).

The proof of this result is, however, ineﬀective, in that there is no way to extract an explicit value for N0 or a sharp bound for ω0 in Theorem 2 from their arguments. We will derive versions of these results with explicit constants. Speciﬁcally, we will prove

- Theorem 3. Let N be a positive integer. Then




- 4 if N ≥ 131082,
- 5 if N ≥ 19700,
- 6 if N ≥ 2316,
- 7 if N ≥ 786,
- 8 if N ≥ 300,
- 9 if N ≥ 1.




ω(N) ≤

 We have ω(N) = 9 precisely when

N ∈ {41,83,89,113,137,161,227,299}.

The largest N with ω(N) = 5,6,7 and 8 are given by N = 131081,19699,2315 and 785, respectively. There are inﬁnitely many N with ω(N) = 4, corresponding to the identities

- (4) 2a+3b = 2a−130+2a−1+3b = 2a−2·3+2a−2+3b = 2·3b−1+2a+3b−1 = 233b−2+2a+3b−2.


The outline of this paper is the following. In Section 2, we present our primary technical tools from the theory of linear forms in logarithms, and use them to prove a slight generalization of Theorem 1. In Section 3, we brieﬂy discuss analogous results for simultaneous equations. Sections 4, 5, 6 and 7 are devoted to the proof of Theorem 3, containing bounds for linear forms in two logarithms, complex and p-adic, specialized to Newman’s problem, results on 5-term S-unit equations, a treatment of cases with vanishing subsums, and the ﬁnal proof, respectively.

2. Five-Term S-Unit Equations

- 2.1. Technical Preliminaries. Let K be a number ﬁeld with [K : Q] = D and ν a place (equivalence class of absolute values) of K. If ν is archimedean, corresponding to an embedding σ of K in C, we deﬁne


x ν = |σ(x)| if Kν = R |σ(x)|2 if Kν = C,

while if ν is non-archimedean with associated rational prime p, we normalize · ν so that p ν = p−[K

ν:Qp]. With these choices, we have the product formula

x ν = 1,

ν

valid for all non-zero x in K, where ν ranges over places corresponding to each prime ideal in OK and to each real embedding and pair of complex conjugate embeddings (for details, see for example [4]). We let S∞ denote the set of archimedean places of K.

If x = (x0,x1,...,xn) ∈ Pn(K), we deﬁne the Weil height H(x) =

max{ x0 ν, x1 ν,..., xn ν}

ν

with associated logarithmic height h(x) = log(H(x)). For α ∈ K, we deﬁne the absolute logarithmic height of α via

D

1 D

log max{1,|α(i)|} ,

log |a| +

i=1

where a is the leading coeﬃcient of the minimal polynomial of α over Z, and the α(i) are the conjugates of α.

We will have need of bounds for linear forms in complex and p-adic logarithms; results of Matveev [15] and Yu [25] are applicable in the broadest generality.

- Theorem 4 (Matveev, 2000). Let α1,...,αn be non-zero elements of K and b1,...,bn be integers such that

Λ = |b1 log α1 + ··· + bn log αn| = 0. If K ⊆ R put κ = 1, else put κ = 2. Let B = max{|b1|,...,|bn|} and suppose that

Aj ≥ max{Dh(αj),|log αj|,0.16)}, 1 ≤ j ≤ n. Then we have

log |Λ| ≥ −

1 κ

(en)κ 30n+3n3.5D2 log(eD)log(eB)A1 ···An.

- Theorem 5 (Yu, 1998). Let α1,...,αn be non-zero elements of K. Denote by p a prime ideal of the ring OK of integers in K, lying above the rational prime p. Let b1,...,bn be rational integers such that


Λ = αb

1 ···αb

n − 1 = 0

1

n

and set B ≥ max{|b1|,...|bn|,3} and Aj = max{h(αj),log p}. Then we have

2(n+1)

6(n + 1)D √log p

(pD − 1)log(e5nD)A1 ···An log B. We will say that a solution u = (u1,...,un) to equation (1) has a vanishing subsum if

ordp(Λ) &lt; 12

aiui = 0 for some non-empty I {1,2,...,n},

i∈I

and term such solutions degenerate (in that they correspond to solutions of S-unit equations in fewer-than-(n − 1) terms).

- A ﬁnal observation, important for our argument, is that Lemma 2.6 of [22] can be slightly


generalized to allow the ai to vary, provided they remain small in height relative to u. More precisely, we have the following lemma.

Lemma 2.1. Let ν ∈ S and κ1,κ2 be absolute positive constants. Suppose that

u = (u1,u2,u3,u4,u5) is a nontrivial solution in S-units to the equation

a1u1 + a2u2 + a3u3 + a4u4 + a5u5 = 0, satisfying log h(u) &gt; 1 and such that the (possibly variable) coeﬃcients ai (1 ≤ i ≤ 5) satisfy H(ai) ≤ κ1h(u)κ

, while the S-units uj (1 ≤ j ≤ 5) are ordered so that

2

u1 ν ≥ u2 ν ≥ u3 ν ≥ u4 ν ≥ u5 ν. Then there exist positive constants c1 and c2, depending only on S,K, κ1 and κ2, such that u3 ν ≥ c1 u1 ν e−c

2 log2 h(u).

Proof. The proof is identical to that of Lemma 2.6 in [22] as the arguments using linear forms in (complex and p-adic) logarithms go through virtually unchanged. We reproduce it here in the interests of keeping our exposition self-contained.

Case 1: Suppose ν is archimedean and let | · | be the complex absolute value with respect to the embedding associated to ν. Set

A = max{|a1|,...,|a5|,|a1|−1,...,|a5|−1}

and note that our assumption on the heights of the ai implies that A ≪ h(u)c for a suitable constant c. We have

- a1u1

- a2u2 − 1 .


3A|u3| ≥ |a1u1 + a2u2| = |a2u2| − If |a1u1| ≤ 0.9|a2u2|, then we trivially have the inequalities

|u3| ≫ A−1|u1| ≫ |u1|e−clogh(u) and hence conclude as desired – after changing constants, the same relation holds if we replace |·| by   · ν. If instead |a1u1| &gt; 0.9|a2u2|, then

- u1

- u2


- a1

- a2 ·


- (5) A|u3| ≫ A−2|u1| · log −


for a ﬁxed determination of the complex logarithm. Let w be the number of roots of unity in K, and let ε1,...,εn generate the S-units of K modulo roots of unity. Write u1/u2 as ζαb

1 ...αb

1

rn for rational integers b1,...,bn and a root of unity ζ. It remains to consider the linear form

Λ = b1 log ε1 + ··· + bn log εr + bn+1(2πi/w) + log(−a1/a2)

where we can eliminate the discrepancies between log(εb

i ) and bi log εi for each 1 ≤ i ≤ n by suitably adjusting bn+1. We now apply Theorem 4 to conclude that

i

|Λ| ≥ e−C log(eB)A

n+2

where

B = max{b1,...,bn+1}, An+2 = max{Dh(−a1/a2),|log(−a1/a2)|,0.16} and C depends on n, the degree of K and the heights of the generators of the group of S-units (one may consult, for example, [13] to see how these heights can be bounded). We have that

- B ≪ h(u1/u2) ≪ h(u), and, by our assumption on the heights of the ai, An+2 ≪ log h(u). The various implied constants can be absorbed into the single constant C above, and so, inserting this bound for |Λ| into the relation (5) derived above,


2 h(u)−Dlogh(u) ≫ |u1| · e−C

′ log2 h(u), which implies the same relation (although with new constants) if | · | is replaced by   · ν. Case 2: Suppose ν is non-archimedean, so   · ν satisﬁes the triangle inequality. We have u3 ν ≫ e−clogh(u) u1 ν ζαb

|u3| ≫ |u1| · e−C log

- a1

- a2 − 1


1 ...αb

, similar to the previous case. Note that u1 ν = u2 ν. By Theorem 5, we again have αb

r −

1

n

ν

- a1

- a2 − 1


≥ e−C logB·A

1 ...αb

r −ζ

1

n+2

n

ν

with B = max{|b1|,...,|bn|,3} and An+2 = max{h(−ζa1/a2),log p}. Here C depends on n, the degree of K, and on the rational prime p associated to the place ν. If B ≤ 3, there are only ﬁnitely many solutions to consider. Otherwise, we note that B ≪ h(u) and An+2 ≪ log(h(u)) and thus once again obtain the desired result.

- 2.2. Proof of Theorem 1. We may assume, without loss of generality, that |S| = 3. Let S = {ν1,ν2,ν3} and suppose that u = (u1,u2,u3,u4,u5) is a non-trivial solution to (2). For each 1 ≤ i ≤ 3, let (u(1i),u(2i),u(3i),u(4i),u(5i)) be permutations of (u1,u2,u3,u4,u5) satisfying


≥ u5(i)

≥ u4(i)

≥ u3(i)

≥ u(2i)

u(1i)

, 1 ≤ i ≤ 3 i.e. such that the i-th permutation lists the terms u1,...,u5 in nonincreasing order of size at νi.

νi

νi

νi

νi

νi

By Lemma 2.6 of [22] (i.e. by repeating the proof of Lemma 2.1 with constant bounds on the aj), we have that

≥ ci u1(i)

u(3i)

h(u)−d

,

i

νi

νi

for positive constants ci,di, for each 1 ≤ i ≤ 3. Thus at least three terms are large at every place. Moreover, being large at all three places contradicts the product formula unless solutions are absolutely bounded (as in [22]).

Thus, in the remaining cases, at least four terms must be large at two places each, whence at least two terms are large at the same two places. Without loss of generality, we may assume that uj and uk are large at ν1 and ν2, for some 1 ≤ j &lt; k ≤ 5. We thus have

- uj ν

1

≥ c1 u(1)1

ν1

h(u)−d

1

, uj ν

2

≥ c2 u(2)1

ν2

h(u)−d

2

- uk ν


≥ c1 u(1)1

≥ c2 u(2)1

h(u)−d

h(u)−d

, uk ν

1

2

1

2

ν1

ν2

which in turn implies the inequalities c · h(u)−d ≤ uj/uk ν

- 1 ≤ c−1 · h(u)d c · h(u)−d ≤ uj/uk ν

- 2 ≤ c−1 · h(u)d,


(6)

for appropriately chosen positive constants c and d that depend only on S. Since the product formula yields

−1, we also have

uj/uk ν

= uj/uk ν

uj/uk ν

2

1

3

- (7) 3 ≤ c−2 · h(u)2d

and thus uj and uk are of comparable size at each place in S.

By the main theorem of Hajdu [13], it is possible to choose fundamental S-units ε1,ε2 of bounded height and such that the entries of the matrix

A−1 =

log ε1 ν

1

log ε2 ν

1

log ε1 ν

2

log ε2 ν

2

−1

satisfy

- (8) A−1 ij ≤ 22−s(s − 1)!(s − 2)!


c2 · h(u)−2d ≤ uj/uk ν

6d4 log d

, where d is the degree of K over Q. Write

1 εβ

2 and uk = ζkεβ

1 εα

uj = ζjεα

2 , with ζj and ζk roots of unity in K and αℓ,βℓ ∈ Z. Further, set

2

1

2

1

γ1 = min{α1,β1} and γ2 = min{α2,β2}, and write

1 εγ

2 and u = εγ

1 εβ

2−γ2

2 + akζkεβ

1−γ1

1 εα

2−γ2

a = ajζjεα

1−γ1

2 . Since

2

1

max{αℓ − γℓ,βℓ − γℓ} = |αℓ − βℓ|, we have

|αℓ − βℓ|log max{1, εi ν} .

log a ν ≤ log aj + ak ν +

i=1,2

Finally, writing v for the column vector (α1 − β1,α2 − β2) and w for the vector (log uj/uk ν

), we have v = A−1w. Thus, recalling (6) and (8), we see that

,log uj/uk ν

2

1

log a ν ≪ log h(u) for all ν ∈ S. Here the implicit constant depends only on the number ﬁeld K, the primes in S, and the heights of the ai.

Thus, by writing a1u1+a2u2 = au, we have reduced to a four-term S-unit equation with heights of the coeﬃcients small in terms of h(u). We may therefore move to considering equations

a1u1 + a2u2 + a3u3 + a4u4 = 0 which satisfy H(aj) ≤ κ1h(u)κ

(1 ≤ j ≤ 4) for suitably chosen absolute constants κ1,κ2.

2

Again, for each 1 ≤ i ≤ 3, let (u(1i),u2(i),u3(i),u4(i)) be permutations of the uj that list them in decreasing order of size at νi. Applying Lemma 2.1 gives

2 log3 h(u),

i ≥ c1 u1(i) ν

u(3i) ν

e−c

i

for each 1 ≤ i ≤ 3, where c1 and c2 are eﬀectively computable positive constants. Now, since there are only three primes in S, at least one term uj does not occur as u4(i) for any 1 ≤ i ≤ 3. This term is consequently large at all three places. However the product formula implies

3

3

2 log3 h(u) = c31H(u)e−3c

2 log3 h(u),

u1(i) ν

e−3c

i ≥ c31

uj ν

1 =

i

i=1

i=1

and hence that H(u) is absolutely bounded. This completes the proof of Theorem 1.

We remark that we have actually proven the following somewhat stronger result (which will be of value to us later).

- Theorem 6. Let K be a number ﬁeld, S a ﬁnite set of places of K containing all inﬁnite places, and u = (u1,u2,u3,u4,u5) be a tuple of S-units with log h(u) &gt; 1. Let κ1 and κ2 be positive constants and suppose that a1,a2,...,a5 are non-zero elements of K with


H(ai) ≤ κ1h(u)κ

, for 1 ≤ i ≤ 5. If S has at most three elements and we have that a1u1 + a2u2 + a3u3 + a4u4 + a5u5 = 0,

2

where aiui + ajuj = 0 for all pairs i,j with 1 ≤ i &lt; j ≤ 5, then there is an eﬀectively computable upper bound upon H(u), depending only on K,S,κ1 and κ2.

3. Simultaneous equations

In Section 2, we were able to use lower bounds for linear forms in logarithms to deduce that the three largest terms at each place must be of comparable size. For systems of simultaneous equations, one can reduce the number of terms in each equation by Gaussian elimination and thereby win more large terms at each place. Under suitable conditions, this again allows us to match units. We describe the general argument below, which is based on similar ideas as the proof of Theorem 1.

Suppose we have a system of m equations in n units u1,...un, given by ai1u1 + ai2u2 + ··· + ainun, 1 ≤ i ≤ m,

and let A = (aij) be the corresponding matrix of coeﬃcients. Suppose also that for every place νi ∈ S we have

- (9) uk(i) νi

≥ c u1(i)

νi

h(u)−d,

i.e. that k terms are large at every place. We know that if an S-unit u satisﬁes the above inequality for |S| − 1 places, then, via the product formula, it is necessarily small at the remaining place in S. In particular, if two S-units u1 and u2 are large at the same |S| − 1 places, then they are essentially the same size at every place in S.

Write αi for the number of places in S for which ui fails to be large (in the sense of (9)). From the product formula (and using Vojta’s argument), we may assume that none of the units is large at every place of S. Our assumption (9) thus implies that

(n − k)|S| ≥

n

i=1

αi ,

where the αi are positive integers. If αi = 1 for at most |S| choices of subscript i, then it follows that

(n − k)|S| ≥ 2(n − |S|) + |S| = 2n − |S|. In other words, it follows that if

- (10) (n − k + 1)|S| &lt; 2n


then at least |S| + 1 units are small at only one place each, and consequently two units uj and uℓ (j = ℓ) are large in the sense of equation (9) at precisely the same |S| − 1 places. Once again, by the same argument as at the end of Section 2, we can write

ajuj + aℓuℓ = au

with u a unit and with log a ν ≪ log h(u) for all ν ∈ S. Thus we have succesfully reduced the number of units in the system from n to n − 1.

Let us see how to apply this matching argument to the system A = (aij). Fix a place ν ∈ S and without loss of generality assume u1 ν ≥ u2 ν ≥ ... ≥ un ν. If the leftmost m columns of A are linearly independent, then after row-reducing we may assume A has the form

  

  ,

a11 ∗ ··· ∗

... .

... . amm ∗ ··· ∗

A =

i.e. the leftmost m columns yield a diagonal matrix with each aii non-zero. In particular, so long

- as we have aiiui + ai(m+1) = 0 for some 1 ≤ i ≤ m,

then (by an application of bounds for linear forms in logarithms) at least m + 2 units are large

- at ν in the sense of (9). If any choice of m columns of A have rank m, then the above argument works for all places ν ∈ S. Criterion (11) with k = m + 2, then yields the matching inequality


- (11) (n − m − 1)|S| &lt; 2n.


Thus if all the above conditions, including the matching inequality, are satisﬁed then we can guarantee that at least two units can be matched with each other. Our next result describes a situation where matching once is suﬃcient to guarantee that the resulting system can be solved eﬀectively.

- Theorem 7. Let A = (aij) be an (n − 4) × n matrix of elements of a number ﬁeld K such that any n − 4 columns of A are linearly independent. Let S be a set of places of K containing all inﬁnite places and satisfying


|S| &lt; 2n/3. Then the solutions in S-units to the system of equations

ai1u1 + ai2u2 + ··· + ainun 1 ≤ i ≤ n − 4. can be ‘eﬀectively determined’. Proof. Fix a place ν and assume without loss of generality that u1 ν ≥ u2 ν ≥ ... ≥ un ν and that A has the form

  .

  

a11 ∗ ··· ∗

... .

... . amm ∗ ··· ∗

A =

If aiiui + ai(m+1) = 0 for some 1 ≤ i ≤ m, then as above at least n − 2 units are large at ν.

For any other place ν′ ∈ S, we rearrange the ui to be in decreasing order of size; correspondingly we must permute the columns of A to match. The leftmost n − 4 columns of this new matrix are again of rank n − 4 (by assumption), thus can again be diagonalized. This means we can repeat the argument above at any ν′ as well, and thus at least n − 2 units are large at each place of |S|. The inequality |S| &lt; (2/3)n is then precisely our matching inequality (11), implying two units uj and uℓ can be matched.

We combine columns j and ℓ of A accordingly, to obtain a new column of coeﬃcients which now depend on u, but whose heights are ‘logarithmically bounded’ in terms of h(u). Note that any n − 3 columns of A′ contain among them at least n − 4 columns of A, and thus have rank at least n − 4 (in particular A′ still has rank n − 4). Furthermore, matching could not have created a column of zeroes, since any two columns of A are linearly independent.

Finally, we note that

(n − 1) − (n − 4) − 2 |S| = |S| &lt; 2n/3 &lt; n − 1

since n &gt; 3. In summary, we have that the new matrix A′ satisﬁes all constraints of Theorem 2.13 of [22], with the small modiﬁcation that the entries are now allowed to vary up to small height. Vojta’s proof via linear forms in logarithms proceeds exactly the same for A′, thus showing that the set of all solutions can be eﬀectively determined.

All that is left is to consider the case where aiiui + ai(m+1) = 0 for all i – in this case the columns n − 3,n − 2.n − 1,n yield a system of n − 4 equations in 4 variables. If n = 5, this is a single equation in four S-units, and the condition |S| &lt; (2/3)n implies that |S| ≤ 3, whence this sub-system can also be solved eﬀectively (following [22]). If n ≥ 2, then one can row-reduce again to leave at most 3 non-zero terms in each row and thus we are only left with 3-term S-unit equations, which can all be solved eﬀectively.

One can try to apply matching to other systems of equations, under weaker constraints than |S| &lt; 2n/3. Indeed, as long as the inequality (n−m−1)|S| &lt; 2n holds, and there are no vanishing subsums, then matching can help reduce the number of units in the resulting system. However, we do not in general have a guarantee that m independent equations remain after matching – this was a crucial ingredient in the proof of Theorem 7. If, in a particular application, m independent equations can somehow be guaranteed after matching, we note that the inequality (11) gets further biased in our favour allowing us to match again. This process can be repeated iteratively.

To see an application, let ξ be an algebraic number of degree ≥ 6 such that K = Q(ξ) is Galois and totally complex, and consider the norm-form equation

NormK/Q(x0 + x1ξ + x2ξ2 + x3ξ3) = m

to be solved in rational integers x0,x1,x2,x3. This norm-form equation can be reduced to a system of unit equations satisfying the conditions of Theorem 7, thus in particular Theorem 7 implies that the heights of solutions can be eﬀectively bounded. Such equations were considered, and eﬀectively resolved following this argument, in [1]. Moreover, setting X = max{|x0|,...,|x3|}, a lower bound of the form

NormK/Q(x0 + x1ξ + x2ξ2 + x3ξ3) ≥ Xδ

for positive eﬀective δ is demonstrated in [2]. Note that not all systems considered in these two papers satisfy the criteria of Theorem 7. Nevertheless, various special properties of the speciﬁc equations in question could be gainfully exploited to allow matching to work.

We end this section by noting that there do exist systems of S-unit equations satisfying the matching inequality (11) that nevertheless remain resistant to our methods. For example, one can consider the norm-form equation

√

√

3 + w√

−7) = 1. Any solution to this equation arises from a unit u = x + y√2 + z√3 + w√

2 + z

Norm(x + y

−7 lying in the ring of integers of the ﬁeld K = Q(√2,√3,√

−7). Such a unit necessarily satisﬁes a system of 4 linear equations with coeﬃcients in K. Further, our matching inequality is also satisﬁed, since in this case S consists of only the inﬁnite places of K so |S| = 4 = n/2. Thus we are guaranteed to be able to match units, and in fact all the units can be matched in pairs to reduce from 8 terms to 4 in one step. However, if we assume w = 0 then this matching results in several vanishing subsums and the rank of the system of unit equations drops from 4 to 1 after matching. The remaining unit equation (in four units and with |S| = 4) corresponds to the norm-form equation

√

√

2 + z

3) = 1.

Norm(x + y

This equation appears widely in the literature (see [7], [17], [18]); its eﬀective resolution appears out of reach of current technology.

4. Newman’s Conjecture : preliminaries

The remainder of this paper will be devoted to proving Theorem 3. To do this, we will have need for somewhat more specialized bounds for linear forms in logarithms than those aﬀorded by Theorems 4 and 5. Speciﬁcally, we will appeal to the following results. The ﬁrst is a state-ofthe-art lower bound for linear forms in two complex logarithms due to Laurent (a special case of Corollary 2 of [14]) :

- Proposition 4.1. Let α1 and α2 be positive, real, multiplicatively independent algebraic numbers, with log α1 and log α2 positive, and

D = [Q(α1,α2) : Q]. Let b1 and b2 be positive integers. Deﬁne

Λ = |b2 log α2 − b1 log α1|. Further, let

b′ =

b1 D log A2

+

b2 D log A1

, where

log Ai ≥ max h(αi),

log αi D

,

1 D

. Here, if α is algebraic of degree d over Q, we deﬁne the absolute logarithmic height of α via h(α) =

1 d

log |a| +

d

i=1

log max{1,|α(i)|} ,

- where a is the leading coeﬃcient of the minimal polynomial of α over Z, and the α(i) are the conjugates of α. It follows that we have

log |Λ| ≥ −17.9 D4 (max{log b′ + 0.38,30/D,1})2 log A1 log A2. The second is a slightly simpliﬁed version of Theorem 2 of Bugeaud-p-adic ??

Proposition 4.2. Let p be a prime, x1/y1 and x2/y2 be nonzero rational numbers, deﬁne g to be the smallest positive integer with the property that both νp((x1/y1)g − 1) and νp((x2/y2)g − 1) are positive and assume that there exists a real number E such that

νp((x1/y1)g − 1) ≥ E &gt; 1/(p − 1). If we deﬁne

Λ =

- x1

- y1


b1

−

- x2

- y2


b2

,

- where b1 and b2 are positive integers, then we have




36.1 g E3(log p)4

(max{log b′ + log(E log p) + 0.4,6E log p,5})2 log A1 log A2, if p is odd or if p = 2 and ν2(x2/y2 − 1) ≥ 2. If p = 2 and ν2(x2/y2 − 1) ≤ 1,

νp(Λ) ≤

ν2(Λ) ≤ 208 (max{log b′ + 0.04,10})2 log A1 log A2. Here

b1 log A2

b2 log A1

b′ =

+

and A1,A2 &gt; 1 are real numbers such that log Ai ≥ max{log |xi|,log |yi|,E log p}, i = 1,2.

For our purposes, we will use these two results to derive a number of bounds speciﬁcally tailored to Newman’s Conjecture.

- Proposition 4.3. If α and β are two positive integers, with β ≥ 2, then

- (12) 2α − 3β &gt; max{2α,3β} · exp −20 log2 β . Proof. Suppose that (12) fails to be satisﬁed for integers α,β with β ≥ 2. A short calculation ensures that β ≥ 100. We thus have, applying Lemma? of Smart,
- (13) Λ &lt; 1.1 2α3−β − 1 =


1.1 2α − 3β max{2α,3β}

&lt; 1.1 exp −20 log2 β ,

where

Λ = |αlog 2 − β log 3|. We thus have

log 3 log 2 −

α β

&lt;

1.6 β exp 20 log2 β

.

From this, necessarily α/β is a convergent in the inﬁnite simple continued fraction expansion for log 3/ log2, say α/β = pi/qi. Since we have

log 3 log 2 −

pi qi

&gt;

1 (ai+1 + 2)qi2

,

where ai+1 is the (i + 1)-st partial quotient in the inﬁnite simple continued fraction expansion for log 3/ log2, it follows that we necessarily have

ai+1 &gt; 0.6 exp 20 log2 β β−1 − 2 &gt; 10181,

since β ≥ 100. A routine computation then implies that i ≥ 10000 (the largest ai+1 with i &lt; 10000 is given by a4313 = 8228), so that

(14) α &gt; β ≥ q10000 &gt; 105144. We will apply Proposition 4.1 with

b2 = α, α2 = 2, b1 = β, α1 = 3, D = 1, so that log A1 = log 3, log A2 = 1, and

b′ = β +

α log 3

&lt; 2β.

From (50), we thus have

log Λ ≥ −17.9 (1.1 + log β)2 log 3 &gt; −19.8 log2 β, contradicting (13) and (50).

- Proposition 4.4. If γ1 and γ2 are odd integers, u &gt; 105 is an integer, and we set γ = max{|γ1|,|γ2|,3},


then either 3uγ1 = γ2 or we have

ν2(3uγ1 − γ2) &lt; 17 log2 u log γ.

Proof. Suppose that u &gt; 105, that

- (15) ν2(3uγ1 − γ2) ≥ 17 log2 u logγ and that 3uγ1 = γ2. In case γ = 3, we have

|3uγ1 − γ2| ∈ {3u ± 1,3u+1 ± 1,3u ± 3,3u+1 ± 3}. As is well-known, if

3x ≡ 1 (mod 2y), for y ≥ 2, then x ≡ 0 (mod 2y−2) and hence, in particular, if x &gt; 0,

- (16) ν2(3x − 1) ≤ 2 +

log x log 2

. Further, the congruence 3x ≡ −1 (mod 2y) has no solutions for y ≥ 3. If γ = 3, it follows that 17 log2(u)log 3 ≤ ν2(3uγ1 − γ2) ≤ 2 +

log(u + 1) log 2

, contradicting u ≥ 2.

We may thus suppose that γ ≥ 5. We make the observation that either we have ν2 (3uγ1 − γ2) = 1, or

- (17) ν2 (3uγ1 − γ2) = ν2 32u − (γ2/γ1)2 − 1. We may thus apply Proposition 4.2 with p = 2,


x1 = 9, y1 = 1, x2 = ±γ2, y2 = γ1, g = 1, E = 3, b1 = u, b2 = 2, where the sign of x2 is chosen so that x2 ≡ y2 (mod 4). We thus have

log A1 = 2 log 3 and log A2 = max{log γ,3 log2}, whence

u max{log γ,3 log2}

1 log 3

b′ =

. If γ ∈ {5,7}, we thus have ν2(3uγ1 − γ2) bounded above by

+

2

u 3 log2

1 log 3

72.2 log3 9(log 2)3

+ log(3 log 2) + 0.4,18 log2

max log

. Combining this with (15) and using that u &gt; 105, we ﬁnd that

+

72.2 log3 9(log 2)3

17 log2 u logγ &lt;

log

u 3 log 2

1 log 3

+

+ log(3 log 2) + 0.4

2

.

A short calculation reveals, in this latter case, that u &lt; 2.3 × 1010 if γ = 5, while u ≤ 42 if γ = 7, the latter being a contradiction.

If we suppose that γ = 5 then, from u &gt; 105 and (15), necessarily

ν2(3uγ1 − γ2) ≥ 3200. This provides an immediate contradiction modulo 8, if

(γ1,γ2) ∈ {±(1,5),±(3,5),±(5,−5),±(5,1),±(5,3)}

and contradicts (16) and the assumption that u &lt; 2.3×1010, if (γ1,γ2) = ±(5,5). It follows, then, that

(γ1,γ2) ∈ {±(1,−5),±(3,−5),±(5,−1),±(5,−3)}. To handle these remaining cases, note that

3x ≡ −5 (mod 240) ⇒ x ≡ 205450132747 (mod 238)

and

5 · 3x ≡ −1 (mod 240) ⇒ x ≡ 69427774197 (mod 238), again contradicting u &lt; 2.3 × 1010.

It follows, then, that γ ≥ 9 and so we have ν2(3uγ1 − γ2) &lt;

72.2 log3 27(log2)4

(max{log b′ + log(3 log 2) + 0.4,18 log2})2 log γ, where now

u log γ

1 log 3

b′ =

. If we have

+

max{logb′ + log(3 log 2) + 0.4,18 log2} = 18 log2, then

72.2 × 12 log3 (log 2)2

log γ &lt; 17 log2 u logγ, since u &gt; 105. If, on the other hand,

ν2(3uγ1 − γ2) &lt;

max{log b′ + log(3 log 2) + 0.4,18 log2} = log b′ + log(3 log 2) + 0.4, we have

17 log2 u logγ &lt; 13 (log(u) + 0.3)2 log γ, again contradicting u &gt; 105.

- Proposition 4.5. If γ1 and γ2 are integers with gcd(γ1γ2,3) = 1, u &gt; 105 is an integer, and we set


γ = max{|γ1|,|γ2|,2}, then either 2uγ1 = γ2 or we have

ν3(2uγ1 − γ2) &lt; 10 log2 u log γ. Proof. Suppose that u &gt; 105,

- (18) ν3(2uγ1 − γ2) ≥ 10 log2 u logγ and 2uγ1 = γ2. If γ ≤ 4, then

2uγ1 − γ2 = 2u+δ

1

± 2δ

2

, δi ∈ {0,1,2}. If

2x ≡ 1 (mod 3y), for y ≥ 1, then x ≡ 0 (mod 2 · 3y−1) and hence, if x &gt; 0,

- (19) ν3(2x − 1) ≤ 1 +


log(x/2) log 3

. This immediately contradicts (18) if γ ≤ 4. We may thus suppose that γ ≥ 5. We apply

- Proposition 4.2 with p = 3, x1 = −8, y1 = 1, x2 = −γ2, y2 = γ1, g = 1, E = 2, b1 = u, b2 = 3,


We thus have

log A1 = 2 log 3 and log A2 = max{log γ,2 log3}, whence

3 2 log3

u max{logγ,2 log3}

b′ =

+

.

It follows that 10 log2 u logγ &lt;

36.1 4(log3)3

(max{log b′ + log(2 log 3) + 0.4,12 log3})2 log A2. If γ ∈ {5,7,8},

36.1 2(log 3)2

(max{log b′ + log(2 log3) + 0.4,12 log3})2 , so that either u ≤ 330433 and γ = 5, or u ≤ 104543 and γ = 7, or we have

10 log2 u log γ &lt;

max{log b′ + log(2 log 3) + 0.4,12 log3} = log b′ + log(2 log 3) + 0.4. In the last case, we have

36.1 2(log 3)2

10 log2 u logγ &lt;

(log(u + 3) + 0.4)2 ,

contradicting γ ∈ {5,7,8} and u &gt; 105. Arguing as in the proof of Proposition 4.4, we contradict 105 &lt; u ≤ 330433 (if γ = 5) and 105 &lt; u ≤ 104543 (if γ = 7), by checking that the smallest positive integer t for which one of

2t ± 5, 2t ± 7, 5 · 2t ± 1, 5 · 2t ± 7, 7 · 2t ± 1 or 7 · 2t ± 5 is divisible by 315 is t = 509305.

If γ ≥ 10, we have 10 log2 u &lt;

36.1 4(log3)3

(max{log b′ + log(2 log 3) + 0.4,12 log3})2 ,

whence, again from u &gt; 105, we have 10 log2 u &lt;

36.1 4(log 3)3

(log(u + 3) + 0.4)2 ,

once more contrary to u &gt; 105.

5. Newman’s Conjecture : equations with five or fewer terms

Fundamentally, Newman’s Conjecture amounts to characterizing, for small integers k ≥ 3, solutions to the equation

- (20)

k

i=1

ui = 0,

where the ui are rational numbers of the shape ±2α3β, for α and β integers. Any such k-tuple corresponds to a unique k-tuple of integers (u1,...,uk) satisfying (20) with P(ui) ≤ 3,

- (21) u1 ≥ u2 ≥ ··· ≥ uk−1 ≥ uk, gcd(u1,u2,...,uk) = 1 and u1 &gt; |uk|. We will term such a solution to (20) primitive. As previously, if a solution to (20) has the


property that i∈I ui = 0, for each proper nonempty subset I of {1,2,...,k}, we will say that such a solution has no vanishing subsums.

A starting point for us are the following two results.

- Proposition 5.1. There are precisely 4 primitive solutions to (20) in case k = 3, with P(ui) ≤ 3, given by


(u1,u2,u3) = (2,−1,−1),(3,−1,−2),(4,−1,−3) and (9,−1,−8).

Proposition 5.2. There are precisely 62 primitive solutions to (20) in case k = 4, with P(ui) ≤ 3 and no vanishing subsums, given by

(u1,u2,u3,u4) = (3,−1,−1,−1),(3,1,−2,−2),(4,−1,−1,−2),(4,1,−2,−3),(4,2,−3,−3), (6,−1,−2,−3),(6,−1,−1,−4),(6,1,−3,−4),(8,−2,−3,−3),(8,−1,−3,−4),(8,−1,−1,−6),

- (8,1,−3,−6),(9,−2,−3,−4),(9,−1,−4,−4),(9,−1,−2,−6),(9,1,−4,−6),(9,1,−2,−8),
- (9,2,−3,−8),(9,3,−4,−8),(12,−1,−3,−8),(12,−1,−2,−9),(12,1,−4,−9),(16,−3,−4,−9), (16,−1,−6,−9),(16,−1,−3,−12),(16,1,−8,−9),(16,2,−9,−9),(18,−1,−8,−9), (18,−1,−1,−16),(18,1,−3,−16),(24,1,−9,−16),(27,−3,−8,−16),(27,−2,−9,−16), (27,−1,−8,−18),(27,−1,−2,−24),(27,1,−12,−16),(27,1,−4,−24),(32,−2,−3,−27), (32,−1,−4,−27),(32,1,−9,−24),(32,1,−6,−27),(32,3,−8,−27),(32,4,−9,−27), (36,−1,−8,−27),(36,−1,−3,−32),(64,−1,−27,−36),(64,−1,−9,−54),(72,1,−9,−64), (81,−8,−9,−64),(81,−1,−32,−48),(81,−1,−16,−64),(81,−1,−8,−72),(81,1,−18,−64), (96,1,−16,−81),(128,1,−48,−81),(144,1,−64,−81),(256,−4,−9,−243),(256,−1,−12,−243), (256,3,−16,−243),(512,1,−27,−486),(512,1,−81,−432) and (729,−1,−216,−512).


The ﬁrst of these is essentially a centuries-old result of Levi ben Gershon, while the second collects Theorems 1, 2 and 3, and Lemma 5 of Tijdeman and Wang [21], Theorem 3 of Skinner [19], Theorems 1–5 of Wang [23], and Theorem 3.01 of Brenner and Foster [5].

The main result of this section is the following.

- Theorem 8. There are precisely 1431 primitive solutions to (20) in case k = 5, with P(ui) ≤ 3 and no vanishing subsums. The largest value of u1 is


u1 = 312 = 531441, corresponding to one of the tuples

(531441,2,−243,−6912,−524288), (531441,432,−1024,−6561,−524288)

or (531441,−16,−576,−6561,−524288). The full list of these solutions is available at

www.math.ubc.ca/~bennett/Newman-data. Equation (20), in case k = 5, reduces to 18 families of equations of the shape

- (22) 2a3b + 2c + 3d + 1 = 2e3f,
- (23) 2a3b + 2e3f + 2c + 1 = 3d,
- (24) 2a3b + 2e3f + 3d + 1 = 2c,
- (25) 2a + 2c + 3b + 3d = 2e3f,
- (26) 2a + 2e3f + 3b + 3d = 2c,
- (27) 2a + 2c + 2e3f + 3b = 3d,
- (28) 2a3b + 2c + 3d = 2e3f + 1,
- (29) 2a3b + 2c + 1 = 2e3f + 3d,
- (30) 2a3b + 3d + 1 = 2e3f + 2c,
- (31) 2c + 3d + 1 = 2e3f + 2a3b,
- (32) 2a3b + 2e3f + 3d = 2c + 1,
- (33) 2a3b + 2e3f + 2c = 3d + 1,


- (34) 2a3b + 2e3f + 1 = 2c + 3d,
- (35) 2a + 2c + 3b = 2e3f + 3d,
- (36) 2a + 3b + 3d = 2e3f + 2c,
- (37) 2a + 3b + 2e3f = 2c + 3d,
- (38) 3b + 3d + 2e3f = 2a + 2c and
- (39) 2a + 2c + 2e3f = 3b + 3d,

where, in each case, the exponents are nonnegative integers. For the ﬁnal 12 families (where there are two terms on the right-hand-side of the equation), to avoid vanishing subsums, we may suppose that no term on the left-hand-side equals one on the right-hand-side. Theorem 8 is an almost immediate consequence of the following (noting that primitive solutions to (20) may correspond to several solutions to equations (22)–(39)).

Theorem 9. Equations (22)–(39) have precisely the following number of solutions without vanishing subsums, in tuples of nonnegative integers (a,b,c,d,e,f) .

Equation # of solutions Equation # of solutions Equation # of solutions

- (22) 178 (28) 151 (34) 154

- (23) 127 (29) 177 (35) 298

- (24) 107 (30) 149 (36) 225

- (25) 298 (31) 161 (37) 219

- (26) 163 (32) 119 (38) 330

- (27) 191 (33) 103 (39) 302


In all cases, we have

max{a,c,e} ≤ 19 and max{b,d,f} ≤ 12.

To prove this result, we treat each of these equations in turn. We will in fact provide full details for equation (28) which will highlight all the main features of our arguments; analogous work for the other equations is available for the authors on request.

Suppose that we have a solution to equation (28) in nonnegative integers (a,b,c,d,e,f) with cd = 0 (which, in this case, is readily seen to be equivalent to the solution having no vanishing subsums). Deﬁne M1,M2 and M3 such that

{3d,2c,2a3b} = {M1,M2,M3}, as multisets, with M1 ≥ M2 ≥ M3. Let M = 2e3f and suppose that

- (40) log M &gt; 3 × 1010. It follows that

M1 &gt;

1 3

M. Applying Proposition 4.3 to M − M1,

M2 + M3 − 1 &gt; M · exp −20 log2(log M) , whence

- (41) M2 &gt;


- 1

- 2


M · exp −20 log2(log M) . Since

- 2min{a,c,e} | 3d − 1


and

we deduce the inequalities

- 3min{b,d,f} | 2c − 1,


- (42) min{a,c,e} ≤ 2 +

log d log2

and

- (43) min{b,d,f} ≤ 1 +

log(c/2) log 3

. Suppose ﬁrst that we have one of min{b,d,f} = d, or min{a,c,e} = c, or both

- (44) min{a,c,e} = a and min{b,d,f} = b. Under these assumptions, it follows from (42) and (43) that
- (45) M3 &lt;

6 log2 M log 2 log 3

. Applying Propositions 4.4 and 4.5 to the forms

M − (M3 − 1), M1 + (M3 − 1) and M2 + (M3 − 1) in each case contradicts (40), (41) and (45). By way of example, if we have (44), then

2a3b ≤ 6cd &lt;

6 log2 M log 2 log 3

,

and hence, from (40) and (41), M3 = 2a3b. Applying Proposition 4.4 to

3d + (2a3b − 1) and Proposition 4.5 to

2c + (2a3b − 1), we ﬁnd that

- (46) min{c,e} &lt; 17 log2

log M log 3

log

6 log2 M log 2 log3

and

- (47) min{d,f} &lt; 10 log2

log M log 2

log

6 log2 M log 2 log 3

,

contradicting M = 2e3f, min{2c,3d} = M2, (40) and (41). We deduce similar contradictions if either min{b,d,f} = d or min{a,c,e} = c (and, in each case, require a rather weaker assumption than (40)).

We may thus suppose that (min{a,c,e},min{b,d,f}) = (e,b) or (a,f).

In these cases, we can rewrite one of M −2c, M −3d or M1 +M2 as MM0, where M0 is a positive rational number of small naive height. To be precise, if say min{a,c,e} = e and M3 = 2a3b, we may apply Proposition 4.4 to either

(2e3f−d − 1)3d + 1 or (2e − 3d−f)3f + 1 to conclude from (41) that

- (48) min{a,c} &lt; 17 log2


log M log 3

log 2 + log2(log M) .

Combining min{2c,3d} = M2 with (40) and (41) implies that min{a,c} = a and hence, applying Proposition 4.5 to

2c + (2a3b − 1),

- (49) min{d,f} &lt; 10 log2

log M log 2

(a log 2 + b log 3).

With (40), (41), (43) and (49), this is again a contradiction. We argue similarly if min{a,c,e} = a or if M3 = 2a3b.

It remains then to handle the values of M with log M ≤ 3 × 1010, where we necessarily have

- (50) max{a,c,e} &lt; 4.33 × 1010 and max{b,d,f} &lt; 2.74 × 1010.

This requires a reasonably short if somewhat unedifying case-by-case analysis. By way of example, if, say, (min{a,c,e},min{b,d,f}) = (e,b) and M1 = 3d, it follows from (42) and (43) that e ≤ 36 and b ≤ 22. Since 3d &gt; 2e3f−1, we have either d ≤ f, so that d = f and e = 1, or we have

- 1 ≤ d − f ≤ 22. In the former case, 1 + 3f = 2c + 2a3b,


so that, from Proposition 5.2, (a,b,c,d,e,f) is one of

(1,0,1,1,1,1),(1,0,3,2,1,2),(1,1,2,2,1,2),(1,2,6,4,1,4), (2,1,4,3,1,3),(3,0,1,2,1,2) or (3,1,2,3,1,3).

In the latter case, 2e &gt; 3d−f and we have

- (51) (2e − 3d−f)3f = 2c + 2a3b − 1,


so that

(2e − 3d−f)3f ≡ −1 (mod 2a).

For each pair (e,d − f) with 2e &gt; 3d−f, 2 ≤ e ≤ 36 and 1 ≤ d − f ≤ 22, we check via Maple’s “ModularLog” function that the smallest nonnegative solution to the congruence

(2e − 3d−f)3f ≡ −1 (mod 248)

corresponds to e = 26, d − f = 1 and f = 64541949951 &gt; 2.74 × 1010. From (50), it follows that e ≤ a ≤ 47. Looping over e,d − f,a and b, we verify that the smallest positive f for which

(2e − 3d−f)3f ≡ 2a3b − 1 (mod 255)

corresponds to e = 7, a = 35, d − f = 4 and b = 2, where f = 247148451996 &gt; 2.74 × 1010. We thus have e ≤ c ≤ 54 and, since 2c ≡ 1 (mod 3b), b ≤ 4.

We now loop over 0 ≤ b ≤ 4, 0 ≤ a ≤ 47 and 1 ≤ c ≤ 54 for which 2c ≡ 1 (mod 3b) and factor

the right-hand-side of equation (51) to ﬁnd possible values for f. We then check to see if 2c + 2a3b − 1 3f

+ 3d−f

is, for some 1 ≤ d − f ≤ 22, a power of 2. In this special case, we ﬁnd precisely the further solutions with (a,b,c,d,e,f) one of

(2,1,4,4,2,3),(3,0,3,2,3,1),(3,1,2,4,2,3),(3,2,6,4,3,3),(4,1,4,4,4,2), (5,0,5,4,4,2),(6,1,10,6,3,5),(6,1,10,8,5,5),(7,1,14,8,5,6) or (7,2,6,8,5,5).

We treat the remaining cases in a similar fashion to arrive at Theorem 9; full details of our computations are again available upon request.

6. Newman’s Conjecture : vanishing subsums

For the remainder of the paper, we will always suppose that a positive integer N has the property that ω(N) ≥ 2; i.e.

+ 3d

+ 2c

3b

= 2a

+ 3d

+ 2c

3b

N = 2a

, where the ai,bi,ci and di are nonnegative integers with

2

2

2

2

1

1

1

1

,3d

,2c

3b

} = {2a

,3d

,2c

3b

{2a

}. It follows that

2

2

2

2

1

1

1

1

- (52) 2a

1

3b

1

+ 2c

1

+ 3d

1

− 2a

2

3b

2

− 2c

2

− 3d

2

= 0. We will say that such an equation has a vanishing subsum if

2a

1

3b

1

∈ {2a

2

3b

2

,2c

2

,3d

2

,2a

2

3b

2

+ 2c

2

,2a

2

3b

2

+ 3d

2

,2c

2

+ 3d

2

}.

We will begin our proof of Newman’s conjecture by deﬁning a number of families of integers N whose corresponding S-unit equations have vanishing subsums. In these cases, we will always be able to reduce equation (52) to situations where we can appeal to the results of the previous section.

We will call an integer N type I special if there exist nonnegative integers a and b with N =

- 2a + 3b. For these integers, the identities (4) guarantee that ω(N) ≥ 4, at least provide a,b ≥ 2. We say that an integer N is type II special if there exist nonnegative integers a and b such that either


- (53) N = 2a + 3bc, c ∈ {11,19}, or
- (54) N = 2ac + 3b, c ∈ {5,7}. In these cases, the identities

2a + 3b · 11 = 2 · 3b + 2a + 3b+2 = 23 · 3b + 2a + 3b+1 = 25 · 3b−1 + 2a + 3b−1, 2a + 3b · 19 = 24 · 3b + 2a + 3b+1 = 2 · 3b+2 + 2a + 3b = 29 · 3b−3 + 2a + 3b−3, 2a · 5 + 3b = 2a+2 · 30 + 2a + 3b = 2a · 3 + 2a+1 + 3b = 2a−132 + 2a−1 + 3b

and

2a · 7 + 3b = 2a+1 · 31 + 2a + 3b = 2a · 3 + 2a+2 + 3b = 2a−233 + 2a−2 + 3b ensure that ω(N) ≥ 3 for these N, if a and b are suitably large.

Finally, call an integer N type III special if there exist nonnegative integers a and b with

- (55) N = 2a + 3bc, c ∈ {5,7,13,17,25,35,43,73,97,145,259},
- (56) N = 2ac + 3b, c ∈ {11,13,17,19,25,35,41,73,97,145,259},
- (57) N = 2a3b + c, b ∈ {1,2}, c ∈ {3,9},
- (58) N = 2a3b + c, a ∈ {1,2}, c ∈ {2,4}, or
- (59) N = 2a3b + c, c ∈ {5,11,17,35,259}. The main result of this section is the following.


- Theorem 10. If N is a positive integer with ω(N) ≥ 2 and there exist two distinct representations of N such that the corresponding equation (52) has a vanishing subsum, then N is special of type I, II or III.


- If N is type I special, we have ω(N) ≤ 9 for all N, ω(N) ≤ 4 for all N ≥ 131082 and ω(N) = 4,

provided N = 2a + 3b with min{a,b} ≥ 2. The largest type I special N with ω(N) = 5,6,7,8 and 9 are 131081,19699,2315,283 and 137, respectively.

- If N is type II special, then ω(N) ≤ 9 for all N, ω(N) ≤ 3 for all N ≥ 532308 and ω(N) = 3


for all N ≥ 532308 satisfying the additional constraints a ≥ 1 if c = 5, a ≥ 2 if c = 7, b ≥ 1 if c = 11 or b ≥ 3 if c = 19.

The largest type II special N with ω(N) = 4,5,6,7,8 and 9 are 532307,20483,6665,2267,785 and 299, respectively.

If N is type III special, then ω(N) ≤ 9 for all N and ω(N) ≤ 2 for all N ≥ 76546076. The largest type III special N with ω(N) = 3,4,5,6,7,8 and 9 are 76546075, 4784137, 20995, 19699, 2267, 785 and 299, respectively.

To begin the proof of Theorem 10, observe that if equation (52) has a vanishing subsum, then one of the following occurs :

− 3d

− 2c

= 0, 3d

3b

− 2a

+ 2c

3b

2a

(60) = 0, 2a

2

2

1

2

2

1

1

1

− 3d

3b

− 2a

= 0, 3d

− 2c

+ 2c

3b

(61) = 0, 2a

2

2

2

1

2

1

1

1

− 2c

3b

− 2a

= 0, 3d

− 3d

+ 2c

3b

(62) = 0, 2a

2

2

2

1

2

1

1

1

− 3d

− 2c

= 0, 2c

3b

− 2a

+ 3d

3b

(63) = 0, 2a

2

2

1

2

2

1

1

1

− 3d

3b

− 2a

= 0, 2c

− 2c

+ 3d

3b

(64) = 0, 2c

2

2

2

1

2

1

1

1

− 3d

− 2c

3b

= 0, 2a

3b

− 2a

+ 3d

(65) = 0, 2a

2

2

1

1

2

2

1

1

− 3d

− 2c

+ 3d

= 0, 2c

3b

− 2a

3b

(66) = 0, 2c

2

2

1

1

2

2

1

1

− 3d

3b

− 2a

+ 3d

3b

= 0, 2a

− 2c

(67) = 0, 3d

2

2

2

1

1

1

2

1

− 2c

3b

− 2a

+ 2c

3b

= 0, 2a

− 3d

- (68) = 0.


2

2

2

1

1

1

2

1

We consider each of these pairs of equations in turn; this argument is carried out in Tijdeman and Wang, essentially by reducing the problem to Propositions 5.1 and 5.2. We will need to be somewhat more explicit and to appeal additionally to Theorem 9.

In case (60), necessarily d2 = 0 and hence, from Propositions 5.1 and 5.2,

(d1,c2,d2) = (1,1,0) or (2,3,0), and (a1,b1,c1,a2,b2) is one of

(a1,0,a1,a1 + 1,0),(a1,1,a1,a1 + 2,0),(a1,0,a1 − 1,a1 − 1,1), (a1,0,a1 − 3,a1 − 3,2),(a1,0,a1 + 1,a1,1),(a1,0,a1 + 3,a1,2).

We thus have, in each case, that either N is type I special or that (57) is satisﬁed, so that N is type III special.

Arguing similarly, we ﬁnd that in case (61), N is necessarily type I special. In cases (62), (64) and (65), we have N ≤ 18, while, in cases (63), (66), (67) and (68), N is either type I special, or we have equations (58), (59), either (53) or (55), and either (54) or (56), respectively.

If N is type I special, or if equations (57) or (58) are satisﬁed, then we can appeal to Theorem 9 to solve the equation

N = 2x3y + 2z + 3w

without vanishing subsums; Theorem 10 is immediate in these cases. To handle the remaining possibilities, we argue as in the proof of Theorem 9. By way of example, consider the equation

- (69) N = 2a + 3bc = 2x3y + 2z + 3w, c ∈ {5,7,11,13,17,19,25,35,43,73,97,145,259}, where we assume that
- (70) 2a  ∈ {2x3y,2z,3w,2x3y + 2z,2x3y + 3w,2z + 3w}. We have that
- (71) 2min{a,x,z} | 3bc − 3w and 3min{b,y,w} | 2a − 2z. Write

M = max{2a,3bc} and {2x3y,2z,3w} = {M1,M2,M3}, as multisets, with M1 ≥ M2 ≥ M3. Suppose initially that M satisﬁes

- (72) log M &gt; 1020.

Let us assume ﬁrst that M = 2a. Then we may apply Proposition 4.3 to M−M1 = M2+M3−3bc to conclude that

- (73) max{M2,3bc} &gt;

M

3 · exp −20 log2(log M) . If, further, M1 = 2z, then z = a − 1 and so

2a−1 + 3bc = 2x3y + 3w,

whereby min{b,y,w} = 0. Writing in each case c = 2α + 3β, for α and β nonnegative integers, with

(α,β) ∈ {(2,0),(2,1),(1,2),(2,3),(4,0),(4,1),(4,2),(3,3),(4,3),(6,2),(4,4),(6,4),(4,5)},

we thus obtain one of equations (28), (35) or (37) and can once again appeal to Theorem 9 to conclude that N ≤ 16481.

We may thus suppose that M1 ∈ {2x3y,3w}. If min{a,x,z} = x and min{b,y,w} = b, then we match 2x3y and 3w, if M3 = 2z, or 2a and 2z (if M2 = 2z), writing 2x3y + 3w = 3min{y,w}β or 2a − 2z = 2zβ, respectively. In the ﬁrst case, from (71), (72), (73) and Proposition 4.4,

- (74) 0 &lt; β &lt; 217(log logM)

2 log 259 1 + 3 · e(log logM)

2

&lt; e67(loglogM)

2

. But then applying Theorem 4 with n = 3, we ﬁnd that

log |min{y,w} log3 + log β − a log 2| &gt; −2.2 × 1011 log(ea)log β, and so, since

2a − 3min{y,w}β &gt; 2a−1 |min{y,w} log3 + log β − a log 2|, it follows that

2z &gt;

2a−1 exp(2.2 × 1011 log(ea)log β)

. Thus

- (75) z &gt; a − 1 −


2.2 × 1011 log(ea)log β log 2

&gt; 0.9a. where the last inequality is a consequence of (72) and (74). Applying Proposition 4.4 to

3min{y,w}−bβ − c, it follows that

z &lt; 17 log2(min{y,w})log β,

contradicting (72), (74) and (75). If, on the other hand, M2 = 2z, so that 2a − 2z = 2zβ with

- (76) 0 &lt; β = 2a−z − 1 &lt;

log M log 2

, we have

|2zβ − max{2x3y,3w}| &gt;

M 6 exp(2.2 × 1011 log(ez)logβ)

, whence

min{2x3y,3w} &gt;

M 6 exp(2.2 × 1011 log(ez)logβ)

. Matching 2x3y and 3w, this contradicts (72), (76) and Proposition 4.4.

Similarly, if min{a,x,z} = x and min{b,y,w} = y (so that M1 = 3w), we may apply Proposition 4.3 to 2a − 3w to conclude that

- (77) max{3bc,2z} &gt; M · exp −20 log2(log M) .

If M3 = 2z, since 3b | 2a − γ where

0 &lt; γ = 2x3y + 2z ≤ 2x+13y,

this, with (71), contradicts Proposition 4.5. If M2 = 2z and 3bc ≥ 2z, then we match 3bc and 3w, writing 3w − 3bc = 3bβ. Using Theorem 4 with n = 3 to ﬁnd a lower bound upon |2a − 3bβ|, this then implies a lower bound for z that, with (72), contradicts Proposition 4.4. If M2 = 2z &gt; 3bc, then we match 2a and 2z, apply Theorem 4 with n = 3 to |2z(2a−z − 1) − 3w| to derive a strong lower bound upon 3bc, match 3w and 3bc, and arrive at a contradiction upon combining (72) with Proposition 4.5.

Our arguments in the remaining cases (including those where 3bc &gt; 2a) are similar. After all is said and done, we are thus left to handle the values of M with

- (78) log M ≤ 1020. As in the previous section, we consider cases separately. By way of example, if


min{a,x,z} = x, min{b,y,w} = w, M = 3bc, (M1,M2,M3) = (2x3y,2z,3w), then (71) and (78) imply that w ≤ 42. For each choice of c, we use Maple’s “ModularLog” function to verify that the smallest positive integer b − w for which

3b−wc ≡ 1 (mod 274)

either does not exists or exceeds 1020, in each case, with the smallest value 105567241831233586666 corresponding to c = 25. It follows from (71) and (78) that x ≤ 73.

Using

3b−1c ≤ 2x3y ≤ 3b+1c, we have

c 3 · 2x ≤ 3y−b ≤

3c 2x

,

and hence for each pair (x,c), sharp bounds upon y −b and, in particular, leaves us with precisely 1924 triples (x,c,y − b) to consider. Writing

3bc − 2x3y = 3min{b,y}β,

and assuming that min{b,y} ≥ w, we thus have that 2min{a,z} | 3min{b,y}−wβ − 1. For each of the 1792 choices for β, we verify via Maple’s “ModularLog” function that, in each case

3min{b,y}−wβ ≡ 1 (mod 281)

implies that min{b,y} − w &gt; 1020. We thus have min{a,z} ≤ 80. We next bound max{a,z} by considering

3min{b,y}β − 3w ± 2min{a,z} (mod 290).

For each of our

1792 × 43 × 81 × 2 = 12483072 cases, we ﬁnd that necessarily max{a,z} ≤ 91. With these upper bounds in hand, it then follows from

2z − 2a + 3w = 3min{b,y}β, that, crudely, min{b,y} ≤ 56.

To ﬁnish our analysis of this case, we simply ﬁnd all solutions of equation (69) – with or without vanishing subsums – modulo the integer

N180 = gcd(2180 − 1,3180 − 1) = 439564261361225. This is computationally fairly straightforward, especially if we ﬁrst compute solutions modulo N36 = gcd(236 − 1,336 − 1) = 23350145.

Since our exponents satisfy max{a,b,x,y,z,w} &lt; 180, it is a routine matter to check whether local solutions correspond to actual solutions. In all cases, we ﬁnd that solutions without vanishing subsums have

a ≤ 21, b ≤ 10, x ≤ 18, y ≤ 10, z ≤ 21 and w ≤ 13. The largest value of N = 2a+3bc with a representation as 2x3y+2z+3w with (70) is N = 2099483. This completes the proof of Theorem 10 for this case. The other cases proceed in a similar fashion.

7. Newman’s Conjecture : six-term equations and beyond

In light of Theorem 10, to complete the proof of Theorem 3, it suﬃces to consider positive integers N for which ω(N) ≥ 2, say

+ 3d

+ 2c

3b

= 2a

+ 3d

+ 2c

3b

N = 2a

, with the ai,bi,ci and di nonnegative integers for which

2

2

2

2

1

1

1

1

,3d

,2c

3b

} = {2a

,3d

,2c

3b

{2a

}, where the corresponding S-unit equation

2

2

2

2

1

1

1

1

− 3d

− 2c

3b

− 2a

+ 3d

+ 2c

3b

2a

= 0

2

2

2

2

1

1

1

1

has no vanishing subsums. From work of Evertse [10] (see also van der Poorten and Schlickewei [16]), this equation has at most ﬁnitely many solutions. Unfortunately, we are unable to deduce an eﬀective analogue of this statement. We will instead prove the following.

- Theorem 11. If N is a positive integer with ω(N) ≥ 3 and N is not special of type I, II or III, then


- (79) N ∈ {274,473,505,1109,1595,1811,2297,2779,4403,20761}. For each of these values, we have ω(N) = 3.

Let us proceed by assuming, then, that ω(N) ≥ 3, so that

- (80) N = 2a

1

3b

1

+ 2c

1

+ 3d

1

= 2a

2

3b

2

+ 2c

2

+ 3d

2

= 2a

3

3b

3

+ 2c

3

+ 3d

3

, where again the ai,bi,ci and di are nonnegative integers and

{2a

i

3b

i

,2c

i

,3d

i

} = {2a

j

3b

j

,2c

j

,3d

j

}

for i = j, and, in each case, we will suppose that there are no vanishing subsums among the three resulting equations given by

- (81) 2a


− 3d

− 2c

3b

− 2a

+ 3d

+ 2c

3b

= 0, 1 ≤ i &lt; j ≤ 3.

j

j

j

j

i

i

i

i

Our basic goal will be to reduce one of these three equations to a ﬁve-term equation to which we can apply Theorem 6. As before, note that, if k is a positive integer, we have

ν2(3k − 1) ≤ ν2(k) + 2 and ν3(2k − 1) ≤ ν3(k) + 1. Since we are assuming that there are no vanishing subsums, it follows from (80) that

- (82) min{ai,aj,ci,cj} ≤

log |di − dj| log 2

+ 2 and min{bi,bj,di,dj} ≤

log |ci − cj| log 3

+ 1, for 1 ≤ i,j ≤ 3,i = j, whereby

- (83) 2min{a

i,aj,ci,cj} ≤

4 logN log 3

and 3min{b

i,bj,di,dj} ≤

3 logN log 2

. We will, by abuse of notation, refer to the quantities

2a

i

,3b

i

,2c

i

,3d

i

, 1 ≤ i ≤ 3 as monomials and to

2a

i

3b

i

,2c

i

,3d

i

, 1 ≤ i ≤ 3 as terms. From (83), it follows that four of the monomials 2α

1

,2α

2

,3β

1

,3β

2

in the set {2a

i

,3b

i

,2c

i

,3d

i

: 1 ≤ i ≤ 3}

are small (in that their corresponding exponents are bounded by a constant multiple of log log N). Since the monomials 2α

1

and 2α

2

correspond to diﬀerent representations of N (as do 3β

1

and 3β

2

), we may conclude that we either have two representations of N with two small monomials each, or one representation with two small monomials, while the other two representations have one small monomial each.

We will show that it is always possible to match two terms from at least one pair of equations in (80), and thus obtain a 5-term S-unit equation that we can solve eﬀectively, via Theorem 6. Note that a representation of N = 2a

i

3b

i

+ 2c

i

+ 3d

i

having two small monomials immediately implies the existence of a small term with

min{2a

i

3b

i

,2c

i

,3d

i

} ≤

4 logN log 3 ×

3 log N log 2

&lt; 16 log2 N.

If we have two representations of N, each with two small monomials (and hence at least one small term each), the corresponding equation (81) can thus be rewritten as

- (84) u1 + u2 + u3 + u4 + α = 0,


where the ui are {2,3}-units and α is an integer (the sum or diﬀerence of the two small S-units) with |α| &lt; 16 log2 N. Such an equation may be eﬀectively solved through appeal to Theorem 6.

+3d

+2c

3b

Suppose then that we have one representation of N, say N = 2a

, with two small monomials, and two other representations with one small monomial each. We may assume that

1

1

1

1

} ≥ 16 log2 N, or else reduce again to equation (84) with |α| &lt; 16 log2 N. Without loss of generality, we have 2a

,3d

,2c

3b

,2a

,3d

,2c

3b

min{2a

3

3

3

3

2

2

2

2

3 log N log 2

4 logN log 3

and 3b

≤

. Note that

≤

3

2

,3d

,2c

3b

max{2a

} &gt; N/3.

i

i

i

i

Since we assume that there are no vanishing subsums, the ci and di are necessarily distinct so that, in particular, 3d

&gt; N/3 for at most one index i and 2c

&gt; N/3 for at most two indices which must diﬀer by 1. If we have either

i

i

} = 3d

,3d

,2c

3b

and max{2a

3b

} = 2a

,3d

,2c

3b

max{2a

3

3

3

3

3

2

2

2

2

2

2

or

,2c

3b

} ∈ {2a

,3d

,2c

3b

and max{2a

} = 2c

,3d

,2c

3b

max{2a

}, then we can match terms in equation (81) with (i,j) = (2,3) to obtain an equation of the shape

3

3

3

3

3

3

3

2

2

2

2

2

- (84) with

α =

 



3b

2

β, β = 2a

2

− 3d

3−b2, |β| &lt; 8 loglog3N , if 2a

2

3b

2

,3d

3

&gt; N/3, min{2c

2

,2c

3

}, if 2c

2

,2c

3

&gt; N/3, min{2c

2

,2a

3

}, if 2c

2

,2a

3

&gt; N/3, 2a

3

β, β = 3b

3

− 2c

2−a3, |β| &lt; 3 loglog2N , if 2a

3

3b

3

,2c

2

&gt; N/3, b3 ≥ 1; in each case, eﬀectively solvable via Theorem 6. Otherwise, we necessarily have either max{2a

2

3b

2

,2c

2

,3d

2

} ∈ {2a

2

3b

2

,3d

2

} and max{2a

3

3b

3

,2c

3

,3d

3

} ∈ {2a

3

3b

3

,2c

3

}, or

max{2a

2

3b

2

,2c

2

,3d

2

} = 2c

2

and max{2a

3

3b

3

,2c

3

,3d

3

} = 3d

3

. If

2c

1

≤

4 log N log 3

and 3d

1

≤

3 logN log 2

, then we reach an equation of the shape (84) with α = 2c

1

+ 3d

1

&lt; 8 log N. Otherwise, since the representation N = 2a

1

3b

1

+ 2c

1

+ 3d

1

has two small monomials 2e and 3f, we can match the term max{2a

1

3b

1

,2c

1

,3d

1

} with either max{2a

2

3b

2

,2c

2

,3d

2

} or max{2a

3

3b

3

,2c

3

,3d

3

} in equation

(81) with either (i,j) = (1,3) or (i,j) = (2,3) to reduce to a ﬁve-term equation to which we can apply Theorem 6.

As is apparent, to carry this argument out in a completely explicit fashion, one is led to a rather involved case-by-case analysis. It is also by no means obvious that the bounds we achieve will be small enough to permit us to explicitly solve the resulting equations. We will provide full details for the case that is the most involved computationally, leading to the largest upper bounds upon our exponents, and including all the features of our approach. Speciﬁcally, we deal with the case where the three equations in (81) have no vanishing subsums and

- (85)

min{a1,a2,c1,c2} = a1, min{a2,a3,c2,c3} = a3, min{b1,b3,d1,d3} = d1, min{b2,b3,d2,d3} = b2, max{2a

1

3b

1

,2c

1

,3d

1

} = 2a

1

3b

1

, max{2a

3

3b

3

,2c

3

,3d

3

} = 2a

3

3b

3

. To treat (85), we begin by supposing that

- (86) log N ≥ 1.4 × 1028.

We consider equation (81) with (i,j) = (1,3) and match the terms 2a

1

3b

1

and 2a

3

3b

3

, noting that we cannot have a1 = a3. If a1 &gt; a3, since

min{2a

1

3b

1

,2a

3

3b

3

} &gt; N/3, necessarily b3 ≥ b1 and hence we can write

2a

1

3b

1

− 2a

3

3b

3

= 2a

3

3b

1

2a

1−a3 − 3b

3−b1 = 2a

3

3b

1

β, where β ∈ Z. If β &gt; 0, then

β &lt; 2a

1−a3 &lt;

4 logN log 3

. If, on the other hand, β &lt; 0, since 2a

3

3b

3

&lt; 2a

1

3b

1+1, we have

- (87) |β| &lt; 3 · 2a


8 log N log 3

1−a3 = 2a

1−a3+1 &lt;

1−a3 − 2a

.

β, where again |β| &lt; 8 loglog 3N . Equation (81) with (i,j) = (1,3) thus becomes

3b

= 2a

3b

−2a

3b

Similarly, if a3 &gt; a1, b1 ≥ b3 and we can write 2a

3

1

3

3

1

1

- (88) 2c

1

+ 3d

1

+ 2a3bβ − 2c

3

− 3d

3

= 0, where

- (89) 2a ≤

4 log N log 3

, 3d

1

≤

3 logN log 2

, |β| &lt;

8 log N log 3

and 3b &gt;

N log 3 12 logN

. Suppose that β &gt; 0; the case with β &lt; 0 is very similar. Then if

max{2c

1

,2a3bβ} = 2c

1

and max{2c

3

,3d

3

} = 2c

3

, the fact that d3 &gt; d1 contradicts c1 = c3. If

max{2c

1

,2a3bβ} = 2c

1

and max{2c

3

,3d

3

} = 3d

3

, then writing

3d

3

− 2a3bβ = 3b 3d

3−b − 2a = 3bβ1, we have, from (89), that 0 &lt; β1 &lt; 12 loglog 3N , and that

2c

1

+ 3d

1

− 2c

3

− 3bβ1 = 0, whence 2c

3

| β13b−d

1

−1. Appealing to Proposition 4.4, it follows that either b−d1 ≤ 105, or that

c3 &lt; 17 log2(b − d1)log(β1). In the ﬁrst case, from (89), we ﬁnd that

log

N log 2 log3 36 log2 N

&lt; 105 log 3,

whence log N &lt; 1.1 × 105, contradicting (86). In the second case,

c3 &lt; 17 log2

log N log 3

log

12 logN log 3

and hence (88) can be rewritten as

2c

1

+ β2 − 3bβ1 = 0, where β2 = 3d

1

− 2c

3

satisﬁes

- (90) log |β2| &lt;

17 log 2

log2

log N log 3

log

12 logN log 3

. In the other direction, we can apply Theorem 4 with n = 3 to deduce that

log |b log3 + log β1 − c1 log 2| &gt; −2.2 × 1011 log(ec1)log β1, whereby

- (91) |β2| = |2c


2c

1−1

− 3bβ1| &gt; 2c

1−1 |b log 3 + log β1 − c1 log 2| &gt;

. From (89) and max{2c

1

exp(2.2 × 1011 log(ec1)log β1)

,2a3bβ} = 2c

, we have

1

1

log 12 log N logN3 log 2

c1 &gt;

and hence, combining (90), (91) and 0 &lt; β1 &lt; 12 loglog 3N , we ﬁnd that log N &lt; 3×1014, contradicting

(86).

} = 2c

,3d

,2a3bβ} = 2a3bβ. If max{2c

We may thus suppose that max{2c

, we again apply Theorem 4 with n = 3 to deduce a lower bound upon

3

3

3

1

3−a . Speciﬁcally, from (89),

= 2a 3bβ − 2c

2a3bβ − 2c

3

8 logN

&gt; c3 log 2 − 2.2 × 1011 log(e(c3 − a))log

log 2a3bβ − 2c

log 3 − log 2. Since 2a3bβ − 2c

3

= 3d

− 2c

− 3d

, it follows from (89) that max{2c

,3d

} is close in size to both 2a3bβ and 2c

3

3

1

1

1

3

and 2a3bβ. To be precise, if max{2c

, or 3d

and 2c

. In particular, we can match either 2c

3

3

1

3

} = 2c

,3d

, then

1

3

1

3−c1 − 1 = 2c

2c

= 2c

− 2c

2c

β3, where

1

1

1

3

3 · 2c

8 logN log 3

3

&lt; 6 exp 2.2 × 1011 log(e(c3 − a))log

0 &lt; β3 &lt;

.

|2a3bβ − 2c3

|

We thus have from (86) that

- (92) log β3 &lt; 2.21 × 1011 (log(log(N)))2 . From

3d

1

+ 2a3bβ − 2c

1

β3 − 3d

3

= 0, since a,d3 &gt; d1, it follows that 3d

1

β3 and hence, applying Proposition 4.5 to 2c

1

(β3/3d

1

) − 1, either c1 ≤ 105, or we have

min{b,d3} − d1 &lt; 10 log2 c1 log(β3/3d

1

). From (89 and (92), it follows that

- (93) d3 &lt; 10 log2 c1 log β3 &lt; 2.22 × 1012 (log(log(N)))4 and hence the diﬀerence


3−d1 − 1) is small. Appealing once again to Theorem 4 with n = 3, we ﬁnd from

) = 2−a(3d

β − 2c

1−a(β3/3d

3b−d

1

1

&gt; 2a−13bβ (b − d1)log 3 − (c1 − a)log 2 + log(3d

3d

β/β3) and (92), that

1

3

1 log 3

d3 &gt;

(a − 1)log 2 + b log3 + log β − 4.87 × 1022 log(e(c1 − a))(log(log(N)))2 .

Combining this with (89), (93) and 2c

&lt; N contradicts (86). If, on the other hand, max{2c

1

- 1

,3d

3

} = 3d

3

, we write

- 2a3bβ − 3d


3}β4, and arguing as previously again, after a little work, contradict (86).

= 3min{b,d

3

7.1. Handling smaller values of N. To treat the remaining smaller values of N, we must work somewhat harder than in the preceding sections, employing rather more sophisticated arguments. We may suppose that

- (94) log N &lt; 1.4 × 1028. To begin, note that, from (83), 85) and (94), we have

a1 ≤ 95, a3 ≤ 95, d1 ≤ 60 and b2 ≤ 60, and

max{2a

1

3b

1

,2c

1

,3d

1

} = 2a

1

3b

1

and max{2a

3

3b

3

,2c

3

,3d

3

} = 2a

3

3b

3

. It follows that

2a

1

3b

1−1 &lt; 2a

3

3b

3

&lt; 2a

1

3b

1+1

and hence, since we have no vanishing subsums, a1 = a3. We therefore have

log 2 log 3

(a1 − a3) − 1 &lt; b3 − b1 &lt;

- log 2

- log 3


(a1 − a3) + 1 and hence, for a given pair (a1,a3), precisely two choices for b3 − b1.

To proceed, we will appeal to a result of Baker and Davenport, as it appears in Lemma 5 of Dujella and Peth˝o [8] :

Proposition 7.1. Suppose that M is a positive integer, and that κ and µ are irrational real numbers . Let p/q be a convergent in the inﬁnite simple continued fraction expansion of κ, satisfying q &gt; 6M, and let

ǫ = µq − M · κq , where  ·  denotes the distance to the nearest integer. If ǫ &gt; 0, and A,B are positive real numbers with B &gt; 1, then there is no solution to the inequality

0 &lt; mκ − n + µ &lt; AB−m, in integers m and n with

log(Aq/ǫ)

log B ≤ m ≤ M. For our purposes, if, say, a1 &lt; a3 and 3b

1−b3 &gt; 2a

3−a1, from (3b

1−b3 − 2a

3−a1)3b

3

− 2c

3−a1 =

3d

3

− 2c

- 1

− 3d

1

- 2a1


, it follows that

- (95)


− 2c

3d

- 1

− 3d

1

- 2c3


3

3−a1) − (c3 − a1)log 2. We note for future reference that if we set

1−b3 − 2a

&gt; b3 log 3 + log(3b

p = 599362460113865624518687902158 and q = 378155609259623725703103696043,

then p/q is a convergent in the inﬁnite simple continued fraction expansion of log(3)/ log(2). If 3b

1−b3 − 2a

3−a1 = 1, since q &gt; 1.4 × 1028 &gt; b3, it follows from the theory of continued fractions that

3−a1) − (c3 − a1)log 2| &gt; |q log 3 − p log 2| &gt; 3.18 × 1030 −1 If, on the other hand, 3b

|b3 log 3 − 2a

3−a1 &gt; 1, we apply Proposition 7.1 with κ = log 2log 3, µ = log(3b1−b3−2a3−a1)

1−b3 − 2a

log 2 , M = 2.02 × 1028 &gt; loglog 2N and q as above. We verify that M qτ &lt; 0.0107 and that, in each case ǫ &gt; 0. We ﬁnd further that q/ǫ &lt; 2.77 × 1031, with the largest value corresponding to a3 − a1 = 68 and b1 − b3 = 43. It follows from Proposition 7.1 that

3−a1) − (c3 − a1)log 2 &gt; 2.77 × 1031 −1

1−b3 − 2a

b3 log 3 + log(3b

and hence, in all cases,

&lt; 2.77 × 1031 3d

2c

. From

3

3

3b

3−a1)2a

1−b3 − 2a

= (3b

− 3d

− 2c

+ 3d

2c

, we therefore have

3

1

1

1

3

3

- (96) 2.77 × 1031 + 1 3d

3

&gt; (3b

1−b3 − 2a

3−a1)2a

1

3b

3

.

This provides a strong lower bound upon d3 −b3. In the worst case (when a1 = 0 and a3 ∈ {1,3}), for example, we have d3 −b3 ≥ −65. We obtain similar bounds in case a1 &gt; a3 or 3b

1−b3 &lt; 2a

3−a1. To ﬁnish, we simultaneously match the terms 2a

1

3b

1

, 2a

3

3b

3

and 3d

3

, write 2a

1

3b

1

− 2a

3

3b

3

− 3d

3

= 3min{b

1,b3,d3}β. For example, if

- (97) a1 &lt; a3, d3 &lt; b3 and 3b

1−b3 &gt; 2a

3−a1, then

β = (3b

1−b3 − 2a

3−a1)2a

1

3b

3−d3 − 1 which, with (96), provides precisely 64134 values for β, assuming (97). Note that

- (98) 3min{b

1,b3,d3}β + 3d

1

= 2c

3

− 2c

1

. Appealing to Maple’s “ModularLog” function, we ﬁnd that the congruences 3xβ ≡ −1 (mod 2112)

have, for each possible choice of β, no positive solutions x with x &lt; 1.4 × 1028. We may thus conclude that min{c1,c3} ≤ 111. Finally, we consider the congruences

2x = 2min{c

1,c3} ± 3d

1

(mod 371),

ﬁnding that we necessarily have either x ≤ 2 or x &gt; 2.02 × 1028, whereby we may conclude that max{c1,c3} ≤ 2, or that min{b1,b3,d3} ≤ 70. In either case, we conclude, after a little work, that

- (99) max{a1,b1,c1,d1} &lt; 180. As previously, we consider the general equation


3b

2a

1

1

+ 2c

1

+ 3d

1

3b

= 2a

2

+ 2c

2

2

+ 3d

2

modulo N180, ﬁnding all solutions (once again, with and without vanishing subsums). We check to see which if any of these correspond to actual values of N with, additionally a third representation, no corresponding vanishing subsums, and satisfying (85). It turns out that there are no such values of N, in this case. carrying out this argument for the remaining cases completes the proof of Theorem 11 (and hence of Theorem 3).

8. Concluding remarks

The results of Tijdeman and Wang (speciﬁcally Theorem 4 of [21]) actually deal with the more general problem of representing rational numbers N as in (3), where now the variables a,b,c,d, while still integers, are allowed to be negative. The arguments of the paper at hand apply also in this more general situation, though some of the technical details are more involved.

References

- [1] P. Bajpai, Eﬀective methods for norm-Form equations, Math. Ann. To appear.
- [2] P. Bajpai and Y. Bugeaud, Eﬀective approximation to complex algebraic numbers by algebraic numbers of bounded degree, arXiv preprint https://arxiv.org/abs/2302.05445
- [3] A. Baker, Contributions to the theory of diophantine equations I. On the representation of integers by binary forms, Philosophical Transactions of the Royal Society of London. Series A, Mathematical and Physical Sciences 263 (1968), 173–191.
- [4] E. Bombieri and W. Gubler, Heights in Diophantine Geometry, New Mathematical Monographs, Cambridge University Press, 2006.
- [5] J. L. Brenner and L. L. Foster, Exponential diophantine equations, Paciﬁc J. Math. 101 (1962), 263–301.
- [6] Y. Bugeaud and M. Laurent, Minoration eﬀective de la distance p-adique entre puissances de nombres alg´ebriques, J. Number Theory 61 (1996), 311–342.
- [7] P. Corvaja and U. Zannier, Applications of Diophantine approximation to integral points and transcendence, Vol. 212 Cambridge University Press, 2018.
- [8] A. Dujella and A. Petho˝, A generalization of a theorem of Baker and Davenport, Quart. J. Math. Oxford Ser.

(2), 49 (1998), 291–306.

- [9] P. Erd˝os and R. L. Graham, Old and new problems and results in combinatorial number theory, Monographie No. 28 de l’Enseignement Math´ematique, Kundig, Gen`eve, 1980.
- [10] J.-H. Evertse, On sums of S-units and linear recurrences, Compositio Math. 53 (1984), 225–244.
- [11] J.-H. Evertse and K. Gyo˝ry, Unit Equations in Diophantine Number Theory, Cambridge Studies in Advanced Mathematics, Cambridge University Press, 2015.
- [12] J.-H. Evertse, K. Gyo˝ry, C. L. Stewart and R. Tijdeman, S-unit equations and their applications, in : New Advances in Transcendence Theory, ed. : A. Baker, Cambridge Univ. Press, 1988.
- [13] L. Hajdu, A quantitative version of Dirichlet’s S-unit theorem in algebraic number ﬁelds, Publ. Math. Debrecen 42 (1993), 239–246.
- [14] M. Laurent, Linear forms in two logarithms and interpolation determinants. II, Acta Arith. 133 (2008), 325– 348.
- [15] E. Matveev, An explicit lower bound for a homogeneous rational linear form in logarithms of algebraic numbers. II, Izv. Math. 64 (2000), 1217–1269.
- [16] A. J. van der Poorten and H. P. Schlickewei, The growth condiitions for recurrence sequences, Macquarie Univ. Math. Rep. 82- 0041, North Ryde, Australia, 1982.
- [17] W. M. Schmidt, Norm form equations, Ann. of Math. (2) 96.3 (1972), 526–551.
- [18] W. M. Schmidt, Diophantine approximation and Diophantine equations, Springer (1996).
- [19] C. M. Skinner, On the Diophantine equation apx + bqv = c + dpzqw, J. Number Theory 35 (1990), 194–207.
- [20] R. Tijdeman and Mo Deze, Exponential diophantine equations with four terms, Indag. Mathem. 3 (1992), 47–57.
- [21] R. Tijdeman and L. X. Wang, Sums of products of powers of given prime numbers, Paciﬁc J. Math. 132 (1988), 177–193.
- [22] P. Vojta, Integral Points on Varieties, Dissertation, Harvard University, 1983.
- [23] L. X. Wang, Four terms equations. Nederl. Akad. Wetensch. Indag. Math. 51 (1989), no. 3, 355–361.
- [24] B. M. M. de Weger, Algorithms for Solving Diophantine Equations, CWI-Tract 65, Centr. Math. Comput. Sci., Amsterdam, 1989.
- [25] Kunrui Yu, P-adic logarithmic forms and group varieties I, Journal fu¨r die reine und angewandte Mathematik 502 (1998), 29–92.


Department of Mathematics, University of British Columbia, Vancouver, B.C., V6T 1Z2 Canada Email address: prajeet@math.ubc.ca

Department of Mathematics, University of British Columbia, Vancouver, B.C., V6T 1Z2 Canada Email address: bennett@math.ubc.ca

