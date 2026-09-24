ACTA ARITHMETICA

127.4 (2007)
## On Siegel–Shidlovskii’s theory for q-difference equations

by

Masaaki Amou (Kiryu), Tapani Matala-aho (Oulu) and Keijo Va¨an ¨ anen ¨ (Oulu)

Dedicated to Professor Yasuo Morita for his 60th birthday

1. Introduction. In the theory of E-functions Shidlovskii [Shi] proved
an important auxiliary result, known as Shidlovskii’s lemma. The lemma, in the abstract setting, concerns a solution y = t (f₁,..., fm)∈K[[z]] m for the system of linear homogeneous differential equations

<u>dy</u> = P y, dz where K is an arbitrary field of characteristic zero, P is an m-dimensional square matrix with entries from K(z), and f₁,..., fm ∑ are linearly indepen- dent over K(z). Then, starting from a linear form L₁ = A1jfj, A1j∈ K[z], ∑ we construct linear forms Li+1= Ai+1,jfj, Ai+1,j∈ K(z), by taking the ith derivative of L₁, where we use the differential system above. For this construction (or its slightly modified version taking the denominator of Aij away) Shidlovskii’s lemma asserts the nonvanishing of the m-dimensional de- terminant det (Aij) whenever the order of the zero of L₁ at z = 0 is greater than (m − 1) max deg A1j+ c₀, where c₀ is a positive constant depending only on the differential system. The nonvanishing of this determinant is cru- cial in proving algebraic independence of the values of E-functions. On the other hand, the Chudnovsky brothers [CC] proved a result in some sense dual to Shidlovskii’s by replacing a single linear form L₁ by simultaneous linear forms L1j= A₁₀fj+ A1j(1 ≤ j ≤ m). The result plays an essential role in the theory of G-functions. The purpose of the present paper is firstly to prove analogues of both Shidlovskii’s and Chudnovskys’ results in the context of q-difference equa-

2000 Mathematics Subject Classification: Primary 11J72; Secondary 39A13. Research of M. Amou supported in part by Grant-in-Aid for Scientific Research (No. 15540006), the Ministry of Education, Culture, Sports, Science and Technology of Japan.

[309] ©c Instytut Matematyczny PAN, 2007

310 M. Amou et al.

tions, and secondly, to apply these to obtain a linear independence measure for the values of a fairly wide class of q-series. For the first aim we take (and fix) a nonzero element q of K which is not a root of unity, and denote by J the q-difference operator on the rational function field K(z), or more generally on the Laurent series field K((z)), that is, J (a) := a(qz), a ∈ K((z)). Then we replace the differentiation operator above by the q-difference operator. It is worth noting that we may take a field K with positive characteristic provided that it contains a nonzero element q different from a root of unity, and that for the result analogous to Chudnovskys’ we may add an inhomogeneous term to our q-difference system. The first part, Sections 1–4, of the paper is organized as follows. First we state the main results of this part, Theorems 2.1 and 2.2. Since our proof formally follows the proof for the differential case, it is reasonable to isolate some arguments which are independent of such differential or difference system. That is done in Section 3. Then we give the crucial Lemma 4.1 by introducing an abstract difference system (F, φ), extending the difference field (K(z), J), and deduce our main results from it together with the results formulated in the third section. The use of the abstract difference system (F, φ) is necessary because we have no a priori knowledge of the solution space, in contrast to the classical differential case. Also, in the proof of Lemma 4.1 we use a simple fact from the fundamentals of algebraic theory of linear difference equations, proved in the appendix. Further, we note that our considerations work also in the Mahler function case (see Remark 4.2). In the second part, Sections 5–10, we give an application of the first part by exhibiting a linear independence measure for the values of the solutions, analytic at z = 0, of the q-difference equation

z s y(qz) = a(z)Cy(z) + b(z),

where s ∈ Z +, C ∈ GL(m, K), and a(z) and the components of b(z) belong to K[z]. This result generalizes and improves the main result of [V¨a¨a] and implies a general quantitative linear independence result e.g. for the values of the q-series ∑ ∞ <u>q</u> s

(2) <u>n</u> ν n+1
ϕµν(z) = n (q µ

z) n,
a(q) · · · a(q) n=0 µ = 0, 1,..., s−1; ν = 0, 1,..., l−1; l ∈ Z +. For detailed references on results concerning arithmetic properties of the values of q-series we refer to [AV3]. We begin the second part by introducing the notations and main results: Theorem 5.1, Corollaries 5.1 and 5.2. Then we prove Theorem 6.2 of general nature, which together with some Pad´e type approximation constructions implies the truth of our main results. In Section 9 we finally prove linear

q-difference equations 311

independence of the functions under consideration, which is needed in our results.

2. q-analogues of Shidlovskii’s and Chudnovskys’ lemmas. In
Sections 2–4 we denote by K a field of arbitrary characteristic which has elements different from roots of unity, and fix such an element q. As in the introduction we denote by J the q-difference operator on the rational function field K(z), or more generally on the Laurent series field K((z)), that is, J (a) := a(qz), a ∈ K((z)).

Note that J is an automorphism of K(z) fixing an element a ∈ K(z) if and only if a ∈ K, and the same holds with ∑ K(z) replaced by K((z)). In what ∞ µ follows, for f = µ=M aµz ∈ K((z)), aM6= 0, we define ord f to be M. We first consider a formal power series solution y = t (f₁,..., fm) ∈ K[[z]] m of a linear homogeneous q-difference equation

(2.1) J (y) = P y,

where P ∈ GL(m, K(z)). For A = t (A₁,..., Am) ∈ K(z) m we define a linear form ∑ m L=〈A, y〉 := Ajfj. j=1 Note that

J (L) = 〈J (A), J (y)〉 = 〈J (A), P y〉 = 〈 t P J (A), y〉.

Starting from L₁ = 〈A₁, y〉 with A₁ ∈ K(z) m, we define

(2.2) Ai+1:= t P J (Ai) ∈ K(z) m, Li+1:= J (Li) = 〈Ai+1, y〉

inductively for any i ∈ Z +. The following result, which generalizes particular cases obtained in [AV1], is an analogue of Lemma 8 in Chapter III of [Shi].

Theorem 2.1. Suppose that (2.1) has a solution y = t (f₁,..., fm) ∈ K[[z]] m such that f₁,..., fmare linearly independent over K(z). Let L₁ = 〈A₁, y〉, where A₁ = t (A₁₁,..., A1m) ∈ K[z] m \ {0} with deg A1j≤ n for some positive integer n, and let Ai+1∈ K(z) m for i ∈ Z + be defined in- ductively by (2.2). If the K(z)-vector space generated by Ai(i ∈ Z + ) has dimension r, then

(2.3) ord L₁ ≤ rn + O(1),

where the constant implied in the O-symbol depends on the system (2.1), but not on n.

Corollary 2.1. Let the notations be as in Theorem 2.1. If (2.3) does not hold for any r < m, then det (Aij)1≤i,j≤mdoes not vanish.

Remark 2.1. As is shown in Theorem 3 of [AM], for certain cases of (2.1), the determinant det (Aij)1≤i,j≤mdoes not vanish without any ad- ditional assumption except the necessary condition A₁ 6= 0.

We next consider a formal power series solution y = t (f₁,..., fm) ∈ K[[z]] m of a linear inhomogeneous q-difference equation

(2.4) J (y) = P y + b,

where P ∈ GL(m, K(z)) and b ∈ K(z) m. In order to consider y we shall utilize y˜ = t (1, f₁,..., fm), which is a solution of the linear homogeneous q-difference equation ( t ) <u>1</u> 0 J (y˜) = P˜y,˜ P˜ =. b P

For B ∈ K(z) and A˜ ∈ K(z) m+1 having the first component −B, we define L ˜ = By˜ + A.˜

Note that J (L˜) = J (B)J (y˜) + J (A˜) = J (B)P˜y˜ + J (A˜).

Then, multiplying by the inverse matrix P˜ −1 of P˜, we have

P˜ −1 J (L˜) = J (B)y˜ + P˜ −1 J (A˜).

Starting from L˜1= A1,0y˜ + A˜1with A1,0∈ K(z) and A˜1= t (−A1,0, A1,1,..., A1,m) ∈ K(z) m+1, we define

