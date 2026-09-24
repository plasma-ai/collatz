ACTA ARITHMETICA
127.4 (2007)

On Siegel–Shidlovskii’s theory for q-diﬀerence equations

by

Masaaki Amou (Kiryu), Tapani Matala-aho (Oulu)
and Keijo V¨a¨an¨anen (Oulu)

Dedicated to Professor Yasuo Morita for his 60th birthday

1. Introduction. In the theory of E-functions Shidlovskii [Shi] proved
an important auxiliary result, known as Shidlovskii’s lemma. The lemma, in
the abstract setting, concerns a solution y = t(f1, . . . , fm)
K[[z]]m for the
system of linear homogeneous diﬀerential equations

∈

dy
dz

=

y,

P

P

P

is an m-dimensional
where K is an arbitrary ﬁeld of characteristic zero,
square matrix with entries from K(z), and f1, . . . , fm are linearly indepen-
dent over K(z). Then, starting from a linear form L1 =
K[z],
A1jfj, A1j ∈
we construct linear forms Li+1 =
K(z), by taking the
Ai+1,jfj, Ai+1,j ∈
P
ith derivative of L1, where we use the diﬀerential system above. For this
construction (or its slightly modiﬁed version taking the denominator of Aij
away) Shidlovskii’s lemma asserts the nonvanishing of the m-dimensional de-
terminant det (Aij) whenever the order of the zero of L1 at z = 0 is greater
1) max deg A1j + c0, where c0 is a positive constant depending
than (m
only on the diﬀerential system. The nonvanishing of this determinant is cru-
cial in proving algebraic independence of the values of E-functions. On the
other hand, the Chudnovsky brothers [CC] proved a result in some sense
dual to Shidlovskii’s by replacing a single linear form L1 by simultaneous
linear forms L1j = A10fj + A1j (1
m). The result plays an essential
j
role in the theory of G-functions.

≤

≤

−

The purpose of the present paper is ﬁrstly to prove analogues of both
Shidlovskii’s and Chudnovskys’ results in the context of q-diﬀerence equa-

2000 Mathematics Subject Classiﬁcation: Primary 11J72; Secondary 39A13.
Research of M. Amou supported in part by Grant-in-Aid for Scientiﬁc Research (No.
15540006), the Ministry of Education, Culture, Sports, Science and Technology of Japan.

[309]

c(cid:13) Instytut Matematyczny PAN, 2007

310

M. Amou et al.

tions, and secondly, to apply these to obtain a linear independence measure
for the values of a fairly wide class of q-series.

For the ﬁrst aim we take (and ﬁx) a nonzero element q of K which is not
a root of unity, and denote by J the q-diﬀerence operator on the rational
function ﬁeld K(z), or more generally on the Laurent series ﬁeld K((z)), that
is, J(a) := a(qz), a
K((z)). Then we replace the diﬀerentiation operator
above by the q-diﬀerence operator. It is worth noting that we may take
a ﬁeld K with positive characteristic provided that it contains a nonzero
element q diﬀerent from a root of unity, and that for the result analogous
to Chudnovskys’ we may add an inhomogeneous term to our q-diﬀerence
system.

∈

The ﬁrst part, Sections 1–4, of the paper is organized as follows. First
we state the main results of this part, Theorems 2.1 and 2.2. Since our proof
formally follows the proof for the diﬀerential case, it is reasonable to isolate
some arguments which are independent of such diﬀerential or diﬀerence
system. That is done in Section 3. Then we give the crucial Lemma 4.1 by
introducing an abstract diﬀerence system (F, φ), extending the diﬀerence
ﬁeld (K(z), J), and deduce our main results from it together with the results
formulated in the third section. The use of the abstract diﬀerence system
(F, φ) is necessary because we have no a priori knowledge of the solution
space, in contrast to the classical diﬀerential case. Also, in the proof of
Lemma 4.1 we use a simple fact from the fundamentals of algebraic theory
of linear diﬀerence equations, proved in the appendix. Further, we note that
our considerations work also in the Mahler function case (see Remark 4.2).
In the second part, Sections 5–10, we give an application of the ﬁrst part
by exhibiting a linear independence measure for the values of the solutions,
analytic at z = 0, of the q-diﬀerence equation

zsy(qz) = a(z)

y(z) + b(z),

C

Z+,

∈

GL(m, K), and a(z) and the components of b(z) belong
where s
to K[z]. This result generalizes and improves the main result of [V¨a¨a] and
implies a general quantitative linear independence result e.g. for the values
of the q-series

C ∈

ϕµν(z) =

∞

qs(n+1

2 )nν

a(q)

a(qn)

(qµz)n,

−

n=0
X

1; ν = 0, 1, . . . , l

· · ·
Z+. For detailed references on results
µ = 0, 1, . . . , s
∈
concerning arithmetic properties of the values of q-series we refer to [AV3].
We begin the second part by introducing the notations and main results:
Theorem 5.1, Corollaries 5.1 and 5.2. Then we prove Theorem 6.2 of general
nature, which together with some Pad´e type approximation constructions
implies the truth of our main results. In Section 9 we ﬁnally prove linear

1; l

−

q-diﬀerence equations

311

independence of the functions under consideration, which is needed in our
results.

2. q-analogues of Shidlovskii’s and Chudnovskys’ lemmas. In
Sections 2–4 we denote by K a ﬁeld of arbitrary characteristic which has
elements diﬀerent from roots of unity, and ﬁx such an element q. As in
the introduction we denote by J the q-diﬀerence operator on the rational
function ﬁeld K(z), or more generally on the Laurent series ﬁeld K((z)),
that is,

J(a) := a(qz),

a

K((z)).

∈

Note that J is an automorphism of K(z) ﬁxing an element a
only if a
follows, for f =

K(z) if and
K, and the same holds with K(z) replaced by K((z)). In what

= 0, we deﬁne ord f to be M .
K((z)), aM 6
We ﬁrst consider a formal power series solution y = t(f1, . . . , fm)

∞
µ=M aµzµ

∈

∈

∈

K[[z]]m of a linear homogeneous q-diﬀerence equation

P

∈

(2.1)

where
form

P ∈

GL(m, K(z)). For A = t(A1, . . . , Am)

J(y) =

y,

P

K(z)m we deﬁne a linear

∈

L =

A, y
h

i

:=

Ajfj.

m

Xj=1

Note that

J(L) =

t

y

=

J(A),
i
K(z)m, we deﬁne

P

P

h

J(A), y

.

i

J(A), J(y)

=

h
A1, y

i
h
with A1 ∈
K(z)m,
∈

∈

(2.2)

Ai+1, y
h

h
i
J(Ai)

Starting from L1 =
Ai+1 := t
Li+1 := J(Li) =
P
Z+. The following result, which generalizes particular
inductively for any i
cases obtained in [AV1], is an analogue of Lemma 8 in Chapter III of [Shi].
Theorem 2.1. Suppose that (2.1) has a solution y = t(f1, . . . , fm)
∈
K[[z]]m such that f1, . . . , fm are linearly independent over K(z). Let L1 =
, where A1 = t(A11, . . . , A1m)
n for
A1, y
h
∈
Z+ be deﬁned in-
some positive integer n, and let Ai+1 ∈
Z+) has
ductively by (2.2). If the K(z)-vector space generated by Ai (i
dimension r, then

with deg A1j ≤
∈

K[z]m
\ {
K(z)m for i

∈

0

}

i

i

(2.3)

ord L1 ≤

rn + O(1),

where the constant implied in the O-symbol depends on the system (2.1), but
not on n.

Corollary 2.1. Let the notations be as in Theorem 2.1. If (2.3) does

not hold for any r < m, then det (Aij)1≤i,j≤m does not vanish.

312

M. Amou et al.

Remark 2.1. As is shown in Theorem 3 of [AM], for certain cases
of (2.1), the determinant det (Aij)1≤i,j≤m does not vanish without any ad-
ditional assumption except the necessary condition A1 6

We next consider a formal power series solution y = t(f1, . . . , fm)
K[[z]]m of a linear inhomogeneous q-diﬀerence equation

= 0.

∈
(2.4)

J(y) =

y + b,

P

GL(m, K(z)) and b

K(z)m. In order to consider y we shall
P ∈
y = t(1, f1, . . . , fm), which is a solution of the linear homogeneous

∈

where
utilize
q-diﬀerence equation

e

J(

y) =

y,

P

=

P

1
b

(cid:18)

t0

.

P (cid:19)

For B

deﬁne

K(z) and

A
e

∈

∈

K(z)m+1 having the ﬁrst component

e

e

e

B, we

−

e

L = B

y +

A.

∈

P

e

Note that

J(

L) = J(B)J(

e
y) + J(

e

e

Then, multiplying by the inverse matrix
P
e
L) = J(B)
y +
P
e
A1 with A1,0 ∈
e
e
e
K(z),

P
L1 = A1,0
e
K(z)m+1, we deﬁne

∈
e
Ai+1,0 := J(Ai,0)

Starting from
. . . , A1,m)

