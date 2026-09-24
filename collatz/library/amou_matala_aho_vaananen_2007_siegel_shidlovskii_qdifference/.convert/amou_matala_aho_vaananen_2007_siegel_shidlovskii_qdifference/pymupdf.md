ACTA ARITHMETICA

127.4 (2007)


On Siegel–Shidlovskii’s theory for q-difference equations


by


Masaaki Amou (Kiryu), Tapani Matala-aho (Oulu)

and Keijo V¨a¨an¨anen (Oulu)


Dedicated to Professor Yasuo Morita for his 60th birthday


1. Introduction. In the theory of E-functions Shidlovskii [Shi] proved
an important auxiliary result, known as Shidlovskii’s lemma. The lemma, in
the abstract setting, concerns a solution ~~y~~ = [t] (f1, . . ., fm) K[[z]] [m] for the
∈
system of linear homogeneous differential equations


~~dy~~
dz [=][ P] ~~[y]~~ [,]

where K is an arbitrary field of characteristic zero, P is an m-dimensional
square matrix with entries from K(z), and f1, . . ., fm are linearly independent over K(z). Then, starting from a linear form L1 = A1jfj, A1j ∈ K[z],
we construct linear forms Li+1 = Ai+1,jfj, Ai+1,j K(z), by taking the
∈
ith derivative of L1, where we use the differential system [�] above. For this
construction (or its slightly modified [�] version taking the denominator of Aij
away) Shidlovskii’s lemma asserts the nonvanishing of the m-dimensional determinant det (Aij) whenever the order of the zero of L1 at z = 0 is greater
than (m 1) max deg A1j + c0, where c0 is a positive constant depending
    only on the differential system. The nonvanishing of this determinant is crucial in proving algebraic independence of the values of E-functions. On the
other hand, the Chudnovsky brothers [CC] proved a result in some sense
dual to Shidlovskii’s by replacing a single linear form L1 by simultaneous
linear forms L1j = A10fj + A1j (1 j m). The result plays an essential
≤ ≤
role in the theory of G-functions.

The purpose of the present paper is firstly to prove analogues of both
Shidlovskii’s and Chudnovskys’ results in the context of q-difference equa

2000 Mathematics Subject Classification: Primary 11J72; Secondary 39A13.
Research of M. Amou supported in part by Grant-in-Aid for Scientific Research (No.
15540006), the Ministry of Education, Culture, Sports, Science and Technology of Japan.


[309] ⃝c Instytut Matematyczny PAN, 2007


310 M. Amou et al.


tions, and secondly, to apply these to obtain a linear independence measure
for the values of a fairly wide class of q-series.

For the first aim we take (and fix) a nonzero element q of K which is not
a root of unity, and denote by J the q-difference operator on the rational
function field K(z), or more generally on the Laurent series field K((z)), that
is, J(a) := a(qz), a ∈ K((z)). Then we replace the differentiation operator
above by the q-difference operator. It is worth noting that we may take
a field K with positive characteristic provided that it contains a nonzero
element q different from a root of unity, and that for the result analogous
to Chudnovskys’ we may add an inhomogeneous term to our q-difference
system.

The first part, Sections 1–4, of the paper is organized as follows. First
we state the main results of this part, Theorems 2.1 and 2.2. Since our proof
formally follows the proof for the differential case, it is reasonable to isolate
some arguments which are independent of such differential or difference
system. That is done in Section 3. Then we give the crucial Lemma 4.1 by
introducing an abstract difference system (F, φ), extending the difference
field (K(z), J), and deduce our main results from it together with the results
formulated in the third section. The use of the abstract difference system
(F, φ) is necessary because we have no a priori knowledge of the solution
space, in contrast to the classical differential case. Also, in the proof of
Lemma 4.1 we use a simple fact from the fundamentals of algebraic theory
of linear difference equations, proved in the appendix. Further, we note that
our considerations work also in the Mahler function case (see Remark 4.2).

In the second part, Sections 5–10, we give an application of the first part
by exhibiting a linear independence measure for the values of the solutions,
analytic at z = 0, of the q-difference equation

z [s] ~~y~~ (qz) = a(z)C ~~y~~ (z) + b(z),

where s ∈ Z [+], C ∈ GL(m, K), and a(z) and the components of b(z) belong
to K[z]. This result generalizes and improves the main result of [V¨a¨a] and
implies a general quantitative linear independence result e.g. for the values
of the q-series



q [s][(][n][+1] 2




[+1]

2 [)] n [ν]



ϕµν(z) =



∞


n=0




n=0



a(q) a(q [n] ) [(][q][µ][z][)][n][,]
    - · ·



µ = 0, 1, . . ., s−1; ν = 0, 1, . . ., l−1; l ∈ Z [+] . For detailed references on results
concerning arithmetic properties of the values of q-series we refer to [AV3].
We begin the second part by introducing the notations and main results:
Theorem 5.1, Corollaries 5.1 and 5.2. Then we prove Theorem 6.2 of general
nature, which together with some Pad´e type approximation constructions
implies the truth of our main results. In Section 9 we finally prove linear


q-difference equations 311


independence of the functions under consideration, which is needed in our
results.


2. q-analogues of Shidlovskii’s and Chudnovskys’ lemmas. In
Sections 2–4 we denote by K a field of arbitrary characteristic which has
elements different from roots of unity, and fix such an element q. As in
the introduction we denote by J the q-difference operator on the rational
function field K(z), or more generally on the Laurent series field K((z)),
that is,



J(a) := a(qz), a ∈ K((z)).



Note that J is an automorphism of K(z) fixing an element a ∈ K(z) if and
only if a ∈ K, and the same holds with K(z) replaced by K((z)). In what
follows, for f = µ=M [a][µ][z][µ] [∈] [K][((][z][)),] [a][M] [= 0,] [we] [define] [ord][ f] [to] [be] [M] [.]

We first consider a formal power series solution ~~y~~ = [t] (f1, . . ., fm)
∈
K[[z]] [m] of a linear [�][∞] homogeneous q-difference equation



follows, for f = µ=M [a][µ][z][µ] [∈] [K][((][z][)),] [a][M] [= 0,] [we] [define] [ord][ f] [to] [be] [M] [.]

We first consider a formal power series solution ~~y~~ = [t] (f1, . . ., fm)
∈
K[[z]] [m] of a linear [�][∞] homogeneous q-difference equation



(2.1) J ~~(y~~ ) = P ~~y~~,



where GL(m, K(z)). For A = [t] (A1, . . ., Am) K(z) [m] we define a linear
P ∈ ∈
form



L = ⟨A, ~~y⟩~~ :=



m


j=1




j=1



Ajfj.



Note that



J(L) = ⟨J(A), J ~~(y)~~ ⟩ = ⟨J(A), P ~~y~~ ⟩ = ⟨ [t] PJ(A), ~~y⟩~~ .



Starting from L1 = A1, ~~y~~ with A1 K(z) [m], we define
⟨ ~~⟩~~ ∈



(2.2) Ai+1 := [t] J(Ai) K(z) [m], Li+1 := J(Li) = Ai+1, ~~y~~
P ∈ ⟨ ~~⟩~~



inductively for any i ∈ Z [+] . The following result, which generalizes particular
cases obtained in [AV1], is an analogue of Lemma 8 in Chapter III of [Shi].

Theorem 2.1. Suppose that (2.1) has a solution ~~y~~ = [t] (f1, . . ., fm)
∈
K[[z]] [m] such that f1, . . ., fm are linearly independent over K(z). Let L1 =
A1, ~~y~~, where A1 = [t] (A11, . . ., A1m) K[z] [m] 0 with deg A1j n for
⟨ ~~⟩~~ ∈ \ { } ≤
some positive integer n, and let Ai+1 K(z) [m] for i Z [+] be defined in∈ ∈
ductively by (2.2). If the K(z)-vector space generated by Ai (i Z [+] ) has
∈
dimension r, then


(2.3) ord L1 rn + O(1),
≤

where the constant implied in the O-symbol depends on the system (2.1), but
not on n.


Corollary 2.1. Let the notations be as in Theorem 2.1. If (2.3) does
not hold for any r < m, then det (Aij)1≤i,j≤m does not vanish.


312 M. Amou et al.



Remark 2.1. As is shown in Theorem 3 of [AM], for certain cases
of (2.1), the determinant det (Aij)1≤i,j≤m does not vanish without any additional assumption except the necessary condition A1 = 0.

We next consider a formal power series solution ~~y~~ = t(f1, . . ., fm)
∈ K[[z]] [m] of a linear inhomogeneous q-difference equation



(2.4) J ~~(y~~ ) = P ~~y~~ + b,



where P ∈ GL(m, K(z)) and b ∈ K(z) [m] . In order to consider ~~y~~ we shall
utilize y = [t] (1, f1, . . ., fm), which is a solution of the linear homogeneous
q-difference equation

   - 1 t0



1 t0
J(y) = Py, P = b

      - P

A� K [�] (z�) [m][+1] �having the



.




For B ∈ K(z) and A ∈ K(z) [m][+1] having the first component −B, we
define

[�] L = By + A.



Note that



L�) + = J B(y�A +) =A.�



J(L [�] ) = J(B)J(y) + J(A) = J(B)Py + J(A).

by the inverse� matrix [�] P [−][1] of P [�],�we have [�]



Then, multiplying by the inverse matrix P [−][1] of P, we have

P [−][1] J(L) = J(B)y + P [−][1] J(A).

[�] [�]



P [−][1] J(L) = J(B)y + P [−][1] J(A).

1,0y + A1 with A1,0 K(z)

- - - ∈� 


Starting from L1 = A1,0y + A1 with A1,0 K(z) and A1 = [t] ( A1,0, A1,1,
∈               . . ., A1,m) K(z) [m][+1], we define
∈

[�]                  - [�] [�]

[−][1] [m][+1]