(2.5) Ai+1,0:= J (Ai,0) ∈ K(z), A˜i+1:= P˜ −1 J (A˜i) ∈ K(z) m+1,

and

(2.6) L˜i+1:= P˜ −1 J (L˜i) = Ai+1,0y˜ + A˜i+1

inductively for any i ∈ Z +. By definition the first component of A˜iis −Ai,0 and that of L˜iis 0. The following result, which generalizes particular cases obtained in [V¨a¨a] and [AV2], is an analogue of Theorem 3.1 of [CC].

Theorem 2.2. Suppose that (2.4) has a solution y = t (f₁,..., fm) ∈ K[[z]] m such that 1 and f₁,..., fmare linearly independent over K(z). Let L ˜ 1= A1,0y˜ + A ˜ 1with y˜ = t (1, f₁,..., fm), where A1,0∈ K[z] \ {0} and A ˜ 1= t (−A1,0, A1,1,..., A1,m) ∈ K[z] m+1 \ {0} satisfy max deg A1,j≤ n with a positive integer n, and let A˜i:= t (−Ai,0, Ai,1,..., Ai,m) ∈ K(z) m+1

for i ∈ Z + be defined inductively by (2.5). If the K(z)-vector space generated by A˜i(i ∈ Z + ) has dimension r ≤ m, then

(2.7) min ord L1,j≤ n + O(1), j

where L1,j= A1,0fj+ A1,j∈ K[[z]] (1 ≤ j ≤ m) and the implied constant depends on the system (2.4), but not on n.

Corollary 2.2. Let the notations be as in Theorem 2.2. If (2.7) does not hold, then det (Aij)1≤i≤m+1, 0≤j≤mdoes not vanish.

Remark 2.2. The assertion of Theorem 2.2 also holds for certain Mahler functions (see Remark 4.2 at the end of Section 4).

3. General formalism. In this section we formalize certain arguments
used in the proof of Shidlovskii’s and Chudnovskys’ results, which are inde- pendent of any differential system. More precisely, we state and prove three lemmas among which Lemmas 3.1 and 3.3 are essentially contained in the proof of Lemma 8 in Chapter III, §5 of [Shi] (see Chapter VII, §3 of [Lan]), and Lemma 3.2 in the proof of Theorem 3.1 of [CC]. To this end we first give a fundamental notation. Let K be a field of arbitrary characteristic. Let d and r be positive integers with r ≤ d. For any r × d matrix A = (α₁,..., αd) with αi∈ K(z) r

having rank r we define δ(A) by δ(A) := 0 if r = d, and { ∣ ∑} ∣ δ(A) := max max deg dij∣ αj= dijαi, dij∈ K(z) I (i,j)∈I×I i∈I if r < d, where I in the first maximum runs over all subsets of {1,..., d} with r elements for which αi(i ∈ I) are linearly independent over K(z), and I is the complement of I in {1,..., d}. Here by the degree of a rational function we mean the maximum of the degrees of its numerator and denominator, which are assumed to be relatively prime.

Lemma 3.1 (Shidlovskii). Let m and r be positive integers with r ≤ m, A = (aij) be an r × m matrix with aij∈ K[z] having rank r, and f₁,..., fm be elements of ∑ K[[z]] which are linearly independent over K(z). Then, for m l i=j=1aijfj(1 ≤ i ≤ r), we have

(3.1) min ord li≤ r max deg aij+ c₁, i i,j

where c₁ is a positive constant depending only on f₁,..., fmand δ(A).

Proof. Renumbering the fiif necessary, we may assume that the first r columns of A are linearly independent over K(z). Then we have a decom- position A = (B, BB ′ ) = B(Er, B ′ ), where B is an element of GL(r, K[z]), B ′ = (bij) is an r × (m − r) matrix with entries from K(z), and Eris the r-dimensional unit matrix. Then, for f = t (f₁,..., fm) and L = t (l₁,..., lr), we have L = Af = B(Er, B ′ )f. Hence, multiplying by (∆ij), where B −1 = ∆ −1 (∆ij) with ∆ = det B, we get (∆ij)L = ∆(Er, B ′ )f. Equating the first

components on both sides, we have ∑ r m ∑ −r (3.2) ∆1jlj= ∆g, g = f₁ + b1jfr+j. j=1 j=1 Let D ∈ K[z] be a common denominator of b1j’s with max(deg(Db1j), deg D) ≤ δ(A)m. Since f₁,..., fmare linearly independent over K(z), by Lem- ma 2.1 in Chapter VII, §3 of [Lan], we have a bound for ord(Dg) yielding ord g ≤ c₁. Hence the assertion of Lemma 3.1 follows directly from (3.2).

Lemma 3.2 (Chudnovskys). Let m and r be positive integers with r ≤ m, A = (aij) be an r × (m + 1) matrix with aij∈ K[z] (1 ≤ i ≤ r, 0 ≤ j ≤ m) having rank r, and f₁,..., fmbe elements of K[[z]] which together with 1 are linearly independent over K(z). Then, for lij= ai0fj+ aij(1 ≤ i ≤ r, 1 ≤ j ≤ m), (a₁₀,..., ar0) 6= t 0 we have ∑ ∑ (3.3) min ord lij≤ max deg aij+ c₂, j j i i where c₂ is a positive constant depending only on f₁,..., fmand δ(A). In particular,

min ord lij≤ max deg aij+ c₃ (c₃ = r −1 c₂). i,j i,j Proof. As in the proof of Lemma 3.1 we obtain a decomposition A = (B, BB ′ ) = B(Er, B ′ ), where B is an element of GL(r, K[z]) and B ′ = (bij) is an r × (m + 1 − r) matrix with entries from K(z). Define an (m + 1) × r matrix G by   f₁ 1 0 · · · 0 0 · · · 0 t G =  ..
........
 = (tG ,tG),
..... · · · 0 I II
fr0 0 · · · 1 0 · · · 0 where GI and GII are an r-dimensional square matrix and an (m +1 − r) × r matrix, respectively. Then we have AG = (ai0fj+ aij). Hence, multiplying by (∆ij), where B −1 = ∆ −1 (∆ij) with ∆ = det B, we get (∆ij)(ai0fj+aij) = ∆(GI + B ′ GII). Taking the determinants of both sides, we have ( ∑r−1) (3.4) ∆ r−1 det (ai0fj+ aij) = (−1) r+1 ∆ r (b₁₁ + fr) − bj+1,1fj. j=1 As in the final part of the proof of Lemma 3.1, the assertion of the lemma follows directly from (3.4).

The above lemmas show the importance of estimating δ(A) in the case r < d. To state the next lemma we use the following notations. Let d and r be again positive integers with r ≤ d. Let C be a field extension of K and F be a field extension of K(z) satisfying K(z) ⊂ C(z) ⊂ F. For any

U ∈ GL(d, F) we denote by UC the C-vector space generated by the column vectors of U. Then, for any r × d matrix A with entries from K(z), we denote by UC (A) the subspace of UC consisting of the elements which are orthogonal to all row vectors of A.

Lemma 3.3 (Shidlovskii). Let F, C(z), U, and UC be as above, and let

(d)
UC be the C-vector space generated by all monomials of the entries of U with degrees at most d. Then, for any r × d matrix A with entries from K(z) having rank r such that dimCUC (A) ≥ d−r, δ(A) is uniformly bounded from

(d)
above by a positive constant depending only on UC.

Proof. We may assume r < d. Let U ′ be a d × (d − r) matrix whose column vectors belong to UC (A) and are linearly independent over C. Since U ∈ GL(d, F), the rank of U ′ is d − r. By the definition of UC (A) we have AU ′ = O. Let us rearrange the column vectors of A and the row vectors of U ′ so that the resulting matrices A ′ and U ′′ also satisfy A ′ U ′′ = O, and A ′ decomposes as (B, BB ′ ), where B is a nonsingular r × r matrix and B ′ = (bij) is an r × (d − r) matrix with max deg bij= δ(A). Then, denoting by UI and UII the matrices consisting of the first r and the last d − r rows of U ′′, we have () ′ ′′ ′UI ′ A U = (B, BB) = B(UI + B UII) = O. UII

