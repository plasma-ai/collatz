## Expansion in SLd(Z/qZ), q arbitrary

Jean Bourgain and P´eter P. Varj´u


October 10, 2018


Abstract


Let S be a fixed finite symmetric subset of SLd(Z), and assume that it
generates a Zariski-dense subgroup G. We show that the Cayley graphs of
πq(G) with respect to the generating set πq(S) form a family of expanders,
where πq is the projection map Z → Z/qZ.

### 1 Introduction


Let G be a graph, and for a set of vertices X ⊂ V (G), denote by ∂X the set of
edges that connect a vertex in X to one in V (G)\X. Define



c(G) = min
X⊂V (G), |X|≤|V (G)|/2



|∂X|

|X| [,]



where |X| denotes the cardinality of the set X. A family of graphs is called a
family of expanders, if c(G) is bounded away from zero for graphs G that belong
to the family. Expanders have a wide range of applications in computer science
(see e.g. Hoory, Linial and Widgerson [19] for a recent survey on expanders)
and recently they found remarkable applications in pure mathematics as well
(see Bourgain, Gamburd and Sarnak [7] and Long, Lubotzky and Reid [22]).
For further motivation, we refer to these papers.

Let G be a group and let S ⊂ G be a symmetric (i.e. closed for taking
inverses) set of generators. The Cayley graph G(G, S) of G with respect to the
generating set S is defined to be the graph whose vertex set is G, and in which
two vertices x, y ∈ G are connected exactly if y ∈ Sx. Let q be a positive
integer, and denote by πq : Z → Z/qZ the residue map. πq induces maps in a
natural way in various contexts, we always denote these maps by πq. Consider
a fixed symmetric S ⊂ SLd(Z) and assume that it generates a group G which
is Zariski-dense in SLd. The purpose of this paper is to show that for any such
fixed set S and for q running through the integers, the family of Cayley graphs
G(SLd(Z/qZ), πq(S)) is an expander family. More precisely we prove


Theorem 1. Let S ⊂ SLd(Z) be finite and symmetric. Assume that S generates
a subgroup G < SLd(Z) which is Zariski dense in SLd.


1


Then G(πq(G), πq(S)) form a family of expanders, when S is fixed and q
runs through the integers. Moreover, there is an integer q0 such that πq(G) =
SLd(Z/qZ) if q is prime to q0.


We remark that if G is not Zariski dense, then πq(S) does not generate
SLd(Z/qZ) for any q. Several papers are devoted to the study of this problem,
see [4]–[7], [28], each obtaining the above statement in some special cases. More
precisely, [4] established the case when d = 2 and q is prime, [5]–[6] deals with
moduli q = p [m] the powers of fixed prime p, and [7] settled the case when
d = 2 and q is square-free. In [28] the statement was proved for any d when q
restricted to the set of square-free integers under the assumption that there is
a δ - 0 depending on d such that for any prime p and for any generating set
A ⊂ SLd(Z/pZ), we have

|A.A.A| ≥ min{|A| [1+][δ], SLd(Z/pZ)}. (1)


Here, and everywhere in this paper we write A.B for the set of all products gh
where g ∈ A and h ∈ B. Helfgott proved (1) first for d = 2 [16, Key Proposition]
and later for d = 3 [17, Main Theorem]. Very recently Breuillard, Green and
Tao; and Pyber and Szab´o obtained this result in great generality, in particular
for arbitrary d. For further details we refer to the papers [9] and [24]. Therefore
combining the result of [9] or [24] with [28], we now have unconditionally the
following


Theorem A (Breuillard-Green-Tao;Pyber-Szab´o;Varj´u). Let S ⊂ SLd(Z) be
finite and symmetric. Assume that S generates a subgroup G < SLd(Z) which
is Zariski dense in SLd.

Then there is an integer q0 such that G(SLd(Z/qZ), πq(S)) form a family of
expanders when S is fixed and q ranges over square-free integers prime to q0.


We are going to use the above theorem as a black box in our proof as well as
the following result. Consider a group G < SLd(R). We say that it is strongly
irreducible, if any subspace of R [d] which is invariant under some finite index
subgroup of G is either of dimension 0 or d. We say that G is proximal if there
is an element g ∈ G with a unique eigenvalue of maximal modulus, and this
eigenvalue is of multiplicity one. If G < SLd(Z), then we can study its action
on the torus R [d] /Z [d] . Bourgain, Furman, Lindenstrauss and Moses [3] proved a
strong quantitative estimate about the equidistribution of orbits of this action.


Theorem B (Bourgain, Furman, Lindenstrauss, Moses). Let G < SLd(Z) be
strongly irreducible and proximal, and let ν be a probability measure supported
on a finite set of generators of G.

Then for any 0 < λ < λ1(ν) there is a constant C = C(ν, λ) so that if for
some a ∈ R [d] /Z [d] and b ∈ Z [d] \{0}, we have







e(⟨ga, b⟩)dν [(][l][)] (g) > t > 0, with l > C log(2∥b∥/t),



g



then a admits a rational approximation

∥a − p/q∥ < e [−][λl] with |q| < (2∥b∥/t) [C] .


2


Here ν [(][l][)] denotes the l-fold convolution of the measure ν, and e(x) is the
usual shorthand for the function e [2][πix] .

We point out that our argument is independent of the papers [5]–[6], hence
we give an alternative proof for the case when the moduli q = p [m] are the powers
of a fixed prime. We also remark that in a subsequent paper of Salehi Golsefidy
and the second author [25], Theorem A will be generalized to the case when
G is not Zariski dense, but the connected component of its Zariski closure is
perfect. The only difficulty which prevents us from relaxing the requirement of
Zariski density in Theorem 1 is that the adjoint representation, for which we
apply Theorem B, is neither irreducible nor proximal in general. It is an open
problem if the Cayley graphs of SLn(Z/qZ) form an expander family when
the generators are arbitrary, not necessarily the projections of a fixed subset of
SLn(Z). A partial result in this direction is given in [8]. Expanding properties
of groups of Lie type with respect to random generators are studied in [10]–[11].

### 2 Notation and outline of the proof


We introduce some notation that will be used throughout the paper. We use
Vinogradov’s notation x ≪ y as a shorthand for |x| < Cy with some constant
C. Let G be a discrete group. The unit element of any multiplicatively written
group is denoted by 1. For given subsets A and B, we denote their product-set
by



A.B = {gh g ∈ A, h ∈ B},



while the k-fold iterated product-set of A is denoted by

the set of inverses of all elements of A. We say that A is

[�]



while the k-fold iterated product-set of A is denoted by k [A][.] [We] [write] [for]

the set of inverses of all elements of A. We say that A is symmetric if A = A.

[�] [A][�]

The number of elements of a set A is denoted by |A|. The index of a subgroup
H of G is denoted by [G : H]. Occasionally (especially when a ring structure [�] is
present) we write groups additively, then we write



A + B = {g + h g ∈ A, h ∈ B}



for the sum-set of A and B,

the unit element.

[�]



for the sum-set of A and B, k [A][ for the] [k][-fold iterated] [sum-set of][ A][ and] [0] [for]

the unit element.

If µ and ν are complex valued functions on G, we define their convolution
by



(µ ∗ ν)(g) =



h�∈G



µ(gh [−][1] )ν(h),



and we define µ� by the formula



µ(g) = µ(g [−][1] ).

convolution� of



We write µ [(][k][)] for the k-fold convolution of µ with itself. As measures and
functions are essentially the same on discrete sets, we use these notions interchangeably, we will also use the notation



µ(A) =



g�∈A


3



µ(g).


A probability measure is a nonnegative measure with total mass 1. Finally, the
normalized counting measure on a finite set A is the probability measure


χA(B) = [|][A][ ∩] [B][|] .

|A|


We write Γ = SLd(Z) and denote by Γq the kernel of πq : SLd(Z) →
SLd(Z/qZ)