(2.5) Ai+1,0 := J(Ai,0) K(z), Ai+1 := J(Ai) K(z) [m][+1],
∈ P [−][1] ∈

and

                -                -                
[−][1]



and



(2.6) Li+1 := J(Li) = Ai+1,0y + Ai+1
P [−][1]

inductively for any i Z [+] . By definition the first

            - ∈            -            -            -            


inductively for any i Z [+] . By definition the first component of Ai is Ai,0
∈          and that of Li is 0.

The following result, which generalizes particular cases obtained in [V¨a¨a] [�]
and [AV2], is [�] an analogue of Theorem 3.1 of [CC].



The following result, which generalizes particular cases obtained in [V¨a¨a]
and [AV2], is an analogue of Theorem 3.1 of [CC].

Theorem 2.2. Suppose that (2.4) has a solution ~~y~~ = [t] (f1, . . ., fm)
∈
K[[z]] [m] such that 1 and f1, . . ., fm are linearly independent over K(z). Let

L1 = A1,0y + A1 with y = [t] (1, f1, . . ., fm), where A1,0 K[z] 0 and
∈ \ { }
A1 = [t] ( A1,0, A1,1, . . ., A1,m) K[z] [m][+1] 0 satisfy max deg A1,j n

   - ∈ \ { } ≤
with� a positive� �integer n�, and let Ai := [t] ( Ai,0, Ai,1, . . ., Ai,m) K(z) [m][+1]

            - ∈

for� i ∈ Z [+] be defined inductively by (2.5). If the K(z)-vector space generated
by Ai (i Z [+] ) has dimension r [�] m, then



for i ∈ Z [+] be defined inductively by (2.5). If the K(z)-vector space generated
by Ai (i Z [+] ) has dimension r m, then
∈ ≤

(2.7) min ord L1,j n + O(1),

j ≤

[�]



ord L1,j n + O(1),
j ≤



(2.7) min


q-difference equations 313


where L1,j = A1,0fj + A1,j K[[z]] (1 j m) and the implied constant
∈ ≤ ≤
depends on the system (2.4), but not on n.


Corollary 2.2. Let the notations be as in Theorem 2.2. If (2.7) does
not hold, then det (Aij)1≤i≤m+1, 0≤j≤m does not vanish.


Remark 2.2. The assertion of Theorem 2.2 also holds for certain Mahler
functions (see Remark 4.2 at the end of Section 4).


3. General formalism. In this section we formalize certain arguments
used in the proof of Shidlovskii’s and Chudnovskys’ results, which are independent of any differential system. More precisely, we state and prove three
lemmas among which Lemmas 3.1 and 3.3 are essentially contained in the
proof of Lemma 8 in Chapter III, §5 of [Shi] (see Chapter VII, §3 of [Lan]),
and Lemma 3.2 in the proof of Theorem 3.1 of [CC]. To this end we first
give a fundamental notation.

Let K be a field of arbitrary characteristic. Let d and r be positive
integers with r d. For any r d matrix A = ( ~~α~~ 1, . . ., ~~α~~ d) with ~~α~~ i K(z) [r]
≤ × ∈



having rank r we define δ(A) by δ(A) := 0 if r = d, and



~~α~~ j =

i∈I

��� 






δ(A) := max max

I (i,j)∈I×I



deg dij




i∈I



dij ~~α~~ i, dij K(z)
∈



if r < d, where I in the first maximum runs over all subsets of {1, . . ., d} with
r elements for which ~~α~~ i (i I) are linearly independent over K(z), and I is
∈
the complement of I in {1, . . ., d}. Here by the degree of a rational function
we mean the maximum of the degrees of its numerator and denominator,
which are assumed to be relatively prime.

Lemma 3.1 (Shidlovskii). Let m and r be positive integers with r ≤ m,
A = (aij) be an r m matrix with aij K[z] having rank r, and f1, . . ., fm
× ∈
be elements of K[[z]] which are linearly independent over K(z). Then, for
li = j=1 [a][ij][f][j] [(1][ ≤] [i][ ≤] [r][),] [we] [have]

(3.1) min ord li r max [+][ c][1][,]

[�][m] i ≤ i,j [deg][ a][ij]



j=1 [a][ij][f][j] [(1][ ≤] [i][ ≤] [r][),] [we] [have]



ord li r max
i ≤ i,j



(3.1) min




[+][ c][1][,]
i,j [deg][ a][ij]



where c1 is a positive constant depending only on f1, . . ., fm and δ(A).


Proof. Renumbering the fi if necessary, we may assume that the first r
columns of A are linearly independent over K(z). Then we have a decomposition A = (B, BB [′] ) = B(Er, B [′] ), where B is an element of GL(r, K[z]),
B [′] = (bij) is an r (m r) matrix with entries from K(z), and Er is the
×        r-dimensional unit matrix. Then, for f = [t] (f1, . . ., fm) and L = [t] (l1, . . ., lr),
we have L = Af = B(Er, B [′] )f . Hence, multiplying by (∆ij), where B [−][1] =
∆ [−][1] (∆ij) with ∆ = det B, we get (∆ij)L = ∆(Er, B [′] )f . Equating the first


314 M. Amou et al.


components on both sides, we have



(3.2)



r


j=1




∆1jlj = ∆g, g = f1 +



m−r


j=1




b1jfr+j.



j=1



j=1



Let D K[z] be a common denominator of b1j’s with max(deg(Db1j), deg D)
∈
δ(A)m. Since f1, . . ., fm are linearly independent over K(z), by Lem≤
ma 2.1 in Chapter VII, §3 of [Lan], we have a bound for ord(Dg) yielding
ord g c1. Hence the assertion of Lemma 3.1 follows directly from (3.2).
≤

Lemma 3.2 (Chudnovskys). Let m and r be positive integers with r ≤ m,
A = (aij) be an r (m + 1) matrix with aij K[z] (1 i r, 0 j m)
× ∈ ≤ ≤ ≤ ≤
having rank r, and f1, . . ., fm be elements of K[[z]] which together with 1
are linearly independent over K(z). Then, for lij = ai0fj + aij (1 i r,
≤ ≤
1 j m), (a10, . . ., ar0) = [t] 0 we have
≤ ≤



i




i



(3.3)



i




i



min ord lij

j ≤



max deg aij + c2,

j



where c2 is a positive constant depending only on f1, . . ., fm and δ(A). In
particular,



i,j [ord][ l][ij] [≤] [max] i,j



min




[+][ c][3] (c3 = r [−][1] c2).
i,j [deg][ a][ij]



Proof. As in the proof of Lemma 3.1 we obtain a decomposition A =
(B, BB [′] ) = B(Er, B [′] ), where B is an element of GL(r, K[z]) and B [′] = (bij)
is an r × (m + 1 − r) matrix with entries from K(z). Define an (m + 1) × r
matrix G by







= ( [t] GI, [t] GII ),




tG =











f1 1 0 0 0 0

           - · ·           - · ·
... ... ... ... ...   - · · 0
fr 0 0 1 0 0

           - · ·           - · ·



where GI and GII are an r-dimensional square matrix and an (m +1 r) r

                   - ×
matrix, respectively. Then we have AG = (ai0fj + aij). Hence, multiplying
by (∆ij), where B [−][1] = ∆ [−][1] (∆ij) with ∆ = det B, we get (∆ij)(ai0fj +aij) =
∆(GI + B [′] GII ). Taking the determinants of both sides, we have



(3.4) ∆ [r][−][1] det (ai0fj + aij) = ( 1) [r][+1] ∆ [r][�]

          


r−1


j=1




(b11 + fr) −



bj+1,1fj



.




j=1



As in the final part of the proof of Lemma 3.1, the assertion of the lemma
follows directly from (3.4).


The above lemmas show the importance of estimating δ(A) in the case
r < d. To state the next lemma we use the following notations. Let d and
r be again positive integers with r ≤ d. Let C be a field extension of K
and F be a field extension of K(z) satisfying K(z) ⊂ C(z) ⊂ F . For any


q-difference equations 315


U GL(d, F ) we denote by C the C-vector space generated by the column
∈ U
vectors of U . Then, for any r × d matrix A with entries from K(z), we
denote by C(A) the subspace of C consisting of the elements which are
U U
orthogonal to all row vectors of A.


Lemma 3.3 (Shidlovskii). Let F, C(z), U, and C be as above, and let
U

C be the C-vector space generated by all monomials of the entries of U

U [(][d][)]



C be the C-vector space generated by all monomials of the entries of U

U

with degrees at most d. Then, for any r ×d matrix A with entries from K(z)
having rank r such that dimC C(A) d r, δ(A) is uniformly bounded from
U ≥               above by a positive constant depending only on
UC [(][d][)][.]

Proof. We may assume r < d. Let U [′] be a d × (d − r) matrix whose
column vectors belong to C(A) and are linearly independent over C. Since
U
U GL(d, F ), the rank of U [′] is d r. By the definition of C(A) we have
∈  - U
AU [′] = O. Let us rearrange the column vectors of A and the row vectors
of U [′] so that the resulting matrices A [′] and U [′′] also satisfy A [′] U [′′] = O, and
A [′] decomposes as (B, BB [′] ), where B is a nonsingular r × r matrix and
B [′] = (bij) is an r (d r) matrix with max deg bij = δ(A). Then, denoting
×        by UI and UII the matrices consisting of the first r and the last d r rows
                             of U [′′], we have



C [.]



= B(UI + B [′] UII ) = O.




A [′] U [′′] = (B, BB [′] )



UI
UII




Since B is nonsingular, we obtain UI + B [′] UII = O. This means that the
rank of UII is at least the rank of U [′′], thus, UII is nonsingular. Hence we
have B [′] = −UI UII [−][1][,] [which] [implies] [that] [each] [b][ij] [can] [be] [expressed] [as] [a]



