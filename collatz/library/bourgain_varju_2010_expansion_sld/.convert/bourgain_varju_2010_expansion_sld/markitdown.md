0
1
0
2

n
u
J

7
1

]

R
G
.
h
t
a
m

[

1
v
5
6
3
3
.
6
0
0
1
:
v
i
X
r
a

Expansion in SLd(Z/qZ), q arbitrary

Jean Bourgain and P´eter P. Varj´u

October 10, 2018

Abstract

Let S be a ﬁxed ﬁnite symmetric subset of SLd(Z), and assume that it
generates a Zariski-dense subgroup G. We show that the Cayley graphs of
πq(G) with respect to the generating set πq(S) form a family of expanders,
where πq is the projection map Z → Z/qZ.

1 Introduction

Let G be a graph, and for a set of vertices X ⊂ V (G), denote by ∂X the set of
edges that connect a vertex in X to one in V (G)\X. Deﬁne

c(G) =

min
X⊂V (G), |X|≤|V (G)|/2

|∂X|
|X|

,

where |X| denotes the cardinality of the set X. A family of graphs is called a
family of expanders, if c(G) is bounded away from zero for graphs G that belong
to the family. Expanders have a wide range of applications in computer science
(see e.g. Hoory, Linial and Widgerson [19] for a recent survey on expanders)
and recently they found remarkable applications in pure mathematics as well
(see Bourgain, Gamburd and Sarnak [7] and Long, Lubotzky and Reid [22]).
For further motivation, we refer to these papers.

Let G be a group and let S ⊂ G be a symmetric (i.e. closed for taking
inverses) set of generators. The Cayley graph G(G, S) of G with respect to the
generating set S is deﬁned to be the graph whose vertex set is G, and in which
two vertices x, y ∈ G are connected exactly if y ∈ Sx. Let q be a positive
integer, and denote by πq : Z → Z/qZ the residue map. πq induces maps in a
natural way in various contexts, we always denote these maps by πq. Consider
a ﬁxed symmetric S ⊂ SLd(Z) and assume that it generates a group G which
is Zariski-dense in SLd. The purpose of this paper is to show that for any such
ﬁxed set S and for q running through the integers, the family of Cayley graphs
G(SLd(Z/qZ), πq(S)) is an expander family. More precisely we prove

Theorem 1. Let S ⊂ SLd(Z) be ﬁnite and symmetric. Assume that S generates
a subgroup G < SLd(Z) which is Zariski dense in SLd.

1

Then G(πq(G), πq(S)) form a family of expanders, when S is ﬁxed and q
runs through the integers. Moreover, there is an integer q0 such that πq(G) =
SLd(Z/qZ) if q is prime to q0.

We remark that if G is not Zariski dense, then πq(S) does not generate
SLd(Z/qZ) for any q. Several papers are devoted to the study of this problem,
see [4]–[7], [28], each obtaining the above statement in some special cases. More
precisely, [4] established the case when d = 2 and q is prime, [5]–[6] deals with
moduli q = pm the powers of ﬁxed prime p, and [7] settled the case when
d = 2 and q is square-free. In [28] the statement was proved for any d when q
restricted to the set of square-free integers under the assumption that there is
a δ > 0 depending on d such that for any prime p and for any generating set
A ⊂ SLd(Z/pZ), we have

|A.A.A| ≥ min{|A|1+δ, SLd(Z/pZ)}.

(1)

Here, and everywhere in this paper we write A.B for the set of all products gh
where g ∈ A and h ∈ B. Helfgott proved (1) ﬁrst for d = 2 [16, Key Proposition]
and later for d = 3 [17, Main Theorem]. Very recently Breuillard, Green and
Tao; and Pyber and Szab´o obtained this result in great generality, in particular
for arbitrary d. For further details we refer to the papers [9] and [24]. Therefore
combining the result of [9] or [24] with [28], we now have unconditionally the
following

Theorem A (Breuillard-Green-Tao;Pyber-Szab´o;Varj´u). Let S ⊂ SLd(Z) be
ﬁnite and symmetric. Assume that S generates a subgroup G < SLd(Z) which
is Zariski dense in SLd.

Then there is an integer q0 such that G(SLd(Z/qZ), πq(S)) form a family of

expanders when S is ﬁxed and q ranges over square-free integers prime to q0.

We are going to use the above theorem as a black box in our proof as well as
the following result. Consider a group G < SLd(R). We say that it is strongly
irreducible, if any subspace of Rd which is invariant under some ﬁnite index
subgroup of G is either of dimension 0 or d. We say that G is proximal if there
is an element g ∈ G with a unique eigenvalue of maximal modulus, and this
eigenvalue is of multiplicity one. If G < SLd(Z), then we can study its action
on the torus Rd/Zd. Bourgain, Furman, Lindenstrauss and Moses [3] proved a
strong quantitative estimate about the equidistribution of orbits of this action.

Theorem B (Bourgain, Furman, Lindenstrauss, Moses). Let G < SLd(Z) be
strongly irreducible and proximal, and let ν be a probability measure supported
on a ﬁnite set of generators of G.

Then for any 0 < λ < λ1(ν) there is a constant C = C(ν, λ) so that if for

some a ∈ Rd/Zd and b ∈ Zd\{0}, we have

e(hga, bi)dν(l)(g) > t > 0, with l > C log(2kbk/t),

Zg

then a admits a rational approximation

ka − p/qk < e−λl with |q| < (2kbk/t)C.

2

Here ν(l) denotes the l-fold convolution of the measure ν, and e(x) is the

usual shorthand for the function e2πix.

We point out that our argument is independent of the papers [5]–[6], hence
we give an alternative proof for the case when the moduli q = pm are the powers
of a ﬁxed prime. We also remark that in a subsequent paper of Salehi Golseﬁdy
and the second author [25], Theorem A will be generalized to the case when
G is not Zariski dense, but the connected component of its Zariski closure is
perfect. The only diﬃculty which prevents us from relaxing the requirement of
Zariski density in Theorem 1 is that the adjoint representation, for which we
apply Theorem B, is neither irreducible nor proximal in general. It is an open
problem if the Cayley graphs of SLn(Z/qZ) form an expander family when
the generators are arbitrary, not necessarily the projections of a ﬁxed subset of
SLn(Z). A partial result in this direction is given in [8]. Expanding properties
of groups of Lie type with respect to random generators are studied in [10]–[11].

2 Notation and outline of the proof

We introduce some notation that will be used throughout the paper. We use
Vinogradov’s notation x ≪ y as a shorthand for |x| < Cy with some constant
C. Let G be a discrete group. The unit element of any multiplicatively written
group is denoted by 1. For given subsets A and B, we denote their product-set
by

A.B = {gh g ∈ A, h ∈ B},

A for
while the k-fold iterated product-set of A is denoted by
A.
the set of inverses of all elements of A. We say that A is symmetric if A =
e
The number of elements of a set A is denoted by |A|. The index of a subgroup
e
H of G is denoted by [G : H]. Occasionally (especially when a ring structure is
present) we write groups additively, then we write

k A. We write

Q

A + B = {g + h g ∈ A, h ∈ B}

for the sum-set of A and B,
the unit element.

P

k A for the k-fold iterated sum-set of A and 0 for

If µ and ν are complex valued functions on G, we deﬁne their convolution

by

(µ ∗ ν)(g) =

µ(gh−1)ν(h),

Xh∈G

and we deﬁne

µ by the formula

e

µ(g) = µ(g−1).

We write µ(k) for the k-fold convolution of µ with itself. As measures and
functions are essentially the same on discrete sets, we use these notions inter-
changeably, we will also use the notation

e

µ(A) =

µ(g).

Xg∈A

3

A probability measure is a nonnegative measure with total mass 1. Finally, the
normalized counting measure on a ﬁnite set A is the probability measure

χA(B) =

|A ∩ B|
|A|

.

We write Γ = SLd(Z) and denote by Γq the kernel of πq : SLd(Z) →

SLd(Z/qZ)

The proof of Theorem 1 follows the same lines as in any of the papers [4]–
[7], [28]. This approach goes back to Sarnak and Xue [26]; and Bourgain and
Gamburd [4]. The new ingredient is the following

Proposition 2. Let S ⊂ Γ be symmetric, and assume that it generates a group
G which is Zariski-dense in SLd. Then for any ε > 0 there is a δ > 0 such that
the following hold. If A ⊂ Γ is symmetric and Q and l are integers satisfying

χ(l)
S (A) > Q−δ,

l > δ−1 log Q and |πQ(A)| < |Γ/ΓQ|1−ε,

(2)

then |A.A.A| > |A|1+δ.

For the reader’s convenience we include an outline how Proposition 2 implies
Theorem 1. More details can be found in any of the papers [4]–[7], [28], in
particular see sections 3.1 and 5 in [28]. One ingredient is [28, Lemma 15]
that we recall now, because it will be also used later. It is based on the non-
commutative version of the Balog–Szemer´edi–Gowers theorem, and is essentially
contained in [4].

Lemma C (Bourgain, Gamburd). Let µ and ν be two probability measures on
an arbitrary group G and let K > 2 be a number. If

kµ ∗ νk2 >

2 kνk1/2

2

kµk1/2
K

then there is a symmetric set S ⊂ G with

1
K Rkµk2
2

≪ |S| ≪

K R
kµk2
2

,

|

3 S| ≪ K R|S|

and

Q
µ ∗ µ) (g) ≫
(
min
g∈S

1
K R|S|

,

where R and the implied constants are absolute.

e

Proof of Theorem 1. First we note that by the Tits alternative [27, Theorem 3],
there is a free subgroup G′ < G that is Zariski dense in SLd. In light of [19,
Claim 11.19], it is enough to prove the theorem for any set of generators of G′,
in particular we can assume that S generates a free group.

4

Denote by T = Tq the convolution operator by χπq(S) in the regular repre-
sentation of Γ/Γq. I.e. we write T (µ) = χπq(S) ∗ µ for µ ∈ l2(Γ/Γq). We will
show that there are constants c < 1 and C ≥ 1 independent of q such that T
has at most C eigenvalues larger than c. If µ ∈ l2(Γ/Γq) is constant on cosets of
G/(G ∩ Γq), then T (µ) = µ, hence [Γ/Γq : G/(G ∩ Γq )] < C. Consider Γ/Γq1···qk
for such relatively prime integers qi for which [Γ/Γqi : G/(G ∩ Γqi )] > 1. Our
claim implies k < C, so if q0 is the product of a maximal family of such qi,
then πq(S) indeed generates Γ/Γq when q is prime to q0. Moreover, consider
0(G/(G ∩ Γq)) ⊂ l2(Γ/Γq), i.e. the space of functions supported
the subspace l2
on G/(G ∩ Γq) with integral 0. This space is invariant for T and by a result of
Dodziuk [13]; Alon [1]; and Alon and Milman [2] (see also [19, Theorem 2.4])
G(G/(G ∩ Γq), πq(S)) is a family of expanders if and only if we have λ < c < 1
0(G/(G ∩ Γq)) ⊂ l2(Γ/Γq) for some constant c in-
for all eigenvalues of T on l2
dependent of q. This follow from our claim, since all eigenvalues of Tq1 is an
eigenvalue of Tq2 when q1|q2, and the second eigenvalue of a connected graph is
less than 1.

Consider an eigenvalue λ of T , and let µ be a corresponding eigenfunction.
Consider the irreducible representations of Γ/Γq; these are subspaces of l2(Γ/Γq)
invariant under T . We can assume that the irreducible representation ρ that
contains µ is faithful, otherwise we can consider the quotient by the kernel, and
we can replace q by a smaller integer. By [5, Lemma 7.1] any faithful represen-
tation of SL2(Z/qZ) is of dimension at least q/3. Considering the restriction
of a faithful representation of Γ/Γq to an appropriate subgroup isomorphic to
SL2(Z/qZ), we can get the same bound. This in turn implies that the multiplic-
ity of λ in T is at least q/3, since the regular representation l2(Γ/Γq) contains
dim(ρ) irreducible components isomorphic to ρ.

Using this bound for the multiplicity, we can bound λ(2l) by computing the

trace of T 2l in the standard basis:

λ2l ≤

3
q

Tr(T 2l) =

3
q

|Γ/Γq|kπq[χ(l)

S ]k2
2,

where k · k2 denotes the l2 norm over the ﬁnite set Γ/Γq. This proves the
theorem, if we can show that

kπq[χ(l)

S ]k2 ≪ |Γ/Γq|−1/2+1/10d2

for some l ≪ log q. For this, we ﬁrst note that there is an integer l0 ≥ c0 log q
S is less then
(if q is large enough) such that all entries of all elements of
q. Then for g ∈
S, πq(g) = 1 implies g = 1. By Kesten’s bound [20] we get

2l0

Q

2l0

Q

πq[χ(2l0)
S

](1) ≤

4|S| − 4

(cid:18)

|S|2 (cid:19)

l0

.

(3)

This in turn implies

kπq[χ(2l0)
S

]k2 ≪ |Γ/Γq|ε

5

for some ε > 0 depending on c0 and |S|. Next we claim that there is a δ =
δ(ε) > 0 such that if

kπq[χ(2l)

S ]k2 > |Γ/Γq|−1/2+1/10d2

,

with l > δ−1 log q then

kπq[χ(4l)

S ]k2 < kπq[χ(2l)

S ]k1+δ

2

.

(4)

Applying this repeatedly we can get the theorem.

Assume to the contrary that (4) does not hold. Then using Lemma C, we

get that there is a symmetric set A ⊂ Γ with

χ(4l)
S (A) > q−δ2

and |πq(A)| < |Γ/Γq|1−1/10d2

and |A.A.A| < |A|1+δ2 , where we can make δ2 arbitrarily small if the δ for which
(4) does not hold is small enough. This contradicts to Proposition 2.

The rest of the paper is devoted to the proof of Proposition 2. From now on
S, A, Q, l, and ε will be ﬁxed and we assume that they satisfy the hypothesis of
the proposition. We also assume that δ is suﬃciently small, and it will depend
on S and ε. We aim to prove that

|πQ(A.A . . . A)| ≥ |Γ/ΓQ|1−ε/2,

where the number of factors in the product set A.A . . . A is bounded by a con-
stant depending on S and ε. This proves the proposition, since by [16, Lemma
2.2] we have

|

l A| <

Q

|A.A.A|
|A|

(cid:16)

l−2

|A|.

(cid:17)

(5)

There are some key properties of the groups Γ/ΓQ that we will use in several
places in the paper. These were also exploited in the papers [4], [5], [12] and [14].
For on integer q, denote by sld(Z/qZ) the d× d matrices with trace 0 and entries
in Z/qZ, and we write [u, v] = uv − vu for the Lie-bracket of u, v ∈ sld(Z/qZ).
For g ∈ Γ and integers q1|q2, write

Ψq2
q1 (g) = πq2/q1 (cid:18)

g − 1

q1 (cid:19)

.

It is an easy calculation to check that if q2|q2

1, then

Ψq2

q1 : Γq1 /Γq2 → sld(Z/(q2/q1)Z)

is a bijection and satisﬁes the following identities:

q1(xy) = Ψq2
Ψq2
q1 (gxg−1) = πq2/q1 (g)Ψq2

q1(x) + Ψq2
q1(y),
q1 (x)πq2/q1 (g−1),

Ψq2

(6)

(7)

6

for integers q1|q2|q2

1, x, y ∈ Γq1 and g ∈ Γ, furthermore

Ψq1q2q3
q1q2

(xyx−1y−1) = [Ψq1q3

q1

(x), Ψq2q3

q2

(y)],

(8)

for integers q1, q2, q3 with q3|q1 and q3|q2 and for x ∈ Γq1 and y ∈ Γq2 .

We introduce some further notation that will be used henceforth. Write

Q =

pmp

Yp|Q

for the factorization of Q. If q|Q and p|q is a prime, we write

Ep(q) = max
m:pm|q

m
mp

and w(q) =

mp log p.

Xp|q

Intuitively, w(q) measures, ”how large piece” of Q we can recover from q by
taking a suﬃciently high power of it. Finally if a is an integer, or more generally
a vector or matrix with integral entries, then we write qka if q|a and pq ∤ a for
any prime p|q.

3 Primes with small exponents

In this section we prove Proposition 2 in the case, when the exponents of the
prime factors of Q are bounded. Set

Qs =

p,

Yp|Q:mp≤L

where L is an integer whose value will be set later depending on ε, S and Q, but
it can be bounded by a constant depending on ε and S only. We prove

Proposition 3. Let S ⊂ Γ be symmetric, and assume that it generates a group
G which is Zariski-dense in SLd. Then for any ε1 > 0 there is a δ1 > 0 such
that the following hold. If A ⊂ Γ is symmetric and Q and l are suﬃciently large
integers satisfying

χ(l)
S (A) > Q−δ1

and l > δ−1

1

log Q

then there is an integer q0 < Qε1 such that

holds for any integer L.

C(d,L) A).ΓQL