The proof of Theorem 1 follows the same lines as in any of the papers [4]–

[7], [28]. This approach goes back to Sarnak and Xue [26]; and Bourgain and
Gamburd [4]. The new ingredient is the following


Proposition 2. Let S ⊂ Γ be symmetric, and assume that it generates a group
G which is Zariski-dense in SLd. Then for any ε > 0 there is a δ - 0 such that
the following hold. If A ⊂ Γ is symmetric and Q and l are integers satisfying


χS [(][l][)][(][A][)][ > Q][−][δ][,] l > δ [−][1] log Q and |πQ(A)| < |Γ/ΓQ| [1][−][ε], (2)


then |A.A.A| > |A| [1+][δ] .


For the reader’s convenience we include an outline how Proposition 2 implies
Theorem 1. More details can be found in any of the papers [4]–[7], [28], in
particular see sections 3.1 and 5 in [28]. One ingredient is [28, Lemma 15]
that we recall now, because it will be also used later. It is based on the noncommutative version of the Balog–Szemer´edi–Gowers theorem, and is essentially
contained in [4].


Lemma C (Bourgain, Gamburd). Let µ and ν be two probability measures on
an arbitrary group G and let K - 2 be a number. If



∥µ ∗ ν∥2 - [∥][µ][∥][1] 2 [/][2]




[1] 2 [/][2] ∥ν∥ [1] 2 [/][2]



2
K



then there is a symmetric set S ⊂ G with



≪|S| ≪ [K] [R]

[2] 2 ∥µ∥ [2] 2



1
K [R] ∥µ∥ [2]



∥µ∥ [2]



,

[2] 2



| [�]



3 [S][| ≪] [K] [R][|][S][|] and



1

min

g∈S [(][µ][�][ ∗] [µ][) (][g][)][ ≫] K [R] |S| [,]


are absolute.



min



where R and the implied constants are absolute.



Proof of Theorem 1. First we note that by the Tits alternative [27, Theorem 3],
there is a free subgroup G [′] < G that is Zariski dense in SLd. In light of [19,
Claim 11.19], it is enough to prove the theorem for any set of generators of G [′],
in particular we can assume that S generates a free group.


4


Denote by T = Tq the convolution operator by χπq(S) in the regular representation of Γ/Γq. I.e. we write T (µ) = χπq(S) ∗ µ for µ ∈ l [2] (Γ/Γq). We will
show that there are constants c < 1 and C ≥ 1 independent of q such that T
has at most C eigenvalues larger than c. If µ ∈ l [2] (Γ/Γq) is constant on cosets of
G/(G ∩ Γq), then T (µ) = µ, hence [Γ/Γq : G/(G ∩ Γq )] < C. Consider Γ/Γq1···qk
for such relatively prime integers qi for which [Γ/Γqi : G/(G ∩ Γqi )] - 1. Our
claim implies k < C, so if q0 is the product of a maximal family of such qi,
then πq(S) indeed generates Γ/Γq when q is prime to q0. Moreover, consider
the subspace l [2][(][G/][(][G][ ∩] [Γ][q][))] [⊂] [l][2][(Γ][/][Γ][q][),] [i.e.] [the] [space] [of] [functions] [supported]



the subspace l0 [2][(][G/][(][G][ ∩] [Γ][q][))] [⊂] [l][2][(Γ][/][Γ][q][),] [i.e.] [the] [space] [of] [functions] [supported]

on G/(G ∩ Γq) with integral 0. This space is invariant for T and by a result of
Dodziuk [13]; Alon [1]; and Alon and Milman [2] (see also [19, Theorem 2.4])
G(G/(G ∩ Γq), πq(S)) is a family of expanders if and only if we have λ < c < 1
for all eigenvalues of T on l [2][(][G/][(][G][ ∩] [Γ][q][))] [⊂] [l][2][(Γ][/][Γ][q][)] [for] [some] [constant] [c] [in-]



for all eigenvalues of T on l0 [2][(][G/][(][G][ ∩] [Γ][q][))] [⊂] [l][2][(Γ][/][Γ][q][)] [for] [some] [constant] [c] [in-]

dependent of q. This follow from our claim, since all eigenvalues of Tq1 is an
eigenvalue of Tq2 when q1|q2, and the second eigenvalue of a connected graph is
less than 1.

Consider an eigenvalue λ of T, and let µ be a corresponding eigenfunction.
Consider the irreducible representations of Γ/Γq; these are subspaces of l [2] (Γ/Γq)
invariant under T . We can assume that the irreducible representation ρ that
contains µ is faithful, otherwise we can consider the quotient by the kernel, and
we can replace q by a smaller integer. By [5, Lemma 7.1] any faithful representation of SL2(Z/qZ) is of dimension at least q/3. Considering the restriction
of a faithful representation of Γ/Γq to an appropriate subgroup isomorphic to
SL2(Z/qZ), we can get the same bound. This in turn implies that the multiplicity of λ in T is at least q/3, since the regular representation l [2] (Γ/Γq) contains
dim(ρ) irreducible components isomorphic to ρ.

Using this bound for the multiplicity, we can bound λ [(2][l][)] by computing the
trace of T [2][l] in the standard basis:



Consider an eigenvalue λ of T, and let µ be a corresponding eigenfunction.
Consider the irreducible representations of Γ/Γq; these are subspaces of l [2] (Γ/Γq)
invariant under T . We can assume that the irreducible representation ρ that
contains µ is faithful, otherwise we can consider the quotient by the kernel, and
we can replace q by a smaller integer. By [5, Lemma 7.1] any faithful representation of SL2(Z/qZ) is of dimension at least q/3. Considering the restriction
of a faithful representation of Γ/Γq to an appropriate subgroup isomorphic to
SL2(Z/qZ), we can get the same bound. This in turn implies that the multiplicity of λ in T is at least q/3, since the regular representation l [2] (Γ/Γq) contains
dim(ρ) irreducible components isomorphic to ρ.



λ [2][l] ≤ [3]



q [|][Γ][/][Γ][q][|∥][π][q][[][χ][(] S [l][)]




[(] S [l][)][]][∥] 2 [2]



2 [,]




[3] [3]

q [Tr(][T][ 2][l][) =] q



where ∥· ∥2 denotes the l [2] norm over the finite set Γ/Γq. This proves the
theorem, if we can show that


∥πq[χ [(] S [l][)][]][∥][2] [≪|][Γ][/][Γ][q][|][−][1][/][2+1][/][10][d][2]



for some l ≪ log q. For this, we first note that there is an integer l0 ≥ c0 log q
(if q is large enough) such that all entries of all elements of 2l0 [S] [is] [less] [then]

q. Then for g ∈ [�] 2l0 [S][,] [π][q][(][g][) = 1 implies] [g] [= 1.] [By] [Kesten’s bound] [[20]] [we get]

[�]



(if q is large enough) such that all entries of all elements of 2l0 [S] [is] [less] [then]

q. Then for g ∈ [�] 2l0 [S][,] [π][q][(][g][) = 1 implies] [g] [= 1.] [By] [Kesten’s bound] [[20]] [we get]



2l0 [S][,] [π][q][(][g][) = 1 implies] [g] [= 1.] [By] [Kesten’s bound] [[20]] [we get]



l0
. (3)




πq[χ [(2] S [l][0][)] ](1) ≤



4|S| − 4

- |S| [2]



This in turn implies



∥πq[χ [(2] S [l][0][)] ]∥2 ≪|Γ/Γq| [ε]


5


for some ε - 0 depending on c0 and |S|. Next we claim that there is a δ =
δ(ε) > 0 such that if


∥πq[χ [(2] S [l][)] ]∥2           - |Γ/Γq| [−][1][/][2+1][/][10][d][2],


with l > δ [−][1] log q then



∥πq[χ [(4][l][)]




[(4] S [l][)] ]∥2 < ∥πq[χ [(2] S [l][)]




[(2] S [l][)] ]∥ [1+] 2 [δ]



