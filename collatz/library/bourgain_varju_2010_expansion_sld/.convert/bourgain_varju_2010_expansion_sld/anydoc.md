## Expansion in SLd(Z/qZ), q arbitrary

#### Jean Bourgain and P´eter P. Varj´u October 10, 2018

Abstract

Let S be a fixed finite symmetric subset of SLd(Z), and assume that it generates a Zariski-dense subgroup G. We show that the Cayley graphs of πq(G) with respect to the generating set πq(S) form a family of expanders, where πq is the projection map Z → Z/qZ.

### 1 Introduction

Let G be a graph, and for a set of vertices X ⊂ V (G), denote by ∂X the set of edges that connect a vertex in X to one in V (G)\X. Define

|∂X | c(G) = min, X ⊂V (G), |X |≤|V (G)|/2 |X |

where |X | denotes the cardinality of the set X. A family of graphs is called a family of expanders, if c(G) is bounded away from zero for graphs G that belong to the family. Expanders have a wide range of applications in computer science (see e.g. Hoory, Linial and Widgerson [19] for a recent survey on expanders) and recently they found remarkable applications in pure mathematics as well (see Bourgain, Gamburd and Sarnak [7] and Long, Lubotzky and Reid [22]). For further motivation, we refer to these papers. Let G be a group and let S ⊂ G be a symmetric (i.e. closed for taking inverses) set of generators. The Cayley graph G(G,S) of G with respect to the

# arXiv:1006.3365v1 [math.GR] 17 Jun 2010

generating set S is defined to be the graph whose vertex set is G, and in which two vertices x,y ∈ G are connected exactly if y ∈ Sx. Let q be a positive integer, and denote by πq:Z→Z/qZ the residue map. πqinduces maps in a natural way in various contexts, we always denote these maps by πq. Consider a fixed symmetric S ⊂ SLd(Z) and assume that it generates a group G which is Zariski-dense in SLd. The purpose of this paper is to show that for any such fixed set S and for q running through the integers, the family of Cayley graphs G(SLd(Z/qZ),πq(S)) is an expander family. More precisely we prove

Theorem 1. Let S ⊂ SLd(Z) be finite and symmetric. Assume that S generates a subgroup G < SLd(Z) which is Zariski dense in SLd.

Then G(πq(G),πq(S)) form a family of expanders, when S is fixed and q runs through the integers. Moreover, there is an integer q₀ such that πq(G) = SLd(Z/qZ) if q is prime to q₀.

We remark that if G is not Zariski dense, then πq(S) does not generate SLd(Z/qZ) for any q. Several papers are devoted to the study of this problem, see [4]–[7], [28], each obtaining the above statement in some special cases. More precisely, [4] established the case when d = 2 and q is prime, [5]–[6] deals with moduli q = p m the powers of fixed prime p, and [7] settled the case when d = 2 and q is square-free. In [28] the statement was proved for any d when q restricted to the set of square-free integers under the assumption that there is a δ > 0 depending on d such that for any prime p and for any generating set A ⊂ SLd(Z/pZ), we have

|A.A.A| ≥ min{|A| 1+δ ,SLd(Z/pZ)}. (1)

Here, and everywhere in this paper we write A.B for the set of all products gh where g ∈ A and h ∈ B. Helfgott proved (1) first for d = 2 [16, Key Proposition] and later for d = 3 [17, Main Theorem]. Very recently Breuillard, Green and Tao; and Pyber and Szab´o obtained this result in great generality, in particular for arbitrary d. For further details we refer to the papers [9] and [24]. Therefore combining the result of [9] or [24] with [28], we now have unconditionally the following

Theorem A (Breuillard-Green-Tao;Pyber-Szab´o;Varj´u). Let S ⊂ SLd(Z) be finite and symmetric. Assume that S generates a subgroup G < SLd(Z) which is Zariski dense in SLd. Then there is an integer q₀ such that G(SLd(Z/qZ),πq(S)) form a family of expanders when S is fixed and q ranges over square-free integers prime to q₀.

We are going to use the above theorem as a black box in our proof as well as the following result. Consider a group G < SLd(R). We say that it is strongly irreducible, if any subspace of R d which is invariant under some finite index subgroup of G is either of dimension 0 or d. We say that G is proximal if there is an element g ∈ G with a unique eigenvalue of maximal modulus, and this eigenvalue is of multiplicity one. If G < SLd(Z), then we can study its action on the torus R d /Z d. Bourgain, Furman, Lindenstrauss and Moses [3] proved a strong quantitative estimate about the equidistribution of orbits of this action.

Theorem B (Bourgain, Furman, Lindenstrauss, Moses). Let G < SLd(Z) be strongly irreducible and proximal, and let ν be a probability measure supported on a finite set of generators of G. Then for any 0 < λ < λ₁(ν) there is a constant C = C(ν,λ) so that if for some a ∈ R d /Z d and b ∈ Z d \{0}, we have ∫ e(〈ga,b〉)dν

(l)
(g) > t > 0, with l > C log(2‖b‖/t),
g then a admits a rational approximation

‖a − p/q‖ < e −λl with |q| < (2‖b‖/t) C.

Here ν

(l) denotes the l-fold convolution of the measure ν, and e(x) is the
usual shorthand for the function e 2πix. We point out that our argument is independent of the papers [5]–[6], hence we give an alternative proof for the case when the moduli q = p m are the powers of a fixed prime. We also remark that in a subsequent paper of Salehi Golsefidy and the second author [25], Theorem A will be generalized to the case when G is not Zariski dense, but the connected component of its Zariski closure is perfect. The only difficulty which prevents us from relaxing the requirement of Zariski density in Theorem 1 is that the adjoint representation, for which we apply Theorem B, is neither irreducible nor proximal in general. It is an open problem if the Cayley graphs of SLn(Z/qZ) form an expander family when the generators are arbitrary, not necessarily the projections of a fixed subset of SLn(Z). A partial result in this direction is given in [8]. Expanding properties of groups of Lie type with respect to random generators are studied in [10]–[11].

### 2 Notation and outline of the proof

We introduce some notation that will be used throughout the paper. We use Vinogradov’s notation x ≪ y as a shorthand for |x| < Cy with some constant