s

⊃ ΓqL

0

(
Q

In this section we assume that any prime divisor of Qs is larger than a
suﬃciently large constant. The general case follow from this, if we make q0
bigger. This proposition can be quite easily deduced from Theorem A, but we
also need two Lemmata about the groups Γ/Γp2.

7

Lemma 4. Let p be a prime, ψ : Γ/Γp → Γ/Γp2 be any function such that
πp ◦ ψ = Id. Choose two elements x, y ∈ Γ/Γp at random independently with
uniform distribution. Then the probability of ψ(xy) = ψ(x)ψ(y) is less than p−c
for some absolute constant c > 0.

Proof. Assume that the Lemma fails for some c > 0. We will get a contradiction
if c is small enough. Denote by ν the push-forward of χΓ/Γp by ψ. Then
ν ∗ ν(supp ν) ≥ p−c. Hence

kν ∗ νk2 > p−c|Γ/Γp|−1/2 = p−ckνk2.

By Lemma C, there is a symmetric S ⊂ Γ/Γp2 such that |S| < pRc|Γ/Γp|,
ν ∗ ν(S) > p−Rc and |S.S.S| < pRc|S|. Since πp(
ν ∗ ν) is the normalized counting
measure on Γ/Γp, we get |πp(S)| > p−Rc|Γ/Γp|. Any nontrivial representation
e
of Γ/Γp is of dimension at least p/3, hence by a theorem of Gowers (see also [23,
Corollary 1]) we have πp(S.S.S) = Γ/Γp. Since there is no subgroup of Γ/Γp2
which is isomorphic to Γ/Γp, there is an element x0 ∈ (
9 S) ∩ Γp\Γp2. The
stabilizer of Ψp2
p (x0) in Γ/Γp acting by conjugation on sld(Z/pZ) is a proper
subgroup, hence is of index at least p/3. This shows using (7) that

Q

e

|(

15 S) ∩ Γp| ≥ |{gx0g−1 : g ∈ S.S.S}| > p/3

Q

and |
contradicts to |S.S.S| < pRc|S| and |S| < pRc|Γ/Γp|.

18 S| > p|Γ/Γp|/3.

Q

If c is suﬃciently small, then in light of (5), this

Some ideas of the proof of the following lemma is taken from [12].

Lemma 5. Let p be a prime which is larger than a constant depending on d,
and let x ∈ sld(Z/pZ) be nonzero. Then

100d2{gxg−1, −gxg−1 : g ∈ Γ/Γp} = sld(Z/pZ).

P

Proof. In this proof we use some special notation that we do not need elsewhere.
We write Fp = Z/pZ. If x is a d × d matrix, we write x(i, j) for its (i, j)’th
entry, and we write diag(x) for the vector formed from the diagonal elements of
x. If α1, . . . αd ∈ Fp, then we write diag(α1, . . . , αd) for diagonal d × d matrix
containing α1, . . . , αd in the diagonal. We write

{. . .} = {gxg−1, −gxg−1 : g ∈ Γ/Γp}

k{. . .} is closed under conjugation by elements of Γ/Γp for any k.
Note that
Finally, we write Ei,j for the matrix whose (i, j)’th entry is 1 and the rest is 0.
Note that

P

{Ei,j : i 6= j} ∪ {Ei,i − Ei+1,i+1 : 1 ≤ i < d}

is a basis for sld(Fp). Replacing x by a conjugate if necessary, we can assume
that x(1, 2) 6= 0.
We show that

100{. . .} ⊃ Fp · E1,2.

P

8

Let

x1 = g1xg−1

1 − g−1

1 xg1 ∈

2{. . .},

for g1 = diag(λ−d+1, λ, λ, . . . , λ) with any λd 6= ±1. Then x1(1, 2) 6= 1 and
x(i, j) = 0 if i 6= 1 or j 6= 1 or i = j = 1. Next, take

P

x2 = g2x1g−1

2 + x1 ∈

4{. . .},

where g2 = diag(−1, −1, 1, 1, . . . , 1). Then x2 = a1E1,2 + a2E2,1 with a1 6= 0.
Choose elements λ3, λ4, λ5 ∈ Fp such that λ−2
5 6=
0. Deﬁne g3, g4, g5 by gi = diag(λi, λ−1

P
4 +λ−2
3 +λ−2
, 1, 1 . . . , 1) and set

5 = 0 but λ2

3+λ2

4+λ2

x3 = g3x2g−1

3 + g4x2g−1

i
4 + g5x2g−1

5 ∈

12{. . .}.

P

Then x3 = a3E1,2 for some a3 ∈ E1,2. Now consider an arbitrary a ∈ Fp and
let λ6, λ7, λ8 ∈ Fp be such that λ2

8 = a/a3. Observe that

6 + λ2

aE1,2 = g6x3g−1

6 + g7x3g−1

36{. . .},

7 + λ2
7 + g8x3g−1

8 ∈

where gi = diag(λi, λ−1

i

, 1, 1 . . . , 1), which we wanted to show.

P

Notice that Ei,j are conjugate to one another for i 6= j, hence we have also

100{. . .} ⊃ Fp · Ei,j,

for i 6= j. Finally note that for any 1 ≤ i < d and λ ∈ Fp, there is g ∈
such that diag(g) = diag(λEi,i − λEi+1,i+1). For example

P

100{. . .}

P

diag((1 − E2,1)E1,2(1 − E2,1)−1) = diag(E1,1 − E2,2).

This ﬁnishes the proof, since

{Ei,j : i 6= j} ∪ {Ei,i − Ei+1,i+1 : 1 ≤ i < d}

is a basis for sld(Fp).

Proof of Proposition 3. As in the proof of Theorem 1 we consider the convolu-
tion operator T (µ) = χπQs (S) ∗ µ on l2(Γ/ΓQs). As we mentioned there, the
expander property of the graphs G(Γ/ΓQs, πQs (S)) is equivalent to the existence
of a constant c > 0 such that the second largest eigenvalue of T is less than c.
Then by Theorem A, if l is a large constant multiple of log Q (i.e. if δ1 is small
enough), we have

kχ(l)

πQs (S) − χΓ/ΓQs k2 < |Γ/ΓQs|−1,

whence

χ(l)
S (gΓQs) < 2|Γ/ΓQs|−1
for any g ∈ Γ. This implies |πQs (A)| > |Γ/ΓQs|Q−δ1/2.

Write Qs = p1 · · · pn for the factorization of Qs. One can show (see [7,
Lemma 5.2]) that there is a set A′ ⊂ A such that for any g ∈ A′ and for any
0 ≤ i < n we have

|{x ∈ Γ/Γpi+1| ∃h ∈ A′

: πp1···pi (h) = πp1···pi(g) and πpi+1(h) = x}| = Ki+1,

9

where Ki is a sequence of integers satisfying

This means that

n

n

|A′| =

Ki ≥ (

(2 log pi)−1)|A|.

Yi=1

Yi=1

q0 :=

pi < Q6δ1

Y
i:Ki<3|Γ/Γpi |/p1/3

i

(if Q is large enough). Since the multiplicity of an irreducible representation of
Γ/Γp is at least p/3 (much better bounds are known in fact, see [18]) we get
that

A.A.A.ΓQs ⊃ A′.A′.A′.ΓQs ⊃ Γq0 .
This follows from a theorem of Gowers (see also [23, Corollary 1]) which implies
that B1.B2.B3 = Γ/Γp if B1, B2, B3 ⊂ Γ/Γp, and |Bi| > 3|Γ/Γp|/p1/3
for each
i. For more details see the argument on page 26 in [28].

i

Write Q′

s = Qs/q0. The next step is to show that

for a not too large integer q′
and

C(d) A).ΓQ′

