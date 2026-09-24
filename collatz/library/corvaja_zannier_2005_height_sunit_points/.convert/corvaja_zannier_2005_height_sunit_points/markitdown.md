4002
rpA
22
]TN.htam[
2v0301130/htam:viXra
A lower bound for the height of a rational function at S-unit points
Pietro Corvaja Umberto Zannier
Abstract. Let a,b be given multiplicatively independent positive integers and let ǫ > 0. In a recent
paper written jointly also with Y. Bugeaud we proved the upper bound exp(ǫn) for gcd(an −1,bn −1);
shortly afterwards we generalized this to the estimate gcd(u−1,v−1)<max(|u|,|v|)ǫ, for multiplicatively
independent S-units u,v ∈Z. In a subsequent analysis of those results it turned out that a perhaps better
formulation of them may be obtained in terms of the language of heights of algebraic numbers. In fact, the
purposes ofthe presentpaper are: to generalizethe upper bound for the g.c.d. to pairsof rationalfunctions
other than {u−1,v−1} and to extend the results to the realm of algebraic numbers, giving at the same
time a new formulation of the bounds in terms of height functions and algebraic subgroups of G2 .
m
AMS Classification: 11J25.
Key words: Lower bounds for the height, Subspace Theorem, Linear tori.
§1 Introduction. Let a,b be given multiplicatively independent positive integers and let ǫ > 0. In the
paper [1] a nearly best-possible upper bound exp(ǫn) for g.c.d.(an −1,bn−1) was proved, as the integer
n tends to infinity. In the subsequent paper [6] we observed (see Remark 1) that the combination of those
argumentswith[1]yieldsageneralization,wherean,bn arereplacedbymultiplicativelyindependentS-units
u,v ∈Z. Namely the upper bound g.c.d.(u−1,v−1)<max(|u|,|v|)ǫ holds with finitely many exceptions.
(Full details for this can be obtained in a straightforwardway from [1] and [6], as is done in [13] and [4].)
In a subsequent analysis of those results it turned out that a perhaps better formulation of them may
be obtained in terms of the language of heights of algebraic numbers. This also suggested an extension to
general number fields. Finally, in view of possible applications (like e.g. the one in [6], where a conjecture
about the greatest prime factor of (ab+1)(ac+1) was settled) we have tried to replace u−1,v−1 with
more general functions.
In fact, the purposes of the present paper are:
(i) to generalize the upper bound for the g.c.d. to pairs of rational functions other than {u−1,v−1}
and
(ii) to extend the results to the realm of algebraic numbers, giving at the same time a new formulation
of the bounds in terms of height functions and algebraic subgroups of G2 .
m
Moreprecisely,notethata“good”upperboundforthe g.c.d. oftwointegersamountstoalowerbound
for the height of their ratio, essentially by their maximum height. With this in mind, we seek lower bounds
for the height h(ϕ(u,v)), where ϕ is a rational function and u,v run along S-units in a number field, for a
finite set S. Equivalently, we may let (u,v) run through a finitely generated group Γ ⊂G2 (Q). Our main
m
results will give, under suitable assumptions, the expected lower bounds, with the possible exceptions of
the pairs (u,v) contained in a finite union of proper algebraic subgroups (or translates) of G2 : these kind
m
of subvarieties are certainly relevant in the context; for instance, a pair (u,v) lies in some proper algebraic
subgroup of G2 if and only if u,v are multiplicatively dependent.
m
Before stating the results we observe that analogousinvestigations,from the quantitative point of view
appear in [2] (for the gratest prime factor of (ab+1)(ac+1)(bc+1)) and [3] (where some results of [7] are
in part quantified).
We immediately proceed to give the formal statements.
Theorem 1. Let Γ ⊂ G2 (Q) be a finitely generated group, p(X,Y),q(X,Y) ∈ Q[X,Y] be non constant
m
coprime polynomials and suppose that not both of them vanish at (0,0). For every positive ǫ, the Zariski
closure of the set of solutions (u,v)∈Γ to the inequality
p(u,v)
h <h(p(u,v):q(u,v):1)−ǫ·max{h(u),h(v)} (1.1)
q(u,v)
(cid:18) (cid:19)
is the union of finitely many translates of 1-dimensional subtori of G2 which can be effectively determined
m
and a finite set.
1

Note that, since h(x : y : 1) ≥ max{h(x),h(y)}, in (1.1) we can replace h(p(u,v) : q(u,v) : 1) with
max{h(p(u,v)),h(q(u,v))} (but this would lead to a weaker statement). Also, we could have replaced (1.1)
| with | the equivalent |     | inequality |     |     |     |     |     |     |     |
| ---- | -------------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
log−max{|p(u,v)|
|     |     |     |     |      | ,|q(u,v)| | }<−ǫmax{h(u),h(v)}, |     |     |     | (1.2) |
| --- | --- | --- | --- | ---- | --------- | ------------------- | --- | --- | --- | ----- |
|     |     |     |     |      | µ         | µ                   |     |     |     |       |
|     |     |     | µ∈  | X MK |           |                     |     |     |     |       |
wherelog−(·)standsformin{0,log(·)}. (Seethebeginningofnextsectionforconventionsaboutvaluations.)
Actually, the proof will go through (1.2) and we shall show later the equivalence. Note that the left
side of (1.2) is an analogue of the g.c.d. (in a sense which considers also archimedean valuations), and for
| rational | integers | it       | is precisely | its logarithm. |            |     |     |     |     |     |
| -------- | -------- | -------- | ------------ | -------------- | ---------- | --- | --- | --- | --- | --- |
| Theorem  |          | 1 easily | implies      | the following  | corollary: |     |     |     |     |     |
Corollary 1. Let Γ be as before. Then for multiplicatively independent pairs (u,v) ∈ Γ the height of the
ratio (u−1)/(v−1) verifies the asymptotic equivalence, as max{h(u),h(v)}→∞:
h((u−1)/(v−1))∼h(1:u:v).
| Note | that, | as  | before, | this is (essentially) | equivalent | to the | upper | bound |     |     |
| ---- | ----- | --- | ------- | --------------------- | ---------- | ------ | ----- | ----- | --- | --- |
log−max{|u−1|
|     |     |     |     |      | ,|v−1| | }>−ǫ·max{h(u),h(v)}, |     |     |     | (1.3) |
| --- | --- | --- | --- | ---- | ------ | -------------------- | --- | --- | --- | ----- |
|     |     |     |     |      | µ      | µ                    |     |     |     |       |
|     |     |     | µ∈  | X MK |        |                      |     |     |     |       |
valid for all ǫ and all multiplicatively independent pairs (u,v)∈Γ apart a finite set depending on ǫ and Γ.
Also, the main results of [1] and [6] are immediate consequences of this Corollary.
| Our | most | general | result | is the following |     |     |     |     |     |     |
| --- | ---- | ------- | ------ | ---------------- | --- | --- | --- | --- | --- | --- |
Main Theorem. Let f(X,Y) ∈ Q(X,Y) be a rational function and Γ ⊂ G2 (Q) be a finitely generated
m
subgroup. Denoteby T (X,Y),...,T (X,Y)the monomials appearing in thenumerator and denominator of
|     |     |     | 1   | N   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
f(X,Y) and suppose that 1∈{T 1 ,...,T N }. Then for every ǫ>0 the Zariski closure of the set of solutions
| (u,v)∈Γ | of  | the inequality |     |                        |     |                |     |         |     |       |
| ------- | --- | -------------- | --- | ---------------------- | --- | -------------- | --- | ------- | --- | ----- |
|         |     |                |     | h(f(u,v))<(1−ǫ)max{h(T |     | (u,v)),...,h(T |     | (u,v))} |     | (1.4) |
|         |     |                |     |                        |     | 1              |     | N       |     |       |
is a finite union of translates of proper subtori of G2 . Also, outside a finite union of translates of proper
m
| subtori | of G2 | , one | has |     |     |     |     |     |     |     |
| ------- | ----- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
m
|     |     |     |     |                    |     | h(u)     | h(v)   |            |     |       |
| --- | --- | --- | --- | ------------------ | --- | -------- | ------ | ---------- | --- | ----- |
|     |     |     |     | h(f(u,v))>(1−ǫ)max |     |          | ,      | .          |     | (1.5) |
|     |     |     |     |                    |     | 2deg     | f 2deg | f          |     |       |
|     |     |     |     |                    |     | (cid:26) | Y      | X (cid:27) |     |       |
We shall now explain the strategy behind our proofs. For instance, to prove our Main Theorem above,
observe first that we can reduce to the case when f is defined over a number field K and Γ is the group
(O×)2 of points whose coordinates are S-units for a certain fixed finite set of places S ⊂ M . Now, put
K
S
f(X,Y) = p(X,Y), where p,q ∈ K[X,Y] are coprime polynomials; for every point (u,v) ∈ K2, where f is
q(X,Y)
defined, the height of f(u,v) is h(f(u,v))=h(p(u,v):q(u,v)). Hence it verifies
|     | h(f(u,v))= |     |     | logmax{|p(u,v)| | ,|q(u,v)| | }   |     |     |     |     |
| --- | ---------- | --- | --- | --------------- | --------- | --- | --- | --- | --- | --- |
|     |            |     |     |                 | µ         | µ   |     |     |     |     |
µ∈ MK
X
|     |     |     | =     | log+max{|p(u,v)| | ,|q(u,v)| | }+  | log−max{|p(u,v)| |     | ,|q(u,v)| } |     |
| --- | --- | --- | ----- | ---------------- | --------- | --- | ---------------- | --- | ----------- | --- |
|     |     |     |       |                  | µ         | µ   |                  |     | µ µ         |     |
|     |     |     | µ∈ MK |                  |           |     | µ∈ MK            |     |             |     |
|     |     |     | X     |                  |           |     | X                |     |             |     |
2

|       | log+(·)=max{0,log(·)} |     |     |     |     | log−(·)=min{0,log(·)}. |     |     |       |     |     |
| ----- | --------------------- | --- | --- | --- | --- | ---------------------- | --- | --- | ----- | --- | --- |
| where |                       |     |     |     | and |                        |     |     | Hence |     |     |
h(f(u,v))≥max{h(p(u,v)),h(q(u,v))}− log−max{|p(u,v)| ,|q(u,v)| }.
µ µ
µ∈ MK
X
We then need lower bounds for max{h(p(u,v)),h(q(u,v))} and for log−max{|p(u,v)| ,|q(u,v)| }.
|     |     |     |     |     |     |     |     |     | µ∈MK | µ   | µ   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
These estimates are the object of Propositions 1 and 4 and will be proved by using in an essential way the
P
Subspace Theorem. While the techniques to prove lower bounds like in Proposition 1 are well known, to
proveupperboundsasinProposition4weneedanewmethod,introducedin[5]anddevelopedin[1]and[6],
which consists in applying the Subspace Theorem to suitable linear combinations of S-units and S-integers.
Acknowledgements. After the present paper was written, Prof. J. Silverman kindly sent us a preprint
exploring related questions. Concerning the formulations in terms of heights, he goes further than us,
relating with certain cases of Vojta’s conjecture: for instance he proves that Corollary 1 follows from the
P2
Vojta conjecture suitably applied to the blow-up of at one point. A paper of Silvermanin this respect is
1
| expected |         | soon.   |           |                     |                    |                  |     |                    |     |      |     |
| -------- | ------- | ------- | --------- | ------------------- | ------------------ | ---------------- | --- | ------------------ | --- | ---- | --- |
|          | The     | authors | are       | grateful            | to the             | referee          | for | his comments.      |     |      |     |
| §2       | Proofs. | We      | start     | by recalling        |                    | the definitions: |     |                    |     |      |     |
|          |         |         |           | log+x:=max{0,logx}, |                    |                  |     | log−x:=min{0,logx} |     | x>0. |     |
| Note     | that    | these   | functions |                     | are nondecreasing. |                  |     |                    |     |      |     |
In the sequel, K will denote a number field, M the set of places of K, M the subset of finite places;
|     |     |     |     |     |     |     |     | K   |     | 0   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
forafinite subsetS ⊂M K containingallarchimedeanplaces,letus denoteby O S the ringofS-integersand
by O× its group of units (S-units). For a place µ ∈ M , let us denote by |·| the corresponding absolute
|     | S   |     |     |     |     |     |     |     | K   | µ   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
value,normalizedwith respect toK,i.e. insuchawaythattheproductformulaholds,andtheabsoluteWeil
)∈Kn
height reads H(x)=exp(h(x))= max{1,|x| µ }. For a point x=(x 1 ,...,x n and a place µ∈M K ,
µ
put |x| = max |x | . For a point x = (x : ... : x ) ∈ P (K), put H(x) = max{|x | ,...,|x | } =
|     | µ   |     | i i µ |     |     |     | 1   | n   | n−1  | µ 1 µ | n µ |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | ---- | ----- | --- |
|     |     |     |       |     |     | Q   |     |     | Kn), |       |     |
|x| µ (where in the last term the point x is considered in and call it the height of the point x; note
| µ    |       |              |     |         |        |         |          |     |     | Q   |     |
| ---- | ----- | ------------ | --- | ------- | ------ | ------- | -------- | --- | --- | --- | --- |
| that | it is | well defined |     | in view | of the | product | formula. |     |     |     |     |
Q
We beging by stating the so called Subspace Theorem, which represents the main technical tool in the
present proofs.
Subspace Theorem. Let S bea finiteset of absolute values of anumber field K, including thearchimedean
ones. For µ∈S, let L ,...,L be linearly independent linear forms in N variables, defined over K; let
|       |      |     |          | 1,µ | N,µ |        |      |      |                   |     |     |
| ----- | ---- | --- | -------- | --- | --- | ------ | ---- | ---- | ----------------- | --- | --- |
| δ >0. | Then | the | solution | P   | =(x | ,...,x | )∈KN | \{0} | to the inequality |     |     |
|       |      |     |          |     | 1   |        | N    |      |                   |     |     |
N
|     |     |     |     |     |     |     | |L  | (P)| |             |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | ----------- | --- | --- |
|     |     |     |     |     |     |     |     | j,µ  | µ <H(P)−N−δ |     |     |
|P| µ
µ∈Si=1
|     |           |          |          |          |           | Y         | Y      |           |             |     |     |
| --- | --------- | -------- | -------- | -------- | --------- | --------- | ------ | --------- | ----------- | --- | --- |
| are | contained | in       | finitely | many     | proper    | subspaces |        | of KN.    |             |     |     |
|     | For       | a proof, | see      | [11,12]. |           |           |        |           |             |     |     |
|     | In the    | sequel,  | we       | shall    | also make | use       | of the | following | two lemmas: |     |     |
Lemma 1. Let K˜ be a number field, ϕ(T)∈K˜(T) be a rational function of degree d. Then for t∈K˜,
H(ϕ(t))≫H(t)d,
where the constant appearing implicitely in the symbol ≫ can be effectively determined.
The proof of Lemma 1 can be found for instance in [9]: it is a very particular case of Theorem B.2.5 of
[9].
3

Lemma 2. Let {T (X,Y),...,T (X,Y)} be a set of non constant monomials in X,Y and suppose that
|     |     | 1   |     | M   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
deg T ≤d ,deg T ≤ d for i =1,...,M. Suppose also that the intersection of the M subgroups defined
| X i | 1   | Y i | 2   |     |     |     |             |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | (u,v)∈(K×)2 |     |     | G2  |     |
by the equations T i (X,Y)=1 is zero-dimensional. Let be an algebraic point of . Then
m
|     |     |     |         |                |     |          |     | 1   | h(u) h(v) |          |     |
| --- | --- | --- | ------- | -------------- | --- | -------- | --- | --- | --------- | -------- | --- |
|     |     |     | max{h(T | (u,v)),...,h(T |     | (u,v))}≥ |     | max | ,         | .        |     |
|     |     |     |         | 1              |     | M        |     |     |           |          |     |
|     |     |     |         |                |     |          |     | 2   | d 2 d     | 1        |     |
|     |     |     |         |                |     |          |     |     | (cid:26)  | (cid:27) |     |
Proof. Denote by T ⊂ Z2 the set of exponents (i,j) appearing in the monomials T ,...,T . The group
1 M
Z2
generated by T in is of rank two by our assumption. Hence the set T contains two linearly independent
points (i ,i ),(j ,j ). Hence Xd =(Xi1Yi2)j2(Xj1Yj2)−i2 where d=i j −i j 6=0. By substituting X,Y
|        | 1 2             | 1 2 |                   |     |        |                |         |                           | 1 2 2 | 1   |     |
| ------ | --------------- | --- | ----------------- | --- | ------ | -------------- | ------- | ------------------------- | ----- | --- | --- |
| by u,v | and considering |     | the corresponding |     | height | one            | obtains |                           |       |     |     |
|        |                 |     | |·h(ui1vi2)+|i    |     |        | |·h(uj1vj2)≤2d |         | max{h(ui1vi2),h(uj1vj2)}. |       |     |     |
|d|·h(u)≤|j
|     |     |     | 2   |     |     | 2   |     | 2   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1h(u).
Hence the maximum of the heights of the monomials is bounded from below by Of course the
2 d2
| analogous | inequality | holds | for h(v), | thus | proving | the | lemma. |     |     |     |     |
| --------- | ---------- | ----- | --------- | ---- | ------- | --- | ------ | --- | --- | --- | --- |
The following proposition is essentially a corollary of Evertse’s paper [8]. For the readers’ convenience,
| we give | here a | complete | proof. |     |     |     |     |     |     |     |     |
| ------- | ------ | -------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Proposition 1. Let S ⊂ M and Γ ⊂ G2 (Q) be as above, f(X,Y) ∈ K[X,Y,X−1,Y−1] be a regular
|     |     |     | K   |     |     | m   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
function on G2 . Denote by T (X,Y),...,T (X,Y) the monomials in X,X−1,Y,Y−1 which appear in f
|     | m   |     | 1   |     |     | N   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and suppose that 1∈{T ,...,T }. Let ǫ>0 be fixed. Then the solutions (u,v)∈Γ to the inequality
|     |     |     | 1 N                    |     |     |     |                  |     |           |     |       |
| --- | --- | --- | ---------------------- | --- | --- | --- | ---------------- | --- | --------- | --- | ----- |
|     |     |     | h(f(u,v))<(1−ǫ)max{h(T |     |     |     | 1 (u,v)),...,h(T |     | N (u,v))} |     | (2.1) |
lie in the union of finitely many translates of 1-dimensional subtori of G2 , which can be effectively deter-
m
mined, and a finite set. The same conclusion holds for the solutions to the inequality
|     |     |     |     | log−|f(u,v)| |     |     | <−ǫmax{h(u),h(v)}. |     |     |     | (2.2) |
| --- | --- | --- | --- | ------------ | --- | --- | ------------------ | --- | --- | --- | ----- |
µ
µ∈S
X
The idea of the proof is two-fold: first, by an application of the Subspace Theorem, we obtain that the
solutions to the above inequality belong to the union of finitely many proper subgroups. Then, a Liouville-
type argument enables to bound the degree of the minimal equations satisfied by any solution.
Proof of Proposition 1. We shall first prove our contention for the solutions to the inequality (2.1). Let us
write
|     |     |     | f(X,Y)= |     |     | a XiYj | =b  | T +...+b | T   |     |     |
| --- | --- | --- | ------- | --- | --- | ------ | --- | -------- | --- | --- | --- |
|     |     |     |         |     |     | i,j    |     | 1 1      | N N |     |     |
(i,Xj)∈T
where T ⊂Z2 is a finite set of cardinality N and, for (i,j)∈T, a ∈K× are nonzero algebraicnumbers in
i,j
| K ordered | as b | ,...,b | .   |     |     |     |     |     |     |     |     |
| --------- | ---- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|           |      | 1 N    |     |     |     |     |     |     |     |     |     |
We first treat the (easier) case where T is contained in a line of Z2. In this case, there exists a rational
| function | ϕ(T)∈K[T, |     | 1] and a pair | (i  | ,j ) such | that | identically |     |     |     |     |
| -------- | --------- | --- | ------------- | --- | --------- | ---- | ----------- | --- | --- | --- | --- |
|          |           | T   |               |     | 0 0       |      |             |     |     |     |     |
f(u,v)=ϕ(ui0vj0).
Also, for (u,v) ∈ G2 (K), deg(ϕ)·h(ui0vj0) ≥ max{h(T (u,v)),...,h(T (u,v))}. So, by Lemma 1, there
|     |     | m   |     |     |     |     | 1   |     | N   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(u,v)∈G2
| exists a | computable | constant | c such | that | for | all |     | (K) |     |     |     |
| -------- | ---------- | -------- | ------ | ---- | --- | --- | --- | --- | --- | --- | --- |
m
|          |            |       | h(f(u,v))≥max{h(T |         |                | (u,v)),...,h(T |       |              | (u,v))}−c. |     |     |
| -------- | ---------- | ----- | ----------------- | ------- | -------------- | -------------- | ----- | ------------ | ---------- | --- | --- |
|          |            |       |                   |         |                | 1              |       | N            |            |     |     |
| Then, if | inequality | (2.1) | holds, the        | above   | lower          | bound          | gives |              |            |     |     |
|          |            |       |                   | max{h(T | (u,v)),...,h(T |                |       | (u,v))}≤c/ǫ. |            |     |     |
|          |            |       |                   |         | 1              |                | N     |              |            |     |     |
4

This impliesthatthe pair(u,v)is containedinafinite translateofa subtorusofG2 definedbyanequation
m
of the form
ui0vj0
=λ
where λ∈K is an algebraic number with h(λ)≤c/ǫ. This implies our contention in that particular case.
We now consider the generic case where the subset T ⊂Z2 is not contained in a line.
As we have already remarked, we can choose a finite set S of places of K containing the archimedean
onessuchthatthesubgroupΓiscontainedin(O×)2. Now,foreachsolution(u,v)∈(O×)2
ofthe inequality
|     |     |     |     |     | S   |     |     |     | S   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(2.1) and each µ∈S, let k(u,v;µ) be an index in {1,...,N} for which the quantity |T (u,v)| is maximal.
|     |     |     |     |     |     |     |     |     | k µ |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
By partitioning the set of solutions of inequality (2.1) in at most N subsets, and working separately
with each subset, we can suppose that for each µ∈S, k(u,v;µ)=:k does not depend on (u,v).
µ
Let us define, for each µ ∈S, N linearly independent linear forms in T ,...,T as follows: for i6=k ,
|       |                  |         |         |      |             |     |     | 1 N |     | µ   |
| ----- | ---------------- | ------- | ------- | ---- | ----------- | --- | --- | --- | --- | --- |
| put L | i,µ =T i , while | for i=k | µ , put |      |             |     |     |     |     |     |
|       |                  |         |         | L    | =b T +...+b |     | T . |     |     |     |
|       |                  |         |         | kµ,µ | 1 1         | N   | N   |     |     |     |
Note that for each µ∈S, the above defined linear forms are indeed independent, since all coefficients b i are
nonzero.
Forasolution(u,v)∈(O×)2oftheinequality(2.1)weputP =P(u,v)=(T (u,v),...,T (u,v))∈ON,
|     |     |     |     |     |     |     |     | 1   | N   | S   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
S
so that for each µ ∈ S we have L (P) = f(u,v). Note that, by Lemma 2 and the assumption that T is
kµ,µ
notcontainedin aline, the heightofP tends to infinity oneveryinfinite sequenceofpoints (u,v)∈K2. We
| now consider | the double | product |     |     |     |     |     |     |     |     |
| ------------ | ---------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
N
|     |     |     |     |     | |L  | i,µ (P)| µ |     |     |     |       |
| --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | ----- |
|     |     |     |     |     |     |            | ;   |     |     | (2.3) |
|P|
µ
µ∈Si=1 Y Y
anapplicationofthe Subspace Theoremtothe abovedouble productwillgivewhatwewant. We note that,
since the coordinates of P are S-integers (in fact even S-units), the quantity |P| equals the height
|      |              |              |     |              |         |     |     | µ∈S | µ   |     |
| ---- | ------------ | ------------ | --- | ------------ | ------- | --- | --- | --- | --- | --- |
| H(P) | of P. We can | then rewrite | the | above double | product | as  |     |     |     |     |
Q
|     | N   |      |     |     |     |     | N   |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | |L  | (P)| |     |     |     |     |     |     |     |     |
i,µ µ =H(P)−N ·( |f(u,v)| )·( |T (u,v)| )· |T (u,v)−1| . (2.4)
|     |     |     |     |     | µ   |     | i   | µ kµ,µ | µ   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- |
|P| µ
|     | µ∈Si=1 |     |     | µ∈S |     | µ∈Si=1 |     | µ∈S |     |     |
| --- | ------ | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
|     | Y Y    |     |     | Y   |     | Y Y    |     | Y   |     |     |
Clearly,theinequality |f(u,v)| ≤H(f(u,v))holdsandbyassumption(2.1)wealsohaveH(f(u,v))<
|     |     | µ∈S |     | µ   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(u,v))}1−ǫ.
max{H(T 1 (u,v)),...,H(T N In turn, since by assumption 1 ∈ {T 1 ,...,T N }, the height of P is
Q
larger then the maximum of the heights of its coordinates. Then from (2.1) it follows that H(f(u,v)) <
H(P)1−ǫ.
Alsothethirdfactorin(2.4)equals1sincealltheT (u,v)areS-units. Thelastfactor |T (u,v)|
|     |     |     |     |     |     | i   |     |     | µ∈S kµ,µ | µ   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- |
is equal to the height H(P), by the choice of the k . Hence the double product (2.3) can be bounded as
µ
Q
N
|     |     |     |     |     | |L i,µ (P)| | µ   |     |     |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- |
≤H(P)−N−ǫ.
|P|
µ
µ∈Si=1
Y Y
The Subspace Theorem, applied with δ = ǫ, asserts that the points P arising from the solutions (u,v) to
the inequality (2.1) lie in finitely many hyperplanes. Then we obtain finitely many equations of the form
K¯[X,Y];
ψ j (u,v)=0 (j =1,...,M), such that: (i) ψ j (X,Y) (j =1,...,M) are irreducible polynomials in
(ii) all but finitely many solutions of (2.1) satisfy one of these equations and (iii) each such equation has
infinitely many solutions in S-units (u,v) ∈ (O×)2. By a Theorem of Lang [10, Tm. 7.3, p. 207], each
S
equation ψ (X,Y) = 0 defines a translate of a proper subtorus. Every translate of a proper subtorus is
j
| either | a point or a curve | defined | by  | an equation | of the | form |     |     |     |       |
| ------ | ------------------ | ------- | --- | ----------- | ------ | ---- | --- | --- | --- | ----- |
|        |                    |         |     |             | UpVq   | =w   |     |     |     | (2.5) |
K×.
for coprime p,q and nonzero w ∈ Our next goal is to show that the pairs (p,q) such that infinitely
many solutions of (2.1) satisfy the above equation (2.5) can be effectively determined.
5

Fix such a translate, givenby (2.5), and suppose it contains infinitely many solutions (u,v)∈(O×)2 to
S
| the inequality |     | (2.1). | For each (u,v)∈(O×)2, |     |     | write |     |     |     |     |     |
| -------------- | --- | ------ | --------------------- | --- | --- | ----- | --- | --- | --- | --- | --- |
S
|     |     |     |     |     | u=tq, |     | v =s−p |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | ------ | --- | --- | --- | --- |
where t,s lie in a fixed number field K˜. The relation upvq = w can be rewritten as (t/s)pq = w; so that
(t/s)p is a q-th root of w. Select one such root w. We obtain the parametrization
u=tq
(2.6)
=wt−p
(v
| Then, | using | the | above parametrization, |     |     | we can | write |     |     |     |     |
| ----- | ----- | --- | ---------------------- | --- | --- | ------ | ----- | --- | --- | --- | --- |
f(u,v)=f(tq,wt−p)=:ϕ(t), (2.7)
ϕ(t)∈K˜(t).
| for a rational |      | function |                   |       |          |       |                |     |      |     |     |
| -------------- | ---- | -------- | ----------------- | ----- | -------- | ----- | -------------- | --- | ---- | --- | --- |
| Note           | that | in our   | case the function |       | ϕ(t) in  | (2.7) | can be written |     | as   |     |     |
|                |      |          |                   | ϕ(t)= |          | a     | wjtqi−pj       | =   | c tl |     |     |
|                |      |          |                   |       |          | i,j   |                |     | l    |     |     |
|                |      |          |                   |       | (i,Xj)∈T |       |                | l∈Z |      |     |     |
X
| where, | for every | l∈Z, |     |     |     |     |     |     |     |     |     |
| ------ | --------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
wj,
|     |     |     |     |     | c l = |           | a       | i,j |     |     |     |
| --- | --- | --- | --- | --- | ----- | --------- | ------- | --- | --- | --- | --- |
|     |     |     |     |     |       | (i,j)∈TX: | qi−pj=l |     |     |     |     |
the last sum running over those pairs (i,j) ∈ T with qi−pj = l. Since the degree d of ϕ(t) is at least
| max{|l|:c | 6=0}, | Lemma | 1 implies | that |     |     |     |     |     |     |     |
| --------- | ----- | ----- | --------- | ---- | --- | --- | --- | --- | --- | --- | --- |
l
|     |     |     | h(f(u,v))=h(ϕ(t))≥max{|l|:c |     |     |     |     | l 6=0}h(t)+O(1) |     |     |     |
| --- | --- | --- | --------------------------- | --- | --- | --- | --- | --------------- | --- | --- | --- |
Now, if l = qi−pj, for a pair (i,j) ∈ T, the height of the corresponding monomial uivj is |l|h(t)+O(1).
Hence, if all the coefficients c l , for l of the form l =qi−pj for at least one (i,j)∈T, are nonzero, we have
the inequality
|     |     |     | h(f(u,v))≥max{h(T |     |     | (u,v)),...,h(T |     | (u,v))}+O(1) |     |     |     |
| --- | --- | --- | ----------------- | --- | --- | -------------- | --- | ------------ | --- | --- | --- |
|     |     |     |                   |     |     | 1              |     | N            |     |     |     |
which contradicts (2.1) for large values of max{h(T (u,v)),...,h(T (u,v))} (recall that by Lemma 2 such
|     |     |     |     |     |     | 1   |     | N   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a maximum does tend to infinity, so we indeed obtain a contradiction with the hypothesis that the given
subgroups contains infinitely many solutions of (2.1)). Hence some c must vanish, which means that, after
l
the substitution (2.6), some cancellation occurs among the monomials T ,...,T . This fact implies that
|     |     |     |     |     |               |     |     |     | 1   | N        |     |
| --- | --- | --- | --- | --- | ------------- | --- | --- | --- | --- | -------- | --- |
|     |     |     |     |     | (i,j),(i′,j′) |     |     |     |     | qi′−pj′, |     |
there exist two distinct pairs of exponents ∈T such that qi−pj = so (p,q) verifies a
| (non trivial) | equation |     | of the form |     |     |     |     |     |     |     |     |
| ------------- | -------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
q(i−i′)−p(j−j′)=0.
Each such equation has exactely two solutions in coprime integers p,q ∈ Z, which can be effectively deter-
| mined. | This proves | the | first contention |     | in Proposition |     | 1.  |     |     |     |     |
| ------ | ----------- | --- | ---------------- | --- | -------------- | --- | --- | --- | --- | --- | --- |
We shall now obtain the same conclusion under assumption (2.2). Chosing linear forms as before, we
arrive again at equality (2.4). As we have already remarked, the third factor equals 1, since T (u,v) are
i
S-units for all i=1,...,N. The product of the second and fourth factors in (2.4) can be rewritten as
(u,v)−1|
|     | (   | |f(u,v)| | )     | |T   |     | =   | min{1,|f(u,v)| |     | } · |     |     |
| --- | --- | -------- | ----- | ---- | --- | --- | -------------- | --- | --- | --- | --- |
|     |     |          | µ     | kµ,µ |     | µ  |                |     | µ  |     |     |
|     |     | µ∈S Y    | µ∈S Y |      |     |     | µ∈S Y          |     |     |     |     |
|     |     |          |       |      |     |    |                |     |    |     |     |
(u,v)−1|
|     |     |     |     |     |     |       | max{1,|f(u,v| |     | )} ·  | |T   | .   |
| --- | --- | --- | --- | --- | --- | ----- | ------------- | --- | ----- | ---- | --- |
|     |     |     |     |     |     |      |               |     | µ    | kµ,µ | µ   |
|     |     |     |     |     |     | µ∈S Y |               |     | µ∈S Y |      |     |
|     |     |     |     |     |     |      |               |     |      |      |     |
6

| Clearly, | for every µ∈S, |     |               |            |                |            |             |     |     |
| -------- | -------------- | --- | ------------- | ---------- | -------------- | ---------- | ----------- | --- | --- |
|          | max{1,|f(u,v)| |     | µ }≤max{1,|N| | µ }·max{|b | 1 | µ ,...,||b | N | µ }·|T | kµ,µ (u,v)| | µ , |     |
so we have
(u,v)−1|
|          |                 |         | max{1,|f(u,v)| | }                | |T               | =O(1). |      |     |     |
| -------- | --------------- | ------- | -------------- | ---------------- | ---------------- | ------ | ---- | --- | --- |
|          |                 |        |                | µ               | kµ,µ             | µ      |      |     |     |
|          |                 |         | µ∈S Y          |                  | µ∈S Y            |        |      |     |     |
|          |                 |        |                |                 |                  |        |      |     |     |
| Now from | (2.4) we obtain | (recall | that           | the third factor | in (2.4) equals  | 1)     |      |     |     |
|          |                 |         | N |L           | (P)|             |                  |        |      |     |     |
|          |                 |         | i,µ            | µ ≪H(P)−N        |                  |        |      |     |     |
|          |                 |         |                |                  | · min{1,|f(u,v)| |        | µ )} |     |     |
|P|
µ
|     |     | µ∈Si=1 Y | Y   |     | µ∈S Y |     |     |     |     |
| --- | --- | -------- | --- | --- | ----- | --- | --- | --- | --- |
where the constant implicit in the symbol ≪ does not depend on (u,v). The inequality (2.2) reads
)}<max{H(u),H(v)}−ǫ.
min{1,|f(u,v)|
µ
µ∈S Y
Clearly, H(P) ≤ max{H(u),H(v)}D for a positive constant D (which can be taken to be 2max{|i|+|j| :
| (i,j)∈T}). | Then from | the | last displayed | inequality | we obtain |     |     |     |     |
| ---------- | --------- | --- | -------------- | ---------- | --------- | --- | --- | --- | --- |
N
|     |     |     |     | |L i,µ (P)| | µ   |     |     |     |     |
| --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- |
≪H(P)−N−ǫ/D.
|P|
µ
µ∈Si=1
Y Y
The Subspace Theorem, applied with δ = ǫ/(2D), say, asserts that all points P(u,v) are contained in the
union of finitely many hyperplanes. The final argument to obtain the conclusion is exactely the same as in
| the previous | case, so | we do not | repeat | it. |     |     |     |     |     |
| ------------ | -------- | --------- | ------ | --- | --- | --- | --- | --- | --- |
Ournextgoalistoprovean“explicit”versionofCorollary1,whichwillbeusedinthesubsequentproofs
of Theorem1 and the Main Theorem. Corollary1 can be refrasedby sayingthat if the ratio (u−1)/(v−1)
has “small” height, where u and v belong to a given finitely generated multiplicative group, then, apart
finitely many exceptions, the pair (u,v) verifies a multiplicative dependence relation, i.e. a relation of the
form
up·vq
=1
for a vector (p,q) ∈ Z2\{(0,0)}. In other words, the point (u,v) ∈ G2 belongs to a one-dimensional sub-
m
group. Note thatifuandv arenotbothrootsofunity, thenvectors(p,q)∈Z2 suchthatthe aboverelation
holds form a rank-one subgroup. The following Proposition 2 quantifies the above mentioned Corollary, in
the sense that it permits to explicitely obtain the dependence relations satisfied by all but finitely many
| exceptions | to the inequality |     | (1.3). |     |     |     |     |     |     |
| ---------- | ----------------- | --- | ------ | --- | --- | --- | --- | --- | --- |
Let be a number field, a finite set of places as before and a real number. All but
| Proposition   | 2.        | K           |     | S                 |     |     | ǫ>0 |     |     |
| ------------- | --------- | ----------- | --- | ----------------- | --- | --- | --- | --- | --- |
| finitely many | solutions | (u,v)∈(O×)2 |     | to the inequality |     |     |     |     |     |
S
|     |     |     | log−max{|u−1| | ,|v−1| | }<−ǫ·max{h(u),h(v)} |     |     |     | (2.8) |
| --- | --- | --- | ------------- | ------ | ------------------- | --- | --- | --- | ----- |
|     |     |     |               | µ      | µ                   |     |     |     |       |
µ∈ MK
X
are contained in finitely many 1-dimensional subgroups of G2 which can be effectively determined. Namely
m
|     |     |     |     | up =vq |     |     | max{|p|,|q|}≤ǫ−1. |     |     |
| --- | --- | --- | --- | ------ | --- | --- | ----------------- | --- | --- |
they are defined by an equation of the form for coprime integers p,q with
Proof of Proposition 2. Let us suppose that (u ,v ) is an infinite sequence in (O×)2 verifying the above
|     |     |     |     | i i |     |     | S   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Z2
inequality (2.8). We shall prove the existence of finitely many pairs (p,q) ∈ \{(0,0)} such that for all
but finitely many indices, u and v verifie one dependence relation of the form upvq = 1 (in particular for
|     |     | i   | i   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
7

all but finitely many indices, u ,v are multiplicatively dependent). We shall later show how to bound the
i i
size of p and q. In the sequel, we will drop the index i for convenience of notation.
First of all, notice that by Ridout’s theorem (the case N = 2 of the above Subspace Theorem) for all
| but finitely | many    | (u,v)∈Γ     |      | we have        |      |       |             |             |     |           |     |     |
| ------------ | ------- | ----------- | ---- | -------------- | ---- | ----- | ----------- | ----------- | --- | --------- | --- | --- |
|              |         | min{1,|u−1| |      | }>H(u)−ǫ,      |      |       | and         | min{1,|v−1| |     | }>H(v)−ǫ. |     |     |
|              |         |             |      | µ              |      |       |             |             |     | µ         |     |     |
|              |         | µ∈S         |      |                |      |       |             | µ∈S         |     |           |     |     |
|              |         | Y           |      |                |      |       |             | Y           |     |           |     |     |
| Hence we     | clearly | have        | that | apart finitely | many | pairs | (u,v)∈(O×)2 |             |     |           |     |     |
S
ǫ
|     |     |     |     | log−max{|u−1| |     | ,|v−1| | }>− | ·max{h(u),h(v)}; |     |     |     |     |
| --- | --- | --- | --- | ------------- | --- | ------ | --- | ---------------- | --- | --- | --- | --- |
|     |     |     |     |               |     | µ      | µ   |                  |     |     |     |     |
2
µ∈S
X
| so all but | finitely | many | solutions | of (2.8) | also | verify |     |     |     |     |     |     |
| ---------- | -------- | ---- | --------- | -------- | ---- | ------ | --- | --- | --- | --- | --- | --- |
ǫ
log−max{|u−1| ,|v−1| }= logmax{|u−1| ,|v−1| }<− ·max{h(u),h(v)}. (2.8′)
|         |     |     | µ   | µ   |         |     |     | µ   | µ   |     | 2   |     |
| ------- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
| µ∈XMK\S |     |     |     |     | µ∈XMK\S |     |     |     |     |     |     |     |
We cansuppose (since the expressions(2.8) , (2.8’)aresymmetric inu,v) that H(v)≥H(u). Let us denote
by S+ (resp. S−), the subset of S made up of those absolute values µ such that |v| > 1 (resp. |v| ≤ 1).
|     |     |     |     |     |     |     |     |     |     |     | µ   | µ   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
S+,S−,
Since there are only finitely many choices for the pair we can partition the solutions in a finite
number of subsets for which S+ and S− are constant. From now on, we shall work separately with each
subset.
(O×)2,
Now the proof follows the same lines as [6]. Let (u,v) be a pair in satisfying inequality (2.8’).
S
| We write, | for | a positive | integer | j,  |     |     |     |     |     |     |     |     |
| --------- | --- | ---------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
uj −1
|     |     |     |     |     | z   | j (u,v)=z | j := | .   |     |     |     | (2.9) |
| --- | --- | --- | --- | --- | --- | --------- | ---- | --- | --- | --- | --- | ----- |
v−1
Note that
·(uj−1+...+u+1).
|                |     |     |              |     | z j =z   | 1   |     |     |     |     |     | (2.10) |
| -------------- | --- | --- | ------------ | --- | -------- | --- | --- | --- | --- | --- | --- | ------ |
| Fix an integer |     | h>0 | and consider | the | identity |     |     |     |     |     |     |        |
v−h
|     |     |     | 1   | 1       | 1   | 1                  |     |     |     |       |          |     |
| --- | --- | --- | --- | ------- | --- | ------------------ | --- | --- | --- | ----- | -------- | --- |
|     |     |     |     | = ·     |     | = 1+v−1+...+v−h+1+ |     |     |     |       | .        |     |
|     |     |     | v−1 | v 1−v−1 |     | v                  |     |     |     | 1−v−1 |          |     |
|     |     |     |     |         |     | (cid:18)           |     |     |     |       | (cid:19) |     |
Let us fix a second integer k >0. Then for j ∈{1,...,k} we obtain, on multiplying by uj −1 in the above
identity,
v−h−1
|           |     |      |        | z =(uj         | −1)· | v−1+v−2+...+v−h+ |              |     |     | .        |     |     |
| --------- | --- | ---- | ------ | -------------- | ---- | ---------------- | ------------ | --- | --- | -------- | --- | --- |
|           |     |      |        | j              |      |                  |              |     | v−1 |          |     |     |
|           |     |      |        |                |      | (cid:18)         |              |     |     | (cid:19) |     |     |
| For µ∈S+, | we  | then | derive | the inequality | (in  | fact             | an equality) |     |     |          |     |     |
|v|−h−1
µ
|     |     | |z  | −ujv−1−...−ujv−h+v−1+...+v−h| |     |     |     |     | ≤|uj | −1| | ·       | .   | (2.11) |
| --- | --- | --- | ----------------------------- | --- | --- | --- | --- | ---- | --- | ------- | --- | ------ |
|     |     |     | j                             |     |     |     |     | µ    |     | µ |1−v| |     |        |
µ
| We put | N =hk+h+k; |     | for  | convenience | we   | shall write | vectors  | in KN             | as  |        |        |     |
| ------ | ---------- | --- | ---- | ----------- | ---- | ----------- | -------- | ----------------- | --- | ------ | ------ | --- |
|        |            |     | x=(x | 1 ,...,x N  | )=(z | 1 ,...,z    | k ,y 0,1 | ,...,y 0,h ,...,y | k,1 | ,...,y | k,h ). |     |
In this notation we choose linear forms with integral coefficients as follows. For j = 1,...,k, and µ ∈ S+,
we put
|     |     |     |     | L =z | +y  | +...y |     | −y −...−y |     | ,   |     |     |
| --- | --- | --- | --- | ---- | --- | ----- | --- | --------- | --- | --- | --- | --- |
|     |     |     |     | j,µ  | j   | 0,1   | 0,h | j,1       | j,h |     |     |     |
(j,µ)6∈{1,...,k}×S+
| while, for |     |     |     | we  | put |     |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|            |     |     |     |     |     | L   | =x  | .   |     |     |     |     |
|            |     |     |     |     |     | j,µ |     | j   |     |     |     |     |
8

Observe that for each µ ∈ S, the linear forms are indeed linearly independent. For a given pair (u,v) we
also set
P =P(u,v)=(z ,...,z ,v−1,...,v−h,uv−1,...,uv−h,...,ukv−1...,ukv−h).
1 k
Note that all the coordinates of P apart the first k of them are S-units.
ToapplytheSubspaceTheoremwehavetoestimatethedoubleproduct N |Lj,µ(P)|µ atpoints
j=1 µ∈S |P|µ
P =P(u,v). First note that for j >k,
Q Q
|L (P)| =1
j,µ µ
µ∈S
Y
since all the involved linear forms are projections on the coordinates, which are S-units. Then
N
|L (P)|
j,µ µ = |P|−N+k. (2.12)
|P| µ
µ
j=k+1µ∈S µ∈S
Y Y Y
Let now j be an index in {1,...,k}. For µ ∈ S−, we recall that L (P) = z = (uj −1)/(v−1), so in
j,µ j
particular
|L (P)| |uj −1|
j,µ µ ≤ µ ·|P|−1. (2.13)
|P| |v−1| µ
µ µ
For µ∈S+ we use (2.11) which gives, since L (P) coincides with the left side term of (2.11),
j,µ
|v|−h
|L (P)| ≤|uj −1| · µ
j,µ µ µ
|1−v|
µ
so, since |uj −1| ≤max{1,|2| }·max{1,|u| }j,
µ µ µ
|L (P)| 1
j,µ µ ≤max{1,|2| }·max{1,|u| }j · ·|v|−h·|P|−1. (2.14)
|P| µ µ |1−v| µ µ
µ µ
Then, from (2.13), (2.14), we have
k
k k
|L (P)| 1
j,µ µ ≤ max{1,|2| }·max{1,|u| }j · ·|P|−1 · |v|−h .
|P|  µ µ |1−v| µ   µ 
µ µ
j
Y
=1µ
Y
∈S j
Y
=1µ
Y
∈S µY∈S+
   
Now, using the fact that max{1,|2| } ≤ H(2) = 2 (and the analogue estimates for the products of
µ∈S µ
max{1,|u| } and 1 ), and using also the equality H(v)= |v| , we obtain
µ |1−v|µ Q µ∈S+ µ
Q
k
|L (P)|
j,µ µ ≤H(v)−hk(2H(u))1+...+kH(1−v)k |P|−k. (2.15)
|P| µ
µ
j=1µ∈S µ∈S
Y Y Y
Finally, from (2.12), (2.15) we obtain
N
|L (P)|
j,µ µ ≤ |P|−N+k H(v)−hk(2H(u))k2 H(1−v)k |P|−k.
|P|  µ  µ
µ
j=1µ∈S µ∈S µ∈S
Y Y Y Y
 
Observe that the product of the first and last factors can be written as
−N N
|P| =H(P)−N · |P| .
µ µ
   
µ∈S µ6∈S
Y Y
   
9

| Hence | we  | can | rewrite | the above | inequality |     | as  |     |     |     |     |     |     |
| ----- | --- | --- | ------- | --------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
N
N
|     |     |     |     | |L  | (P)|  |         |     |                      |     |     |         |     |        |
| --- | --- | --- | --- | --- | ----- | ------- | --- | -------------------- | --- | --- | ------- | --- | ------ |
|     |     |     |     |     | j,µ µ | ≤H(P)−N |     | |P| H(v)−hk(2H(u))k2 |     |     | H(1−v)k |     | (2.16) |
µ
|     |     |     |        |     | |P| µ |     |    |     |     |     |     |     |     |
| --- | --- | --- | ------ | --- | ----- | --- | --- | ---- | --- | --- | --- | --- | --- |
|     |     |     | j=1µ∈S |     |       |     |     | µ6∈S |     |     |     |     |     |
|     |     |     | Y      | Y   |       |     |     | Y    |     |     |     |     |     |
|     |     |     |        |     |       |     |    |     |     |     |     |     |     |
Our next goal will be to estimate the quantity |P| . Now, observe that the only coordinates which
|     |     |            |     |           |         |            |          | µ6∈S µ          |     |     |     |     |     |
| --- | --- | ---------- | --- | --------- | ------- | ---------- | -------- | --------------- | --- | --- | --- | --- | --- |
| are | not | S-integers | are | the first | k, i.e. | z 1 ,...,z | k , and, | for j =1,...,k, |     |     |     |     |     |
Q
uj −1
|     |     |     |     |     | z = |     | =z ·(uj−1+uj−2+...+u+1); |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------------------------ | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | j   |     | 1                        |     |     |     |     |     |     |
v−1
also, the factor uj−1 + ... + u +1 is an S-integer, so the only contribution comes from the first factor
| z   | =(u−1)/(v−1); |     |     | hence | we have | the bound |     |     |     |     |     |     |     |
| --- | ------------- | --- | --- | ----- | ------- | --------- | --- | --- | --- | --- | --- | --- | --- |
1
u−1
|     |     |     |     |     |     | |P| | µ ≤ | max 1, |     | .   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- |
v−1
|      |      |         |                     |            |          | µ6∈S       | µ6∈S          | ( (cid:12)         | (cid:12)µ) |     |           |        |     |
| ---- | ---- | ------- | ------------------- | ---------- | -------- | ---------- | ------------- | ------------------ | ---------- | --- | --------- | ------ | --- |
|      |      |         |                     |            |          | Y          | Y             | (cid:12)           | (cid:12)   |     |           |        |     |
|      |      |         |                     |            |          |            |               | (cid:12)           | (cid:12)   |     |           |        |     |
| Now, | we   | have    |                     |            |          |            |               | (cid:12)           | (cid:12)   |     |           |        |     |
|      |      |         | u−1                 |            |          | 1          |               |                    |            |     |           |        |     |
|      | max  | 1,      |                     | =          |          | ·max{|u−1| |               | ,|v−1|             | }≤H(v−1)   |     | max{|u−1| | ,|v−1| | };  |
|      |      |         |                     |            |          |            |               | µ µ                |            |     |           | µ      | µ   |
|      |      | (       | v−1                 | (cid:12)µ) | |v−1|    |            |               |                    |            |     |           |        |     |
|      | µ6∈S |         | (cid:12)            |            | µ6∈S     | µ          |               |                    |            |     | µ6∈S      |        |     |
|      | Y    |         | (cid:12)            | (cid:12)   | Y        |            |               |                    |            |     | Y         |        |     |
|      |      |         | (cid:12)            | (cid:12)   |          |            |               |                    |            |     |           |        |     |
| we   | now  | use the | (cid:12) hypothesis | (cid:12)   | that our | pairs      | (u,v) satisfy | (2.8’) so          | that       |     |           |        |     |
|      |      |         |                     |            |          | max{|u−1|  |               | ,|v−1| }<H(v)−ǫ/2, |            |     |           |        |     |
|      |      |         |                     |            |          |            |               | µ µ                |            |     |           |        |     |
µ6∈S
Y
so finally
|P| ≤H(v−1)·H(v)−ǫ/2.
µ
µ6∈S
Y
Using the above estimate and the fact that H(1−v)≤2H(v), we can rewrite (2.16) as
|     |     |     | N   | |L  | (P)|  |                                       |     |     |     |     |          |     |     |
| --- | --- | --- | --- | --- | ----- | ------------------------------------- | --- | --- | --- | --- | -------- | --- | --- |
|     |     |     |     |     | j,µ µ | ≤H(v)−hkH(P)−NH(v)(1−ǫ/2)N2N(2H(u))k2 |     |     |     |     | (2H(v))k |     |     |
|P|
|     |     |     |     |     | µ   |     |     |     |     |     |     |     | (2.17) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ |
j=1µ∈S Y Y
≤H(v)−hkH(P)−NH(v)(1−ǫ/2)N2N(2H(v))k2+k.
Since N =hk+h+k, the exponent of H(v) can be estimate (at least when k ≥2), by
|     |     |     |          | ǫ        |              |     | ǫ   |             |           | ǫ   |             |     |     |
| --- | --- | --- | -------- | -------- | ------------ | --- | --- | ----------- | --------- | --- | ----------- | --- | --- |
|     |     |     | 1−       |          | N +k2+k−hk<− |     |     | hk+h+k+k2+k |           | ≤−  | hk+h+2k2.   |     |     |
|     |     |     |          | 2        |              |     | 2   |             |           | 2   |             |     |     |
|     |     |     | (cid:16) | (cid:17) |              |     |     |             |           |     |             |     |     |
|     |     |     | 4        |          |              |     |     |             | h>2k2+1), |     | ǫhk/2−h−2k2 |     |     |
By choosingk > we obtainthat for largeenoughh (in particular =:ǫ 0 >0.
ǫ
Choose k,h in such a way. From (2.17) we then obtain that the double product is bounded as
N
|     |     |     |     |     |     | |L  | (P)|             |     |          |     |     |     |        |
| --- | --- | --- | --- | --- | --- | --- | ---------------- | --- | -------- | --- | --- | --- | ------ |
|     |     |     |     |     |     | j,µ | µ ≤H(P)−NH(v)−ǫ0 |     | ·2N+k+k2 |     |     |     |        |
|     |     |     |     |     |     |     |                  |     |          |     | .   |     | (2.18) |
|P|
|     |     |     |     |     | j=1µ∈S |     | µ   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Y Y
Our next goal,in view of the applicationof the Subspace Theorem,will be to compare the heightof P with
| the | height | of v. | A rough | estimate                            | gives |     |     |     |     |            |     |     |     |
| --- | ------ | ----- | ------- | ----------------------------------- | ----- | --- | --- | --- | --- | ---------- | --- | --- | --- |
|     |        |       |         | H(P)≤H(u)kH(v)hH(1−v)≤H(u)k2H(v)h+1 |       |     |     |     |     | ≤H(v)h+k+2 |     |     |     |
10

| at least | for H(v)≥2, |     | which | we may | suppose. | Hence |     |     |     |     |     |
| -------- | ----------- | --- | ----- | ------ | -------- | ----- | --- | --- | --- | --- | --- |
− ǫ0
|          |          |     |     |              |     | H(v)−ǫ0 | ≤H(P)h+   |      |        |     |     |
| -------- | -------- | --- | --- | ------------ | --- | ------- | --------- | ---- | ------ | --- | --- |
|          |          |     |     |              |     |         |           |      | k +2   |     |     |
| so that, | for δ := | ǫ0  | and | large values | of  | H(v),   | we obtain | from | (2.18) |     |     |
h+k+3
N
|     |     |     |     |     |     | |L j,µ | (P)| µ |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------ | ------ | --- | --- | --- | --- |
≤H(P)−N−δ
|P|
µ
|     |     |     |     |     | j=1µ∈S Y Y |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
Now we are able to apply the Subspace Theorem, which implies there exist finitely many hyperplanes
containing all the points P. Choose one such hyperplane, containing infinitely many points P. Then we
| obtain | an equation | of  | the kind |      |     |     |     |     |     |     |     |
| ------ | ----------- | --- | -------- | ---- | --- | --- | --- | --- | --- | --- | --- |
|        |             |     |          | uk−1 |     |     | u−1 |     |     |     |     |
ujvi
|     |     |     |     | η k | +...+η |     | 1   | +   | ρ i,j | =0, | (2.19) |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | ----- | --- | ------ |
|     |     |     |     | v−1 |        |     | v−1 |     |       |     |        |
i,j
X
wherethesumrunsoverthepairs(i,j)∈{−1,...,−h}×{0,...,k}. Hereη ,...,η andtheρ areelements
|     |     |     |     |     |     |     |     |     |     | 1 k i,j |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- |
vh(v−1)
of the number field K, not all zero. By multiplying by we obtain that the point (u,v) lies in the
| affine curve | given | by  | the equation     |     |     |      |        |     |     |              |     |
| ------------ | ----- | --- | ---------------- | --- | --- | ---- | ------ | --- | --- | ------------ | --- |
|              |       |     | η Vh(Uk−1)+...+η |     |     | Vh(U | −1)+(V |     | −1) | ρ UjVh+i =0. |     |
|              |       |     | k                |     |     | 1    |        |     |     | i,j          |     |
i,j
X
We pause to showthat this equationis nontrivial,so itdefines in facta curve. Ifthe left side termvanishes
identically, then the binomial (V −1) would divide η Vh(Uk−1)+...+η Vh(U −1), which implies that
|     |     |     |     |     |     |     | k   |     |     | 1   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
η 1 =...=η k =0. But then all coefficients ρ i,j would vanish, contrary to the assumption.
In view of (2.19), infinitely many points (u,v) lie in the curve defined by the above equation. Then,
by the mentioned theorem of Lang [L, Thm. 7.3, p.207], all such points lie in the union of finitely many
translates of subtori of G2 ; every translate of a proper subtorus is either a point or a curve defined by an
m
equationoftheform(2.5)forcoprimep,q. Theremainingoftheproofissimilartothelastpartofthe proof
(O×)2
of Proposition 1: Fix such a translate and suppose it contains infinitely many solutions (u,v) ∈ to
S
| the inequality |     | (2.8). | For each | (u,v)∈(O×)2, |     | write |     |     |     |     |     |
| -------------- | --- | ------ | -------- | ------------ | --- | ----- | --- | --- | --- | --- | --- |
S
|     |     |     |     |     |     | u=tq, |     | =s−p |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | ---- | --- | --- | --- |
v
where t,s lie in a fixed number field K˜. As in the proof of Proposition 1, we arrive at the parametrization
(2.6). Then
|     |     |     |     |     | u−1 |     | tq−1 |         |     |     |        |
| --- | --- | --- | --- | --- | --- | --- | ---- | ------- | --- | --- | ------ |
|     |     |     |     |     |     | =   |      | =:ϕ(t), |     |     | (2.20) |
wt−p−1
v−1
say.
| Now,        | we distinguish |        | four | cases: |     |     |     |     |     |     |     |
| ----------- | -------------- | ------ | ---- | ------ | --- | --- | --- | --- | --- | --- | --- |
| First Case: | pq             | >0 and | wq   | 6=1.   |     |     |     |     |     |     |     |
In this case the rational function ϕ in (2.20), which can be written as ϕ(t) = −tp · tq−1, has degree
tp−w
|p|+|q| (note thatthe numeratoranddenominatorarecoprimepolynomialsint,orint−1). So,inthis case,
| we have | H((u−1)/(v−1))≫H(u)·H(v), |     |     |     |     | i.e. |     |     |     |     |     |
| ------- | ------------------------- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
h((u−1)/(v−1))≥h(u)+h(v)+O(1)
| where the | implied | constant |     | in the O(1) | term | does | not depend |     | on u,v. | Since |     |
| --------- | ------- | -------- | --- | ----------- | ---- | ---- | ---------- | --- | ------- | ----- | --- |
h((u−1)/(v−1))=h(u−1:v−1)≤h(u)+h(v)+ log−max{|u−1| ,|v−1| }+O(1),
µ µ
µ∈ MK
X
11

we obtain from the above inequalities and from (2.8) a uniform bound for the max{h(u),h(v)}, contrary to
the assumption that the given subgroup contains infinitely many solutions to the inequality (2.3).
wq
| Second | Case: pq | >0 and | =1. |     |     |     |     |     |
| ------ | -------- | ------ | --- | --- | --- | --- | --- | --- |
First of all, note that in this case w = wq = 1, so that the dependence relation (2.5) takes the form
upvq Also,therationalfunctionϕ(t)hasdegree|p|+|q|−1,sincethepolynomialstp(tq−1),andtp−w
=1.
have a greatest common divisor of degree one. Then from the parametrization (2.6), we clearly obtain
h(1:u−1:v−1)≤(|p|+|q|)h(t)+O(1)
| and from | Lemma | 1   |     |     |     |     |     |     |
| -------- | ----- | --- | --- | --- | --- | --- | --- | --- |
h((u−1)/(v−1))≥(|p|+|q|−1)h(t).
| Since we | always | have |     |     |     |     |     |     |
| -------- | ------ | ---- | --- | --- | --- | --- | --- | --- |
log−max{|u−1|
h((u−1)/(v−1))=h(u−1:v−1)≤h(1:u−1:v−1)+ µ ,|v−1| µ }
|     |     |     |     |     |     |     | µ∈ MK |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- |
X
we deduce
|     | (|p|+|q|−1)h(t)≤(|p|+|q|)h(t)+ |     |     |     |     | log−max{|u−1| |     | ,|v−1| }+O(1) |
| --- | ------------------------------ | --- | --- | --- | --- | ------------- | --- | ------------- |
|     |                                |     |     |     |     |               |     | µ µ           |
µ∈ MK
X
from which
log−max{|u−1|
|     |     |     | −   |     | µ   | ,|v−1| | µ }≤h(t)+O(1). |     |
| --- | --- | --- | --- | --- | --- | ------ | -------------- | --- |
µ∈ MK
X
Since h(t) = max{h(u),h(v)}(max{|p|,|q|})−1, the above inequality can be satisfied by infinitely many
| solutions   | of (2.8) | only if | max{|p|,|q|}≤ǫ−1, | as  | wanted. |     |     |     |
| ----------- | -------- | ------- | ----------------- | --- | ------- | --- | --- | --- |
| Third Case: | pq <0    | and wq  | 6=1.              |     |         |     |     |     |
Now, the rational function ϕ has degree max{|p|,|q|}, so, by Lemma 1, we have H((u−1)/(v−1))≫
| max{H(u),H(v)}, |     | i.e. |     |     |     |     |     |     |
| --------------- | --- | ---- | --- | --- | --- | --- | --- | --- |
h(u−1:v−1)≥max{h(u),h(v)}+O(1). (2.21)
Note that in this case it follows from the parametrization (2.6) that u and v are, apart from a constant w,
t−1).
positive powers of a same element t (or From this fact it easily follows that
h(1:u:v)=max{h(u),h(v)}+O(1). (2.22)
| Using again | the | inequality           |     |     |     |               |     |          |
| ----------- | --- | -------------------- | --- | --- | --- | ------------- | --- | -------- |
|             |     | h(u−1:v−1)≤h(1:u:v)+ |     |     |     | log−max{|u−1| |     | ,|v−1| } |
µ µ
|     |     |     |     |     | µ∈  | MK  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
X
| we obtain | from (2.21) | and | (2.22) |     |     |     |     |     |
| --------- | ----------- | --- | ------ | --- | --- | --- | --- | --- |
log−max{|u−1|
max{h(u),h(v)}+O(1)≤h(u−1:v−1)≤max{h(u),h(v)}+ µ ,|v−1| µ }.
µ∈ MK
X
Then from (2.8) we obtain, as before, a uniform upper bound for the max{h(u),h(v)}, contrary to the
| assumption   | that | our subgroup | contains infinitely |     | many | solutions | of (2.8). |     |
| ------------ | ---- | ------------ | ------------------- | --- | ---- | --------- | --------- | --- |
| Fourth Case: | pq   | <0 and       | wq =1.              |     |      |           |           |     |
Then from the parametrization (2.6) we obtain, as in the Second Case, upvq = 1, i.e. a multiplicative
| dependence | relation | as wanted. |     |     |     |     |     |     |
| ---------- | -------- | ---------- | --- | --- | --- | --- | --- | --- |
Now, since p,q are coprime and of opposite sign, the rational function ϕ(t) = (tq −1)/(t−p −1) has
| degree d=max{|q|−1,|p|−1}. |     |     | Then the | Lemma | 1 gives |     |     |     |
| -------------------------- | --- | --- | -------- | ----- | ------- | --- | --- | --- |
h((u−1)/(v−1))≥max{|q|−1,|p|−1}h(t)+O(1)=(max{|q|,|p|}−1)h(t)+O(1)
12

On the other hand, the above estimates, inequality (2.18) (which still holds), (2.19) and (2.8) give
h(u−1:v−1)≤max{|q|,|p|}h(t)−ǫmax{|q|,|p|}h(t),
| so that we finally | obtain |     |     |     |     |     |     |
| ------------------ | ------ | --- | --- | --- | --- | --- | --- |
(max{|q|,|p|}−1)h(t)+O(1)≤max{|q|,|p|}h(t)−ǫmax{|q|,|p|}h(t)
max{|q|,|p|}≤ǫ−1,
| which gives |     | as wanted. |     |     |     |     |     |
| ----------- | --- | ---------- | --- | --- | --- | --- | --- |
Notice that we have also proved that, in the only cases when infinitely many solutions can occur (i.e.
the second and fourth cases), the constant w in (2.5) equals 1. In other terms, the minimal dependence
relation has coprime exponents, i.e. the infinite families of solutions of (2.8) are contained in finitely many
| connected one-dimensional |      | subgroups.        |                      |     |     |     |     |
| ------------------------- | ---- | ----------------- | -------------------- | --- | --- | --- | --- |
| From Proposition          | 2 we | easily obtain the | following statement: |     |     |     |     |
Proposition 3. Let S, as before, be a finite set of places of a number field K containing the archimedean
ones, θ,η be nonzero elements of K, ǫ>0. The solutions (u,v)∈(O×)2 to the inequality
S
|     |     | log−max{|u−θ| | ,|v−η| }<−ǫ·max{h(u),h(v)} |     |     |     |     |
| --- | --- | ------------- | -------------------------- | --- | --- | --- | --- |
µ µ
|     | µ∈  | MK  |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
X
arecontainedinfinitelymanytranslatesofpropersubgroupsofG2 . Thoseofdimensiononecanbeeffectively
m
determined.
Proof. Fix θ,η ∈K×. By enlarging S, we can suppose that they both are S-units. Now, note that
|     | log−max{|u−θ| |               | log−max{|uθ−1−1| |     | ,|vη−1−1| |           |     |
| --- | ------------- | ------------- | ---------------- | --- | --------- | --------- | --- |
|     |               | µ ,|v−η| µ }= |                  |     | µ         | µ }+O(1). |     |
| µ∈  | MK            |               | µ∈ MK            |     |           |           |     |
|     | X             |               | X                |     |           |           |     |
Then Proposition 2 implies that apart finitely many exceptions, the pairs (uθ−1,vη−1) are contained in
finitely many one-dimensional subgroups, which can be effectivley determined; this in turn implies that
the pairs (u,v), apart finitely many of them, are contained in finitely many translates of one-dimensional
| subgroups, | which can be effectively | determined. |     |     |     |     |     |
| ---------- | ------------------------ | ----------- | --- | --- | --- | --- | --- |
The following Proposition represents a particular but crucial case of Theorem 1.
Let be two non zero polynomials. Then for every ǫ>0, all but finitely
| Proposition    | 4. r(X),s(X)∈Q[X] |                   |     |     |     |     |     |
| -------------- | ----------------- | ----------------- | --- | --- | --- | --- | --- |
| many solutions | (u,v)∈(O×)2       | to the inequality |     |     |     |     |     |
S
log−max{|r(u)|
|     |     |     | ,|s(v)| }<−ǫ·(max{h(u),h(v)}) |     |     |     | (2.23) |
| --- | --- | --- | ----------------------------- | --- | --- | --- | ------ |
µ µ
µ∈XMK\S
G2
are contained in finitely many translates of one-dimensional subgroups of , which can be effectively de-
m
termined. Moreover, if r(X) and s(X) do not both vanish at 0, the same conclusion holds for the solutions
to the inequality
|     |     | log−max{|r(u)| | ,|s(v)| }<−ǫ·(max{h(u),h(v)}) |     |     |     | (2.24) |
| --- | --- | -------------- | ----------------------------- | --- | --- | --- | ------ |
µ µ
µ∈ MK
X
Proof . We begin by observingthat the points (u,v) such that r(u)·s(v)=0 are containedin a finite union
of translates of proper subtori; hence we will tacitely disregard these pairs. Also, for each constant C, the
(O×)2
pairs (u,v) ∈ such that max{h(u),h(v)} ≤ C are finite in number, so they certainly lie in finitely
S
many translates of proper subtori. For this reason, we can restrict our attention to “large” solutions of the
| inequality (2.23) | or (2.24). | Let us write |                  |         |      |     |     |
| ----------------- | ---------- | ------------ | ---------------- | ------- | ---- | --- | --- |
|                   |            | r(X)=r       | Xa(X −θ )a1···(X | −θ      | )am, |     |     |
|                   |            | 0            | 1                | m       |      |     |     |
|                   |            | s(X)=s       | Xb(X −η )b1···(X | −η )bn; |      |     |     |
|                   |            | 0            | 1                | n       |      |     |     |
13

hereaandbarenon-negativeintegerswithab=0,a ,...,a ,b ,...,b arepositiveintegersandθ ,...,θ ,
|     |     |     |     |     |     |     | 1   | m 1 | n   |     |     |     | 1 m |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(resp. η ,...,η ) are pairwise distinct nonzero algebraic numbers in a number field K. We shall first prove
|     | 1   | n   |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the first part of the Proposition, so we shall estimate the relevant sum for µ running in the complement of
| S. Let, | for | each place | µ∈M                                     | \S, | δ be | the minimum |     | of the set |     |     |     |     |     |
| ------- | --- | ---------- | --------------------------------------- | --- | ---- | ----------- | --- | ---------- | --- | --- | --- | --- | --- |
|         |     |            |                                         | K   | µ    |             |     |            |     |     |     |     |     |
|         | {|θ | −θ |       | , for (i,j)∈{1,...,m}×{1,...,m},(i6=j)} |     |      |             |     |            |     |     |     |     |     |
i j µ
∪{|η −η | , for (i,j)∈{1,...,n}×{1,...,n},(i6=j)}∪{|θ | ,...,|θ | ,|η | ,...,|η | }.
|     |     | i   | j µ |     |     |     |     |     | 1 µ | m µ | 1 µ | n   | µ   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Clearly, δ µ > 0 for all µ and δ µ = 1 for all but finitely many places. Let us divide the places of M K \S in
| two classes |     | A and | B: namely, |     |     |     |     |     |     |     |     |     |     |
| ----------- | --- | ----- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|             |     |       |            |     |     |     |     |     |     | δ   |     |     | δ   |
|             |     |       |            |     |     |     |     |     |     | µ   |     |     | µ   |
A:={µ∈M K |there exist i∈{1,...,m} and j ∈{1,...,n} such that |u−θ i | µ < and |v−η j | µ < }
|     |     |     |     |     |     |     |     |     |     | 2   |     |     | 2   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
whileBisitscomplementinthesubsetofM \S composedbytheplacesµsuchthatmax{|r(u)| ,|s(v)| }<
|            |                 |           |           |             |               | K               |     |           |       |                 |     | µ         | µ     |
| ---------- | --------------- | --------- | --------- | ----------- | ------------- | --------------- | --- | --------- | ----- | --------------- | --- | --------- | ----- |
| 1. Then    | the             | left side | of (2.23) | becomes     |               |                 |     |           |       |                 |     |           |       |
|            | log−(max{|r(u)| |           |           |             |               | log−(max{|r(u)| |     |           |       | log−(max{|r(u)| |     |           |       |
|            |                 |           |           | µ ,|s(v)| µ | })=           |                 |     | µ ,|s(v)| | µ })+ |                 |     | µ ,|s(v)| | µ }). |
| µ∈XMK\S    |                 |           |           |             |               | µ X ∈A          |     |           |       | µ X ∈B          |     |           |       |
| The second |                 | term      | is simply | bounded     | independently |                 | of  | u,v by    |       |                 |     |           |       |
δ
log−(max{|r(u)| ,|s(v)| })≥−h(r )−h(s )+max{degr,degs} log− µ . (2.25)
|     |     |     |     | µ   |     | µ   | 0   | 0   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
|     |     | µ∈B |     |     |     |     |     |     |     | µ∈B |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | X   |     |     |     |     |     |     |     | X   |     |     |     |
To estimate the first term, let us notice that for each µ ∈ A there exists exactely one pair (i ,j ) ∈
µ µ
{1,...,m}×{1,...,n} such that |u−θ | < δµ, and |v−η | < δµ. Then, for each such place µ, we can
|     |     |     |     |     |     | iµ µ | 2   | jµ µ | 2   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | ---- | --- | --- | --- | --- | --- |
bound
| log−max{|r(u)| |     |     |         | }≥log−|r |     | +log−|s |     |     |     |     |     |     |     |
| -------------- | --- | --- | ------- | -------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
|                |     |     | ,|s(v)| |          |     | |       |     | |   |     |     |     |     |     |
|                |     |     | µ       | µ        |     | 0 µ     |     | 0 µ |     |     |     |     |     |
(2.26)
|     |     |     |     |                     |            |     |     | δ µ           |     | aiµ,|v−η |     | bjµ}, |     |
| --- | --- | --- | --- | ------------------- | ---------- | --- | --- | ------------- | --- | -------- | --- | ----- | --- |
|     |     |     |     | +max{degr,degs}log− |            |     |     | +log−max{|u−θ |     | |        |     | |     |     |
|     |     |     |     |                     |            |     |     | 2             |     | iµ µ     | jµ  | µ     |     |
|     |     |     |     |                     | |u|a =|v|b |     |     |               |     |          |     |       |     |
where we have used the fact that =1 for µ∈M K \S. Again the quantity
|     |     |     |     |     | µ   | µ   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
δ
|     |     |     |     | (log−|r |     | +log−|s |     | +max{degr,degs}log− |     | µ   |     |     |     |
| --- | --- | --- | --- | ------- | --- | ------- | --- | ------------------- | --- | --- | --- | --- | --- |
|     |     |     |     | −       | 0 | | µ       | 0 | | µ                   |     | )   |     |     |     |
2
µ∈A X
is bounded independently of u,v simply by h(r )+h(s )+max{deg(r),deg(s)} log− δµ. It remains
|             |     |          |     |     |              |     | 0   | 0        |      | µ∈A |     | 2   |     |
| ----------- | --- | -------- | --- | --- | ------------ | --- | --- | -------- | ---- | --- | --- | --- | --- |
| to estimate |     | the term |     |     |              |     |     |          |      |     |     |     |     |
|             |     |          |     |     | log−max{|u−θ |     |     | aiµ,|v−η | bjµ} | P   |     |     |     |
|             |     |          |     |     |              |     |     | |        | |    |     |     |     |     |
|             |     |          |     |     |              |     |     | iµ µ     | jµ µ |     |     |     |     |
µ∈A X
| in the | quantity | appearing |                              | in (2.26). | This | can be | rewritten    | as  |          |      |     |     |     |
| ------ | -------- | --------- | ---------------------------- | ---------- | ---- | ------ | ------------ | --- | -------- | ---- | --- | --- | --- |
|        |          |           |                              |            |      |        |              |     | aiµ,|v−η | bjµ} |     |     |     |
|        |          |           |                              |            |      |        | log−max{|u−θ |     | |        | |    |     |     |     |
|        |          |           |                              |            |      |        |              |     | i µ      | j µ  |     |     |     |
|        |          |           | (i,j)∈{1,...X,m}×{1,...,n}µ∈ |            |      |        | Ai,j         |     |          |      |     |     |     |
X
where we define A to be the subset of A composed of the places µ for which (i ,j )=(i,j). Proposition
|     |     |     | i,j |     |     |     |     |     |     | µ µ |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
3, applied with ǫ/(2(degr)(degs)) instead of ǫ, gives for each pair (i,j) the upper bound
|     |     |     | log−max{|u−θ |     |     |         |       | ǫ             |     |                 |     |     |        |
| --- | --- | --- | ------------ | --- | --- | ------- | ----- | ------------- | --- | --------------- | --- | --- | ------ |
|     |     |     |              |     |     | | ,|v−η | | }≥− |               |     | ·max{h(u),h(v)} |     |     | (2.27) |
|     |     |     |              |     | i   | µ       | j µ   | 2(degr)(degs) |     |                 |     |     |        |
|     |     | µ∈  | X Ai,j       |     |     |         |       |               |     |                 |     |     |        |
14

for (u,v)∈(O×)2 outside a finite union of translates of proper subgroups, of which those of dimension one
S
can be effectively determined. Then, outside the union of such exceptional subvarieties, we get from (2.25),
| (2.26) and | (2.27), |     |     |     |     |     |     |     |     |
| ---------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
ǫ
log−max{|r(u)|
|     |     |     |     |     | µ ,|s(v)| | µ }≥− | max{h(u),h(v)}+O(1). |     | (2.28) |
| --- | --- | --- | --- | --- | --------- | ----- | -------------------- | --- | ------ |
2
µ∈XMK\S
This clearly implies the first part of Proposition 4. We shall now estimate the relevant sum for µ running
overtheplacesinS. Recallthatbyhypothesisoneatleastbetweentheexponentsaandbvanishes. Suppose
that b = 0, say. We shall apply Ridout’s theorem (i.e. the case N = 2 of the Subspace Theorem) to give a
lowerboundforlog−|s(v)|
µ ,validforallbutfinitelymanyv (ofcourse,inoursituation,wecouldalsoapply
the strongerBaker’sbound for linearforms in logarithms). For eachµ∈S, we denote by j ∈{1,...,n} an
µ
| index such | that | for all | j =1,...,n |     |      |              |         |     |     |
| ---------- | ---- | ------- | ---------- | --- | ---- | ------------ | ------- | --- | --- |
|            |      |         |            |     | |v−η | jµ | µ ≤|v−η | j | µ . |     |     |
Then
|degs.
|     |     |     |     | |s(v)| | ≥|s | | ·|v−η |      |     |     |
| --- | --- | --- | --- | ------ | --- | ------- | ---- | --- | --- |
|     |     |     |     |        | µ   | 0 µ     | jµ µ |     |     |
∈O×,
| By Ridout’s | theorem | we  | have that | for all | but finitely | many | S-units v |     |     |
| ----------- | ------- | --- | --------- | ------- | ------------ | ---- | --------- | --- | --- |
S
|          |             |          |      | >H(v)− | ǫ     | ≥max{H(u),H(v)}− |     | ǫ           |     |
| -------- | ----------- | -------- | ---- | ------ | ----- | ---------------- | --- | ----------- | --- |
|          |             |          | |v−η | jµ | µ | 3(deg | s)|S|            |     | 3(deg s)|S| |     |
| so that, | for all but | finitely | many | v ∈O×, |       |                  |     |             |     |
S
ǫ
log−max{|r(u)| ,|s(v)| }≥ log−|s(v)| ≥− max{h(u),h(v)}+O(1). (2.29)
|     |     |     |     | µ   | µ   |     | µ   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
3
|     | µ∈S |     |     |     | µ∈S |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | X   |     |     |     | X   |     |     |     |     |
Putting together (2.28) and (2.29) we obtain that outside the union of a finite set and a finite number of
| effectively | computable |     | translates | of one | dimensional | subgroups | we have |     |     |
| ----------- | ---------- | --- | ---------- | ------ | ----------- | --------- | ------- | --- | --- |
5
log−max{|r(u)|
|     |     |     |     |     | ,|s(v)| | }≥− | ǫ·max{h(u),h(v)}+O(1) |     |     |
| --- | --- | --- | --- | --- | ------- | --- | --------------------- | --- | --- |
|     |     |     |     |     | µ       | µ 6 |                       |     |     |
µ∈S X
| from which | the | Proposition | follows | immediately. |     |     |     |     |     |
| ---------- | --- | ----------- | ------- | ------------ | --- | --- | --- | --- | --- |
Proof of Theorem 1. We startby remarkingthatitsufficesto provethatthe relevantsetis containedin
afinite unionoftranslatesofpropersubtoriofG2 . Thisis veryeasytosee directly,sinceweareworkingin
m
dimension 2; in any case, this equivalence follows from a well-known theorem of M. Laurent (see e.g. [13]).
| This remark | applies | also | to the | Main Theorem. |     |     |     |     |     |
| ----------- | ------- | ---- | ------ | ------------- | --- | --- | --- | --- | --- |
To go on with the proof, we may clearly assume that the polynomials p(X,Y),q(X,Y) are defined over
(O×)2
a number field K and that Γ is the group for a suitable finite subset S of M K .
S
We first slightly transform the relevant inequality. Observe that, by definition,
|     |     | h(p(u,v):q(u,v):1)= |     |     |         | logmax{|p(u,v)|       | µ ,|q(u,v)| | µ ,1}         |     |
| --- | --- | ------------------- | --- | --- | ------- | --------------------- | ----------- | ------------- | --- |
|     |     |                     |     |     | µ∈ X MK |                       |             |               |     |
|     |     |                     |     |     | =       | max{0,logmax{|p(u,v)| |             | ,|q(u,v)| }}. |     |
µ µ
|     |     |     |     |     | µ∈ MK |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
X
Then, using the formula max{0,log(·)}=log+(·)=log(·)−log−(·), we can write
h(p(u,v):q(u,v):1)= logmax{|p(u,v)| ,|q(u,v)| }− log−max{|p(u,v)| ,|q(u,v)| }
|     |     |     |                    |     |     | µ                | µ     | µ            | µ   |
| --- | --- | --- | ------------------ | --- | --- | ---------------- | ----- | ------------ | --- |
|     |     |     | µ∈                 | MK  |     |                  | µ∈ MK |              |     |
|     |     |     | X                  |     |     |                  | X     |              |     |
|     |     |     | =h(p(u,v):q(u,v))− |     |     | log−max{|p(u,v)| |       | ,|q(u,v)| }. |     |
µ µ
µ∈ MK
X
15

Note that h(p(u,v)/q(u,v))=h(p(u,v):q(u,v)) so the Theoremis reduced to provingthat the solutions to
the inequality
|     |     |     | log−max{|p(u,v)| |     | ,|q(u,v)| | }<−ǫmax{h(u),h(v)} |     | (2.30) |
| --- | --- | --- | ---------------- | --- | --------- | ------------------ | --- | ------ |
|     |     |     |                  |     | µ         | µ                  |     |        |
µ∈ X MK
are contained in finitely many translates of proper subtori of G2 , of which those of dimension one can
m
be effectively determined. We shall prove this contention, by estimating separately the two subsums
|                                                                                          | log−max{|p(u,v)| |          |             |         | log−max{|p(u,v)| |     |                  |     |
| ---------------------------------------------------------------------------------------- | ---------------- | -------- | ----------- | ------- | ---------------- | --- | ---------------- | --- |
|                                                                                          |                  |          | µ ,|q(u,v)| | µ } and |                  |     | µ ,|q(u,v)| µ }. |     |
| µ∈MK\S                                                                                   |                  |          |             |         | µ∈S              |     |                  |     |
| Let                                                                                      | us begin         | with the | second.     |         |                  |     |                  |     |
| P Byhypothesisnotbothp(X,Y)andq(X,Y)vanishattheorigin;suppose,forinstance,thatp(0,0)6=0. |                  |          |             |         | P                |     |                  |     |
WeapplyProposition1,withf(X,Y)=p(X,Y)andǫ/2insteadofǫ. Then(thesecondpartof)Proposition
1 states that, outside the union of a finite set and finitely many effectively computable translates of one
| dimensional | subgroups, | one | has |     |     |     |     |     |
| ----------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
ǫ
log−|p(u,v)|
|     |     |     |     |     | µ >− | max{h(u),h(v)} |     |     |
| --- | --- | --- | --- | --- | ---- | -------------- | --- | --- |
2
µ∈S
X
so clearly
|     |     |     | log−max{|p(u,v)| |     |           | ǫ                   |     |        |
| --- | --- | --- | ---------------- | --- | --------- | ------------------- | --- | ------ |
|     |     |     |                  |     | ,|q(u,v)| | }>− max{h(u),h(v)}. |     | (2.31) |
|     |     |     |                  |     | µ         | µ 2                 |     |        |
µ∈S X
ToestimatethesumforµrunningoverthecomplementofS,weargueasfollows: Sincep(X,Y),q(X,Y)
are coprime polynomials, there exist polynomials A(X,Y), B(X,Y),C(X,Y), D(X,Y) ∈ O [X,Y] and
S
| nonzero | polynomials | r(X),s(Y) | such | that |     |     |     |     |
| ------- | ----------- | --------- | ---- | ---- | --- | --- | --- | --- |
A(X,Y)p(X,Y)+B(X,Y)q(X,Y)=r(X)
C(X,Y)p(X,Y)+D(X,Y)q(X,Y)=s(Y)
Clearly, for a place µ 6∈ S and S-unit point (u,v), we can bound by 1 the quantities |A(u,v)| µ ,|B(u,v)| µ ,
| |C(u,v)| | ,|D(u,v)| | . Then           |     |           |     |                |            |     |
| -------- | --------- | ---------------- | --- | --------- | --- | -------------- | ---------- | --- |
|          | µ         | µ                |     |           |     |                |            |     |
|          |           | log−max{|p(u,v)| |     |           |     | log−max{|r(u)| |            |     |
|          |           |                  |     | ,|q(u,v)| | }≥  |                | ,|s(v)| }. |     |
|          |           |                  |     | µ         | µ   |                | µ µ        |     |
|          | µ∈XMK\S   |                  |     |           |     | µ∈XMK\S        |            |     |
The last quantity can be bounded, using Proposition 4, by −(ǫ/2)max{h(u),h(v)} on the S-unit points
(u,v) outside a finite union of translates of proper subgroupsof G2 . This inequality, combinedwith (2.31),
m
| concludes | the proof | of Theorem | 1.  |     |     |     |     |     |
| --------- | --------- | ---------- | --- | --- | --- | --- | --- | --- |
Proof of Corollary 1. We could deriveCorollary1 both from Theorem1 and fromProposition2. We choose
| the latter | possibility.               | We  | always have |     |     |              |          |     |
| ---------- | -------------------------- | --- | ----------- | --- | --- | ------------ | -------- | --- |
|            | h((u−1)/(v−1))=h(u−1:v−1)= |     |             |     |     | logmax{|u−1| | ,|v−1| } |     |
v µ
µ∈ MK
X
|     |     |     |     | ≤ logmax{1,|u−1| |     | ,|v−1| | }=h(1:u−1:v−1). |     |
| --- | --- | --- | --- | ---------------- | --- | ------ | --------------- | --- |
v µ
|     |     |     |     | µ∈ MK |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- |
X
| Also, h(1:u−1:v−1)≤h(1:u:v)+O(1). |     |     |     |     | So in particular |     |     |     |
| --------------------------------- | --- | --- | --- | --- | ---------------- | --- | --- | --- |
h((u−1)/(v−1))
|     |     |     |     | limsup |     | ≤1. |     |     |
| --- | --- | --- | --- | ------ | --- | --- | --- | --- |
h(1:u:v)
(u,v)
| We shall | prove the | non trivial | inequality |     |     |     |     |     |
| -------- | --------- | ----------- | ---------- | --- | --- | --- | --- | --- |
h((u−1/(v−1))
|     |     |     |     | lim inf |     | ≥1, |     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- |
h(1:u:v)
(u,v)∈Γ
16

where now the limit is taken only over the multiplicative independent pairs (u,v) ∈ Γ. This means that
| given | a positive |     | ǫ, only | finitely | many | such | pairs should | verify | the inequality |     |     |     |
| ----- | ---------- | --- | ------- | -------- | ---- | ---- | ------------ | ------ | -------------- | --- | --- | --- |
h((u−1)/(v−1))<(1−ǫ)h(1:u:v).
| As  | we have | already | remarked,                    |     |     |     |     |     |               |     |          |     |
| --- | ------- | ------- | ---------------------------- | --- | --- | --- | --- | --- | ------------- | --- | -------- | --- |
|     |         |         | h((u−1)/(v−1))≥h(1:u−1:v−1)+ |     |     |     |     |     | log−max{|u−1| |     | ,|v−1| } |     |
|     |         |         |                              |     |     |     |     |     |               |     | µ µ      |     |
µ∈ MK
X
and by Proposition 2 all but finitely many multiplicative independent pairs (u,v)∈Γ satisfy
log−max{|u−1|
|     |     |     |     |     |     | ,|v−1| | }≥−ǫmax{h(u),h(v)}≥−ǫh(1:u:v). |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------ | ------------------------------ | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | µ      | µ                              |     |     |     |     |     |
µ∈ X MK
Proof of Main Theorem. Let us write f(X,Y)= p(X,Y)/q(X,Y) for polynomials p(X,Y),q(X,Y) defined
overa number field K. Note that the hypothesis that 1∈{T (X,Y),...,T (X,Y)} appearing on the Main
|     |     |     |     |     |     |     |     |     | 1   | N   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem is equivalent to the hypothesis in Theorem 1 that p(X,Y),q(X,Y) do not both vanish at (0,0).
The Main Theorem then follows essentially from Proposition 1 and Theorem 1. We have just to compare
the maximum of the heights of the monomials appearing in the development of p(X,Y),q(X,Y) with the
| maximum |     | of the | heights | of  | u and v. | This is | the object | of  | Lemma 2. |     |     |     |
| ------- | --- | ------ | ------- | --- | -------- | ------- | ---------- | --- | -------- | --- | --- | --- |
Firstofall, note that(the elementary)Lemma 1 immediately implies the resultin astrongerformifall
the non constant monomials T i (X,Y) vanish on a same one-dimensional subtorus. In fact, in such a case,
the function f(X,Y) could be written as f(X,Y) = ϕ(XaYb) for a suitable one-variable rational function
ϕ(T) ∈ K(T) and a pair (a,b) ∈ Z2; in that case the proof is exactely the same as in the corresponding
case of the proof of Proposition 1. So we suppose that the set of monomials {T ,...,T }\{1} satisfies the
|            |       |          |     |       |                             |     |     |     |         |     | 1 N |     |
| ---------- | ----- | -------- | --- | ----- | --------------------------- | --- | --- | --- | ------- | --- | --- | --- |
| hypothesis |       | of Lemma |     | 2.    |                             |     |     |     |         |     |     |     |
|            | Fix a | positive | ǫ.  | Since | h(f(u,v))=h(p(u,v):q(u,v)), |     |     |     | we have |     |     |     |
log−max{|p(u,v)|
|     |     | h(f(u,v))≥max{h(p(u,v)),h(q(u,v))}+ |     |     |     |     |     |     |     |     | µ ,|q(u,v)| µ }; | (2.32) |
| --- | --- | ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------- | ------ |
µ∈ MK
X
| by  | Proposition |     | 1 the | first summand |     | is bounded | from | below | as  |     |     |     |
| --- | ----------- | --- | ----- | ------------- | --- | ---------- | ---- | ----- | --- | --- | --- | --- |
max{h(p(u,v)),h(q(u,v))}≥(1−ǫ/2)max{h(T 1 (u,v)),...,h(T N (u,v))} (2.33)
outsideafiniteunionoftranslatesofpropersubgroups. FromtheproofofTheorem1(seeinequality(2.31)),
unionoftranslatesofpropersubgroupsofG2
| the | secondsummandin(2.32)isbounded, |     |     |     |     |     | outsideafinite |     |     |     |     | ,as |
| --- | ------------------------------- | --- | --- | --- | --- | --- | -------------- | --- | --- | --- | --- | --- |
m
ǫ
log−max{|p(u,v)|
|     |       |     |     |     | µ ,|q(u,v)| | µ }>− |          |     |             |       | max{h(u),h(v)} |     |
| --- | ----- | --- | --- | --- | ----------- | ----- | -------- | --- | ----------- | ----- | -------------- | --- |
|     |       |     |     |     |             |       | 4max{deg |     | p,deg p,deg | q,deg | q}             |     |
|     | µ∈ MK |     |     |     |             |       |          |     | X Y         | X     | Y              |     |
X
| so  | by Lemma | 2   | we have |     |     |     |     |     |     |     |     |     |
| --- | -------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ǫ
log−max{|p(u,v)| ,|q(u,v)| }>− max{h(T (u,v)),...,h(T (u,v))}. (2.34)
|     |     |     |     |     |     | µ   | µ   |     | 1   |     | N   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
|     |     |     | µ∈ MK |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
X
Puttingtogether(2.32),(2.33)and(2.34)weobtainthatthesolutionsto(1.4)arecontainedinafiniteunion
of proper translates, as wanted. Using this fact and Lemma 2 we obtain (1.5).
References
|     |     |     |     |     |     |     |     |     |     |     | an−1 bn−1, |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- |
[1] Y. Bugeaud, P. Corvaja,U. Zannier, An upper bound for the G.C.D. of and Math. Zeit.
|     | 243 | (2003), | 79-84. |     |     |     |     |     |     |     |     |     |
| --- | --- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
17

[2] Y.Bugeaud,F.Luca,Aquantitativeupperboundforthegreatestprimefactorof(ab+1)(ac+1)(bc+1),
| to appear | in Acta Arith.. |     |     |     |     |     |
| --------- | --------------- | --- | --- | --- | --- | --- |
[3] C. Fuchs, An upper bound for the G.C.D. of two linear recurring sequences, Math. Slovaca 53 (2003),
21-42.
[4] S. Hernandez, F. Luca, On the largest prime factor of (ab+1)(ac+1)(bc+1), to appear in Bol. Soc.
| Mat. Mexicana. |     |     |     |     |     |     |
| -------------- | --- | --- | --- | --- | --- | --- |
[5] P.Corvaja,U.Zannier,DiophantineequationswithpowersumsanduniversalHilbertsets,Indagationes
| Math., N.S. | 9 (3) (1998), | 317-332. |     |     |     |     |
| ----------- | ------------- | -------- | --- | --- | --- | --- |
[6] P. Corvaja, U. Zannier, On the greatest prime factor of (ab+1)(ac+1). Proceedings American Math.
| Soc. 131,6 | (2003), 1705-1709. |     |     |     |     |     |
| ---------- | ------------------ | --- | --- | --- | --- | --- |
[7] P. Corvaja, U. Zannier, Finiteness of integral values for the ratio of two linear recurrences, Inv. Math
| 149 (2002), | 431-451. |     |     |     |     |     |
| ----------- | -------- | --- | --- | --- | --- | --- |
[8] J.H. Evertse, On sums of S-units and linear recurrences, Compositio Math., 53 (1984), 225-244.
[9] M. Hindry, J.H. Silverman, Diophantine Geometry, Springer-Verlag,2000.
[10] S. Lang Fundamentals of Diophantine Geometry, Graduate Texts in Mathematics , Springer Verlag.
| [11] W.M. Schmidt, | Diophantine | Approximation, | Springer-Verlag | LNM 785. |     |     |
| ------------------ | ----------- | -------------- | --------------- | -------- | --- | --- |
[12] W.M. Schmidt, Diophantine Approximations and Diophantine Equations, Springer-Verlag LNM 1467,
1991.
U.Zannier,Someapplications ofDiophantineApproximationtoDiophantineEquations,ForumEditrice,
[13]
| Udine (2003).         |               |             |     |     |                  |               |
| --------------------- | ------------- | ----------- | --- | --- | ---------------- | ------------- |
| P. Corvaja            |               |             |     |     |                  | U. Zannier    |
| Dip. di               | Matematica e  | Informatica |     |     | Ist. Univ. Arch. | - D.C.A.      |
| Via delle             | Scienze       |             |     |     |                  | S. Croce, 191 |
| 33100 -               | Udine (ITALY) |             |     |     | 30135 Venezia    | (ITALY)       |
| corvaja@dimi.uniud.it |               |             |     |     | zannier@iuav.it  |               |
18