C. Let G be a discrete group. The unit element of any multiplicatively written group is denoted by 1. For given subsets A and B, we denote their product-set by
A.B = {gh g ∈ A,h ∈ B},
∏ ˜ for while the k-fold iterated product-set of A is denoted bykA. We write A the set of inverses of all elements of A. We say that A is symmetric if A = A˜. The number of elements of a set A is denoted by |A|. The index of a subgroup H of G is denoted by [G : H]. Occasionally (especially when a ring structure is present) we write groups additively, then we write

A + B = {g + h g ∈ A,h ∈ B} ∑ for the sum-set of A and B,kA for the k-fold iterated sum-set of A and 0 for the unit element. If µ and ν are complex valued functions on G, we define their convolution by ∑ (µ ∗ ν)(g) = µ(gh −1 )ν(h), h∈G and we define µ˜ by the formula

µ˜(g) = µ(g −1 ).

We write µ

(k) for the k-fold convolution of µ with itself. As measures and
functions are essentially the same on discrete sets, we use these notions inter- changeably, we will also use the notation ∑ µ(A) = µ(g). g∈A

A probability measure is a nonnegative measure with total mass 1. Finally, the normalized counting measure on a finite set A is the probability measure

|A ∩ B | χA(B) =. |A|

We write Γ = SLd(Z) and denote by Γqthe kernel of πq: SLd(Z) → SLd(Z/qZ) The proof of Theorem 1 follows the same lines as in any of the papers [4]– [7], [28]. This approach goes back to Sarnak and Xue [26]; and Bourgain and Gamburd [4]. The new ingredient is the following

Proposition 2. Let S ⊂ Γ be symmetric, and assume that it generates a group G which is Zariski-dense in SLd. Then for any ε > 0 there is a δ > 0 such that the following hold. If A ⊂ Γ is symmetric and Q and l are integers satisfying

(l) −δ −1 1−ε
χS(A) > Q, l > δ log Q and |πQ(A)| < |Γ/ΓQ|, (2)

then |A.A.A| > |A| 1+δ.

For the reader’s convenience we include an outline how Proposition 2 implies Theorem 1. More details can be found in any of the papers [4]–[7], [28], in particular see sections 3.1 and 5 in [28]. One ingredient is [28, Lemma 15] that we recall now, because it will be also used later. It is based on the non- commutative version of the Balog–Szemer´edi–Gowers theorem, and is essentially contained in [4].

Lemma C (Bourgain, Gamburd). Let µ and ν be two probability measures on an arbitrary group G and let K > 2 be a number. If

1/2 1/2 ‖µ‖2‖ν‖2 ‖µ ∗ ν‖2> K

then there is a symmetric set S ⊂ G with

1 KR 2 ≪ |S| ≪ 2, KR‖µ‖2‖µ‖2 ∏ |3S| ≪ KR|S| and

1 min (µ˜ ∗ µ) (g) ≫ R, g∈S K |S|

where R and the implied constants are absolute.

Proof of Theorem 1. First we note that by the Tits alternative [27, Theorem 3], there is a free subgroup G ′ < G that is Zariski dense in SLd. In light of [19, Claim 11.19], it is enough to prove the theorem for any set of generators of G ′, in particular we can assume that S generates a free group.

Denote by T = Tqthe convolution operator by χπq(S)in the regular repre- sentation of Γ/Γq. I.e. we write T (µ) = χπq(S)∗ µ for µ ∈ l²(Γ/Γq). We will show that there are constants c < 1 and C ≥ 1 independent of q such that T has at most C eigenvalues larger than c. If µ ∈ l²(Γ/Γq) is constant on cosets of G/(G ∩ Γq), then T (µ) = µ, hence [Γ/Γq: G/(G ∩ Γq)] < C. Consider Γ/Γq1···qk for such relatively prime integers qifor which [Γ/Γqi: G/(G ∩ Γqi)] > 1. Our claim implies k < C, so if q₀ is the product of a maximal family of such qi, then πq(S) indeed generates Γ/Γqwhen q is prime to q₀. Moreover, consider the subspace l₀ 2 (G/(G ∩ Γq)) ⊂ l²(Γ/Γq), i.e. the space of functions supported on G/(G ∩ Γq) with integral 0. This space is invariant for T and by a result of Dodziuk [13]; Alon [1]; and Alon and Milman [2] (see also [19, Theorem 2.4]) G(G/(G ∩ Γq),πq(S)) is a family of expanders if and only if we have λ < c < 1 for all eigenvalues of T on l₀ 2 (G/(G ∩ Γq)) ⊂ l²(Γ/Γq) for some constant c in- dependent of q. This follow from our claim, since all eigenvalues of Tq1is an eigenvalue of Tq2when q₁|q₂, and the second eigenvalue of a connected graph is less than 1. Consider an eigenvalue λ of T, and let µ be a corresponding eigenfunction. Consider the irreducible representations of Γ/Γq; these are subspaces of l²(Γ/Γq) invariant under T. We can assume that the irreducible representation ρ that contains µ is faithful, otherwise we can consider the quotient by the kernel, and we can replace q by a smaller integer. By [5, Lemma 7.1] any faithful represen- tation of SL₂(Z/qZ) is of dimension at least q/3. Considering the restriction of a faithful representation of Γ/Γqto an appropriate subgroup isomorphic to SL₂(Z/qZ), we can get the same bound. This in turn implies that the multiplic- ity of λ in T is at least q/3, since the regular representation l²(Γ/Γq) contains dim(ρ) irreducible components isomorphic to ρ. Using this bound for the multiplicity, we can bound λ (2l) by computing the trace of T 2l in the standard basis:

2l32l3(l) 2 λ ≤ Tr(T) = |Γ/Γq|‖πq[χS]‖2, q q

where ‖ · ‖2denotes the l² norm over the finite set Γ/Γq. This proves the theorem, if we can show that

(l) −1/2+1/10d²
‖πq[χS]‖2≪ |Γ/Γq|

for some l ≪ log q. For this, we first note that there is an integer ∏ l₀ ≥ c₀ log q (if q is large enough) such that all entries of all elements of ∏2l0 S is less then

q. Then for g ∈
2l0 S, πq(g) = 1 implies g = 1. By Kesten’s bound [20] we get

()l 0 (2l0)4|S| − 4 πq[χ S](1) ≤ 2

. (3)
|S|

This in turn implies (2l₀) ε ‖πq[χ S]‖2≪ |Γ/Γq|

