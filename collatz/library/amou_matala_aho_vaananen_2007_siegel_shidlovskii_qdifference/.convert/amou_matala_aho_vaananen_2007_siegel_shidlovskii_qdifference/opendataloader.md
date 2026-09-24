ACTA ARITHMETICA 127.4 (2007)

# On Siegel–Shidlovskii’s theory for q-diﬀerence equations

by

Masaaki Amou (Kiryu), Tapani Matala-aho (Oulu) and Keijo Va¨an¨ anen¨ (Oulu)

Dedicated to Professor Yasuo Morita for his 60th birthday

1. Introduction. In the theory of E-functions Shidlovskii [Shi] proved an important auxiliary result, known as Shidlovskii’s lemma. The lemma, in the abstract setting, concerns a solution y = t(f1,...,fm) ∈ K[[z]]m for the system of linear homogeneous diﬀerential equations

dy dz

= Py,

where K is an arbitrary ﬁeld of characteristic zero, P is an m-dimensional square matrix with entries from K(z), and f1,...,fm are linearly independent over K(z). Then, starting from a linear form L1 = A1jfj, A1j ∈ K[z], we construct linear forms Li+1 = Ai+1,jfj, Ai+1,j ∈ K(z), by taking the ith derivative of L1, where we use the diﬀerential system above. For this construction (or its slightly modiﬁed version taking the denominator of Aij away) Shidlovskii’s lemma asserts the nonvanishing of the m-dimensional determinant det(Aij) whenever the order of the zero of L1 at z = 0 is greater than (m − 1)maxdeg A1j + c0, where c0 is a positive constant depending only on the diﬀerential system. The nonvanishing of this determinant is crucial in proving algebraic independence of the values of E-functions. On the other hand, the Chudnovsky brothers [CC] proved a result in some sense dual to Shidlovskii’s by replacing a single linear form L1 by simultaneous linear forms L1j = A10fj + A1j (1 ≤ j ≤ m). The result plays an essential role in the theory of G-functions.

The purpose of the present paper is ﬁrstly to prove analogues of both Shidlovskii’s and Chudnovskys’ results in the context of q-diﬀerence equa-

2000 Mathematics Subject Classiﬁcation: Primary 11J72; Secondary 39A13. Research of M. Amou supported in part by Grant-in-Aid for Scientiﬁc Research (No.

15540006), the Ministry of Education, Culture, Sports, Science and Technology of Japan.

[309] c Instytut Matematyczny PAN, 2007

tions, and secondly, to apply these to obtain a linear independence measure for the values of a fairly wide class of q-series.

For the ﬁrst aim we take (and ﬁx) a nonzero element q of K which is not a root of unity, and denote by J the q-diﬀerence operator on the rational function ﬁeld K(z), or more generally on the Laurent series ﬁeld K((z)), that is, J(a) := a(qz), a ∈ K((z)). Then we replace the diﬀerentiation operator above by the q-diﬀerence operator. It is worth noting that we may take a ﬁeld K with positive characteristic provided that it contains a nonzero element q diﬀerent from a root of unity, and that for the result analogous to Chudnovskys’ we may add an inhomogeneous term to our q-diﬀerence system.

The ﬁrst part, Sections 1–4, of the paper is organized as follows. First we state the main results of this part, Theorems 2.1 and 2.2. Since our proof formally follows the proof for the diﬀerential case, it is reasonable to isolate some arguments which are independent of such diﬀerential or diﬀerence system. That is done in Section 3. Then we give the crucial Lemma 4.1 by introducing an abstract diﬀerence system (F,φ), extending the diﬀerence ﬁeld (K(z),J), and deduce our main results from it together with the results formulated in the third section. The use of the abstract diﬀerence system (F,φ) is necessary because we have no a priori knowledge of the solution space, in contrast to the classical diﬀerential case. Also, in the proof of Lemma 4.1 we use a simple fact from the fundamentals of algebraic theory of linear diﬀerence equations, proved in the appendix. Further, we note that our considerations work also in the Mahler function case (see Remark 4.2).

In the second part, Sections 5–10, we give an application of the ﬁrst part by exhibiting a linear independence measure for the values of the solutions, analytic at z = 0, of the q-diﬀerence equation

zsy(qz) = a(z)Cy(z) + b(z),

where s ∈ Z+, C ∈ GL(m,K), and a(z) and the components of b(z) belong to K[z]. This result generalizes and improves the main result of [Va¨¨a] and implies a general quantitative linear independence result e.g. for the values of the q-series

qs(n+12 )nν a(q)···a(qn)

∞

(qµz)n,

ϕµν(z) =

n=0

µ = 0,1,...,s−1; ν = 0,1,...,l−1; l ∈ Z+. For detailed references on results concerning arithmetic properties of the values of q-series we refer to [AV3]. We begin the second part by introducing the notations and main results: Theorem 5.1, Corollaries 5.1 and 5.2. Then we prove Theorem 6.2 of general nature, which together with some Pade´ type approximation constructions implies the truth of our main results. In Section 9 we ﬁnally prove linear

independence of the functions under consideration, which is needed in our results.

2. q-analogues of Shidlovskii’s and Chudnovskys’ lemmas. In Sections 2–4 we denote by K a ﬁeld of arbitrary characteristic which has elements diﬀerent from roots of unity, and ﬁx such an element q. As in the introduction we denote by J the q-diﬀerence operator on the rational function ﬁeld K(z), or more generally on the Laurent series ﬁeld K((z)), that is,

J(a) := a(qz), a ∈ K((z)). Note that J is an automorphism of K(z) ﬁxing an element a ∈ K(z) if and only if a ∈ K, and the same holds with K(z) replaced by K((z)). In what follows, for f = ∞µ=M aµzµ ∈ K((z)), aM = 0, we deﬁne ordf to be M.

We ﬁrst consider a formal power series solution y = t(f1,...,fm) ∈ K[[z]]m of a linear homogeneous q-diﬀerence equation

- (2.1) J(y) = Py, where P ∈ GL(m,K(z)). For A = t(A1,...,Am) ∈ K(z)m we deﬁne a linear form

L = A,y :=

m

j=1

Ajfj.

Note that

J(L) = J(A),J(y) = J(A),Py = tPJ(A),y . Starting from L1 = A1,y with A1 ∈ K(z)m, we deﬁne

- (2.2) Ai+1 := tPJ(Ai) ∈ K(z)m, Li+1 := J(Li) = Ai+1,y

inductively for any i ∈ Z+. The following result, which generalizes particular cases obtained in [AV1], is an analogue of Lemma 8 in Chapter III of [Shi].

Theorem 2.1. Suppose that (2.1) has a solution y = t(f1,...,fm) ∈ K[[z]]m such that f1,...,fm are linearly independent over K(z). Let L1 =

A1,y , where A1 = t(A11,...,A1m) ∈ K[z]m \ {0} with deg A1j ≤ n for some positive integer n, and let Ai+1 ∈ K(z)m for i ∈ Z+ be deﬁned inductively by (2.2). If the K(z)-vector space generated by Ai (i ∈ Z+) has dimension r, then

- (2.3) ordL1 ≤ rn + O(1),


where the constant implied in the O-symbol depends on the system (2.1), but not on n.

Corollary 2.1. Let the notations be as in Theorem 2.1. If (2.3) does not hold for any r &lt; m, then det(Aij)1≤i,j≤m does not vanish.

Remark 2.1. As is shown in Theorem 3 of [AM], for certain cases of (2.1), the determinant det(Aij)1≤i,j≤m does not vanish without any additional assumption except the necessary condition A1 = 0.

We next consider a formal power series solution y = t(f1,...,fm) ∈ K[[z]]m of a linear inhomogeneous q-diﬀerence equation

- (2.4) J(y) = Py + b, where P ∈ GL(m,K(z)) and b ∈ K(z)m. In order to consider y we shall utilize y = t(1,f1,...,fm), which is a solution of the linear homogeneous