have B [′] = −UI UII [,] [which] [implies] [that] [each] [b][ij] [can] [be] [expressed] [as] [a]

quotient of elements from UC [(][d][)][.] [We] [can] [now] [conclude] [the] [proof] [by] [applying]



quotient of elements from UC [.] [We] [can] [now] [conclude] [the] [proof] [by] [applying]

Lemma 2.2 in Chapter VIII of Dwork et al. [DGS] (which is essentially due
to Shidlovskii).



4. Proof of the main results. In general, for a field F and an automorphism φ on F we call a pair (F, φ) a difference field. It is easily seen that
a subset C of F consisting of the elements a ∈ F with φ(a) = a is a field,
which is called the constant field of (F, φ). In this section we introduce a difference field (K(z), φ) with constant field K including φ = J as a particular
case, and prove the crucial Lemma 4.1 with the aid of Lemma 3.3. Then
we deduce Theorems 2.1 and 2.2 from Lemma 4.1 together with Lemma 3.1
and Lemma 3.2, respectively.


Lemma 4.1. Let (K(z), φ) be a difference field with constant field K.
Assume that φ [i] (z) = φ [j] (z) for any i, j ∈ Z [+] with i = j, where φ [i] is the
ith iteration of φ. Let P ∈ GL(d, K(z)) with a positive integer d, and let
A1 be a nonzero vector in K(z) [d] . Starting from A1 we define for i Z [+]
∈


316 M. Amou et al.


inductively

(4.1) Ai+1 := [t] Pφ(Ai) K(z) [d],
∈

and denote by r the dimension of the K(z)-vector space generated by Ai
(i Z [+] ). Then the first r vectors A1, . . ., Ar are linearly independent, and
∈
for the r d matrix A having the transpose of Ai in the ith row, δ(A) is
×
bounded from above by a positive constant which depends on the linear homogeneous difference system

(4.2) φ ~~(y~~ ) = P ~~y~~, ~~y~~ = [t] (y1, . . ., yd),

but not on the choice of any particular initial vector A1.


Proof. Let k be the positive integer such that the first k vectors of Ai are
linearly independent, but the first k +1 vectors are not. Using the expression



(4.3) Ak+1 =


we have



k


i=1




giAi, gi K(z),
∈



Ak+2 = [t] Pφ(Ak+1) =



k


i=1




φ(gi) [t] Pφ(Ai) =



k


i=1




φ(gi)Ai+1.



i=1



i=1



This implies that k = r, which proves the first assertion of the lemma.



To estimate δ(A) we construct a difference field extending (K(z), φ) as
follows. Let uij (1 i, j d) be indeterminates which are algebraically
≤ ≤
independent over K(z), and denote by F the rational function field K(z, uij).
Then we extend φ to an automorphism of F, also called φ, by


(4.4) φ(U ) = PU, U = (uij) GL(d, F ),
∈

which is well defined by our assumption P ∈ GL(d, K(z)). Let C be the constant field of (F, φ). We note an important fact that z is still transcendental
over C. To show this assume that



(4.5)



k


j=0




j=0



Cjz [j] = 0, Cj C.
∈



Making φ act repeatedly on equality (4.5), we get the equalities Cjφ [i] (z) [j]

= 0 (0 i k). Since det (φ [i] (z) [j] )0≤i,j≤k is a Vandermonde determinant, it
≤ ≤
does not vanish because of our assumption on φ. This implies that [�] Cj = 0



= 0 (0 i k). Since det (φ [i] (z) [j] )0≤i,j≤k is a Vandermonde determinant, it
≤ ≤
does not vanish because of our assumption on φ. This implies that Cj = 0
for all j, as desired.

To estimate δ(A) we introduce C and C(A) for U, C, and A as in the
U U
previous section. Let be the C-vector space consisting of σ( ~~u)~~ := A1, ~~u~~
W ⟨ ~~⟩~~
for ~~u~~ C. Note that the map σ from C to is C-linear. We show that
∈U U W
the kernel of σ is C(A). In fact, the inclusion C(A) Ker σ holds trivially.
U U ⊆
To see the opposite inclusion, setting Pi = φ [i] (P )φ [i][−][1] (P ) P, we note that
                                                       - · ·


q-difference equations 317



Ai+1 = [t] Piφ [i] (A1) and φ [i] ( ~~u)~~ = Pi ~~u~~ for ~~u~~ C. It follows that, for u = σ( ~~u)~~
∈U
with ~~u~~ C and for i Z [+],
∈U ∈



(4.6) φ [i] (u) = φ [i] (A1), Pi ~~u~~ = Piφ [i] (A1), ~~u~~ = Ai+1, ~~u~~ .
⟨ ~~⟩~~ ⟨ [t] ~~⟩~~ ⟨ ~~⟩~~



Hence, for u = σ( ~~u)~~ (= A1, ~~u~~ ), u = 0 implies that φ [i] (u) = Ai+1, ~~u~~ = 0,
⟨ ~~⟩~~ ⟨ ~~⟩~~
which shows the inclusion Ker σ C(A), as desired. Moreover, assuming
⊆U
the expression (4.3) with k replaced by r, we deduce from (4.6) that, for
u = σ( ~~u)~~ with ~~u~~ C,
∈U



r


i=1




φ [r] (u) =



r


i=1

- 


giAi, ~~u~~



r


i=1




i=1



giφ [i][−][1] (u).



i=1



=




i=1



gi Ai, ~~u~~ =
⟨ ~~⟩~~



This means that every u = σ( ~~u)~~ satisfies the same linear homogeneous
difference equation of order r. Hence, as in the case of linear homogeneous
differential equations, the dimension of W is at most r by Corollary 11.1 in
the Appendix. We now combine the above observations to get

(4.7) dimC UC(A) = dimC Ker σ = d − dimC Im σ ≥ d − r.

Thus, by Lemma 3.3, we obtain a bound for δ(A) depending on the system (4.2), but not on A. This completes the proof of the lemma.



(4.7) dimC UC(A) = dimC Ker σ = d − dimC Im σ ≥ d − r.



Remark 4.1. The idea of constructing (F, φ) comes from [PS], where
van der Put and Singer construct a Picard–Vessiot ring for the system (4.2),
which corresponds to a Picard–Vessiot extension in the case of differential
equations. For the details, see [PS].

Proof of Theorem 2.1 and Corollary 2.1. Let Ai = t(Ai1, . . ., Aim)
(i ∈ Z [+] ) and r be as in Theorem 2.1. Since (4.1) with d = m, φ = J,
P =, and A1 = A1 corresponds to the definition of Ai+1 given in (2.2), we
P
see by the first assertion of Lemma 4.1 that the first r vectors A1, . . ., Ar are
linearly independent over K(z). Then, by the second assertion of Lemma 4.1,
we have δ( ) = O(1) for the r m matrix = (Aij), where the implied
A × A
constant depends only on the system (2.1). We now apply Lemma 3.1 by
taking a common denominator D of all entries of A into account, where
deg D = O(1) and ord D = O(1). This means that we set aij = DAij and
li = DLi in Lemma 3.1. Since, by the definition (2.2), deg aij n + O(1)
≤
and ord li = ord l1, and since δ(D ) = δ( ) = O(1), we obtain the desired
A A
bound for ord L1 given in (2.3). This completes the proof of Theorem 2.1.


Under the assumption of Corollary 2.1, it follows directly from Theorem 2.1 that the dimension of the K(z)-vector space generated by Ai
(i Z [+] ) is m. Then, as noted above, the first m vectors A1, . . ., Am are
∈
linearly independent over K(z). Thus Corollary 2.1 is proved.

Proof of Theorem 2.2 and Corollary 2.2. Let Ai = [t] (−Ai,0, Ai,1, . . .,Ai,m)
(i ∈ Z [+] ) and r be as in Theorem 2.2. Then (4.1) with d = m + 1, φ = J,

[�]


318 M. Amou et al.


P = [t] ( ), and A1 = A1 corresponds to (2.6). The remaining part of the
P [−][1]
proof, using Lemma 3.2 instead of Lemma 3.1, is completely similar to the
corresponding part of the proof of Theorem 2.1. The deduction of Corol
[�] [�]
lary 2.2 from Theorem 2.2 is also similar to that of Corollary 2.1 from
Theorem 2.1. This completes the proof of Theorem 2.2 and its corollary.


Remark 4.2 (A variant for Mahler functions). We here explain briefly
a variant of Theorem 2.2 for certain Mahler functions (see [Nis]). Let J be
an endomorphism of K(z), or more generally of K((z)), defined by

[�]

J(a) := a(z [h] ), a ∈ K((z)),

where h ∈ Z [+], h ≥ 2. In� the theory of Mahler functions (of one variable)
we consider solutions of certain (systems of) functional equations involving
the transformation J. In particular, we can consider the system (2.4) with

J instead of J, namely,

[�] J ~~y~~ = ~~y~~ + b.



J(a) := a(z [h] ), a ∈ K((z)),

In the theory of Mahler




J instead of J, namely,
J ~~y~~ = P ~~y~~ + b.


In this setting the statement of Theorem

~~�~~



In this setting the statement of Theorem 2.2 with J instead of J remains
valid. To show this we first note that Lemma 4.1 still holds upon replacing
an automorphism φ of K(z) with an endomorphism φ of K(z). In fact, by

[�]
the remark at the end of the Appendix, we do not need any essential change
in the proof. Hence, by the inequality (3.3) in Lemma 3.2, we obtain



r−1


i=0




r−1


i=0




i=0



i=0



h [i] min ord L1j

j ≤



h [i] max deg A1j + O(1),

j



which implies the desired assertion.



5. Linear independence results for function values. Let K be
an algebraic number field of degree κ over Q. In the following we shall
consider arithmetic properties of certain analytic solutions of the q-difference
equation



(5.1) z [s] ~~y~~ (qz) = a(z)C ~~y~~ (z) + b(z),