for some ε > 0 depending on c₀ and |S|. Next we claim that there is a δ = δ(ε) > 0 such that if

(2l) −1/2+1/10d² ‖πq[χ S]‖2> |Γ/Γq|,

with l > δ −1 log q then

(4l) (2l) 1+δ ‖πq[χ S]‖2< ‖πq[χ S]‖2. (4)

Applying this repeatedly we can get the theorem. Assume to the contrary that (4) does not hold. Then using Lemma C, we get that there is a symmetric set A ⊂ Γ with

(4l) −δ₂ 1−1/10d² χ S

(A) > q and |πq(A)| < |Γ/Γq|
and |A.A.A| < |A| 1+δ2, where we can make δ₂ arbitrarily small if the δ for which

(4) does not hold is small enough. This contradicts to Proposition 2. The rest of the paper is devoted to the proof of Proposition 2. From now on S, A, Q, l, and ε will be fixed and we assume that they satisfy the hypothesis of the proposition. We also assume that δ is sufficiently small, and it will depend on S and ε. We aim to prove that
|πQ(A.A...A)| ≥ |Γ/ΓQ| 1−ε/2,

where the number of factors in the product set A.A...A is bounded by a con- stant depending on S and ε. This proves the proposition, since by [16, Lemma

2.2] we have
∏ ( |A.A.A|

)l−2
|lA| < |A| |A|. (5)

There are some key properties of the groups Γ/ΓQ that we will use in several places in the paper. These were also exploited in the papers [4], [5], [12] and [14]. For on integer q, denote by sld(Z/qZ) the d × d matrices with trace 0 and entries in Z/qZ, and we write [u,v] = uv − vu for the Lie-bracket of u,v ∈ sld(Z/qZ). For g ∈ Γ and integers q₁|q₂, write () q 2 g − 1 Ψq 1

(g) = πq2/q1.
q₁

It is an easy calculation to check that if q₂|q₁ 2, then

Ψ q q 2 1 : Γq1/Γq2→ sld(Z/(q₂/q₁)Z)

is a bijection and satisfies the following identities:

Ψ q q 2 1 (xy) = Ψ q q 2 1

(x) + Ψ q q 2 1
(y), (6)
Ψ q q 2 1 (gxg −1 ) = πq2/q1(g)Ψ q q 2 1

(x)πq2/q1(g −1
), (7)

for integers q₁|q₂|q₁ 2, x,y ∈ Γq1and g ∈ Γ, furthermore

Ψ q q 1 1 q q 2 2 q 3 (xyx −1 y −1 ) = [Ψ q q 1 1 q 3

(x), Ψ q q 2 2 q 3
(y)], (8)
for integers q₁,q₂,q₃ with q₃|q₁ and q₃|q₂ and for x ∈ Γq1and y ∈ Γq2. We introduce some further notation that will be used henceforth. Write ∏ Q = p mp

p|Q

for the factorization of Q. If q|Q and p|q is a prime, we write

m ∑ Ep(q) = max m and w(q) = mplog p. m:p |q mp p|q

Intuitively, w(q) measures, ”how large piece” of Q we can recover from q by taking a sufficiently high power of it. Finally if a is an integer, or more generally a vector or matrix with integral entries, then we write q‖a if q|a and pq ∤ a for any prime p|q.

### 3 Primes with small exponents

In this section we prove Proposition 2 in the case, when the exponents of the prime factors of Q are bounded. Set ∏ Qs= p, p|Q:mp≤L

where L is an integer whose value will be set later depending on ε,S and Q, but it can be bounded by a constant depending on ε and S only. We prove

Proposition 3. Let S ⊂ Γ be symmetric, and assume that it generates a group G which is Zariski-dense in SLd. Then for any ε₁ > 0 there is a δ₁ > 0 such that the following hold. If A ⊂ Γ is symmetric and Q and l are sufficiently large integers satisfying

(l) −δ₁ −1
χ S

(A) > Q and l > δ₁ log Q
then there is an integer q₀ < Q ε 1such that

∏ (C(d,L)A).ΓQL s ⊃ Γq 0 L

##### holds for any integer L.

In this section we assume that any prime divisor of Qsis larger than a sufficiently large constant. The general case follow from this, if we make q₀ bigger. This proposition can be quite easily deduced from Theorem A, but we also need two Lemmata about the groups Γ/Γp2.

Lemma 4. Let p be a prime, ψ : Γ/Γp→ Γ/Γp2 be any function such that πp◦ ψ = Id. Choose two elements x,y ∈ Γ/Γpat random independently with uniform distribution. Then the probability of ψ(xy) = ψ(x)ψ(y) is less than p −c

for some absolute constant c > 0.

Proof. Assume that the Lemma fails for some c > 0. We will get a contradiction if c is small enough. Denote by ν the push-forward of χΓ/Γpby ψ. Then ν ∗ ν(supp ν) ≥ p −c. Hence

‖ν ∗ ν‖2> p −c |Γ/Γp| −1/2 = p −c ‖ν‖2.

By Lemma C, there is a symmetric S ⊂ Γ/Γp2 such that |S| < p Rc |Γ/Γp|, ν˜∗ ν(S) > p −Rc and |S.S.S| < p Rc |S|. Since πp(ν˜∗ ν) is the normalized counting measure on Γ/Γp, we get |πp(S)| > p −Rc |Γ/Γp|. Any nontrivial representation of Γ/Γpis of dimension at least p/3, hence by a theorem of Gowers (see also [23, Corollary 1]) we have πp(S.S.S) = Γ/Γp. Since there is no subgroup of Γ ∏ /Γp2 which is isomorphic to Γ/Γp, there is an element x₀ ∈ ( 9

S) ∩ Γp\Γp2. The
p² stabilizer of Ψp(x₀) in Γ/Γpacting by conjugation on sld(Z/pZ) is a proper subgroup, hence is of index at least p/3. This shows using (7) that ∏ −1 |(15S) ∩ Γp| ≥ |{gx₀g : g ∈ S.S.S}| > p/3 ∏ and |18S| > p|Γ/Γp|/3. If c is sufficiently small, then in light of (5), this contradicts to |S.S.S| < p Rc |S| and |S| < p Rc |Γ/Γp|.

Some ideas of the proof of the following lemma is taken from [12].