Since B is nonsingular, we obtain UI + B ′ UII = O. This means that the rank of UII is at least the rank of U ′′, thus, UII is nonsingular. Hence we have B ′ = −UI UII −1, which implies that each bijcan be expressed as a

(d)
quotient of elements from UC. We can now conclude the proof by applying Lemma 2.2 in Chapter VIII of Dwork et al. [DGS] (which is essentially due to Shidlovskii).

4. Proof of the main results. In general, for a field F and an auto-
morphism φ on F we call a pair (F, φ) a difference field. It is easily seen that a subset C of F consisting of the elements a ∈ F with φ(a) = a is a field, which is called the constant field of (F, φ). In this section we introduce a dif- ference field (K(z), φ) with constant field K including φ = J as a particular case, and prove the crucial Lemma 4.1 with the aid of Lemma 3.3. Then we deduce Theorems 2.1 and 2.2 from Lemma 4.1 together with Lemma 3.1 and Lemma 3.2, respectively.

Lemma 4.1. Let (K(z), φ) be a difference field with constant field K. Assume that φ i

(z) 6= φ j
(z) for any i, j ∈ Z
+ with i 6= j, where φ i is the ith iteration of φ. Let P ∈ GL(d, K(z)) with a positive integer d, and let A₁ be a nonzero vector in K(z) d. Starting from A₁ we define for i ∈ Z +

inductively

(4.1) Ai+1:= t P φ(Ai) ∈ K(z) d,

and denote by r the dimension of the K(<u>z</u>)-vector space generated by Ai (i ∈ Z + ). Then the first r vectors A₁,..., Arare linearly independent, and for the r × d matrix A having the transpose of Aiin the ith row, δ(A) is bounded from above by a positive constant which depends on the linear ho- mogeneous difference system

(4.2) φ(y) = P y, y = t (y₁,..., yd),

but not on the choice of any particular initial vector A₁.

Proof. Let k be the positive integer such that the first k vectors of Aiare linearly independent, but the first k +1 vectors are not. Using the expression

∑ k (4.3) Ak+1= giAi, gi∈ K(z), i=1 we have ∑ k ∑ k Ak+2= t P φ(Ak+1) = φ(gi) t P φ(Ai) = φ(gi)Ai+1. i=1 i=1 This implies that k = r, which proves the first assertion of the lemma. To estimate δ(A) we construct a difference field extending (K(z), φ) as follows. Let uij(1 ≤ i, j ≤ d) be indeterminates which are algebraically independent over K(z), and denote by F the rational function field K(z, uij). Then we extend φ to an automorphism of F, also called φ, by

(4.4) φ(U) = P U, U = (uij) ∈ GL(d, F),

which is well defined by our assumption P ∈ GL(d, K(z)). Let C be the con- stant field of (F, φ). We note an important fact that z is still transcendental over C. To show this assume that ∑ k (4.5) Cjz j = 0, Cj∈ C. j=0 ∑ i j Making φ act repeatedly on equality (4.5), we get the equalities Cjφ (z) = 0 (0 ≤ i ≤ k). Since det (φ i

(z) j ) 0≤i,j≤kis a Vandermonde determinant, it
does not vanish because of our assumption on φ. This implies that Cj= 0 for all j, as desired. To estimate δ(A) we introduce UC and UC (A) for U, C, and A as in the previous section. Let W be the C-vector space consisting of σ(u) := 〈A₁, u〉 for u ∈ UC. Note that the map σ from UC to W is C-linear. We show that the kernel of σ is UC (A). In fact, the inclusion UC (A) ⊆ Ker σ holds trivially. To see the opposite inclusion, setting Pi= φ i

(P)φ i−1
(P) · · · P, we note that

Ai+1<u>=</u> t Piφ i (A₁) and φ i

(u) = Piu for u ∈ UC. It follows that, for u = σ(u)
with u ∈ UC and for i ∈ Z +,

(4.6) φ i

(u) = 〈φ i (A₁), Piu〉 = 〈
t Piφ i (A₁), u〉 = 〈Ai+1, u〉.

Hence, for u = σ(u) (= 〈A₁, u〉), u = 0 implies that φ i

(u) = 〈Ai+1, u〉 = 0,
which shows the inclusion Ker σ ⊆ UC (A), as desired. Moreover, assuming the expression (4.3) with k replaced by r, we deduce from (4.6) that, for u = σ(u) with u ∈ UC, 〈 ∑r〉 ∑r∑r φ r

(u) = giAi, u = gi〈Ai, u〉 = giφ
i−1

(u).
i=1 i=1 i=1 This means that every u = σ(u) satisfies the same linear homogeneous difference equation of order r. Hence, as in the case of linear homogeneous differential equations, the dimension of W is at most r by Corollary 11.1 in the Appendix. We now combine the above observations to get

(4.7) dimCUC (A) = dimCKer σ = d − dimCIm σ ≥ d − r.

Thus, by Lemma 3.3, we obtain a bound for δ(A) depending on the sys- tem (4.2), but not on A. This completes the proof of the lemma.

Remark 4.1. The idea of constructing (F, φ) comes from [PS], where van der Put and Singer construct a Picard–Vessiot ring for the system (4.2), which corresponds to a Picard–Vessiot extension in the case of differential equations. For the details, see [PS].

Proof of Theorem 2.1 and Corollary 2.1. Let Ai= t (Ai1,..., Aim) (i ∈ Z + ) and r be as in Theorem 2.1. Since (4.1) with d = m, φ = J, P = P, and A₁ = A₁ corresponds to the definition of Ai+1given in (2.2), we see by the first assertion of Lemma 4.1 that the first r vectors A₁,..., Arare linearly independent over K(z). Then, by the second assertion of Lemma 4.1, we have δ(A) = O(1) for the r × m matrix A = (Aij), where the implied constant depends only on the system (2.1). We now apply Lemma 3.1 by taking a common denominator D of all entries of A into account, where deg D = O(1) and ord D = O(1). This means that we set aij= DAijand l i= DLiin Lemma 3.1. Since, by the definition (2.2), deg aij≤ n + O(1) and ord li= ord l₁, and since δ(DA) = δ(A) = O(1), we obtain the desired bound for ord L₁ given in (2.3). This completes the proof of Theorem 2.1.

Under the assumption of Corollary 2.1, it follows directly from The- orem 2.1 that the dimension of the K(z)-vector space generated by Ai (i ∈ Z + ) is m. Then, as noted above, the first m vectors A₁,..., Amare linearly independent over K(z). Thus Corollary 2.1 is proved.

Proof of Theorem 2.2 and Corollary 2.2. Let A˜i= t (−Ai,0, Ai,1,... ,Ai,m) (i ∈ Z + ) and r be as in Theorem 2.2. Then (4.1) with d = m + 1, φ = J,

P = t (P˜ −1 ), and A₁ = A˜1corresponds to (2.6). The remaining part of the proof, using Lemma 3.2 instead of Lemma 3.1, is completely similar to the corresponding part of the proof of Theorem 2.1. The deduction of Corol- lary 2.2 from Theorem 2.2 is also similar to that of Corollary 2.1 from Theorem 2.1. This completes the proof of Theorem 2.2 and its corollary.

Remark 4.2 (A variant for Mahler functions). We here explain briefly a variant of Theorem 2.2 for certain Mahler functions (see [Nis]). Let Ĵ be an endomorphism of K(z), or more generally of K((z)), defined by

Ĵ(a) := a(z h ), a ∈ K((z)),

where h ∈ Z +, h ≥ 2. In the theory of Mahler functions (of one variable) we consider solutions of certain (systems of) functional equations involving the transformation Ĵ. In particular, we can consider the system (2.4) with Ĵ instead of J, namely, Jy ̂ = P y + b.

In this setting the statement of Theorem 2.2 with Ĵ instead of J remains valid. To show this we first note that Lemma 4.1 still holds upon replacing an automorphism φ of K(z) with an endomorphism φ of K(z). In fact, by the remark at the end of the Appendix, we do not need any essential change in the proof. Hence, by the inequality (3.3) in Lemma 3.2, we obtain

∑ r−1 ∑ r−1 h i min ord L1j≤ h i max deg A1j+ O(1), j j i=0 i=0 which implies the desired assertion.

5. Linear independence results for function values. Let K be
an algebraic number field of degree κ over Q. In the following we shall consider arithmetic properties of certain analytic solutions of the q-difference equation