2 . (4)



Applying this repeatedly we can get the theorem.

Assume to the contrary that (4) does not hold. Then using Lemma C, we
get that there is a symmetric set A ⊂ Γ with


χS [(4][l][)] (A) > q [−][δ][2] and |πq(A)| < |Γ/Γq| [1][−][1][/][10][d][2]


and |A.A.A| < |A| [1+][δ][2], where we can make δ2 arbitrarily small if the δ for which
(4) does not hold is small enough. This contradicts to Proposition 2.


The rest of the paper is devoted to the proof of Proposition 2. From now on
S, A, Q, l, and ε will be fixed and we assume that they satisfy the hypothesis of
the proposition. We also assume that δ is sufficiently small, and it will depend
on S and ε. We aim to prove that


|πQ(A.A . . . A)| ≥|Γ/ΓQ| [1][−][ε/][2],



where the number of factors in the product set A.A . . . A is bounded by a constant depending on S and ε. This proves the proposition, since by [16, Lemma
2.2] we have



|

[�]



l [A][|][ <]



|A.A.A|

|A|




|A|



l−2
|A|. (5)




There are some key properties of the groups Γ/ΓQ that we will use in several
places in the paper. These were also exploited in the papers [4], [5], [12] and [14].
For on integer q, denote by sld(Z/qZ) the d× d matrices with trace 0 and entries
in Z/qZ, and we write [u, v] = uv − vu for the Lie-bracket of u, v ∈ sld(Z/qZ).
For g ∈ Γ and integers q1|q2, write



Ψ [q] q [2] 1 [(][g][) =][ π] q2/q1



g − 1

.

- q1 


It is an easy calculation to check that if q2|q1 [2][,] [then]



Ψ [q] q [2] 1 [: Γ][q] 1 [/][Γ][q] 2 [→] [sl][d][(][Z][/][(][q][2][/q][1][)][Z][)]



is a bijection and satisfies the following identities:



Ψ [q][2]




[q] q [2] 1 [(][x][) + Ψ] q [q][2] 1




[q] q [2] 1 [(][xy][) = Ψ] q [q][2] 1



q [2] 1 [(][y][)][,] (6)



Ψ [q][2]




[q] q [2] 1 [(][gxg][−][1][) =][ π][q] 2 [/q] 1 [(][g][)Ψ][q] q [2] 1




[q] q [2] 1 [(][x][)][π][q] 2 [/q] 1 [(][g][−][1][)][,] (7)



6


for integers q1|q2|q1 [2][,] [x, y] [∈] [Γ][q] 1 [and] [g] [∈] [Γ,] [furthermore]


Ψ [q] q [1] 1 [q] q [2] 2 [q][3] (xyx [−][1] y [−][1] ) = [Ψ [q] q [1] 1 [q][3] (x), Ψ [q] q [2] 2 [q][3] (y)], (8)


for integers q1, q2, q3 with q3|q1 and q3|q2 and for x ∈ Γq1 and y ∈ Γq2 .

We introduce some further notation that will be used henceforth. Write



Q =



�p|Q



p [m][p]



for the factorization of Q. If q|Q and p|q is a prime, we write



Ep(q) = max

m:p [m] |q



m
mp



and w(q) =



�p|q



mp log p.



Intuitively, w(q) measures, ”how large piece” of Q we can recover from q by
taking a sufficiently high power of it. Finally if a is an integer, or more generally
a vector or matrix with integral entries, then we write q∥a if q|a and pq ∤ a for
any prime p|q.

### 3 Primes with small exponents


In this section we prove Proposition 2 in the case, when the exponents of the
prime factors of Q are bounded. Set



Qs =



p|Q�:mp≤L



p,



where L is an integer whose value will be set later depending on ε, S and Q, but
it can be bounded by a constant depending on ε and S only. We prove


Proposition 3. Let S ⊂ Γ be symmetric, and assume that it generates a group
G which is Zariski-dense in SLd. Then for any ε1 - 0 there is a δ1 - 0 such
that the following hold. If A ⊂ Γ is symmetric and Q and l are sufficiently large
integers satisfying



χ [(][l][)]



1 log Q



S [(][l][)][(][A][)][ > Q][−][δ][1] and l > δ1 [−][1]



then there is an integer q0 < Q [ε][1] such that



C(d,L) [A][)][.][Γ][Q] s [L] [⊃] [Γ][q] 0 [L]



holds for any integer L.



( [�]



In this section we assume that any prime divisor of Qs is larger than a
sufficiently large constant. The general case follow from this, if we make q0
bigger. This proposition can be quite easily deduced from Theorem A, but we
also need two Lemmata about the groups Γ/Γp2.


7


Lemma 4. Let p be a prime, ψ : Γ/Γp → Γ/Γp2 be any function such that
πp - ψ = Id. Choose two elements x, y ∈ Γ/Γp at random independently with
uniform distribution. Then the probability of ψ(xy) = ψ(x)ψ(y) is less than p [−][c]

for some absolute constant c > 0.


Proof. Assume that the Lemma fails for some c > 0. We will get a contradiction
if c is small enough. Denote by ν the push-forward of χΓ/Γp by ψ. Then
ν ∗ ν(supp ν) ≥ p [−][c] . Hence


∥ν ∗ ν∥2           - p [−][c] |Γ/Γp| [−][1][/][2] = p [−][c] ∥ν∥2.


By Lemma C, there is a symmetric S ⊂ Γ/Γp2 such that |S| < p [Rc] |Γ/Γp|,
ν ∗ ν(S) > p [−][Rc] and |S.S.S| < p [Rc] |S|. Since πp(ν ∗ ν) is the normalized counting
measure on Γ/Γp, we get |πp(S)| - p [−][Rc] |Γ/Γp|. Any nontrivial representation
of Γ� /Γp is of dimension at least p/3, hence by a theorem of Gowers (see also [23,�
Corollary 1]) we have πp(S.S.S) = Γ/Γp. Since there is no subgroup of Γ/Γp2
which is isomorphic to Γ/Γp, there is an element x0 ∈ ( [�] 9 [S][)][ ∩] [Γ][p][\][Γ][p][2][.] [The]

stabilizer of Ψ [p] p [2][(][x][0][)] [in] [Γ][/][Γ][p] [acting] [by] [conjugation] [on] [sl][d][(][Z][/p][Z][)] [is] [a] [proper]

subgroup, hence is of index at least p/3. This shows using (7) that



15 [S][)][ ∩] [Γ][p][| ≥|{][gx][0][g][−][1] [:][ g] [∈] [S.S.S][}|][ > p/][3]



and |

[�]