−1J(

(2.5)

y +

e

e

Ai+1 :=

e
e
A) = J(B)
−1 of

y + J(

A).

P

, we have
P
e
e
e
−1J(
A).
e
K(z) and
e

and

(2.6)

Li+1 :=

−1J(

e
Li) = Ai+1,0

e
y +

e
Ai+1

A1 = t(

A1,0, A1,1,

−

−1J(

e
Ai)

P

∈

K(z)m+1,

inductively for any i
e
∈
Li is 0.
and that of

Z+. By deﬁnition the ﬁrst component of

e

e

e

Ai is

Ai,0

−

The following result, which generalizes particular cases obtained in [V¨a¨a]

e

and [AV2], is an analogue of Theorem 3.1 of [CC].

e

A1 with

Theorem 2.2. Suppose that (2.4) has a solution y = t(f1, . . . , fm)
∈
K[[z]]m such that 1 and f1, . . . , fm are linearly independent over K(z). Let
and
L1 = A1,0
A1 = t(
n
∈
e
e
K(z)m+1
with a positive integer n, and let
Z+ be deﬁned inductively by (2.5). If the K(z)-vector space generated
e
for i
by

y +
A1,0, A1,1, . . . , A1,m)
e

K[z]
satisfy max deg A1,j ≤

y = t(1, f1, . . . , fm), where A1,0 ∈

\ {
Ai,0, Ai,1, . . . , Ai,m)
−

K[z]m+1
Ai := t(

Z+) has dimension r

\ {

∈
Ai (i

−

∈

e

0

0

}

}

∈

(2.7)
e

e
m, then
≤
ord L1,j ≤

min
j

n + O(1),

q-diﬀerence equations

313

where L1,j = A1,0fj + A1,j ∈
j
≤
depends on the system (2.4), but not on n.

K[[z]] (1

≤

m) and the implied constant

Corollary 2.2. Let the notations be as in Theorem 2.2. If (2.7) does

not hold , then det (Aij)1≤i≤m+1, 0≤j≤m does not vanish.

Remark 2.2. The assertion of Theorem 2.2 also holds for certain Mahler

functions (see Remark 4.2 at the end of Section 4).

3. General formalism. In this section we formalize certain arguments
used in the proof of Shidlovskii’s and Chudnovskys’ results, which are inde-
pendent of any diﬀerential system. More precisely, we state and prove three
lemmas among which Lemmas 3.1 and 3.3 are essentially contained in the
proof of Lemma 8 in Chapter III,
3 of [Lan]),
and Lemma 3.2 in the proof of Theorem 3.1 of [CC]. To this end we ﬁrst
give a fundamental notation.

5 of [Shi] (see Chapter VII,

§

§

Let K be a ﬁeld of arbitrary characteristic. Let d and r be positive
K(z)r

integers with r
having rank r we deﬁne δ(A) by δ(A) := 0 if r = d, and

d matrix A = (α1, . . . , αd) with αi ∈

d. For any r

×

≤

δ(A) := max

I

max
(i,j)∈I×I

deg dij

αj =

dijαi, dij ∈

K(z)

n
with
if r < d, where I in the ﬁrst maximum runs over all subsets of
I) are linearly independent over K(z), and I is
r elements for which αi (i
the complement of I in
. Here by the degree of a rational function
we mean the maximum of the degrees of its numerator and denominator,
which are assumed to be relatively prime.

o
1, . . . , d

1, . . . , d

∈

{

}

{

}

(cid:12)
(cid:12)
(cid:12)

Xi∈I

Lemma 3.1 (Shidlovskii). Let m and r be positive integers with r

m,
A = (aij) be an r
K[z] having rank r, and f1, . . . , fm
be elements of K[[z]] which are linearly independent over K(z). Then, for
li =

m
j=1 aijfj (1

≤

×

m matrix with aij ∈
r), we have
i
ord li ≤

≤
min
i

r max
i,j

≤

deg aij + c1,

(3.1)

P

where c1 is a positive constant depending only on f1, . . . , fm and δ(A).

Proof. Renumbering the fi if necessary, we may assume that the ﬁrst r
columns of A are linearly independent over K(z). Then we have a decom-
position A = (B, BB′) = B(Er, B′), where B is an element of GL(r, K[z]),
B′ = (bij) is an r
r) matrix with entries from K(z), and Er is the
r-dimensional unit matrix. Then, for f = t(f1, . . . , fm) and L = t(l1, . . . , lr),
we have L = Af = B(Er, B′)f . Hence, multiplying by (∆ij), where B−1 =
∆−1(∆ij) with ∆ = det B, we get (∆ij)L = ∆(Er, B′)f . Equating the ﬁrst

(m

×

−

314

M. Amou et al.

components on both sides, we have

(3.2)

∆1jlj = ∆g,

g = f1 +

b1jfr+j.

r

m−r

Xj=1

Xj=1

Let D

∈

K[z] be a common denominator of b1j’s with max(deg(Db1j), deg D)
δ(A)m. Since f1, . . . , fm are linearly independent over K(z), by Lem-
3 of [Lan], we have a bound for ord(Dg) yielding

c1. Hence the assertion of Lemma 3.1 follows directly from (3.2).

≤
ma 2.1 in Chapter VII,
ord g

§

≤

×

K[z] (1

Lemma 3.2 (Chudnovskys). Let m and r be positive integers with r
j

m,
(m + 1) matrix with aij ∈
A = (aij) be an r
m)
having rank r, and f1, . . . , fm be elements of K[[z]] which together with 1
are linearly independent over K(z). Then, for lij = ai0fj + aij (1
r,
= t0 we have
1
ord lij ≤

Xi
where c2 is a positive constant depending only on f1, . . . , fm and δ(A). In
particular ,

m), (a10, . . . , ar0)

deg aij + c2,

≤
(3.3)

max
j

min
j

≤
≤

Xi

r, 0

≤

≤

≤

≤

≤

≤

j

i

i

min
i,j

ord lij ≤

max
i,j

deg aij + c3

(c3 = r−1c2).

Proof. As in the proof of Lemma 3.1 we obtain a decomposition A =
(B, BB′) = B(Er, B′), where B is an element of GL(r, K[z]) and B′ = (bij)
is an r
r
matrix G by

r) matrix with entries from K(z). Deﬁne an (m + 1)

(m + 1

−

×

×

f1
...
fr

1 0
...
0 0

0
...
1

0
...
0

· · ·
. . .

· · ·

· · ·

· · ·
· · ·

tG =





0

0
0



= (tGI , tGII ),



where GI and GII are an r-dimensional square matrix and an (m +1
r
×
matrix, respectively. Then we have AG = (ai0fj + aij). Hence, multiplying
by (∆ij), where B−1 = ∆−1(∆ij) with ∆ = det B, we get (∆ij)(ai0fj +aij) =
∆(GI + B′GII ). Taking the determinants of both sides, we have

r)

−

r−1

Xj=1

bj+1,1fj

.

(cid:17)

(3.4)

∆r−1 det (ai0fj + aij) = (

1)r+1∆r

−

(cid:16)

(b11 + fr)

−

As in the ﬁnal part of the proof of Lemma 3.1, the assertion of the lemma
follows directly from (3.4).

The above lemmas show the importance of estimating δ(A) in the case
r < d. To state the next lemma we use the following notations. Let d and
d. Let C be a ﬁeld extension of K
r be again positive integers with r
F . For any
C(z)
and F be a ﬁeld extension of K(z) satisfying K(z)

≤

⊂

⊂

6
q-diﬀerence equations

315

∈

U
GL(d, F ) we denote by
vectors of U . Then, for any r
×
denote by
UC(A) the subspace of
orthogonal to all row vectors of A.

UC the C-vector space generated by the column
d matrix A with entries from K(z), we
UC consisting of the elements which are

Lemma 3.3 (Shidlovskii). Let F, C(z), U , and

UC be as above, and let
(d)
C be the C-vector space generated by all monomials of the entries of U
U
d matrix A with entries from K(z)
with degrees at most d. Then, for any r
×
r, δ(A) is uniformly bounded from
having rank r such that dimC UC(A)
d
−
above by a positive constant depending only on

≥

(d)
C .

U

∈

(d

GL(d, F ), the rank of U ′ is d

Proof. We may assume r < d. Let U ′ be a d

r) matrix whose
×
UC(A) and are linearly independent over C. Since
column vectors belong to
U
UC(A) we have
AU ′ = O. Let us rearrange the column vectors of A and the row vectors
of U ′ so that the resulting matrices A′ and U ′′ also satisfy A′U ′′ = O, and
A′ decomposes as (B, BB′), where B is a nonsingular r
r matrix and
B′ = (bij) is an r
r) matrix with max deg bij = δ(A). Then, denoting
by UI and UII the matrices consisting of the ﬁrst r and the last d
r rows
of U ′′, we have