Lemma 5. Let p be a prime which is larger than a constant depending on d, and let x ∈ sld(Z/pZ) be nonzero. Then ∑ −1 −1 100d2 {gxg, −gxg : g ∈ Γ/Γp} = sld(Z/pZ).

Proof. In this proof we use some special notation that we do not need elsewhere. We write Fp= Z/pZ. If x is a d × d matrix, we write x(i,j) for its (i,j)’th entry, and we write diag(x) for the vector formed from the diagonal elements of

x. If α₁,...αd∈ Fp, then we write diag(α₁,...,αd) for diagonal d × d matrix containing α₁,...,αdin the diagonal. We write
{...} = {gxg −1, −gxg −1 : g ∈ Γ/Γp} ∑ Note thatk{...} is closed under conjugation by elements of Γ/Γpfor any k. Finally, we write Ei,jfor the matrix whose (i,j)’th entry is 1 and the rest is 0. Note that {Ei,j: i 6= j} ∪ {Ei,i− Ei+1,i+1: 1 ≤ i < d}

is a basis for sld(Fp). Replacing x by a conjugate if necessary, we can assume that x(1, 2) 6= 0. We show that ∑ 100 {...} ⊃ Fp· E1,2.

Let ∑ x₁ = g₁xg₁ −1 − g₁ −1 xg₁ ∈ 2 {...},

for g₁ = diag(λ −d+1 ,λ,λ,...,λ) with any λ d 6= ±1. Then x₁(1, 2) 6= 1 and x(i,j) = 0 if i 6= 1 or j 6= 1 or i = j = 1. Next, take

−1 ∑ x₂ = g₂x₁g₂ + x₁ ∈ 4 {...},

where g₂ = diag(−1, −1, 1, 1,..., 1). Then x₂ = a₁E1,2+ a₂E2,1with a₁ 6= 0. Choose elements λ₃,λ₄,λ₅ ∈ Fpsuch that λ − 3 2+λ − 4 2+λ − 5 2= 0 but λ²3+λ²4+λ²56=

0. Define g₃,g₄,g₅ by gi= diag(λi,λ
− i 1, 1, 1..., 1) and set −1 −1 −1 ∑ x₃ = g₃x₂g₃ + g₄x₂g₄ + g₅x₂g₅ ∈12{...}.

Then x₃ = a₃E1,2for some a₃ ∈ E1,2. Now consider an arbitrary a ∈ Fpand let λ₆,λ₇,λ₈ ∈ Fpbe such that λ²6+ λ²7+ λ²8= a/a₃. Observe that

−1 −1 −1 ∑ aE1,2= g₆x₃g₆ + g₇x₃g₇ + g₈x₃g₈ ∈36{...},

where gi= diag(λi,λ − i 1, 1, 1..., 1), which we wanted to show. Notice that Ei,jare conjugate to one another for i 6= j, hence we have also ∑ 100 {...} ⊃ Fp· Ei,j, ∑ for i 6= j. Finally note that for any 1 ≤ i < d and λ ∈ Fp, there is g ∈100{...} such that diag(g) = diag(λEi,i− λEi+1,i+1). For example

diag((1 − E2,1)E1,2(1 − E2,1) −1 ) = diag(E1,1− E2,2).

##### This finishes the proof, since

{Ei,j: i 6= j} ∪ {Ei,i− Ei+1,i+1: 1 ≤ i < d}

##### is a basis for sld(Fp).

Proof of Proposition 3. As in the proof of Theorem 1 we consider the convolu- tion operator T (µ) = χπQs (S)∗ µ on l²(Γ/ΓQs). As we mentioned there, the expander property of the graphs G(Γ/ΓQs,πQs(S)) is equivalent to the existence of a constant c > 0 such that the second largest eigenvalue of T is less than c. Then by Theorem A, if l is a large constant multiple of log Q (i.e. if δ₁ is small enough), we have

(l) −1
‖χ π Q (S) − χΓ/ΓQ s ‖2< |Γ/ΓQs|, s whence

(l) −1
χ S (gΓQs) < 2|Γ/ΓQs|

for any g ∈ Γ. This implies |πQs(A)| > |Γ/ΓQs|Q −δ1 /2. Write Qs= p₁ · · · pnfor the factorization of Qs. One can show (see [7, Lemma 5.2]) that there is a set A ′ ⊂ A such that for any g ∈ A ′ and for any 0 ≤ i < n we have

|{x ∈ Γ/Γpi+1| ∃h ∈ A ′ : πp1···pi(h) = πp1···pi(g) and πpi+1(h) = x}| = Ki+1,

where Kiis a sequence of integers satisfying ∏ n∏n |A ′ | = Ki≥ ( (2 log pi) −1 )|A|. i=1 i=1 This means that ∏ q₀ := pi< Q 6δ1

i:Ki<3|Γ/Γpi |/p¹i /3 (if Q is large enough). Since the multiplicity of an irreducible representation of Γ/Γpis at least p/3 (much better bounds are known in fact, see [18]) we get that

A.A.A.ΓQs⊃ A
′ .A ′ .A ′ .ΓQs⊃ Γq0. This follows from a theorem of Gowers (see also [23, Corollary 1]) which implies 1/3 that B₁.B₂.B₃ = Γ/Γpif B₁,B₂,B₃ ⊂ Γ/Γp, and |Bi| > 3|Γ/Γp|/pifor each

i. For more details see the argument on page 26 in [28]. Write Q
′s = Qs/q₀. The next step is to show that ∏ (C(d)A).ΓQ′s 2 ⊃ Γq 0 ′ 2

for a not too large integer q₀ ′. Let ψ : Γ/ΓQ′s → Γ be a map such that πQ′s ◦ψ = Id and ψ(Γ/ΓQ′s) ⊂ A.A.A. We choose two elements x,y ∈ Γ/ΓQ′s independently at random according to the uniform distribution. By Lemma 4, we have ∑ ∑ E( log p) < p −c log p < ε₁ log Q/2, p|Q′s:πp2(ψ(x)ψ(y))=πp2(ψ(xy)) p|Q′s

(if Q is large enough) where E denotes expectation. Then there is an integer q₀ ′ < Q ε 1 /2 and there are elements x,y ∈ Γ/ΓQ′s such that πp2 (ψ(x)ψ(y)) 6= πp2 (ψ(xy)) for p|Q ′s /q₀ ′. Write Q ′′ s= Q ′s /q₀ ′ and let