- q-diﬀerence equation


J( y) = P y, P =

1 t0 b P

.

For B ∈ K(z) and A ∈ K(z)m+1 having the ﬁrst component −B, we deﬁne

L = B y + A. Note that

J( L) = J(B)J( y) + J( A) = J(B) P y + J( A). Then, multiplying by the inverse matrix P−1 of P, we have

P−1J( L) = J(B) y + P−1J( A). Starting from L1 = A1,0 y + A1 with A1,0 ∈ K(z) and A1 = t(−A1,0,A1,1,

...,A1,m) ∈ K(z)m+1, we deﬁne

- (2.5) Ai+1,0 := J(Ai,0) ∈ K(z), Ai+1 := P−1J( Ai) ∈ K(z)m+1, and
- (2.6) Li+1 := P−1J( Li) = Ai+1,0 y + Ai+1

inductively for any i ∈ Z+. By deﬁnition the ﬁrst component of Ai is −Ai,0 and that of Li is 0.

The following result, which generalizes particular cases obtained in [Va¨¨a] and [AV2], is an analogue of Theorem 3.1 of [CC].

Theorem 2.2. Suppose that (2.4) has a solution y = t(f1,...,fm) ∈ K[[z]]m such that 1 and f1,...,fm are linearly independent over K(z). Let L1 = A1,0 y + A1 with y = t(1,f1,...,fm), where A1,0 ∈ K[z] \ {0} and A1 = t(−A1,0,A1,1,...,A1,m) ∈ K[z]m+1 \ {0} satisfy maxdeg A1,j ≤ n with a positive integer n, and let Ai := t(−Ai,0,Ai,1,...,Ai,m) ∈ K(z)m+1 for i ∈ Z+ be deﬁned inductively by (2.5). If the K(z)-vector space generated by Ai (i ∈ Z+) has dimension r ≤ m, then

- (2.7) min


ordL1,j ≤ n + O(1),

j

where L1,j = A1,0fj + A1,j ∈ K[[z]] (1 ≤ j ≤ m) and the implied constant depends on the system (2.4), but not on n.

Corollary 2.2. Let the notations be as in Theorem 2.2. If (2.7) does not hold, then det(Aij)1≤i≤m+1,0≤j≤m does not vanish.

Remark 2.2. The assertion of Theorem 2.2 also holds for certain Mahler functions (see Remark 4.2 at the end of Section 4).

3. General formalism. In this section we formalize certain arguments used in the proof of Shidlovskii’s and Chudnovskys’ results, which are independent of any diﬀerential system. More precisely, we state and prove three lemmas among which Lemmas 3.1 and 3.3 are essentially contained in the proof of Lemma 8 in Chapter III, §5 of [Shi] (see Chapter VII, §3 of [Lan]), and Lemma 3.2 in the proof of Theorem 3.1 of [CC]. To this end we ﬁrst give a fundamental notation.

Let K be a ﬁeld of arbitrary characteristic. Let d and r be positive

integers with r ≤ d. For any r × d matrix A = (α1,...,αd) with αi ∈ K(z)r having rank r we deﬁne δ(A) by δ(A) := 0 if r = d, and

δ(A) := max

max

I

(i,j)∈I×I

deg dij αj =

dijαi, dij ∈ K(z)

i∈I

if r &lt; d, where I in the ﬁrst maximum runs over all subsets of {1,...,d} with r elements for which αi (i ∈ I) are linearly independent over K(z), and I is the complement of I in {1,...,d}. Here by the degree of a rational function we mean the maximum of the degrees of its numerator and denominator, which are assumed to be relatively prime.

Lemma 3.1 (Shidlovskii). Let m and r be positive integers with r ≤ m,

- A = (aij) be an r ×m matrix with aij ∈ K[z] having rank r, and f1,...,fm be elements of K[[z]] which are linearly independent over K(z). Then, for li = mj=1 aijfj (1 ≤ i ≤ r), we have

- (3.1) min


i

ordli ≤ r max

i,j

deg aij + c1, where c1 is a positive constant depending only on f1,...,fm and δ(A).

Proof. Renumbering the fi if necessary, we may assume that the ﬁrst r columns of A are linearly independent over K(z). Then we have a decomposition A = (B,BB′) = B(Er,B′), where B is an element of GL(r,K[z]),

- B′ = (bij) is an r × (m − r) matrix with entries from K(z), and Er is the


- r-dimensional unit matrix. Then, for f = t(f1,...,fm) and L = t(l1,...,lr), we have L = Af = B(Er,B′)f. Hence, multiplying by (∆ij), where B−1 = ∆−1(∆ij) with ∆ = detB, we get (∆ij)L = ∆(Er,B′)f. Equating the ﬁrst


components on both sides, we have

- (3.2)

r

j=1

∆1jlj = ∆g, g = f1 +

m−r

j=1

b1jfr+j.

Let D ∈ K[z] be a common denominator of b1j’s with max(deg(Db1j),deg D) ≤ δ(A)m. Since f1,...,fm are linearly independent over K(z), by Lemma 2.1 in Chapter VII, §3 of [Lan], we have a bound for ord(Dg) yielding ordg ≤ c1. Hence the assertion of Lemma 3.1 follows directly from (3.2).

Lemma 3.2 (Chudnovskys). Let m and r be positive integers with r ≤ m, A = (aij) be an r × (m + 1) matrix with aij ∈ K[z] (1 ≤ i ≤ r, 0 ≤ j ≤ m) having rank r, and f1,...,fm be elements of K[[z]] which together with 1 are linearly independent over K(z). Then, for lij = ai0fj + aij (1 ≤ i ≤ r, 1 ≤ j ≤ m), (a10,...,ar0) = t0 we have

- (3.3) i

min

j

ordlij ≤

i

max

j

deg aij + c2,

where c2 is a positive constant depending only on f1,...,fm and δ(A). In particular,

min

i,j

ordlij ≤ max

i,j

deg aij + c3 (c3 = r−1c2).

Proof. As in the proof of Lemma 3.1 we obtain a decomposition A = (B,BB′) = B(Er,B′), where B is an element of GL(r,K[z]) and B′ = (bij) is an r × (m + 1 − r) matrix with entries from K(z). Deﬁne an (m + 1) × r matrix G by

tG =

 

f1 1 0 ··· 0 0 ··· 0

. .

... . . ··· 0 fr 0 0 ··· 1 0 ··· 0

  = (tGI,tGII),

where GI and GII are an r-dimensional square matrix and an (m+1−r)×r matrix, respectively. Then we have AG = (ai0fj + aij). Hence, multiplying by (∆ij), where B−1 = ∆−1(∆ij) with ∆ = detB, we get (∆ij)(ai0fj+aij) = ∆(GI + B′GII). Taking the determinants of both sides, we have

- (3.4) ∆r−1 det(ai0fj + aij) = (−1)r+1∆r (b11 + fr) −


r−1

bj+1,1fj .

j=1

As in the ﬁnal part of the proof of Lemma 3.1, the assertion of the lemma follows directly from (3.4).

The above lemmas show the importance of estimating δ(A) in the case r &lt; d. To state the next lemma we use the following notations. Let d and r be again positive integers with r ≤ d. Let C be a ﬁeld extension of K and F be a ﬁeld extension of K(z) satisfying K(z) ⊂ C(z) ⊂ F. For any

U ∈ GL(d,F) we denote by UC the C-vector space generated by the column vectors of U. Then, for any r × d matrix A with entries from K(z), we denote by UC(A) the subspace of UC consisting of the elements which are orthogonal to all row vectors of A.

Lemma 3.3 (Shidlovskii). Let F, C(z), U, and UC be as above, and let

UC(d) be the C-vector space generated by all monomials of the entries of U with degrees at most d. Then, for any r×d matrix A with entries from K(z)

having rank r such that dimC UC(A) ≥ d−r, δ(A) is uniformly bounded from above by a positive constant depending only on UC(d).