where s ∈ Z [+], C ∈ GL(m, K), a(z) ∈ K[z] satisfies a(0) = 0 and t :=
deg a(z) ≤ s. Further, let u = deg b(z) ≤ s denote the maximum of the
degrees of the components of b(z) ∈ K[z] [m] .

We shall now introduce the notations to be used in our arithmetic results.
If the finite place v of K lies over the prime p, we write v | p, and for an infinite
place v of K we write v . We normalize the absolute value v of K so
| ∞ | |
that

p v = p [−][1] if v p,
| | |
x v = x if v,
| | | | | ∞


q-difference equations 319



where | | denotes the ordinary absolute value in Q. By using the notation



α v = α v
∥ ∥ | | [κ][v][/κ]



v [v], κv = [Kv : Qv],



the product formula has the form



v




v



α v = 1 α K [∗] .
∥ ∥ ∀ ∈



The height H(α) of α is defined by the formula



v [= max][{][1][,][ ∥][α][∥][v][}][,]



H(α) =



v




v



α v
∥ ∥ [∗]



v [,] α v

[∗] ∥ ∥ [∗]



and the height H( ~~α)~~ of the vector ~~α~~ = [t] (α1, . . ., αm) K [m] is given by
∈



v [=] max
i=1,...,m [{][1][,][ ∥][α][i][∥][v][}][.]



H( ~~α)~~ =



v




v



~~α~~ v
~~∥~~ ∥ [∗]



v [,] ~~α~~ v

[∗] ∥ ~~∥~~ [∗]



Further, for any place v of K, and q K [∗] with q v = 1, we define the
∈ ∥ ∥
number



l = lq = [log][ H][(][q][)]



log q v
∥ ∥



.



From now on we assume that v is a place of K and q ∈ K [∗] is such
that q v < 1 (implying λ 1). Then, as we prove in Section 7, the
∥ ∥ ≤−
equation (5.1) has a unique solution f (z) with components fi(z) converging
in some neighbourhood of the origin in Kv, and using (5.1) we define fi(z)
for all z Kv satisfying a(q [k] z) = 0 for all k = 0, 1, . . . . We are interested in
∈
linear independence of the values of these functions.



To state our result we choose 0 < δ < 1, and define



where


Let



A(τ ) = sτ [2] /2 + mτ + K, B(τ ) = sτ [2] /2 + (m + 1 − δ)τ,


K = m [2] /2 + ((m + 1 − δ) [3]   - m [3] )/(6δ).



B( 0)
(5.2) µ = µ( 0) =
B( 0) + λA( 0) [,]

where 0 [is] [the] [positive] [solution] [of]

(5.3) s(1 − δ) [2] + (s(1 − δ)δm − 2sK) - (sδm + 2(m + 1 − δ))K = 0.

Note that B( 0) > A( 0). Then we have



Theorem 5.1. Assume that the functions 1, f1(z), . . ., fm(z) are linearly
independent over K(z), and let α ∈ K [∗] satisfy a(αq [k] ) = 0, k = 0, 1, . . . . If




[0][)]
(5.4)

        - [B] A( [(] 0)



A( 0) [< λ][ ≤−][1][,]


320 M. Amou et al.


then the numbers 1, f1(α), . . ., fm(α) belonging to Kv are linearly independent over K. Further, there exist positive constants C, D, H0 depending
on (5.1), α and δ such that for all l = [t] (l0, l1, . . ., lm) K [m][+1] 0, we
∈ \ { }
have

C
(5.5) |l0 + l1f1(α) + · · · + lmfm(α)|v - H [µκ/κ][v] H [D][(log][ H][)][−][1][/][2] [,]

where H = max(H(l), H0) and µ is given in (5.2).

Clearly the condition (5.4) restricts the choice of q, but already λ = −1
contains several interesting cases, for example the following:



1. K = Q or an imaginary quadratic field, v is the infinite place of K,
and q = 1/r, r v  - 1, r ZK, the ring of integers in K;
∥ ∥ ∈
2. K = Q, v = p, and q = p [l], l ∈ Z [+] ;
3. q is a negative power of a PV-number, for example in K = Q(√5),



q is a negative power of a PV-number, for example in K = Q( 5),

q1 = (1 + ~~√~~ 5)/2, q = q1 [l] [,] [l] [Z][−][.]



~~√~~



5)/2, q = q1 [l] [,] [l][ ∈] [Z][−][.]



To give a more precise idea of µ we consider the values λ = −1 and δ = 1/2.
Then we have (see Section 9)

8m
(5.6) µ
≤ 8m 1 [(8][sm][2][ + (][s][ + 4)][m][ +][ s/][3 + 2)][.]
           
Theorem 5.1 generalizes and improves Theorem 1 of [V¨a¨a] (see also [AV3]
for other earlier results generalized by our theorem).



8m
(5.6) µ
≤ 8m 1 [(8][sm][2][ + (][s][ + 4)][m][ +][ s/][3 + 2)][.]
           


Let q, s and a(z) be as above, and let α1, . . ., αm be nonzero elements of
K satisfying



(5.7) αi/αj = q [n] for all i = j, n Z.
∈



Let



a(z) =



t


ν=0




ν=0



aνz [ν], a0at = 0.



If deg a(z) = s, assume further that for all i = 1, . . ., m and n = s, s +1, . . .,



(5.8) αiq [n] = as.



Further, we use the notations [a(z)]0 = 1 and [a(z)]n = a(z)a(qz) · · · a(q [n][−][1] z)
for all n ∈ Z [+] . In Corollary 5.1 we consider the functions



n [ν] (q [µ] αj) [n],



q [s][(][n][+1] 2




[+1]

2 [)] z [sn]



fjµν(z) =



∞


n=0




n=0




[a(qz)]n



where j = 1, . . ., m; µ = 0, 1, . . ., s − 1; ν = 0, 1, . . ., l − 1.



Corollary 5.1. Let α1, . . ., αm be as above, and let α K [∗] satisfy
∈
a(αq [k] ) = 0, k = 1, 2, . . . . Assume further that the condition (5.4) of Theorem 5.1 is satisfied with m replaced by M = msl. Then the M + 1 num

q-difference equations 321


bers 1, fjµν(α) belonging to Kv are linearly independent over K and have a
linear independence measure given in Theorem 5.1.


If we define



q [s][(][n][+1] 2 [)]

[a(q)]n



ϕµ(z) =


and for ν = 0, 1, . . .,



∞


n=0




(q [µ] z) [n], µ = 0, 1, . . ., s − 1,



∞


n=0




ν
ϕµ(z) =




q [s][(][n][+1] 2 [)] n [ν]

[a(q)]n



ϕµν(z) =



z [d]

dz




(q [µ] z) [n],



then Corollary 5.1 implies



Corollary 5.2. Let α1, . . ., αm be as above and assume that a(q [k] ) = 0,
k = 1, 2, . . . . Assume further that the condition (5.4) of Theorem 5.1 is
satisfied with m replaced by M = msl. Then the M + 1 numbers 1, ϕµν(αj),
j = 1, . . ., m; µ = 0, 1, . . ., s 1; ν = 0, 1, . . ., l 1, belonging to Kv are
            -             linearly independent over K and have a linear independence measure given
in Theorem 5.1.

In the special case a(z) = (1 b1z) (1 btz), t < s, with bi K [∗] this
              -               - · ·               - ∈
corollary follows from Theorem 1 of [SV] which generalizes earlier results
of Stihl [Sti] and Katsurada [Kat]. There the explicit Pad´e approximation
construction is used and the dependence on H in the measure is better than
in our more general result.


6. A theorem on linear independence measure. In this section our
aim is to formulate and prove a general theorem to be used in the proof of
Theorem 5.1. Assume that we have a sequence of linear forms



(6.1) Ln,T = Bn,T Θ + An,T
of Θ = [t] (Θ1, . . ., Θm) ∈ K [m] v [,] [where] [B][n,T] [∈] [K][,]



of Θ = [t] (Θ1, . . ., Θm) ∈ K [m] v [,] [where] [B][n,T] [∈] [K][,] [A][n,T] [=] [t][(][A][n,T,][1][, . . ., A][n,T,m][)]

K [m] and Ln,T = [t] (Ln,T,1, . . ., Ln,T,m). Let
∈



w [,][ ∥][A][n,T]

[∗] [∥][∗]



(6.2) max Bn,T w
{∥ ∥ [∗]



w [} ≤] [P][w][(][n, T] [)] ∀w,



(6.3) Ln,T v Rv(n, T ),
∥ ∥ ≤



and let 1 [,] 2 [with] 1 [<̺] 2 [and] [c] 4 [be] [positive] [constants] [independent] [of] [n]
such that



= 0


[and]

�������



(6.4) ∆n,T =



�������



Bn,T Bn,T +1 . . . Bn,T +m

- - An,T,1 An,T +1,1 . . . An,T +m,1
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
An,T,m An,T +1,m . . . An,T +m,m



with some integer T ∈ [ 1n,̺ 2 [n][ −] [m][]] [for] [all] [n][ ≥] [c] 4 [.] [(Here] [and] [later] [on,] [c] i [’s]
are positive constants independent of n.)


322 M. Amou et al.


Now we suppose that the assumptions (6.2)–(6.4) are valid with



w




Pw(n, τn) c [n] 5
≤


Rv(n, τn) c [n] 6
≤



(6.5) Pw(n, τn) ≤ c [n] 5 [H][(][q][)][A][(][τ] [)][n][2][,] c5 ≥ 1,

w

   
(6.6) Rv(n, τn) ≤ c [n] 6 [∥][q][∥][B] v [(][τ] [)][n][2], c6 ≥ 1,



w



for all 1 [≤] [τ] [≤] 2 [.] [In] [(6.5)] [and] [(6.6)] [we] [also] [suppose] [that] [A][(][τ] [)] [and] [B][(][τ] [)]
are bounded positive functions on the interval 1 [≤] [τ] [≤] 2 [satisfying]