(5.1) z s y(qz) = a(z)Cy(z) + b(z),

where s ∈ Z +, C ∈ GL(m, K), a(z<u>)</u> ∈ K[z] satisfies a(0) 6= 0 and t := deg a(z) ≤ s. Further, let u = deg b(z) ≤ s denote the maximum of the degrees of the components of b(z) ∈ K[z] m. We shall now introduce the notations to be used in our arithmetic results. If the finite place v of K lies over the prime p, we write v | p, and for an infinite place v of K we write v | ∞. We normalize the absolute value | |vof K so that

|p|v= p −1 if v | p, |x|v= |x| if v | ∞,

where | | denotes the ordinary absolute value in Q. By using the notation

‖α‖v= |α| κ v v /κ, κv= [Kv: Qv],

the product formula has the form ∏ ‖α‖v= 1 ∀α ∈ K ∗. v The height H (α) of α is defined by the formula ∏ H (α) = ‖α‖ ∗ v, ‖α‖ ∗ v= max{1, ‖α‖v}, v and the height H (α) of the vector α = t (α₁,..., αm)∈K m is given by ∏ H (α) = ‖α‖ ∗ v, ‖α‖ ∗ v= max {1, ‖αi‖v}. i=1,...,m v Further, for any place v of K, and q ∈ K ∗ with ‖q‖v6= 1, we define the number <u>log H (q)</u> l = lq=. log ‖q‖v From now on we assume that v is a place of K and q ∈ K ∗ is such that ‖q‖v< 1 (implying λ ≤ −1). Then, as we prove in Section 7, the equation (5.1) has a unique solution f (z) with components fi(z) converging in some neighbourhood of the origin in Kv, and using (5.1) we define fi(z) for all z ∈ Kvsatisfying a(q k

z) 6= 0 for all k = 0, 1,.... We are interested in
linear independence of the values of these functions. To state our result we choose 0 < δ < 1, and define

A(τ) = sτ²/2 + mτ + K, B(τ) = sτ²/2 + (m + 1 − δ)τ,

where K = m²/2 + ((m + 1 − δ) 3 − m³)/(6δ).

Let <u>B(̺0)</u> (5.2) µ = µ(̺0) =, B(̺0) + λA(̺0) where ̺0is the positive solution of

(5.3) s(1 − δ)̺ 2 + (s(1 − δ)δm − 2sK)̺ − (sδm + 2(m + 1 − δ))K = 0.

Note that B(̺0) > A(̺0). Then we have

Theorem 5.1. Assume that the functions 1, f₁(z),..., fm(z) are linearly independent over K(z), and let α ∈ K ∗ satisfy a(αq k

) 6= 0, k = 0, 1,.... If
<u>B(̺0)</u> (5.4) − < λ ≤ −1, A(̺0)

then the numbers 1, f₁(α),..., fm(α) belonging to Kvare linearly indepen- dent over K. Further, there exist positive constants C, D, H₀ depending on (5.1), α and δ such that for all l = t (l₀, l₁,..., lm)∈K m+1 \ {0}, we have <u>C</u> (5.5) |l₀ + l₁f₁(α) + · · · + lmfm(α)|v> −1/2, H µκ/κv HD (log H)

where H = max(H (l), H₀) and µ is given in (5.2).

Clearly the condition (5.4) restricts the choice of q, but already λ = −1 contains several interesting cases, for example the following:

1. K = Q or an imaginary quadratic field, v is the infinite place of K, and q = 1/r, ‖r‖v> 1, r ∈ ZK, the ring of integers in K;
2. K = Q, v = p, and q = p
l, l ∈ Z +; √

3. q is a negative power
√ of a PV-number, for example in K = Q( 5), q₁ = (1 + 5)/2, q = q1l, l ∈ Z −.

To give a more precise idea of µ we consider the values λ = −1 and δ = 1/2. Then we have (see Section 9) <u>8m</u>2 (5.6) µ ≤ (8sm + (s + 4)m + s/3 + 2). 8m − 1 Theorem 5.1 generalizes and improves Theorem 1 of [V¨a¨a] (see also [AV3] for other earlier results generalized by our theorem). Let q, s and a(z) be as above, and let α₁,..., αmbe nonzero elements of K satisfying

(5.7) αi/αj6= q n for all i 6= j, n ∈ Z.

Let ∑ t a(z) = aνz ν, a₀at6= 0. ν=0 If deg a(z) = s, assume further that for all i = 1,..., m and n = s, s + 1,...,

(5.8) αiq n 6= as.

Further, we use the notations [a(z)]0= 1 and [a(z)]n= a(z)a(qz) · · · a(q n−1

z)
for all n ∈ Z +. In Corollary 5.1 we consider the functions

∑ ∞ <u>q</u> s

(2) <u>z</u> sn n+1
fjµν(z) = n ν (q µ αj) n, [a(qz)]n n=0 where j = 1,..., m; µ = 0, 1,..., s − 1; ν = 0, 1,..., l − 1.

Corollary 5.1. Let α₁,..., αmbe as above, and let α ∈ K ∗ satisfy a(αq k

) 6= 0, k = 1, 2,.... Assume further that the condition (5.4) of The-
orem 5.1 is satisfied with m replaced by M = msl. Then the M + 1 num-

bers 1, fjµν(α) belonging to Kvare linearly independent over K and have a linear independence measure given in Theorem 5.1.

If we define ∑ ∞ <u>q</u> s

(2) n+1
ϕµ(z) = (q µ

z) n, µ = 0, 1,..., s − 1,
[a(q)]n n=0 and for ν = 0, 1,..., ()ν ∞ s ( n+1 ) ν <u>d</u> ∑ <u>q</u>2<u>n</u>µ n ϕµν(z) = z ϕµ(z) = (q z), dz [a(q)]n n=0 then Corollary 5.1 implies

Corollary 5.2. Let α₁,..., αmbe as above and assume that a(q k

) 6= 0,
k = 1, 2,.... Assume further that the condition (5.4) of Theorem 5.1 is satisfied with m replaced by M = msl. Then the M + 1 numbers 1, ϕµν(αj), j = 1,..., m; µ = 0, 1,..., s − 1; ν = 0, 1,..., l − 1, belonging to Kvare linearly independent over K and have a linear independence measure given in Theorem 5.1.

In the special case a(z) = (1 − b₁z) · · · (1 − btz), t < s, with bi∈ K ∗ this corollary follows from Theorem 1 of [SV] which generalizes earlier results of Stihl [Sti] and Katsurada [Kat]. There the explicit Pad´e approximation construction is used and the dependence on H in the measure is better than in our more general result.

6. A theorem on linear independence measure. In this section our
aim is to formulate and prove a general theorem to be used in the proof of Theorem 5.1. Assume that we have a sequence of linear forms

## (6.1) Ln,T= Bn,TΘ+An,T

of Θ = t (Θ<u>1</u>,..., Θm)∈K m v, where Bn,T∈ K, An,T= t (An,T,1,..., An,T,m) ∈ K m and Ln,T= t (Ln,T,1,..., Ln,T,m). Let

(6.2) max{‖Bn,T‖ ∗ w, ‖An,T‖ ∗ w} ≤ Pw(n, T) ∀w,

(6.3) ‖Ln,T‖v≤ Rv(n, T),

and let ̺1, ̺2with ̺1< ̺2and c₄ be positive constants independent of n such that ∣ ∣ ∣ −Bn,T−Bn,T +1... −Bn,T +m∣ ∣ ∣ ∣ An,T,1An,T +1,1... An,T +m,1∣ (6.4) ∆n,T= ∣ ∣ 6= 0 ∣.................................. ∣ ∣ ∣ An,T,mAn,T +1,m... An,T +m,m with some integer T ∈ [̺1n, ̺2n − m] for all n ≥ c₄. (Here and later on, ci’s are positive constants independent of n.)

Now we suppose that the assumptions (6.2)–(6.4) are valid with ∏2 (6.5) Pw(n, τ n) ≤ c n 5H (q) A(τ)n, c₅ ≥ 1, w n B2 (6.6) Rv(n, τ n) ≤ c₆‖q‖v (τ)n, c₆ ≥ 1,