s

2 ⊃ Γq′

0

2

(
Q

0. Let ψ : Γ/ΓQ′

s → Γ be a map such that πQ′

s ◦ψ = Id

ψ(Γ/ΓQ′
We choose two elements x, y ∈ Γ/ΓQ′
the uniform distribution. By Lemma 4, we have

s) ⊂ A.A.A.
s independently at random according to

E(

log p) <

p−c log p < ε1 log Q/2,

p|Q′

s:πp2 (ψ(x)ψ(y))=πp2 (ψ(xy))

X

Xp|Q′

s

(if Q is large enough) where E denotes expectation. Then there is an integer
0 < Qε1/2 and there are elements x, y ∈ Γ/ΓQ′
q′
s such that πp2 (ψ(x)ψ(y)) 6=
πp2 (ψ(xy)) for p|Q′
0 and let

s/q′

s/q′

s = Q′
0. Write Q′′
s )2
z = Ψ(Q′′
Q′′
s

(ψ(x)ψ(y)ψ(xy)−1).

Then πp(z) ∈ sld(Z/pZ) is nonzero for every prime p|Q′′
Lemma 5 shows that

s . Using (6) and (7),

(
Q

C(d) A).Γ(Q′′

s )2 ⊃ (

100d2{g(ψ(x)ψ(y)ψ(xy)−1)g−1 : g ∈ A}).Γ(Q′′

s .
s )2 = ΓQ′′

It follows from [12, Lemma 3.1 and Lemma 3.2] (see also [14]) that if A1, A2 ⊂ Γ
are sets with A1.Γpi+k = Γpi and A2.Γpj+k = Γpj , then we have

Q

(
Q

2{a1a2a−1

1 a−1
2
Note that if a1 ∈ A1 and a2 ∈ A2, then πpi+j+k (a1a2a−1
2 ) depends only on
πpi+k (a1) and on πpj+k (a2). This implies that if B1, B2 ⊂ Γ are symmetric and
B1.Γ(Q′′

: a1 ∈ A1, a2 ∈ A2}).Γpi+j+k = Γpi+j .

1 a−1

s )j+1 = Γ(Q′′

s )2 = ΓQ′′

4 B1.B2).Γ(Q′′
Iterating this we can get the proposition.

s and B2.Γ(Q′′
(
Q

s )j for some j ≥ 1 then
s )j+1 .

s )j+2 ⊃ Γ(Q′′

10

4 Primes with large exponents

In this section we prove Proposition 2 in the case, when the exponents of the
prime factors of Q are all greater than some ﬁxed constant. Set

Ql =

pmp ,

Yp|Q:mp>L

where L is an integer whose value will be set later depending on ε, S and Q, but
it can be bounded by a constant depending on ε and S only. We prove

Proposition 6. Let S ⊂ Γ be symmetric, and assume that it generates a group
G which is Zariski-dense in SLd. Then for any ε2 > 0 and for 1 > c2 > c1 > 0
there is a δ2 > 0 such that the following hold. Let A ⊂ Γ be symmetric and let
Q and l be integers satisfying

χ(l)
S (A) > Q−δ2

and l > δ−1

2

log Q.

Assume that there is an element x0 ∈ A with x0 ∈ ΓQ′ for some Q′|Q and
there is an integer q|Ql with qk(x0 − 1), c1 < Ep(q) < c2 for p|q, and w(q) >
w(Ql) − c2 log Q.

Then

|πQl [(

C(S,c1) A) ∩ ΓQ′]| > Q−ε2−2c2d2
Theorem B, as it is stated, is only useful to estimate Fourier coeﬃcients
close to the origin, i.e. those with kbk < Q1/C. However it implies the following
reﬁned version of itself:

Qd2−1
l

Q

.

Lemma 7. Let S ⊂ Γ be symmetric and assume that it generates a group G < Γ
which acts a proximally and strongly irreducibly on Rd. Assume further that
any ﬁnite index subgroup of G generates the same R-subalgebra of M atd(R) as
G.

Then there is a constant c0 depending only on S such that for any a, b ∈ Zd

we have

e(h

ga
q

Z

, bi)dχ(l)

S (g) ≪ (q/lcm(q, b))−c0,

if a is prime to q and l > C log q for some suﬃciently large constant C.

Proof. We assume without loss of generality that b is prime to q. Denote by R
the R-subalgebra of M atd(R) generated by S. Since R is generated by integral
matrices, Λ = M atd(Z) ∩ R is a lattice in R. Denote by R∗ the dual space of R
and by Λ∗ the dual lattice, i.e. the set of functionals that take integral values
on Λ. For g ∈ R and ϕ ∈ R∗, denote by (g, ϕ) the pairing between them.

For an element g ∈ R write lg and rg for the left and right multiplications

by g in R. Let

S′ = {lg, rg|g ∈ S} ⊂ SL(Λ),

11

where SL(Λ) stands for those linear transformations of R with determinant 1
that preserves Λ. Denote by G′ the subgroup of SL(R) generated by S′.
If
γ = lg1 . . . lgk rh1 . . . rhm is a typical element of G′ and h ∈ R, then we write

γ.h = g1 · · · gkhhm · · · h1.

We study the action of G′ on R. First we show that the action is irreducible.
Assume that V is an invariant subspace, i.e.
invariant under left and right
multiplications by elements of G. By the very deﬁnition, this means that V is an
ideal of the algebra R. Since Rd is a simple R module, i.e. there is no subspace
of Rd invariant under all elements of R, by Wedderburn’s theorem (see Lang [21,
Corollary XVII.3.5]), R is isomorphic to the endomorphism ring of a vectorspace
over a division algebra. Therefore R is simple (see Lang [21, Theorem XVII.5.5]),
and V is either {0} or R. Hence the action of G′ is irreducible. Now we show
that it is actually strongly irreducible. Note that G′ is naturally isomorphic to
the direct product G × G. Then for any ﬁnite index subgroup H ′ < G′ there is
a ﬁnite index subgroup H < G such that H × H is contained in H ′ under the
above isomorphism. Since H generates the same R-algebra R as G, the same
proof shows that the action of H ′ is irreducible, too.

Next we show that G′ acts proximally. Let g ∈ G be an element which
is proximal on Rd, and denote by λ the top eigenvalue, and by v and uT the
corresponding right and left eigenvectors with gv = λv and uT g = λuT . Now
consider the element γ = lgrg ∈ G′. It is easy to see that on M atd(R) it is
proximal, and vuT is an eigenvector corresponding to the top eigenvalue λ2. We
still need to show that vuT is in the algebra R. For this, note that the rows of
λ−kgk tend to scalar multiples of uT , and the columns tend to scalar multiples
of v. Hence limn→∞ λ−kgk ∈ R is a scalar multiple of vuT proving the claim.

This shows that we can apply Theorem B for the action of G′ on R and for
the measure ν = χS′ . We actually use it for G′ acting on R∗. Denote by g∗ the
adjoint of an element g ∈ G′ acting on R∗. We have

e((γ.1,

Z

ϕ
q

))dχ(m)

S′ (γ) =

Z

e((1, γ∗.

ϕ
q

))dχ(m)

S′ (γ) ≪ q−c0,

where 1 is the unit element of R, and ϕ ∈ Λ∗ is any functional prime to q,
i.e. ϕ/p /∈ Λ∗ for any prime p|q. By Theorem B, the failure of this inequality
would imply a good rational approximation of ϕ/q with denominator less than
q, a contradiction. By induction it is easy to show that the push-forward of
the measure χ(m)
S . We deﬁne the functional
ϕ ∈ Λ∗ by (g, ϕ) = hga, bi, where a and b are the same as in the statement of
the lemma. Since a ad b are prime to q, so is ϕ. Then we get

S′ under the map γ 7→ γ.1 is χ(m)

e((γ.1,

Z

ϕ
q

))dχ(m)

S′ (γ) =

e(h

ga
q

Z

, bi)dχ(m)

S (g)

proving the lemma.

12

Corollary 8. Let S ⊂ Γ be symmetric, and assume that it generates a group
G which is Zariski-dense in SLd. Then for any ε > 0 there is a δ > 0 such
that the following hold. Let A ⊂ Γ be symmetric and let Q and l be integers
satisfying

χ(l)
S (A) > Q−δ

and l > δ−1 log Q.

Then for any integer q|Q and for any v0 ∈ sld(Z/qZ) such that p ∤ v0 for

any prime p|q, we have

|πq[

C(S){gv0g−1 : g ∈ A}]| > Q−εqd2−1.

P

Proof. We apply Lemma 7 for the adjoint action of G on the Lie-algebra sld(R),
i.e. g ∈ G acts by x 7→ gxg−1. Denote by ν the push-forward of χ(l)
S via the
map g 7→ πq(gv0g−1). Then Lemma 7 gives the following bound for the Fourier
coeﬃcients of ν:

ν(b) ≪ (q/lcm(q, b))−c0.
Denote by ν[C] the C-fold additive convolution of ν with itself. Then there is a
b
constant C = C(S) such that

(ν[C])

(b) ≪ (q/lcm(q, b))−d2

.

By Parseval

b

kν[C]k2

2 ≪ q−d2+1

qd2−1
0

· q−2d2

0 ≪ q−d2+1.

Xq0|q

Let now µ be the push-forward of χ(l)

S |A (the normalized restriction of χ(l)
S
to A) via the map g 7→ πq(gv0g−1). Then µ(x) < Qδν(x) and hence µ[C](x) <
QCδν[C] for any x ∈ sld(Z/qZ). The above bound for ν gives

Since

kµ[C]k2

2 ≪ QCδq−d2+1.

πq[

C(S){gv0g−1 : g ∈ A}]

P
is the support of µ[C], the claim follows by Cauchy-Schwartz.
Lemma 9. Let X ⊂ sld(Z/qZ) be a set, and assume that |X| > qd2−1/K for
some K > 2.
Then

d(d−1)/2[X − X, X − X]| ≫ qd2−1/K 3d(d−1).
Proof. Throughout the proof we assume that 2 ∤ q, the general case requires
trivial modiﬁcations only. Let p > 2 be a prime and for v ∈ sl2(Z) write

P

|

Am(v) = {(u1, u2) ∈ [sl2(Z/pmZ)]2|πpm (v) = [u1, u2]}.

First we show that if pkkv, then

|Am(v)| = p3m+k + p3m+k−1 − p3m−1 − p3m−2
|Am(0)| = p4m + p4m−1 + p4m−2 − p3m−1 − p3m−2.

if k < m, and

13

This immediately implies the lemma for d = 2 even in a stronger form. We will
deduce the general case from this in the second half of the proof.

Assume that we have

(9)

(10)

πpm ([u1, u2]) = πpm (v)

for some u1, u2, v ∈ sl2(Z). If plku1, then we must have pl|v and

πpm−l ([u1/pl, u2]) = πpm−l (v/pl).

Moreover (10) is in fact equivalent to (9), hence we have

|Am(v) ∩ {(u1, u2) ∈ [sl2(Z/pmZ)]2 : plku1}|
= p3l|Am−l(v/pl) ∩ {(u1, u2) ∈ [sl2(Z/pm−lZ)]2 : p ∤ u1}|.

For this reason we ﬁrst concentrate on

|Am(v) ∩ {(u1, u2) ∈ [sl2(Z/pmZ)]2 : p ∤ u1}|.

With the notation in the proof of Lemma 5, we write

v = a1E1,1 − a1E2,2 + a2E1,2 + a3E2,1,
u1 = x1E1,1 − x1E2,2 + x2E1,2 + x3E2,1
u2 = y1E1,1 − y1E2,2 + y2E1,2 + y3E2,1.

and

Then we are looking for the number of solutions of the system of equations

x2y3 − x3y2 = a1
2x1y2 − 2x2y1 = a2
2x3y1 − 2x1y3 = a3

(11)

(12)
(13)

in x1, x2, x3, y1, y2, y3 ∈ Z/pmZ with p ∤ (x1, x2, x3). Adding 2x1 times (11) and
x3 times (12) to x2 times (13), we get

2x1a1 + x3a2 + x2a3 = 0.

(14)

On the other hand if (14) holds for some ﬁxed p ∤ (x1, x2, x3), then we always
have pm solutions in (y1, y2, y3). Say if p ∤ x1, the solutions are y1 = t, y2 = (a2+
2x2t)/2x1 and y3 = (2x3t − a3)/2x1 for t ∈ Z/pmZ. A similar direct calculation
shows that (14) has p2m+k solutions in x1, x2, x3, recall that pkk(a1, a2, a3). Out
of these solutions, (p2 − 1)p2m−2+k satisﬁes p ∤ (x1, x2, x3) when k < m, and
(p3 − 1)p3m−3 when m = k. Therefore when l ≤ k < m, we have

|Am(v) ∩ {(u1, u2) ∈ [sl2(Z/pmZ)]2 : plku1}| = p3m+k−l − p3m−2+k−l,

and the claim follows by summing over 0 ≤ l ≤ k.

Now we show how to deduce the Lemma from the claim. For 1 ≤ i < j ≤ d,
denote by hi,j ⊂ sld(Z/qZ) the Lie-subalgebra spanned by Ei,i − Ej,j , Ei,j and

14

Ej,i. By the pigeon hole principle, for each i, j there is a coset a + hi,j such
that |X ∩ (a + hi,j)| > q3/K, hence |(X − X) ∩ (a + hi,j)| > q3/K. Write
Y = (X − X) ∩ hi,j, and for q0|q let

Yq0 = {v ∈ [Y, Y ] : q0|v but q0p ∤ v for p|q prime}.

Since

we have

p + 1
p

≪ log q0,

Yp|q0 prime

q6/K 2 < |Y |2 < C

log(q0)q3q0|Yq0 |

Xq0

for some constant C by the above claim and the Chinese Remainder Theorem.
Clearly |Yq0 | < (q/q0)3, hence

C

Xq0>C ′K 2 log K

log(q0)q3q0|Yq0 | < q6/2K 2

for some constant C′. This gives

q6/2K 2 < C

log(q0)q3q0|Yq0 |

Xq0<C ′K 2 log K

from where we get

[Y, Y ] ≫

q3
K 4 log2 K

.

Since sld(Z/qZ) = h1,2 + . . . + hd−1,d, the lemma follows.

Proof of Proposition 6. Recall the identities (6)–(8). Apply Corollary 8 for
v0 := Ψq2

q (x0), and write

B0 :=

C {gx0g−1 : g ∈ A},

where C is the constant from the corollary. Then B0 ⊂ (
|πq2 (B0)| > Q−εqd2−1. Deﬁne recursively

Q

Q

3C A) ∩ ΓqQ′ and

Bi =

d(d−1)/2{xyx−1y−1 : x ∈ B0.

B0, y ∈ Bi−1.

Bi−1}.

Then Bi ⊂ Γqi+1Q′ and we get

Q

e

e

|πqi+2 (Bi)| > Q−(3d(d−1))iεqd2−1,

if we use Lemma 9 inductively. Note that

B0.B1 . . . B⌈1/c1⌉ ⊂ (

C(S,c1) A) ∩ ΓQ′

Q

15

and

|πq⌈1/c1⌉ (B0.B1 . . . B⌈1/c1⌉)| > (

Yi

Q−(2d(d−1))iε)|Γq/Γq⌈1/c1⌉ |.

The assumptions on q imply

|πQl (B0.B1 . . . B⌈1/c1⌉)| > (

Yi

> (

Yi

Q−(2d(d−1))iε)|(ΓQl Γq⌈1/c1⌉ )/ΓQl|−1|Γq/ΓQl|

Q−(2d(d−1))iε)Q−2c2d2

Qd2−1
l

and this proves the proposition if we made the choice ε = ε2/
1))i.