r. By the deﬁnition of

(d

−

−

×

×

−

−

(cid:18)

A′U ′′ = (B, BB′)

= B(UI + B′UII ) = O.

UI
UII (cid:19)
Since B is nonsingular, we obtain UI + B′UII = O. This means that the
rank of UII is at least the rank of U ′′, thus, UII is nonsingular. Hence we
have B′ =
II , which implies that each bij can be expressed as a
−
(d)
C . We can now conclude the proof by applying
quotient of elements from
Lemma 2.2 in Chapter VIII of Dwork et al. [DGS] (which is essentially due
to Shidlovskii).

UI U −1

U

4. Proof of the main results. In general, for a ﬁeld F and an auto-
morphism φ on F we call a pair (F, φ) a diﬀerence ﬁeld. It is easily seen that
a subset C of F consisting of the elements a
F with φ(a) = a is a ﬁeld,
which is called the constant ﬁeld of (F, φ). In this section we introduce a dif-
ference ﬁeld (K(z), φ) with constant ﬁeld K including φ = J as a particular
case, and prove the crucial Lemma 4.1 with the aid of Lemma 3.3. Then
we deduce Theorems 2.1 and 2.2 from Lemma 4.1 together with Lemma 3.1
and Lemma 3.2, respectively.

∈

Lemma 4.1. Let (K(z), φ) be a diﬀerence ﬁeld with constant ﬁeld K.
= j, where φi is the
GL(d, K(z)) with a positive integer d, and let
Z+

Assume that φi(z)
ith iteration of φ. Let P
A1 be a nonzero vector in K(z)d. Starting from A1 we deﬁne for i

= φj(z) for any i, j

Z+ with i

∈

∈

∈

6
6
316

inductively

(4.1)

M. Amou et al.

Ai+1 := tP φ(Ai)

K(z)d,

∈

∈

and denote by r the dimension of the K(z)-vector space generated by Ai
Z+). Then the ﬁrst r vectors A1, . . . , Ar are linearly independent, and
(i
for the r
d matrix A having the transpose of Ai in the ith row , δ(A) is
bounded from above by a positive constant which depends on the linear ho-
mogeneous diﬀerence system

×

(4.2)

φ(y) = P y,

y = t(y1, . . . , yd),

but not on the choice of any particular initial vector A1.

Proof. Let k be the positive integer such that the ﬁrst k vectors of Ai are
linearly independent, but the ﬁrst k +1 vectors are not. Using the expression

(4.3)

we have

k

Ak+1 =

giAi,

Xi=1

k

K(z),

gi ∈

k

Ak+2 = tP φ(Ak+1) =

φ(gi) tP φ(Ai) =

φ(gi)Ai+1.

Xi=1

Xi=1

This implies that k = r, which proves the ﬁrst assertion of the lemma.

To estimate δ(A) we construct a diﬀerence ﬁeld extending (K(z), φ) as
d) be indeterminates which are algebraically
follows. Let uij (1
independent over K(z), and denote by F the rational function ﬁeld K(z, uij).
Then we extend φ to an automorphism of F , also called φ, by

i, j

≤

≤

(4.4)

φ(U ) = P U,

U = (uij)

GL(d, F ),

∈
which is well deﬁned by our assumption P
GL(d, K(z)). Let C be the con-
stant ﬁeld of (F, φ). We note an important fact that z is still transcendental
over C. To show this assume that

∈

(4.5)

k

Cjzj = 0,

Cj ∈

C.

Xj=0

Cjφi(z)j
Making φ act repeatedly on equality (4.5), we get the equalities
k). Since det (φi(z)j)0≤i,j≤k is a Vandermonde determinant, it
= 0 (0
does not vanish because of our assumption on φ. This implies that Cj = 0
for all j, as desired.

P

≤

≤

i

To estimate δ(A) we introduce

W
∈ UC. Note that the map σ from

previous section. Let
for u
the kernel of σ is
To see the opposite inclusion, setting Pi = φi(P )φi−1(P )

UC to
UC(A). In fact, the inclusion

UC(A) for U, C, and A as in the
A1, u
i
h
is C-linear. We show that
Ker σ holds trivially.
P , we note that

W
UC(A)

be the C-vector space consisting of σ(u) :=

UC and

⊆

· · ·

q-diﬀerence equations

317

∈ UC. It follows that, for u = σ(u)

Ai+1 = tPiφi(A1) and φi(u) = Piu for u
with u

(4.6)

∈ UC and for i
φi(u) =
h

Z+,
∈
φi(A1), Piu
i
A1, u
i
h

=

tPiφi(A1), u
i

Ai+1, u
i
h
), u = 0 implies that φi(u) =

=

h

.

Hence, for u = σ(u) (=
= 0,
which shows the inclusion Ker σ
⊆ UC(A), as desired. Moreover, assuming
the expression (4.3) with k replaced by r, we deduce from (4.6) that, for
u = σ(u) with u

Ai+1, u
i

h

∈ UC,

r

φr(u) =

giAi, u

=

r

r

gih

Ai, u
i

=

giφi−1(u).

D

Xi=1

Xi=1
This means that every u = σ(u) satisﬁes the same linear homogeneous
diﬀerence equation of order r. Hence, as in the case of linear homogeneous
diﬀerential equations, the dimension of
is at most r by Corollary 11.1 in
the Appendix. We now combine the above observations to get

Xi=1

W

E

(4.7)

dimC UC(A) = dimC Ker σ = d

−

dimC Im σ

d

r.

≥

−

Thus, by Lemma 3.3, we obtain a bound for δ(A) depending on the sys-
tem (4.2), but not on A. This completes the proof of the lemma.

Remark 4.1. The idea of constructing (F, φ) comes from [PS], where
van der Put and Singer construct a Picard–Vessiot ring for the system (4.2),
which corresponds to a Picard–Vessiot extension in the case of diﬀerential
equations. For the details, see [PS].

P

Proof of Theorem 2.1 and Corollary 2.1. Let Ai = t(Ai1, . . . , Aim)
Z+) and r be as in Theorem 2.1. Since (4.1) with d = m, φ = J,
(i
∈
, and A1 = A1 corresponds to the deﬁnition of Ai+1 given in (2.2), we
P =
see by the ﬁrst assertion of Lemma 4.1 that the ﬁrst r vectors A1, . . . , Ar are
linearly independent over K(z). Then, by the second assertion of Lemma 4.1,
we have δ(
= (Aij), where the implied
constant depends only on the system (2.1). We now apply Lemma 3.1 by
taking a common denominator D of all entries of
into account, where
deg D = O(1) and ord D = O(1). This means that we set aij = DAij and
n + O(1)
li = DLi in Lemma 3.1. Since, by the deﬁnition (2.2), deg aij ≤
) = O(1), we obtain the desired
and ord li = ord l1, and since δ(D
A
bound for ord L1 given in (2.3). This completes the proof of Theorem 2.1.

) = O(1) for the r

m matrix

) = δ(

A

A

A

A

×

Under the assumption of Corollary 2.1, it follows directly from The-
orem 2.1 that the dimension of the K(z)-vector space generated by Ai
Z+) is m. Then, as noted above, the ﬁrst m vectors A1, . . . , Am are
(i
linearly independent over K(z). Thus Corollary 2.1 is proved.

∈

Proof of Theorem 2.2 and Corollary 2.2. Let

Ai,0, Ai,1, . . . ,Ai,m)
Z+) and r be as in Theorem 2.2. Then (4.1) with d = m + 1, φ = J,

−