(6.7) B(τ ) + λA(τ ) c7
≥
with some c7 - 0. Further we define



B(τ )
µ(τ ) = µ = sup µ(τ ).
B(τ ) + λA(τ ) [,] 1 [≤][τ] [≤] 2



Theorem 6.1. If the above assumptions (6.4)–(6.7) are valid, then there
exist positive constants C, D and H0 depending on the numbers Θ1, . . ., Θm
and 1 [,] 2 [,] [c] 4 [,] [c] 5 [,] [c] 6 [and] [c] 7 [such] [that]



C
(6.8) |β0 + β1Θ1 + · · · + βmΘm|v - H [µκ/κ][v] H [D][(log][ H][)][−][1][/][2]



for all β = [t] (β0, β1, . . ., βm) K [m][+1] 0 with H = max H(β), H0 .
∈ \ { } { }



Proof. Let



Using (6.1) we have



Λ := β0 + β1Θ1 + · · · + βmΘm.



(6.9) Bn,T Λ = Bn,T β0 −⟨β, A [�] n,T ⟩ + ⟨β, L [�] n,T ⟩ = Gn,T + ⟨β, L [�] n,T ⟩,

where β = [t] (β1, . . ., βm) and Gn,T = Bn,T β0 β, An,T .
−⟨ ⟩



where β = [t] (β1, . . ., βm) and Gn,T = Bn,T β0 β, An,T .
−⟨ [�] ⟩

From the determinant condition (6.4) it follows that
integer [�] T [′] [ 1n,̺ 2 [n][].] [Thus] [we] [may] [use] [the] [product]



From the determinant condition (6.4) it follows that Gn,T ′ = 0 with some
integer T [′] ∈ [ 1n,̺ 2 [n][].] [Thus] [we] [may] [use] [the] [product] [formula] [and] [(6.9)] [to]
get



1 =

w

 


Gn,T ′ w = Bn,T ′Λ β, Ln,T ′ v
∥ ∥ ∥ −⟨ [�] ⟩∥



w=v




Pw(n, T [′] )



(6.10) 1 = Gn,T ′ w = Bn,T ′Λ β, Ln,T ′ v Gn,T ′ w

∥ ∥ ∥ −⟨ ⟩∥ ∥ ∥



w



w=v



( β vRv(n, T [′] ) + Λ vPv(n, T [′] ))2 [κ]
≤ ∥ [�] ∥ ∥ ∥

w=v

[�]

[′]



w=v




∥β∥w [∗] [.]



w=v



By choosing T [′] = τn, where τ ∈ [ 1,̺ 2 [],] [we] [have]



(6.11) 1 c [n] 6 [∥][q][∥][B] v [(][τ] [)][n][2] H(β)c [n] 5 [H][(][q][)][A][(][τ] [)][n][2] [+][ c][n] 5 [∥][Λ][∥][v][H][(][β][)][H][(][q][)][A][(][τ] [)][n][2]

≤



1 c [n] 6 [∥][q][∥][B] v [(][τ] [)][n][2] H(β)c [n] 5
≤



where



≤ S(n, τ ) + W (n, τ ),



S(n, τ ) = 2 [−][1] c [n]




[n] 5 [∥][Λ][∥][v][H][(][β][)][H][(][q][)][A][(][τ] [)][n][2][.]



W (n, τ ) = c [n]




[n] 8 [H][(][β][)][∥][q][∥] v [(][B][(][τ] [)+][λA][(][τ] [))][n][2],


q-difference equations 323


Now we proceed in the usual way (see e.g. [Mat, formulae (3.22)–(3.28)]).
Choosing H large enough, say H H0, and using (6.7) we can find a largest
≥
n1 c4 such that
≥
(6.12) S(n1, τ ) 1/2.
≥

Consequently, (6.12) implies


(6.13) W (n1 + 1, τ ) > 1/2.

First we use the inequality (6.12) to get



n1 + [log][ H][(][β][)]

log q v
∥ ∥



(B(τ ) + λA(τ ))n [2]



≤ 0,



which implies the bounds




[2] 1 [+] log c8

log q v
∥ ∥



log H(β)

(6.14) n1 c9 + ≤ ~~�~~ (B(τ ) + λA(τ )) log q v

∥ ∥
and



(6.14) n1 ≤ c9 +



log H(β)

- (B(τ)+ λA(τ)) log q v
∥ ∥



(6.15) n [2] 1 9 [+ 2][c][9]

[≤] [c][2]




   - log H(β)

- (B(τ)+ λA(τ)) log q v
∥ ∥



.



Then using (6.13) and the bounds (6.14), (6.15) we get



(6.16) 1/2 < ∥Λ∥vH(β)c [n] 10 [1][H][(][q][)][A][(][τ] [)][n] 1 [2]



log H(β),



< Λ vH(β)c11H(β) [−][λA][(][τ] [)][/][(][B][(][τ] [)+][λA][(][τ] [))+][c][12][/][√]
∥ ∥



where c11 = c11(τ ) and c12 = c12(τ ) are bounded by the assumption (6.7).
The estimate (6.16) is valid for some 1 [≤] [τ] [≤] 2 [and] [hence] [the] [choice]



B(τ )

µ = sup

1 [≤][τ] [≤] 2 B(τ ) + λA(τ )

proves (6.8).



µ = sup



1 [≤][τ] [≤] 2



7. A construction by Siegel’s lemma. By setting



a(z) =


b(z) =



t


ν=0

�u



ν=0

u


ν=0




bνz [ν], f (z) =



aνz [ν], a0at = 0,



∞


ν=0




f νz [ν],



ν=0



we see that ~~y~~ = f satisfies (5.1) if and only if



f ν = a [−] 0 [1]
  



[−] 0 [1] 0

[C][−] ~~[1]~~ [b][ν] [−] [a][−][1]



min(t,ν)


j=1




j=1




[b][ν]

(7.1) f ν = a0 0 ajf ν−j, 0 ν < s,

      - [C] [−] [a] ≤



f ν = a [−] 0 [1]
  



[−] 0 [1] 0

[C][−][1][(][b][ν] [−] [q][ν][−][s][f][ ν][−][s][)][ −] [a][−][1]



t


j=1




j=1



(7.2) f ν = a0 [(][b][ν] [−] [q] [f][ ν][−][s][)][ −] [a] 0 ajf ν−j, ν s,

      - [C] ≥


324 M. Amou et al.


where bν = 0 for all ν - u. If v is a place of K such that q v < 1, it follows
| |
that

(7.3) f ν v c [ν] 13 [+1]
∥ ∥ ≤

for some constant c13 1 depending on v and (5.1). Furthermore, the
≥
recursion (7.2) implies that for any place w,



(7.4) f ν w (2m + t) [δ][(][w][)][ν] ζ 1 w
∥ ∥ ≤ ∥ ∥ [ν][+1]



w [∗] [(][ν] 2



w q

[ν][+1] ∥ ∥ [∗]




[ν] 2 [)]

,



where δ(w) = 1 if w, δ(w) = 0 if w is finite, and ζ 1 is a constant vector
| ∞
with coordinates in K depending on (5.1) (as are also other ζ i later).

Thus it follows that (5.1) has a unique analytic solution f (z) with
components fi(z) converging in a neighbourhood of the origin in Kv. By
using (5.1) these can be continued and we have fi(z) Kv for all z K
∈ ∈
satisfying a(q [k] z) = 0, k = 0, 1, . . . . Furthermore, for all those z,



q [s][(][n] 2




[n] 2 [)]

z [sn]



f (z) = −



∞


n=0




n=0



(C [−][1] ) [n][+] ~~[1]~~ b(q [n] z).




[a(z)]n+1



We now construct Pad´e type approximations of the second kind for the
components of f (z). These are given in the following


Lemma 7.1. Suppose that 0 < δ < 1, and let n denote a positive integer.
There exist polynomials B(z) and Ai(z), i = 1, . . ., m, in K[z] of degree
mn, not all identically zero, such that the components Li(z) of
≤

L(z) = B(z)f (z) + A(z), A(z) = [t] (A1(z), . . ., Am(z)),



Lemma 7.1. Suppose that 0 < δ < 1, and let n denote a positive integer.
There exist polynomials B(z) and Ai(z), i = 1, . . ., m, in K[z] of degree
mn, not all identically zero, such that the components Li(z) of
≤



satisfy


(7.5) ord Li(z) σ := (m + 1)n [δn].
≥             
Furthermore, if η = ((m + 1 δ) [3] m [3] )/(6δ) and a place v0 is given, the
             -             following estimates are valid (in H(B) and B v we denote by B the vector
| |
having the coefficients of B(z) as components):

(7.6) H(B) 2 [O][(][n][)] H(q) [ηn][2], B w 1 for all w = v0,
≤ ∥ ∥ ≤

and



w 14

[∗] [≤] [c][δ][(][w][)][n]



(7.7) ∥A∥ [∗]




[δ] 14 [(][w][)][n] ζ 2 w

∥ ∥ [n]



w [∥][q][∥][∗] w

[n]



w



m [2] n [2] /2 ǫ(w)ηn [2]
H(q),



where ǫ(v0) = 1 and ǫ(w) = 0 if w = v0. If v = v0, then



(7.8) L(z) v 2 [δ][(][v][)][O][(][n][)] c [σ] 13 [+1]
∥ ∥ ≤




[σ] 13 [+1] v for all z v < 1/(2c13).

[∥][z][∥][σ] ∥ ∥



The constants in O(n) depend on the system (5.1).



Proof. Write B(z) = j=0

[�][mn]



j [mn] =0 [b][j][z][j] [with] [unknown] [coefficients] [b][j][.] [Then]



j=0

- [min(] - [ν,mn][)]



z [ν],




B(z)f (z) =



∞


ν=0