i≤⌈1/c1⌉(2d(d −

P

5 Proof of Proposition 2

Let ε, Q, l, and A be as in the proposition. Similarly to the proof of Theorem 1
(see (3)) we can show that there is a positive constant c3 > 0 depending on S,
such that χ(l)
S (Γq) < q−c3 for every q|Q. In the course of the proof we will use
several parameters ε1, ε2, c1, c2, L, and L′ that depend on each other and on S, ε
and Q in a complicated way. We emphasize the crucial property that although
the parameters depend on Q, they can be bounded by constants depending
only on S and ε. We give now the deﬁnition of the parameters, but the reader
may want to skip to the next paragraph and refer to the deﬁnitions when the
parameters are used. First we deﬁne a sequence for each parameter recursively.
Set L(0) = 1, and once L(i) is deﬁned for some i ≥ 0, we proceed as follows:
Let ε(i+1)
< ε/8d2 in such a way that Proposition 3
1
holds with δ1 = 2c(i+1)
= (c(i+1)
)2c3/d2, L(i+1) =
2
⌈1/c(i+1)
1

= ε/4L(i)d2 and pick c(i+1)
d2 and ε(i+1)

. Now set c(i+1)

⌉. Now if

2

2

1

1

pmp < Qε/4d2

Y
p|Q:L(i+1)>mp>L(i)

then we stop and set ε1 = ε(i+1)
, c1 = c(i+1)
, L = L(i+1),
1
and L′ = L(i). Otherwise we continue with computing the next iterate of all
parameters. Note that this process always ends in at most 4d2/ε steps, so the
constants are bounded independently of Q. We also assume that δ is suﬃciently
small and Q is suﬃciently large depending on all these parameters. Recall that

, ε2 = ε/4, c2 = c(i+1)

2

1

Qs =

p and Ql =

pmp ,

Yp|Q:mp≤L

Yp|Q:mp>L

First choose an integer q1|Ql such that c1 < Ep(q1) < 2c1, which is possible,

since L > c−1

1 , and set A1 = (A.A) ∩ Γq1 . If δ is suﬃciently small, we have

S (A1) > q−d2
χ(l)

1 > Q−2c1d2

.

16

Next, we take an element g1 ∈ A1 such that g1 /∈ Γq for any q > Qc2
2. This
is possible, since χ(l)
S (Γq) < q−c3 and the number of q’s we need to consider
is at most Qc2
2c3 (if Q is large enough) and we chose our parameters in such a
way that 2c1d2 = 2c2
2c3. This shows that there is an integer q|Ql with w(q) >
w(Ql) − c2 log Q and c1 < Ep(q) < c2 for p|q, and qk(g1 − 1). This element g1
will be used in the construction of x0 to be used when we apply Proposition 6
below.

Before that, similarly as above, we choose an integer q2|Ql such that c2 <
. We

Ep(q2) < 2c2 and set A2 = (A.A) ∩ Γq2 . Note that χ(l)
apply Proposition 3 for the set A2, and we get that

S (A2) > Q−2c2d2

for some q0 < Qε1. This implies

C(d,L) A2).ΓQL

s

⊃ ΓqL

0

(
Q

|πQ/Ql (

Q

C(d,L) A2)| > (

Yp|q0

pmp)−d2

|Γ/ΓQ/Ql|

> Q−ε/4Q−L′ε1d2
= Q−ε/2|Γ/ΓQ/Ql|

|Γ/ΓQ/Ql |

(15)

since our choice ε1 = ε/4L′d2 and

Choose

pmp < Qε/4d2

.

Yp|Q:L>mp>L′

g2 ∈ (

2C(d,L) A2) ∩ Γq2

Q

s /qL
0

(g2) = πQL

(g1), and take x0 = g1g−1
2 . Recall that qk(g1 − 1)
with πQL
with c1 < Ep(q) < c2 for p|q and g2 ∈ Γq2 with Ep(q2) > c2 for p|Ql, hence
qk(x0 − 1). We also have x0 ∈ ΓQ′ with Q′ = QL
0 . Now we can apply
Proposition 6 for A ∪ {x0, x−1

s /qL

s /qL
0

0 }. Set

B = (

C(S,c1,L) A) ∩ ΓQL

s /qL
0

.

Proposition 6 implies that |πQl(B)| > Q−ε2−2c2d2
Combine this with (15) and we ﬁnally get

Q

Qd2−1
l

, if δ is small enough.

|πQ[

C(S,ε) A]| > |πQl (B)| · |πQ/Ql [

C(d,L) A]| > Q−ε/2−ε2−2c2d2

|Γ/ΓQ|.

Q

Q
By (5) this implies the proposition, since ε2 < ε/4 and c2 < ε/8d2 and |πQ(A)| <
|Γ/ΓQ|1−ε.

References

[1] N. Alon, Eigenvalues and expanders, Combinatorica 6 No. 2. (1986), 83–96.

17

[2] N. Alon and V. D. Milman, λ1, isoperimetric inequalities for graphs, and
superconcentrators, J. Combin. Theory Ser. B, 38 No. 1. (1985), 73–88.

[3] J. Bourgain, A. Furman, E. Lindenstrauss,
for
and
on
preprint

tionary measures
abelian
http://www.math.princeton.edu/∼elonl/Publications/BFLM1.PDF

S. Moses,
of
orbits
available

equidistribution
torus,
the

semigroups

Sta-
non-
online:

[4] J. Bourgain and A. Gamburd, Uniform expansion bounds for Cayley graphs

of SL2(Fp), Ann. of Math. 167 (2008), 625–642.

[5] J. Bourgain and A. Gamburd, Expansion and random walks

in

SLd(Z/pnZ):I, J. Eur. Math. Soc. 10 (2008), 987–1011.

[6] J. Bourgain and A. Gamburd, Expansion and random walks

in
SLd(Z/pnZ):II. With an appendix by J. Bourgain, J. Eur. Math. Soc. 11
No. 5. (2009), 1057–1103.

[7] J. Bourgain, A. Gamburd and P. Sarnak, Aﬃne linear sieve, expanders,

and sum-product, Invent. Math. 179 No. 3. (2010), 559–644.

[8] E. Breuillard, A. Gamburd, Strong uniform expansion in SL(2, p), preprint

available online: http://arxiv.org/abs/0911.3022

[9] E. Breuillard, B. Green and T. Tao, Approximate subgroups of linear groups,

preprint available online: http://arxiv.org/abs/1005.1881

[10] E. Breuillard, B. Green and T. Tao, Suzuki groups as expanders, preprint

available online: http://arxiv.org/abs/1005.0782

[11] E. Breuillard, B. Green and T. Tao, Expansion in simple groups of Lie type,

in preparation

[12] O. Dinai, Poly-log diameter bounds for some families of ﬁnite groups. Proc.

Amer. Math. Soc. 134 No. 11. (2006), 3137–3142.

[13] J. Dodziuk, Diﬀerence equations, isoperimetric inequality and transience of
certain random walks, Trans. Amer. Math. Soc. 284 No. 2. (1984), 787–794.

[14] A. Gamburd, M. Shahshahani, Uniform diameter bounds for some families

of Cayley graphs. Int. Math. Res. Not. No. 71. (2004), 3813–3824.

[15] W. T. Gowers, Quasirandom Groups, Combin. Probab. Comput. 17 (2008),

363–387.

[16] H. A. Helfgott, Growth and generation in SL2(Z/pZ), Ann. of Math. 167

(2008), 601–623.

[17] H. A. Helfgott, Growth in SL3(Z/pZ),

preprint,

available

at

http://arxiv.org/abs/0807.2027

18

[18] M. E. Harris and C. Hering, On the smallest degrees of projective represen-
tations of the groups P SL(n, q), Canad. J. Math. 23 (1971) 90–102.

[19] S. Hoory, N. Linial and A. Widgerson, Expander graphs and their applica-

tions, Bull. Amer. Math. Soc., 43 No. 4 (2006), 439–561.

[20] H. Kesten, Symmetric random walks on groups, Trans. Amer. Math. Soc.,

92 (1959), 336–354.

[21] S. Lang, Algebra, Graduate texts in mathematics, 211 Springer-Verlag,

New York, 2002.

[22] D. D. Long, A. Lubotzky and A. W. Reid, Heegaard genus and property τ

for hyperbolic 3-manifolds, J. Topol., 1 (2008), 152–158.

[23] N. Nikolov and L. Pyber, Product decompositions of

dom groups and a Jordan type
http://arxiv.org/abs/math/0703343

theorem,

preprint,

quasiran-
available at

[24] L. Pyber, E. Szab´o, Growth in ﬁnite simple groups of Lie type of bounded

rank, preprint available online: http://arxiv.org/abs/1005.1858

[25] A. Salehi Golseﬁdy and P. P. Varj´u, Expansion in perfect groups, in prepa-

ration

[26] P. Sarnak and X. X. Xue, Bounds for multiplicities of automorphic repre-

sentations, Duke Math. J., 64 no. 1, (1991), 207–227.

[27] J. Tits, Free subgroups in linear groups, J. Algebra, 20 (1972), 250–270.

[28] P. P. Varj´u, Expansion in SLd(OK /I), I square-free, preprint available

online: http://arxiv.org/abs/1001.3664

J. Bourgain
School of Mathematics, Institute for Advanced Study, Prince-

ton, NJ 08540, USA

e-mail address: bourgain@math.ias.edu

P. P. Varj´u
Department of Mathematics, Princeton University, Princeton,

NJ 08544, USA and

Analysis and Stochastics Research Group of the Hungarian Academy

of Sciences, University of Szeged, Szeged, Hungary

e-mail address: pvarju@princeton.edu

19

