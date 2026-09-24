3102
guA
41
]TN.htam[
1v3313.8031:viXra
INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF
3-ADIC CANTOR SETS
WILLIAMABRAMANDJEFFREYC.LAGARIAS
Abstract. Motivated byaquestion ofErd˝os,this paper considersquestions
concerning the discrete dynamical system on the 3-adic integers Z3 given by
multiplication by 2. Let the 3-adic Cantor set Σ3,¯2 consist of all 3-adic in-
tegers whose expansions use only the digits 0 and 1. The exceptional set
E(Z3) is the set of all elements of Z3 whose forward orbits under this ac-
tion intersects the 3-adic Cantor set Σ3,¯2 infinitely many times. It has been
1
shown that this set has Hausdorff dimension at most and it has been con-
2
jectured that it has Hausdorff dimension 0. Approaches to upper bounds on
theHausdorffdimensionsofthesesetsleadstostudyofintersectionsofmulti-
plicative translates of Cantor sets by powers of 2. Moregenerally, this paper
studiesthestructureoffiniteintersectionsofgeneralmultiplicativetranslates
S = Σ3,¯2 ∩
M
1
1
Σ3,¯2 ∩···∩
M
1
n
Σ3,¯2 by integers 1 < M1 < M2 < ··· < Mn.
These sets are describable as sets of 3-adic integers whose 3-adic expansions
have one-sided symbolic dynamics given by a finite automaton. As a conse-
quence, the Hausdorff dimension of such a set is always of the form log3(β)
where β is an algebraic integer. This paper gives a method to determine the
automatonforgivendata(M1,...,Mn). Experimentalresultsindicatethatthe
Hausdorff dimension of such sets depends in a very complicated way on the
integers M1,...,Mn.
Contents
1. Introduction 2
1.1. Motivation: Erdo˝s problem 3
1.2. Generalized exceptional set problem 5
1.3. Algorithmic Results 6
1.4. Hausdorff dimension results: Two infinite families 7
1.5. Hausdorff dimension results: exceptional sets 8
1.6. Extensions of Results 9
1.7. Overview 9
1.8. Notation 9
2. Symbolic Dynamics and Graph-Directed Constructions 9
2.1. Symbolic Dynamics, Graphs and Finite Automata 9
2.2. p-Adic path sets, sofic shifts and p-adic path set fractals 10
2.3. p-Adic Symbolic Dynamics and Graph Directed Constructions 11
3. Structure of Intersection Sets (1,M ,M ,...,M ) 12
1 2 n
C
3.1. Constructing a path set presentation X(1,M) 12
3.2. Constructing a path set presentation X(1,M ,...,M ) 15
1 n
Date:August13,2013.
The first author received support from an NSF Graduate Research Fellowship. The second
authorreceivedsupportfromNSFgrantsDMS-0801029andDMS-1101373.
1

| 2         |     | WILLIAMABRAMANDJEFFREYC.LAGARIAS |     |     |               |     |     |     |
| --------- | --- | -------------------------------- | --- | --- | ------------- | --- | --- | --- |
| 3.3. Path | Set | Characterization                 |     | of  | (1,M 1 ,...,M | n ) |     | 16  |
C
| 3.4. Examples |            |     |       |        |     |     |     | 16  |
| ------------- | ---------- | --- | ----- | ------ | --- | --- | --- | --- |
| 4. Infinite   | Families   |     |       |        |     |     |     | 20  |
| 4.1. Basic    | Properties |     |       |        |     |     |     | 20  |
| 4.2. The      | family     | L   | =(1k) | = 1(3k | 1). |     |     | 21  |
|               |            | k   |       | 3 2    |     |     |     |     |
−
| 4.3. The | family | N   | =(10k | 11) | =3k+1. |     |     | 23  |
| -------- | ------ | --- | ----- | --- | ------ | --- | --- | --- |
|          |        |     | k     | − 3 |        |     |     |     |
4.4. Hausdorff dimension bounds for (1,M ,...,M ) with M in families 26
|     |     |     |     |     |     | 1 n | i   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
C
| 5. Applications |     |     |     |     |     |     |     | 28  |
| --------------- | --- | --- | --- | --- | --- | --- | --- | --- |
5.1. Hausdorff dimension of the generalized exceptional set (Z ) 28
E ⋆ 3
5.2. Bounds for approximations to the exceptional set (Z ) 29
3
E
| Acknowledgments |     |     |     |     |     |     |     | 30  |
| --------------- | --- | --- | --- | --- | --- | --- | --- | --- |
| References      |     |     |     |     |     |     |     | 30  |
1. Introduction
We study the following problem. Let the 3-adic Cantor set Σ := Σ be the
3 3,¯2
subset of all 3-adic integers whose 3-adic expansions consist of digits 0 and 1 only.
This set is a well-known fractal having Hausdorff dimension dim H (Σ ) = log 2
|     |     |     |     |     |     |     | 3   | 3 ≈ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
0.630929. By a multiplicative translate of such a Cantor set we mean a multiplica-
p Q
tively rescaled set rΣ 3 = rx : x Σ 3 , where we restrict to r = × being a
|     |     |     | {   | ∈   | }   |     | q ∈ |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
rationalnumber that is 3-integral,meaning that 3 does not divide q, In this paper
| we study | sets given | as  | finite intersections |     | of such | multiplicative | translates: |     |
| -------- | ---------- | --- | -------------------- | --- | ------- | -------------- | ----------- | --- |
n
1
|     |     |     | C(r | ,r , | ,r ):= | Σ , |     | (1.1) |
| --- | --- | --- | --- | ---- | ------ | --- | --- | ----- |
|     |     |     |     | 1 2  | n      | 3   |     |       |
|     |     |     |     | ···  |        | r i |     |       |
i=1
\
1
where now each is 3-integral. These sets are fractals and our object is to obtain
ri
bounds on their Hausdorff dimensions. Our motivation for studying this problem
| arose from | a problem |     | of Erdo˝s | [8] which | is described | in Section | 1.1. |     |
| ---------- | --------- | --- | --------- | --------- | ------------ | ---------- | ---- | --- |
InprincipletheHausdorffdimensionsofsetsC(r ,r , ,r )areexplicitlycom-
|     |     |     |     |     |     | 1 2 ··· | n   |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | --- |
putable in a closed form. This comes about as follows. We show each such set has
the property that the 3-adic expansions of all the members of C(r ,r , ,r ) are
|     |     |     |     |     |     |     | 1 2 ··· | n   |
| --- | --- | --- | --- | --- | --- | --- | ------- | --- |
characterizableastheoutputlabelsofallinfinitepathsinalabeledfiniteautomaton
whichstartfromamarkedinitialvertex. Generalsetsofsuchpathlabelsassociated
to a finite automaton form symbolic dynamical systems that we call path sets and
which we study in [1]. The sets C(r ,r , ,r ) are then p-adic path set fractals
|     |     |     |     |     | 1 2 n |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- |
···
(with p = 3), using terminology we introduced in [2]. These sets are collections
of all p-adic numbers whose p-adic expansions have digits described by the labels
along infinite paths according to a digit assignment map taking path labels in the
graphtop-adicdigits. In[2,Theorem2.10]weshowedthatap-adic path set fractal
isanysetY inZ constructedbyap-adicanalogueofarealnumbergraph-directed
p
fractal construction, as given in Mauldin and Williams [16]. This geometric object
Y is givenasthe set-valuedfixedpointofadilationfunctionalequationusingaset
ofp-adicaffinemaps, cf. [2,Theorem2.6]. We showedin[2,Theorem1.4]thatthe
ifX isap-adicpathsetfractalthenanymultiplicativetranslaterX byap-integral
rational number r is also a p-adic path set fractal. In addition p-adic path set
fractals are closed under set intersection, a property they inherit from path sets,
see [1, Theorem 1.2]. Since the 3-adic Cantor set is a 3-adic path set fractal, the

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 3
fullshiftontwosymbols,theseclosurepropertiesimmediatelyimply thateveryset
C(r ,r ,...,r ) is a 3-adic path set fractal.
1 2 n
In[2, Theorem1.1]weshowedthatthe Hausdorffdimensionofap-adicpathset
fractal X is directly computable from the adjacency matrix of a suitable presenta-
tion X. One has
dim (X)=log β,
H p
inwhichβ isthespectralradiusρ(A)oftheadjacencymatrixAofafiniteautoma-
ton which gives a suitable presentation of the given path set; see Section 2. This
spectral radius coincides with the Perron eigenvalue ([13, Definition 4.4.2]) of the
nonnegative integer matrix A=0, which is the largest real eigenvalue β 0 of A.
6 ≥
For adjacency matrices of graphs containing at least one directed cycle, which are
nonnegative integer matrices, the Perron eigenvalue is necessarily a real algebraic
integer, and also has β 1. In the case at hand we know a priori that 1 β 2.
≥ ≤ ≤
Everything here is algorithmically effective, as discussed in Sections 2 and 3.
This paper presents theoretical and experimental results about these sets. In
Section 3 we give an algorithm to compute an efficient presentation of the under-
lying path set of (1,M) for integers M 1, which is simpler than the general
C ≥
constructions given in [1], [2]. We extend this method to (1,M ,M ,...,M ). We
1 2 n
C
give a complete analysis of the structure of the resulting path set presentations for
twoinfinitefamilies (1,M )ofintegers M :k 1 whose3-adicexpansionstake
k k
C { ≥ }
anespecially simple form. These examples exhibit rathercomplicated automatain
the presentations. We experimentallyuse the algorithmfor (1,M ,M ,...,M )to
1 2 n
C
compute various examples indicating that the automata depend in an extremely
complicatedwayon3-adicarithmeticpropertiesofM. Thiscomplexityisreflected
inthe behaviorofthe Hausdorffdimensionfunction, andleads to manyopenques-
tions.
1.1. Motivation: Erd˝os problem. Erdo˝s [8] conjectured that for every n 9,
≥
the ternary expansion of 2n contains the ternary digit 2. A weak version of this
conjecture asserts that there are finitely many n such that the ternary expansion
of 2n consists of 0’s and 1’s. Both versions of this conjecture appear difficult.
In [11] the second author proposed a 3-adic generalization of this problem, as
follows. Let Z denote the 3-adic integers, and let a 3-adic integer α have 3-adic
3
expansion
(α) :=( a a a ) =a +a 3+a 32+ , with all a 0,1,2 .
3 2 1 0 3 0 1 2 i
··· · · ··· ∈{ }
Definition 1.1. The 3-adic exceptional set (Z ) is defined by
3
E
(Z ):= λ Z :for infinitely many n 0 the expansion (2nλ) omits the digit 2 .
3 3 3
E { ∈ ≥ }
The weak versionof Erdo˝s’s conjecture above is equivalent to the assertionthat
(Z ) does not contain the integer 1.
3
E
The exceptional set seems an interesting object in its own right. It is forward
invariant under multiplication by 2, and one may expect it to be a very small set
in terms of measure or dimension. At present it remains possible that the (Z )
3
E
is a countable set, or even that it consists of the single element 0 . In 2009 the
{ }
second author put forward the following conjecture asserting that the exceptional
set is small in the sense of Hausdorff dimension ( [11, Conjecture 1.7]).

4 WILLIAMABRAMANDJEFFREYC.LAGARIAS
Conjecture 1.2. (Exceptional Set Conjecture) The 3-adic exceptional set (Z )
3
E
has Hausdorff dimension zero, i.e.
dim ( (Z ))=0. (1.2)
H 3
E
As limited evidence in favor of this conjecture, the paper [11] showed that the
Hausdorffdimensionof (Z )isatmost 1,asexplainedbelow. Thatpaperinitiated
E 3 2
a strategy to obtain upper bounds for dim ( (Z )) based on the containment
H 3
E
relation
∞
(Z ) (k)(Z ), (1.3)
3 3
E ⊆ E
k=1
\
where
(k)(Z ):= λ Z :at least k values of (2nλ) omit the digit 2 . (1.4)
3 3 3
E { ∈ }
These sets form a nested family
Σ 3,¯2 =
E
(1)(Z 3 )
⊇E
(2)(Z 3 )
⊇E
(3)(Z 3 )
⊇···
The containment relation (1.3) immediately implies inequalities relating the Haus-
dorff dimension of these sets, namely
dim ( (Z )) Γ, (1.5)
H 3
E ≤
where Γ is defined by
Γ:= lim dim ( (k)(Z )). (1.6)
H 3
k E
→∞
Theinequality(1.5)raisesthesubsidiaryproblemofobtainingupperboundsfor
Γ, which in turn requires obtaining bounds for the individual dim ( (k)(Z )). We
H 3
E
note the possibility that dim ( (Z ))<Γ may hold.
H 3
E
The analysis of the sets (k)(Z ) for k 2 leads to the study of particular sets
3
E ≥
of the kind (1.1) considered in this paper. We have
(k)(Z )= (2m1,...,2mk). (1.7)
3
E C
0
≤
m1[ <...<mk
We nextgiveasimplification,showingthatforthepurposesofcomputingHaus-
dorffdimensionwemay,withoutlossofgenerality,restrictthissetuniontosubsets
having m
1
=0 so that 2m1 =1.
Definition 1.3. The restricted 3-adic exceptional set (Z ) is given by
1 3
E
(Z ):= λ Z :for n=0 and infinitely many other n, (2nλ) omits the digit 2 .
1 3 3 3
E { ∈ }
It is easy to see that
∞ 1
(Z )= (Z ).
E 3 2nE 1 3
n=0
[
Since the right side is a countable union of sets we obtain
1
dim ( (Z ))=sup dim ( (Z )) =dim ( (Z )).
H E 3 H 2nE 1 3 H E 1 3
n 0
≥ (cid:16) (cid:17)
and we also have
E
1 (Z 3 )
⊂
Σ 3,¯2 . Now set
E1 (k)(Z 3 ):= { λ ∈ Σ 3,¯2 :for at least k values of n ≥ 0, (2nλ) 3 omits the digit 2 } .
For 0<m <m < <m we have the set identities
1 2 k
···
1
C
(2m1,...,2mk)=
2m1C
(1,2m2− m1,...,2mk− m1).

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 5
Theseidentitiesyield E (k)(Z 3 )= ∞n=0 2 − n E1 (k)(Z 3 ).Again,sincethisisacountable
union of sets, we obtain the equality
S
dim ( (k)(Z ))=sup dim (2 n (k)(Z ) =dim ( (k)(Z ))
H E 3 H − E1 3 H E1 3
k 1
≥ (cid:16) (cid:17)
asserted above. It also follows that
Γ= lim dim (
(k)(Z
)). (1.8)
k
H E1 3
→∞
We now have
(k)(Z )= (1,2m1,...,2mk−1). (1.9)
E1 3 C
0
≤
m1<
[
...<mk−1
The right side of this expression is a countable union of sets, so we have
dim
H
(
E1
(k)(Z
3
))= sup dim
H C
(1,2m1,...,2mk−1) . (1.10)
0
≤
m1<...<mk−1(cid:16)
(cid:0)
(cid:1)(cid:17)
Upper bounds for the right side of this formula are obtained by bounding above
theHausdorffdimensionsofalltheindividualsets (1,2m1,...,2mk−1),oftheform
C
(1.1). Lower bounds may be obtained by determining the Hausdorff dimension of
specific individual sets (1,2m1,...,2mk−1). By this means the second author [11,
C
Theorem 1.6 (ii)] obtained the upper bound
1
Γ dim ( (2)(Z ))=dim ( (2) (Z )) , (1.11)
≤ H E 3 H E1 3 ≤ 2
and using (1.5) we conclude that
1
dim ( (Z )) . (1.12)
H 3
E ≤ 2
1.2. Generalized exceptional set problem. We areinterestedin obtainingim-
proved upper bounds on dim ( (Z )). To progress further with the approach
H 3
E
above, one needs a better understanding of the structure of sets (1,2m1,...,2mk),
C
with the hope to obtain uniform bounds on their Hausdorff dimension.
One approach to upper bounding the exceptional set is to relax its defining
conditions to allow arbitrary positive integers M in place of powers of 2. Since
the 3-adic Cantor set Σ 3,¯2 is forward invariant under multiplication by 3, we will
restrict to integers M 0(mod3).
6≡
For application to the exceptional set (Z ), the discussion in Section 1.1 indi-
3
E
cates that it suffices to consider the restricted family of sets (1,M ,...,M ), i.e.
1 n
C
takingM =1. We define arelaxedversionofthe restricted3-adicexceptionalset,
0
as follows.
Definition 1.4. The 3-adic generalized exceptional set is the set
(Z ):= λ Z :there are infinitely many M 1, M 0 (mod3), including M =1,
⋆ 3 3
E { ∈ ≥ 6≡
such that the 3-adic expansion (Mλ) omits the digit 2 .
3
}
WhenconsideringintersectivesetsC(1,M ,...,M ),wecanthenfurtherrestrict
1 n
to require all M 1 (mod3), since any M 2 (mod3) has C(1,M) = 0 . We
i
≡ ≡ { }
have
E
1 (Z 3 )
⊂E
⋆ (Z 3 )
⊂
Σ 3,¯2 and therefore
dim ( (Z ))=dim ( (Z )) dim ( (Z )). (1.13)
H 3 H 1 3 H ⋆ 3
E E ≤ E
Thus upper bounds for the Hausdorff dimension of the generalized exceptional set
yield upper bounds for that of the exceptional set.

| 6   |     | WILLIAMABRAMANDJEFFREYC.LAGARIAS |     |     |     |     |     |     |     |
| --- | --- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
Problem1.5. (GeneralizedExceptionalSetProblem)Determineupper andlower
bounds for the Hausdorff dimension of the generalized exceptional set (Z ). In
⋆ 3
| particular, | determine |     | whether | dim | ( (Z | ))=0 | or dim | ( (Z ))>0 | holds. E |
| ----------- | --------- | --- | ------- | --- | ---- | ---- | ------ | --------- | -------- |
|             |           |     |         | H   | ⋆ 3  |      |        | H ⋆ 3     |          |
|             |           |     |         |     | E    |      |        | E         |          |
(k)(Z
| We next | define | a family | of  | sets in | parallel | to  | 3   | ) above. We | define |
| ------- | ------ | -------- | --- | ------- | -------- | --- | --- | ----------- | ------ |
E1
| (k)(Z |     | Z   |     |     |     |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
⋆ 3 ):= λ 3 :there exist 1=M 1 <M 2 < <M k , with all M i 1(mod3),
| E   | {   | ∈         |     |                  |     |     | ···      |           | ≡   |
| --- | --- | --------- | --- | ---------------- | --- | --- | -------- | --------- | --- |
|     |     | such that | the | 3-adic expansion |     | (M  | λ) omits | the digit | 2 . |
|     |     |           |     |                  |     | i   | 3        |           |     |
}
| Then | in parallel | to  | the case | above, | we have |     |     |     |     |
| ---- | ----------- | --- | -------- | ------ | ------- | --- | --- | --- | --- |
(k)(Z
|                |     |         | )=  |            |           | (1,M  | ,...,M | ).  |     |
| -------------- | --- | ------- | --- | ---------- | --------- | ----- | ------ | --- | --- |
|                |     | ⋆       | 3   |            |           |       | 1      | k 1 |     |
|                |     | E       |     |            |           | C     |        | −   |     |
|                |     |         |     | 1= M 1< .. | .< M k −  | 1     |        |     |     |
|                |     |         |     | M i≡ 1 [ ( | m o d 3 ) |       |        |     |     |
| In consequence |     | we have | the | inclusion  |           |       |        |     |     |
|                |     |         |     |            | ∞         | (k)(Z |        |     |     |
|                |     |         |     | (Z )       |           |       | ).     |     |     |
|                |     |         |     | E ⋆ 3      | ⊆         | E ⋆   | 3      |     |     |
k=1 \
| This inclusion |        | yields the | bound |       |        |        |     |     |        |
| -------------- | ------ | ---------- | ----- | ----- | ------ | ------ | --- | --- | ------ |
|                |        |            |       | dim H | ( ⋆ (Z | 3 )) Γ | ,   |     | (1.14) |
|                |        |            |       |       | E      | ≤      | ∗   |     |        |
| where we       | define |            |       |       |        |        |     |     |        |
(k)
|     |     |     | Γ   | ⋆ := lim | dim | H ( ⋆ (Z | )). |     | (1.15) |
| --- | --- | --- | --- | -------- | --- | -------- | --- | --- | ------ |
|     |     |     |     | k        |     | E        | 3   |     |        |
→∞
| As far as | we know | it is  | possible     | that | dim H         | ( ⋆ (Z 3 | ))<Γ      | may occur. |     |
| --------- | ------- | ------ | ------------ | ---- | ------------- | -------- | --------- | ---------- | --- |
|           |         |        |              |      |               | E        |           | ∗          |     |
| The       | second  | author | [11, Theorem |      | 1.6] obtained |          | the upper | bound      |     |
1
|          |              |     |         | Γ dim | ( (2)(Z | ))  | ,   |     | (1.16) |
| -------- | ------------ | --- | ------- | ----- | ------- | --- | --- | --- | ------ |
|          |              |     |         |       | H ⋆     | 3   |     |     |        |
|          |              |     |         | ∗ ≤   | E       |     | ≤ 2 |     |        |
| which in | fact yielded |     | (1.11). |       |         |     |     |     |        |
Our interest in the generalized exceptional set problem stemmed from the fact
that if it were true that dim ( (Z )) = 0, then the Exceptional Set Conjecture
|     |     |     |     | H ⋆ | 3   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
E
1.2 would follow. However a main result of our investigation establishes that this
| does not | hold: | we obtain | the | lower bounds |     |     |     |     |     |
| -------- | ----- | --------- | --- | ------------ | --- | --- | --- | --- | --- |
1
|     |     | Γ   | dim | ( (Z | ))  | log 2 | 0.315464, |     |     |
| --- | --- | --- | --- | ---- | --- | ----- | --------- | --- | --- |
|     |     | ⋆   |     | H ⋆  | 3   | 3     |           |     |     |
|     |     |     | ≥   | E    | ≥   | 2     | ≈         |     |     |
see Theorem 1.9 below. This inconvenient fact limits the upper bounds attainable
(Z
| on dim H | ( 3 | )) via the | relaxed | problem. |     |     |     |     |     |
| -------- | --- | ---------- | ------- | -------- | --- | --- | --- | --- | --- |
E
1.3. Algorithmic Results. We study the size of intersections of multiplicative
translatesofthe3-adicCantorsetΣ :=Σ ,asmeasuredbyHausdorffdimension.
|          |     |      |        | 3      |       | 3,¯2        |     |          |     |
| -------- | --- | ---- | ------ | ------ | ----- | ----------- | --- | -------- | --- |
| We study | the | sets |        |        |       |             |     |          |     |
|          |     |      |        |        |       | 1           |     | 1        |     |
|          |     | (1,M | ,...,M | n ):=Σ | 3,¯2∩ | Σ 3,¯2∩···∩ |     | Σ 3,¯2 . |     |
|          |     | C    | 1      |        |       | M           |     | M        |     |
|          |     |      |        |        |       | 1           |     | n        |     |
where 1 < M < < M are positive integers. As remarked above, via results
|     | 1   |     | n   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
···
in [1], [2] these sets have a nice description, with their members having p-adic
expansions describable by finite automata, which permits effective computation
of their Hausdorff dimension. These results are reviewed in Section 2, and the
necessary definitions for presentations of a path set used in the following theorem
appear there.

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 7
| Theorem | 1.6. | (Dimension |     | of C(1,M | 1 ,...,M | n )) |     |     |     |
| ------- | ---- | ---------- | --- | -------- | -------- | ---- | --- | --- | --- |
(1) There is a terminating algorithm that takes as input any finiteset of integers
1 M < ... < M , and gives as output a labeled directed graph = (G, )
|     | 1   |     | n   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ≤   |     |     |     |     |     |     |     |     | G L |
with a marked starting vertex v , which is a presentation of a path set X =
0
X(1,M ,M , ,M )describing the3-adic expansions of theelementsof thespace
|     | 1 2 |     | n   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
···
|     |     |      |          |        |     | 1   |       | 1     |     |
| --- | --- | ---- | -------- | ------ | --- | --- | ----- | ----- | --- |
|     |     | (1,M | 1 ,...,M | n ):=Σ | 3   | Σ   | 3 ... | Σ 3 . |     |
|     |     | C    |          |        | ∩   | M   | ∩ ∩   | M     |     |
|     |     |      |          |        |     | 1   |       | n     |     |
This presentation is right-resolving and all vertices are reachable from the marked
| vertex. | The graph | G   | has at | most | n (1+ | 1M  | ) vertices. |     |     |
| ------- | --------- | --- | ------ | ---- | ----- | --- | ----------- | --- | --- |
|         |           |     |        |      | i=1   |     | i           |     |     |
|         |           |     |        |      |       | ⌊2  | ⌋           |     |     |
(2) The topological entropy β of the path set X is the Perron eigenvalue of the
Q
adjacency matrix A of the directed graph G. It is a real algebraic integer satisfying
| 1 β | 2. Furthermore |     | the | Hausdorff | dimension |     |     |     |     |
| --- | -------------- | --- | --- | --------- | --------- | --- | --- | --- | --- |
≤ ≤
|     |     |     | dim | ( (1,M | ,...,M | ))=log |     | β.  |     |
| --- | --- | --- | --- | ------ | ------ | ------ | --- | --- | --- |
|     |     |     |     | H      | 1      | n      | 3   |     |     |
C
| This dimension |     | falls | in the | interval | [0,log | 2]. |     |     |     |
| -------------- | --- | ----- | ------ | -------- | ------ | --- | --- | --- | --- |
3
This construction is quite explicit in the special case (1,M). In that case
C
alreadythe associatedgraphsGcanbe verycomplicated,andthere existexamples
wherethegraphhasanarbitrarilylargenumberofstronglyconnectedcomponents,
cf. [3].
WehavecomputedHausdorffdimensionsofmanyexamplesofsuchintersections.
In the process we have found some infinite families of integers where the graph
structures areanalyzable,see Section4 and[3]. From the viewpointof fractalcon-
structions,the sets constructedgive specific interesting examples ofgraph-directed
fractals, which appear to have structure depending on the integers (M ,..,M ) in
1 n
| an intricate | way. |     |     |     |     |     |     |     |     |
| ------------ | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
1.4. Hausdorff dimension results: Two infinite families. There are some
simple properties of the 3-adic expansion of M (which coincides with the ternary
expansion of M, read backwards) which restrict the Hausdorff dimension of sets
(1,M).We beginwithsomesimple restrictionsonthe Hausdorffdimensionwhich
C
can be read off from the 3-adic expansion of M; this coincides with the ternary
expansion of M, written (M) , written backwards, where we write the ternary
3
expansion
k
3j.
|     |     | (M) | :=(a k | a k   | a a ) | ,   | for M | = a j |     |
| --- | --- | --- | ------ | ----- | ----- | --- | ----- | ----- | --- |
|     |     | 3   |        | 1 ··· | 1 0 3 |     |       |       |     |
−
X j=0
If the first nonzero 3-adic digit a = 2, then (1,M) = 0 , whence its Haus-
|     |     |     |     |     | 0   |     | C   | { } |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
dorff dimension dim ( (1,M)) = 0. On the other hand, if the positive integers
H
C
M 1 ,...,M k all all digits a j = 0 or a j = 1 in their 3-adic expansions, then the
| Hausdorff | dimension |     | dim ( | (1,M | ,M ,...,M | ))  | must | be positive. |     |
| --------- | --------- | --- | ----- | ---- | --------- | --- | ---- | ------------ | --- |
|           |           |     | H     |      | 1 2       | k   |      |              |     |
C
We have found several infinite families of integers having ternary expansions
of a simple form, whose path set presentations have a regular structure in the
familyparameterk,thatpermitstheirHausdorffdimensiontobedetermined. The
|                      |     |     | =3k | =(10k) |                       |     |     | (1,3k)=Σ |              |
| -------------------- | --- | --- | --- | ------ | --------------------- | --- | --- | -------- | ------------ |
| simplestfamilytakesM |     |     | 1   |        | 3 . Inthistrivialcase |     |     |          | 3,¯2 ,whence |
C
|     |     |     | dim | ( (1,M | ))=log | 2   | 0.630929. |     | (1.17) |
| --- | --- | --- | --- | ------ | ------ | --- | --------- | --- | ------ |
|     |     |     | H   |        | k      | 3   |           |     |        |
|     |     |     |     | C      |        |     | ≈         |     |        |
In Section 4 we analyze two other infinite families in detail, as follows. The first of
| these families |     | is L = | 1(3k | 1)=(1k) | ,   | for k | 1.  |     |     |
| -------------- | --- | ------ | ---- | ------- | --- | ----- | --- | --- | --- |
|                |     | k      | 2    |         | 3   |       |     |     |     |
|                |     |        |      | −       |     | ≥     |     |     |     |

8 WILLIAMABRAMANDJEFFREYC.LAGARIAS
Theorem 1.7. (Infinite Family L = 1(3k 1))
k 2 −
(1) Let L = 1(3k 1) = (1k) . The path set presentation ( ,v ) for the path
k 2 − 3 G 0
set X(1,L ) underlying (1,L )) has exactly k vertices and is strongly connected.
k k
C
(2) For every k 1,
≥
dim ( (1,L )=dim (1,(1k) )=log β ,
H C k H C 3 3 k
where β is the unique real root greater than 1 of λk λk 1 1=0.
k −
− −
(3) For all k 3 there holds
≥
log k loglog(k)
dim (1,L ) = 3 +O .
H k
C k k
(cid:16) (cid:17) (cid:18) (cid:19)
The Hausdorffdimension of the set dim ( (1,L )) is positive but approaches0
H k
C
as k . This result is proved in Section 4.2.
→∞
Secondly, we consider the family N = 3k +1 = (10k 11) . Our main results
k − 3
concern this family.
Theorem 1.8. (Infinite Family N =3k+1)
k
(1) Let N =3k+1=(10k 11) . The path set presentation ( ,v ) for the path
k − 3 0
G
set X(1,N ) underlying (1,N ) has exactly 2k vertices and is strongly connected.
k k
C
(2) For every integer k 1, there holds
≥
1+√5
dim ( (1,N ))=dim (1,(10k 11) )=log 0.438018.
H C k H C − 3 3 2 ≈
(cid:18) (cid:19)
Here the Hausdorff dimension is constant as k . Theorem 1.8 is a direct
→ ∞
consequenceofresultsestablishedinSection4.3(Theorem4.4andProposition4.5).
Wealsoincluderesultsonmultipleintersectionsofsetsinthetwoinfinitefamilies
above in Section 4.4. It is easy to see that for each infinite family above, the
Hausdorffdimensions of arbitrarilylargeintersectionsare alwayspositive. We give
somelowerboundsonthedimension;Theorem4.8givesmultiple intersectionsthat
establish Γ 1log 2.
⋆ ≥ 2 3
In a sequel [3] we analyze a third infinite family P = (20k 11) = 2 3k +1,
k − 3
·
whose underlying path set graphs exhibit much more complicated behavior; they
have an unbounded number of strongly connected components as k .
→∞
1.5. Hausdorff dimension results: exceptional sets. In addition we are able
tocombinegraphsintheinfinitefamily (1,N )insuchawaytoget (1,M ,M ,...,M )
k 1 2 n
C C
with distinct M 1 (mod3) which have Hausdorff dimension further bounded
k
≡
away from zero.
InSection5.1weestablishthefollowinglowerboundontheHausdorffdimension
of the generalized exceptional set. We are indebted to A. Bolshakov for observing
this result, which improves on Theorem 4.8.
Theorem 1.9. The generalized exceptional set satisfies
⋆
E
1
dim ( ) log 2 0.315464.
H E ⋆ ≥ 2 3 ≈
In fact,
1
dim H ( { λ ∈ Σ 3,¯2 : N 2k+1 λ ∈ Σ 3,¯2 for allk ≥ 1 } ) ≥ 2 log 3 2.

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 9
This result is an immediate corollary of Theorem 5.1. The proof strongly uses
the fact that the integers N have only two nonzero 3-adic digits.
2k+1
In Section 5.2 we give numerical improvements on the lower bounds in [11] for
smallkfortheHausdorffdimensionoftheenclosingsets (k)(Z )thatupperbound
3
E
thatofthe exceptionalset (Z ). These improvementscome viaexplicitexamples.
3
E
1.6. Extensions of Results. The results ofthis paper showthat the Generalized
ExceptionalSet (Z ) has positive Hausdorff dimension. Theorem1.9 shows that
3
E∗
to make further progress on the Exceptional Set Conjecture one cannot relax the
problem to consider general integers M; it will be necessary to consider a smaller
classonintegersthathavesomespecialpropertiesincommonwiththe integers2k.
In a sequel [3] we investigate another approach towards the Exceptional Set
Conjecture. Let n (M) denote the number of nonzero 3 digits of M. It asks
3
whetherthe dim (1,M)necessarilydecreasesto 0asn (M) . Itisaknown
H 3
C →∞
fact that the number of nonzero ternary digits in (2n) goes to infinity as n ,
3
→∞
i.e. for each k 2 there are only finitely many n with (2n) having at most
3
≥
k nonzero ternary digits. This result was first established in 1971 by Senge and
Straus, see [18], and a quantitative version of this assertion follows from results of
C.L.Stewart[20,Theorem1]. Itfollowsthatifitweretruethatdim (1,M) 0
H
C →
as n (M) , then the Exceptional Set Conjecture would follow.
3
→∞
This paper and its sequel [3] study the Hausdorff dimension of these sets in the
special case of multiplicative translates of 3-adic Cantor sets, but one may also
considermany more complicated pathset fractals in the sense of [2] in place of the
Cantorset. Thealgorithmicmethodsofthispaperapplytop-adicnumbersforany
primep andto the g-adicnumbersconsideredbyMahler[14]foranyintegerg 2.
≥
1.7. Overview. Section2reviewspropertiesofp-adicpathsetsandtheirsymbolic
dynamics, drawing on [1] and [2]. The general framework of these papers includes
intersections of multiplicative translates of 3-adic Cantor sets as a special case.
Section2alsostatesaformulaforcomputingthe Hausdorffdimensionofsuchsets.
Section 3 of this paper gives algorithmic constructions and proves Theorem 1.6.
It also presents examples. Section 4 studies two infinite families of intersections
of 3-adic Cantor sets and proves Theorems 1.7 and 1.8. Section 5 gives applica-
tions,whichincludethelowerboundonthe Hausdorffdimensionofthegeneralized
exceptional set (Z ) and lower bounds on dim ( (k)(Z )) for small k.
⋆ 3 H 3
E E
1.8. Notation. The notation (m) means either the base 3 expansion of the posi-
3
tiveintegerm,orelsethe3-adicexpansionof(m) . Inthe3-adiccasethisexpansion
3
istobereadrighttoleft,sothatitiscompatiblewiththeternaryexpansion. That
is, α= ∞j=0 a j 3j would be written (
···
a 2 a 1 a 0 ) 3 .
P
2. Symbolic Dynamics and Graph-Directed Constructions
2.1. Symbolic Dynamics, Graphs and Finite Automata. The constructions
ofthis paper arebasedonthe factthat the points in intersectionsof multiplicative
translatesof3-adicCantorsetshave3-adicexpansionsthataredescribableinterms
of allowable paths generated by finite directed labeled graphs . We use symbolic
dynamics on certain closed subsets of the one-sided shift space Σ = N with fixed
A
symbol alphabet , which for our application will be specialized to = 0,1,2 .
A A { }

| 10  |     |     | WILLIAMABRAMANDJEFFREYC.LAGARIAS |     |     |     |     |     |
| --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- |
A basic reference for directed graphs and symbolic dynamics, which we follow, is
| Lind | and | Marcus [13]. |     |     |     |     |     |     |
| ---- | --- | ------------ | --- | --- | --- | --- | --- | --- |
By a graph we mean a finite directed graph, allowing loops and multiple edges.
A labeled graph is a graph assigning labels to each directed edge; these labels are
drawn from a finite symbol alphabet. A labeled directed graph can be interpreted
asafinite automatoninthesenseofautomatatheory. Inourapplicationsto3-adic
digitsets,thelabelsaredrawnfromthealphabet = 0,1,2 .Inadirectedgraph,
|     |     |     |     |     |     | A { } |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- |
a vertex is a source if all directed edges touching that vertex are outgoing; it is a
sinkifalldirectededgestouchingthatedge areincoming. Avertexisessential ifit
isneither asourcenorasink, andis calledstrandedotherwise. Agraphis essential
if all of its vertices are essential. A graph G is strongly connected if for each two
vertices i,j there is a directed path from i to j. We let SC(G) denote the set of
| strongly | connected |     | component | subgraphs | of G. |     |     |     |
| -------- | --------- | --- | --------- | --------- | ----- | --- | --- | --- |
We use some basic facts from Perron-Frobeniustheory of nonnegative matrices.
ThePerron eigenvalue([13,Definition4.4.2])ofanonnegativerealmatrixA=0is
|     |     |     |     | 0ofA. |     |     |     | 6   |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- |
thelargestrealeigenvalueβ Anonnegativematrixisirreducibleifforeach
≥
row and column (i,j) some power Am has (i,j)-th entry nonzero. A nonnegative
matrixAisprimitiveifsomepowerAk foranintegerk 1hasallentriespositive;
≥
primitivityimpliesirreducibilitybutnotviceversa. ThePerron-Frobeniustheorem,
| [13, | Theorem | 4.2.3] | for an | irreducible | nonnegative | matrix A states | that: |     |
| ---- | ------- | ------ | ------ | ----------- | ----------- | --------------- | ----- | --- |
(1) The Perroneigenvalueβ is geometricallyand algebraicallysimple, and has
|     | an  | everywhere | positive | eigenvector | v.  |     |     |     |
| --- | --- | ---------- | -------- | ----------- | --- | --- | --- | --- |
(2) All other eigenvaluesµ have µ β, so that β =σ(A), the spectralradius
| |≤
|     | of  | A.  |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
(3) Any other everywhere positive eigenvector must be a positive mulitiple of
v.
For a general nonnegative real matrix A = 0, the Perron eigenvalue need not be
6
simple,butitstillequalsthespectralradiusσ(A)andithasatleastoneeverywhere
| nonnegative |     | eigenvector. |     |     |     |     |     |     |
| ----------- | --- | ------------ | --- | --- | --- | --- | --- | --- |
We apply this theory to adjacency matrices of graphs. A (vertex-vertex) adja-
|     |     | A=  | A   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
cency matrix G of the directed graph G has entry a ij counting the number
of directed edges from vertex i to vertex j. The adjacency matrix is irreducible if
and only if the associated graph is strongly connected, and we also call the graph
irreducibleinthiscase. Hereprimitivityoftheadjacencymatrixofadirectedgraph
Gis equivalentto the graphbeing stronglyconnectedandaperiodic,i.e. the great-
est common divisor of its (directed) cycle lengths is 1. For an adjacency matrix
of a graph containing at least at least one directed cycle, its Perron eigenvalue is
necessarily a real algebraic integer β 1 (see Lind [12] for a characterization of
≥
these numbers).
2.2. p-Adic path sets, sofic shifts and p-adic path set fractals. Our basic
objects are specialcases ofthe following definition. A pointed graph is a pair ( ,v)
G
consistingofa directedlabeledgraph =(G, ) anda markedvertexv of . Here
|     |     |     |     |     | G E |     | G   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
G is a (directed) graph and is an assignment of labels (e,ℓ) = (v ,v ,ℓ) to the
1 2
E
edges of G, where every edge gets a unique label, and no two triples are the same
| (but | multiple | edges | and loops | are permitted | otherwise). |     |     |     |
| ---- | -------- | ----- | --------- | ------------- | ----------- | --- | --- | --- |
Definition 2.1. Givenapointedgraph( ,v)its associatedpath set =X (v)
| N   |     |     |     |     | G   |     | P N G | ⊂   |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- |
is the set of all infinite one-sided symbol sequences (x ,x ,x ,...) , giving
|     |     |     |     |     |     | 0 1 | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A   |     |     |     |     |     |     | ∈A  |     |

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 11
the successive labels of all one-sided infinite walks in issuing from the distin-
G
guished vertex v. Many different ( ,v) may give the same path set , and we call
| any such | ( ,v) a presentation |     | of  | G . |     | P   |     |
| -------- | -------------------- | --- | --- | --- | --- | --- | --- |
|          | G                    |     | P   |     |     |     |     |
An important class of presentations have the following extra property. We say
that a directed labeled graph = (G,v) is right-resolving if for each vertex of
|     |     |     | G   |     |     |     | G   |
| --- | --- | --- | --- | --- | --- | --- | --- |
all directed edges outward have distinct labels. (In automata theory is called a
G
deterministic automaton.) One can show that every path set has a right-resolving
presentation.
Note that the labeled graph without a marked vertex determines a one-sided
G
sofic shift in the sense of symbolic dynamics, as defined in [1]. This sofic shift
comprises the set union of the path sets at all vertices of . Path sets are closed
G
setsintheshifttopology,butareingeneralnon-invariantundertheone-sidedshift
operator. Thosepathsets thatareinvariantareexactlytheone-sidedsoficshifts
P
| [1, Theorem | 1.4]. |     |     |     |     |     |     |
| ----------- | ----- | --- | --- | --- | --- | --- | --- |
We study the path set concept in symbolic dynamics in [1]. The collection of
pathsetsX :=X inagivenalphabetisclosedunderfiniteunionandintersec-
( ,v0)
tion ([1]). The symbolic G dynamics analogue of Hausdorff dimension is topological
| entropy. | The topological | entropy | of  | a path | set H top (X) is given | by  |     |
| -------- | --------------- | ------- | --- | ------ | ---------------------- | --- | --- |
1
|     |     | H   | (X):=limsup |     | logN (X), |     |     |
| --- | --- | --- | ----------- | --- | --------- | --- | --- |
|     |     |     | top         |     | n         |     |     |
|     |     |     |             | n   | n         |     |     |
→∞
whereN (X)countsthe numberofdistinctblocksofsymbolsoflenghnappearing
n
in elements of X. The topological entropy is easy to compute for right-resolving
| presentation. | By [1, | Theorem | 1.13], | it is    |     |     |       |
| ------------- | ------ | ------- | ------ | -------- | --- | --- | ----- |
|               |        |         | H      | (X)=logβ |     |     | (2.1) |
top
whereβ isthePerroneigenvalueoftheadjacencymatrixA=A G oftheunderlying
| directed | graph G of | , e.g. | the spectral | radius | of A. |     |     |
| -------- | ---------- | ------ | ------------ | ------ | ----- | --- | --- |
G
2.3. p-Adic Symbolic Dynamics and Graph Directed Constructions. We
now suppose = 0,1,2,...,p 1 . We can view the elements of a path set X
|     | A { |     | −   | }   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
on this alphabet geometrically as describing the digits in the p-adic expansionof a
|     |     |     |     |     | N Z |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
p-adic integer. This is done using a map φ: p . from symbolsequences into
|     |     |     |     |     | A → |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
Z . WecalltheresultingimagesetK =φ(X)ap-adicpathsetfractal. Suchsetsare
p
studied in [2], where they are related to graph-directed fractal constructions. The
class of p-adic path set fractals is closed under p-adic addition and multiplication
| by rational | numbers | r Q | that lie | in Z ([2]). |     |     |     |
| ----------- | ------- | --- | -------- | ----------- | --- | --- | --- |
p
∈
It is possible to compute the Hausdorff dimension of a p-adic path set fractal
directly from a suitable presentation of the underlying path set X = X (v). We
| will use | the following | result. |     |     |     |     | G   |
| -------- | ------------- | ------- | --- | --- | --- | --- | --- |
Proposition2.2. Let p bea prime, and K a set of p-adic integers whose allowable
p-adic expansions are described by the symbolic dynamics of a p-adic path set X
K
on symbols = 0,1,2, ,p 1 . Let ( ,v ) be a presentation of this path set
|     | A { | ··· | −   | }   | G 0 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
that is right-resolving.
|     |     | Z   |     |     | k   | Z   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
( 1) T he m a p φ p : p [ 0 ,1] t a ki n g α = ∞k a k p p t o t h e r e al nu m be r
|     |     | →   |     |     | = 0 ∈ |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- |
wit h ba se p ex p an s io n φ ( α) : = ∞k a k is a c o n t in u o u s m a p , a n d t h e im ag e o f
|     |     | p   |     | = 0 p k + 1 |     |     |     |
| --- | --- | --- | --- | ----------- | --- | --- | --- |
P
K under this map, K ′ :=φ p (K) [0,1], is a graph-directed fractal in the sense of
P⊂
Mauldin-Williams.

12 WILLIAMABRAMANDJEFFREYC.LAGARIAS
(2) The Hausdorff dimension of the p-adic path set fractal K is
dim (K)=dim (K )=log β, (2.2)
H H ′ p
where β is the spectral radius of the adjacency matrix A of G.
Proof. These results are proved in [2, Section 2]. (cid:3)
In this paper we treat the case p= 3 with = 0,1,2 . The 3-adic Cantor set
A { }
is a 3-adic path set fractal, so these general properties above guarantee that the
intersectionofafinitenumberofmultiplicativetranslatesof3-adicCantorsetswill
itself be a 3-adic path set fractal K, generated from an underlying path set.
To do calculations with such sets we will need algorithms for convertingpresen-
tations of a given p-adic path set to presentations of new p-adic path sets derived
by the operations above. The p-adic arithmetic operations are treated in [2] and
union and intersection are treated in [1].
3. Structure of Intersection Sets (1,M ,M ,...,M )
1 2 n
C
We show that the sets C(1,M ,...,M ) consist of those 3-adic integers whose
1 n
3-adic expansions are describable as path sets X(1,M , ,M ). We also present
1 n
···
an algorithm which when given the data (M ,...,M ) as input produces as output
1 n
a presentation =(G,v ) of the path set X(1,M ,...,M ).
0 1 n
G
3.1. Constructing a path set presentation X(1,M). We describe analgorith-
mic procedure to obtain a path set presentationX(1,M)for the 3-adic expansions
of elements in (1,M). Since (1,3jM) = (1,M), we may reduce to the case
C C C
M 0 (mod 3) and since (1,M)= 0 if M 2 (mod3) it suffices to consider
6≡ C { } ≡
the case M 1(mod3).
≡
Theorem 3.1. For M 1, with M 1 (mod3), the set (1,M) = Σ 1 Σ
≥ ≡ C 3 ∩ M 3
has 3-adic expansions given by a path set X(1,M) which has an algorithmically
computable path set presentation ( ,v ), in which the vertices v are labeled with
0 m
G
a subset of the integers 0 m 1M , always including m=0, and of cardinality
≤ ≤⌊2 ⌋
at most M . This presentation is right-resolving, connected and essential.
⌊ 2 ⌋
Proof. The labeled graph = (G, ) will have path labels drawn from 0,1 and
G L { }
theverticesv ofthe underlyingdirectedgraphGwillbe labeledbyasubsetofthe
j
integers j satisfying 0 N M +1. The marked vertex v corresponds to N =0
0
≤ ≤
and is the starting vertex of the algorithm.
The idea is simple. Suppose that
∞ 1
α:= a 3j Σ Σ .
j 3 3
∈ ∩ M
j=0
X
Here all a 0,1 and in addition
j
∈{ }
∞
Mα= b 3j Σ .
j 3
∈
j=0
X
Suppose the first n digits
n 1
−
α = a 3j,
n j
j=0
X

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 13
| are chosen. | Since M | 1   | (mod3) | this uniquely | specifies | the first | n digits | of  |
| ----------- | ------- | --- | ------ | ------------- | --------- | --------- | -------- | --- |
≡
m+n 1
− b(n)3j,
|     |     |     | Mα  | :=  |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | n   | j   |     |     |     |
X j=0
namely
b(n)
|     |     |     | =b  | for 0 | j n | 1,  |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- |
|     |     |     | j   | j     |     |     |     |     |
|     |     |     |     | ≤     | ≤ − |     |     |     |
b(n)
which have b j 0,1 , for 0 j n 1. Here the remaining digits for
|     | ∈ {                 | }   | ≤    | ≤ − |     |     |     | n+k |
| --- | ------------------- | --- | ---- | --- | --- | --- | --- | --- |
| 1 k | m are unrestricted, |     | with |     |     |     |     |     |
≤ ≤
|     |     |     | m=  | log M | +1. |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- |
|     |     |     |     | ⌊ 3 ⌋ |     |     |     |     |
WehavefollowedapathinthegraphGcorrespondingtoedgeslabeled(a ,a ,...,a ).
|     |     |     |     |     |     |     |     | 0 1 n 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- |
The vertex we arriveat after these steps will be labeled by the value of the “carry- −
| digit” part | of β n , which | is  |     |       |     |     |     |     |
| ----------- | -------------- | --- | --- | ----- | --- | --- | --- | --- |
|             |                |     |     | m+n 1 |     |     |     |     |
− b(n)3j
|     |     |     | N = |     | n.  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | j   | −   |     |     |     |
j=n
X
b(n)
The value of the bottom 3-adic digit n of N will determine the allowable exit
edges from vertex v , and the label of the vertices reached. The requirement is
N
| that the | next digit | a satisfy |     |     |     |     |     |     |
| -------- | ---------- | --------- | --- | --- | --- | --- | --- | --- |
n
+b(n)
|     |     |     | a   | 0,1(mod3) |     |     |     | (3.1) |
| --- | --- | --- | --- | --------- | --- | --- | --- | ----- |
|     |     |     | n   | n ≡       |     |     |     |       |
If such a value is chosen, then we will be able to create a valid α and β :=
|        |           |     |        |          |         |     | n+1 | n+1 |
| ------ | --------- | --- | ------ | -------- | ------- | --- | --- | --- |
| Mα n+1 | will have |     |        |          |         |     |     |     |
|        |           |     | b(n+1) | =a +b(n) | (mod3). |     |     |     |
|        |           |     | n      | n n      |         |     |     |     |
There always exists at least one exit edge from each reachable vertex v , since for
N
| b(n) |     |     |     | b(n) |     |     |     |     |
| ---- | --- | --- | --- | ---- | --- | --- | --- | --- |
= 0 the admissible a = 0,1; for = 1 the only admissible a = 0, and for
| n   |     |     | n   | n   |     |     | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
b(n)
n = 2 the only admissible a n = 1, in order that the next digits a n+1 ,b n+1 both
| belong to | 0,1 . |     |     |     |     |     |     |     |
| --------- | ----- | --- | --- | --- | --- | --- | --- | --- |
{ }
TheimportantpointisthatthevertexlabelN isallthatmustberememberedto
decideonanadmissibleexitedgeinthenextstep,sinceitsbottomdigitdetermines
| the allowable | exit edge | values | a   | 0,1 by requiring |     |     |     |       |
| ------------- | --------- | ------ | --- | ---------------- | --- | --- | --- | ----- |
|               |           |        | ⊂{  | }                |     |     |     |       |
|               |           |        | a+N | 0,1 (mod3),      |     |     |     | (3.2) |
≡
| and for | an exit edge | labeled | a one | can determine | the | new vertex | label | v N′ as |
| ------- | ------------ | ------- | ----- | ------------- | --- | ---------- | ----- | ------- |
N +Ma
|     |     |     | N   | :=  | .   |     |     | (3.3) |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- |
′
|     |     |     |     | ⌊ 3 | ⌋   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
To the graphG one adds a directed edge for eachallowable value a =0 or 1 from
n
| N to N | labeled by | a . |     |     |     |     |     |     |
| ------ | ---------- | --- | --- | --- | --- | --- | --- | --- |
|        | ′          | n   |     |     |     |     |     |     |
Now one sees that the are only finitely many vertices v that can be reached
N
from the vertex v . One proves by induction on the number of steps n taken that
0
| any reachable | vertex | v N has | vertex | label. |     |     |     |     |
| ------------- | ------ | ------- | ------ | ------ | --- | --- | --- | --- |
M
|     |     |     | 0   | N      | .   |     |     |     |
| --- | --- | --- | --- | ------ | --- | --- | --- | --- |
|     |     |     |     | ≤ ≤⌊ 2 | ⌋   |     |     |     |
This holds for the initial vertex, while for the induction step, we obtain from (3.3)
that
|     |     |     | N +Ma | M/2+M |     | M   |     |     |
| --- | --- | --- | ----- | ----- | --- | --- | --- | --- |
|     |     | N   | ′     |       |     | .   |     |     |
|     |     |     | ≤ 3   | ≤     | 3   | ≤ 2 |     |     |

14 WILLIAMABRAMANDJEFFREYC.LAGARIAS
Thus the process of constructing the graph will halt.
It is easily seen that the presentation = (G,v ) obtained this way has the
0
G
desired properties.
(1) The graph G is right-resolving because there every vertex has exit edges
with distinct edge-labels by construction.
(2) The graph G is essential because every vertex has at least one admissible
exit edge, as shown above.
(3) The graph is connected since we include in it only vertices reachable from
v .
0
Since G is essential, is a presentation of a certain 3-adic path set via the corre-
G
spondencetakinginfinitewalksbeginningatthev -statein towordsintheedges
0
G
traversed. Denote this path set X .
,0
G
It remains to prove that this is the path set X(1,M) corresponding to (1,M),
C
which is the claim that
X =X(1,M).
,0
G
To prove the claim, let Φ:X Z be the map
,0 3
G →
∞
a a a a 3k.
2 1 0 k
··· 7→
k=0
X
Φ is clearely an injection. Φ(X ) (1,M): Since a a a X is a word
,0 2 1 0 ,0
in the full shift on
{
0,1
}
, Φ(
··
G
·
a 2 a ⊂ 1 a 0 C ) = ∞k=0 a k 3k ·· o · mits the ∈ dig G it 2, so that
Φ(X ) Σ . Butthealgorithmwasconstructedspecificallysothat,givenapath
,0 3
G ⊂ P
π = a a a a a in originating at 0, there is an edge labeled a 0,1
l l 1 2 1 0 l+1
− ··· G ∈ { }
from the terminal vertex t(π) if and only if each digit of the 3-adic expansion of
M l+1 c 3k which cannot be altered by any potential (l+2)nd digit is either
· k=0 k
0 or 1. This shows both that Φ(X ) 1 Σ and (1,M) Φ(X ), so that
(cid:0)P (cid:1) G ,0 ⊂ M 3 C ⊂ G ,0
Φ Φ−1( (1,M)) :X ,0 (1,M) is a bijection. Assigning the appropriate metric to
X | mCakes Φ an G iso → mo C rphism in a now obvious way, proving the claim. (cid:3)
,0
G
We obtain an algorithm to construct = (G,v ) based on the construction
0
G
above.
Algorithm A (Algorithmic Construction of Path Set Presentation X(1,M)).
(1) (Initial Step) Start with initial marked vertex v , and initial vertex set
0
I := v . Add anexitedge withedge label0giving aself-looptov , and
0 0 0
{ }
addanotherexitedgewithedgelabel1goingtonewvertexv withvertex
m
label m := M/3 , Add these two edges and their labels to form (labeled)
⌊ ⌋
edge table E . Form the new vertex set I := v , and go to Recursive
1 1 m
{ }
Step with j =1.
(2) (Recursive step) Given value j, a nonempty new vertex set I of level j
j
vertices, a current vertex set V and current edge set E . At step j +1
j j
determine all allowable exit edge labels from vertices v in I , using the
N j
criterion (3.2), and compute vertices reachable by these exit edges, with
reachablevertexlabelscomputedbyupdateequation(3.3). Addthesenew
edgesandtheirlabelstocurrentedgesettomakeupdatedcurrentedgeset
E . Collectall verticesreachedthatare not in currentvertex set V into
j+1 j
a new vertex set I . Update current vertex set V = V I . Go to
j+1 j+1 j j+1
∪
test step.

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 15
(3) (Teststep). Ifthe currentvertexsetI is empty,halt, withthe complete
j+1
presentation = (G,v ) given by sets V ,E . If I is nonempty,
0 j+1 j+1 j+1
G
reset j j+1 and go to Recursive Step.
7→
The correctness of the algorithm follows from the discussion above.
3.2. Constructing a path set presentation X(1,M ,...,M ). Given integers
1 n
1 M < ... < M , we now have a way to construct graph presentations of the
1 n
≤
path sets X(1,M ) for each i. Since
i
n
X(1,M ,...,M )= X(1,M ),
1 n i
i=1
\
we need to know how to combine these graphs.
Recall the following definition from Lind and Marcus [13]:
Definition 3.2. Let and be labeled graphs with the same alphabet , and
1 2
G G A
let their underlying graphs be G =( , ) and G =( , ). The label product
1 1 1 2 2 2
V E V E
⋆ of and has underlying graph G with vertex set = , edge set
1 2 1 2 1 2
G G G G V V ×V
= (e ,e ) :e and e have the same labels .
1 2 1 2 1 2
E { ∈E ×E }
In [1, Proposition 4.3], we show that if ( ,v ) is a graph presentation of the
i i
G
path set , then ( ⋆ ,(v ,v )) is a graph presentation for . It follows
i 1 2 1 2 1 2
P G G P ∩P
that we can form a presentation of (1,M , ,M ) as the label product
1 n
C ···
( ,v)=( ⋆ ⋆ ⋆ ,(v ,v ,...,v )),
1 2 n 1 2 n
G G G ··· G
where ( ,v ) is the presentation of (1,M ) just constructed.
i i i
G C
Theorem 3.3. For 1<M <M < <M , with all M 1 (mod3), the set
1 2 n i
··· ≡
n n
1
(1,M ,M , ,M ))= (1,M )=Σ ( Σ ),
1 2 n i 3 3
C ··· C ∩ M
i
i=1 i=1
\ \
has 3-adic expansions of its elements given by a path set X(1,M ,M , ,M ).
1 2 n
···
This path set has an algorithmically computable presentation ( ,v0), in which
G
the vertices vN are labeled with a subset of integer vectors N = (N
1
,N
2
,...,N
n
)
with 0 N 1M , always including the zero vector 0. The presentation has
at most ≤ n i ( ≤ 1+ 2 1 i M ) vertices in the underlying graph. This presentation is
i=1 ⌊2 i ⌋
right-resolving, connected and essential.
Q
Proof. The presentationis obtainedby recursivelyapplying the label product con-
structiontothepresentations (1,M ),seeAlgorithmBbelow. Eachsteppreserves
i
C
thepropertiesofthepresentationgraphbeingright-resolving,connectedandessen-
tial. The numberofstates ofthe labelproductconstructionis atmostthe product
of the number of states in the two presentations being constructed. By Theorem
3.1,thepresentationof (1,M )hasatmost(1+ 1M )vertices. Theboundgiven
follows by induction on C the su i ccessive label produ ⌊ c 2 t co ⌋ nstructions. (cid:3)
AlgorithmB(AlgorithmicConstructionofPathSetPresentationX(1,M ,...,M ).
1 n
(1) (InitialStep)Constructpresentations =(G , )forX(1,M )to (1,M )
i i i i i
G L C
for 1 i n, using Algorithm A. Apply the label product construction to
≤ ≤
form := ⋆ .
2 1 2
H G G

| 16  |       |      | WILLIAMABRAMANDJEFFREYC.LAGARIAS |       |           |         |              |         |     |
| --- | ----- | ---- | -------------------------------- | ----- | --------- | ------- | ------------ | ------- | --- |
| (2) | For 2 | i    | n 1,                             | apply | the label | product | construction | to form |     |
|     |       | ≤ ≤  | −                                |       |           |         |              |         |     |
|     |       |      |                                  |       | =         | ⋆       | .            |         |     |
|     |       |      |                                  |       | i+1 i     | i+1     |              |         |     |
|     |       |      |                                  | H     | H         | G       |              |         |     |
|     | Halt  | when | is computed.                     |       |           |         |              |         |     |
n
H
3.3. Path Set Characterization of (1,M ,...,M ). FromTheorem3.3we eas-
|            |      |           |              |     | C          | 1   | n     |     |     |
| ---------- | ---- | --------- | ------------ | --- | ---------- | --- | ----- | --- | --- |
| ily derive | the  | following | result.      |     |            |     |       |     |     |
| Theorem    | 3.4. | For       | any integers |     | 1 M <...<M |     | , let |     |     |
|            |      |           |              |     | 1          |     | n     |     |     |
≤
|     |     |      |        |     |      | 1   |       | 1   |     |
| --- | --- | ---- | ------ | --- | ---- | --- | ----- | --- | --- |
|     |     | (1,M | ,...,M |     | ):=Σ | Σ   | ...   | Σ . |     |
|     |     | C    | 1      | n   | 3 ∩  | M   | 3 ∩ ∩ | M 3 |     |
|     |     |      |        |     |      | 1   |       | n   |     |
This is the set of all 3-adic integers λ Σ 3 such that M j λ omits the digit 2 in its
∈
| 3-adic expansion. |     | Then: |     |     |     |     |     |     |     |
| ----------------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
(1)Thecompletesetofthe3-adicexpansionsofnumbersintheset (1,M ,...,M ),
1 n
C
| is a path | set | in the alphabet |     | =   | 0,1,2 . |     |     |     |     |
| --------- | --- | --------------- | --- | --- | ------- | --- | --- | --- | --- |
|           |     |                 |     | A   | { }     |     |     |     |     |
(2) The Hausdorff dimension of (1,M ,...,M ) is log β, where logβ is the
|     |     |     |     |     |     | 1   | n   | 3   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
topological entropy of this path set. C Here β necessarily satisfies 1 β 2, and β
≤ ≤
is a Perron number, i.e. it is a real algebraic integer β 1 such that all its other
≥
| algebraic | conjugates |     | satisfy | σ(β) | <β. |     |     |     |     |
| --------- | ---------- | --- | ------- | ---- | --- | --- | --- | --- | --- |
| |
Proof. Theorem 3.3 gives an explicit construction of a presentation ( ,v) showing
G
| that (1,M | 1   | ...,M n | ) is a | p-adic | path set. |     |     |     |     |
| --------- | --- | ------- | ------ | ------ | --------- | --- | --- | --- | --- |
C
By Proposition2.2 the Hausdorffdimension of (1,M ...,M ) is log β, where
|     |     |     |     |     |     |     | C 1 | n 3 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
β is the spectral radius of the adjacency matrix A of the underlying graph G.
Since A is a 0-1 matrix, by Perron-Frobeniustheory the spectral radius equals the
maximaleigenvalueinabsolutevalue,whichisnecessarilyapositiverealnumberβ.
Z,
It is a solution to a monic polynomial over so that β is necessarily an algebraic
integer. By construction, the sum of the entries of any row in A is either 1 or 2, so
| that we | also | have 1 | β   | 2.  |     |     |     |     | (cid:3) |
| ------- | ---- | ------ | --- | --- | --- | --- | --- | --- | ------- |
|         |      |        | ≤ ≤ |     |     |     |     |     |         |
Remark 3.5. The adjacency matrix A in the sets above need not be irreducible.
Example3.3belowpresentsagraph (1,19)havingareduciblematrixA. Herethe
C
| underlying | graph |     | has two | strongly | connected | components. |     |     |     |
| ---------- | ----- | --- | ------- | -------- | --------- | ----------- | --- | --- | --- |
G
| Combining |     | the results | above | establishes |     | Theorem | 1.6. |     |     |
| --------- | --- | ----------- | ----- | ----------- | --- | ------- | ---- | --- | --- |
Proof of Theorem 1.6. (1) This follows from Theorem 3.1 and Theorem 3.3, with
thealgorithmforconstructingathepresentationofthepathsetX(1,M ,M , ,M )
|     |     |     |     |     |     |     |     | 1 2 | n   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
···
| given by | combining |     | Algorithm | A   | and Algorithm |     | B.  |     |     |
| -------- | --------- | --- | --------- | --- | ------------- | --- | --- | --- | --- |
(cid:3)
| (2) This       | follows | from | Theorem |         | 3.4.     |     |          |                |     |
| -------------- | ------- | ---- | ------- | ------- | -------- | --- | -------- | -------------- | --- |
| 3.4. Examples. |         | We   | present | several | examples | of  | path set | presentations. |     |
Example 3.1. The 3-adic Cantor set Σ = (1) = (1,1) has a path set presen-
3
|     |     |     |     |     |     | C   | C   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tation ( ,v 0 ) pictured in Figure 3.1. It is the full shift on two symbols, and the
G
initialvertexisthevertexlabeled0. TheunderlyinggraphGof isadoublecover
G
of a one vertex graph with two symbols. The advantage of the graph G pictured
is that a path for it is completely determined by the set of vertex symbols that it
passes through.

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 17
1
|     | 0   |     | 0   | 1 1 |     |     |
| --- | --- | --- | --- | --- | --- | --- |
0
FIGURE 3.1. Pathset presentationof Cantor shift Σ = (1). The markedvertex
3 C
is 0.
Example3.2. Apathsetpresentationof (1,7),with7=(21) 3 isshowninFigure
C
| 3.2. The | vertex | labeled 0 | is the marked | initial state. |     |     |
| -------- | ------ | --------- | ------------- | -------------- | --- | --- |
0
0
|     |     |     | 1   | 0   |     |     |
| --- | --- | --- | --- | --- | --- | --- |
|     |     | 2   |     | 1   |     |     |
|     |     |     | 1   | 0   |     |     |
10
1
| FIGURE |     | 3.2. Path | set presentation | of (1,7). The | marked vertex | is 0. |
| ------ | --- | --------- | ---------------- | ------------- | ------------- | ----- |
C
| The | graph in | Figure 3.2 | has adjacency | matrix    |     |     |
| --- | -------- | ---------- | ------------- | --------- | --- | --- |
|     |          |            |               | 1 1 0 0   |     |     |
|     |          |            |               | 0 0 1 0   |     |     |
|     |          |            | A=           | ,        |     |     |
|     |          |            |               | 0 0 1 1   |     |     |
|     |          |            |              | 1 0 0 0  |     |     |
|     |          |            |              |          |     |     |
|     |          |            |              |          |     |     |
1+√5,
| which has | Perron-Frobenius |     | eigenvalue | β = so |     |     |
| --------- | ---------------- | --- | ---------- | ------ | --- | --- |
2
1+√5
|     |     | dim | ( (1,7))=log |        | 0.438018. |     |
| --- | --- | --- | ------------ | ------ | --------- | --- |
|     |     | H   | C            | 3 2 !≈ |           |     |

Example 3.3. A path set presentation of (1,19), with 19 = (201) 3 , is shown in
C
| Figure | 3.3. The | node labeled | 0 is the | marked initial state. |     |     |
| ------ | -------- | ------------ | -------- | --------------------- | --- | --- |

| 18  | WILLIAMABRAMANDJEFFREYC.LAGARIAS |     |     |     |     |
| --- | -------------------------------- | --- | --- | --- | --- |
0
0
0
1
|     | 20  |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- |
0
2
|     |     | 1 0 | 1 0 |     |     |
| --- | --- | --- | --- | --- | --- |
21
1
|     | 22  |     | 10  |     |     |
| --- | --- | --- | --- | --- | --- |
|     |     | 1   | 0   |     |     |
100
1
| FIGURE | 3.3. Path | set presentation | of (1,19). | The | marked vertex is 0. |
| ------ | --------- | ---------------- | ---------- | --- | ------------------- |
C
| The graph | in Figure         | 3.3 has adjacency | matrix  |       |     |
| --------- | ----------------- | ----------------- | ------- | ----- | --- |
|           |                   | 1 1               | 0 0 0 0 | 0 0   |     |
|           |                   | 0 0               | 1 1 0 0 | 0 0   |     |
|           |                   |                  |         |      |     |
|           |                   | 0 0               | 0 0 1 0 | 0 0   |     |
|           |                   |  0 0             | 0 0 0 1 | 0 0  |     |
|           | A=               |                   |         | ,    |     |
|           |                   |  0 0             | 0 0 1 0 | 1 0  |     |
|           |                   |                  |         |      |     |
|           |                   |  0 0             | 0 1 0 0 | 0 0  |     |
|           |                   |                  |         |      |     |
|           |                   |  0 0             | 0 0 0 1 | 0 1  |     |
|           |                   |                  |         |      |     |
|           |                   |  1 0             | 0 0 0 0 | 0 0  |     |
|           |                   |                  |         |      |     |
|           |                   |                  |         |      |     |
| which has | Perron eigenvalue | β 1.465571,so     |         |       |     |
≈
|     |     | dim H ( (1,19))=log | β   | 0.347934. |     |
| --- | --- | ------------------- | --- | --------- | --- |
|     |     | C                   | 3 ≈ |           |     |
Example 3.4. We consider implementation of the algorithm for (1,7,19). We
C
start from the presentations of (1,7) and (1,19) in Example 3.1. Taking the
|     |     | C   | C   |     |     |
| --- | --- | --- | --- | --- | --- |
label product gives us a presentation of (1,7,19), which is shown in Figure 3.4.
C
| This graph | G for (1,7,19) | has adjacency | matrix | A given | by: |
| ---------- | -------------- | ------------- | ------ | ------- | --- |
C

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 19
0
0-0
1
0
|     |     | 2-20  |     |      | 0-1 |     |     |     |
| --- | --- | ----- | --- | ---- | --- | --- | --- | --- |
|     |     | 1     |     | 0    |     |     |     |     |
|     |     | 10-22 |     | 1-10 |     |     |     |     |
|     |     |       | 1   | 0    |     |     |     |     |
10-100
1
| FIGURE | 3.4. | Path | set presentation | of  | (1,7,19). | The marked | vertex | is 0. |
| ------ | ---- | ---- | ---------------- | --- | --------- | ---------- | ------ | ----- |
C
|     |     |     |     | 1 1 | 0 0 0 | 0   |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- |
|     |     |     |     | 0 0 | 1 0 0 | 0   |     |     |
|     |     |     |    |     |       |    |     |     |
|     |     |     |     | 0 0 | 0 1 0 | 0   |     |     |
|     |     |     | A=  |     |       | .   |     |     |
|     |     |     |     | 0 0 | 0 1 1 | 0   |     |     |
|     |     |     |    |     |       |    |     |     |
|     |     |     |    |     |       |    |     |     |
|     |     |     |    | 0 0 | 0 0 0 | 1  |     |     |
|     |     |     |    |     |       |    |     |     |
|     |     |     |    | 1 0 | 0 0 0 | 0  |     |     |
|     |     |     |    |     |       |    |     |     |
The Perron eigenvalue β 1.46557 of this matrix is the largest real root of
≈
| λ6 2λ5+λ4 | 1=0: | The | Hausdorff         | dimension | of  | (1,7,19)is | then |       |
| --------- | ---- | --- | ----------------- | --------- | --- | ---------- | ---- | ----- |
| −         | −    |     |                   |           |     | C          |      |       |
|           |      | dim | H ( (1,7,19))=log |           | 3 β | 0.347934.  |      | (3.4) |
|           |      |     | C                 |           | ≈   |            |      |       |
Example 3.5. The set (1,43), with N = 43 = (1121) has M 1(mod3), but
3
|     |     |     | C   |     |     |     | ≡   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
nevertheless has Hausdorff dimension 0. A presentation of the path set associated
| to (1,43) | is given | in Figure | 3.5. |     |     |     |     |     |
| --------- | -------- | --------- | ---- | --- | --- | --- | --- | --- |
C
ThegraphinFigure3.5hasfourstronglyconnectedcomponents,withvertexsets
0 , 112 , 2,120,201,20 , and 12,121 respectively, each of whose underlying
| { } {     | } {            |     | }         | {   | }   |     |     |     |
| --------- | -------------- | --- | --------- | --- | --- | --- | --- | --- |
| path sets | have Hausdorff |     | dimension | 0.  |     |     |     |     |

| 20  |     | WILLIAMABRAMANDJEFFREYC.LAGARIAS |     |     |     |     |     |     |     |     |
| --- | --- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
1
|     |     | 112 |     | 0   |     | 0   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
1
|     |     | 201 |     |     |     |     | 120 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
|     |     | 0   |     | 2   |     |     | 0   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0
0
|     |     | 20  |     | 121 |     |     | 12  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
1
| FIGURE |     | 3.5. Path | set presentation |     | of  | (1,43). | The marked | vertex | is  | 0.  |
| ------ | --- | --------- | ---------------- | --- | --- | ------- | ---------- | ------ | --- | --- |
C
|     |     |     |     | 4. Infinite |     | Families |     |     |     |     |
| --- | --- | --- | --- | ----------- | --- | -------- | --- | --- | --- | --- |
4.1. BasicProperties. Wehavethefollowingsimpleresult,showingtheinfluence
of the digits in the 3-adic expansion of M on the size of the set (1,M) and
C
| (1,M | ,M , | ,M  | ).  |     |     |     |     |     |     |     |
| ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|      | 1 2  | k   |     |     |     |     |     |     |     |     |
| C    | ···  |     |     |     |     |     |     |     |     |     |
Theorem 4.1. (1) If the smallest nonzero 3-adic digit in the 3-adic expansion of
| the positive | integer | M   | is 2, then | (1,M)= |             | 0   | , and |     |     |       |
| ------------ | ------- | --- | ---------- | ------ | ----------- | --- | ----- | --- | --- | ----- |
|              |         |     |            | C      |             | { } |       |     |     |       |
|              |         |     |            | dim    | ( (1,M))=0. |     |       |     |     | (4.1) |
H
C
(2) If positive integers M 1 ,M 2 ,...,M n Σ 3 all have the property that their 3-
∈
adic expansions (M ) (equivalently their ternary expansions) contain only digits 0
|     |     | i   | 3   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and 1, then
|     |     |     | dim | ( (1,M | ,M  | ,...,M | ))>0. |     |     | (4.2) |
| --- | --- | --- | --- | ------ | --- | ------ | ----- | --- | --- | ----- |
|     |     |     |     | H C    | 1   | 2      | n     |     |     |       |
Remark.
|     | For | neither | (1) or | (2) does | the | converse | hold. The | example | M   | = 43 = |
| --- | --- | ------- | ------ | -------- | --- | -------- | --------- | ------- | --- | ------ |
(1121) has dim ( (1,M))=0, but its 3-adic expansion has smallest digit 1. The
|     | 3   | H C |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
example M =64=(2101) has dim ( (1,M))>0, but its 3-adic expansionhas a
|     |     |     | 3   |     | H   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
C
digit 2.
Proof. of Theorem 4.1. (1) Suppose the smallest nonzero 3-adic digit in the 3-adic
expansion of the positive integer M is 2. Then the graph presentation of the path
set X(1,M) associated to (1,M) constructed using Algorithm A consists of only
C
the node labeled 0 and the self-loop labeled 0 at this node (i.e. (1,M) = 0 ),
|     |     |     |     |     |     |     |     | C   |     | { } |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
whence dim ( (1,M))=0. This holds because the smallest nonzero digit of MN
H C
| for any | N Σ | is 2, | so that | MN / | Σ . |     |     |     |     |     |
| ------- | --- | ----- | ------- | ---- | --- | --- | --- | --- | --- | --- |
|         |     | 3     |         |      | 3   |     |     |     |     |     |
|         | ∈   |       |         | ∈    |     |     |     |     |     |     |
(2) Suppose M 1 ,...,M n Σ 3 are positive integers so that all of their 3-adic
∈
expansionshaveonlythedigits0and1. ForeachM ,letm be thelargestnonzero
|     |     |     |     |     |     |     | i i |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
3mi+
ternary position of M i (i.e. M i = lower order terms). Then in the graph
presentation constructed for X(1,M ) by Algorithm A, the walk starting at the
i
origin, then moving along an edge labeled 1 (which exists since (M ) omits the
i 3
digit2),then movingalongm i consecutiveedges labeled0,is adirectedcycle at0.
Since the edge labeled 0 is a loop at 0, if we let m=max m , then the graph
|     |     |     |     |     |     |     | 1 i | n i |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≤≤

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 21
presentationthe pathsetX(1,M ,...,M )of (1,M ,...,M ) hasadirectedcycle
1 j 1 n
C
at 0 of length m+1 given by first traversing the edge labeled 1, then traversing
m consecutive edges labeled 0. This cycle and plus the loop of length one at 0 are
distinct directed cycles at 0. It follows that the associated path set has positive
topological entropy, and hence (1,M ,...,M ) has positive Hausdorff dimension
1 n
by [2, Theorem 3.1 (iii)]. C (cid:3)
4.2. The family L = (1k) = 1(3k 1). The path set presentations ( ,v ) of
k 3 2 − G 0
the sets (1,L ) are particularly simple to analyze.
k
C
Theorem 4.2. (1) For k 1, and L = 1(3k 1), there holds
≥ k 2 −
dim ( (1,L ))=log β , (4.3)
H C k 3 k
where β is the unique real root greater than 1 of
k
λk λk − 1 1=0. (4.4)
− −
(2) For k 6, the values β satisfy the bounds
k
≥
logk 2loglogk logk
1+ β 1+ . (4.5)
k
k − k ≤ ≤ k
Then for all k 3,
≥
log k loglogk
dim ( (1,L ))= 3 +O . (4.6)
H k
C k logk
(cid:16) (cid:17)
Path set Perron eigenvalue Hausdorff dim
(1,L ) 2.000000 0.630929
1
C
(1,L ) 1.618033 0.438018
2
C
(1,L ) 1.465571 0.347934
3
C
(1,L ) 1.380278 0.293358
4
C
(1,L ) 1.324718 0.255960
5
C
(1,L ) 1.285199 0.228392
6
C
(1,L ) 1.255423 0.207052
7
C
(1,L ) 1.232055 0.189948
8
C
(1,L ) 1.213150 0.175877
9
C
TABLE 4.1. Hausdorff dimensions of (1,L ) (to six decimal places)
k
C
We first analyze the structure of the directed graph ( ,v ) in this presentation.
0
G
Proposition 4.3. For L =(1k) = 1(3k 1) the path set (1,L ) has a presen-
k 3 2 − C k
tation ( ,v ) given by Algorithm A which has exactly k vertices. The vertices v
0 m
G
have labels m=0 and m=(1j) , for 1 j k 1. The underlying directed graph
3
≤ ≤ −
G is strongly connected and primitive.
Proof. The presentation ( ,v ) of (1,L ) has an underlying directed graph G
0 k
G C
having k vertices V with N = 0 and N = (1j) for 1 j k 1. The vertex v
n 3 0
≤ ≤ −
has two exit edges labeled 0 and 1, and all other vertices have a unique exit edge
labeled 0. The edges form a self-loop at 0 labeled 0, and a directed k-cycle, whose
vertex labels are
0 (1k − 1) 3 (1k − 2) 3 (12) 3 (1) 3 0,
→ → →··· → →

22 WILLIAMABRAMANDJEFFREYC.LAGARIAS
This cycle certifies strong connectivity of the graphG, and in it all edge labels are
0 except the edge 0 (1k 1) labeled 1. Primitivity follows because it has a cycle
− 3
of length 1 at vertex → (0) . (cid:3)
3
Proof of Theorem 4.2. (1) By appropriate ordering of the vertices, the adjacency
matrix A of is the k k matrix
G ×
1 1 0 ... 0
 0 0 1
... . .
. 
A=

. .
.
. .
.
... ...
0 
.
 
 0 0 ... 0 1 
 
 1 0 ... 0 0 
 
 
The characteristic polynomial of this matrix is
λ 1 1 0 ... 0
− −
 0 λ 1
... . .
. 
−
p k (λ):=det(λI − A)=det  . . . . . . .. . .. . 0  .
 
 0 0 ... λ 1 
 − 
 1 0 ... 0 λ 
 − 
 
Expansion of this determinant by minors on the first column yields
p k (λ)=(λ 1)λk − 1+( 1)k − 1( 1)( 1)k − 1 =λk λk − 1 1. (4.7)
− − − − − −
The Perron eigenvalue of the nonnegative matrix A will be a positive real root
α 1ofp(λ). By(2.1)thetopologicalentropyofthepathsetX(1,L )associated
k k
≥
toC(1,L )islogβ ,whilebyProposition2.2theHausdorffdimensionofthe3-adic
k k
path set fractal C(1,L ) itself is log β
k 3 k
(2) We estimate the size of β . There is at most one real root β 1 since for
k k
≥
λ>1 1/k one has
−
p ′ (λ) = kλk 1 (k 1)λk 2 =λk 2(kλ (k 1))>0.
k − − − − − − −
For the lower bound, we consider p (λ) for λ>1 and define variables y > 0 by
k
λ=1+ y with y >0, and x:=λk >1, noting that w =λk =(1+ y)k <ey Now
k k
x y xy
λk 1+1= +1 x 1 +1 x+ 1 ,
− 1+ y ≥ − k ≥ − k
k
(cid:16) (cid:17) (cid:16) (cid:17)
which exceeds x whenever xy k. Thus we have p (1+ y) < 0 whenever xy <
≤ k k
yey k. The choice y =logk 2loglogk gives, for k 3,
≤ − ≥
k
yey logk(elogk − 2loglogk) k.
≤ ≤ logk ≤
Thus we have, for k 3, p (1+ logk 2loglogk)<0, so
≥ k k − k
log(k) loglogk
β 1+ 2 ,
k
≥ k − k
which is the lower bound in (4.5). For the upper bound, it suffices to show p (1+
k
logk) > 0 for k 6. We wish to show (1+ logk)k 1(logk) > 1 for k 6. This
k ≥ k − k ≥
becomes (1+ logk)k 1 > k , and on taking logarithms requires
k − logk
logk
(logk 1)log(1+ )>logk loglogk.
− k −

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 23
Using the approximation log(1+x) x 1x2 valid for 0 < x < 1, we verify this
≥ − 2
inequality holds for k 6, and the upper bound in (4.5) follows. The asymptotic
≥
estimate(4.6)fortheHausdorffdimensionof (1,L )immediatelyfollowsbytaking
k
C
logarithms to base 3 of the estimates above.
(cid:3)
The results above imply Theorem 1.7 in the introduction.
Proof of Theorem 1.7. Assertion (1) follows from Proposition 4.3. Assertions (2)
and (3) follow from Theorem 4.2. (cid:3)
4.3. The family N =(10k 11) =3k+1. We prove the following result.
k − 3
Theorem 4.4. For every integer k 0, and N =3k+1=(10k 11) ,
k − 3
≥
1+√5
dim ( (1,N ))=dim (1,(10k 11) )=log 0.438018. (4.8)
H C k H C − 3 3 2 ≈
(cid:18) (cid:19)
To provethis resultwe firstcharacterizethe presentation =(G,v ) associated
0
G
to N by the construction of Theorem 3.1.
k
Proposition 4.5. For N = 3k+1 the path set (1,N ) has a presentation =
k k
C G
(G,v ) given by Algorithm A with the following properties.
0
(1)Thevertices v havelabels mthatcomprisethoseintegers0 m 1(3k 1)
m ≤ ≤ 2 −
whose 3-adic expansion (m) omits the digit 2.
3
(2) The directed graph G has exactly 2k vertices.
(3) The directed graph G is strongly connected and primitive.
Proof. (1) Any vertex v reachable from v has a 3-adic expansion (equivalently
m 0
ternary expansion) (m) that omits the digit 2, and has at most k 3-adic digits.
3
This is provedby induction onthe number ofsteps n taken. The base casehas the
node(0) . Fortheinductionstep,everyvertexinthegraphhasanexitedgelabeled
3
0, and vertices with labels m 0 (mod3) also have an exit edge labeled 1. The
≡
exit edges labeled 0 map m = (b b b b ) to m = (0b b b b ) .
k 1 k 2 1 0 3 ′ k 1 k 2 2 1 3
− − ··· − − ···
The exit edges labeled 1 map m to m = (1b b b b ) . For both types of
′ k 1 k 2 2 1 3
− − ···
exitedges the new vertexreachedatthe next stepomits the digit 2 fromits 3-adic
expansion, completing the induction step.
(2) There are exactly 2k possible such vertex labels m in which (m) omits the
3
digit 2. Call such vertex labels admissible. The largest such m= 1(3k 1).
2 −
(3) To show the graph G is strongly connected it suffices to establish that:
k
(R1) Every possible such vertex l v with admissible label m is reachable by a
m
directed path in G from the initial vertex 0=(00 0) .
3
···
(R2) All admissible vertices v have a directed path in G from v to v .
m m 0
Note that (R1), (R2) together imply that G is strongly connected. To show (R1),
write m = (b b ) , with all b = 0 or 1, and let i be the smallest index with
k 1 0 3 j
− ···
b = 1. Starting from v , we may add a directed series of exit edges labeled in
i 0
order b ,b ,b , ,b to arrive at v . Such edges exist in G, because all
i i+1 i+2 k 1 m
··· −
intermediate vertices v m′ reached along this path have m ′ 0 (mod3) so that an
≡
exit edges labeled both 0 and 1 are available at that step. Indeed, the j-th step in
the path has (m ) having k j initial 3-adic digits of 0, and k 1 i k 1.
j 3
− − − ≤ −
To show (R2) we observe that for any vertex v following a path of exit edges
m
all labeled 0 will eventually arrive at the vertex v . This is permissible since (m)
0 3
has all digits 0 or 1.

| 24  |     | WILLIAMABRAMANDJEFFREYC.LAGARIAS |     |     |     |     |     |     |     |     |
| --- | --- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Now G k is stronglyconnected,and itis primitive since it hasa loopatvertex 0.
| This completes |     | the proof. |     |     |     |     |     |     |     | (cid:3) |
| -------------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | ------- |
To obtain an adjacency matrix for this graph, we must choose a suitable or-
dering of the vertex labels. Order the vertices of recursively as follows: the
| (0k 1) |     |     |     | (10k | 1)  |     | G   |     |     |     |
| ------ | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
− 3 -vertex is first I 1 , and the − 3 -vertex is second I 2 . Now, suppose that
at step j we have ordered the vertices I ,...,I , in that order, with m = 2j.
|     |     |     |     |     |     | 1   | m   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Then for 1 j < k, we assert that there will be precisely 2m vertices, all dis-
≤
tinct from I ,...,I m , to which some I i has an out edge. We can label these
1
J ,J ,...,J ,J so that J has an in-edge labeled 0 from I , and J has
| 11 12 |     | m1 m2 |     | i1  |     |     |     |     | i   | i2  |
| ----- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
an in-edge labeled 1 from I i . Assuming this assertion, at the j-th step we expand
| our ordering |     | to I ...,I | ,J  | ,J ,...,J |     | ,J . |     |     |     |     |
| ------------ | --- | ---------- | --- | --------- | --- | ---- | --- | --- | --- | --- |
|              |     | 1          | m   | 11 12     | m1  | m2   |     |     |     |     |
Proposition 4.6. The ordering of the vertices above is valid, and the adjacency
matrix A of the underlying graph G of is the following 2k 2k matrix A=(a ):
|     |     |     |     |      | G    |       |      | ×    |     | ij  |
| --- | --- | --- | --- | ---- | ---- | ----- | ---- | ---- | --- | --- |
|     |     |     | 1   | if 1 | i 2k | 1 and | j 2i | 1,2i | ;   |     |
−
|     |     |     |     | ≤          | ≤    |            | ∈{  | − }      |     |     |
| --- | --- | --- | --- | ---------- | ---- | ---------- | --- | -------- | --- | --- |
|     |     | a = | 1   | if 2k      | 1 <1 | and j =2(i |     | 2k 1) 1; |     |     |
|     |     | ij  |    | −          |      |            | −   | − −      |     |     |
|     |     |     | 0   | otherwise. |      |            |     |          |     |     |

A.
| This description |     | is consistent |     | and | exhaustive, | characterizing |     |     |     |     |
| ---------------- | --- | ------------- | --- | --- | ----------- | -------------- | --- | --- | --- | --- |

| To    | illustrate | this, | we have | for k | =2  |       |     |     |     |     |
| ----- | ---------- | ----- | ------- | ----- | --- | ----- | --- | --- | --- | --- |
|       |            |       |         |       | 1   | 1 0 0 |     |     |     |     |
|       |            |       |         |       | 0   | 0 1 1 |     |     |     |     |
|       |            |       |         | A=   |     |       | ,  |     |     |     |
|       |            |       |         |       | 1   | 0 0 0 |     |     |     |     |
|       |            |       |         |      | 0   | 0 1 0 |    |     |     |     |
|       |            |       |         |      |     |       |    |     |     |     |
|       |            |       |         |      |     |       |    |     |     |     |
| while | for k      | =3 we | have    |       |     |       |     |     |     |     |
|       |            |       |         | 1 1   | 0   | 0 0 0 | 0   | 0   |     |     |
|       |            |       |         | 0 0   | 1   | 1 0 0 | 0   | 0   |     |     |
|       |            |       |         |      |     |       |     |    |     |     |
|       |            |       |         | 0 0   | 0   | 0 1 1 | 0   | 0   |     |     |
|       |            |       |         |  0 0 | 0   | 0 0 0 | 1   | 1  |     |     |
|       |            |       | A=     |       |     |       |     | .  |     |     |
|       |            |       |         |  1 0 | 0   | 0 0 0 | 0   | 0  |     |     |
|       |            |       |         |      |     |       |     |    |     |     |
|       |            |       |         |  0 0 | 1   | 0 0 0 | 0   | 0  |     |     |
|       |            |       |         |      |     |       |     |    |     |     |
|       |            |       |         |  0 0 | 0   | 0 1 0 | 0   | 0  |     |     |
|       |            |       |         |      |     |       |     |    |     |     |
|       |            |       |         |  0 0 | 0   | 0 0 0 | 1   | 0  |     |     |
|       |            |       |         |      |     |       |     |    |     |     |
|       |            |       |         |      |     |       |     |    |     |     |
Proof. First, we address the ordering of the vertices of . According to the pre-
|     |     |     |     |     |     | (10k |     | G   |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
scription of the proposition, I = (0) , I = − 1) . In the next step, there
|     |     |     |     | 1   | 3   | 2   |     | 3   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
is an out-edge labeled 1 from vertex (10k 1) to (110k 2) , and an out-edge la-
|     |     |     |      |     |     | − 3  |     | − 3 |       |     |
| --- | --- | --- | ---- | --- | --- | ---- | --- | --- | ----- | --- |
|     |     |     | (10k | 1)  |     | (10k | 2)  |     | (110k | 2)  |
beled 0 from vertex − 3 to vertex − 3 . This gives I 3 = − 3 ,
I =(10k 2) . In general,for k + +k <k allnonnegative,if we havea vertex
| 4   | −   | 3   |     | 1   | ··· | r   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(1k10k21k3 1kr0k Σki) ,ithasanout-edgelabeled1toavertex(1k1+10k21k3 1kr0k 1 Σki)
|        |           | −       | 3   |             |            |     |       |        |        | − − 3     |
| ------ | --------- | ------- | --- | ----------- | ---------- | --- | ----- | ------ | ------ | --------- |
|        | ···       |         |     |             | (1k10k21k3 |     | 1kr0k | 1 Σki) |        | ···       |
| and an | out-edged | labeled | 0   | to a vertex |            |     |       | − −    | 3 . On | the other |
···
hand,a vertexlabeled(1k10k21k3 1kr) ending in 1has a singleout-edgelabeled
3
|          |        | (1k10k21k3 |     | 1kr− ··· 1) |     |     |     |     |     |     |
| -------- | ------ | ---------- | --- | ----------- | --- | --- | --- | --- | --- | --- |
| 0 to the | vertex |            |     |             | 3 . |     |     |     |     |     |
···
Thus, if an edge-walk originating at the 0-vertex has label (e e e ) , the
|     |     |     |     |     |     |     |     |     | r r 1 · · · | 1 3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- |
terminal vertex of this edge walk is the vertex (e e e 0k r) . − N o w , for any
|     |     |     |     |     |     |     | r r | 1 1 − | 3   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
|     |     |     |     |     |     |     | −   | ···   |     |     |
vertex ending in 0, edges labeled 0 and 1 are both admissible, which means that
an edge walk labeled e e e is admissible for all values e = 0 or e = 1 for
|     |     |     | 1 2 | k   |     |     |     | j   | j   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
···

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 25
k
all 1 j k. But this, then, says that all possible vertex labels from 0,1 are
|     | ≤ ≤ |     |     |     |     |     |     |     | {   | }   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
achieved. Moreover, we showed above that a vertex with label from 0,1 k has
out-edges only to other vertices labeled from 0,1 k, so this is precisely { the } set of
|     |     |     |     |     |     | {   | }   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
vertices of . The rth step of the vertex ordering procedure adds precisely those
G
vertices which end in 0k r, of which there are 2r 1 =2 2r 2. The procedure ends
|     |     |     | −   |     |     |     | −   | −     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
|     |     |     |     |     |     |     | ·   | are2k |     |     |
atthe kth stepwith those vertices whichend in1. In all,there vertices,one
| for each | label | from | 0,1 k. |     |     |     |     |     |     |     |
| -------- | ----- | ---- | ------ | --- | --- | --- | --- | --- | --- | --- |
{ }
Now we can understand the definition of the coefficients a of the adjacency
ij
matrix A of the underlying graph G of . Vertex (0) maps into itself and vertex
|     |     |     |     |     | G   |     | 3   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(10k) , which are ordered first and second with respect to the ordering. Thus
3
ith
a 11 = a 12 = 1, a 1j = 0 for j > 2. Now suppose a vertex is ordered (I i ) at the
rth stage, and r k 1, so that not all vertices have yet been ordered. There are
|     |     | ≤   | −   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2r verticesorderedsofar(so1 i 2r),andthe(r+1)st stageoftheconstruction
|     |     |     |     | ≤   | ≤   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
orders the next 2r vertices precisely so that the out-edges from vertex I go to
i
| vertices | I   | and I | . This | gives | the prescription |     | for a for | 1   | i 2k 1. |     |
| -------- | --- | ----- | ------ | ----- | ---------------- | --- | --------- | --- | ------- | --- |
|          | 2i  | 1     | 2i     |       |                  |     | ij        |     | −       |     |
|          |     | −     |        |       |                  |     |           | ≤   | ≤       |     |
ObservethattheverticesI 2k−1+1 ,I 2k−1+2 ,...,I 2k havelabelsendingin1. Hence,
suchavertexlabeledmhasasingleout-edgetothevertexlabeled(m 1)/3. Butif
−
m is t he l ab e l o fI ,t h en (m 1 ) /3 i s th e l a b e lo f I . But(2k 1+r,2r 1 )
|        |         | 2 k             | − 1 + r  |         |           |            | 2 r                | 1   | −   |           |
| ------ | ------- | --------------- | -------- | ------- | --------- | ---------- | ------------------ | --- | --- | --------- |
|        |         |                 |          |         | −         |            | −                  |     |     | − (cid:3) |
| c an b | e re w  | r it t en ( i , | 2 ( i 2  | k 1)    | 1) . T hi | s g iv e s | t h e re s u l t . |     |     |           |
|        |         |                 | −        | − −     |           |            |                    |     |     |           |
| We     | are now | ready           | to prove | Theorem | 4.4.      |            |                    |     |     |           |
Proof of Theorem 4.4. LetA betheadjacencymatrixofthepresentationof (1,N )
|     |     |     |     | k   |     |     |     |     |     | C k |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
constructedviaouralgorithm. Wedirectlyfindastrictlypositiveeigenvectorv of
k
=(1+√5)vT.
| A havingA |     | vT  |     | Herev | isa2k |     | 1rowvector,withvT |     | itstranspose, |     |
| --------- | --- | --- | --- | ----- | ----- | --- | ----------------- | --- | ------------- | --- |
| k         |     | k k | 2   | k     | k     | ×   |                   |     | K             |     |
v(j)
and let denote its j-th entry. The Perron-Frobenius Theorem [13, Theorem
k
1+√5
4.2.3]thenimplies thatα= isthePerroneigenvalueofA . Theorem1.6will
|      |         |      |     | 2   |     |     |     | k   |     |     |
| ---- | ------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
| then | give us | that |     |     |     |     |     |     |     |     |
1+√5
|     |     |     | dim | ( (1,N | ))=log |          | .        |     |     |     |
| --- | --- | --- | --- | ------ | ------ | -------- | -------- | --- | --- | --- |
|     |     |     |     | H      | k      | 3        |          |     |     |     |
|     |     |     |     | C      |        |          | 2        |     |     |     |
|     |     |     |     |        |        | (cid:18) | (cid:19) |     |     |     |
Let φ= 1+√5 be the golden ratio. We define the vector v recursively as follows:
|     |     | 2               |     |     |     |     | k   |     |     |     |
| --- | --- | --------------- | --- | --- | --- | --- | --- | --- | --- | --- |
| (1) | v   | =(φ,1)=(φ1,φ0); |     |     |     |     |     |     |     |     |
1
=(φk1,φk2,...,φk
| (2) | If v | j 1 |     |     | 2j−1), then |     |     |     |     |     |
| --- | ---- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- |
−
|     |     | v =(φk1+1,φk2+1,...,φk |     |     | 2j−1+1,φk1,φk2,...,φk |     |     | 2j−1). |     |     |
| --- | --- | ---------------------- | --- | --- | --------------------- | --- | --- | ------ | --- | --- |
j
| Note | that v | is obtained | from | v   | by adjoining |     | φv to | the front | of v . |     |
| ---- | ------ | ----------- | ---- | --- | ------------ | --- | ----- | --------- | ------ | --- |
|      |        | j           |      | j   | 1            |     | j 1   |           | j      |     |
We need now to check that Av −T =φvT. We will a − rgue by induction on k. The
|      |         |           |         |      | k     | k     |     |     |     |     |
| ---- | ------- | --------- | ------- | ---- | ----- | ----- | --- | --- | --- | --- |
| base | case is | easy. Now | observe | that | if we | write |     |     |     |     |
T
|     |     |     |     |     | Ak = | k   |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
B k
|       |     |        |      |            | (cid:18) | (cid:19) |     |     |     |     |
| ----- | --- | ------ | ---- | ---------- | -------- | -------- | --- | --- | --- | --- |
| for T | and | B each | 2k 1 | 2k blocks, | then     | we have  |     |     |     |     |
|       | k   | k      | −    |            |          |          |     |     |     |     |
×
|     |     |     |     |     |     | B k 0 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
|     |     |     |     | B   | =   |       |     |     |     |     |
|     |     |     |     | k+1 |     | 0 B   |     |     |     |     |
k
|     |     |     |     |     | (cid:18) |     | (cid:19) |     |     |     |
| --- | --- | --- | --- | --- | -------- | --- | -------- | --- | --- | --- |
and
T k 0
|     |     |     |     | T   | =   |     | .   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | k+1 |     | 0 T |     |     |     |     |
k
|     |     |     |     |     | (cid:18) |     | (cid:19) |     |     |     |
| --- | --- | --- | --- | --- | -------- | --- | -------- | --- | --- | --- |

26 WILLIAMABRAMANDJEFFREYC.LAGARIAS
It follows easily from this and the definition of the vectors v that if A vT =
k k k
φvT, then A vT =φvT . This proves the theorem.
k k+1 k+1 k+1
(cid:3)
Proof of Theorem 1.8. Here (1) follows from Proposition 4.5, and (2) follows from
Theorem 4.4. (cid:3)
4.4. Hausdorff dimension bounds for (1,M ,...,M ) with M in families.
1 n i
C
The path set structures of each of the three infinite families are compatible with
each other, as a function of k, so that the associated (1,M ,...,M ) all have
1 n
C
positive Hausdorff dimension. We treat them separately.
Theorem 4.7. For the family L = 1(3k 1) = (1k) , for 1 k < ... <
k 2 − 3 ≤ 1
k , the pointed graph (0,...,0) of the path set X(1,L , L ) associated to
n
G
k1
···
km
(1,L ,...,L ) is isomorphic to the pointed graph ( ,0) presenting (1,L ).
C
k1 kn
G
kn
C
kn
In particular
dim ( (1,L ,...,L ))=dim ( (1,L )). (4.9)
H
C
k1 kn H
C
kn
Proof. The presentation ( ,0) of (1,L ) constructed with Algorithm A consists
k k
G C
of a self-loop at the 0-vertex and a cycle of length k at the 0-state. Taking in
Algorithm B the label product ⋆ ⋆ gives a graph with a self-loop at
G
k1
··· G
kn
G
the (0,...,0)-vertex and a cycle
(0,...,0) 1// (1k1− 1,...,1kn− 1) 0 // (1k1− 2,...,1kn− 2) 0 //
···
0 // 0 //
(0,...,0,1) (0,...,0).
···
This cycle has length k . We can then see that the graph is isomorphic to
by an isomorphism send n ing (0,...,0) to 0. G G k (cid:3) n
We next treat multiple intersections drawn from the second family N .
k
Theorem 4.8. For the family N =3k+1=(10k 11) the following hold.
k − 3
(1) For 1 k <k < <k , one has
1 2 n
≤ ···
dim ( (1,N ,N ,...,N )) dim ( (1,L )) (4.10)
H
C
k1 k2 kn
≥
H
C
kn+1
Equality holds when k =j for 1 j n.
j
≤ ≤
(2) For fixed n 1, there holds
≥
1
liminfdim ( (1,N ,...,N )) (log 2) 0.315464. (4.11)
k H C k k+n − 1 ≥ 2 3 ≈
→∞
In particular, Γ 1(log 2).
⋆ ≥ 2 3
Proof. (1) It is easy to see that the set (1,N ,N ,...,N ) contains the set
C
k1 k2 kn
∞
Y kn :=
{
λ= 3ℓ1+ ··· +ℓj
∈
Z 3,¯2 : all ℓ j
≥
k n +1
}
,
j=1
X
(Here we allow finite sums, corresponding to some ℓ = + ). This fact holds by
j
∞
observing that if λ
∈
Y k,n then N kj λ
∈
Σ 3,¯2 for 1
≤
j
≤
n, because
∞ ∞
N
kj
λ=( 3ℓ1+
···
+ℓj)+( 3ℓ1+
···
+ℓj+kj)
j=1 j=1
X X

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 27
and the 3-adic addition has no carry operations since all exponents are distinct.
The set Y is a 3-adic path set fractaland it is easily checked to be identical with
kn
(1,L ),usingthestructureofitsassociatedgraph. Thisproves(4.10). Toshow
nk+1
C
equality holds, one must show that allowable sequences for each of N ,N ,...,N
|     |     |     |     |     |     |     |     |     | 1 2 | n   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
require gaps of size at least n+1 between each successive nonzero 3-adic digit in
an element of (1,N 1 ,N 2 ,...,N n ). This can be done by induction on the current
C
| non-zero |     | 3-adic | digit; | we omit | details. |     |     |     |     |     |
| -------- | --- | ------ | ------ | ------- | -------- | --- | --- | --- | --- | --- |
(2) We study the symbolic dynamics ofthe elements ofthe underlying path sets
in (1,N ), for 1 j n, given in Theorem 4.4, and use this to lower bound
|     | C         | k+j 1        |     | ≤ ≤ |     |     |     |     |     |     |
| --- | --------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
| the | Hausdorff | − dimension. |     |     |     |     |     |     |     |     |
Claim.
|     |     | The 3-adic |     | path set | underlying | (1,N | k   | ,...,N k+n ) contains | all symbol |     |
| --- | --- | ---------- | --- | -------- | ---------- | ---- | --- | --------------------- | ---------- | --- |
C
sequences which, when subdivided into successive blocks of length 2k+n, have every
| such | block | of the | form |         |       |            |           |         |     |     |
| ---- | ----- | ------ | ---- | ------- | ----- | ---------- | --------- | ------- | --- | --- |
|      |       |        | (00  | 00a k a | k 1 a | 3 a 2 1) 3 | with each | a i 0,1 | .   |     |
|      |       |        | ···  |         | − ··· |            |           | ∈{      | }   |     |
Proof of claim. Itsufficestoshowthatallsequencessplitintoblocksoflength2k+n
of the form (00 00a a a a 1) occur in (1,N ) for each k j k+n,
|     |     |     | ··· | k k 1 | ··· 3 2 | 3   | C   | j   | ≤ ≤ |     |
| --- | --- | --- | --- | ----- | ------- | --- | --- | --- | --- | --- |
sincethiswillimplythestatementforthelabelproduct. − Considerthepresentation
j of (1,N j ) given by our algorithm. Beginning at the 0-vertex, an edge labeled
G C
1 takes us to the state (10j 1) . From a vertex whose label ends in 0, one may
|     |     |     |     | −   | 3   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
traverse an edge with label 1 or 0. But if we are at a vertex whose labeled a0, an
edge labeled 0 takes us to a vertex labeled a, and an edge labeled 1 takes us to a
vertex labeled 1a (this is specific to the case of N ). In other words, we apply the
j
truncatedshiftmaptoourvertexlabelandeitherconcatenatewith1onthe leftor
not. It follows that from the vertex (10j 1) the next (j 1) edges traversed may
|     |         |        |      |     |     | − 3 |     | −   |     |     |
| --- | ------- | ------ | ---- | --- | --- | --- | --- | --- | --- | --- |
| be  | labeled | either | 0 or | 1.  |     |     |     |     |     |     |
At this point the initial 1 from(10j 1) has movedto the farrightofourvertex
− 3
label. Therefore,ourchoiceisrestricted: wemusttraverseanedgelabeled0. Since
our vertex label, whatever it is, consists of only 0’s and 1’s, we can in any case
traverse j or more consecutive edges labeled 0 to get back to the 0-vertex. Thus,
first traversing an edge labeled 1, then traversing edges labeled 0 or 1 freely for
the next (k 1)-steps, then traversing k+n edges labeled 0 and returning to the
−
0-vertex, is possible in the graph for each k j k +n. It follows that all
j
|     |     |     |     |     | G   |     | ≤   | ≤   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
sequencesofthedesiredformareineach (1,N j ),andhencein (1,N k ...,N k+n ),
|         |     |            |     |     |     | C   |     |     | C   |         |
| ------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | ------- |
| proving |     | the claim. |     |     |     |     |     |     |     | (cid:3) |
With this claim in hand, we see that eachblock of size (2k+n contains at least
2k 2 admissible(2k+n)-blocksin (1,N ,...,N ). We concludethatthemaxi-
|     | −   |     |     |     | C   | k   | k+n |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
mumeigenvalueβ oftheadjacencymatrixofthegraph of (1,N ,N , ,N )
|      |         |     | n,k   |     |         |        |     | n,k | k k+1 | k+n 1 |
| ---- | ------- | --- | ----- | --- | ------- | ------ | --- | --- | ----- | ----- |
|      |         |     |       |     |         |        |     | G   | C     | ··· − |
| must | satisfy | (β  | )2n+k | 2k  | 2. This | yields |     |     |       |       |
|      |         | n,k |       | ≥ − |         |        |     |     |       |       |
k−2
|     |     |     |     |     | β n,k | 2k+2n. |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | ------ | --- | --- | --- | --- |
≥
andhence liminf β √2. The Hausdorff dimensionformula in Proposition
|     |     |     | k   | n,k |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | →∞  | ≥   |     |     |     |     |     |     |
2.2 then yields
1
|     | limsupdim |     | H       | (1,N k ,...,N | k+n | ) limsuplog |     | β n,k | log 2. | (4.12) |
| --- | --------- | --- | ------- | ------------- | --- | ----------- | --- | ----- | ------ | ------ |
|     |           |     | C       |               |     | ≥           |     | 3 ≥ 2 | 3      |        |
|     | k         |     |         |               |     |             | k   |       |        |        |
|     |           | →∞  | (cid:0) |               |     | (cid:1)     | →∞  |       |        |        |
as asserted.

| 28  |     |     | WILLIAMABRAMANDJEFFREYC.LAGARIAS |     |     |     |     |     |     |     |
| --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
1log
The lower bound Γ ⋆ 2 follows immediately from this bound, see (1.15).
|     |     |     | ≥   | 2 3 |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:3)
|     |     |     |     | 5.  | Applications |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- |
We give several applications to improving bounds for the Hausdorff dimension
| of   | various sets. |           |     |        |             |     |             |     |        |       |
| ---- | ------------- | --------- | --- | ------ | ----------- | --- | ----------- | --- | ------ | ----- |
|      | Hausdorff     | dimension |     | of the | generalized |     | exceptional |     | set (Z | ).    |
| 5.1. |               |           |     |        |             |     |             |     | ⋆ 3    | Theo- |
E
rem 4.8 (2) shows that there are arbitrarily large families (1,N ,...,N ) having
|     |     |     |     |     |     |     |     | C   | k1 kn |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
Hausdorffdimensionuniformly bounded below. If one properlyrestricts the choice
of the N kj then one canobtain an infinite set in this way,as was pointed out to us
byArtemBolshakov. ItyieldsanontriviallowerboundontheHausdorffdimension
| of      | the generalized | exceptional |        | set.   |             |       |             |      |     |     |
| ------- | --------------- | ----------- | ------ | ------ | ----------- | ----- | ----------- | ---- | --- | --- |
| Theorem |                 | 5.1. (Lower | Bound  | for    | Generalized |       | Exceptional | Set) |     |     |
|         | (1) The         | subset Y    | of the | 3-adic | Cantor      | set Σ | 3,¯2 given  | by   |     |     |
∞
|     |     | Y := λ:= |     | a 3j :all | a   | 0,1 | , all a | =0   | Z .  |     |
| --- | --- | -------- | --- | --------- | --- | --- | ------- | ---- | ---- | --- |
|     |     | {        |     | j         | 2k  | ∈{  | }       | 2k+1 | }⊂ 3 |     |
j=0
X
isa3-adicpathsetfractalhavingdim (Y)= 1log 2 0.315464. This setsatisfies
|       |          |     |        |             | H    | 2      | 3 ≈   |     |     |     |
| ----- | -------- | --- | ------ | ----------- | ---- | ------ | ----- | --- | --- | --- |
|       |          |     | Y      | (1,N        | 2k+1 | ), for | all k | 0,  |     |     |
|       |          |     |        | ⊂C          |      |        | ≥     |     |     |     |
| where | N =3k+1, |     | and in | consequence |      |        |       |     |     |     |
k
∞
|     |     |     |     | Y   |     | (1,N | ).  |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
2k+1
⊆ C
k=1
\
|     | (2) One | has |     |     |     |     |     |     |     |     |
| --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
|     | dim      | λ Σ  | : N  | λ Σ | for  | allk | 0        | dim (Y)= | log | 2. (5.1) |
| --- | -------- | ---- | ---- | --- | ---- | ---- | -------- | -------- | --- | -------- |
|     | H        | 3,¯2 | 2k+1 |     | 3,¯2 |      |          | H        | 3   |          |
|     | {        | ∈    |      | ∈   |      |      | ≥ } ≥    |          | 2   |          |
|     | (cid:16) |      |      |     |      |      | (cid:17) |          |     |          |
Therefore
1
|     |     |     | dim | (    | )   | log 2=0.315464. |     |     |     | (5.2) |
| --- | --- | --- | --- | ---- | --- | --------------- | --- | --- | --- | ----- |
|     |     |     |     | H E∗ | ≥ 2 | 3               |     |     |     |       |
Proof. (1) The 3-adic path set fractal property of Y Σ is easily established,
3,¯2
⊂
since the underlying graph of its symbolic dynamics is pictured in Figure 5.1. The
Perron eigenvalue of its adjacency matrix is √2, and its Hausdorff dimension is
1log
|     | 2 by | Proposition | 2.2. |     |     |     |     |     |     |     |
| --- | ---- | ----------- | ---- | --- | --- | --- | --- | --- | --- | --- |
2 3
0
1
| 0   |     |     |     |     |     |     |     |     |     | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
0
|     |     | FIGURE |     | 5.1. Presentation |     | of  | Y.  |     |     |     |
| --- | --- | ------ | --- | ----------------- | --- | --- | --- | --- | --- | --- |

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 29
32j,
The elements of Y can be rewritten in the form λ = ∞j=0 b 2j with all
| b   | 0,1 . | We then | have |     |     |     |     |     |     |
| --- | ----- | ------- | ---- | --- | --- | --- | --- | --- | --- |
2j
| ∈{  | }   |      |     |       |              |     | P    |     |     |
| --- | --- | ---- | --- | ----- | ------------ | --- | ---- | --- | --- |
|     |     |      |     | ∞     | ∞            |     |      |     |     |
|     |     | N    | λ=  | b 32j | + b 32j+2k+1 |     | Σ ,  |     |     |
|     |     | 2k+1 |     | 2j    | 2j           |     | 3,¯2 |     |     |
∈
|     |     |     |     | j=0 | j=0 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | X   | X   |     |     |     |     |
andtheinclusionintheCantorsetΣ 3,¯2 followsbecausethesetsof3-adicexponents
in the two sums on the right side are disjoint, so there are no carry operations in
combining them under 3-adic addition. This establishes that Y (1,N 2k+1 ).
⊂C
| (2) | All elements | λ   | Y have | N         | λ Σ 3,¯2 for all | k    | 1. Thus |     |     |
| --- | ------------ | --- | ------ | --------- | ---------------- | ---- | ------- | --- | --- |
|     |              |     | ∈      | 2k+1      | ∈                | ≥    |         |     |     |
|     |              | Y   | λ      | Σ : N     | λ Σ for          | allk | 1 .     |     |     |
|     |              |     |        | 3,¯2 2k+1 | 3,¯2             |      |         |     |     |
|     |              | ⊂{  | ∈      |           | ∈                |      | ≥ }     |     |     |
(cid:3)
| The     | result (5.1) | follows,        | from | which (5.2) | is immediate.   |     |     |     |     |
| ------- | ------------ | --------------- | ---- | ----------- | --------------- | --- | --- | --- | --- |
| Theorem |              | 1.9 is included | as   | part (2)    | of this result. |     |     |     |     |
5.2. Bounds for approximations to the exceptional set (Z ). We conclude
3
E
withnumericalresultsconcerningHausdorffdimensionsoftheupperapproximation
sets (k)(Z ) to the exceptional set (Z ). Recall that the only powers of 2 that
|     | 3   |     |     |     | 3   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | E   |     |     | E   |     |     | 20  |     | ,22 |
areknownto haveternaryexpansions that omit the digit2 are =1=(1) 3 =
4 = (11) , and 28 = 256 = (10111) . In contrast 24 = 16 = (121) and 26 = 64 =
|     | 3   |     |     | 3   |     |     |     | 3   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(2101) .
3
(1,2m1,...,2mn)
| We  | begin | with empirical |     | results about | the sets |     |     | obtained | via |
| --- | ----- | -------------- | --- | ------------- | -------- | --- | --- | -------- | --- |
C
Algorithm A. Here we note the necessary condition 22n 1 (mod3) for positive
≡
| Hausdorff | dimension. |     |     |        |           |           |     |     |     |
| --------- | ---------- | --- | --- | ------ | --------- | --------- | --- | --- | --- |
|           |            |     |     | Set    | Hausdorff | dimension |     |     |     |
|           |            |     |     | (1,22) | 0.438018  |           |     |     |     |
C
|     |     |     |     | (1,24) | 0.255960 |     |     |     |     |
| --- | --- | --- | --- | ------ | -------- | --- | --- | --- | --- |
C (1,26)
0.278002
C
|     |     |     |     | (1,28) | 0.287416 |     |     |     |     |
| --- | --- | --- | --- | ------ | -------- | --- | --- | --- | --- |
C (1,210)
0.215201
C
|     |     |     |     | (1,212) | 0.244002 |     |     |     |     |
| --- | --- | --- | --- | ------- | -------- | --- | --- | --- | --- |
C
|     |     |     |     | (1,214) | 0.267112 |     |     |     |     |
| --- | --- | --- | --- | ------- | -------- | --- | --- | --- | --- |
C (1,22,24)
0.
C
|     |     |     |     | (1,22,26) | 0.  |     |     |     |     |
| --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- |
C (1,22,28)
0.228392
C
|     |     |     |     | (1,22,210) | 0.  |     |     |     |     |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- |
C
|     |     |     |     | (1,24,26) | 0.  |     |     |     |     |
| --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- |
C (1,24,28)
0.
C
|     |     |     |     | (1,24,210) | 0.  |     |     |     |     |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- |
C (1,26,28)
0.
C
|     |     |     |     | (1,26,210) | 0.  |     |     |     |     |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- |
C
|     |     |     |     | (1,28,210) | 0.  |     |     |     |     |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- |
(1,22,28,212) C
0.
C
|     |     |     | (1,22,28,214)   |     | 0.  |     |     |     |     |
| --- | --- | --- | --------------- | --- | --- | --- | --- | --- | --- |
|     |     |     | C (1,22,28,216) |     |     |     |     |     |     |
0.
C
(1,2m1,...,2mk)
|     |     | TABLE | 5.2. Hausdorff | dimension | of  |     |     | (to | six decimal |
| --- | --- | ----- | -------------- | --------- | --- | --- | --- | --- | ----------- |
C
places)

30 WILLIAMABRAMANDJEFFREYC.LAGARIAS
Theorem 5.2. The following bounds hold for sets (k)(Z ).
3
E
1+√5
dim ( (2)(Z )) log 0.438018,
H E 3 ≥ 3 2 ≈
(cid:18) (cid:19)
dim ( (3)(Z )) log β 0.228392,
H E 3 ≥ 3 1 ≈
where β 1.28520 is a root of λ6 λ5 1=0.
1
≈ − −
Proof. We have
dim
H
( (2)(Z
3
)) = sup dim
H
( (2m1,2m2))
E C
0
≤
m1<m2
1+√5
dim ( (20,22))=log .
≥ H C 3 2 !
The bound for N =22 =(11) follows from Theorem 1.8, taking k =1.
1 3
We also have
dim
H
( (3)(Z
3
)) = sup dim
H
( (2m1,2m2,2m3))
E C
0
≤
m1<m2<m3
dim ( (20,22,28))=log β 0.228392
≥ H C 3 1 ≈
where β 1.28520... is a root of λ6 λ5 1=0. (cid:3)
1
≈ − −
It is unclear whether dim ( (k)(Z )) is positive for any k 4. Currently
H 3
E ≥
(1,22,28) is the only component of (3)(Z ) known to have positive Hausdorff
3
C E
dimension. At present we do not know of any set (1,2m1,2m2,2m3) that has
C
positive Hausdorff dimension.
Acknowledgments. The authorsthank ArtemBolshakovfor makingthe keyob-
servation that Theorem 5.1 should hold. W. Abram acknowledges the support of
an NSF Graduate Research Fellowship and of the University of Michigan, where
this work was carried out.
References
[1] W.AbramandJ.C.Lagarias,Pathsetsandtheirsymbolicdynamics,eprintarXiv:1207:5004
[2] W.AbramandJ.C.Lagarias,p-Adicpathsetfractalsandarithmetic,eprintarXiv:1210:2478
[3] W. Abram, A. Bolshakov and J. C. Lagarias, Intersections of multiplicative translates of
3-adic Cantor sets, Part II,inpreparation.
[4] R.L.AdlerandB.Marcus, Topological entropy and equivalence of dynamical systems,Mem-
oirsoftheAmericanMathematicalSociety, Volume20,No.219,AMS:Providence,RI1979.
[5] J.P. Alloche and J. O. Shallit, Automatic Sequences: Theory, Applications, Generalizations,
CambridgeUniversityPress: Cambridge2003.
[6] M. Boyle and D. Handelman, The spectrum of nonnegative matrices via symbolic dynamics,
Ann.Math.133(1991), no.2,249–316.
[7] G.Edgar,Measure,topologyandfractalgeometry,SecondEditionSpringer-Verlag: NewYork
2008.
[8] P.Erd˝os,Some unconventional problems innumber theory,Math.Mag.52(1979), 67-70.
[9] E.deFariaandC.Tresser,OnSloane’s persistence problem, arXiv:1307.1188,July2013.
[10] A. Katok and B. Hasselblatt, Introduction to the Modern Theory of Dynamical Systems
(CambridgeUniversityPress,NewYork,1995).
[11] J.C.Lagarias, Ternary expansions of powers of 2, J. London Math. Soc.(2) 79(2009), 562-
588.
[12] D.Lind,The entropies of topological Markov shiftsand a related class of algebraic integers,
Ergod.Th.Dyn.Sys.4(1984), no.2,283–300.

INTERSECTIONS OF MULTIPLICATIVE TRANSLATES OF 3-ADIC CANTOR SETS 31
[13] D. Lind and B. Marcus, An Introduction to Symbolic Dynamics and Coding, (Cambridge
UniversityPress,NewYork,1995).
[14] K. Mahler, Lectures on diophantine approximations, Part I. g-adic numbers and Roth’s
theorem,PreparedfromnotesofR.P.Bambah,UniversityofNotreDamePress,NotreDame
IN1961.
[15] R. D. Mauldin and M. Urban´ski, Graph directed Markov systems. Geometry and dynamics
of limit sets,CambridgeTractsinMathematics No.148,CambridgeUniv.Press: Cambridge
2003.
[16] R.D.MauldinandS.C.Williams,OntheHausdorffdimensionofsomegraphs,Trans.Amer.
Math.Soc.298(1986), no.2,793–803.
[17] R.D. Mauldin and S.C. Williams, Hausdorff Dimension of Graph Directed Constructions,
Transactions oftheAmericanMathematical Society, 309,No.2(1988) ,811-829.
[18] H.G.SengeandE.Straus,P.V. numbers and setsof multiplicity,PeriodicaMath.Hung.3
(1973), 93–100.
[19] J.G.Simonsen,OntheComputabillityoftheTopologicalEntropyofSubshifts,DiscreteMath-
ematics andTheoreticalComputer Science,8(2006), 83-96.
[20] C.L.Stewart,OntheRepresentationof anIntegerintwoDifferentBases,J.ReineAngew.
Math.,319(1980), 63–72.
[21] B.Weiss, Subshifts of finite type and sofic systems, Monatshefte fu¨rMath. 77(1973), 462–
474.
[22] S. Williams, A sofic system which is not spectrally of finite type, Ergod. Th. Dyn. Sys. 8
(1988), 483–490.
Department of Mathematics and Computer Science, Hillsdale College, Hillsdale,
MI49242-1205,USA
E-mail address: wabram@hillsdale.edu
DepartmentofMathematics,UniversityofMichigan,AnnArbor,MI48109-1043,USA
E-mail address: lagarias@umich.edu