Proof. We may assume r &lt; d. Let U′ be a d × (d − r) matrix whose column vectors belong to UC(A) and are linearly independent over C. Since U ∈ GL(d,F), the rank of U′ is d − r. By the deﬁnition of UC(A) we have AU′ = O. Let us rearrange the column vectors of A and the row vectors of U′ so that the resulting matrices A′ and U′′ also satisfy A′U′′ = O, and

- A′ decomposes as (B,BB′), where B is a nonsingular r × r matrix and
- B′ = (bij) is an r × (d − r) matrix with maxdeg bij = δ(A). Then, denoting by UI and UII the matrices consisting of the ﬁrst r and the last d − r rows of U′′, we have


A′U′′ = (B,BB′)

UI UII

= B(UI + B′UII) = O.

Since B is nonsingular, we obtain UI + B′UII = O. This means that the rank of UII is at least the rank of U′′, thus, UII is nonsingular. Hence we have B′ = −UIUII−1, which implies that each bij can be expressed as a quotient of elements from UC(d). We can now conclude the proof by applying Lemma 2.2 in Chapter VIII of Dwork et al. [DGS] (which is essentially due to Shidlovskii).

4. Proof of the main results. In general, for a ﬁeld F and an automorphism φ on F we call a pair (F,φ) a diﬀerence ﬁeld. It is easily seen that a subset C of F consisting of the elements a ∈ F with φ(a) = a is a ﬁeld, which is called the constant ﬁeld of (F,φ). In this section we introduce a difference ﬁeld (K(z),φ) with constant ﬁeld K including φ = J as a particular case, and prove the crucial Lemma 4.1 with the aid of Lemma 3.3. Then we deduce Theorems 2.1 and 2.2 from Lemma 4.1 together with Lemma 3.1 and Lemma 3.2, respectively.

Lemma 4.1. Let (K(z),φ) be a diﬀerence ﬁeld with constant ﬁeld K. Assume that φi(z) = φj(z) for any i,j ∈ Z+ with i = j, where φi is the ith iteration of φ. Let P ∈ GL(d,K(z)) with a positive integer d, and let A1 be a nonzero vector in K(z)d. Starting from A1 we deﬁne for i ∈ Z+

inductively

- (4.1) Ai+1 := tPφ(Ai) ∈ K(z)d, and denote by r the dimension of the K(z)-vector space generated by Ai (i ∈ Z+). Then the ﬁrst r vectors A1,...,Ar are linearly independent, and for the r × d matrix A having the transpose of Ai in the ith row, δ(A) is bounded from above by a positive constant which depends on the linear homogeneous diﬀerence system

- (4.2) φ(y) = Py, y = t(y1,...,yd), but not on the choice of any particular initial vector A1.

Proof. Let k be the positive integer such that the ﬁrst k vectors of Ai are linearly independent, but the ﬁrst k+1 vectors are not. Using the expression

- (4.3) Ak+1 =

k

i=1

giAi, gi ∈ K(z), we have

Ak+2 = tPφ(Ak+1) =

k

i=1

φ(gi) tPφ(Ai) =

k

i=1

φ(gi)Ai+1. This implies that k = r, which proves the ﬁrst assertion of the lemma.

To estimate δ(A) we construct a diﬀerence ﬁeld extending (K(z),φ) as follows. Let uij (1 ≤ i,j ≤ d) be indeterminates which are algebraically independent over K(z), and denote by F the rational function ﬁeld K(z,uij). Then we extend φ to an automorphism of F, also called φ, by

- (4.4) φ(U) = PU, U = (uij) ∈ GL(d,F),

which is well deﬁned by our assumption P ∈ GL(d,K(z)). Let C be the constant ﬁeld of (F,φ). We note an important fact that z is still transcendental over C. To show this assume that

- (4.5)


k

Cjzj = 0, Cj ∈ C.

j=0

Making φ act repeatedly on equality (4.5), we get the equalities Cjφi(z)j = 0 (0 ≤ i ≤ k). Since det(φi(z)j)0≤i,j≤k is a Vandermonde determinant, it does not vanish because of our assumption on φ. This implies that Cj = 0 for all j, as desired.

To estimate δ(A) we introduce UC and UC(A) for U, C, and A as in the previous section. Let W be the C-vector space consisting of σ(u) := A1,u for u ∈ UC. Note that the map σ from UC to W is C-linear. We show that the kernel of σ is UC(A). In fact, the inclusion UC(A) ⊆ Kerσ holds trivially. To see the opposite inclusion, setting Pi = φi(P)φi−1(P)···P, we note that

Ai+1 = tPiφi(A1) and φi(u) = Piu for u ∈ UC. It follows that, for u = σ(u) with u ∈ UC and for i ∈ Z+,

- (4.6) φi(u) = φi(A1),Piu = tPiφi(A1),u = Ai+1,u . Hence, for u = σ(u) (= A1,u ), u = 0 implies that φi(u) = Ai+1,u = 0, which shows the inclusion Kerσ ⊆ UC(A), as desired. Moreover, assuming the expression (4.3) with k replaced by r, we deduce from (4.6) that, for u = σ(u) with u ∈ UC,

φr(u) =

r

i=1

giAi,u =

r

i=1

gi Ai,u =

r

i=1

giφi−1(u).

This means that every u = σ(u) satisﬁes the same linear homogeneous diﬀerence equation of order r. Hence, as in the case of linear homogeneous diﬀerential equations, the dimension of W is at most r by Corollary 11.1 in the Appendix. We now combine the above observations to get

- (4.7) dimC UC(A) = dimC Kerσ = d − dimC Imσ ≥ d − r.


Thus, by Lemma 3.3, we obtain a bound for δ(A) depending on the system (4.2), but not on A. This completes the proof of the lemma.

Remark 4.1. The idea of constructing (F,φ) comes from [PS], where van der Put and Singer construct a Picard–Vessiot ring for the system (4.2), which corresponds to a Picard–Vessiot extension in the case of diﬀerential equations. For the details, see [PS].

Proof of Theorem 2.1 and Corollary 2.1. Let Ai = t(Ai1,...,Aim)

- (i ∈ Z+) and r be as in Theorem 2.1. Since (4.1) with d = m, φ = J, P = P, and A1 = A1 corresponds to the deﬁnition of Ai+1 given in (2.2), we see by the ﬁrst assertion of Lemma 4.1 that the ﬁrst r vectors A1,...,Ar are linearly independent over K(z). Then, by the second assertion of Lemma 4.1,

we have δ(A) = O(1) for the r × m matrix A = (Aij), where the implied constant depends only on the system (2.1). We now apply Lemma 3.1 by taking a common denominator D of all entries of A into account, where deg D = O(1) and ordD = O(1). This means that we set aij = DAij and li = DLi in Lemma 3.1. Since, by the deﬁnition (2.2), deg aij ≤ n + O(1) and ordli = ordl1, and since δ(DA) = δ(A) = O(1), we obtain the desired bound for ordL1 given in (2.3). This completes the proof of Theorem 2.1.

Under the assumption of Corollary 2.1, it follows directly from Theorem 2.1 that the dimension of the K(z)-vector space generated by Ai (i ∈ Z+) is m. Then, as noted above, the ﬁrst m vectors A1,...,Am are linearly independent over K(z). Thus Corollary 2.1 is proved.

Proof of Theorem 2.2 and Corollary 2.2. Let Ai= t(−Ai,0,Ai,1,...,Ai,m)

- (i ∈ Z+) and r be as in Theorem 2.2. Then (4.1) with d = m + 1, φ = J,


P = t( P−1), and A1 = A1 corresponds to (2.6). The remaining part of the proof, using Lemma 3.2 instead of Lemma 3.1, is completely similar to the corresponding part of the proof of Theorem 2.1. The deduction of Corollary 2.2 from Theorem 2.2 is also similar to that of Corollary 2.1 from Theorem 2.1. This completes the proof of Theorem 2.2 and its corollary.