bjf ν−j


and


(7.9)



q-difference equations 325


mn

bjf ν−j = 0, mn + 1 ν σ 1,
≤ ≤           
j=0




is a set of m(n - [δn] - 1) linear homogeneous equations in mn +1 unknowns
bj. By (7.4),



w




max
0≤j≤mn [≤] w

[∥][f][ ν][−][j][∥][w]

   


w [∗] [(][ν] 2




[ν] 2 [)] 2 [)]

≤ 2 [O][(][n][)] H(q) [(][ν],



2 [δ][(][w][)][O][(][ν][)] ζ1 w q
∥ ∥ [ν][+1] ∥ ∥ [∗]



w



w



and therefore the use of Siegel’s lemma in the form given by [Bom] implies
the existence of a polynomial B(z) = 0 satisfying (7.9) and



H(B) 2 [O][(][n][)] H(q) [m][ �] ν [σ] = [−][1]
≤




[ν] 2 [)][/][(][mnδ][)] ≤ 2 [O][(][n][)] H(q) [ηn][2] .



ν [σ] = [−] mn [1] +1 [(][ν] 2



Furthermore, we may choose B(z) in such a way that B w 1 for all
∥ ∥ ≤
w = v0.



By defining



ν


j=0

- 


A(z) = −



mn


ν=0




bjf ν−j



z [ν],




we then obtain ord Li(z) σ for the components of
≥

L(z) = B(z)f (z) + A(z).


The bound for the components of A(z) follows from



ν


j=0

��� 


c [δ] 14 [(][w][)][n]
≤




[δ] 14 [(][w][)][n] ζ 2 w

∥ ∥ [n]



w



bjf ν−j




[max]
w 0≤j≤ν

[≤] [(][ν][ + 1)][δ][(][w][)][∥][B][∥][w]

m [2] n [2] /

��� c [δ][(][w][)][n] ζ [n] [q] [∗]




[max]

0≤j≤ν

[∥][f][ ν][−][j][∥][w]



w [∥][q][∥][∗] w

[n]



m [2] n [2] /2 ǫ(w)ηn [2]
H(q), 0 ≤ ν ≤ mn,



where we used (7.4) and (7.6). Finally, if v = v0 and z v < 1/(2c13), then
∥ ∥




[σ] 13 [+1] v

[∥][z][∥][σ]



(mn + 1) [δ][(][v][)] c [ν][+1]



L(z) v =
∥ ∥


≤



���



∞


ν=σ




ν=σ



∞


ν=σ




bjf ν−j



�z [ν][��]

  


v



ν=σ



j=0

- - [mn]



j=0




[ν] 13 [+1] v 13

[∥][z][∥][ν] [≤] [2][δ][(][v][)][O][(][n][)][c][σ][+1]



by (7.3). This proves Lemma 7.1.



8. Nonvanishing lemma. Set B0(z) = B(z), A0,i(z) = Ai(z) and
L0,i(z) = Li(z) with i = 1, . . ., m, where B(z), Ai(z) and Li(z) are given in
Lemma 7.1, and define

L0(z) := [t] (L0,0(z), . . ., L0,m(z)), A0(z) = [t] (A0,0(z), . . ., A0,m(z)),

  -  

326 M. Amou et al.



where A0,0(z) = B0(z) and L0,0(z) 0. We now construct inductively

     - ≡
Bk(z), Ak(z) and Lk(z) with k = 1, 2, . . . as in (2.6) but with a slight
modification. It follows from (5.1) that y = [t] (1, f1, . . ., fm) satisfies the
homogeneous q-difference equation

[�] [�]

t

�z [s] 0



.




z [s] t0
(8.1) z [s] J(y) = y, =
C C b(z) a(z)

            - C

Hence z [−][s] plays the role� of [�] - in �Theorem 2.2.



Hence z [−][s][ �] plays the role of in Theorem 2.2. Since the inverse of z [−][s][ �]
C P C
contains rational components with the denominator a(z), we define

[�] a(z) t0



a(z) t0
Q := a(z)z [s] C [−][1] = b(z) z [s]

      - −C [−][1] C [−][1]
�of the inverse� of z [−][s] . Therefore, L







and use it instead of the inverse of z [−][s][ �] . Therefore, Lk(z) here is defined
C
inductively by

(8.2) L := J(L ) = B y + A, k [�] Z [+],



(8.2) Lk := J(Lk−1) = Bky + Ak, k Z [+],
Q ∈

where

       -        -        -        -        


where



(8.3) Ak = J(Ak−1), Bk = a(z)J(Bk−1).
Q

By definition the first component of Ak is Bk and that of

        -        -        -        


By definition the first component of Ak is Bk and that of Lk is 0. We then
                 set

Bk(z) Bk+1(z) [�] . . . Bk+m(z) [�]



, k = 0, 1, . . .,


holds. Thus we

�������



∆k(z) =



�������



Bk(z) Bk+1(z) . . . Bk+m(z)

- - Ak,1(z) Ak+1,1(z) . . . Ak+m,1(z)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
Ak,m(z) Ak+1,m(z) . . . Ak+m,m(z)



for which the recursion ∆k(z) = (det (z))J∆k−1(z) holds. Thus we have
Q

(8.4) ∆k(z) = [det (z)]k∆0(q [k] z) = [z [s] a(z) ]k∆0(q [k] z).
Q C [−][1]

[�]



(8.4) ∆k(z) = [det (z)]k∆0(q [k] z) = [z [s] a(z) ]k∆0(q [k] z).
Q C [−][1]

By Corollary 2.2 and the construction of Lemma 7.1 it

[�]



By Corollary 2.2 and the construction of Lemma 7.1 it follows that



(8.5) ∆0(z) = 0



for all n c16, if the functions 1, f1(z), . . ., fm(z) are linearly independent
≥
over K(z).

To estimate deg ∆0(z) we note that using the recursions (8.3) we obtain
deg Bi(z) mn + it and deg Ai(z) mn + is. Therefore
≤ ≤

m + 1

deg ∆0(z) (m + 1)mn + s.
≤ [�] 2



deg ∆0(z) (m + 1)mn +
≤



m + 1
2




s.




Since ord Li(z) σ + is, ord ∆0(z) mσ +
≥ ≥

(8.6) deg ∆0(z) ord ∆0(z) δmn
          - ≤

[�]



m2 s. These estimates give

- c17� if n c16.



(8.6) deg ∆0(z) ord ∆0(z) δmn + c17 if n c16.
          - ≤ ≥



Thus, if α = 0 and k ≥ 0 is fixed,



(8.7) ∆0(q [k][+][l] α) = 0


q-difference equations 327


for some


(8.8) 0 l δmn + c17.
≤ ≤

Thus we obtain


Lemma 8.1. Let a(αq [k] ) = 0 for all k = 0, 1, . . ., and let the functions
1, f1(z), . . ., fm(z) be linearly independent over K(z). Then for any - 0
there exists an integer T satisfying


(8.9) n T ( + δm)n + c17,
≤ ≤
(8.10) ∆T (α) = 0,


if α = 0 and n c16.
≥

We shall also need the following consequence of the recurrences (8.3) and
Lemma 7.1.



Lemma 8.2. Let α ∈ K [∗] . For all w we have



kmn+tk [2] /2 ǫ(w)ηn [2]

(8.11) Bk(α) w 2 [δ][(][w][)][O][(][n][)] ζ 3 w q w H(q),
∥ ∥ ≤ ∥ ∥ [O][(][n][)] ∥ ∥ [∗]

(8.12) max( Aki(α) w)
∥ ∥

[2] [2] [2]



(8.11) Bk(α) w 2 [δ][(][w][)][O][(][n][)] ζ 3 w
∥ ∥ ≤ ∥ ∥ [O][(][n][)]



w q w

[O][(][n][)] ∥ ∥ [∗]



w



2 [δ][(][w][)][O][(][n][)] ζ 4 w
≤ ∥ ∥ [O][(][n][)]



kmn+m [2] n [2] /2+sk [2] /2 ǫ(w)ηn [2]
H(q) .



w q w

[O][(][n][)] ∥ ∥ [∗]



w



Further, if v = v0 and n c19, then
≥



(8.13) Lki(α) v 2 [O][(][n][)] q v
∥ ∥ ≤ ∥ ∥ [kσ][+][sk][2][/][2]



v .



The constants in O(n) here (and in the next section) depend only on the
system (5.1), α and .



9. Proof of Theorem 5.1. We shall use Theorem 6.1 and Lemmas
8.1 and 8.2 in our proof. From Lemmas 8.1 and 8.2 it follows that, for any
constant - 0, we may apply Theorem 6.1, where


(9.1) [ 1,̺ 2 [] = [] [,̺] + δm]



(taking n large enough, + δm + (c17 m)/n approaches + δm) and
                


Pw(T ) = 2 [δ][(][w][)][O][(][n][)] ζ 5 w
∥ ∥ [O][(][n][)]



w q w

[O][(][n][)] ∥ ∥ [∗]



v .



w



Tmn+sT [2] /2+m [2] n [2] /2+ǫ(w)ηn [2]
,



Rw(T ) = 2 [O][(][n][)] q v
∥ ∥ [Tσ][+][sT][ 2][/][2]



Therefore, by writing T = τn, we have

A(τ ) = sτ [2] /2 + mτ + K, K = m [2] /2 + ((m + 1 − δ) [3]  - m [3] )/(6δ),
B(τ ) = sτ [2] /2 + Lτ, L = m + 1 − δ.

The minimum value of A(τ )/B(τ ), τ - 0, is reached at τ0 satisfying

s
(9.2) 2 [(1][ −] [δ][)][τ] 0 [ 2] [−] [sKτ][0] [−] [KL][ = 0][.]


328 M. Amou et al.


Hence the optimal value of



µ = max
≤τ ≤( +δm)


will be attained when



B(τ )

[)][, µ][(] [+][ δm][)][}]
B(τ ) + λA(τ ) [= max][{][µ][(]



(9.3) A( 0)/B( 0) = A( 0 + δm)/B( 0 + δm),̺ 0 [≤] [τ] 0 [≤] 0 [+][ δm,]

where the unique positive solution of (9.3) satisfies the equation



s(1 δ) [2] 0
  


0 [+ (][s][(1][ −] [δ][)][δm][ −] [2][sK][)] [0] [−] [(][sδm][ + 2(][m][ + 1][ −] [δ][))][K] [= 0][.]



Here we note that, if 0 < B( 0)/A( 0) + λ, then 0 < B(τ )/A(τ ) + λ for all
τ ∈ [ 0,̺ 0 [+][ δm][].] [This] [completes] [the] [proof] [of] [Theorem] [5.1.]



Finally, we prove (5.6). Let δ = 1/2 and λ = −1. Then



τ0 0 ∗, m <̺ ∗/(4m).
≥ [≥] [4][K][ −] [m/][2 =:]



Because the function A(τ )/B(τ ) is decreasing on the interval (0, τ0) we get




[∗][2][ + (2][m][ + 1)] [∗][)]
µ = µ( 0) ≤ µ( [∗] ) = [2(][s] 2 [∗] 4K




[∗][2][ + (2][m][ + 1)] [∗][)]
= [2(][s]



2 [∗] - 4K



1 − 1/(8m)




[m][ + 1)] [∗][)] [∗] [+ 2][m][ + 1)]