(Q ′′ ) 2 −1 z = ΨQ′′ ss (ψ(x)ψ(y)ψ(xy)).

Then πp(z) ∈ sld(Z/pZ) is nonzero for every prime p|Q ′′

s. Using (6) and (7),
Lemma 5 shows that ∏ ∏ −1 −1 (C(d)A).Γ(Q′′

s) 2 ⊃ ( 100d2
{g(ψ(x)ψ(y)ψ(xy))g : g ∈ A}).Γ(Q′′ s ) 2 = ΓQ′′ s.

It follows from [12, Lemma 3.1 and Lemma 3.2] (see also [14]) that if A₁,A₂ ⊂ Γ are sets with A₁.Γpi+k = Γpi and A₂.Γpj+k = Γpj, then we have ∏ − − (2{a₁a₂a1 1a2 1: a₁ ∈ A₁,a₂ ∈ A₂}).Γpi+j+k = Γpi+j.

Note that if a₁ ∈ A₁ and a₂ ∈ A₂, then πpi+j+k (a₁a₂a − 1 1a − 2 1) depends only on πpi+k (a₁) and on πpj+k (a₂). This implies that if B₁,B₂ ⊂ Γ are symmetric and B₁.Γ(Q′′ s ) 2 = ΓQ′′ s and B₂.Γ(Q′′ s ) j+1 = Γ(Q′′ s ) j for some j ≥ 1 then ∏ (4B₁.B₂).Γ(Q′′ s ) j+2 ⊃ Γ(Q′′ s ) j+1.

Iterating this we can get the proposition.

### 4 Primes with large exponents

In this section we prove Proposition 2 in the case, when the exponents of the prime factors of Q are all greater than some fixed constant. Set ∏ Ql= p mp, p|Q:mp>L

where L is an integer whose value will be set later depending on ε,S and Q, but it can be bounded by a constant depending on ε and S only. We prove

Proposition 6. Let S ⊂ Γ be symmetric, and assume that it generates a group G which is Zariski-dense in SLd. Then for any ε₂ > 0 and for 1 > c₂ > c₁ > 0 there is a δ₂ > 0 such that the following hold. Let A ⊂ Γ be symmetric and let Q and l be integers satisfying

(l) −δ₂ −1
χS(A) > Q and l > δ₂ log Q.

Assume that there is an element x₀ ∈ A with x₀ ∈ ΓQ′ for some Q ′ |Q and there is an integer q|Qlwith q‖(x₀ − 1), c₁ < Ep(q) < c₂ for p|q, and w(q) > w(Ql) − c₂ log Q. Then ∏ 2 −ε₂−2c₂d² −1 |πQl[(C(S,c 1 )

A) ∩ ΓQ′]| > Q Qld.
Theorem B, as it is stated, is only useful to estimate Fourier coefficients close to the origin, i.e. those with ‖b‖ < Q 1/C. However it implies the following refined version of itself:

Lemma 7. Let S ⊂ Γ be symmetric and assume that it generates a group G < Γ which acts a proximally and strongly irreducibly on R d. Assume further that any finite index subgroup of G generates the same R-subalgebra of Matd(R) as

G. Then there is a constant c₀ depending only on S such that for any a,b ∈ Z
d

we have ∫ ga(l) −c 0 e(〈,b〉)dχS(g) ≪ (q/lcm(q,b)), q

if a is prime to q and l > C log q for some sufficiently large constant C.

Proof. We assume without loss of generality that b is prime to q. Denote by R the R-subalgebra of Matd(R) generated by S. Since R is generated by integral matrices, Λ = Matd(Z) ∩ R is a lattice in R. Denote by R ∗ the dual space of R and by Λ ∗ the dual lattice, i.e. the set of functionals that take integral values on Λ. For g ∈ R and ϕ ∈ R ∗, denote by (g,ϕ) the pairing between them. For an element g ∈ R write lgand rgfor the left and right multiplications by g in R. Let S ′ = {lg,rg|g ∈ S} ⊂ SL(Λ),

where SL(Λ) stands for those linear transformations of R with determinant 1 that preserves Λ. Denote by G ′ the subgroup of SL(R) generated by S ′. If
γ = lg1...lgkrh1...rhmis a typical element of G
′ and h ∈ R, then we write

γ.h = g₁ · · · gkhhm· · · h₁.

We study the action of G ′ on R. First we show that the action is irreducible. Assume that V is an invariant subspace, i.e. invariant under left and right multiplications by elements of G. By the very definition, this means that V is an ideal of the algebra R. Since R d is a simple R module, i.e. there is no subspace of R d invariant under all elements of R, by Wedderburn’s theorem (see Lang [21, Corollary XVII.3.5]), R is isomorphic to the endomorphism ring of a vectorspace over a division algebra. Therefore R is simple (see Lang [21, Theorem XVII.5.5]), and V is either {0} or R. Hence the action of G ′ is irreducible. Now we show that it is actually strongly irreducible. Note that G ′ is naturally isomorphic to the direct product G × G. Then for any finite index subgroup H ′ < G ′ there is a finite index subgroup H < G such that H × H is contained in H ′ under the above isomorphism. Since H generates the same R-algebra R as G, the same proof shows that the action of H ′ is irreducible, too. Next we show that G ′ acts proximally. Let g ∈ G be an element which is proximal on R d, and denote by λ the top eigenvalue, and by v and u T the corresponding right and left eigenvectors with gv = λv and u T g = λu T. Now consider the element γ = lgrg∈ G ′. It is easy to see that on Matd(R) it is proximal, and vu T is an eigenvector corresponding to the top eigenvalue λ². We still need to show that vu T is in the algebra R. For this, note that the rows of λ −k g k tend to scalar multiples of u T, and the columns tend to scalar multiples of v. Hence limn→∞λ −k g k ∈ R is a scalar multiple of vu T proving the claim. This shows that we can apply Theorem B for the action of G ′ on R and for the measure ν = χS′. We actually use it for G ′ acting on R ∗. Denote by g ∗ the adjoint of an element g ∈ G ′ acting on R ∗. We have ∫ ∫ ϕ(m) ∗ϕ(m) −c 0 e((γ.1,))dχS′ (γ) = e((1,γ.))dχS′ (γ) ≪ q, q q

where 1 is the unit element of R, and ϕ ∈ Λ ∗ is any functional prime to q,