Remark 4.2 (A variant for Mahler functions). We here explain brieﬂy a variant of Theorem 2.2 for certain Mahler functions (see [Nis]). Let J be an endomorphism of K(z), or more generally of K((z)), deﬁned by

J(a) := a(zh), a ∈ K((z)), where h ∈ Z+, h ≥ 2. In the theory of Mahler functions (of one variable) we consider solutions of certain (systems of) functional equations involving the transformation J. In particular, we can consider the system (2.4) with

- J instead of J, namely, Jy = Py + b.


In this setting the statement of Theorem 2.2 with J instead of J remains valid. To show this we ﬁrst note that Lemma 4.1 still holds upon replacing an automorphism φ of K(z) with an endomorphism φ of K(z). In fact, by the remark at the end of the Appendix, we do not need any essential change in the proof. Hence, by the inequality (3.3) in Lemma 3.2, we obtain

r−1

r−1

hi min

hi max

ordL1j ≤

deg A1j + O(1), which implies the desired assertion.

j

j

i=0

i=0

5. Linear independence results for function values. Let K be an algebraic number ﬁeld of degree κ over Q. In the following we shall consider arithmetic properties of certain analytic solutions of the q-diﬀerence equation

- (5.1) zsy(qz) = a(z)Cy(z) + b(z),


where s ∈ Z+, C ∈ GL(m,K), a(z) ∈ K[z] satisﬁes a(0) = 0 and t := deg a(z) ≤ s. Further, let u = deg b(z) ≤ s denote the maximum of the degrees of the components of b(z) ∈ K[z]m.

We shall now introduce the notations to be used in our arithmetic results. If the ﬁnite place v of K lies over the prime p, we write v |p, and for an inﬁnite place v of K we write v |∞. We normalize the absolute value | |v of K so that

|p|v = p−1 if v |p, |x|v = |x| if v |∞,

where | | denotes the ordinary absolute value in Q. By using the notation

α v = |α|κvv/κ, κv = [Kv : Qv], the product formula has the form

α v = 1 ∀α ∈ K∗. The height H(α) of α is deﬁned by the formula

v

α ∗v, α ∗v = max{1, α v},

H(α) =

v

and the height H(α) of the vector α = t(α1,...,αm) ∈ Km is given by H(α) =

α ∗v, α ∗v = max

{1, αi v}.

i=1,...,m

v

Further, for any place v of K, and q ∈ K∗ with q v = 1, we deﬁne the number

log H(q) log q v

l = lq =

.

From now on we assume that v is a place of K and q ∈ K∗ is such that q v &lt; 1 (implying λ ≤ −1). Then, as we prove in Section 7, the equation (5.1) has a unique solution f(z) with components fi(z) converging in some neighbourhood of the origin in Kv, and using (5.1) we deﬁne fi(z) for all z ∈ Kv satisfying a(qkz) = 0 for all k = 0,1,.... We are interested in linear independence of the values of these functions.

To state our result we choose 0 &lt; δ &lt; 1, and deﬁne

A(τ) = sτ2/2 + mτ + K, B(τ) = sτ2/2 + (m + 1 − δ)τ, where

K = m2/2 + ((m + 1 − δ)3 − m3)/(6δ). Let

- (5.2) µ = µ(̺0) =

B(̺0) B(̺0) + λA(̺0)

, where ̺0 is the positive solution of

- (5.3) s(1 − δ)̺2 + (s(1 − δ)δm − 2sK)̺ − (sδm + 2(m + 1 − δ))K = 0. Note that B(̺0) &gt; A(̺0). Then we have

Theorem 5.1. Assume that the functions 1,f1(z),...,fm(z) are linearly independent over K(z), and let α ∈ K∗ satisfy a(αqk) = 0, k = 0,1,.... If

- (5.4) −


B(̺0) A(̺0)

&lt; λ ≤ −1,

then the numbers 1,f1(α),...,fm(α) belonging to Kv are linearly independent over K. Further, there exist positive constants C, D, H0 depending on (5.1), α and δ such that for all l = t(l0,l1,...,lm) ∈ Km+1 \ {0}, we have

- (5.5) |l0 + l1f1(α) + ··· + lmfm(α)|v &gt;

C Hµκ/κvHD(logH)−1/2

, where H = max(H(l),H0) and µ is given in (5.2).

Clearly the condition (5.4) restricts the choice of q, but already λ = −1 contains several interesting cases, for example the following:

- 1. K = Q or an imaginary quadratic ﬁeld, v is the inﬁnite place of K, and q = 1/r, r v &gt; 1, r ∈ ZK, the ring of integers in K;
- 2. K = Q, v = p, and q = pl, l ∈ Z+;
- 3. q is a negative power of a PV-number, for example in K = Q(√5), q1 = (1 + √5)/2, q = q1l, l ∈ Z−.


To give a more precise idea of µ we consider the values λ = −1 and δ = 1/2. Then we have (see Section 9)

- (5.6) µ ≤

8m 8m − 1

(8sm2 + (s + 4)m + s/3 + 2).

Theorem 5.1 generalizes and improves Theorem 1 of [Va¨¨a] (see also [AV3] for other earlier results generalized by our theorem).

Let q,s and a(z) be as above, and let α1,...,αm be nonzero elements of K satisfying

- (5.7) αi/αj = qn for all i = j, n ∈ Z. Let

a(z) =

t

ν=0

aνzν, a0at = 0. If deg a(z) = s, assume further that for all i = 1,...,m and n = s,s+1,...,

- (5.8) αiqn = as.


Further, we use the notations [a(z)]0 = 1 and [a(z)]n = a(z)a(qz)···a(qn−1z) for all n ∈ Z+. In Corollary 5.1 we consider the functions

qs(n+12 )zsn [a(qz)]n

∞

nν(qµαj)n, where j = 1,...,m; µ = 0,1,...,s − 1; ν = 0,1,...,l − 1.

fjµν(z) =

n=0

Corollary 5.1. Let α1,...,αm be as above, and let α ∈ K∗ satisfy a(αqk) = 0, k = 1,2,.... Assume further that the condition (5.4) of Theorem 5.1 is satisﬁed with m replaced by M = msl. Then the M + 1 num-

bers 1,fjµν(α) belonging to Kv are linearly independent over K and have a linear independence measure given in Theorem 5.1.

If we deﬁne ϕµ(z) =

qs(n+12 ) [a(q)]n

∞

(qµz)n, µ = 0,1,...,s − 1,

n=0

and for ν = 0,1,...,

qs(n+12 )nν [a(q)]n

∞

ν

d dz

(qµz)n,

ϕµ(z) =

ϕµν(z) = z

n=0

then Corollary 5.1 implies

Corollary 5.2. Let α1,...,αm be as above and assume that a(qk) = 0, k = 1,2,.... Assume further that the condition (5.4) of Theorem 5.1 is satisﬁed with m replaced by M = msl. Then the M +1 numbers 1,ϕµν(αj), j = 1,...,m; µ = 0,1,...,s − 1; ν = 0,1,...,l − 1, belonging to Kv are linearly independent over K and have a linear independence measure given in Theorem 5.1.

In the special case a(z) = (1 − b1z)···(1 − btz), t &lt; s, with bi ∈ K∗ this corollary follows from Theorem 1 of [SV] which generalizes earlier results of Stihl [Sti] and Katsurada [Kat]. There the explicit Pade´ approximation construction is used and the dependence on H in the measure is better than in our more general result.

6. A theorem on linear independence measure. In this section our aim is to formulate and prove a general theorem to be used in the proof of Theorem 5.1. Assume that we have a sequence of linear forms

- (6.1) Ln,T = Bn,TΘ + An,T of Θ = t(Θ1,...,Θm) ∈ Kmv , where Bn,T ∈ K, An,T = t(An,T,1,...,An,T,m) ∈ Km and Ln,T = t(Ln,T,1,...,Ln,T,m). Let