∗ m/2 ≤ [2(][s] 1 1/(8m)

 - 


8m
=
8m 1 [(8][sm][2][ + (][s][ + 4)][m][ +][ s/][3 + 2)][.]
   


10. Proof of Corollary 5.1. We shall start from the q-functions



q [s][(][n][+1] 2 [)] z [sn]

[a(qz)]n



f (z) = f (z, α) =


satisfying the q-difference equation



∞


n=0




α [n]



(10.1) α(qz) [s] f (qz) = a(qz)f (z) − a(qz).



Further, set



fν(z, α) =



α [∂]

∂α




α [∂]

∂α




ν
f (z, α)




and



(10.2) fjµν(z) = fν(z, q [µ] αj) =



∞


n=0




n [ν] (q [µ] αj) [n],



n=0



q [s][(][n][+1] 2 [)] z [sn]

[a(qz)]n



where j = 1, . . ., m; µ = 0, 1, . . ., s − 1; ν = 0, 1, . . ., l − 1. We then have



Lemma 10.1. The functions (10.2) satisfy a system of q-difference equations



.




ν

- i=0

 


fjµi(z) + ( 1) [ν][+1]

    



(10.3) q [µ] αj(qz) [s] fjµν(qz) = a(qz)



(−1) [ν][−][i]



ν
i




i=0


q-difference equations 329


Proof. By writing fν(z) = fν(z, α) we have



∞


n=0




q [s][(][n][+1] 2



q [s][(][n][+2] 2




[+1]

2 [)] z [sn]




[+2]

2 [)] z [s][(][n][+1)]



α(qz) [s] fν(qz) = a(qz)


= a(qz)


= a(qz)


= a(qz)


= a(qz)


which implies (10.3).



n=0

∞


n=1




a(qz)a(q [2] z) a(q [n][+1] z) [n][ν][α][n][+1]
            - · ·




[i] ν

i




n=1

ν


i=0




a(qz) a(q [n] z) [(][n][ −] [1)][ν][α][n]
     - · ·



ν


i=1




∞

- n=1

 


(−1) [ν][−][i]



n=1



q [s][(][n][+1] 2




[+1]

2 [)] z [sn]



a(qz) a(q [n] z) [n][i][α][n]
     - · ·



i=0







fi(z)




( 1) [ν] (f0(z) 1) +

 - 



ν
i




(−1) [ν][−][i]



fi(z) + ( 1) [ν][+1] a(qz),

   



i=1



ν


i=0





[i] ν

i




(−1) [ν][−][i]



i=0



Lemma 10.1 tells us that f = [t] (f0(z), f1(z), . . ., fν(z)) satisfies

α(qz) [s] Jf = a(qz)Pf + a(qz)b

where P is a nonsingular constant matrix and b = [t] (−1, 1, −1, 1, . . ., (−1) [ν][+1] ).
Also, we note that the system (10.3) is of the type (5.1). Therefore Corollary 5.1 follows from Theorem 5.1 immediately, once we prove the following


Lemma 10.2. The msl + 1 functions


(10.4) 1, fjµν(z), j = 1, . . ., m; µ = 0, 1, . . ., s 1; ν = 0, 1, . . ., l 1,
                       -                       
are linearly independent over K(z).


Proof. Let us first show that the functions


(10.5) 1, fjµ(z) (j = 1, . . ., m; µ = 0, 1, . . ., s 1)
                         
are linearly independent over K(z), where fjµ(z) = fjµ0(z). Assume, on the
contrary, that these functions are linearly dependent over K(z). So suppose
we have a nontrivial relation



(10.6) F (z) = F0(z) +



m


j=1




Fj(z) = 0, Fj(z) =



s−1


µ=0




Fjµ(z)fjµ(z),



with F0, Fjµ K[z] such that
∈

N = # (j, µ) Fjµ = 0
{ | }


330 M. Amou et al.



is minimal. Further define Λj = µ Fjµ = 0 and Λ = j Λj = . Under
{ | } { | ∅}
these notations we can rewrite the above linear dependence relation as



(10.7) F (z) = F0(z) +



j∈Λ




Fj(z) = 0, Fj(z) =



µ∈Λj




Fjµ(z)fjµ(z).



j∈Λ



µ∈Λj



In what follows, for each j Λ, we denote by sj the maximal element of Λj.
∈

Claim 1. For each j Λ there exist dj0, . . ., djsj K with djsj = 1
∈ ∈
such that



(10.8) z [s][j] Fj(z) = Fjsj (z)



sj


µ=0




djµz [µ] fjµ(z).



µ=0



Proof of Claim 1. If sj = 0 or djµ = 0 for all µ < sj, then the claim
holds. Therefore, our task is to show that, for each nonnegative integer µ
with µ < sj and Fjµ = 0, there exists djµ K such that
∈



(10.9) z [s][j] Fjµ(z) = djµz [µ] Fjsj (z).



It follows from (10.3) that for each k ∈ Λ,



q [s][k] αk(qz) [s] Fk(qz) = a(qz)


≡ a(qz)



sk


µ=0




µ=0

sk


µ=0




µ=0



q [s][k][−][µ] Fkµ(qz)(fkµ(z) 1)
         

q [s][k][−][µ] Fkµ(qz)fkµ(z) (mod K[z]).



Hence, by setting Sj = S sj with the maximum S of sj’s and βj =

        (α1 αm)/αj, the identity
   - · ·



q [S][j] βja(qz)Fjsj (qz) F (z) Fjsj (z) q [S] α1 αm(qz) [s] F (qz) = 0
                 -                 -                 -                 - · ·



(following from (10.7)) can be expressed as



G0(z) +



k∈Λ




Gk(z) = 0, Gk(z) =



µ∈Λk




Gkµ(z)fkµ(z),



k∈Λ



where G0, Gkµ K[z] with
∈



Gjµ(z) = q [S][j] βja(qz) Fjsj (qz)Fjµ(z) q [s][j] [−][µ] Fjµ(qz)Fjsj (z) .
{          - }



Since Gjsj = 0, by the minimality of N, all the Gkµ’s are 0. In particular,



Fjsj (qz)Fjµ(z) q [s][j] [−][µ] Fjµ(qz)Fjsj (z) = 0 (µ Λj, µ = sj),
          - ∈

or equivalently



Fjµ(z)

(µ Λj, µ = sj).

Fjsj (z) [=][ q][s][j] [−][µ][ F] Fjs [jµ] j [(] ( [qz] qz [)] ) ∈



Since Fjµ(z)/Fjsj (z) has an isolated singularity at z = 0, its Laurent series
expansion about this point implies that Fjµ(z)/Fjsj (z) = djµz [µ][−][s][j] with
some djµ K, as desired. Hence Claim 1 is proved.
∈


q-difference equations 331



Set



gj(z) =



sj


µ=0




µ=0



djµz [µ] fjµ(z) (j Λ).
∈



Then, by (10.3), we have the following q-difference equation for gj(z):



(10.10) αj(qz) [s] gj(qz) = a(qz)(gj(z) Qj(z)), Qj(z) =
                 

Claim 2. None of the functions gj(z) is a polynomial.



sj


µ=0




djµz [µ] .



Proof of Claim 2. Assume, on the contrary, that gj(z) is a polynomial
of degree n. Since a(0) = 0, gj(z) Qj(z) is divisible by z [s] in K[z]. By
               comparing both sides of (10.10) this implies that either gj(z) = Qj(z) or
n s. The former gives gj(qz) = 0 by (10.10), which is inconsistent with
≥
gj(z) = Qj(z) = 0. The latter gives, by comparing the degrees of both sides
of (10.10), deg a = s and αjq [n] = as, which contradicts (5.8). This proves
Claim 2.


We can now conclude the proof that the functions (10.5) are linearly
independent over K(z). In fact, by Claim 1, we have



z [S] F (z) = z [S] F0(z) +



j∈Λ




z [S][j] Fjsj (z)gj(z) = 0.



j∈Λ



However, by Claim 2, it follows completely analogously to the proof of
Lemma 1 of [AV1] that this is not the case.

We next show our lemma in full generality. Assume, on the contrary,
that the functions (10.4) are linearly dependent over K(z). Take a nontrivial
linear dependence relation



(10.11) G(z) = F0(z) +



m


j=1




Fjµν(z)fjµν(z) = 0



j=1



s−1


µ=0




s−1


µ=0




l−1


ν=0




so that the number L defined by



L =



m


j=1




s−1


µ=0




ljµ



µ=0



j=1



is minimum, where ljµ for each (j, µ) is defined to be the maximal element
of the set ν Fjµν = 0, or zero if this set is empty. Since L 1, we can
{ | } ≥
take j, sj and lj with 1 j m, 0 sj s 1 and 1 lj l 1 such that
≤ ≤ ≤ ≤          - ≤ ≤          


Fjsj lj = 0, Fjsj ν = 0 (ν = lj + 1, . . ., l 1).
                   


For simplicity, we write fjsj ν = fν and Fjsj ν = Fν for 0 ν lj. Then, by
≤ ≤
(10.3) and (10.11),



a(qz)Flj (qz) G(z) Flj (z) q [s][j] αj(qz) [s] G(qz) = 0
           -            -            

332 M. Amou et al.


can be expressed in the form similar to (10.11), with a nonnegative integer
L [′] corresponding to L in this expression. Since the coefficient of flj (z) in
this expression is zero, L [′] is smaller than L. Let us show that the coefficient
of flj −1(z), say c(z), is not zero. This will contradict the minimality of L
and prove Lemma 10.2. In fact, by setting h(z) = Flj −1(z)/Flj (z), we have



c(z) = a(qz)(Flj (qz)Flj−1(z) + ljFlj (qz)Flj (z) Flj −1(qz)Flj (z))
                    


= a(qz)Flj (z)Flj (qz)(h(z) + lj h(qz)),

         


where h(z) + lj h(qz) = 0 since lj = 0. This completes the proof of

     Lemma 10.2.



Remark 10.1. Let A(x) and B(x) be any polynomials. Then the q-series



n−1


k=0




B(q [k] )
A(q [k] )



G(y) =


satisfies the q-difference equation



∞


n=0




y [n]



(10.12) {A(J/q) − yB(J)}G(y) = A(1/q),

where J = Jy. Put now



B(x) = (qzx) [s], A(x) = a0 + a1(qzx) + · · · + at(qzx) [t],



where s Z [+], t s, and a0at = 0. Then
∈ ≤



n−1


k=0




G(y) =



y [n]



n=0



k=0



(zq [k][+1] ) [s]

a(zq [k][+1] )



satisfies, by (10.12),



∞


n=0




(10.13) a0G(y) + a1zG(qy) + + atz [t] G(q [t] y) y(qz) [s] G(q [s] y) = a(z),
                              - · ·                               


where a(z) = a0 + a1z + · · · + atz [t] . If for any α ∈ K [∗] we define



q [s][(][n][+1] 2




[+1]

2 [)] z [sn]



(10.14) gi(z) = G(q [i] α) =


then (10.13) implies



∞


n=0




n=0



i = 0, 1, . . ., s,
a(qz) a(q [n] z) [(][q][i][α][)][n][,]
     - · ·



t


i=0




i=0



aiz [i] gi(z) α(qz) [s] gs(z) = a(z).
    


Hence the functions 1 and (10.14) are linearly dependent over K(z). In particular, if t = s and αq [s] = as, then 1, g0, g1, . . ., gs−1 are linearly dependent
over K(z) and satisfy



s−1

aiz [i] gi(z) = a(z).

i=0



q-difference equations 333


11. Appendix. In this appendix, for the convenience of the readers, we
supply the proof of the following fundamental Lemma 11.1 on a linear homogeneous difference system and its Corollary 11.1 for a linear homogeneous
difference equation; the latter has been used in the proof of Lemma 4.1.


Lemma 11.1. Let (F, φ) be a difference field whose constant field is C,
and let φ ~~(y)~~ = P ~~y~~ be a linear homogeneous difference system, where P ∈
GL(m, F ). Then a set ~~y~~ 1, . . ., ~~y~~ r F [m] of solutions of the system is linearly
∈
dependent over F if and only if it is linearly dependent over C.

Proof. Assume that the solutions ~~y~~ 1, . . ., ~~y~~ r F [m] of the system are lin∈
early dependent over F . We shall show that they are linearly dependent
over C. We may assume that any r 1 vectors among ~~y~~ i’s are linearly in               dependent over F . Let di ~~y~~ i = 0 be a linear dependence relation over F,
where we may assume that d1 = 1. Making φ act on both sides of this
relation, we have by the [�] difference system P φ(di ~~)y~~ i = 0. Since P is nonsingular, we obtain φ(di ~~)y~~ i = 0. We then subtract the resulting relation
from the original one to get i=2 [(][d][i][ −] [φ][(][d][i][)] ~~[)][y]~~ [�] i [= 0, which means][ φ][(][d][i][) =][ d][i]

by the assumption on [�] ~~y~~ i’s. This shows our desired assertion. Thus the lemma
is proved.

[�][r]

The following corollary to Lemma 11.1 on a linear homogeneous difference equation is an analogue of Lemma 1.2 in Chapter III, §1 of [DGS] on
a linear homogeneous differential equation.


Corollary 11.1. Let (F, φ) and C be as in Lemma 11.1, and let L =
r
k=0 [d][k][φ][k] [be a linear homogeneous difference operator over][ F] [,][ where][ d][i] [∈] [F]
with dr = 0. Then the dimension of the set of solutions y F of Ly = 0 as

- ∈
a C-vector space is at most r.


Proof. Take the maximum integer s for which dr−s = 0, and define a
linear homogeneous difference operator L over F by

s

L = dr− [�] kφ [s][−][k] .



L� =



s


k=0




dr−kφ [s][−][k] .



k=0



Then the set of solutions of Ly = 0 is exactly that of Ly = 0. We may
assume dr = 1; then for any solution y F of Ly = 0, the vector ~~y~~ defined
∈
by ~~y~~ = [t] (y, φ(y), . . ., φ [s][−][1] (y)) satisfies φ ~~(y~~ ) = P ~~y,~~ where [�]

0 1 [�] 0









 [.]



0 1  - · · 0
... ... ... ...
0 0  - · · 1
dr−s dr−s+1 dr−1

- - - · · 


P =













Since P ∈ GL(s, F ), and since y is the first component of ~~y~~, the assertion of
the corollary follows directly from Lemma 11.1.


334 M. Amou et al.


Remark 11.1. Both Lemma 11.1 and its corollary remain valid for a
pair (F, φ) with F a field and φ an endomorphism of F, under the notations
used in difference fields. Though there is no change in the proofs, we note
a point in the proof of Corollary 11.1. Namely, to ensure that the set of
solutions of Ly = 0 is exactly that of Ly = 0, we use the inverse of the
isomorphism φ [r][−][s] from F to φ [r][−][s] (F ).

[�]

Note added in proof. Daniel Bertrand has informed us about his
recent work [Be], where he obtains independently a result (Corollary of
Theorem 1) analogous to our Theorem 2.1.


Acknowledgments. The authors are indebted to the anonymous referee for the careful reading of the manuscript.


References


[AM] M. Amou and T. Matala-aho, On Diophantine approximations of the solutions of
q-functional equations II, submitted.

[AV1] M. Amou and K. V¨a¨an¨anen, An analogue of Shidlovskii’s lemma for certain qdifference equations, Aequationes Math. 65 (2003), 93–101.

[AV2] —, —, On linear independence of theta values, Monatsh. Math. 144 (2005), 1–11.

[AV3] —, —, Linear independence of the values of q-hypergeometric series and related
functions, Ramanujan J. 9 (2005), 317–339.

[Be] D. Bertrand, Multiplicity estimates for q-difference operators, in: Diophantine
Geometry, Scuola Norm. Sup. Pisa, to appear.

[Bom] E. Bombieri, On G-functions, in: Recent Progress in Analytic Number Theory,
Vol. 2 (Durham, 1979), Academic Press, London, 1981, 1–67.

[CC] D. V. Chudnovsky and G. V. Chudnovsky, Applications of Pad´e approximations
to diophantine inequalities in values of G-functions, in: Lecture Notes in Math.
1135, Springer, 1985, 9–51.

[DGS] B. Dwork, G. Gerotto, and F. J. Sullivan, An Introduction to G-Functions, Ann.
of Math. Stud. 133, Princeton Univ. Press, 1994.

[Kat] M. Katsurada, Linear independence measures for values of Heine series, Math.
Ann. 284 (1989), 449–460.

[Lan] S. Lang, Introduction to Transcendental Numbers, Addison-Wesley, 1966.

[Mat] T. Matala-aho, On Diophantine approximations of the solutions of q-functional
equations, Proc. Roy. Soc. Edinburgh Sect. A 132 (2002), 639–659.

[Nis] K. Nishioka, Mahler Functions and Transcendence, Lecture Notes in Math. 1631,
Springer, 1996.

[PS] M. van der Put and M. F. Singer, Galois Theory of Difference Equations, Lecture
Notes in Math. 1666, Springer, 1997.

[SV] O. Sankilampi and K. V¨a¨an¨anen, On the values of Heine series at algebraic points,
Results Math., to appear.

[Shi] A. B. Shidlovskii, Transcendental Numbers, de Gruyter Stud. Math. 12, de Gruyter, Berlin, New York, 1989.

[Sti] Th. Stihl, Arithmetische Eigenschaften spezieller Heinescher Reihen, Math. Ann.
268 (1984), 21–41.


q-difference equations 335


[V¨a¨a] K. V¨a¨an¨anen, On linear independence of the values of generalized Heine series,
ibid. 325 (2003), 123–136.



Department of Mathematics
Gunma University
Tenjin-cho 1-5-1, Kiryu 376-8515, Japan
E-mail: amou@math.sci.gunma-u.ac.jp



Department of Mathematics

University of Oulu

P.O. Box 3000
90014 Oulu, Finland
E-mail: tma@sun3.oulu.fi

kvaanane@sun3.oulu.fi



Received on 8.6.2006
and in revised form on 25.11.2006 (5217)