i.e. ϕ/p /∈ Λ
∗ for any prime p|q. By Theorem B, the failure of this inequality would imply a good rational approximation of ϕ/q with denominator less than q, a contradiction. By induction it is easy to show that the push-forward of

(m) (m)
the measure χS′ under the map γ 7→ γ.1 is χS. We define the functional ϕ ∈ Λ ∗ by (g,ϕ) = 〈ga,b〉, where a and b are the same as in the statement of the lemma. Since a ad b are prime to q, so is ϕ. Then we get ∫ ∫ ϕ(m)ga(m) e((γ.1,))dχ S′

(γ) = e(〈,b〉)dχ
S

(g)
q q

##### proving the lemma.

Corollary 8. Let S ⊂ Γ be symmetric, and assume that it generates a group G which is Zariski-dense in SLd. Then for any ε > 0 there is a δ > 0 such that the following hold. Let A ⊂ Γ be symmetric and let Q and l be integers satisfying

(l) −δ −1
χS(A) > Q and l > δ log Q.

Then for any integer q|Q and for any v₀ ∈ sld(Z/qZ) such that p ∤ v₀ for any prime p|q, we have ∑ −1 −ε d 2 −1 |πq[ C(S) {gv₀g : g ∈ A}]| > Q q.

Proof. We apply Lemma 7 for the adjoint action of G on the Lie-algebra sld(R), −1 (l)

i.e. g ∈ G acts by x 7→ gxg. Denote by ν the push-forward of χSvia the map g 7→ πq(gv₀g
−1 ). Then Lemma 7 gives the following bound for the Fourier coefficients of ν: ν̂(b) ≪ (q/lcm(q,b)) −c0.

Denote by ν [C] the C-fold additive convolution of ν with itself. Then there is a constant C = C(S) such that

[C] −d²

(ν)̂(b) ≪ (q/lcm(q,b)).
By Parseval ∑ [C] 2 −d²+1 d²−1 −2d² −d²+1 ‖ν ‖2≪ q q₀ · q₀ ≪ q. q₀|q

(l) (l)
Let now µ be the push-forward of χS|A(the normalized restriction of χS to A) via the map g 7→ πq(gv₀g −1 ). Then µ(x) < Q δ ν(x) and hence µ [C]

(x) <
Q Cδ ν [C] for any x ∈ sld(Z/qZ). The above bound for ν gives

[C] 2 Cδ −d²+1 ‖µ ‖2≪ Q q.

Since ∑ πq[C(S){gv₀g −1 : g ∈ A}]

is the support of µ [C], the claim follows by Cauchy-Schwartz.

d²−1 Lemma 9. Let X ⊂ sld(Z/qZ) be a set, and assume that |X | > q /K for some K > 2. Then ∑ d²−1 3d(d−1) |d(d−1)/2[X − X,X − X]| ≫ q /K.

Proof. Throughout the proof we assume that 2 ∤ q, the general case requires trivial modifications only. Let p > 2 be a prime and for v ∈ sl₂(Z) write

Am(v) = {(u₁,u₂)∈[sl₂(Z/p m

Z)] 2 |πpm (v) = [u₁,u₂]}.
First we show that if p k ‖v, then

|Am(v)| = p 3m+k + p 3m+k−1 − p 3m−1 − p 3m−2 if k < m, and |Am(0)| = p 4m + p 4m−1 + p 4m−2 − p 3m−1 − p 3m−2.

This immediately implies the lemma for d = 2 even in a stronger form. We will deduce the general case from this in the second half of the proof. Assume that we have

πpm ([u₁,u₂]) = πpm (v) (9)

for some u₁,u₂,v ∈ sl₂(Z). If p l ‖u₁, then we must have p l |v and

πpm−l ([u₁/p l ,u₂]) = πpm−l (v/p l

). (10)
Moreover (10) is in fact equivalent to (9), hence we have

|Am(v) ∩ {(u₁,u₂)∈[sl₂(Z/p m

Z)] 2 : p l ‖u₁}|
= p 3l |Am−l(v/p l ) ∩ {(u₁,u₂)∈[sl₂(Z/p m−l

Z)] 2 : p ∤ u₁}|.
For this reason we first concentrate on

|Am(v) ∩ {(u₁,u₂)∈[sl₂(Z/p m

Z)] 2 : p ∤ u₁}|.
With the notation in the proof of Lemma 5, we write

v = a₁E1,1− a₁E2,2+ a₂E1,2+ a₃E2,1, u₁ = x₁E1,1− x₁E2,2+ x₂E1,2+ x₃E2,1and u₂ = y₁E1,1− y₁E2,2+ y₂E1,2+ y₃E2,1.

Then we are looking for the number of solutions of the system of equations

x₂y₃ − x₃y₂ = a₁ (11) 2x₁y₂ − 2x₂y₁ = a₂ (12) 2x₃y₁ − 2x₁y₃ = a₃ (13)

in x₁,x₂,x₃,y₁,y₂,y₃ ∈ Z/p m Z with p ∤ (x₁,x₂,x₃). Adding 2x₁ times (11) and x₃ times (12) to x₂ times (13), we get

2x₁a₁ + x₃a₂ + x₂a₃ = 0. (14)

On the other hand if (14) holds for some fixed p ∤ (x₁,x₂,x₃), then we always have p m solutions in (y₁,y₂,y₃). Say if p ∤ x₁, the solutions are y₁ = t, y₂ = (a₂+ 2x₂t)/2x₁ and y₃ = (2x₃t − a₃)/2x₁ for t ∈ Z/p m

Z. A similar direct calculation
shows that (14) has p 2m+k solutions in x₁,x₂,x₃, recall that p k ‖(a₁,a₂,a₃). Out of these solutions, (p² − 1)p 2m−2+k satisfies p ∤ (x₁,x₂,x₃) when k < m, and (p³ − 1)p 3m−3 when m = k. Therefore when l ≤ k < m, we have

|Am(v) ∩ {(u₁,u₂)∈[sl₂(Z/p m

Z)] 2 : p l ‖u₁}| = p
3m+k−l − p 3m−2+k−l,

and the claim follows by summing over 0 ≤ l ≤ k. Now we show how to deduce the Lemma from the claim. For 1 ≤ i < j ≤ d, denote by hi,j⊂ sld(Z/qZ) the Lie-subalgebra spanned by Ei,i− Ej,j,Ei,jand