- (6.2) max{ Bn,T ∗w, An,T ∗w} ≤ Pw(n,T) ∀w,

- (6.3) Ln,T v ≤ Rv(n,T),

and let ̺1, ̺2 with ̺1 &lt; ̺2 and c4 be positive constants independent of n such that

- (6.4) ∆n,T =


−Bn,T −Bn,T+1 ... −Bn,T+m An,T,1 An,T+1,1 ... An,T+m,1 ..................................

= 0

An,T,m An,T+1,m ... An,T+m,m

with some integer T ∈ [̺1n,̺2n − m] for all n ≥ c4. (Here and later on, ci’s are positive constants independent of n.)

Now we suppose that the assumptions (6.2)–(6.4) are valid with

- (6.5) Pw(n,τn) ≤ cn5H(q)A(τ)n2, c5 ≥ 1,
- (6.6) Rv(n,τn) ≤ cn6 q Bv (τ)n2, c6 ≥ 1,

for all ̺1 ≤ τ ≤ ̺2. In (6.5) and (6.6) we also suppose that A(τ) and B(τ) are bounded positive functions on the interval ̺1 ≤ τ ≤ ̺2 satisfying

- (6.7) B(τ) + λA(τ) ≥ c7 with some c7 &gt; 0. Further we deﬁne

µ(τ) =

B(τ) B(τ) + λA(τ)

, µ = sup

̺1≤τ≤̺2

µ(τ).

Theorem 6.1. If the above assumptions (6.4)–(6.7) are valid, then there exist positive constants C, D and H0 depending on the numbers Θ1,...,Θm and ̺1, ̺2, c4, c5, c6 and c7 such that

- (6.8) |β0 + β1Θ1 + ··· + βmΘm|v &gt;

C Hµκ/κvHD(logH)−1/2

for all β = t(β0,β1,...,βm) ∈ Km+1 \ {0} with H = max{H(β),H0}. Proof. Let

Λ := β0 + β1Θ1 + ··· + βmΘm. Using (6.1) we have

- (6.9) Bn,TΛ = Bn,Tβ0 − β,An,T + β,Ln,T = Gn,T + β,Ln,T ,


w

where β = t(β1,...,βm) and Gn,T = Bn,Tβ0 − β,An,T .

From the determinant condition (6.4) it follows that Gn,T′ = 0 with some integer T′ ∈ [̺1n,̺2n]. Thus we may use the product formula and (6.9) to get

Gn,T′ w = Bn,T′Λ − β,Ln,T′ v

1 =

- (6.10) Gn,T′ w

≤ ( β vRv(n,T′) + Λ vPv(n,T′))2κ

w =v

Pw(n,T′)

w =v

β ∗w.

By choosing T′ = τn, where τ ∈ [̺1,̺2], we have

- (6.11) 1 ≤ cn6 q Bv (τ)n2H(β)cn5H(q)A(τ)n2 + cn5 Λ vH(β)H(q)A(τ)n2 ≤ S(n,τ) + W(n,τ),


w

w =v

where

S(n,τ) = 2−1cn8H(β) q (vB(τ)+λA(τ))n2, W(n,τ) = cn5 Λ vH(β)H(q)A(τ)n2.

Now we proceed in the usual way (see e.g. [Mat, formulae (3.22)–(3.28)]). Choosing H large enough, say H ≥ H0, and using (6.7) we can ﬁnd a largest n1 ≥ c4 such that

- (6.12) S(n1,τ) ≥ 1/2. Consequently, (6.12) implies
- (6.13) W(n1 + 1,τ) &gt; 1/2. First we use the inequality (6.12) to get

(B(τ) + λA(τ))n21 +

log c8 log q v

n1 +

log H(β) log q v ≤ 0,

which implies the bounds

- (6.14) n1 ≤ c9 + −log H(β) (B(τ) + λA(τ))log q v

and

- (6.15) n21 ≤ c29 + 2c9 −log H(β) (B(τ)+λA(τ))log q v −

log H(β) (B(τ)+λA(τ))log q v

. Then using (6.13) and the bounds (6.14), (6.15) we get

- (6.16) 1/2 &lt; Λ vH(β)cn101H(q)A(τ)n21


√

&lt; Λ vH(β)c11H(β)−λA(τ)/(B(τ)+λA(τ))+c12/

logH(β),

where c11 = c11(τ) and c12 = c12(τ) are bounded by the assumption (6.7). The estimate (6.16) is valid for some ̺1 ≤ τ ≤ ̺2 and hence the choice

B(τ) B(τ) + λA(τ)

µ = sup

̺1≤τ≤̺2

proves (6.8).

7. A construction by Siegel’s lemma. By setting

- a(z) =

t

ν=0

aνzν, a0at = 0,

- b(z) =


u

∞

fνzν, we see that y = f satisﬁes (5.1) if and only if

bνzν, f(z) =

ν=0

ν=0

min(t,ν)

fν = −a−0 1C−1bν − a−0 1

- (7.1) ajfν−j, 0 ≤ ν &lt; s,


j=1

t

fν = −a−0 1C−1(bν−qν−sfν−s) − a−0 1

- (7.2) ajfν−j, ν ≥ s,


j=1

- where bν = 0 for all ν &gt; u. If v is a place of K such that |q|v &lt; 1, it follows that
- (7.3) fν v ≤ cν13+1

for some constant c13 ≥ 1 depending on v and (5.1). Furthermore, the recursion (7.2) implies that for any place w,

- (7.4) fν w ≤ (2m + t)δ(w)ν ζ1 νw+1 q ∗w(ν2), where δ(w) = 1 if w |∞, δ(w) = 0 if w is ﬁnite, and ζ1 is a constant vector with coordinates in K depending on (5.1) (as are also other ζi later).

Thus it follows that (5.1) has a unique analytic solution f(z) with components fi(z) converging in a neighbourhood of the origin in Kv. By using (5.1) these can be continued and we have fi(z) ∈ Kv for all z ∈ K satisfying a(qkz) = 0, k = 0,1,.... Furthermore, for all those z,

f(z) = −

∞

n=0

qs(n2)zsn [a(z)]n+1

(C−1)n+1b(qnz).

We now construct Pade´ type approximations of the second kind for the components of f(z). These are given in the following

Lemma 7.1. Suppose that 0 &lt; δ &lt; 1, and let n denote a positive integer. There exist polynomials B(z) and Ai(z), i = 1,...,m, in K[z] of degree ≤ mn, not all identically zero, such that the components Li(z) of

L(z) = B(z)f(z) + A(z), A(z) = t(A1(z),...,Am(z)), satisfy

- (7.5) ordLi(z) ≥ σ := (m + 1)n − [δn].

Furthermore, if η = ((m + 1 − δ)3 − m3)/(6δ) and a place v0 is given, the following estimates are valid (in H(B) and |B|v we denote by B the vector having the coeﬃcients of B(z) as components):

- (7.6) H(B) ≤ 2O(n)H(q)ηn2, B w ≤ 1 for all w = v0, and
- (7.7) A ∗w ≤ cδ14(w)n ζ2 nw q ∗wm2n2/2H(q)ǫ(w)ηn2, where ǫ(v0) = 1 and ǫ(w) = 0 if w = v0. If v = v0, then

- (7.8) L(z) v ≤ 2δ(v)O(n)cσ13+1 z σv for all z v &lt; 1/(2c13). The constants in O(n) depend on the system (5.1).


Proof. Write B(z) = mnj=0 bjzj with unknown coeﬃcients bj. Then

∞

B(z)f(z) =

ν=0

min(ν,mn)

bjfν−j zν,

j=0

and

- (7.9)


mn

bjfν−j = 0, mn + 1 ≤ ν ≤ σ − 1,

j=0

is a set of m(n−[δn]−1) linear homogeneous equations in mn+1 unknowns bj. By (7.4),

w

max

0≤j≤mn

fν−j w ≤

w