for all ̺1≤ τ ≤ ̺2. In (6.5) and (6.6) we also suppose that A(τ) and B(τ) are bounded positive functions on the interval ̺1≤ τ ≤ ̺2satisfying

## (6.7) B(τ) + λA(τ) ≥ c₇

with some c₇ > 0. Further we define <u>B(τ)</u> µ(τ) =, µ = sup µ(τ). B(τ) + λA(τ)̺1≤τ ≤̺2

Theorem 6.1. If the above assumptions (6.4)–(6.7) are valid, then there exist positive constants C, D and H₀ depending on the numbers Θ₁,..., Θm and ̺1, ̺2, c₄, c₅, c₆ and c₇ such that <u>C</u> (6.8) |β₀ + β₁Θ₁ + · · · + βmΘm|v> −1/2 H µκ/κv HD (log H)

for all β = t (β₀, β₁,..., βm)∈K m+1 \ {0} with H = max{H (β), H₀}.

Proof. Let Λ := β₀ + β₁Θ₁ + · · · + βmΘm.

Using (6.1) we have

(6.9) Bn,TΛ=Bn,Tβ₀ − 〈β,̂ An,T〉+〈β,̂ Ln,T〉=Gn,T+ 〈β,̂ Ln,T〉,

where β̂ = t (β₁,..., βm) and Gn,T= Bn,Tβ₀ − 〈β,̂ An,T〉. From the determinant condition (6.4) it follows that Gn,T′ 6= 0 with some integer T ′ ∈ [̺1n, ̺2n]. Thus we may use the product formula and (6.9) to get ∏ ∏ (6.10) 1 = ‖Gn,T′ ‖w= ‖Bn,T′Λ − 〈β,̂ Ln,T′〉‖v‖Gn,T′ ‖w w w6=v ∏ ∏ ≤ (‖β̂‖vRv(n, T ′ ) + ‖Λ‖vPv(n, T ′

))2 κ Pw(n, T
′ ) ‖β‖ ∗

w.
w6=v w6=v By choosing T ′ = τ n, where τ ∈ [̺1, ̺2], we have n B2n A(τ)n2n A(τ)n2 (6.11) 1 ≤ c₆‖q‖v (τ)nH (β)c₅H (q) + c₅‖Λ‖vH (β)H (q) ≤ S(n, τ) + W (n, τ),

where −1 n (B(τ)+λA(τ))n2 S(n, τ) = 2 c₈H (β)‖q‖v, n A(τ)n2 W (n, τ) = c₅‖Λ‖vH (β)H (q).

Now we proceed in the usual way (see e.g. [Mat, formulae (3.22)–(3.28)]). Choosing H large enough, say H ≥ H₀, and using (6.7) we can find a largest n₁ ≥ c₄ such that (6.12) S(n₁, τ) ≥ 1/2.

Consequently, (6.12) implies

(6.13) W (n₁ + 1, τ) > 1/2.

First we use the inequality (6.12) to get

2<u>log c₈ log H (β)</u> (B(τ) + λA(τ))n₁ + n₁ + ≤ 0, log ‖q‖vlog ‖q‖v which implies the bounds √ <u>− log H (β)</u> (6.14) n₁ ≤ c₉ + (B(τ) + λA(τ)) log ‖q‖v

and √ 2 2<u>− log H (β) log H (β)</u> (6.15) n₁ ≤ c₉ + 2c₉ −. (B(τ) + λA(τ)) log ‖q‖v(B(τ) + λA(τ)) log ‖q‖v

Then using (6.13) and the bounds (6.14), (6.15) we get n1 A(τ)n2 (6.16) 1/2 < ‖Λ‖vH (β)c₁₀H (q)1 √ < ‖Λ‖vH (β)c₁₁H (β) −λA(τ)/(B(τ)+λA(τ))+c12/ log H(β),

where c₁₁ = c₁₁(τ) and c₁₂ = c₁₂(τ) are bounded by the assumption (6.7). The estimate (6.16) is valid for some ̺1≤ τ ≤ ̺2and hence the choice <u>B(τ)</u> µ = sup ̺ 1 ≤τ ≤̺2B(τ) + λA(τ) proves (6.8).

7. A construction by Siegel’s lemma. By setting

|t|ν||
|---|---|---|
|ν=0 ν||t|
|u|ν|∞|
|ν=0 ν||ν=0|
|− min(|t,ν)||
|0 1 ν−s|j=1 j|− ν−j t|
|ν|ν−s|0 1 j=1 j|

∑ a(z) = a z, a₀a 6= 0,

∑ ∑ b(z) = b z, f (z) = fνz ν,

we see that y = f satisfies (5.1) if and only if ∑ (7.1) fν= −a − 0 1 C −1 b ν− a a f, 0 ≤ ν < s,

∑ (7.2) fν= −a − 0 1 C −1 (b − q f) − a a fν−j, ν ≥ s,

where bν= 0 for all ν > u. If v is a place of K such that |q|v< 1, it follows that

(7.3) ‖fν‖v≤ c ν 13+1 for some constant c₁₃ ≥ 1 depending on v and (5.1). Furthermore, the recursion (7.2) implies that for any place w, δ(w)ν ν ∗ ( ν ), (7.4) ‖fν‖w≤ (2m + t) ‖ζ₁‖w+1‖q‖w2

where δ(w) = 1 if w | ∞, δ(w) = 0 if w is finite, and ζ₁ is a constant vector with coordinates in K depending on (5.1) (as are also other ζilater). Thus it follows that (5.1) has a unique analytic solution f (z) with components fi(z) converging in a neighbourhood of the origin in Kv. By using (5.1) these can be continued and we have fi(z) ∈ Kvfor all z ∈ K satisfying a(q k

z) 6= 0, k = 0, 1,.... Furthermore, for all those z,
∑ ∞ <u>q</u> s ( 2 ) <u>z</u> sn n f (z) = − (C −1 ) n+1 b(q n

z).
[a(z)]n+1 n=0 We now construct Pad´e type approximations of the second kind for the components of f (z). These are given in the following

Lemma 7.1. Suppose that 0 < δ < 1, and let n denote a positive integer. There exist polynomials B(z) and Ai(z), i = 1,..., m, in K[z] of degree ≤ mn, not all identically zero, such that the components Li(z) of

L(z) = B(z)f (z) + A(z), A(z) = t (A₁(z),..., Am(z)),

satisfy

(7.5) ord Li(z) ≥ σ := (m + 1)n − [δn].

Furthermore, if η = ((m + 1 − δ) 3 − m³)/(6δ) and a place v₀ is given, the following estimates are valid (in H (B) and |B|vwe denote by B the vector having the coefficients of B(z) as components): O(n) ηn2 (7.6) H (B ) ≤ 2 H (q), ‖B‖w≤ 1 for all w 6= v₀,

and ∗ δ(w)n n ∗ m 2 n2/2 ǫ(w)ηn2 (7.7) ‖A‖w≤ c₁₄ ‖ζ₂‖w‖q‖wH (q),

where ǫ(v₀) = 1 and ǫ(w) = 0 if w 6= v₀. If v 6= v₀, then

(7.8) ‖L(z)‖v≤ 2 δ(v)O(n) c σ 13+1 ‖z‖ σ vfor all ‖z‖v< 1/(2c₁₃). The constants in O(n) depend on the system (5.1). ∑ mn j Proof. Write B(z) = j=0 b j z with unknown coefficients bj. Then

∑ ∞(min( ∑ ν,mn)) B(z)f (z) = bjfν−jz ν, ν=0 j=0

and ∑ mn (7.9) bjfν−j= 0, mn + 1 ≤ ν ≤ σ − 1, j=0

is a set of m(n − [δn] − 1) linear homogeneous equations in mn + 1 unknowns b j. By (7.4), ∏ ∏ν ν max ‖fν−j‖w≤ 2 δ(w)O(ν) ‖ζ₁‖ ν w+1‖q‖ ∗ w ( 2

)≤2O(n) H (q)(2
), 0≤j≤mn w w and therefore the use of Siegel’s lemma in the form given by [Bom] implies the existence of a polynomial B(z) 6= 0 satisfying (7.9) and ∑σ−1 ν 2 H (B ) ≤ 2 O(n) H (q) mν=mn+1( 2 ) /(mnδ) ≤ 2 O(n) H (q) ηn.