Ej,i. By the pigeon hole principle, for each i,j there is a coset a + hi,jsuch that |X ∩ (a + hi,j)| > q³/K, hence |(X − X) ∩ (a + hi,j)| > q³/K. Write Y = (X − X) ∩ hi,j, and for q₀|q let

Yq0= {v ∈ [Y,Y] : q₀|v but q₀p ∤ v for p|q prime}.

Since ∏ p + 1 ≪ log q₀, p p|q₀ prime

we have ∑ 2 q⁶/K² < |Y | < C log(q₀)q³q₀|Yq0| q₀

for some constant C by the above claim and the Chinese Remainder Theorem. 3 Clearly |Yq0|<(q/q₀), hence ∑ C log(q₀)q³q₀|Yq0| < q⁶/2K² q₀>C′K² log K

′ for some constant C. This gives ∑ q⁶/2K² < C log(q₀)q³q₀|Yq0| q₀<C′K² log K

from where we get q³ [Y,Y] ≫. 2 K⁴ log K

Since sld(Z/qZ) = h1,2+... + hd−1,d, the lemma follows.

Proof of Proposition 6. Recall the identities (6)–(8). Apply Corollary 8 for q² v₀ := Ψq(x₀), and write ∏ −1 B₀ := {gx₀g : g ∈ A}, C ∏ where C is the constant from the corollary. Then B₀ ⊂ (3CA) ∩ ΓqQ′ and −ε d²−1 |πq2 (B₀)| > Q q. Define recursively

∏ −1 −1˜ ˜ Bi=d(d−1)/2{xyx y : x ∈ B₀.B₀,y ∈ Bi−1.Bi−1}.

##### Then Bi⊂ Γqi+1Q′ and we get

i −(3d(d−1)) ε d²−1 |πqi+2 (Bi)| > Q q,

if we use Lemma 9 inductively. Note that ∏ B₀.B₁...B⌈1/c1 ⌉⊂ (C(S,cA) ∩ ΓQ′

1)

and ∏ i |πq⌈1/c1 ⌉ (B₀.B₁...B⌈1/c1⌉)| > ( Q −(2d(d−1)) ε )|Γq/Γq⌈1/c1 ⌉ |. i The assumptions on q imply ∏i |πQl(B₀.B₁...B⌈1/c1 ⌉)| > ( Q −(2d(d−1)) ε )|(ΓQlΓq⌈1/c1 ⌉)/ΓQl| −1 |Γq/ΓQl| i ∏i 2 2 > ( Q −(2d(d−1)) ε )Q −2c2d Q ld −1

i ∑ and this proves the proposition if we made the choice ε = ε₂/ i≤⌈1/c1 ⌉ (2d(d −

1)) i.
### 5 Proof of Proposition 2

Let ε,Q,l, and A be as in the proposition. Similarly to the proof of Theorem 1 (see (3)) we can show that there is a positive constant c₃ > 0 depending on S,

(l) −c₃
such that χS(Γq) < q for every q|Q. In the course of the proof we will use several parameters ε₁,ε₂,c₁,c₂,L, and L ′ that depend on each other and on S,ε and Q in a complicated way. We emphasize the crucial property that although the parameters depend on Q, they can be bounded by constants depending only on S and ε. We give now the definition of the parameters, but the reader may want to skip to the next paragraph and refer to the definitions when the parameters are used. First we define a sequence for each parameter recursively. Set L

(0) = 1, and once L
(i) is defined for some i ≥ 0, we proceed as follows:
(i+1) (i) 2 (i+1) 2 Let ε₁ = ε/4L d and pick c₂ < ε/8d in such a way that Proposition 3 (i+1) 2 (i+1) (i+1) (i+1) 2 2 (i+1) holds with δ₁ = 2c₂ d and ε₁. Now set c₁ = (c₂) c₃/d, L = (i+1) ⌈1/c₁ ⌉. Now if ∏ mp ε/4d² p < Q p|Q:L(i+1)>mp>L(i) (i+1) (i+1) (i+1) (i+1) then we stop and set ε₁ = ε₁, c₁ = c₁, ε₂ = ε/4, c₂ = c₂,L=L, and L ′ = L

(i). Otherwise we continue with computing the next iterate of all
parameters. Note that this process always ends in at most 4d²/ε steps, so the constants are bounded independently of Q. We also assume that δ is sufficiently small and Q is sufficiently large depending on all these parameters. Recall that ∏ ∏ Qs= p and Ql= p mp, p|Q:mp≤L p|Q:mp>L

First choose an integer q₁|Qlsuch that c₁ < Ep(q₁) < 2c₁, which is possible, since L > c − 1 1, and set A₁ = (A.A) ∩ Γq1. If δ is sufficiently small, we have

(l) −d² −2c₁d²
χS(A₁) > q₁ > Q.

c² Next, we take an element g₁ ∈ A₁ such that g₁ ∈/ Γqfor any q > Q2. This

(l) −c₃
is possible, since χS(Γq) < q and the number of q’s we need to consider c²c₃ is at most Q2(if Q is large enough) and we chose our parameters in such a way that 2c₁d² = 2c²2c₃. This shows that there is an integer q|Qlwith w(q) > w(Ql) − c₂ log Q and c₁ < Ep(q) < c₂ for p|q, and q‖(g₁ − 1). This element g₁ will be used in the construction of x₀ to be used when we apply Proposition 6 below. Before that, similarly as above, we choose an integer q₂|Qlsuch that c₂ <

(l) −2c₂d²
Ep(q₂) < 2c₂ and set A₂ = (A.A) ∩ Γq2. Note that χS(A₂) > Q. We apply Proposition 3 for the set A₂, and we get that ∏ (C(d,L)A₂).ΓQL s ⊃ Γq 0 L

for some q₀ < Q ε 1. This implies ∏ ∏ mp −d 2 |πQ/Ql(C(d,L)A₂)| > ( p) |Γ/ΓQ/Ql| p|q₀ −ε/4 −L ε ′ 1 d² > Q Q |Γ/ΓQ/Ql|

= Q −ε/2 |Γ/ΓQ/Ql| (15)

since our choice ε₁ = ε/4L ′ d² and ∏2 p mp < Q ε/4d. p|Q:L>mp>L′

Choose ∏ g₂ ∈ (2C(d,L)A₂)∩Γq2