2δ(w)O(ν) ζ1 νw+1 q ∗w(ν2) ≤ 2O(n)H(q)(ν2),

and therefore the use of Siegel’s lemma in the form given by [Bom] implies the existence of a polynomial B(z) = 0 satisfying (7.9) and

ν=mn+1 (ν2)/(mnδ) ≤ 2O(n)H(q)ηn2.

σ−1

H(B) ≤ 2O(n)H(q)m

Furthermore, we may choose B(z) in such a way that B w ≤ 1 for all w = v0.

By deﬁning

mn

ν

bjfν−j zν,

A(z) = −

ν=0

j=0

we then obtain ordLi(z) ≥ σ for the components of L(z) = B(z)f(z) + A(z). The bound for the components of A(z) follows from

ν

≤ (ν + 1)δ(w) B w max

bjfν−j

fν−j w

0≤j≤ν

w

j=0

≤ cδ14(w)n ζ2 nw q ∗wm2n2/2H(q)ǫ(w)ηn2, 0 ≤ ν ≤ mn, where we used (7.4) and (7.6). Finally, if v = v0 and z v &lt; 1/(2c13), then

mn

∞

bjfν−j zν

L(z) v =

v

ν=σ

j=0

∞

(mn + 1)δ(v)cν13+1 z νv ≤ 2δ(v)O(n)cσ13+1 z σv by (7.3). This proves Lemma 7.1.

≤

ν=σ

8. Nonvanishing lemma. Set B0(z) = B(z), A0,i(z) = Ai(z) and L0,i(z) = Li(z) with i = 1,...,m, where B(z), Ai(z) and Li(z) are given in Lemma 7.1, and deﬁne

L0(z) := t(L0,0(z),...,L0,m(z)), A0(z) = t(A0,0(z),...,A0,m(z)),

where A0,0(z) = −B0(z) and L0,0(z) ≡ 0. We now construct inductively Bk(z), Ak(z) and Lk(z) with k = 1,2,... as in (2.6) but with a slight modiﬁcation. It follows from (5.1) that y = t(1,f1,...,fm) satisﬁes the homogeneous q-diﬀerence equation

zs t0 b(z) a(z)C

- (8.1) zsJ( y) = C y, C =


.

Hence z−s C plays the role of P in Theorem 2.2. Since the inverse of z−s C contains rational components with the denominator a(z), we deﬁne

a(z) t0 −C−1b(z) zsC−1

Q := a(z)zs C−1 =

and use it instead of the inverse of z−s C. Therefore, Lk(z) here is deﬁned inductively by

- (8.2) Lk := QJ( Lk−1) = Bk y + Ak, k ∈ Z+, where
- (8.3) Ak = QJ( Ak−1), Bk = a(z)J(Bk−1).

By deﬁnition the ﬁrst component of Ak is −Bk and that of Lk is 0. We then set

∆k(z) =

−Bk(z) −Bk+1(z) ... −Bk+m(z) Ak,1(z) Ak+1,1(z) ... Ak+m,1(z) ..................................... Ak,m(z) Ak+1,m(z) ... Ak+m,m(z)

, k = 0,1,...,

for which the recursion ∆k(z) = (det Q(z))J∆k−1(z) holds. Thus we have

- (8.4) ∆k(z) = [det Q(z)]k∆0(qkz) = [zsa(z)C−1]k∆0(qkz). By Corollary 2.2 and the construction of Lemma 7.1 it follows that
- (8.5) ∆0(z) = 0

for all n ≥ c16, if the functions 1,f1(z),...,fm(z) are linearly independent over K(z).

To estimate deg ∆0(z) we note that using the recursions (8.3) we obtain deg Bi(z) ≤ mn + it and deg Ai(z) ≤ mn + is. Therefore

deg ∆0(z) ≤ (m + 1)mn +

m + 1 2

s.

Since ord Li(z) ≥ σ + is, ord∆0(z) ≥ mσ + m2 s. These estimates give

- (8.6) deg ∆0(z) − ord∆0(z) ≤ δmn + c17 if n ≥ c16. Thus, if α = 0 and k ≥ 0 is ﬁxed,
- (8.7) ∆0(qk+lα) = 0


for some

- (8.8) 0 ≤ l ≤ δmn + c17. Thus we obtain

Lemma 8.1. Let a(αqk) = 0 for all k = 0,1,..., and let the functions 1,f1(z),...,fm(z) be linearly independent over K(z). Then for any ̺ &gt; 0 there exists an integer T satisfying

- (8.9) ̺n ≤ T ≤ (̺ + δm)n + c17,
- (8.10) ∆T(α) = 0, if α = 0 and n ≥ c16.

We shall also need the following consequence of the recurrences (8.3) and Lemma 7.1.

Lemma 8.2. Let α ∈ K∗. For all w we have

- (8.11) Bk(α) w ≤ 2δ(w)O(n) ζ3 Ow(n) q ∗wkmn+tk2/2H(q)ǫ(w)ηn2,

- (8.12) max( Aki(α) w) ≤ 2δ(w)O(n) ζ4 Ow(n) q ∗wkmn+m2n2/2+sk2/2H(q)ǫ(w)ηn2.

Further, if v = v0 and n ≥ c19, then

- (8.13) Lki(α) v ≤ 2O(n) q kσv +sk2/2.


The constants in O(n) here (and in the next section) depend only on the system (5.1), α and ̺.

9. Proof of Theorem 5.1. We shall use Theorem 6.1 and Lemmas 8.1 and 8.2 in our proof. From Lemmas 8.1 and 8.2 it follows that, for any constant ̺ &gt; 0, we may apply Theorem 6.1, where

- (9.1) [̺1,̺2] = [̺,̺ + δm] (taking n large enough, ̺ + δm + (c17 − m)/n approaches ̺ + δm) and


Pw(T) = 2δ(w)O(n) ζ5 Ow(n) q ∗wTmn+sT2/2+m2n2/2+ǫ(w)ηn2, Rw(T) = 2O(n) q v Tσ+sT2/2.

Therefore, by writing T = τn, we have

- A(τ) = sτ2/2 + mτ + K, K = m2/2 + ((m + 1 − δ)3 − m3)/(6δ),
- B(τ) = sτ2/2 + Lτ, L = m + 1 − δ.


The minimum value of A(τ)/B(τ), τ &gt; 0, is reached at τ0 satisfying

s 2

(1 − δ)τ02 − sKτ0 − KL = 0.

- (9.2)


Hence the optimal value of µ = max

B(τ) B(τ) + λA(τ)

= max{µ(̺),µ(̺ + δm)} will be attained when

̺≤τ≤(̺+δm)

- (9.3) A(̺0)/B(̺0) = A(̺0 + δm)/B(̺0 + δm), ̺0 ≤ τ0 ≤ ̺0 + δm, where the unique positive solution of (9.3) satisﬁes the equation


s(1 − δ)̺20 + (s(1 − δ)δm − 2sK)̺0 − (sδm + 2(m + 1 − δ))K = 0. Here we note that, if 0 &lt; B(̺0)/A(̺0) + λ, then 0 &lt; B(τ)/A(τ) + λ for all τ ∈ [̺0,̺0 + δm]. This completes the proof of Theorem 5.1.

Finally, we prove (5.6). Let δ = 1/2 and λ = −1. Then

τ0 ≥ ̺0 ≥ 4K − m/2 =: ̺∗, m &lt; ̺∗/(4m). Because the function A(τ)/B(τ) is decreasing on the interval (0,τ0) we get

2(s̺∗2 + (2m + 1)̺∗) 2̺∗ − 4K

µ = µ(̺0) ≤ µ(̺∗) =

2(s̺∗2 + (2m + 1)̺∗) ̺∗ − m/2 ≤

2(s̺∗ + 2m + 1) 1 − 1/(8m)

=

8m 8m − 1

(8sm2 + (s + 4)m + s/3 + 2).

=

10. Proof of Corollary 5.1. We shall start from the q-functions f(z) = f(z,α) =