Furthermore, we may choose B(z) in such a way that ‖B‖w≤ 1 for all w 6= v₀. By defining ∑ mn( ∑ν) A(z) = − bjfν−jz ν, ν=0 j=0

we then obtain ord Li(z) ≥ σ for the components of

## L(z) = B(z)f (z) + A(z).

The bound for the components of A(z) follows from ∥ ∑ν∥ ∥ ∥δ(w) ∥ bjfν−j∥ ≤ (ν + 1) ‖B‖wmax ‖fν−j‖w w 0≤j≤ν j=0 δ(w)n n ∗ m2n2/2 ǫ(w)ηn2 ≤ c₁₄ ‖ζ₂‖w‖q‖wH (q), 0 ≤ ν ≤ mn,

where we used (7.4) and (7.6). Finally, if v 6= v₀ and ‖z‖v< 1/(2c₁₃), then ∥ ∑∞( ∑mn) ∥ ∥ν∥ ‖L(z)‖v= ∥ bjfν−jz ∥ ν=σ j=0 v

∑ ∞ ≤ (mn + 1) δ(v) c ν 13+1 ‖z‖ ν v≤ 2 δ(v)O(n) c σ 13+1 ‖z‖ σ v ν=σ by (7.3). This proves Lemma 7.1.

8. Nonvanishing lemma. Set B₀(z) = B(z), A0,i(z) = Ai(z) and
L0,i(z) = Li(z) with i = 1,..., m, where B(z), Ai(z) and Li(z) are given in Lemma 7.1, and define

L ˜ 0

(z) := t (L0,0(z),..., L0,m(z)), A˜0(z) =
t (A0,0(z),..., A0,m(z)),

where A0,0(z) = −B₀(z) and L0,0(z) ≡ 0. We now construct inductively Bk(z), A˜k(z) and L˜k(z) with k = 1, 2,... as in (2.6) but with a slight modification. It follows from (5.1) that y˜ = t (1, f₁,..., fm) satisfies the homogeneous q-difference equation ( s t ) sz 0 (8.1) z J (y˜) = C˜y,˜ C˜ =. b(z) a(z)C

Hence z −s C˜ plays the role of P˜ in Theorem 2.2. Since the inverse of z −s C˜ contains rational components with the denominator <u>a</u>(z), we define ( t ) s −1 a(z<u>)</u> 0 Q ˜ := a(z)z C˜ = −1 s −1 −C b(z) z C

and use it instead of the inverse of z −s C˜. Therefore, L˜k(z) here is defined inductively by

(8.2) L˜k:= Q˜J (L˜k−1) = Bky˜ + A˜k, k ∈ Z +,

where

(8.3) A˜k= Q˜J (A˜k−1), Bk= a(z)J (Bk−1).

By definition the first component of A˜kis −Bkand that of L˜kis 0. We then set ∣ ∣ ∣ −Bk(z) −Bk+1(z)... −Bk+m(z) ∣ ∣ ∣ ∣ Ak,1(z) Ak+1,1(z)... Ak+m,1(z) ∣ ∆k(z) = ∣ ∣, k = 0, 1,..., ∣..................................... ∣ ∣ ∣ Ak,m(z) Ak+1,m(z)... Ak+m,m(z)

for which the recursion ∆k(z) = (det Q˜(z))J∆k−1(z) holds. Thus we have

(8.4) ∆k(z) = [det Q˜(z)]k∆0(q k

z) = [z s a(z)C
−1] k∆0(q k

z).
By Corollary 2.2 and the construction of Lemma 7.1 it follows that

## (8.5) ∆0(z) 6= 0

for all n ≥ c₁₆, if the functions 1, f₁(z),..., fm(z) are linearly independent over K(z). To estimate deg ∆0(z) we note that using the recursions (8.3) we obtain deg Bi(z) ≤ mn + it and deg A˜i(z) ≤ mn + is. Therefore () m + 1 deg ∆0(z) ≤ (m + 1)mn + s. 2 ( m ) Since ord L˜i(z) ≥ σ + is, ord ∆0(z) ≥ mσ + 2

s. These estimates give
(8.6) deg ∆0(z) − ord ∆0(z) ≤ δmn + c₁₇ if n ≥ c₁₆.

Thus, if α 6= 0 and k ≥ 0 is fixed,

(8.7) ∆0(q k+l α) 6= 0

for some

(8.8) 0 ≤ l ≤ δmn + c₁₇.

## Thus we obtain

Lemma 8.1. Let a(αq k

) 6= 0 for all k = 0, 1,..., and let the functions
1, f₁(z),..., fm(z) be linearly independent over K(z). Then for any ̺ > 0 there exists an integer T satisfying

(8.9) ̺n ≤ T ≤ (̺ + δm)n + c₁₇, (8.10) ∆T(α) 6= 0,

if α 6= 0 and n ≥ c₁₆.

We shall also need the following consequence of the recurrences (8.3) and Lemma 7.1.

Lemma 8.2. Let α ∈ K ∗. For all w we have δ(w)O(n) O ∗ kmn+tk 2 /2 ǫ(w)ηn2 (8.11) ‖Bk(α)‖w≤ 2 ‖ζ₃‖w(n)‖q‖wH (q), (8.12) max(‖Aki(α)‖w) δ(w)O(n) O ∗ kmn+m 2 n2/2+sk2/2 ǫ(w)ηn2 ≤ 2 ‖ζ₄‖w(n)‖q‖wH (q).

Further, if v 6= v₀ and n ≥ c₁₉, then O(n) kσ+sk2/2 (8.13) ‖Lki(α)‖v≤ 2 ‖q‖v.

The constants in O(n) here (and in the next section) depend only on the system (5.1), α and ̺.

9. Proof of Theorem 5.1. We shall use Theorem 6.1 and Lemmas
8.1 and 8.2 in our proof. From Lemmas 8.1 and 8.2 it follows that, for any constant ̺ > 0, we may apply Theorem 6.1, where (9.1) [̺1, ̺2] = [̺, ̺ + δm] (taking n large enough, ̺ + δm + (c₁₇ − m)/n approaches ̺ + δm) and
δ(w)O(n) O ∗ T mn+sT 2 /2+m2n2/2+ǫ(w)ηn2 Pw(T) = 2 ‖ζ₅‖w(n)‖q‖w, O(n) T σ+sT2/2 Rw(T) = 2 ‖q‖v.

Therefore, by writing T = τ n, we have

A(τ) = sτ²/2 + mτ + K, K = m²/2 + ((m + 1 − δ) 3 − m³)/(6δ), B(τ) = sτ²/2 + Lτ, L = m + 1 − δ.

The minimum value of A(τ)/B(τ), τ > 0, is reached at τ₀ satisfying <u>s</u> (9.2) (1 − δ)τ₀₂ − sKτ₀ − KL = 0.

Hence the optimal value of <u>B(τ)</u> µ = max = max{µ(̺), µ(̺ + δm)} ̺≤τ ≤(̺+δm) B(τ) + λA(τ) will be attained when

(9.3) A(̺0)/B(̺0) = A(̺0+ δm)/B(̺0+ δm), ̺0≤ τ₀ ≤ ̺0+ δm,

where the unique positive solution of (9.3) satisfies the equation

s(1 − δ)̺ 2 0+ (s(1 − δ)δm − 2sK)̺0− (sδm + 2(m + 1 − δ))K = 0. Here we note that, if 0 < B(̺0)/A(̺0) + λ, then 0 < B(τ)/A(τ) + λ for all τ ∈ [̺0, ̺0+ δm]. This completes the proof of Theorem 5.1.

Finally, we prove (5.6). Let δ = 1/2 and λ = −1. Then

τ₀ ≥ ̺0≥ 4K − m/2 =: ̺ ∗, m < ̺ ∗ /(4m).

Because the function A(τ)/B(τ) is decreasing on the interval (0, τ₀) we get

∗<u>2(s̺</u> ∗2 <u>+ (2m + 1)̺</u> ∗ <u>)</u> µ = µ(̺0) ≤ µ(̺) = ∗ 2̺ − 4K <u>2(s̺</u> ∗2 <u>+ (2m + 1)̺</u> ∗

<u>) 2(s̺</u> ∗ <u>+ 2m + 1)</u>
= ∗ ≤ ̺ − m/2 1 − 1/(8m) <u>8m</u>2 = (8sm + (s + 4)m + s/3 + 2). 8m − 1