Ai = t(

(i

∈

e

318

M. Amou et al.

P

−1), and A1 =

P = t(
A1 corresponds to (2.6). The remaining part of the
proof, using Lemma 3.2 instead of Lemma 3.1, is completely similar to the
corresponding part of the proof of Theorem 2.1. The deduction of Corol-
lary 2.2 from Theorem 2.2 is also similar to that of Corollary 2.1 from
Theorem 2.1. This completes the proof of Theorem 2.2 and its corollary.

e

e

Remark 4.2 (A variant for Mahler functions). We here explain brieﬂy
J be

a variant of Theorem 2.2 for certain Mahler functions (see [Nis]). Let
an endomorphism of K(z), or more generally of K((z)), deﬁned by

J(a) := a(zh),

a

K((z)),

b

∈

Z+, h

∈

2. In the theory of Mahler functions (of one variable)
where h
we consider solutions of certain (systems of) functional equations involving
the transformation
J. In particular, we can consider the system (2.4) with
J instead of J, namely,

≥

b

b

Jy =

y + b.

P

b
In this setting the statement of Theorem 2.2 with
J instead of J remains
valid. To show this we ﬁrst note that Lemma 4.1 still holds upon replacing
an automorphism φ of K(z) with an endomorphism φ of K(z). In fact, by
the remark at the end of the Appendix, we do not need any essential change
in the proof. Hence, by the inequality (3.3) in Lemma 3.2, we obtain

b

b

r−1

r−1

ord L1j ≤
which implies the desired assertion.

Xi=0

hi min
j

Xi=0

hi max
j

deg A1j + O(1),

5. Linear independence results for function values. Let K be
an algebraic number ﬁeld of degree κ over Q. In the following we shall
consider arithmetic properties of certain analytic solutions of the q-diﬀerence
equation

(5.1)

zsy(qz) = a(z)

y(z) + b(z),

C

where s
deg a(z)
degrees of the components of b(z)

Z+,
∈
s. Further, let u = deg b(z)

GL(m, K), a(z)

∈
≤

C ∈

≤
K[z]m.
We shall now introduce the notations to be used in our arithmetic results.
p, and for an inﬁnite
| |v of K so

If the ﬁnite place v of K lies over the prime p, we write v
place v of K we write v
that

. We normalize the absolute value

| ∞

∈

|

K[z] satisﬁes a(0)

= 0 and t :=
s denote the maximum of the

|v = p−1
p
|
x
|v =
x
|
|
|

if v
if v

p,

|
| ∞

,

6
q-diﬀerence equations

319

denotes the ordinary absolute value in Q. By using the notation

where

| |

the product formula has the form

α

kv =

k

|

|

α

κv/κ
v

,

κv = [Kv : Qv],

The height H(α) of α is deﬁned by the formula

α

kv = 1

k

K∗.

α

∀

∈

v
Y

H(α) =

∗
v,

α

k

k

∗
v = max

α

k

k

1,

α

,

kv}

k

{

v
Y
and the height H(α) of the vector α = t(α1, . . . , αm)

H(α) =

∗
v,

α

k

k

α

∗
v = max

i=1,...,m{

k

k

1,

v
Y

Further, for any place v of K, and q
number

K∗ with

q

k

∈

kv 6

Km is given by

.

∈
αikv}
= 1, we deﬁne the

k

l = lq =

log H(q)
q
log

.

kv

k

q

k

kv < 1 (implying λ

From now on we assume that v is a place of K and q

K∗ is such
that
1). Then, as we prove in Section 7, the
equation (5.1) has a unique solution f (z) with components fi(z) converging
in some neighbourhood of the origin in Kv, and using (5.1) we deﬁne fi(z)
for all z
= 0 for all k = 0, 1, . . . . We are interested in
linear independence of the values of these functions.

Kv satisfying a(qkz)

≤ −

∈

∈

To state our result we choose 0 < δ < 1, and deﬁne

A(τ ) = sτ 2/2 + mτ + K, B(τ ) = sτ 2/2 + (m + 1

where

Let

(5.2)

K = m2/2 + ((m + 1

δ)3

−

−

m3)/(6δ).

µ = µ(̺0) =

B(̺0)
B(̺0) + λA(̺0)

,

δ)τ,

−

where ̺0 is the positive solution of
δ)̺2 + (s(1

δ)δm

(5.3)

s(1

Note that B(̺0) > A(̺0). Then we have

−

−

2sK)̺

(sδm + 2(m + 1

δ))K = 0.

−

−

−

Theorem 5.1. Assume that the functions 1, f1(z), . . . , fm(z) are linearly
= 0, k = 0, 1, . . . . If

independent over K(z), and let α

K∗ satisfy a(αqk)

(5.4)

−

< λ

1,

≤ −

∈
B(̺0)
A(̺0)

6
6
320

M. Amou et al.

then the numbers 1, f1(α), . . . , fm(α) belonging to Kv are linearly indepen-
dent over K. Further , there exist positive constants C, D, H0 depending
on (5.1), α and δ such that for all l = t(l0, l1, . . . , lm)
, we
have

Km+1

\ {

∈

}

0

(5.5)

l0 + l1f1(α) +

+ lmfm(α)

|

· · ·
where H = max(H(l), H0) and µ is given in (5.2).

|v >

C
H µκ/κv H D(log H)−1/2 ,

Clearly the condition (5.4) restricts the choice of q, but already λ =

contains several interesting cases, for example the following:

1
−

1. K = Q or an imaginary quadratic ﬁeld, v is the inﬁnite place of K,

and q = 1/r,

r

kv > 1, r

∈
2. K = Q, v = p, and q = pl, l
Z+;
3. q is a negative power of a PV-number, for example in K = Q(√5),

k

ZK, the ring of integers in K;

q1 = (1 + √5)/2, q = ql

1, l

∈
Z−.

∈

To give a more precise idea of µ we consider the values λ =
Then we have (see Section 9)

1 and δ = 1/2.

−

(5.6)

µ

(8sm2 + (s + 4)m + s/3 + 2).

1

8m

−

≤

8m

Theorem 5.1 generalizes and improves Theorem 1 of [V¨a¨a] (see also [AV3]

for other earlier results generalized by our theorem).

Let q, s and a(z) be as above, and let α1, . . . , αm be nonzero elements of

K satisfying

(5.7)

Let

αi/αj 6

= qn

for all i

= j, n

Z.

∈

t

a(z) =

aνzν,

ν=0
X

= 0.

a0at 6

If deg a(z) = s, assume further that for all i = 1, . . . , m and n = s, s + 1, . . . ,

(5.8)

αiqn

= as.

Further, we use the notations [a(z)]0 = 1 and [a(z)]n = a(z)a(qz)
for all n

Z+. In Corollary 5.1 we consider the functions

a(qn−1z)

· · ·

∈

∞

fjµν(z) =

qs(n+1
2 )zsn
[a(qz)]n

nν(qµαj)n,

n=0
X
where j = 1, . . . , m; µ = 0, 1, . . . , s

1; ν = 0, 1, . . . , l

1.

−

−

Corollary 5.1. Let α1, . . . , αm be as above, and let α

K∗ satisfy
a(αqk)
= 0, k = 1, 2, . . . . Assume further that the condition (5.4) of The-
orem 5.1 is satisﬁed with m replaced by M = msl. Then the M + 1 num-

∈

6
6
6
q-diﬀerence equations

321

bers 1, fjµν(α) belonging to Kv are linearly independent over K and have a
linear independence measure given in Theorem 5.1.

If we deﬁne

ϕµ(z) =

and for ν = 0, 1, . . . ,

qs(n+1
2 )
[a(q)]n

∞

n=0
X

(qµz)n,

µ = 0, 1, . . . , s

1,

−

ϕµν(z) =

ν

d
dz

z
(cid:18)

(cid:19)

ϕµ(z) =

then Corollary 5.1 implies

qs(n+1
2 )nν
[a(q)]n

∞

n=0
X

(qµz)n,

Corollary 5.2. Let α1, . . . , αm be as above and assume that a(qk)
= 0,
k = 1, 2, . . . . Assume further that the condition (5.4) of Theorem 5.1 is
satisﬁed with m replaced by M = msl. Then the M + 1 numbers 1, ϕµν(αj),
1, belonging to Kv are
j = 1, . . . , m; µ = 0, 1, . . . , s
linearly independent over K and have a linear independence measure given
in Theorem 5.1.

1; ν = 0, 1, . . . , l

−

−

In the special case a(z) = (1

K∗ this
b1z)
corollary follows from Theorem 1 of [SV] which generalizes earlier results
of Stihl [Sti] and Katsurada [Kat]. There the explicit Pad´e approximation
construction is used and the dependence on H in the measure is better than
in our more general result.

btz), t < s, with bi ∈

· · ·

(1

−

−

6. A theorem on linear independence measure. In this section our
aim is to formulate and prove a general theorem to be used in the proof of
Theorem 5.1. Assume that we have a sequence of linear forms

(6.1)
of Θ = t(Θ1, . . . , Θm)

Ln,T = Bn,T Θ + An,T
Km
v , where Bn,T ∈
∈
Km and Ln,T = t(Ln,T,1, . . . , Ln,T,m). Let

K, An,T = t(An,T,1, . . . , An,T,m)

∈
(6.2)

(6.3)

max

{k

Bn,T k
k

∗
An,T k
w,
k
Ln,T kv ≤

Pw(n, T )

∗
w} ≤
Rv(n, T ),

w,

∀

and let ̺1, ̺2 with ̺1 < ̺2 and c4 be positive constants independent of n
such that

(6.4)

∆n,T = (cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
with some integer T
(cid:12)
(cid:12)
∈
are positive constants independent of n.)

. . .
Bn,T +m
Bn,T +1
Bn,T −
−
−
. . . An,T +m,1
An,T,1 An,T +1,1
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
An,T,m An,T +1,m . . . An,T +m,m
m] for all n
[̺1n, ̺2n

−

≥

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

= 0

c4. (Here and later on, ci’s

6
6
322

M. Amou et al.

Now we suppose that the assumptions (6.2)–(6.4) are valid with

w
Y

(6.5)

Pw(n, τ n)

≤

5 H(q)A(τ )n2
cn

,

c5 ≥

1,

Rv(n, τ n)

(6.6)
for all ̺1 ≤
are bounded positive functions on the interval ̺1 ≤
(6.7)

B(τ ) + λA(τ )

≤

≤

k

q

τ

,

c7

cn
6 k

B(τ )n2
v

c6 ≥

1,

≥

with some c7 > 0. Further we deﬁne

̺2. In (6.5) and (6.6) we also suppose that A(τ ) and B(τ )

̺2 satisfying

τ

≤

µ(τ ) =

B(τ )
B(τ ) + λA(τ )

,

µ = sup

µ(τ ).

̺1≤τ ≤̺2

Theorem 6.1. If the above assumptions (6.4)–(6.7) are valid , then there
exist positive constants C, D and H0 depending on the numbers Θ1, . . . , Θm
and ̺1, ̺2, c4, c5, c6 and c7 such that

(6.8)

β0 + β1Θ1 +

· · ·
|
for all β = t(β0, β1, . . . , βm)

+ βmΘm|v >
Km+1
0

\ {

}

∈

C
H µκ/κv H D(log H)−1/2
with H = max
{

H(β), H0}

.

Proof. Let

Using (6.1) we have

Λ := β0 + β1Θ1 +

+ βmΘm.

· · ·

(6.9)

where

Bn,T Λ = Bn,T β0 − h

β, An,T i
b
From the determinant condition (6.4) it follows that Gn,T ′

β, Ln,T i
β = t(β1, . . . , βm) and Gn,T = Bn,T β0 − h
b
b

β, Ln,T i
b
= 0 with some
[̺1n, ̺2n]. Thus we may use the product formula and (6.9) to

β, An,T i
b

= Gn,T +

+

h

h

.

,

integer T ′
get

∈

(6.10)

1 =

Gn,T ′

kw =

k

Bn,T ′Λ

− h

β, Ln,T ′

ikv

k

w
Y
β
(

k

≤

kvRv(n, T ′) +
b
By choosing T ′ = τ n, where τ
∈
5 H(q)A(τ )n2
H(β)cn
cn
6 k
S(n, τ ) + W (n, τ ),

B(τ )n2
v

(6.11)

k

k

1

q

b
kvPv(n, T ′))2κ
Λ

[̺1, ̺2], we have

≤
≤

where

Gn,T ′

k

Yw6=v
Pw(n, T ′)

kw

Yw6=v

∗
w.

β

k

k

Yw6=v

+ cn
5 k

Λ

kvH(β)H(q)A(τ )n2

S(n, τ ) = 2−1cn
W (n, τ ) = cn
5 k

8 H(β)
kvH(β)H(q)A(τ )n2
Λ

k

k

q

.

(B(τ )+λA(τ ))n2
v

,

6
q-diﬀerence equations

323

Now we proceed in the usual way (see e.g. [Mat, formulae (3.22)–(3.28)]).
Choosing H large enough, say H
H0, and using (6.7) we can ﬁnd a largest
n1 ≥
(6.12)

c4 such that

1/2.

S(n1, τ )

≥

≥

Consequently, (6.12) implies

(6.13)

W (n1 + 1, τ ) > 1/2.

First we use the inequality (6.12) to get

(B(τ ) + λA(τ ))n2

1 +

which implies the bounds

log c8
q
log
kv

k

n1 +

log H(β)
q
log

kv ≤

k

0,

n1 ≤

c9 +

s

log H(β)

−

(B(τ ) + λA(τ )) log

(6.14)

and

(6.15)

q

k

kv

log H(β)

(B(τ) + λA(τ)) log

.

q

k

kv

n2
1 ≤

c2
9 + 2c9

s

log H(β)

−

(B(τ) + λA(τ)) log

q

kv −

k

Then using (6.13) and the bounds (6.14), (6.15) we get

(6.16)

1/2 <

k

10 H(q)A(τ )n2

kvH(β)cn1
Λ
kvH(β)c11H(β)−λA(τ )/(B(τ )+λA(τ ))+c12/√log H(β),
Λ

1

<

k

where c11 = c11(τ ) and c12 = c12(τ ) are bounded by the assumption (6.7).
The estimate (6.16) is valid for some ̺1 ≤

̺2 and hence the choice

proves (6.8).

µ = sup

̺1≤τ ≤̺2

τ
≤
B(τ )
B(τ ) + λA(τ )

7. A construction by Siegel’s lemma. By setting

t

a(z) =

aνzν,

ν=0
X
u

= 0,

a0at 6

∞

b(z) =

bνzν,

f (z) =

f νzν,

we see that y = f satisﬁes (5.1) if and only if

ν=0
X

ν=0
X

(7.1)

f ν =

a−1
0 C

−

−1bν −

(7.2)

f ν =

a−1
0 C

−

−1(bν −

min(t,ν)

a−1
0

Xj=1
qν−sf ν−s)

ajf ν−j,

a−1
0

−

t

Xj=1

ajf ν−j,

0

ν

ν < s,

≤

s,

≥

324

M. Amou et al.

where bν = 0 for all ν > u. If v is a place of K such that
that

q

|v < 1, it follows

|

(7.3)
for some constant c13 ≥
recursion (7.2) implies that for any place w,

f νkv ≤

k

cν+1
13

1 depending on v and (5.1). Furthermore, the

(7.4)

f νkw ≤
| ∞

(2m + t)δ(w)ν

ζ 1k

ν+1
w k

q

(ν
2),

∗
w

k
where δ(w) = 1 if w
with coordinates in K depending on (5.1) (as are also other ζ i later).

, δ(w) = 0 if w is ﬁnite, and ζ 1 is a constant vector

k

k

Thus it follows that (5.1) has a unique analytic solution f (z) with
components fi(z) converging in a neighbourhood of the origin in Kv. By
K
using (5.1) these can be continued and we have fi(z)
satisfying a(qkz)

= 0, k = 0, 1, . . . . Furthermore, for all those z,

Kv for all z

∈

∈

f (z) =

−

∞

n=0
X

qs(n
2)zsn
[a(z)]n+1

(

C

−1)n+1b(qnz).

We now construct Pad´e type approximations of the second kind for the

components of f (z). These are given in the following

Lemma 7.1. Suppose that 0 < δ < 1, and let n denote a positive integer.
There exist polynomials B(z) and Ai(z), i = 1, . . . , m, in K[z] of degree

≤

mn, not all identically zero, such that the components Li(z) of
A(z) = t(A1(z), . . . , Am(z)),

L(z) = B(z)f (z) + A(z),

satisfy

(7.5)

ord Li(z)
Furthermore, if η = ((m + 1
following estimates are valid (in H(B) and
having the coeﬃcients of B(z) as components):

σ := (m + 1)n
δ)3

≥

−

−

[δn].

−

m3)/(6δ) and a place v0 is given, the
|v we denote by B the vector

B

|

(7.6)

and

H(B)

≤

2O(n)H(q)ηn2

,

B

k

kw ≤

1

for all w

= v0,

cδ(w)n
14

∗
w ≤

(7.7)
ζ 2k
A
k
where ǫ(v0) = 1 and ǫ(w) = 0 if w
2δ(v)O(n)cσ+1
13 k

kv ≤

(7.8)

L(z)

k

k

q

∗
n
wk
w
= v0. If v

k

z

σ
v

for all

k
The constants in O(n) depend on the system (5.1).

k

k

m2n2/2H(q)ǫ(w)ηn2

,

= v0, then

z

kv < 1/(2c13).

Proof. Write B(z) =

mn
j=0 bjzj with unknown coeﬃcients bj. Then

P

B(z)f (z) =

∞

min(ν,mn)

ν=0 (cid:16)
X

Xj=0

bjf ν−j

zν,
(cid:17)

6
6
6
6
q-diﬀerence equations

325

and

(7.9)

mn

bjf ν−j = 0, mn + 1

ν

≤

≤

σ

−

1,

is a set of m(n
bj. By (7.4),

−

Xj=0
[δn]

−

1) linear homogeneous equations in mn + 1 unknowns

max
0≤j≤mn k

f ν−jkw ≤

2δ(w)O(ν)

ζ1k

ν+1
w k

q

k

k

∗
w

(ν
2)

≤

2O(n)H(q)(ν

2),

w
Y

w
Y

and therefore the use of Siegel’s lemma in the form given by [Bom] implies
the existence of a polynomial B(z)
σ−1
ν=mn+1 (ν

= 0 satisfying (7.9) and

2)/(mnδ)

2O(n)H(q)ηn2

.

2O(n)H(q)m

H(B)

≤

P

≤

Furthermore, we may choose B(z) in such a way that
w

B

k

kw ≤

1 for all

= v0.
By deﬁning

we then obtain ord Li(z)

mn

ν

bjf ν−j

zν,

A(z) =

−

ν=0 (cid:16)
X

Xj=0
σ for the components of

(cid:17)

≥
L(z) = B(z)f (z) + A(z).

The bound for the components of A(z) follows from

ν

bjf ν−j

Xj=0

(cid:13)
(cid:13)
(cid:13)

(cid:13)
(cid:13)
(cid:13)

(ν + 1)δ(w)

B

kw max

0≤j≤ν k

f ν−jkw

k

w ≤

cδ(w)n
14

ζ 2k

n
wk

q

k

k

∗
w

≤

m2n2/2H(q)ǫ(w)ηn2

where we used (7.4) and (7.6). Finally, if v

= v0 and

∞

mn

k

z

0

≤

mn,

,
ν
≤
kv < 1/(2c13), then

L(z)

kv =

k

≤

bjf ν−j

zν

ν=σ (cid:16)
(cid:13)
X
(cid:13)
∞
(cid:13)

Xj=0

v
(cid:13)
(cid:13)
(cid:13)
(mn + 1)δ(v)cν+1
z
13 k

(cid:17)

k

ν=σ
X

by (7.3). This proves Lemma 7.1.

ν
v ≤

2δ(v)O(n)cσ+1
13 k

z

k

σ
v

8. Nonvanishing lemma. Set B0(z) = B(z), A0,i(z) = Ai(z) and
L0,i(z) = Li(z) with i = 1, . . . , m, where B(z), Ai(z) and Li(z) are given in
Lemma 7.1, and deﬁne

L0(z) := t(L0,0(z), . . . , L0,m(z)),

A0(z) = t(A0,0(z), . . . , A0,m(z)),

e

e

6
6
6
326

M. Amou et al.

where A0,0(z) =
Bk(z),
modiﬁcation. It follows from (5.1) that
homogeneous q-diﬀerence equation
e

B0(z) and L0,0(z)
0. We now construct inductively
Lk(z) with k = 1, 2, . . . as in (2.6) but with a slight
y = t(1, f1, . . . , fm) satisﬁes the

Ak(z) and

−

≡

e

(8.1)

zsJ(

y) =

y,

C

=

C

t0
zs
e
b(z) a(z)

.

Hence z−s
contains rational components with the denominator a(z), we deﬁne

plays the role of
e
e
P

C (cid:19)
in Theorem 2.2. Since the inverse of z−s

(cid:18)

e

e

C

e

:= a(z)zs

Q

e
−1 =

C

−C
and use it instead of the inverse of z−s
e
inductively by

e

C

(cid:18)

a(z)
−1b(z)

t0

zs

C
. Therefore,

−1

(cid:19)

Lk(z) here is deﬁned

(8.2)

where

(8.3)

Lk :=

J(

Q

Lk−1) = Bk

e
y +

Ak,

e
Z+,

k

∈

e
Ak =

e
Q

e
Ak−1), Bk = a(z)J(Bk−1).
J(

e

e

By deﬁnition the ﬁrst component of
set

e

e

e

Ak is

Bk and that of

−

Lk is 0. We then

C

e

(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

Bk(z)

Bk+m(z)
. . .
Bk+1(z)
e
−
−
. . . Ak+m,1(z)
Ak,1(z) Ak+1,1(z)
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
. . . Ak+m,m(z)
Ak,m(z) Ak+1,m(z)

−

e

,

k = 0, 1, . . . ,

∆k(z) = (cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)
(cid:12)

(8.5)

for all n
≥
over K(z).

for which the recursion ∆k(z) = (det

Q
(z)]k∆0(qkz) = [zsa(z)
e
By Corollary 2.2 and the construction of Lemma 7.1 it follows that

(z))J∆k−1(z) holds. Thus we have
−1]k∆0(qkz).

∆k(z) = [det

(8.4)

Q

C

e

∆0(z)

= 0

c16, if the functions 1, f1(z), . . . , fm(z) are linearly independent

To estimate deg ∆0(z) we note that using the recursions (8.3) we obtain

deg Bi(z)

≤

mn + it and deg

Ai(z)

≤

mn + is. Therefore

deg ∆0(z)

e
≤

(m + 1)mn +

m + 1
2

s.

(cid:19)

(cid:18)
m
2

Since ord

Li(z)

mσ +

s. These estimates give

σ + is, ord ∆0(z)
ord ∆0(z)

deg ∆0(z)

≥

e
= 0 and k

−
0 is ﬁxed,

≥

≤

≥

Thus, if α

(8.6)

(8.7)

∆0(qk+lα)

= 0

δmn + c17
(cid:1)
(cid:0)

if n

c16.

≥

6
6
6
q-diﬀerence equations

327

for some

(8.8)

0

l

≤

≤

δmn + c17.

Thus we obtain
Lemma 8.1. Let a(αqk)

= 0 for all k = 0, 1, . . . , and let the functions
1, f1(z), . . . , fm(z) be linearly independent over K(z). Then for any ̺ > 0
there exists an integer T satisfying

(8.9)
(8.10)

̺n

T

≤

(̺ + δm)n + c17,
= 0,

≤
∆T (α)

if α

= 0 and n

c16.

≥

We shall also need the following consequence of the recurrences (8.3) and

Lemma 7.1.

Lemma 8.2. Let α

(8.11)
(8.12)

Bk(α)
k
max(

kw ≤
Aki(α)

k

∈
2δ(w)O(n)
kw)
2δ(w)O(n)

K∗. For all w we have
O(n)
w

∗
w

q

ζ 3k

k

k

k

≤
= v0 and n

O(n)
w

ζ 4k
k
c19, then

Further , if v

(8.13)

≥
Lki(α)

k

kv ≤

2O(n)

q

k

k

kσ+sk2/2
v

.

kmn+tk2/2H(q)ǫ(w)ηn2

,

kmn+m2n2/2+sk2/2H(q)ǫ(w)ηn2

.

∗
w

q

k

k

The constants in O(n) here (and in the next section) depend only on the
system (5.1), α and ̺.

9. Proof of Theorem 5.1. We shall use Theorem 6.1 and Lemmas
8.1 and 8.2 in our proof. From Lemmas 8.1 and 8.2 it follows that, for any
constant ̺ > 0, we may apply Theorem 6.1, where

[̺1, ̺2] = [̺, ̺ + δm]

(9.1)
(taking n large enough, ̺ + δm + (c17 −

Pw(T ) = 2δ(w)O(n)

O(n)
q
ζ 5k
w
k
Rw(T ) = 2O(n)
k
Therefore, by writing T = τ n, we have

k

k

∗
w
q

T σ+sT 2/2
v

.

k

m)/n approaches ̺ + δm) and
T mn+sT 2/2+m2n2/2+ǫ(w)ηn2

,

A(τ ) = sτ 2/2 + mτ + K, K = m2/2 + ((m + 1
B(τ ) = sτ 2/2 + Lτ,

L = m + 1

δ.

−

δ)3

−

−

m3)/(6δ),

The minimum value of A(τ )/B(τ ), τ > 0, is reached at τ0 satisfying

(9.2)

s
2

(1

δ)τ 2

0 −

sKτ0 −

−

KL = 0.

6
6
6
6
328

M. Amou et al.

Hence the optimal value of

µ =

max
̺≤τ ≤(̺+δm)

B(τ )
B(τ ) + λA(τ )

= max

{

µ(̺), µ(̺ + δm)

}

will be attained when

(9.3)

A(̺0)/B(̺0) = A(̺0 + δm)/B(̺0 + δm),

̺0 ≤

τ0 ≤

̺0 + δm,

where the unique positive solution of (9.3) satisﬁes the equation

δ)̺2

−

s(1

0 + (s(1

2sK)̺0 −
Here we note that, if 0 < B(̺0)/A(̺0) + λ, then 0 < B(τ )/A(τ ) + λ for all
τ

[̺0, ̺0 + δm]. This completes the proof of Theorem 5.1.

(sδm + 2(m + 1

δ))K = 0.

δ)δm

−

−

−

∈

Finally, we prove (5.6). Let δ = 1/2 and λ =

1. Then

τ0 ≥

̺0 ≥

4K

−

m/2 =: ̺∗, m < ̺∗/(4m).

−

Because the function A(τ )/B(τ ) is decreasing on the interval (0, τ0) we get

µ = µ(̺0)

µ(̺∗) =

≤

2(s̺∗2 + (2m + 1)̺∗)

2̺∗

4K

2(s̺∗2 + (2m + 1)̺∗)

2(s̺∗ + 2m + 1)

̺∗

m/2

≤

1/(8m)

−
(8sm2 + (s + 4)m + s/3 + 2).

−

−

1

=

=

8m

8m

1

−

10. Proof of Corollary 5.1. We shall start from the q-functions

f (z) = f (z, α) =

satisfying the q-diﬀerence equation

qs(n+1
2 )zsn
[a(qz)]n

αn

∞

n=0
X

α(qz)sf (qz) = a(qz)f (z)

a(qz).

−

fν(z, α) =

α

(cid:18)

ν

∂
∂α

(cid:19)

f (z, α)

(10.1)

Further, set

and

(10.2)

fjµν(z) = fν(z, qµαj) =

∞

qs(n+1
2 )zsn
[a(qz)]n

n=0
X
1; ν = 0, 1, . . . , l

−

nν(qµαj)n,

1. We then have

−

where j = 1, . . . , m; µ = 0, 1, . . . , s

Lemma 10.1. The functions (10.2) satisfy a system of q-diﬀerence equa-

tions

(10.3)

qµαj(qz)sfjµν(qz) = a(qz)

ν

(
Xi=0

(cid:18)

1)ν−i

−

ν
i

(cid:18)

(cid:19)

fjµi(z) + (

1)ν+1

−

.

(cid:19)

q-diﬀerence equations

329

Proof. By writing fν(z) = fν(z, α) we have

α(qz)sfν(qz) = a(qz)

= a(qz)

= a(qz)

= a(qz)

= a(qz)

which implies (10.3).

∞

n=0
X
∞

n=1
X
ν

(
Xi=0
(
(cid:26)
ν

−

(
Xi=0

qs(n+2
a(qz)a(q2z)
qs(n+1

2 )zsn

2 )zs(n+1)

a(qn+1z)

· · ·

nναn+1

(n

1)ναn

−
qs(n+1

2 )zsn

a(qz)

· · ·

a(qnz)

∞

1)ν−i

−

ν
i

(cid:18)

1)ν(f0(z)

1)ν−i

−

ν
i

(cid:18)

(cid:19)

niαn

a(qnz)

(cid:19)

n=1
X

a(qz)

ν

· · ·

−

1) +

(

Xi=1
fi(z) + (

1)ν−i

−

ν
i

(cid:18)

(cid:19)

fi(z)

(cid:27)

1)ν+1a(qz),

−

Lemma 10.1 tells us that f = t(f0(z), f1(z), . . . , fν(z)) satisﬁes

α(qz)sJf = a(qz)

f + a(qz)b

P

is a nonsingular constant matrix and b = t(

1)ν+1).
where
Also, we note that the system (10.3) is of the type (5.1). Therefore Corol-
lary 5.1 follows from Theorem 5.1 immediately, once we prove the following

1, 1, . . . , (

1, 1,

−

−

−

P

Lemma 10.2. The msl + 1 functions

(10.4)

1, fjµν(z),

j = 1, . . . , m; µ = 0, 1, . . . , s

1; ν = 0, 1, . . . , l

1,

−

−

are linearly independent over K(z).

Proof. Let us ﬁrst show that the functions

(10.5)

1, fjµ(z)

(j = 1, . . . , m; µ = 0, 1, . . . , s

1)

−

are linearly independent over K(z), where fjµ(z) = fjµ0(z). Assume, on the
contrary, that these functions are linearly dependent over K(z). So suppose
we have a nontrivial relation
m

s−1

(10.6)

F (z) = F0(z) +

Fj(z) = 0,

Fj(z) =

Fjµ(z)fjµ(z),

Xj=1
K[z] such that

with F0, Fjµ ∈

µ=0
X

N = #

(j, µ)

{

Fjµ 6

|

= 0

}

330

M. Amou et al.

is minimal. Further deﬁne Λj =
|
these notations we can rewrite the above linear dependence relation as

and Λ =

Fjµ 6

Λj 6

= 0

∅}

=

µ

{

}

{

j

|

. Under

(10.7)

F (z) = F0(z) +

Fj(z) = 0,

Fj(z) =

Fjµ(z)fjµ(z).

Xµ∈Λj

Xj∈Λ
∈

∈

In what follows, for each j
Claim 1. For each j

Λ, we denote by sj the maximal element of Λj.
K with djsj = 1
Λ there exist dj0, . . . , djsj ∈

such that

(10.8)

zsj Fj(z) = Fjsj (z)

djµzµfjµ(z).

sj

µ=0
X

Proof of Claim 1. If sj = 0 or djµ = 0 for all µ < sj, then the claim
holds. Therefore, our task is to show that, for each nonnegative integer µ
with µ < sj and Fjµ 6
(10.9)

= 0, there exists djµ ∈

zsj Fjµ(z) = djµzµFjsj (z).

K such that

It follows from (10.3) that for each k

Λ,

qskαk(qz)sFk(qz) = a(qz)

sk

µ=0
X
sk

∈
qsk−µFkµ(qz)(fkµ(z)

1)

−

qsk−µFkµ(qz)fkµ(z) (mod K[z]).

a(qz)

≡

µ=0
X

sj with the maximum S of sj’s and βj =

Hence, by setting Sj = S
αm)/αj, the identity
(α1 · · ·
qSj βja(qz)Fjsj (qz)

−

·
(following from (10.7)) can be expressed as

−

·

F (z)

Fjsj (z)

qSα1 · · ·

αm(qz)sF (qz) = 0

G0(z) +

Gk(z) = 0, Gk(z) =

Gkµ(z)fkµ(z),

Xµ∈Λk

where G0, Gkµ ∈

Xk∈Λ
K[z] with
Gjµ(z) = qSj βja(qz)

Fjsj (qz)Fjµ(z)
Since Gjsj = 0, by the minimality of N , all the Gkµ’s are 0. In particular,
qsj −µFjµ(qz)Fjsj (z) = 0

Fjsj (qz)Fjµ(z)

qsj −µFjµ(qz)Fjsj (z)

= sj),

Λj, µ

(µ

−

{

}

.

∈

or equivalently

−

Fjµ(z)
Fjsj (z)

= qsj −µ Fjµ(qz)
Fjsj (qz)

(µ

∈

Λj, µ

= sj).

Since Fjµ(z)/Fjsj (z) has an isolated singularity at z = 0, its Laurent series
expansion about this point implies that Fjµ(z)/Fjsj (z) = djµzµ−sj with
some djµ ∈

K, as desired. Hence Claim 1 is proved.

6
6
q-diﬀerence equations

331

Set

sj

gj(z) =

djµzµfjµ(z)

Λ).

(j

∈

µ=0
X

Then, by (10.3), we have the following q-diﬀerence equation for gj(z):

(10.10)

αj(qz)sgj(qz) = a(qz)(gj(z)

−

Qj(z)), Qj(z) =

djµzµ.

sj

µ=0
X

Claim 2. None of the functions gj(z) is a polynomial.
Proof of Claim 2. Assume, on the contrary, that gj(z) is a polynomial
Qj(z) is divisible by zs in K[z]. By
of degree n. Since a(0)
−
comparing both sides of (10.10) this implies that either gj(z) = Qj(z) or
s. The former gives gj(qz) = 0 by (10.10), which is inconsistent with
n
gj(z) = Qj(z)
= 0. The latter gives, by comparing the degrees of both sides
of (10.10), deg a = s and αjqn = as, which contradicts (5.8). This proves
Claim 2.

= 0, gj(z)

≥

We can now conclude the proof that the functions (10.5) are linearly

independent over K(z). In fact, by Claim 1, we have
zSF (z) = zSF0(z) +

zSj Fjsj (z)gj(z) = 0.

Xj∈Λ
However, by Claim 2, it follows completely analogously to the proof of
Lemma 1 of [AV1] that this is not the case.

We next show our lemma in full generality. Assume, on the contrary,
that the functions (10.4) are linearly dependent over K(z). Take a nontrivial
linear dependence relation

(10.11)

G(z) = F0(z) +

Fjµν(z)fjµν(z) = 0

m

s−1

l−1

Xj=1
so that the number L deﬁned by

µ=0
X

ν=0
X

m

s−1

L =

ljµ

Xj=1
is minimum, where ljµ for each (j, µ) is deﬁned to be the maximal element
of the set
1, we can
ν
≥
{
1 such that
take j, sj and lj with 1

, or zero if this set is empty. Since L
l
j

Fjµν 6

1 and 1

m, 0

= 0

µ=0
X

s

|

}
≤

sj ≤

≤
(ν = lj + 1, . . . , l
For simplicity, we write fjsj ν = fν and Fjsj ν = Fν for 0
(10.3) and (10.11),

≤
≤
Fjsj ν = 0

Fjsj lj 6

= 0,

−

−

lj ≤
1).
−

ν

≤

≤

lj. Then, by

a(qz)Flj (qz)

G(z)

Flj (z)

·

−

·

qsj αj(qz)sG(qz) = 0

6
6
332

M. Amou et al.

can be expressed in the form similar to (10.11), with a nonnegative integer
L′ corresponding to L in this expression. Since the coeﬃcient of flj (z) in
this expression is zero, L′ is smaller than L. Let us show that the coeﬃcient
of flj −1(z), say c(z), is not zero. This will contradict the minimality of L
and prove Lemma 10.2. In fact, by setting h(z) = Flj −1(z)/Flj (z), we have

c(z) = a(qz)(Flj (qz)Flj−1(z) + ljFlj (qz)Flj (z)
h(qz)),

= a(qz)Flj (z)Flj (qz)(h(z) + lj −

Flj −1(qz)Flj (z))

−

h(qz)

= 0 since lj

= 0. This completes the proof of

where h(z) + lj −
Lemma 10.2.

Remark 10.1. Let A(x) and B(x) be any polynomials. Then the q-series

∞

n−1

G(y) =

yn

satisﬁes the q-diﬀerence equation

n=0
X

Yk=0

B(qk)
A(qk)

(10.12)

A(J/q)

{

yB(J)

}

−

G(y) = A(1/q),

where J = Jy. Put now

B(x) = (qzx)s, A(x) = a0 + a1(qzx) +
Z+, t

+ at(qzx)t,

· · ·

where s

∈

≤

s, and a0at 6
G(y) =

= 0. Then
n−1

∞

yn

n=0
X

Yk=0

(zqk+1)s
a(zqk+1)

satisﬁes, by (10.12),

(10.13)

a0G(y) + a1zG(qy) +

where a(z) = a0 + a1z +

· · ·

(10.14)

gi(z) = G(qiα) =

then (10.13) implies

t

· · ·

+ atztG(qty)
+ atzt. If for any α
qs(n+1
∞

2 )zsn

∈

a(qz)

· · ·

a(qnz)

n=0
X

−

y(qz)sG(qsy) = a(z),
K∗ we deﬁne

(qiα)n,

i = 0, 1, . . . , s,

aizigi(z)

−

α(qz)sgs(z) = a(z).

Xi=0

Hence the functions 1 and (10.14) are linearly dependent over K(z). In par-
ticular, if t = s and αqs = as, then 1, g0, g1, . . . , gs−1 are linearly dependent
over K(z) and satisfy

aizigi(z) = a(z).

s−1

Xi=0

6
6
q-diﬀerence equations

333

11. Appendix. In this appendix, for the convenience of the readers, we
supply the proof of the following fundamental Lemma 11.1 on a linear homo-
geneous diﬀerence system and its Corollary 11.1 for a linear homogeneous
diﬀerence equation; the latter has been used in the proof of Lemma 4.1.

Lemma 11.1. Let (F, φ) be a diﬀerence ﬁeld whose constant ﬁeld is C,

and let φ(y) = P y be a linear homogeneous diﬀerence system, where P
GL(m, F ). Then a set y1, . . . , yr ∈
dependent over F if and only if it is linearly dependent over C.

∈
F m of solutions of the system is linearly

Proof. Assume that the solutions y1, . . . , yr ∈

F m of the system are lin-
early dependent over F . We shall show that they are linearly dependent
1 vectors among yi’s are linearly in-
over C. We may assume that any r
dependent over F . Let
diyi = 0 be a linear dependence relation over F ,
where we may assume that d1 = 1. Making φ act on both sides of this
φ(di)yi = 0. Since P is non-
relation, we have by the diﬀerence system P
φ(di)yi = 0. We then subtract the resulting relation
singular, we obtain
φ(di))yi = 0, which means φ(di) = di
from the original one to get
by the assumption on yi’s. This shows our desired assertion. Thus the lemma
is proved.

i=2(di −

P

P

P

P

−

r

The following corollary to Lemma 11.1 on a linear homogeneous diﬀer-
1 of [DGS] on

ence equation is an analogue of Lemma 1.2 in Chapter III,
a linear homogeneous diﬀerential equation.

§

r

Corollary 11.1. Let (F, φ) and C be as in Lemma 11.1, and let L =
k=0 dkφk be a linear homogeneous diﬀerence operator over F , where di ∈
F
F of Ly = 0 as

= 0. Then the dimension of the set of solutions y

with dr 6
P
a C-vector space is at most r.

∈

Proof. Take the maximum integer s for which dr−s 6

linear homogeneous diﬀerence operator

L over F by

= 0, and deﬁne a

s

L =

dr−kφs−k.
e

Xk=0

e

Then the set of solutions of Ly = 0 is exactly that of
assume dr = 1; then for any solution y
by y = t(y, φ(y), . . . , φs−1(y)) satisﬁes φ(y) = P y, where
0
...
0
dr−s −
−

1
...
0
dr−s+1

0
...
1
dr−1

· · ·
· · · −

P = 

· · ·
. . .

F of

∈

e





e

.







Ly = 0. We may
Ly = 0, the vector y deﬁned

Since P
the corollary follows directly from Lemma 11.1.

GL(s, F ), and since y is the ﬁrst component of y, the assertion of

∈

334

M. Amou et al.

Remark 11.1. Both Lemma 11.1 and its corollary remain valid for a
pair (F, φ) with F a ﬁeld and φ an endomorphism of F , under the notations
used in diﬀerence ﬁelds. Though there is no change in the proofs, we note
a point in the proof of Corollary 11.1. Namely, to ensure that the set of
solutions of Ly = 0 is exactly that of
Ly = 0, we use the inverse of the
isomorphism φr−s from F to φr−s(F ).

Note added in proof. Daniel Bertrand has informed us about his
recent work [Be], where he obtains independently a result (Corollary of
Theorem 1) analogous to our Theorem 2.1.

e

Acknowledgments. The authors are indebted to the anonymous ref-

eree for the careful reading of the manuscript.

References

[AM] M. Amou and T. Matala-aho, On Diophantine approximations of the solutions of

q-functional equations II , submitted.

[AV1] M. Amou and K. V¨a¨an¨anen, An analogue of Shidlovskii’s lemma for certain q-

diﬀerence equations, Aequationes Math. 65 (2003), 93–101.

[AV2] —, —, On linear independence of theta values, Monatsh. Math. 144 (2005), 1–11.
[AV3] —, —, Linear independence of the values of q-hypergeometric series and related

[Be]

functions, Ramanujan J. 9 (2005), 317–339.
D. Bertrand, Multiplicity estimates for q-diﬀerence operators, in: Diophantine
Geometry, Scuola Norm. Sup. Pisa, to appear.

[Bom] E. Bombieri, On G-functions, in: Recent Progress in Analytic Number Theory,

[CC]

Vol. 2 (Durham, 1979), Academic Press, London, 1981, 1–67.
D. V. Chudnovsky and G. V. Chudnovsky, Applications of Pad´e approximations
to diophantine inequalities in values of G-functions, in: Lecture Notes in Math.
1135, Springer, 1985, 9–51.

[DGS] B. Dwork, G. Gerotto, and F. J. Sullivan, An Introduction to G-Functions, Ann.

of Math. Stud. 133, Princeton Univ. Press, 1994.

[Kat] M. Katsurada, Linear independence measures for values of Heine series, Math.

Ann. 284 (1989), 449–460.
S. Lang, Introduction to Transcendental Numbers, Addison-Wesley, 1966.
[Lan]
[Mat] T. Matala-aho, On Diophantine approximations of the solutions of q-functional

[Nis]

[PS]

[SV]

[Shi]

[Sti]

equations, Proc. Roy. Soc. Edinburgh Sect. A 132 (2002), 639–659.
K. Nishioka, Mahler Functions and Transcendence, Lecture Notes in Math. 1631,
Springer, 1996.
M. van der Put and M. F. Singer, Galois Theory of Diﬀerence Equations, Lecture
Notes in Math. 1666, Springer, 1997.
O. Sankilampi and K. V¨a¨an¨anen, On the values of Heine series at algebraic points,
Results Math., to appear.
A. B. Shidlovskii, Transcendental Numbers, de Gruyter Stud. Math. 12, de Gruy-
ter, Berlin, New York, 1989.
Th. Stihl, Arithmetische Eigenschaften spezieller Heinescher Reihen, Math. Ann.
268 (1984), 21–41.

q-diﬀerence equations

335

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
E-mail: tma@sun3.oulu.ﬁ
kvaanane@sun3.oulu.ﬁ

Received on 8.6.2006
and in revised form on 25.11.2006

(5217)