qs(n+12 )zsn [a(qz)]n

∞

αn satisfying the q-diﬀerence equation

n=0

- (10.1) α(qz)sf(qz) = a(qz)f(z) − a(qz). Further, set


ν

∂ ∂α

fν(z,α) = α

f(z,α) and

- (10.2) fjµν(z) = fν(z,qµαj) =

∞

n=0

qs(n+12 )zsn [a(qz)]n

nν(qµαj)n, where j = 1,...,m; µ = 0,1,...,s − 1; ν = 0,1,...,l − 1. We then have

Lemma 10.1. The functions (10.2) satisfy a system of q-diﬀerence equations

- (10.3) qµαj(qz)sfjµν(qz) = a(qz)


ν

(−1)ν−i

i=0

ν i

fjµi(z) + (−1)ν+1 .

Proof. By writing fν(z) = fν(z,α) we have

qs(n+22 )zs(n+1) a(qz)a(q2z)···a(qn+1z)

∞

nναn+1

α(qz)sfν(qz) = a(qz)

n=0

qs(n+12 )zsn a(qz)···a(qnz)

∞

(n − 1)ναn

= a(qz)

n=1

qs(n+12 )zsn a(qz)···a(qnz)

ν

∞

ν i

niαn

(−1)ν−i

= a(qz)

n=1

i=0

ν

ν i

= a(qz) (−1)ν(f0(z) − 1) +

(−1)ν−i

fi(z)

i=1

ν

ν i

fi(z) + (−1)ν+1a(qz),

(−1)ν−i

= a(qz)

i=0

which implies (10.3). Lemma 10.1 tells us that f = t(f0(z),f1(z),...,fν(z)) satisﬁes α(qz)sJf = a(qz)Pf + a(qz)b

where P is a nonsingular constant matrix and b=t(−1,1,−1,1,...,(−1)ν+1). Also, we note that the system (10.3) is of the type (5.1). Therefore Corollary 5.1 follows from Theorem 5.1 immediately, once we prove the following

Lemma 10.2. The msl + 1 functions

- (10.4) 1, fjµν(z), j = 1,...,m; µ = 0,1,...,s − 1; ν = 0,1,...,l − 1, are linearly independent over K(z).

Proof. Let us ﬁrst show that the functions

- (10.5) 1, fjµ(z) (j = 1,...,m; µ = 0,1,...,s − 1)

are linearly independent over K(z), where fjµ(z) = fjµ0(z). Assume, on the contrary, that these functions are linearly dependent over K(z). So suppose we have a nontrivial relation

- (10.6) F(z) = F0(z) +


m

s−1

Fjµ(z)fjµ(z),

Fj(z) = 0, Fj(z) =

µ=0

j=1

with F0,Fjµ ∈ K[z] such that N = #{(j,µ) | Fjµ = 0}

is minimal. Further deﬁne Λj = {µ | Fjµ = 0} and Λ = {j | Λj = ∅}. Under these notations we can rewrite the above linear dependence relation as

- (10.7) F(z) = F0(z) + j∈Λ

Fj(z) = 0, Fj(z) =

µ∈Λj

Fjµ(z)fjµ(z).

In what follows, for each j ∈ Λ, we denote by sj the maximal element of Λj. Claim 1. For each j ∈ Λ there exist dj0,...,djsj ∈ K with djsj = 1

such that

- (10.8) zsjFj(z) = Fjsj(z)

sj

µ=0

djµzµfjµ(z).

Proof of Claim 1. If sj = 0 or djµ = 0 for all µ &lt; sj, then the claim holds. Therefore, our task is to show that, for each nonnegative integer µ with µ &lt; sj and Fjµ = 0, there exists djµ ∈ K such that

- (10.9) zsjFjµ(z) = djµzµFjsj(z). It follows from (10.3) that for each k ∈ Λ,


sk

qsk−µFkµ(qz)(fkµ(z) − 1)

qskαk(qz)sFk(qz) = a(qz)

µ=0

sk

qsk−µFkµ(qz)fkµ(z) (modK[z]).

≡ a(qz)

µ=0

Hence, by setting Sj = S − sj with the maximum S of sj’s and βj = (α1 ···αm)/αj, the identity

qSjβja(qz)Fjsj(qz) · F(z) − Fjsj(z) · qSα1 ···αm(qz)sF(qz) = 0 (following from (10.7)) can be expressed as

Gkµ(z)fkµ(z),

Gk(z) = 0, Gk(z) =

G0(z) +

µ∈Λk

k∈Λ

where G0,Gkµ ∈ K[z] with Gjµ(z) = qSjβja(qz){Fjsj(qz)Fjµ(z) − qsj−µFjµ(qz)Fjsj(z)}. Since Gjsj = 0, by the minimality of N, all the Gkµ’s are 0. In particular,

Fjsj(qz)Fjµ(z) − qsj−µFjµ(qz)Fjsj(z) = 0 (µ ∈ Λj, µ = sj), or equivalently

Fjµ(qz) Fjsj(qz)

Fjµ(z) Fjsj(z)

= qsj−µ

(µ ∈ Λj, µ = sj).

Since Fjµ(z)/Fjsj(z) has an isolated singularity at z = 0, its Laurent series expansion about this point implies that Fjµ(z)/Fjsj(z) = djµzµ−sj with some djµ ∈ K, as desired. Hence Claim 1 is proved.

Set

gj(z) =

sj

djµzµfjµ(z) (j ∈ Λ).

µ=0

Then, by (10.3), we have the following q-diﬀerence equation for gj(z):

- (10.10) αj(qz)sgj(qz) = a(qz)(gj(z) − Qj(z)), Qj(z) =

sj

µ=0

djµzµ.

Claim 2. None of the functions gj(z) is a polynomial.

Proof of Claim 2. Assume, on the contrary, that gj(z) is a polynomial of degree n. Since a(0) = 0, gj(z) − Qj(z) is divisible by zs in K[z]. By comparing both sides of (10.10) this implies that either gj(z) = Qj(z) or n ≥ s. The former gives gj(qz) = 0 by (10.10), which is inconsistent with gj(z) = Qj(z) = 0. The latter gives, by comparing the degrees of both sides of (10.10), deg a = s and αjqn = as, which contradicts (5.8). This proves Claim 2.

We can now conclude the proof that the functions (10.5) are linearly independent over K(z). In fact, by Claim 1, we have

zSF(z) = zSF0(z) +

j∈Λ

zSjFjsj(z)gj(z) = 0.

However, by Claim 2, it follows completely analogously to the proof of Lemma 1 of [AV1] that this is not the case.

We next show our lemma in full generality. Assume, on the contrary, that the functions (10.4) are linearly dependent over K(z). Take a nontrivial linear dependence relation

- (10.11) G(z) = F0(z) +


l−1

m

s−1

Fjµν(z)fjµν(z) = 0

ν=0

µ=0

j=1

so that the number L deﬁned by

m

s−1

L =

ljµ

µ=0

j=1

is minimum, where ljµ for each (j,µ) is deﬁned to be the maximal element of the set {ν | Fjµν = 0}, or zero if this set is empty. Since L ≥ 1, we can take j,sj and lj with 1 ≤ j ≤ m,0 ≤ sj ≤ s− 1 and 1 ≤ lj ≤ l −1 such that

Fjsjlj = 0, Fjsjν = 0 (ν = lj + 1,...,l − 1).

For simplicity, we write fjsjν = fν and Fjsjν = Fν for 0 ≤ ν ≤ lj. Then, by (10.3) and (10.11),

a(qz)Flj(qz) · G(z) − Flj(z) · qsjαj(qz)sG(qz) = 0

can be expressed in the form similar to (10.11), with a nonnegative integer L′ corresponding to L in this expression. Since the coeﬃcient of flj(z) in this expression is zero, L′ is smaller than L. Let us show that the coeﬃcient of flj−1(z), say c(z), is not zero. This will contradict the minimality of L and prove Lemma 10.2. In fact, by setting h(z) = Flj−1(z)/Flj(z), we have c(z) = a(qz)(Flj(qz)Flj−1(z) + ljFlj(qz)Flj(z) − Flj−1(qz)Flj(z))