with πQL s/q0 L(g₂) = πQL s/q0 L(g₁), and take x₀ = g₁g₂ −1. Recall that q‖(g₁ − 1) with c₁ < Ep(q) < c₂ for p|q and g₂ ∈ Γq2with Ep(q₂) > c₂ for p|Ql, hence q‖(x₀ − 1). We also have x₀ ∈ ΓQ′ with Q ′ = QLs/q₀ L. Now we can apply Proposition 6 for A ∪ {x₀,x − 0 1}. Set ∏ B = (C(S,c 1 ,L)

A) ∩ ΓQL s/q0
L.
−ε₂−2c₂d² d²−1 Proposition 6 implies that |πQl(B)| > Q Q l, if δ is small enough. Combine this with (15) and we finally get ∏ ∏ −ε/2−ε2−2c2d 2 |πQ[C(S,ε)A]| > |πQl(B)| · |πQ/Ql[C(d,L)A]| > Q |Γ/ΓQ|.

By (5) this implies the proposition, since ε₂ < ε/4 and c₂ < ε/8d² and |πQ(A)| < |Γ/ΓQ| 1−ε.

### References

[1] N. Alon, Eigenvalues and expanders, Combinatorica 6 No. 2. (1986), 83–96.

[2] N. Alon and V. D. Milman, λ₁, isoperimetric inequalities for graphs, and superconcentrators, J. Combin. Theory Ser. B, 38 No. 1. (1985), 73–88.

[3] J. Bourgain, A. Furman, E. Lindenstrauss, S. Moses, Sta- tionary measures and equidistribution for orbits of non- abelian semigroups on the torus, preprint available online: [http://www.math.princeton.edu/∼elonl/Publications/BFLM1.PDF](http://www.math.princeton.edu/∼elonl/Publications/BFLM1.PDF)

[4] J. Bourgain and A. Gamburd, Uniform expansion bounds for Cayley graphs of SL₂(Fp), Ann. of Math. 167 (2008), 625–642.

[5] J. Bourgain and A. Gamburd, Expansion and random walks in SLd(Z/p n

Z):I, J. Eur. Math. Soc. 10 (2008), 987–1011.
[6] J. Bourgain and A. Gamburd, Expansion and random walks in SLd(Z/p n

Z):II. With an appendix by J. Bourgain, J. Eur. Math. Soc. 11
No. 5. (2009), 1057–1103.

[7] J. Bourgain, A. Gamburd and P. Sarnak, Affine linear sieve, expanders, and sum-product, Invent. Math. 179 No. 3. (2010), 559–644.

[8] E. Breuillard, A. Gamburd, Strong uniform expansion in SL(2,p), preprint available online: [http://arxiv.org/abs/0911.3022](http://arxiv.org/abs/0911.3022)

[9] E. Breuillard, B. Green and T. Tao, Approximate subgroups of linear groups, preprint available online: [http://arxiv.org/abs/1005.1881](http://arxiv.org/abs/1005.1881)

[10] E. Breuillard, B. Green and T. Tao, Suzuki groups as expanders, preprint available online: [http://arxiv.org/abs/1005.0782](http://arxiv.org/abs/1005.0782)

[11] E. Breuillard, B. Green and T. Tao, Expansion in simple groups of Lie type, in preparation

[12] O. Dinai, Poly-log diameter bounds for some families of finite groups. Proc. Amer. Math. Soc. 134 No. 11. (2006), 3137–3142.

[13] J. Dodziuk, Difference equations, isoperimetric inequality and transience of certain random walks, Trans. Amer. Math. Soc. 284 No. 2. (1984), 787–794.

[14] A. Gamburd, M. Shahshahani, Uniform diameter bounds for some families of Cayley graphs. Int. Math. Res. Not. No. 71. (2004), 3813–3824.

[15] W. T. Gowers, Quasirandom Groups, Combin. Probab. Comput. 17 (2008), 363–387.

[16] H. A. Helfgott, Growth and generation in SL₂(Z/pZ), Ann. of Math. 167 (2008), 601–623.

[17] H. A. Helfgott, Growth in SL₃(Z/pZ), preprint, available at [http://arxiv.org/abs/0807.2027](http://arxiv.org/abs/0807.2027)

[18] M. E. Harris and C. Hering, On the smallest degrees of projective represen- tations of the groups PSL(n,q), Canad. J. Math. 23 (1971) 90–102.

[19] S. Hoory, N. Linial and A. Widgerson, Expander graphs and their applica- tions, Bull. Amer. Math. Soc., 43 No. 4 (2006), 439–561.

[20] H. Kesten, Symmetric random walks on groups, Trans. Amer. Math. Soc., 92 (1959), 336–354.

[21] S. Lang, Algebra, Graduate texts in mathematics, 211 Springer-Verlag, New York, 2002.

[22] D. D. Long, A. Lubotzky and A. W. Reid, Heegaard genus and property τ for hyperbolic 3-manifolds, J. Topol., 1 (2008), 152–158.

[23] N. Nikolov and L. Pyber, Product decompositions of quasiran- dom groups and a Jordan type theorem, preprint, available at [http://arxiv.org/abs/math/0703343](http://arxiv.org/abs/math/0703343)

[24] L. Pyber, E. Szab´o, Growth in finite simple groups of Lie type of bounded rank, preprint available online: [http://arxiv.org/abs/1005.1858](http://arxiv.org/abs/1005.1858)

[25] A. Salehi Golsefidy and P. P. Varj´u, Expansion in perfect groups, in prepa- ration

[26] P. Sarnak and X. X. Xue, Bounds for multiplicities of automorphic repre- sentations, Duke Math. J., 64 no. 1, (1991), 207–227.

[27] J. Tits, Free subgroups in linear groups, J. Algebra, 20 (1972), 250–270.

[28] P. P. Varj´u, Expansion in SLd(OK /I), I square-free, preprint available online: [http://arxiv.org/abs/1001.3664](http://arxiv.org/abs/1001.3664)

J. Bourgain School of Mathematics, Institute for Advanced Study, Prince-
ton, NJ 08540, USA e-mail address: bourgain@math.ias.edu

P. P. Varj´u Department of Mathematics, Princeton University, Princeton,
NJ 08544, USA and Analysis and Stochastics Research Group of the Hungarian Academy of Sciences, University of Szeged, Szeged, Hungary e-mail address: pvarju@princeton.edu