|( [�]



and | 18 [S][|] [>] [p][|][Γ][/][Γ][p][|][/][3.] [If] [c] [is] [sufficiently] [small,] [then] [in] [light] [of] [(5),] [this]

contradicts to |S.S.S| < p [Rc] |S| and |S| < p [Rc] |Γ/Γp|.


Some ideas of the proof of the following lemma is taken from [12].


Lemma 5. Let p be a prime which is larger than a constant depending on d,
and let x ∈ sld(Z/pZ) be nonzero. Then


100d [2][{][gxg][−][1][,][ −][gxg][−][1] [:][ g] [∈] [Γ][/][Γ][p][}][ =][ sl][d][(][Z][/p][Z][)][.]

   
Proof. In this proof we use some special notation that we do not need elsewhere.
We write Fp = Z/pZ. If x is a d × d matrix, we write x(i, j) for its (i, j)’th
entry, and we write diag(x) for the vector formed from the diagonal elements of
x. If α1, . . . αd ∈ Fp, then we write diag(α1, . . ., αd) for diagonal d × d matrix
containing α1, . . ., αd in the diagonal. We write


{. . .} = {gxg [−][1], −gxg [−][1] : g ∈ Γ/Γp}


Note that k [{][. . .][}] [is] [closed] [under] [conjugation] [by] [elements] [of] [Γ][/][Γ][p] [for] [any] [k][.]

Finally, we write Ei,j for the matrix whose (i, j)’th entry is 1 and the rest is 0.
Note that [�]

{Ei,j : i = j} ∪{Ei,i − Ei+1,i+1 : 1 ≤ i < d}


is a basis for sld(Fp). Replacing x by a conjugate if necessary, we can assume
that x(1, 2) = 0.

We show that
100 [{][. . .][} ⊃] [F][p][ ·][ E][1][,][2][.]

      

8


Let



x1 = g1xg1 [−][1]



1 [−][1] - g1 [−][1]



1 [−][1][xg][1] [∈] [�]

[d]



2 [{][. . .][}][,]



for g1 = diag(λ [−][d][+1], λ, λ, . . ., λ) with any λ [d] = ±1. Then x1(1, 2) = 1 and
x(i, j) = 0 if i = 1 or j = 1 or i = j = 1. Next, take



2 [−][1] + x1 ∈ [�]



x2 = g2x1g2 [−][1]



4 [{][. . .][}][,]



where g2 = diag(−1, −1, 1, 1, . . ., 1). Then x2 = a1E1,2 + a2E2,1 with a1 = 0.
Choose elements λ3, λ4, λ5 ∈ Fp such that λ [−] 3 [2][+][λ] 4 [−][2][+][λ] 5 [−][2] = 0 but λ [2] 3 [+][λ][2] 4 [+][λ][2] 5 [=]




[−] 3 [2][+][λ] 4 [−][2][+][λ] 5 [−][2] = 0 but λ [2] 3



Choose elements λ3, λ4, λ5 ∈ Fp such that λ [−] 3 [2][+][λ] 4 [−][2][+][λ] 5 [−][2] = 0 but λ [2] 3 [+][λ][2] 4 [+][λ][2] 5 [=]

0. Define g3, g4, g5 by gi = diag(λi, λ [−] i [1], 1, 1 . . ., 1) and set



x3 = g3x2g3 [−][1]



3 [−][1] + g4x2g4 [−][1]



4 [−][1] + g5x2g5 [−][1]



5 [−][1] ∈ [�]



12 [{][. . .][}][.]



Then x3 = a3E1,2 for some a3 ∈ E1,2. Now consider an arbitrary a ∈ Fp and
let λ6, λ7, λ8 ∈ Fp be such that λ [2] 6 [+][ λ] 7 [2] [+][ λ] 8 [2] [=][ a/a][3][.] [Observe] [that]




[2] 6 [+][ λ] 7 [2] [+][ λ] 8 [2] [=][ a/a][3][.] [Observe] [that]



aE1,2 = g6x3g6 [−][1]



6 [−][1] + g7x3g7 [−][1]



7 [−][1] + g8x3g8 [−][1]



8 [−][1] ∈ [�]



36 [{][. . .][}][,]



where gi = diag(λi, λ [−] i [1]



gi = diag(λi, λi, 1, 1 . . ., 1), which we wanted to show.

Notice that Ei,j are conjugate to one another for i = j, hence we have also



100 [{][. . .][} ⊃] [F][p][ ·][ E][i,j][,]




for i = j. Finally note that for any 1 ≤ i < d and λ ∈ Fp, there is g ∈ [�]

such that diag(g) = diag(λEi,i − λEi+1,i+1). For example



for i = j. Finally note that for any 1 ≤ i < d and λ ∈ Fp, there is g ∈ 100 [{][. . .][}]

such that diag(g) = diag(λEi,i − λEi+1,i+1). For example


diag((1 − E2,1)E1,2(1 − E2,1) [−][1] ) = diag(E1,1 − E2,2).


This finishes the proof, since


{Ei,j : i = j} ∪{Ei,i − Ei+1,i+1 : 1 ≤ i < d}


is a basis for sld(Fp).


Proof of Proposition 3. As in the proof of Theorem 1 we consider the convolution operator T (µ) = χπQs (S) ∗ µ on l [2] (Γ/ΓQs). As we mentioned there, the
expander property of the graphs G(Γ/ΓQs, πQs (S)) is equivalent to the existence
of a constant c - 0 such that the second largest eigenvalue of T is less than c.
Then by Theorem A, if l is a large constant multiple of log Q (i.e. if δ1 is small
enough), we have



whence



∥χπ [(][l] Qs [)] (S) [−] [χ][Γ][/][Γ][Q] s [∥][2] [<][ |][Γ][/][Γ][Q][s][|][−][1][,]


χ [(] S [l][)][(][g][Γ][Q][s][)][ <][ 2][|][Γ][/][Γ][Q][s][|][−][1]



for any g ∈ Γ. This implies |πQs (A)| > |Γ/ΓQs|Q [−][δ][1] /2.

Write Qs = p1 · · · pn for the factorization of Qs. One can show (see [7,
Lemma 5.2]) that there is a set A [′] ⊂ A such that for any g ∈ A [′] and for any
0 ≤ i < n we have


|{x ∈ Γ/Γpi+1| ∃h ∈ A [′] : πp1···pi (h) = πp1···pi(g) and πpi+1(h) = x}| = Ki+1,


9


where Ki is a sequence of integers satisfying



n

i�=1



|A [′] | =



n

i�=1



n

i�=1



Ki ≥ (



(2 log pi) [−][1] )|A|.



This means that



i



q0 :=







pi < Q [6][δ][1]



i:Ki<3|Γ/Γpi |/p [1] i [/][3]



(if Q is large enough). Since the multiplicity of an irreducible representation of
Γ/Γp is at least p/3 (much better bounds are known in fact, see [18]) we get
that

A.A.A.ΓQs ⊃ A [′] .A [′] .A [′] .ΓQs ⊃ Γq0 .

This follows from a theorem of Gowers (see also [23, Corollary 1]) which implies
that B1.B2.B3 = Γ/Γp if B1, B2, B3 ⊂ Γ/Γp, and |Bi| - 3|Γ/Γp|/p [1] i [/][3] for each

i. For more details see the argument on page 26 in [28].



Write Q [′]



s [=][ Q][s][/q][0][.] [The] [next] [step] [is] [to] [show] [that]



2 ⊃ Γq0′ 2



C(d) [A][)][.][Γ][Q] s [′]



for a not too large integer q [′]



( [�]



for a not too large integer q0 [′] [.] [Let][ ψ] [: Γ][/][Γ][Q][′] s [→] [Γ be a map such that][ π][Q] s [′] [◦][ψ] [=][ Id]

and



ψ(Γ/ΓQ′s) ⊂ A.A.A.



We choose two elements x, y ∈ Γ/ΓQ [′]



We choose two elements x, y ∈ Γ/ΓQ [′] s [independently] [at] [random] [according] [to]

the uniform distribution. By Lemma 4, we have



p�|Q [′] s



p [−][c] log p < ε1 log Q/2,



E(



�ψ(y



log p) <



p|Q [′] s:πp2 (ψ(x)ψ(y))=πp2 (ψ(xy))



(if Q is large enough) where E denotes expectation. Then there is an integer
q [′] [<] [Q][ε][1][/][2] [and] [there] [are] [elements] [x, y] [∈] [Γ][/][Γ][Q][′] [such] [that] [π][p][2] [(][ψ][(][x][)][ψ][(][y][))] [=]



q0 [′] [<] [Q][ε][1][/][2] [and] [there] [are] [elements] [x, y] [∈] [Γ][/][Γ][Q][′] s [such] [that] [π][p][2] [(][ψ][(][x][)][ψ][(][y][))] [=]

πp2 (ψ(xy)) for p|Q [′] s [/q] 0 [′] [.] [Write] [Q][′′] s [=][ Q] s [′] [/q] 0 [′] [and] [let]




[′] s [/q][′]



0 [′] [.] [Write] [Q][′′] s [=][ Q][′]




[′] s [/q][′]



0 [′] [and] [let]



z = Ψ [(][Q][′′] s [′′]




[′′] s [)][2]



s [)]

[′′] s (ψ(x)ψ(y)ψ(xy) [−][1] ).



Q [′′]



Then πp(z) ∈ sld(Z/pZ) is nonzero for every prime p|Q [′′] s



Then πp(z) ∈ sld(Z/pZ) is nonzero for every prime p|Q [′′] s [.] [Using] [(6)] [and] [(7),]

Lemma 5 shows that



C(d) [A][)][.][Γ][(][Q] s [′′][)][2] [⊃] [(][�]



( [�]



100d [2][{][g][(][ψ][(][x][)][ψ][(][y][)][ψ][(][xy][)][−][1][)][g][−][1] [:][ g] [∈] [A][}][)][.][Γ][(][Q][′′] s [)][2] [= Γ][Q][′′] s [.]



It follows from [12, Lemma 3.1 and Lemma 3.2] (see also [14]) that if A1, A2 ⊂ Γ
are sets with A1.Γpi+k = Γpi and A2.Γpj+k = Γpj, then we have



( [�]



2 [{][a][1][a][2][a] 1 [−][1][a][−] 2 [1] : a1 ∈ A1, a2 ∈ A2}).Γpi+j+k = Γpi+j .



Note that if a1 ∈ A1 and a2 ∈ A2, then πpi+j+k (a1a2a [−] 1 [1][a] 2 [−][1][)] [depends] [only] [on]

πpi+k (a1) and on πpj+k (a2). This implies that if B1, B2 ⊂ Γ are symmetric and
B1.Γ(Q′′ [)][2] [= Γ][Q][′′] [and] [B][2][.][Γ][(][Q][′′][)][j][+1] [= Γ][(][Q][′′][)][j] [for] [some] [j] [≥] [1] [then]



Note that if a1 ∈ A1 and a2 ∈ A2, then πpi+j+k (a1a2a [−] 1 [1]



′′s [)][2] [= Γ][Q][′′] s [and] [B][2][.][Γ][(][Q][′′] s [)][j][+1] [= Γ][(][Q][′′] s [)][j] [for] [some] [j] [≥] [1] [then]



( [�]



4 [B][1][.B][2][)][.][Γ][(][Q] s [′′][)][j][+2] [⊃] [Γ][(][Q][′′] s [)][j][+1] [.]



Iterating this we can get the proposition.



10


### 4 Primes with large exponents

In this section we prove Proposition 2 in the case, when the exponents of the
prime factors of Q are all greater than some fixed constant. Set



Ql =



p|Q�:mp>L



p [m][p],



where L is an integer whose value will be set later depending on ε, S and Q, but
it can be bounded by a constant depending on ε and S only. We prove


Proposition 6. Let S ⊂ Γ be symmetric, and assume that it generates a group
G which is Zariski-dense in SLd. Then for any ε2 - 0 and for 1 > c2 - c1 - 0
there is a δ2 - 0 such that the following hold. Let A ⊂ Γ be symmetric and let
Q and l be integers satisfying



χ [(][l][)]



2 log Q.



S [(][l][)][(][A][)][ > Q][−][δ][2] and l - δ2 [−][1]



Assume that there is an element x0 ∈ A with x0 ∈ ΓQ′ for some Q [′] |Q and
there is an integer q|Ql with q∥(x0 - 1), c1 < Ep(q) < c2 for p|q, and w(q) w(Ql) − c2 log Q.



Then



|πQl [( [�]



C(S,c1) [A][)][ ∩] [Γ][Q][′][]][|][ > Q][−][ε][2][−][2][c][2][d][2] [Q] l [d][2][−][1] .



Theorem B, as it is stated, is only useful to estimate Fourier coefficients
close to the origin, i.e. those with ∥b∥ < Q [1][/C] . However it implies the following
refined version of itself:


Lemma 7. Let S ⊂ Γ be symmetric and assume that it generates a group G < Γ
which acts a proximally and strongly irreducibly on R [d] . Assume further that
any finite index subgroup of G generates the same R-subalgebra of Matd(R) as
G.

Then there is a constant c0 depending only on S such that for any a, b ∈ Z [d]



we have
e(⟨ [ga]

        - q



q [, b][⟩][)][dχ][(] S [l][)]




[(] S [l][)][(][g][)][ ≪] [(][q/lcm][(][q, b][))][−][c][0][,]



if a is prime to q and l - C log q for some sufficiently large constant C.


Proof. We assume without loss of generality that b is prime to q. Denote by R
the R-subalgebra of Matd(R) generated by S. Since R is generated by integral
matrices, Λ = Matd(Z) ∩ R is a lattice in R. Denote by R [∗] the dual space of R
and by Λ [∗] the dual lattice, i.e. the set of functionals that take integral values
on Λ. For g ∈ R and ϕ ∈ R [∗], denote by (g, ϕ) the pairing between them.

For an element g ∈ R write lg and rg for the left and right multiplications
by g in R. Let

S [′] = {lg, rg|g ∈ S} ⊂ SL(Λ),


11


where SL(Λ) stands for those linear transformations of R with determinant 1
that preserves Λ. Denote by G [′] the subgroup of SL(R) generated by S [′] . If
γ = lg1 . . . lgk rh1 . . . rhm is a typical element of G [′] and h ∈ R, then we write


γ.h = g1 · · · gkhhm · · · h1.


We study the action of G [′] on R. First we show that the action is irreducible.
Assume that V is an invariant subspace, i.e. invariant under left and right
multiplications by elements of G. By the very definition, this means that V is an
ideal of the algebra R. Since R [d] is a simple R module, i.e. there is no subspace
of R [d] invariant under all elements of R, by Wedderburn’s theorem (see Lang [21,
Corollary XVII.3.5]), R is isomorphic to the endomorphism ring of a vectorspace
over a division algebra. Therefore R is simple (see Lang [21, Theorem XVII.5.5]),
and V is either {0} or R. Hence the action of G [′] is irreducible. Now we show
that it is actually strongly irreducible. Note that G [′] is naturally isomorphic to
the direct product G × G. Then for any finite index subgroup H [′] < G [′] there is
a finite index subgroup H < G such that H × H is contained in H [′] under the
above isomorphism. Since H generates the same R-algebra R as G, the same
proof shows that the action of H [′] is irreducible, too.

Next we show that G [′] acts proximally. Let g ∈ G be an element which
is proximal on R [d], and denote by λ the top eigenvalue, and by v and u [T] the
corresponding right and left eigenvectors with gv = λv and u [T] g = λu [T] . Now
consider the element γ = lgrg ∈ G [′] . It is easy to see that on Matd(R) it is
proximal, and vu [T] is an eigenvector corresponding to the top eigenvalue λ [2] . We
still need to show that vu [T] is in the algebra R. For this, note that the rows of
λ [−][k] g [k] tend to scalar multiples of u [T], and the columns tend to scalar multiples
of v. Hence limn→∞ λ [−][k] g [k] ∈ R is a scalar multiple of vu [T] proving the claim.

This shows that we can apply Theorem B for the action of G [′] on R and for
the measure ν = χS′ . We actually use it for G [′] acting on R [∗] . Denote by g [∗] the
adjoint of an element g ∈ G [′] acting on R [∗] . We have



e((γ.1, [ϕ]

- q



q [))][dχ] S [(][m][′] [)]



S [′] [(][γ][) =]



e((1, γ [∗] . [ϕ]

- q



q [))][dχ] S [(][m][′] [)]




[(] S [m][′] [)][(][γ][)][ ≪] [q][−][c][0][,]



where 1 is the unit element of R, and ϕ ∈ Λ [∗] is any functional prime to q,
i.e. ϕ/p ∈/ Λ [∗] for any prime p|q. By Theorem B, the failure of this inequality
would imply a good rational approximation of ϕ/q with denominator less than
q, a contradiction. By induction it is easy to show that the push-forward of
the measure χ [(] S [m][′] [)] under the map γ �→ γ.1 is χ [(] S [m][)] . We define the functional

ϕ ∈ Λ [∗] by (g, ϕ) = ⟨ga, b⟩, where a and b are the same as in the statement of
the lemma. Since a ad b are prime to q, so is ϕ. Then we get



e((γ.1, [ϕ]

- q



q [))][dχ] S [(][m][′] [)]



S [′] [(][γ][) =]



e(⟨ [ga]

- q



q [, b][⟩][)][dχ] S [(][m][)]



S (g)



proving the lemma.



12


Corollary 8. Let S ⊂ Γ be symmetric, and assume that it generates a group
G which is Zariski-dense in SLd. Then for any ε - 0 there is a δ - 0 such
that the following hold. Let A ⊂ Γ be symmetric and let Q and l be integers
satisfying



S [(][l][)][(][A][)][ > Q][−][δ] and l - δ [−][1] log Q.



χ [(][l][)]



Then for any integer q|Q and for any v0 ∈ sld(Z/qZ) such that p ∤ v0 for
any prime p|q, we have



|πq[ [�]



C(S) [{][gv][0][g][−][1] [:][ g] [∈] [A][}][]][|][ > Q][−][ε][q][d][2][−][1][.]



Proof. We apply Lemma 7 for the adjoint action of G on the Lie-algebra sld(R),
i.e. g ∈ G acts by x �→ gxg [−][1] . Denote by ν the push-forward of χ [(] S [l][)] via the

map g �→ πq(gv0g [−][1] ). Then Lemma 7 gives the following bound for the Fourier
coefficients of ν:

ν(b) ≪ (q/lcm(q, b)) [−][c][0] .

Denote by ν [[][C][]] the C-fold additive convolution of ν with itself. Then there is a

           
constant C = C(S) such that



ν(b) ≪ (q/lcm(q, b)) [−][c][0] .


additive convolution of ν




By Parseval




[2] 2 [≪] [q][−][d][2][+1][ �]

q0|q



(ν [[][C][]] )�(b) ≪ (q/lcm(q, b)) [−][d][2] .



∥ν [[][C][]] ∥ [2]



q [d][2][−][1]



0 [d][2][−][1] - q0 [−][2][d][2] ≪ q [−][d][2][+1] .



q0|q




[(] S [l][)][|][A] [(the] [normalized] [restriction] [of] [χ][(] S [l][)]



Let now µ be the push-forward of χ [(][l][)]



S S

to A) via the map g �→ πq(gv0g [−][1] ). Then µ(x) < Q [δ] ν(x) and hence µ [[][C][]] (x) <
Q [Cδ] ν [[][C][]] for any x ∈ sld(Z/qZ). The above bound for ν gives



∥µ [[][C][]] ∥ [2] 2 [≪] [Q][Cδ][q][−][d][2][+1][.]



Since



πq[ [�]



C(S) [{][gv][0][g][−][1] [:][ g] [∈] [A][}][]]



is the support of µ [[][C][]], the claim follows by Cauchy-Schwartz.



Lemma 9. Let X ⊂ sld(Z/qZ) be a set, and assume that |X| - q [d][2][−][1] /K for
some K - 2.



Then



|

[�]



d(d−1)/2 [[][X] [−] [X, X][ −] [X][]][| ≫] [q][d][2][−][1][/K] [3][d][(][d][−][1)][.]



Proof. Throughout the proof we assume that 2 ∤ q, the general case requires
trivial modifications only. Let p > 2 be a prime and for v ∈ sl2(Z) write



Am(v) = {(u1, u2) ∈ [sl2(Z/p [m] Z)] [2] |πpm (v) = [u1, u2]}.


First we show that if p [k] ∥v, then


|Am(v)| = p [3][m][+][k] + p [3][m][+][k][−][1]    - p [3][m][−][1]    - p [3][m][−][2] if k < m, and
|Am(0)| = p [4][m] + p [4][m][−][1] + p [4][m][−][2]    - p [3][m][−][1]    - p [3][m][−][2] .


13


This immediately implies the lemma for d = 2 even in a stronger form. We will
deduce the general case from this in the second half of the proof.

Assume that we have


πpm ([u1, u2]) = πpm (v) (9)


for some u1, u2, v ∈ sl2(Z). If p [l] ∥u1, then we must have p [l] |v and


πpm−l ([u1/p [l], u2]) = πpm−l (v/p [l] ). (10)


Moreover (10) is in fact equivalent to (9), hence we have


|Am(v) ∩{(u1, u2) ∈ [sl2(Z/p [m] Z)] [2] : p [l] ∥u1}|

= p [3][l] |Am−l(v/p [l] ) ∩{(u1, u2) ∈ [sl2(Z/p [m][−][l] Z)] [2] : p ∤ u1}|.


For this reason we first concentrate on


|Am(v) ∩{(u1, u2) ∈ [sl2(Z/p [m] Z)] [2] : p ∤ u1}|.


With the notation in the proof of Lemma 5, we write


v = a1E1,1 − a1E2,2 + a2E1,2 + a3E2,1,

u1 = x1E1,1 − x1E2,2 + x2E1,2 + x3E2,1 and
u2 = y1E1,1 − y1E2,2 + y2E1,2 + y3E2,1.


Then we are looking for the number of solutions of the system of equations


x2y3 − x3y2 = a1 (11)

2x1y2 − 2x2y1 = a2 (12)
2x3y1 − 2x1y3 = a3 (13)


in x1, x2, x3, y1, y2, y3 ∈ Z/p [m] Z with p ∤ (x1, x2, x3). Adding 2x1 times (11) and
x3 times (12) to x2 times (13), we get


2x1a1 + x3a2 + x2a3 = 0. (14)


On the other hand if (14) holds for some fixed p ∤ (x1, x2, x3), then we always
have p [m] solutions in (y1, y2, y3). Say if p ∤ x1, the solutions are y1 = t, y2 = (a2+
2x2t)/2x1 and y3 = (2x3t - a3)/2x1 for t ∈ Z/p [m] Z. A similar direct calculation
shows that (14) has p [2][m][+][k] solutions in x1, x2, x3, recall that p [k] ∥(a1, a2, a3). Out
of these solutions, (p [2] - 1)p [2][m][−][2+][k] satisfies p ∤ (x1, x2, x3) when k < m, and
(p [3] - 1)p [3][m][−][3] when m = k. Therefore when l ≤ k < m, we have


|Am(v) ∩{(u1, u2) ∈ [sl2(Z/p [m] Z)] [2] : p [l] ∥u1}| = p [3][m][+][k][−][l]   - p [3][m][−][2+][k][−][l],


and the claim follows by summing over 0 ≤ l ≤ k.

Now we show how to deduce the Lemma from the claim. For 1 ≤ i < j ≤ d,
denote by hi,j ⊂ sld(Z/qZ) the Lie-subalgebra spanned by Ei,i − Ej,j, Ei,j and


14


Ej,i. By the pigeon hole principle, for each i, j there is a coset a + hi,j such
that |X ∩ (a + hi,j)| - q [3] /K, hence |(X - X) ∩ (a + hi,j)| - q [3] /K. Write
Y = (X - X) ∩ hi,j, and for q0|q let


Yq0 = {v ∈ [Y, Y ] : q0|v but q0p ∤ v for p|q prime}.



Since

p|q0�prime



p + 1

≪ log q0,
p



we have



q [6] /K [2] < |Y | [2] < C



log(q0)q [3] q0|Yq0 |

�q0



for some constant C by the above claim and the Chinese Remainder Theorem.
Clearly |Yq0 | < (q/q0) [3], hence



C



q0>C� [′] K [2] log K



log(q0)q [3] q0|Yq0 | < q [6] /2K [2]



for some constant C [′] . This gives


q [6] /2K [2] < C




- [′] K [2]



log(q0)q [3] q0|Yq0 |



q0<C [′] K [2] log K



from where we get



q [3]

[Y, Y ] ≫

K [4] log [2] K [.]



Since sld(Z/qZ) = h1,2 + . . . + hd−1,d, the lemma follows.


Proof of Proposition 6. Recall the identities (6)–(8). Apply Corollary 8 for
v0 := Ψ [q] q [2] [(][x][0][),] [and] [write]



B0 :=

from the [�]



C [{][gx][0][g][−][1] [:][ g] [∈] [A][}][,]



where C is the constant from the corollary. Then B0 ⊂ ( [�]

|π 2 (B0)| > Q [−][ε] q [d][2][−][1] . Define recursively



where C is the constant from the corollary. Then B0 ⊂ ( 3C [A][)][ ∩] [Γ][qQ][′] [and]

|πq2 (B0)| > Q [−][ε] q [d][2][−][1] . Define recursively



Bi =

Γ i+1 [�] ′



d(d−1)/2 [{][xyx][−][1][y][−][1] [:][ x][ ∈] [B][0][.][ �][B][0][, y] [∈] [B][i][−][1][.][ �][B][i][−][1][}][.]


and we get



Then Bi ⊂ Γqi+1Q′ and we get



|πqi+2 (Bi)| > Q [−][(3][d][(][d][−][1))][i][ε] q [d][2][−][1],


if we use Lemma 9 inductively. Note that



B0.B1 . . . B⌈1/c1⌉ ⊂ ( [�] C(S,c1) [A][)][ ∩] [Γ][Q][′]


15


and



�i



|πq⌈1/c1⌉ (B0.B1 . . . B⌈1/c1⌉)| > (



Q [−][(2][d][(][d][−][1))][i][ε] )|Γq/Γq⌈1/c1⌉ |.



i



The assumptions on q imply



�i

�i



|πQl (B0.B1 . . . B⌈1/c1⌉)| - (



i



Q [−][(2][d][(][d][−][1))][i][ε] )|(ΓQl Γq⌈1/c1⌉ )/ΓQl| [−][1] |Γq/ΓQl|


Q [−][(2][d][(][d][−][1))][i][ε] )Q [−][2][c][2][d][2] Ql [d][2][−][1]




- (



i



and this proves the proposition if we made the choice ε = ε2/ i≤⌈1/c1⌉ [(2][d][(][d][ −]

1)) [i] .

[�]

### 5 Proof of Proposition 2



Let ε, Q, l, and A be as in the proposition. Similarly to the proof of Theorem 1
(see (3)) we can show that there is a positive constant c3 - 0 depending on S,
such that χ [(][l][)][(Γ][q][)] [<] [q][−][c][3] [for] [every] [q][|][Q][.] [In] [the] [course] [of] [the] [proof] [we] [will] [use]



such that χS [(][l][)][(Γ][q][)] [<] [q][−][c][3] [for] [every] [q][|][Q][.] [In] [the] [course] [of] [the] [proof] [we] [will] [use]

several parameters ε1, ε2, c1, c2, L, and L [′] that depend on each other and on S, ε
and Q in a complicated way. We emphasize the crucial property that although
the parameters depend on Q, they can be bounded by constants depending
only on S and ε. We give now the definition of the parameters, but the reader
may want to skip to the next paragraph and refer to the definitions when the
parameters are used. First we define a sequence for each parameter recursively.
Set L [(0)] = 1, and once L [(][i][)] is defined for some i ≥ 0, we proceed as follows:
Let ε [(][i][+1)] = ε/4L [(][i][)] d [2] and pick c [(][i][+1)] < ε/8d [2] in such a way that Proposition 3



Let ε [(] 1 [i][+1)] = ε/4L [(][i][)] d [2] and pick c [(] 2 [i][+1)] < ε/8d [2] in such a way that Proposition 3

holds with δ1 = 2c [(] 2 [i][+1)] d [2] and ε [(] 1 [i][+1)] . Now set c [(] 1 [i][+1)] = (c [(] 2 [i][+1)] ) [2] c3/d [2], L [(][i][+1)] =




[(] 1 [i][+1)] = ε/4L [(][i][)] d [2] and pick c [(] 2 [i][+1)]




[(] 1 [i][+1)] = (c [(] 2 [i][+1)]



holds with δ1 = 2c [(] 2 [i][+1)] d [2] and ε [(] 1 [i][+1)] . Now set c [(] 1 [i][+1)] = (c [(] 2 [i][+1)] ) [2] c3/d [2], L [(][i][+1)] =

⌈1/c [(][i][+1)] ⌉. Now if




[(] 2 [i][+1)] d [2] and ε [(] 1 [i][+1)]




[(] 1 [i][+1)] . Now set c [(] 1 [i][+1)]



1 ⌉. Now if p|Q:L [(][i][+1)] 


p [m][p] < Q [ε/][4][d][2]



p|Q:L [(][i][+1)] >mp>L [(][i][)]



then we stop and set ε1 = ε [(] 1 [i][+1)]




[(] 1 [i][+1)], c1 = c [(] 1 [i][+1)]




[(] 1 [i][+1)], ε2 = ε/4, c2 = c [(] 2 [i][+1)]



then we stop and set ε1 = ε1, c1 = c1, ε2 = ε/4, c2 = c2, L = L [(][i][+1)],

and L [′] = L [(][i][)] . Otherwise we continue with computing the next iterate of all
parameters. Note that this process always ends in at most 4d [2] /ε steps, so the
constants are bounded independently of Q. We also assume that δ is sufficiently
small and Q is sufficiently large depending on all these parameters. Recall that



p|Q�:mp>L



p [m][p],



Qs =



p|Q�:mp≤L



p and Ql =



First choose an integer q1|Ql such that c1 < Ep(q1) < 2c1, which is possible,
since L > c [−] 1 [1][,] [and] [set] [A][1] [= (][A.A][)][ ∩] [Γ][q] 1 [.] [If] [δ] [is] [sufficiently] [small,] [we] [have]



S [(][l][)][(][A][1][)][ > q] 1 [−][d][2]



χ [(][l][)]



1 [−][d][2] - Q [−][2][c][1][d][2] .



16


Next, we take an element g1 ∈ A1 such that g1 ∈/ Γq for any q - Q [c] 2 [2]



Next, we take an element g1 ∈ A1 such that g1 ∈/ Γq for any q - Q [c] 2. This

is possible, since χ [(][l][)][(Γ][q][)] [<] [q][−][c][3] [and] [the] [number] [of] [q][’s] [we] [need] [to] [consider]



is possible, since χS [(][l][)][(Γ][q][)] [<] [q][−][c][3] [and] [the] [number] [of] [q][’s] [we] [need] [to] [consider]

is at most Q [c] 2 [2][c][3] (if Q is large enough) and we chose our parameters in such a



is at most Q [c] 2 [2][c][3] (if Q is large enough) and we chose our parameters in such a

way that 2c1d [2] = 2c [2] 2 [c][3][.] [This] [shows] [that] [there] [is] [an] [integer] [q][|][Q][l] [with] [w][(][q][)] [>]



way that 2c1d [2] = 2c [2] 2 [c][3][.] [This] [shows] [that] [there] [is] [an] [integer] [q][|][Q][l] [with] [w][(][q][)] [>]

w(Ql) − c2 log Q and c1 < Ep(q) < c2 for p|q, and q∥(g1 − 1). This element g1
will be used in the construction of x0 to be used when we apply Proposition 6
below.

Before that, similarly as above, we choose an integer q2|Ql such that c2 <
Ep(q2) < 2c2 and set A2 = (A.A) ∩ Γq2 . Note that χ [(] S [l][)][(][A][2][)] [>] [Q][−][2][c][2][d][2][.] [We]

apply Proposition 3 for the set A2, and we get that



Before that, similarly as above, we choose an integer q2|Ql such that c2 <
Ep(q2) < 2c2 and set A2 = (A.A) ∩ Γq2 . Note that χ [(] S [l][)][(][A][2][)] [>] [Q][−][2][c][2][d][2][.] [We]



( [�]



C(d,L) [A][2][)][.][Γ][Q] s [L] [⊃] [Γ][q] 0 [L]



0



for some q0 < Q [ε][1] . This implies



|πQ/Ql ( [�]



C(d,L) [A][2][)][|] - (

p�|q0



p [m][p] ) [−][d][2] |Γ/ΓQ/Ql|



since our choice ε1 = ε/4L [′] d [2] and



L>m�




- Q [−][ε/][4] Q [−][L][′][ε][1][d][2] |Γ/ΓQ/Ql |

= Q [−][ε/][2] |Γ/ΓQ/Ql| (15)


p [m][p] < Q [ε/][4][d][2] .



p|Q:L>mp>L [′]



Choose



2C(d,L) [A][2][)][ ∩] [Γ][q][2]



with πQLs [/q] 0 [L] [(][g][2][)] [=] [π][Q][L] s [/q] 0 [L] [(][g][1][),] [and] [take] [x][0] [=] [g][1][g] 2 [−][1][.] [Recall] [that] [q][∥][(][g][1] [−] [1)]

with c1 < Ep(q) < c2 for p|q and g2 ∈ Γq2 with Ep(q2) - c2 for p|Ql, hence
q∥(x0 - 1). We also have x0 ∈ ΓQ [′] with Q [′] = Q [L] s [/q] 0 [L][.] Now we can apply



0 [L] [(][g][2][)] [=] [π][Q][L] s [/q] 0 [L]



g2 ∈ ( [�]



with πQLs [/q] 0 [L]



q∥(x0 - 1). We also have x0 ∈ ΓQ [′] with Q = Qs [/q] 0 [.] Now we can apply

Proposition 6 for A ∪{x0, x [−] 0 [1][}][.] [Set]



0 [}][.] [Set]




[L] s [/q] 0 [L]



B = ( [�]



C(S,c1,L) [A][)][ ∩] [Γ] Q [L] s [/q] 0 [L]



0 [L] [.]



Proposition 6 implies that |πQl(B)| - Q [−][ε][2][−][2][c][2][d][2] Q [d] l [2][−][1]



Proposition 6 implies that |πQl(B)| - Q [−][ε][2][−][2][c][2][d] Ql, if δ is small enough.

Combine this with (15) and we finally get



|πQ[ [�]



C(S,ε) [A][]][|][ >][ |][π][Q] l [(][B][)][| · |][π][Q/Q] l [[][�]



C(d,L) [A][]][|][ > Q][−][ε/][2][−][ε][2][−][2][c][2][d][2][|][Γ][/][Γ][Q][|][.]



By (5) this implies the proposition, since ε2 < ε/4 and c2 < ε/8d [2] and |πQ(A)| <
|Γ/ΓQ| [1][−][ε] .


### References


[1] N. Alon, Eigenvalues and expanders, Combinatorica 6 No. 2. (1986), 83–96.


17


[2] N. Alon and V. D. Milman, λ1, isoperimetric inequalities for graphs, and

superconcentrators, J. Combin. Theory Ser. B, 38 No. 1. (1985), 73–88.


[3] J. Bourgain, A. Furman, E. Lindenstrauss, S. Moses, Stationary measures and equidistribution for orbits of nonabelian semigroups on the torus, preprint available online:
http://www.math.princeton.edu/∼elonl/Publications/BFLM1.PDF


[4] J. Bourgain and A. Gamburd, Uniform expansion bounds for Cayley graphs

of SL2(Fp), Ann. of Math. 167 (2008), 625–642.


[5] J. Bourgain and A. Gamburd, Expansion and random walks in
SLd(Z/p [n] Z):I, J. Eur. Math. Soc. 10 (2008), 987–1011.


[6] J. Bourgain and A. Gamburd, Expansion and random walks in
SLd(Z/p [n] Z):II. With an appendix by J. Bourgain, J. Eur. Math. Soc. 11
No. 5. (2009), 1057–1103.


[7] J. Bourgain, A. Gamburd and P. Sarnak, Affine linear sieve, expanders,

and sum-product, Invent. Math. 179 No. 3. (2010), 559–644.


[8] E. Breuillard, A. Gamburd, Strong uniform expansion in SL(2, p), preprint

available online: http://arxiv.org/abs/0911.3022


[9] E. Breuillard, B. Green and T. Tao, Approximate subgroups of linear groups,

preprint available online: http://arxiv.org/abs/1005.1881


[10] E. Breuillard, B. Green and T. Tao, Suzuki groups as expanders, preprint

available online: http://arxiv.org/abs/1005.0782


[11] E. Breuillard, B. Green and T. Tao, Expansion in simple groups of Lie type,

in preparation


[12] O. Dinai, Poly-log diameter bounds for some families of finite groups. Proc.

Amer. Math. Soc. 134 No. 11. (2006), 3137–3142.


[13] J. Dodziuk, Difference equations, isoperimetric inequality and transience of

certain random walks, Trans. Amer. Math. Soc. 284 No. 2. (1984), 787–794.


[14] A. Gamburd, M. Shahshahani, Uniform diameter bounds for some families

of Cayley graphs. Int. Math. Res. Not. No. 71. (2004), 3813–3824.


[15] W. T. Gowers, Quasirandom Groups, Combin. Probab. Comput. 17 (2008),

363–387.


[16] H. A. Helfgott, Growth and generation in SL2(Z/pZ), Ann. of Math. 167

(2008), 601–623.


[17] H. A. Helfgott, Growth in SL3(Z/pZ), preprint, available at
http://arxiv.org/abs/0807.2027


18


[18] M. E. Harris and C. Hering, On the smallest degrees of projective represen
tations of the groups PSL(n, q), Canad. J. Math. 23 (1971) 90–102.


[19] S. Hoory, N. Linial and A. Widgerson, Expander graphs and their applica
tions, Bull. Amer. Math. Soc., 43 No. 4 (2006), 439–561.


[20] H. Kesten, Symmetric random walks on groups, Trans. Amer. Math. Soc.,

92 (1959), 336–354.


[21] S. Lang, Algebra, Graduate texts in mathematics, 211 Springer-Verlag,

New York, 2002.


[22] D. D. Long, A. Lubotzky and A. W. Reid, Heegaard genus and property τ

for hyperbolic 3-manifolds, J. Topol., 1 (2008), 152–158.


[23] N. Nikolov and L. Pyber, Product decompositions of quasirandom groups and a Jordan type theorem, preprint, available at
http://arxiv.org/abs/math/0703343


[24] L. Pyber, E. Szab´o, Growth in finite simple groups of Lie type of bounded

rank, preprint available online: http://arxiv.org/abs/1005.1858


[25] A. Salehi Golsefidy and P. P. Varj´u, Expansion in perfect groups, in prepa
ration


[26] P. Sarnak and X. X. Xue, Bounds for multiplicities of automorphic repre
sentations, Duke Math. J., 64 no. 1, (1991), 207–227.


[27] J. Tits, Free subgroups in linear groups, J. Algebra, 20 (1972), 250–270.


[28] P. P. Varj´u, Expansion in SLd(OK /I), I square-free, preprint available

online: http://arxiv.org/abs/1001.3664


J. Bourgain
School of Mathematics, Institute for Advanced Study, Princeton, NJ 08540, USA

e-mail address: bourgain@math.ias.edu


P. P. Varj´u
Department of Mathematics, Princeton University, Princeton,
NJ 08544, USA and

Analysis and Stochastics Research Group of the Hungarian Academy
of Sciences, University of Szeged, Szeged, Hungary

e-mail address: pvarju@princeton.edu


19