10. Proof of Corollary 5.1. We shall start from the q-functions
∑ ∞ <u>q</u> s

(2) <u>z</u> sn n+1
f (z) = f (z, α) = α n [a(qz)]n n=0 satisfying the q-difference equation

(10.1) α(qz) s f (qz) = a(qz)f (z) − a(qz).

Further, set ()ν <u>∂</u> fν(z, α) = α f (z, α) ∂α and ∑ ∞ <u>q</u> s

(2) <u>z</u> sn n+1
(10.2) fjµν(z) = fν(z, q µ αj) = n ν (q µ αj) n, [a(qz)]n n=0 where j = 1,..., m; µ = 0, 1,..., s − 1; ν = 0, 1,..., l − 1. We then have

Lemma 10.1. The functions (10.2) satisfy a system of q-difference equa- tions (ν()) ∑ ν (10.3) q µ αj(qz) s fjµν(qz) = a(qz) (−1) ν−i fjµi(z) + (−1) ν+1. i i=0

Proof. By writing fν(z) = fν(z, α) we have n+2

|∞|s s(n+1)|
|---|---|
|n=0|2|
|∞|s sn|

∑ (2) s<u>q z</u>ν n+1 α(qz) fν(qz) = a(qz) n α n+1 a(qz)a(q z) · · · a(q z) n+1 ∑ <u>q</u> (2)<u>z</u> ν n = a(qz) (n − 1) α n a(qz) · · · a(q z) n=1 ν() ∑∞n+1 ∑s(2) sn ν−iν <u>q z</u>i n = a(qz) (−1) n α n i a(qz) · · · a(q z) i=0 n=1 {ν()} ∑ ν ν ν−i = a(qz) (−1) (f₀(z) − 1) + (−1) fi(z) i i=1 ν() ∑ ν ν−i ν+1 = a(qz) (−1) fi(z) + (−1) a(qz), i i=0 which implies (10.3). t Lemma 10.1 tells us that f = (f₀(z), f₁(z),..., fν(z)) satisfies s α(qz) J f = a(qz)Pf + a(qz)b t ν+1 where P is a nonsingular constant matrix and b = (−1, 1, −1, 1,..., (−1)). Also, we note that the system (10.3) is of the type (5.1). Therefore Corol- lary 5.1 follows from Theorem 5.1 immediately, once we prove the following

Lemma 10.2. The msl + 1 functions

(10.4) 1, fjµν(z), j = 1,..., m; µ = 0, 1,..., s − 1; ν = 0, 1,..., l − 1,

## are linearly independent over K(z).

Proof. Let us first show that the functions

(10.5) 1, fjµ(z) (j = 1,..., m; µ = 0, 1,..., s − 1)

are linearly independent over K(z), where fjµ(z) = fjµ0(z). Assume, on the contrary, that these functions are linearly dependent over K(z). So suppose we have a nontrivial relation

|m|s−1|
|---|---|
|j=1 j|j µ=0 jµ|

∑ ∑ (10.6) F (z) = F₀(z) + F (z) = 0, F (z) = F (z)fjµ(z),

with F₀, Fjµ∈ K[z] such that

N = #{(j, µ) | Fjµ6= 0}

is minimal. Further define Λj= {µ | Fjµ6= 0} and Λ = {j | Λj6= ∅}. Under these notations we can rewrite the above linear dependence relation as ∑ ∑ (10.7) F (z) = F₀(z) + Fj(z) = 0, Fj(z) = Fjµ(z)fjµ(z). j∈Λ µ∈Λj In what follows, for each j ∈ Λ, we denote by sjthe maximal element of Λj.

Claim 1. For each j ∈ Λ there exist dj0,..., djsj∈ K with djsj= 1 such that ∑ s j (10.8) z s j Fj(z) = Fjsj(z) djµz µ fjµ(z). µ=0 Proof of Claim 1. If sj= 0 or djµ= 0 for all µ < sj, then the claim holds. Therefore, our task is to show that, for each nonnegative integer µ with µ < sjand Fjµ6= 0, there exists djµ∈ K such that

(10.9) z s j Fjµ(z) = djµz µ Fjsj(z).

It follows from (10.3) that for each k ∈ Λ, ∑ s k q s k αk(qz) s Fk(qz) = a(qz) q s k −µ Fkµ(qz)(fkµ(z) − 1) µ=0 ∑ s k ≡ a(qz) q s k −µ Fkµ(qz)fkµ(z) (mod K[z]). µ=0 Hence, by setting Sj= S − sjwith the maximum S of sj’s and βj= (α₁ · · · αm)/αj, the identity

q Sj βja(qz)Fjsj(qz) · F (z) − Fjsj(z) · q S α₁ · · · αm(qz) s F (qz) = 0

(following from (10.7)) can be expressed as ∑ ∑ G₀(z) + Gk(z) = 0, Gk(z) = Gkµ(z)fkµ(z), k∈Λ µ∈Λk where G₀, Gkµ∈ K[z] with

Gjµ(z) = q Sj βja(qz){Fjsj(qz)Fjµ(z) − q s j −µ Fjµ(qz)Fjsj(z)}.

Since Gjsj= 0, by the minimality of N, all the Gkµ’s are 0. In particular,

Fjsj(qz)Fjµ(z) − q s j −µ Fjµ(qz)Fjsj(z) = 0 (µ ∈ Λj, µ 6= sj),

or equivalently <u>Fjµ(z)</u>s j −µ<u>Fjµ(qz)</u> = q (µ ∈ Λj, µ 6= sj). Fjsj(z) Fjsj(qz)

Since Fjµ(z)/Fjsj(z) has an isolated singularity at z = 0, its Laurent series expansion about this point implies that Fjµ(z)/Fjsj(z) = djµz µ−sj with some djµ∈ K, as desired. Hence Claim 1 is proved.

Set ∑ s j gj(z) = djµz µ fjµ(z) (j ∈ Λ). µ=0 Then, by (10.3), we have the following q-difference equation for gj(z):

∑ s j (10.10) αj(qz) s gj(qz) = a(qz)(gj(z) − Qj(z)), Qj(z) = djµz µ. µ=0 Claim 2. None of the functions gj(z) is a polynomial.

Proof of Claim 2. Assume, on the contrary, that gj(z) is a polynomial of degree n. Since a(0) 6= 0, gj(z) − Qj(z) is divisible by z s in K[z]. By comparing both sides of (10.10) this implies that either gj(z) = Qj(z) or n ≥ s. The former gives gj(qz) = 0 by (10.10), which is inconsistent with gj(z) = Qj(z) 6= 0. The latter gives, by comparing the degrees of both sides of (10.10), deg a = s and αjq n = as, which contradicts (5.8). This proves Claim 2.

We can now conclude the proof that the functions (10.5) are linearly independent over K(z). In fact, by Claim 1, we have ∑ z S F (z) = z S F₀(z) + z Sj Fjsj(z)gj(z) = 0. j∈Λ However, by Claim 2, it follows completely analogously to the proof of Lemma 1 of [AV1] that this is not the case. We next show our lemma in full generality. Assume, on the contrary, that the functions (10.4) are linearly dependent over K(z). Take a nontrivial linear dependence relation

∑ m ∑ s−1 ∑ l−1 (10.11) G(z) = F₀(z) + Fjµν(z)fjµν(z) = 0 j=1 µ=0 ν=0 so that the number L defined by ∑ m ∑ s−1 L = ljµ j=1 µ=0 is minimum, where ljµfor each (j, µ) is defined to be the maximal element of the set {ν | Fjµν6= 0}, or zero if this set is empty. Since L ≥ 1, we can take j, sjand ljwith 1 ≤ j ≤ m, 0 ≤ sj≤ s − 1 and 1 ≤ lj≤ l − 1 such that

Fjs j l j 6= 0, Fjsjν= 0 (ν = lj+ 1,..., l − 1).

For simplicity, we write fjsjν= fνand Fjsjν= Fνfor 0 ≤ ν ≤ lj. Then, by (10.3) and (10.11),

a(qz)Fl j (qz) · G(z) − Fl j

(z) · q s j αj(qz)
s G(qz) = 0