= a(qz)Flj(z)Flj(qz)(h(z) + lj − h(qz)),

where h(z) + lj − h(qz) = 0 since lj = 0. This completes the proof of Lemma 10.2.

Remark 10.1. Let A(x) and B(x) be any polynomials. Then the q-series

∞

yn

G(y) =

n=0

satisﬁes the q-diﬀerence equation

n−1

B(qk) A(qk)

k=0

- (10.12) {A(J/q) − yB(J)}G(y) = A(1/q), where J = Jy. Put now

B(x) = (qzx)s, A(x) = a0 + a1(qzx) + ··· + at(qzx)t, where s ∈ Z+, t ≤ s, and a0at = 0. Then

G(y) =

∞

n=0

yn

n−1

k=0

(zqk+1)s a(zqk+1)

satisﬁes, by (10.12),

- (10.13) a0G(y) + a1zG(qy) + ··· + atztG(qty) − y(qz)sG(qsy) = a(z), where a(z) = a0 + a1z + ··· + atzt. If for any α ∈ K∗ we deﬁne
- (10.14) gi(z) = G(qiα) =


qs(n+12 )zsn a(qz)···a(qnz)

∞

(qiα)n, i = 0,1,...,s,

n=0

then (10.13) implies

t

aizigi(z) − α(qz)sgs(z) = a(z).

i=0

Hence the functions 1 and (10.14) are linearly dependent over K(z). In particular, if t = s and αqs = as, then 1,g0,g1,...,gs−1 are linearly dependent over K(z) and satisfy

s−1

aizigi(z) = a(z).

i=0

11. Appendix. In this appendix, for the convenience of the readers, we supply the proof of the following fundamental Lemma 11.1 on a linear homogeneous diﬀerence system and its Corollary 11.1 for a linear homogeneous diﬀerence equation; the latter has been used in the proof of Lemma 4.1.

Lemma 11.1. Let (F,φ) be a diﬀerence ﬁeld whose constant ﬁeld is C, and let φ(y) = Py be a linear homogeneous diﬀerence system, where P ∈ GL(m,F). Then a set y1,...,yr ∈ Fm of solutions of the system is linearly dependent over F if and only if it is linearly dependent over C.

Proof. Assume that the solutions y1,...,yr ∈ Fm of the system are linearly dependent over F. We shall show that they are linearly dependent over C. We may assume that any r − 1 vectors among yi’s are linearly independent over F. Let diyi = 0 be a linear dependence relation over F, where we may assume that d1 = 1. Making φ act on both sides of this relation, we have by the diﬀerence system P φ(di)yi = 0. Since P is nonsingular, we obtain φ(di)yi = 0. We then subtract the resulting relation from the original one to get ri=2(di −φ(di))yi = 0, which means φ(di) = di by the assumption on yi’s. This shows our desired assertion. Thus the lemma is proved.

The following corollary to Lemma 11.1 on a linear homogeneous diﬀerence equation is an analogue of Lemma 1.2 in Chapter III, §1 of [DGS] on a linear homogeneous diﬀerential equation.

Corollary 11.1. Let (F,φ) and C be as in Lemma 11.1, and let L =

r k=0 dkφk be a linear homogeneous diﬀerence operator over F, where di ∈ F

with dr = 0. Then the dimension of the set of solutions y ∈ F of Ly = 0 as a C-vector space is at most r.

Proof. Take the maximum integer s for which dr−s = 0, and deﬁne a linear homogeneous diﬀerence operator L over F by

s

dr−kφs−k.

L =

k=0

Then the set of solutions of Ly = 0 is exactly that of Ly = 0. We may assume dr = 1; then for any solution y ∈ F of Ly = 0, the vector y deﬁned by y = t(y,φ(y),...,φs−1(y)) satisﬁes φ(y) = Py, where

  .

  

0 1 ··· 0

... .

. .

P =

0 0 ··· 1 −dr−s −dr−s+1 ··· −dr−1

Since P ∈ GL(s,F), and since y is the ﬁrst component of y, the assertion of the corollary follows directly from Lemma 11.1.

Remark 11.1. Both Lemma 11.1 and its corollary remain valid for a pair (F,φ) with F a ﬁeld and φ an endomorphism of F, under the notations used in diﬀerence ﬁelds. Though there is no change in the proofs, we note a point in the proof of Corollary 11.1. Namely, to ensure that the set of solutions of Ly = 0 is exactly that of Ly = 0, we use the inverse of the isomorphism φr−s from F to φr−s(F).

Note added in proof. Daniel Bertrand has informed us about his recent work [Be], where he obtains independently a result (Corollary of Theorem 1) analogous to our Theorem 2.1.

Acknowledgments. The authors are indebted to the anonymous referee for the careful reading of the manuscript.

References

[AM] M. Amou and T. Matala-aho, On Diophantine approximations of the solutions of q-functional equations II, submitted. [AV1] M. Amou and K. V¨a¨an¨anen, An analogue of Shidlovskii’s lemma for certain qdiﬀerence equations, Aequationes Math. 65 (2003), 93–101.

[AV2] —, —, On linear independence of theta values, Monatsh. Math. 144 (2005), 1–11. [AV3] —, —, Linear independence of the values of q-hypergeometric series and related

functions, Ramanujan J. 9 (2005), 317–339. [Be] D. Bertrand, Multiplicity estimates for q-diﬀerence operators, in: Diophantine Geometry, Scuola Norm. Sup. Pisa, to appear. [Bom] E. Bombieri, On G-functions, in: Recent Progress in Analytic Number Theory, Vol. 2 (Durham, 1979), Academic Press, London, 1981, 1–67.

[CC] D. V. Chudnovsky and G. V. Chudnovsky, Applications of Pad´e approximations to diophantine inequalities in values of G-functions, in: Lecture Notes in Math. 1135, Springer, 1985, 9–51.

[DGS] B. Dwork, G. Gerotto, and F. J. Sullivan, An Introduction to G-Functions, Ann. of Math. Stud. 133, Princeton Univ. Press, 1994. [Kat] M. Katsurada, Linear independence measures for values of Heine series, Math.

Ann. 284 (1989), 449–460. [Lan] S. Lang, Introduction to Transcendental Numbers, Addison-Wesley, 1966. [Mat] T. Matala-aho, On Diophantine approximations of the solutions of q-functional

equations, Proc. Roy. Soc. Edinburgh Sect. A 132 (2002), 639–659. [Nis] K. Nishioka, Mahler Functions and Transcendence, Lecture Notes in Math. 1631, Springer, 1996. [PS] M. van der Put and M. F. Singer, Galois Theory of Diﬀerence Equations, Lecture Notes in Math. 1666, Springer, 1997. [SV] O. Sankilampi and K. V¨a¨an¨anen, On the values of Heine series at algebraic points, Results Math., to appear. [Shi] A. B. Shidlovskii, Transcendental Numbers, de Gruyter Stud. Math. 12, de Gruyter, Berlin, New York, 1989. [Sti] Th. Stihl, Arithmetische Eigenschaften spezieller Heinescher Reihen, Math. Ann. 268 (1984), 21–41.

[V¨a¨a] K. V¨a¨an¨anen, On linear independence of the values of generalized Heine series, ibid. 325 (2003), 123–136.

Department of Mathematics Gunma University Tenjin-cho 1-5-1, Kiryu 376-8515, Japan E-mail: amou@math.sci.gunma-u.ac.jp

Department of Mathematics University of Oulu P.O. Box 3000 90014 Oulu, Finland E-mail: tma@sun3.oulu.ﬁ kvaanane@sun3.oulu.ﬁ

Received on 8.6.2006 and in revised form on 25.11.2006 (5217)