can be expressed in the form similar to (10.11), with a nonnegative integer L ′ corresponding to L in this expression. Since the coefficient of fl j

(z) in
this expression is zero, L ′ is smaller than L. Let us show that the coefficient of fl j −1(z), say c(z), is not zero. This will contradict the minimality of L and prove Lemma 10.2. In fact, by setting h(z) = Fl j −1(z)/Flj(z), we have

c(z) = a(qz)(Fl j (qz)Fl j −1(z) + ljFlj(qz)Flj(z) − Flj−1(qz)Flj(z)) = a(qz)Fl j

(z)Fl j (qz)(h(z) + lj− h(qz)),
where h(z) + lj− h(qz) 6= 0 since lj6= 0. This completes the proof of Lemma 10.2.

Remark 10.1. Let A(x) and B(x) be any polynomials. Then the q-series

∑ ∞ n ∏ −1 <u>B(q</u> k <u>)</u> G(y) = y n k A(q) n=0 k=0 satisfies the q-difference equation

(10.12) {A(J/q) − yB(J)}G(y) = A(1/q),

## where J = Jy. Put now

B(x) = (qzx) s, A(x) = a₀ + a₁(qzx) + · · · + at(qzx) t,

where s ∈ Z +, t ≤ s, and a₀at6= 0. Then

∑ ∞ n ∏ −1 <u>(zq</u> k+1 <u>)</u> s G(y) = y n k+1 a(zq) n=0 k=0 satisfies, by (10.12),

(10.13) a₀G(y) + a₁zG(qy) + · · · + atz t G(q t

y) − y(qz) s
G(q s

y) = a(z),
where a(z) = a₀ + a₁z + · · · + atz t. If for any α ∈ K ∗ we define

∑ ∞ <u>q</u> s

(2) <u>z</u> sn n+1
(10.14) gi(z) = G(q i α) = n (q i α) n, i = 0, 1,..., s, a(qz) · · · a(q z) n=0 then (10.13) implies

∑ t aiz i gi(z) − α(qz) s gs(z) = a(z). i=0 Hence the functions 1 and (10.14) are linearly dependent over K(z). In par- ticular, if t = s and αq s = as, then 1, g₀, g₁,..., gs−1are linearly dependent over K(z) and satisfy ∑ s−1 aiz i gi(z) = a(z). i=0

11. Appendix. In this appendix, for the convenience of the readers, we
supply the proof of the following fundamental Lemma 11.1 on a linear homo- geneous difference system and its Corollary 11.1 for a linear homogeneous difference equation; the latter has been used in the proof of Lemma 4.1.

Lemma 11.1. Let (F, φ) be a difference field whose constant field is C, and let φ(y) = P y be <u>a</u> linear homogeneous difference system, where P ∈ GL(m, F). Then a set y₁,..., yr∈ F m of solutions of the system is linearly dependent over F if and only if it is linearly dependent over C.

Proof. Assume that the solutions y₁,..., yr∈ F m of the system are lin- early dependent over F. We shall show that they are linearly dependent over C. We may assume that any ∑ r − 1 vectors among yi’s are linearly in- dependent over F. Let diyi= 0 be a linear dependence relation over F, where we may assume that d₁ = 1. Making ∑φ act on both sides of this relation, we have by the difference system ∑ P φ(di)yi= 0. Since P is non- singular, we obtain φ(di)y∑i= 0. We then subtract the resulting relation from the original one to get ri=2 (di− φ(di))yi= 0, which means φ(di) = di by the assumption on yi’s. This shows our desired assertion. Thus the lemma is proved.

The following corollary to Lemma 11.1 on a linear homogeneous differ- ence equation is an analogue of Lemma 1.2 in Chapter III, §1 of [DGS] on a linear homogeneous differential equation.

Corollary 11.1. Let (F, φ) and C be as in Lemma 11.1, and let L = ∑ r k k=0 dkφ be a linear homogeneous difference operator over F, where di∈ F with dr6= 0. Then the dimension of the set of solutions y ∈ F of Ly = 0 as a C-vector space is at most r.

Proof. Take the maximum integer s for which dr−s6= 0, and define a linear homogeneous difference operator L˜ over F by ∑ s L ˜ = d r−kφ s−k. k=0

Then the set of solutions of Ly = 0 is exactly that of Ly ˜ = 0. We may assume dr= 1; then for any solution y ∈ F of Ly ˜ = 0, the vector y defined by y = t (y, φ(y),..., φ s−1

(y)) satisfies φ(y) = P y, where
  0 1 · · · 0 
............
 P =    . · · · −dr−s−dr−s+1· · · −dr−1 Since P ∈ GL(s, F), and since y is the first component of y, the assertion of the corollary follows directly from Lemma 11.1.

Remark 11.1. Both Lemma 11.1 and its corollary remain valid for a pair (F, φ) with F a field and φ an endomorphism of F, under the notations used in difference fields. Though there is no change in the proofs, we note a point in the proof of Corollary 11.1. Namely, to ensure that the set of solutions of Ly = 0 is exactly that of Ly ˜ = 0, we use the inverse of the isomorphism φ r−s from F to φ r−s

(F).
Note added in proof. Daniel Bertrand has informed us about his recent work [Be], where he obtains independently a result (Corollary of Theorem 1) analogous to our Theorem 2.1.

Acknowledgments. The authors are indebted to the anonymous ref- eree for the careful reading of the manuscript.

References

[AM] M. Amou and T. Matala-aho, On Diophantine approximations of the solutions of q-functional equations II, submitted. [AV1] M. Amou and K. V¨a¨an¨anen, An analogue of Shidlovskii’s lemma for certain q- difference equations, Aequationes Math. 65 (2003), 93–101. [AV2] —, —, On linear independence of theta values, Monatsh. Math. 144 (2005), 1–11. [AV3] —, —, Linear independence of the values of q-hypergeometric series and related functions, Ramanujan J. 9 (2005), 317–339. [Be] D. Bertrand, Multiplicity estimates for q-difference operators, in: Diophantine Geometry, Scuola Norm. Sup. Pisa, to appear. [Bom] E. Bombieri, On G-functions, in: Recent Progress in Analytic Number Theory, Vol. 2 (Durham, 1979), Academic Press, London, 1981, 1–67. [CC] D. V. Chudnovsky and G. V. Chudnovsky, Applications of Pad´e approximations to diophantine inequalities in values of G-functions, in: Lecture Notes in Math. 1135, Springer, 1985, 9–51. [DGS] B. Dwork, G. Gerotto, and F. J. Sullivan, An Introduction to G-Functions, Ann. of Math. Stud. 133, Princeton Univ. Press, 1994. [Kat] M. Katsurada, Linear independence measures for values of Heine series, Math. Ann. 284 (1989), 449–460. [Lan] S. Lang, Introduction to Transcendental Numbers, Addison-Wesley, 1966. [Mat] T. Matala-aho, On Diophantine approximations of the solutions of q-functional equations, Proc. Roy. Soc. Edinburgh Sect. A 132 (2002), 639–659. [Nis] K. Nishioka, Mahler Functions and Transcendence, Lecture Notes in Math. 1631, Springer, 1996. [PS] M. van der Put and M. F. Singer, Galois Theory of Difference Equations, Lecture Notes in Math. 1666, Springer, 1997. [SV] O. Sankilampi and K. V¨a¨an¨anen, On the values of Heine series at algebraic points, Results Math., to appear. [Shi] A. B. Shidlovskii, Transcendental Numbers, de Gruyter Stud. Math. 12, de Gruy- ter, Berlin, New York, 1989. [Sti] Th. Stihl, Arithmetische Eigenschaften spezieller Heinescher Reihen, Math. Ann. 268 (1984), 21–41.

[V¨a¨a] K. V¨a¨an¨anen, On linear independence of the values of generalized Heine series, ibid. 325 (2003), 123–136.

Department of Mathematics Department of Mathematics Gunma University University of Oulu Tenjin-cho 1-5-1, Kiryu 376-8515, Japan P.O. Box 3000 E-mail: amou@math.sci.gunma-u.ac.jp 90014 Oulu, Finland E-mail: tma@sun3.oulu.fi kvaanane@sun3.oulu.fi

Received on 8.6.2006 and in revised form on 25.11.2006 (5217)
