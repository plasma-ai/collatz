Ann. Scient. Éc. Norm. Sup.,
4e série, t. 38, 2005, p. 76 à 92.

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

BY PIETRO CORVAJA AND UMBERTO ZANNIER

ABSTRACT. – In analogy with algebraic equations with S-units, we shall deal with S-unit points in an

analytic hypersurface, or more generally with values of analytic functions at S-unit points.

After proving a general theorem, we shall give diophantine applications to certain problems of integral
m. Also, we shall prove an analogue of a theorem of Masser, important in

points on subvarieties of A1 × Gn
Mahler’s method for transcendence.

In the course of the proofs we shall also develop a theory for those algebraic subgroups of Gn

m whose
Zariski closure in An contains the origin. Among others, we shall prove a structure theorem for the family
of such subgroups contained in a given analytic hypersurface, obtaining conclusions similar to the case of
algebraic varieties.

 2005 Elsevier SAS

RÉSUMÉ. – En analogie avec les équations algébriques en S-unités, on considère ici des points S-unités
sur une hypersurface analytique. On dérive d’un énoncé général des applications à des problèmes sur les
points entiers des sous-variétés de A1 × Gn
m. En plus, on déduit un analogue d’un lemme de zéros de
Masser, qui intervient dans la méthode de Mahler en transcendance.

Lors de la démonstration de ces résultats, on développe une théorie des sous-groupes algébriques de Gn
m
dont la clôture de Zariski dans An contient l’origine. En particulier, on démontre un théorème de structure
pour la famille de tels sous-groupes contenus dans une hypersurface analytique, en obtenant une conclusion
analogue à celle du cas des variétés algébriques.

 2005 Elsevier SAS

1. Introduction

Algebraic equations with S-units are now rather classical: we may recall for instance the
S-unit equation X1 + · · · + Xn = 1 dealt with by Evertse and van der Poorten–Schlickewei,
leading to Laurent’s solution [5] of a conjecture by Lang; in particular this implies that the S-unit
points (over a number ﬁeld k) in a subvariety V of Gn
m (which are the S-integral points for V )
must lie in a ﬁnite number of algebraic cosets entirely contained in V .

Here we shall deal with S-unit points in an analytic hypersurface, or more generally with

values at S-unit points of analytic functions. (See Theorem 1 below.)

Motivations for this study come from several sources.
First, there is the case of power series in several variables, representing algebraic functions,
evaluated at S-unit points; the problem is now to establish whether the values are rationals
or S-integers in a number ﬁeld. This case for instance occurs in the problem of studying the
S-integral points on subvarieties of A1 × Gn
m; here no general analogue of Laurent’s theorem is
known, even in simply described cases, like the equation y2 = 1 + 2m + 3n. We shall approach
some of these questions. (See corollary below.)

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE
0012-9593/01/ 2005 Elsevier SAS. All rights reserved

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

77

Then, we may recall, e.g., the “Vanishing Theorem” of D. Masser [6, Theorem], important
in the applications of Mahler’s method in transcendence. That result concerns precisely analytic
functions vanishing on certain special sequences of S-unit points. Here, with completely different
methods, we have conclusions in the same direction. In a way they are less general than Masser’s
(for instance we require algebraic coefﬁcients for the series in question), but on the other hand
we can deal with sequences of S-unit points which have no special structure, but satisfy only
certain growth conditions. (See Theorem 3 below.)

As in the conclusions of Laurent’s theorems, the S-unit points under consideration are found to
m, entirely contained in the hypersurfaces in question.

lie in a ﬁnite union of algebraic cosets in Gn
(In a different language, this represents also conclusion (ii) in Masser’s Theorem in [6].)

Here, the algebraic cosets important for us are those containing the origin in their Zariski
closure in An (see the deﬁnitions below). We have a structure theorem for these cosets (see
Theorem 2), which represents the analogue of what is known in the algebraic case (see [8]);
however we have found the analysis rather more delicate in the present case of analytic varieties.
A study of similar problems in the one-variable case had been started in [3]; the conclusions
were much simpler, due among others to the fact that the proper cosets of Gm are just points.
The higher dimensional situation presents several new features.

Notation and statements. We let K be a number ﬁeld and S be a ﬁnite set of absolute values
of K containing the archimedean ones. For every place v of K we denote by | · |v a continuation
of it to ¯Q and normalize it “with respect to K”: according to this normalization, for x ∈ K ×
1 and the product formula
the absolute logarithmic Weil height reads h(x) =
(cid:2)
|x|v = 1 holds. We note that these conditions determine uniquely our normalizations. We also
v
note that even in the archimedean case the triangle-inequality holds with these normalizations.
In fact, the present absolute value is obtained from the usual one by raising to a power between
0 and 1.

v log+ |x|v

(cid:1)

We ﬁx an absolute value ν of K and denote by Cν a completion of an algebraic closure of Kν .

Our notion of convergence, unless otherwise speciﬁed, refers to Cν .
We also deﬁne the S-height of a non zero element x ∈ K × to be

hS(x) =

(cid:3)

v /∈S

log+ |x|v.

For S-integers this height vanishes, so it gives a measure of “how far” x is from being an
S-integer.

For a vector z = (z0, z1, . . . , zh) ∈ K h+1 \ {0} (h (cid:1) 1), we deﬁne h(z) as the usual projective
logarithmic height. We put h(0) := h((0 : 1)) = 0. Also, we denote by ˆh(z) (resp. ˆhS(z)),
the sum of the h(zi) (resp. hS(zi)), 0 (cid:2) i (cid:2) h. Moreover, we put, for an absolute value v,
||z||v := max{|z0|v, . . . , |zh|v}.

Throughout, we put H(·) = exp(h(·)) and HS(·) = exp(hS(·)).
(cid:1)
i aiXi ∈ Cν[[X1, . . . , Xn]] where, as usual, for a multiindex
We shall consider power series
n , (cid:2)i(cid:2) := max{i1, . . . , in}. We shall normally assume
· · · X in
i = (i1, . . . , in), we put Xi := X i1
1
that the relevant series are convergent in a neighborhood of the origin in Cn
ν .

Usually we shall consider points x with nonzero coordinates in some ﬁeld K, and view them

as points of Gn

m(K), so operations are intended to be made coordinatewise.

We shall use the familiar “little o” and “big O” notations.

1 As usual, log+ t = max(0, log t) for a t > 0.

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE

78

P. CORVAJA AND U. ZANNIER

(cid:1)

Our main result is the following theorem, where by “coset” uH we refer to a coset for some
m. In Section 2 we shall brieﬂy recall standard notation

connected algebraic subgroup H of Gn
and basic facts about the corresponding theory.

THEOREM 1. – Let f (X) =

i aiXi be a power series with algebraic coefﬁcients in Cν
converging in a neighborhood of the origin in Cn
ν . Let S be a ﬁnite set of absolute values of
K containing the archimedean ones. Let xh = (xh1, . . . , xhn) (h = 1, 2, . . .) be a sequence in
K ×n, tending to zero in K n

ν and such that f (xh) is deﬁned and belongs to K. Suppose that:

(1) For i = 1, . . . , n, we have hS(xhi) + hS(x−1
(2) ˆh(xh) = O(− log(maxi |xhi|ν)).
(3) hS(f (xh)) = o(h(xh)).
(4) h(f (xh)) = O(h(xh)).
Then there exist a ﬁnite number of cosets u1H1, . . . , urHr ⊂ Gn
m such that {xh}h∈N ⊂
(cid:4)
r
i=1 uiHi and such that, for i = 1, . . . , r, the restriction of f (X) to uiHi coincides with a

hi ) = o(h(xhi)) as h → ∞.

polynomial in K[X].

Here, as in the sequel, the “restriction” may be interpreted both formally and in the sense of

functions near the origin.

We pause on the meaning of the cumbersome conditions in the theorem. Condition (1) states
that the coordinates of xh “tend” to be S-units. (In fact, the vanishing of both hS(x) and hS(x−1)
characterizes S-units.) In most of our applications (e.g. Theorem 3 below) we shall deal with
S-units, so (1) will be automatic.

Condition (2) is crucial and states that the ν-adic contribution to the height of xh is not

negligible for h → ∞, for each coordinate xhi.

In analogy with condition (1), conditions (3) and (4) mean that the values f (xh) tend to be

S-integers with not too large height.

Theorem 1, involved as it is, yields nevertheless some diophantine conclusions, as for instance

the following corollary on sums of S-units which are perfect dth powers.

COROLLARY. – Let d ∈ N, δ > 0. Let Σ be a set of points x = (x1, . . . , xn) ∈ (O∗

S)n such

that:

(i) |x1|ν (cid:1) (maxj(cid:1)2 |xj|ν)H(x)δ.
(ii) There exists y = yx ∈ K with x1 + · · · + xn = yd.
Then Σ is contained in a ﬁnite union of algebraic translates uH ⊂ Gn

an algebraic subgroup, such that, for a P = PuH ∈ K[X ±1
we have X1 + · · · + Xn = cX1P (X1, . . . , Xn)d, as functions in K[uH].

m, u ∈ (O∗
S)n, H ⊂ Gn
1 , X2, . . . , Xn] and a c = cuH ∈ K,

m

Condition (i) on the “dominant term”, which amounts to condition (2) in Theorem 1, is
probably not needed, but it seems a very difﬁcult problem to remove it. Note that the conclusion
is rather restrictive on the relevant translates uH, and admits a partial converse.

See also [9] for this corollary and for the following general conjecture on integral points on
m: let V be an irreducible subvariety of A1 × Gn
subvarieties of A1 × Gn
m with a Zariski-dense
set of S-integral points, such that the projection π : V → Gn
m is ﬁnite. Then π(V ) is an algebraic
translate uH and there exist an integer d (cid:1) 1 and a morphism τ : H → V such that u[d] = π ◦ τ .
(Here [d] denotes the dth power map.) The conjecture is true for dim V = 1 as may be shown,
e.g. by Siegel’s Theorem on integral points (see [9]); Theorem 1 quickly yields another solution
of this case: one reduces to the integral solutions for an equation F (x, y) = 0, where x is an
S-unit. Taking for f in Theorem 1 an expansion of y as a Puiseux series gives the conclusion.
We leave the details to the interested reader.

The corollary allows to prove easily the ﬁniteness of solutions to diophantine equations such
as y2 = 1 + 2m + 6n (one takes either the inﬁnite absolute value or the 2-adic one as the case

4e SÉRIE – TOME 38 – 2005 – N

◦ 1

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

79

may be); see also [4], especially the corollary therein, for this and more general equations. On
the contrary, the apparently similar equation y2 = 1 + 2m + 3n is not known to have only ﬁnitely
many integer solutions; our method does not apply since the required growth conditions may
be not veriﬁed; what can be deduced from the present corollary is that, for any possible inﬁnite
sequence (m, n, y) of integral solutions, the ratio m log 2/n log 3 converges to 1.

A situation of Theorem 1 which has been implicitly investigated in [6] is when f (xh) = 0 for a
sequence of S-unit points xh. Note that in this case conditions (1), (3) and (4) are automatically
veriﬁed. We shall emphasize this relevant special case in Theorem 3 below. We remark that
Masser’s Theorem is quite relevant in Mahler’s method for transcendence. In this respect we
also remark that Mahler’s method applied to our function f would yield, with the assumptions
above, that f coincides with an algebraic function on the sequence {xh}. In this situation, both
an application of Masser’s Theorem or of Theorem 1 (as the case may be) give further sharper
conclusions.

Especially in the treatment of the case f (xh) = 0, a prominent role is played by the class of tori
H such that f (X) vanishes on some coset uH. (It turns out that this vanishing may be interpreted
both formally or as a function near the origin.) In other words, we are interested in the cosets of
subtori of Gn
m which near the origin are contained in a certain analytic hypersurface. In the case
when “analytic” is replaced by “algebraic”, a structure theorem is known: given an algebraic
variety Z ⊂ Gn
m, there are only ﬁnitely many tori H such that some coset uH is contained in Z
and is maximal for this property (see, e.g. [1]; see also [2] for another argument, valid also in the
case of abelian varieties).

Such a statement is not generally true in the analytic case (see Section 2 for a simple
counterexample). However, the tori which appear in our context have the further property of
containing a sequence converging to the origin; hence we restrict our considerations to the
class of tori passing through zero, in the sense of Deﬁnition 1 below. For this class of tori, the
mentioned ﬁniteness theorems valid in the case of algebraic varieties generalize to an analytic
hypersurface V (around the origin), deﬁned by f (x) = 0.

In fact, we shall prove a structure theorem saying that in the set of maximal cosets uH
contained in V , only ﬁnitely many tori H appear, and for ﬁxed H the set of cosets is parametrized
by an algebraic variety. This will be relevant for the last conclusion of Theorem 1 as well as for
the special case when we assume f (xh) = 0 (e.g. Theorem 3). In this last case in particular, this
will imply the existence of an algebraic variety Z ⊂ V , depending only on f (X) but not on the
sequence of points, containing almost all the points in our sequence. Moreover, the points will
be contained in a ﬁnite number of cosets, each entirely contained in Z. (While Z depends only
on f , the cosets may depend on the sequence.)

We shall state precisely all of this in the following two theorems (as well as in Section 2).
THEOREM 2. – Given a power series F ∈ C[[X]], the set of tori H ⊂ Gn

m such that (i) the
Zariski closure of H in An contains 0, (ii) for some u = uH , F vanishes on uH and (iii) no
coset larger than uH veriﬁes (ii), is a ﬁnite set.

Also, for a given torus H satisfying (i), the set of u ∈ Gn

m such that F = 0 on uH is an

algebraic set.

In fact, the last conclusion, which proves the existence of the algebraic variety Z alluded to

above, may be further speciﬁed (see Theorem 6 below).

(cid:1)

THEOREM 3. – Let f (X) =

i aiXi be a power series with algebraic coefﬁcients in Cν
converging in a neighborhood of the origin in Cn
ν . Let S be a ﬁnite set of absolute values of
K containing the archimedean ones. Let xh = (xh1, . . . , xhn) (h = 1, 2, . . .) be a sequence of
S-units in K ×n, tending to zero in K n
ν and such that f (xh) = 0. Suppose also that ˆh(xh) =
O(− log(maxi |xhi|ν)).

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE

80

P. CORVAJA AND U. ZANNIER

Then there exist a ﬁnite number of cosets u1H1, . . . , urHr ⊂ Gn

m on which f vanishes and

such that {xh}h∈N ⊂

(cid:4)
r
i=1 uiHi.

Moreover, the tori H1, . . . , Hr depend only on f , not on the sequence {xh}.

Note that we do not have the last conclusion in Theorem 1; namely, in that case the tori might
depend a priori on the sequence {xh}.

Remark. – As in Theorem 1 of [3], the Taylor coefﬁcients of f (X), though algebraic, are

allowed to generate an inﬁnite degree extension of Q.

2. Subgroups of Gn

m passing through 0 and corresponding restriction of power series

In this section K will denote any ﬁeld of characteristic zero.
We brieﬂy recall the structure of algebraic subgroups of Gn
Let H be such a subgroup. Then H is deﬁned by binomial equations X a1
1

n = 1, where
(a1, . . . , an) varies through a lattice (possibly of rank < n) Λ = ΛH ⊂ Zn. In this way we obtain
a 1–1 correspondence between algebraic subgroups of Gn
m and sub-lattices of Zn. Also, we have
dim H + rank Λ = n.

m (see [8]).

· · · X an

The group H is connected (i.e. is an irreducible variety) precisely if Λ is primitive, i.e. Zn/Λ
is torsion-free. When H is connected, we also say it is a torus. In any case, H is a direct product
of a ﬁnite group by its connected component of the identity, which is a torus. By coset we shall
mean a translate of a torus by a point.

When H is a torus we also have an algebraic group isomorphism H ∼

= Gdim H
m

given by a

parametrisation

Xi = tui,

i = 1, . . . , n,

t = (t1, . . . , tk),

where k = dim H, the vectors ui lie in Zk and the column vectors of the matrix whose row
vectors are the ui are a basis for the orthogonal complement of ΛH in Zn.

The class of algebraic subgroups of Gn

m which will appear in our setting are those containing
the origin in their topological closure (for the valuation ν) in An ⊃ Gn
m. The main reason lies in
the assumptions of Theorem 1, involving a sequence converging to the origin. We shall analyse
this class of groups, which appears to have properties rather relevant for our applications.

DEFINITION 1. – We say that an algebraic subgroup H ⊂ Gn

m passes through 0 if the Zariski

closure of H in An contains (0, . . . , 0).

We note that a subgroup H passes through 0 if and only if the same property is true for at least

one among its translates, in which case it is true for all translates.

PROPOSITION 1. – The following conditions are equivalent for a torus H.

(i) H passes through 0.
(ii) The lattice ΛH does not contain any nonzero vector with all its coordinates (cid:1) 0.
(iii) There exists a parametrisation ϕ : Gk
m

→ H as above

Xi = tui,

i = 1, . . . , n,

t = (t1, . . . , tk),

where the vectors ui ∈ Zk have all their coordinates > 0.

4e SÉRIE – TOME 38 – 2005 – N

◦ 1

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

81

(iv) There exists a point (x1, . . . , xn) ∈ H ∩ Cn
(v) There exists a sequence in H ∩ Cn

ν with |xi|ν < 1 for i = 1, . . . , n.
ν converging to (0, . . . , 0) in the ν-adic topology.

Proof. – To prove that (i) implies (ii), suppose that ΛH contains a nonzero vector (a1, . . . , an)
in the ﬁrst orthant, i.e. with ai (cid:1) 0 for i = 1, . . . , n. By deﬁnition, the function X a1
− 1
1
vanishes on H. On the other hand, this function is a polynomial and therefore it must vanish on
the Zariski closure of H on An, proving that this closure does not contain the origin.

· · · X an
n

To prove that (ii) implies (iii) requires more work. We start by proving the following
CLAIM. – Let V ⊂ Rn be a vector space not containing any nonzero vector in the ﬁrst orthant.

Then its orthogonal complement in Rn contains a basis in the interior of the ﬁrst orthant.

To prove the claim, we ﬁrst consider a weak form of it, namely we show that the orthogonal
complement V ∗ to V contains a nonzero vector in the ﬁrst orthant. Let v1, . . . , vr ∈ Rn be a
basis for V . We view the vi as row vectors of a matrix M and deﬁne w1, . . . , wn ∈ Rr to be the
column vectors of M .

Consider the convex span W of the wi, namely

(cid:5)

W :=

x1w1 + · · · + xnwn: xi (cid:1) 0,

(cid:3)

(cid:6)
.

xi = 1

Naturally, W is a compact subset of Rr and we contend that it contains the origin. Assume
the contrary, and take a vector z ∈ W of minimal norm. Then z (cid:10)= 0 and, denoting by (· , ·) the
euclidean scalar product in Rr, we have

(z, w) (cid:1) 0,

for all w ∈ W .

In fact, if (z, w) = −s < 0 for a w ∈ W , consider z(t) := tw + (1 − t)z for a real positive
t < 1. We have z(t) ∈ W and |z(t)|2 = t2|w|2 + (1 − t)2|z|2 − 2t(1 − t)s. Denoting by f (t) the
right side, we see that f (0) = |z|2 and f (cid:3)(0) = −2|z|2 − 2s < 0. Therefore f (t) < |z|2 for small
positive t, contradicting the minimality of |z| for z ∈ W . (This argument is fairly standard.)

If z = (z1, . . . , zr) we then have that z1v1 + · · · + zrvr is a nonzero vector lying in the ﬁrst
orthant (namely, all of its coordinates are nonnegative): in fact, its coordinates are just the scalar
products (z, wi). Thus we have a contradiction, proving that W contains in fact the origin. Take
an equation y1w1 + · · · + ynwn = 0 with nonnegative yi having sum equal to 1. The vector
y = (y1, . . . , yn) is nonzero, lies in the ﬁrst orthant, and is orthogonal to V , proving the weak
form of the claim.

To prove the full claim, take a vector v∗ ∈ V ∗ in the ﬁrst orthant, having a maximum number of
nonzero coordinates. We show that in fact all of its coordinates are positive. Assume the contrary
and renumber coordinates to assume v∗ = (x1, . . . , xh, 0, . . . , 0), where xi > 0 for i = 1, . . . , h.
Deﬁne U ⊂ Rn−h to be the image of V ∗ under the projection on the last n − h coordinates.
Suppose that U has a nonzero vector u in the ﬁrst orthant of Rn−h and let u(cid:3) ∈ V ∗ be a vector
whose projection is u. Then we see that, for small positive t, the vector v∗ + tu(cid:3) ∈ V ∗ has at least
h + 1 positive coordinates and lies in the ﬁrst orthant, a contradiction with the maximality of h.
Therefore U has no nonzero vectors in the ﬁrst orthant. By the weak form of the claim, proved
above, applied this time to U , there exists a nonzero vector w ∈ Rn−h, in the ﬁrst orthant, which
is orthogonal to U . Consider now the vector w(cid:3) ∈ Rn whose ﬁrst h coordinates are 0 and whose
projection on the last n − h coordinates is w. Then w(cid:3) is nonzero, lies in the ﬁrst orthant and is
orthogonal to V ∗, namely lies in V , against the assumption.

This contradiction therefore proves that v∗ has strictly positive coordinates. In particular,
a whole neighborhood of v∗ in Rn lies in the interior of the ﬁrst orthant. Intersecting this

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE

82

P. CORVAJA AND U. ZANNIER

neighborhood with V ∗, we get a nonempty open subset of V ∗ contained in the interior of the
ﬁrst orthant. Since every nonempty open subset of a real vector space contains a basis of it, the
claim ﬁnally follows.

We can now apply the claim to the real vector space V spanned by ΛH . Observe that V cannot
contain any nonzero vector in the ﬁrst orthant: in fact, assume the contrary, and let v be such a
vector. Renumbering coordinates, we may assume that v has the ﬁrst h coordinates equal to 0
and has the remaining coordinates strictly positive. The subspace of V consisting of vectors with
vanishing ﬁrst h coordinates is deﬁned over Q, whence its rational points are dense in it. Since
v lies in this space, there exists a rational nonzero vector in V contained in the ﬁrst orthant. But
then, by multiplying this vector by a suitable positive integer, we would obtain a nonzero vector
in ΛH , contained in the ﬁrst orthant, against the present assumption.

In virtue of the claim, we thus obtain a basis for the orthogonal V ∗, contained in the interior
of the ﬁrst orthant. Since V ∗ is also deﬁned over Q, we obtain an integral primitive vector w1
in V ∗ having strictly positive coordinates. Complete now, as is certainly possible, w1 to a basis
w1, . . . , wk for the lattice V ∗ ∩ Zn. Replacing if necessary wi by wi + N w1 for i = 2, . . . , k,
where N is a sufﬁciently large positive integer, we may assume that all the wi lie in the ﬁrst
orthant.

We now deﬁne the matrix u1, . . . , un (where ui ∈ Zk) as the transpose of the matrix formed

with w1, . . . , wk and consider the map

ϕ : Gk
m

→ Gn
m,

t (cid:11)→ (tu1 , . . . , tun).

This map is plainly regular and is an algebraic group homomorphism. Its image is contained in
H, since the wi are orthogonal to ΛH . Note also that

k =: dim V ∗ = n − dim V = n − rank ΛH = dim H.

Since the wi are linearly independent and since H is a torus, the map is dominant, whence, being
a group homomorphism, is surjective; moreover, the fact that the vectors wi are a basis for the
lattice orthogonal to ΛH (and not merely for V ∗), easily implies that it is injective. This ﬁnally
proves that (ii) implies (iii).

Now, suppose given a parametrisation ϕ satisfying the stated conditions and choose t =
m with |ti|ν < 1. Plainly the point (x1, . . . , xn) := ϕ(t) has the required

(t1, . . . , tk) ∈ Gk
property, proving that (iii) implies (iv).

Next, starting from a point (x1, . . . , xn) as in (iv), the sequence of its positive powers

converges to the origin. This proves the implication (iv) =⇒ (v).

Finally, that (v) implies (i) is clear, since a Zariski closed subset of An(Cν) is closed also for

the ν-adic topology. (cid:1)

Remark. – In the arithmetical results of the present paper, we shall often need to work with
the restriction of a power series F ∈ K[[X]] to suitable algebraic subgroups or cosets passing
through 0. The parametrisation occurring in (iv) of the preceding lemma, combined with the next
simple lemma, allows us to view such a restriction as a new power series in K[[t]]: we thus reduce
to work on a smaller power of Gm. A parametrisation ϕ as in the proposition sends a torus in
Gk
m passing through 0 in a subtorus of H with the same property. Note however that there may
exist proper subtori H (cid:3) ⊂ H such that H (cid:3) passes through 0 but ϕ−1(H (cid:3)) does not! (Consider,
m, H (cid:3) := {x = y = z} and ϕ(t, u) = (tu, tu2, tu).) This
e.g. the example H := {x = z} ⊂ G3
phenomenon slightly complicates the proof of Theorems 4, 5 below.

4e SÉRIE – TOME 38 – 2005 – N

◦ 1

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

83

LEMMA 1. – Let H ⊂ Gn

m be a torus passing through 0. Then, for every given monomial in

K[[X]], there exist only ﬁnitely many monomials having the same restriction on H.

Proof. – By Proposition 1, there exists P := (x1, . . . , xn) ∈ H with (cid:2)P (cid:2)ν < 1. Observe
that |Xi(P )|ν (cid:2) (cid:2)P (cid:2)deg Xi
. Therefore the values Xi(P ) tend ν-adically to 0,
whence at most a ﬁnite number of them can assume the same value on P and a fortiori on the
whole H. (cid:1)

= (cid:2)P (cid:2)i1+···+in
ν

ν

→ H as in Proposition 1, (iii), two monomials
We observe that, given a parametrisation ϕ : Gk
m
in X have the same restriction to H if and only if their composition with ϕ produces the same
monomial in t.

This same positivity, together with Lemma 1 implies that, for a power series F ∈ K[[X]], the
composition F ◦ ϕ is again a power series, in K[[t]]. This power series represents the restriction
of F to H, through the given isomorphism H ∼
= Gk
m. The restriction of F to a coset uH will be
simply the restriction to H of the power series F (uX).

Observe that in this way, if H passes through 0, we can always deﬁne the restriction to uH
of a formal power series, regardless of convergence in any topology. In other words, we do not
need that the series represents a function in order to deﬁne its restriction to uH.

Actually, one can deﬁne the restriction even without a parametrization as above, simply by
grouping together monomials which have the same restriction to H. We shall make this precise
in a moment.

DEFINITION 2. – For an algebraic subgroup H ⊂ Gn

m, we say that two monomials are
equivalent with respect to H if their restrictions to H are equal functions, namely if their
difference belongs to the ideal deﬁning H as an algebraic variety.

We can now deﬁne the concept of normal form of a formal power series with respect to H.

DEFINITION 3. – Let F =

aiXi ∈ K[[X1, . . . , Xn]] be a formal power series. We say that F
is in normal form with respect to H if the monomials which appear in F with nonzero coefﬁcient
are inequivalent with respect to H.

(cid:1)

The above lemma implies that given any power series F , we may normalize it, by grouping
together the monomials which are equivalent with respect to H. Namely, by the lemma, each
equivalence class of monomials is a ﬁnite set, hence the sum aC :=
Xi∈C ai is well deﬁned
C aCXC , where XC runs through a set of
for every class C. Hence the power series G :=
representatives for the equivalence classes, is in normal form with respect to H and has the same
restriction to H as F .

(cid:1)

(cid:1)

Now, ﬁrst, we stress that the set of representatives is quite arbitrary. Second, we remark that
this notion is referred to formal power series; however it is easily seen that in the case when F
converges absolutely near the origin, any of its normal forms coincides with F as a function in
the intersection of H with the relevant convergence region.

These notions automatically extend to the case of a coset uH in place of a torus H: it sufﬁces
to argue with H in place of uH and with the series F (uX) in place of F (X). Note that the
relevant equivalence classes are the same as before.

Let F ∈ K[[X]] be a formal power series over the ﬁeld K. We shall consider the family of

cosets uH (for a torus H passing through 0), such that the restriction of F to uH vanishes.

We have the following simple criterion for this vanishing.

(cid:1)

PROPOSITION 2. – Let f (X) =

i aiXi ∈ K[[X]] and let H be a torus passing through 0.
Suppose that the restriction of f (X) to uH coincides with a polynomial (resp. vanishes). Then,
for all but ﬁnitely many (resp. for all) classes C of equivalence of monomials, with respect to H,

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE

(cid:1)

84

we have

P. CORVAJA AND U. ZANNIER

(cid:3)

Xi∈C

aiui = 0,

the sum being ﬁnite for each C.

The proof is immediate using the parametrisation ϕ and the preceding lemma. (A proof may

be also obtained directly by invoking the concept of normal form, just introduced.)

As a matter of fact, the same arguments prove that, when the power series is convergent
ν-adically, the same criterion holds if we interpret the restriction of F in the usual sense, i.e.
considering it as a function. We state this fact separately.

PROPOSITION 2(cid:3). – Let f (X) =

i aiXi ∈ Cν[[X]] be convergent in a neighborhood U of
the origin in Cn
ν , and let H be a torus passing through 0. Suppose that f (X) coincides with a
polynomial (resp. vanishes) on U ∩ uH. Then, for all but ﬁnitely many (resp. for all) classes C
of equivalence of monomials, with respect to H, we have

(cid:3)

Xi∈C

aiui = 0,

the sum being ﬁnite for each C.

We shall now prove a structure theorem for the set of cosets on which a given power series

vanishes.

DEFINITION 4. – We shall say that a coset uH is maximal for F if F vanishes on uH but

does not vanish on any strictly larger coset uH (cid:3), where H (cid:3) is a torus containing H properly.

For dimensional reasons, every coset on which F vanishes is contained in a maximal one for

F .

In the case of algebraic varieties (e.g. if the power series is a polynomial), some ﬁniteness
results have been proved for the set of tori H occurring in a maximal coset; see for instance [1]
(and also [2] for another proof, valid also in the context of abelian varieties). In the present
situation, it is a fundamental assumption that the relevant tori pass through 0. Without this
i(1 − Xi), where i varies on Nn show that we may have
proviso, examples like F (X) :=
vanishing on an inﬁnite family of maximal tori.

(cid:2)

THEOREM 4. – Given a power series F ∈ K[[X]], the set of tori H passing through 0 and

such that, for some u = uH , the coset uH is maximal for F , is a ﬁnite set.

It will be convenient to prove a more general fact. To state it, let Z be an afﬁne irreducible

variety over the ﬁeld K and let Γ ⊂ Gn

m be a subtorus. We prove:

THEOREM 5. – Given a power series G(z, X) ∈ K[Z][[X]], the set of tori H ⊂ Γ, H passing
through 0, with the property that there exists u ∈ Z such that H is a maximal subtorus of Γ on
which G(u, X) vanishes, is a ﬁnite set.

To deduce Theorem 4 from this statement, just take Z = Γ = Gn

m and G(z, X) := F (zX)

(componentwise multiplication).

Proof of Theorem 5. – We start by recalling a well-known fact, whose proof we give for
completeness. We shall say that (x1, . . . , xn) (cid:1) (y1, . . . , yn) if xi (cid:1) yi for i = 1, . . . , n. This
deﬁnes a partial order on Rn.

4e SÉRIE – TOME 38 – 2005 – N

◦ 1

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

85

CLAIM. – Given a subset A ⊂ Nn, the set of minimal points in A for the above deﬁned order

relation, is a ﬁnite set.

We argue by induction on n, the claim being clear for n = 1. Suppose by contradiction that
there exists an inﬁnite set A(cid:3) ⊂ A of minimal points, and let (x1, . . . , xn) be one of them having
a minimal ﬁrst coordinate. Every other point (y1, . . . , yn) ∈ A(cid:3) has y1 (cid:1) x1, whence must verify
yi < xi for at least one index i ∈ {2, . . . , n}. Going to an inﬁnite subset, we may assume that a
given coordinate, say yn, is bounded and, going to a smaller, but still inﬁnite, subset, we may
assume that yn = c is ﬁxed. Now we get a contradiction with the inductive assumption. (cid:1)

To prove the theorem, we shall argue by induction on m := dim Γ, the result being clear for

m = 0. Suppose now that m (cid:1) 1 and that the statement is true up to m − 1.

We now argue by a second induction, this time on dim Z. It turns out to be convenient to start
the induction with the case of an empty Z, i.e. dim Z = −1. In this case the set of relevant tori
is empty as well, so the theorem is true.

We now assume that Z is nonempty and that the statement has been proved for Γ and all

varieties of dimension smaller than dim Z.

(cid:1)

(cid:1)

Let Z, Γ, G be as in the statement and put G(z, X) =

i ai(z)Xi. We start by replacing
G(z, X) by a possibly different series obtained by removing certain terms appearing in G. We let
C be an equivalence class of monomials with respect to Γ (see Deﬁnition 2 above) and consider
Xi∈C ai(z). If this sum is zero in K[Z], we throw away the entire class from G
the sum
and otherwise we simply leave unchanged all the terms corresponding to C. We do this for all
classes, obtaining a series G∗(z, X) =
i (z)Xi. Note that the restriction of G(z, X) to Z × Γ
coincides with the restriction of G∗(z, X) to Z × Γ; in particular, for all u, G(u, X) vanishes on
a subtorus H of Γ if and only if the same holds for G∗(u, X). Hence it is sufﬁcient to prove our
contention for G∗ in place of G. Also, note that by construction a sum
i (z) vanishes if
and only if all of its terms vanish.

Xi∈C a∗

i a∗

(cid:1)

(cid:1)

We deﬁne A to be the set of vectors i such that the monomial Xi has a nonzero coefﬁcient
i in the formal power series G∗(z, X). We may assume that G∗ is nonzero, since otherwise the
a∗
result is plainly true; hence we may assume that A is nonempty. We deﬁne A(cid:3) to be the (ﬁnite)
set of minimal vectors in A, with respect to the above deﬁned partial order relation.

Let u ∈ Z(K) and let H be a maximal torus for the stated property, so in particular G∗(u, X)

vanishes on H (but not on larger tori contained in Γ). We distinguish two cases.

(cid:1)

Xi∈C a∗

Xi∈C a∗

i (z) = 0 in Z. Note that

First case: there exists a class C with respect to Γ, C corresponding to some vector in A(cid:3), such
i (z) vanishes at u. Each of these conditions, which are ﬁnite in number,
that the sum
deﬁnes a ﬁnite number of proper subvarieties Zj of Z, i.e. the components of a hypersurface
(cid:1)
i (z) is not identically zero: this is because of
our construction of G∗ and because C contains at least one monomial corresponding to some
vector in A. Restricting the coefﬁcients of G∗ to each of these components gives rise to ﬁnitely
many power series Gj ∈ K[Zj][[X]], to which we may apply the inductive assumption. In fact,
dim Zj < dim Z, since Z is irreducible. Also, note that (for given u ∈ Zj(K)) H remains a
fortiori maximal even with respect to the new series. In this case, the proof is concluded.

Xi∈C a∗

(cid:1)

Second case: no sum

Xi∈C a∗
vector in A(cid:3), vanishes at u. This case requires further work.

i (z), where C contains some monomial corresponding to a

(cid:1)

Since H passes through 0, by Proposition 1 there exists a vector vH ∈ Zn with strictly positive
coordinates and orthogonal to ΛH . Let A(cid:3)(cid:3) be the subset of i ∈ A such that the scalar product
(i, vH ) is minimal. This subset is nonempty, since (i, vH ) is a nonnegative integer for i ∈ A. We
contend that A(cid:3)(cid:3) ⊂ A(cid:3): in fact, if i ∈ A(cid:3)(cid:3) and j ∈ A is distinct from i, we get (j, vH ) (cid:1) (i, vH ),
whence (j − i, vH ) (cid:1) 0, proving that i − j cannot have only nonnegative coordinates. Therefore
A(cid:3)(cid:3) ⊂ A(cid:3), whence in particular, in virtue of the claim, the set A(cid:3)(cid:3) is ﬁnite (and nonempty).

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE

86

P. CORVAJA AND U. ZANNIER

(cid:1)

Xi∈E a∗

Fix j ∈ A(cid:3)(cid:3) and deﬁne E as the equivalence class of Xj with respect to H. In view of
i (u) vanishes. On the other hand, the class E is a ﬁnite union
Proposition 2, the sum
of equivalence classes with respect to Γ, since H ⊂ Γ. Since the subsum corresponding to the
equivalence class C of j with respect to Γ is nonzero (in fact we are in the “second case” and
j ∈ A(cid:3)(cid:3) ⊂ A(cid:3)), there must be another class ¯C ⊂ E, with respect to Γ, such that the corresponding
subsum is also nonzero. Therefore there exists ¯j ∈ A such that j −¯j ∈ ΛH \ ΛΓ. In particular j −¯j
is orthogonal to vH , whence ¯j ∈ A(cid:3)(cid:3) ⊂ A(cid:3).

Observe that, since j and ¯j are (distinct) elements of the ﬁnite set A(cid:3), the vector y := j − ¯j is
nonzero and lies in a ﬁnite set independent of H. For every such y we consider the (m − 1)-
dimensional subtorus Γy ⊂ Γ given by the connected component of the identity in the group
deﬁned by the equation Xy = 1 in Γ. Note that the lattice associated to such a group is
Zy + ΛΓ ⊂ ΛH , so H is contained in the group. Since however H is connected, it must be
contained in the connected component of the identity; in other words, Γy ⊃ H.

We may now apply the inductive assumption (with respect to m), with Γy in place of Γ.
Observe that, since there are only ﬁnitely many y to consider, only ﬁnitely many Γy may arise in
this way. Also, if H ⊂ Γy is maximal for Γ (relative to u), a fortiori it is maximal for Γy (again
relative to u), concluding the proof. (cid:1)

We now complete the proof of Theorem 2, by recalling:
THEOREM 6. – Given a torus H, there exists an algebraic set UH ⊂ Gn

m whose points are
pairwise inequivalent modulo H, and such that F (X) vanishes on a coset uH if and only if
there exists u(cid:3) ∈ UH with uH = u(cid:3)H.

The proof is implicit in the proof of [1, Theorem 1(a)], since by Proposition 2 the set of

u ∈ Gn

m such that F (X) vanishes on uH is an algebraic set. (cid:1)

3. Proof of Theorem 1

A fundamental tool will be a consequence of the Subspace Theorem, proved as Theorem 4

in [3]. For the reader’s convenience we recall the result as the following

LEMMA 2. – Let K be a number ﬁeld, S a ﬁnite set of absolute values of K containing the
archimedean ones, ν be an absolute value from S, (cid:6) be a positive real number, N (cid:1) 0 an integer.
Finally, let c0, . . . , cN ∈ ¯K ∗. For δ > (N + 2)(cid:6), there are only ﬁnitely many (N + 1)-tuples
w = (w0, . . . , wN ) ∈ (K ∗)N +1 such that the inequalities

(i) hS(wi) + hS(w−1
(ii) |c0w0 + c1w1 + · · · + cN wN |ν < (H(w0)HS(w0)N +1)−1 ˆH(w)−δ hold and no subsum

) < (cid:6)h(wi) for i = 1, . . . , N ,

i

of the ciwi involving c0w0 vanishes.

We shall also need a result in the theory of S-unit equations, which is essentially a

reformulation of a theorem of Evertse.

LEMMA 3. – Let K, S, N be as above, and let 0 < d < 1/(N + N 2). Then there exists a
ﬁnite set Q ⊂ K ∗ such that, for all solutions w = (w1, . . . , wN ) ∈ (K ∗)N of the equation
w1 + · · · + wN = 0 satisfying hS(wi) + hS(w−1
) < dh(wi) for i = 1, . . . , N , there exist indices
i
1 (cid:2) r < s (cid:2) N , such that wr/ws ∈ Q.

Proof. – Without loss of generality we may assume that there is no proper nonempty vanishing
subsum of the wi. In fact, we may otherwise consider just the wi appearing in a vanishing
subsum, since all the assumptions plainly remain valid for this subset.

4e SÉRIE – TOME 38 – 2005 – N

◦ 1

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

87

We enlarge S so that there exists a system Σ of integral ideals in K, representatives for the
ideal classes, and made up of prime ideals in S. For every w as above, let J be the minimal
integral ideal such that Jw1, . . . , JwN are contained in OS. Let I ∈ Σ be in the same class of J
and let λ ∈ K be a generator for I −1J . It is known that, multiplying if necessary λ by a unit, we
may assume that h(λ) (cid:2) hS(w1) + · · · + hS(wN ) + D, where D depends only on the regulator
of K.

We put xi = λwi. The xi are S-integers satisfying the equation x1 + · · · + xN = 0. Also, we

have

(cid:3)

N(cid:3)

v∈S

i=1

log |xi|v (cid:2) N h(λ) −

(cid:3)

N(cid:3)

log |wi|v

(cid:2) N h(λ) +

v /∈S
N(cid:3)

i=1

(cid:7)

hS

i=1

(cid:8)

w−1
i

(cid:2) (N d + N 2d)h(w) + N D.

Put δ := N d + N 2d < 1. We apply the theorem of Evertse appearing at p. 91 of [7]. The
assumptions for that theorem are veriﬁed, since in the notation of that theorem the vector
(x1, . . . , xN ) is (exp(N D), δ, S)-admissible and since we have remarked that we may assume
that no proper subsum vanishes. We conclude that the projective point

has ﬁnitely many possibilities, concluding the proof. (cid:1)

(x1 : . . . : xN ) = (w1 : . . . : wN )

Now to the proof of the theorem. We ﬁx a positive integer B; later on we shall choose it to be

large enough for our purposes.

We consider the set of monomials Xi such that (cid:2)i(cid:2) (cid:2) B and ai (cid:10)= 0. We let N be the number
of such monomials and choose a numbering M1, . . . , MN of them. Further, if Mr = Xi we put
cr := ai and we put c0 = −1.

For any given (large) positive integer h, we put (dropping the subscript h from the w’s)

w0 := f (xh),

wj := Mj(xh),

j = 1, 2, . . . , N.

We go on by proving a ν-adic bound for the sum c0w0 + · · · + cN wN .

Since f converges near the origin, we have a bound |ai|ν (cid:2) C1ρ(cid:4)i(cid:4), where C1, ρ are suitable
positive real numbers. We also recall that (cid:2)xh(cid:2)ν tends to 0. We assume in the sequel that h is so
large that 2ρ

(cid:2)xh(cid:2)ν < 1. Then we have

(cid:9)

(3.1)

|c0w0 + · · · + cN wN |ν (cid:2) C1

(cid:3)

(cid:7)

ρ(cid:2)xh(cid:2)ν

(cid:8)(cid:4)i(cid:4) (cid:2) C2(cid:2)xh(cid:2)B/2

ν

,

(cid:4)i(cid:4)>B

where C2 = C1

(cid:1)

i 2−(cid:4)i(cid:4) (the sum being convergent).

In order to apply Lemma 2 (for a suitable δ), we proceed to estimate the terms H(w0), HS(w0)

We shall use assumption (2) of Theorem 1, saying that ˆH(xh) is bounded above by positive

and ˆH(w).

powers of (cid:2)xh(cid:2)−1
ν .

We ﬁx (cid:6) = 1/BN 2 and put δ = (N + 3)(cid:6). For the rest of the proof, C3, C4, . . . will denote

positive numbers independent of B or h.

First, by assumption (4) (and (2)), we have for large h

H −1(w0) (cid:1) (cid:2)xh(cid:2)C3
ν .

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE

88

P. CORVAJA AND U. ZANNIER

By assumption (3), we have (for large h)

H −1

S (w0) (cid:1) (cid:2)xh(cid:2)(cid:3)
ν.

Finally, by (4) (and (2)), we get, recalling that w = (w0, w1, . . . , wN ),

ˆH −1(w) (cid:1) (cid:2)xh(cid:2)C4BN

ν

.

Combining all these estimates, we obtain

(cid:7)

H(w0)HS(w0)N +1

(cid:8)−1 ˆH(w)−δ (cid:1) (cid:2)xh(cid:2)C3+(N +1)(cid:3)+C4BN δ

ν

.

Recalling our choices of δ and (cid:6), we ﬁnd that the exponent of (cid:2)xh(cid:2)ν in the last inequality is
bounded above by a number C5 independent of B or h. Therefore, in view of Eq. (3.1), the
assumption (ii) for the above lemma (with the present choice of (cid:6) and δ) is veriﬁed for all large
h, provided B has been chosen larger than 2C5.

Also, assumption (i) of the lemma (with the present choice of (cid:6)) is veriﬁed for all large h. In

fact, take any monomial w in xh, which we write as w = xa1
h1
(cid:1)

· · · xan

hn, with ai (cid:1) 0. We have

(cid:10)

|w|ν =

|xhi|ai
ν

(cid:2) (cid:2)xh(cid:2)

ν

ai

i

.

It follows from Liouville inequality and from the fact that ˆH(xh) (cid:2) (cid:2)xh(cid:2)−C6

ν

that

i

H(w) (cid:1) |w|−1
ν

(cid:1) (cid:2)xh(cid:2)
(cid:1)

(cid:1)

ai

i

−
ν

(cid:1)

(cid:1) ˆH(xh)C6

ai .

i

Now, observe that hS(w) + hS(w−1) (cid:2)
right side is o(
bound for H(w).

i ai(hS(xhi) + hS(x−1
hi )). By our assumptions the
i aih(xhi)). In turn, this quantity is o(h(w)), in view of the previous lower

(cid:1)

We conclude that, for all large h, a suitable subsum of the cjwj involving c0w0 vanishes.
Since there are only ﬁnitely many subsums to consider, we may assume in the sequel that the
same subsum occurs for all h.

Let P (X) be the polynomial corresponding to such a subsum; namely,

P (X) =

(cid:3)

j∈J

cjMj(X)

for some J ⊂ {1, . . . , N }. Then, putting g(X) := f (X) − P (X) we have that

g(xh) = f (xh) − P (xh) = −c0w0 −

(cid:3)

j∈J

cjwj = 0

for large h.

The theorem will then follow immediately by applying the following proposition (which may

have some independent interest) to the power series g(X).

(cid:1)

PROPOSITION 3. – Let f (X) =

converging in a neighborhood of the origin in Cn

i aiXi be a power series with algebraic coefﬁcients in Cν
ν . Let S and xh = (xh1, . . . , xhn) (h = 1, 2, . . .)

4e SÉRIE – TOME 38 – 2005 – N

◦ 1

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

89

be a sequence satisfying (1), (2) of Theorem 1. Assume that for every ﬁxed positive B, we have

(cid:11)
(cid:11)
(cid:11)
(cid:11)f (xh)

(cid:7)
ν = O

(cid:8)

.

(cid:2)xh(cid:2)B
ν

Then all but ﬁnitely many of
u1H1, . . . , urHr on which f vanishes.

the elements xh lie in the union of ﬁnitely many cosets

Moreover the tori H1, . . . , Hr may be chosen to depend only on f and not on the sequence

{xh}.

In particular, f (xh) is forced to be eventually 0.

Proof of proposition. – The idea of the proof is roughly as follows. Using Lemmas 2, 3, one
can show that if f is not identically zero, then the set {xh} may be split in a ﬁnite union of
sets, each set being contained in a proper coset passing through 0. Then one can argue with the
restriction of f to each coset, iterating the method whenever f does not vanish identically on
the coset. At each step the dimension of the relevant coset decreases, so we eventually end up
with the union of ﬁnitely many cosets, on which f vanishes, containing our original sequence.
Actually, the proof may be shortened and one can just deal with the ﬁnal step. This motivates the
following deﬁnition:

We say that a coset uH is minimal with respect to a set {zh}h∈N ⊂ uH if there do not exist

proper sub-cosets u1H1, . . . , urHr ⊂ uH such that {zh}h∈N is contained in

For dimensional reasons, it is clear that the set {xh} may be partitioned in a ﬁnite number
of sets Yj , j = 1, . . . , s, contained respectively in cosets vjHj passing through 0 and minimal
m is already minimal with respect to {xh}.) Plainly, if a single
with respect to Yj . (Possibly Gn
xh ∈ vjH, then we may choose vj = xh. Therefore, without loss of generality, we may assume
that all the involved vj are deﬁned over K.

To prove the proposition, it thus sufﬁces to prove that if a coset uH is minimal with respect to

an inﬁnite subsequence of {xh}, then f vanishes on uH. We proceed to prove this claim.

To save notation, we may assume that uH is minimal with respect to {xh} and, as we have

just remarked, we may choose u ∈ Gn

m(K).

(cid:1)

We begin to choose a normal form for f (uX) with respect to H, in the sense of Deﬁnition 3.
C aC(u)XC , where C runs through the
Namely, if f (X) =
classes of monomials with respect to H, the XC are a set of representative monomials for the
equivalence classes and

i aiXi, we write g(X) =

(cid:1)

(cid:4)
r
i=1 uiHi.

(cid:3)

aC(u) =

Xi∈C

aiui.

This function g(X) converges ν-adically near the origin and veriﬁes g(x) = f (ux) for x ∈ H,
x near the origin.

We put yh := u−1xh, noting at once that the yh verify (1) and (2) of Theorem 1. Also, we
have g(yh) = f (xh) (both series converge for large h), whence in particular, for all positive B
we have

(cid:11)
(cid:11)
(cid:11)g(yh)
(cid:11)

(cid:7)
ν = O

(cid:8)
.

(cid:2)yh(cid:2)B
ν

The proof now runs quite similarly to what we have already seen, and we shall be a little more

sketchy. As before, we ﬁx a sufﬁciently large positive integer B.

We consider the set of monomials XC of partial degrees (cid:2) B and such that aC(u) (cid:10)= 0. If this
set is empty, then f vanishes on uH and we are done. We then let N + 1 > 0 be the number of
such monomials and choose a numbering M0, . . . , MN of them. Further, if Mr = XC we put
cr := aC(u).

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE

90

P. CORVAJA AND U. ZANNIER

For any given (large) positive integer h, we put (dropping the subscript h)

wj := Mj(yh),

j = 0, 1, . . . , N.

We go on by proving a ν-adic bound for the sum c0w0 + · · · + cN wN .

Since g converges near the origin, we have a bound |aC(u)|ν (cid:2) A1ρdeg XC , where A1, ρ are

suitable positive real numbers. For large enough h, we have

(3.2)

|c0w0 + · · · + cN wN |ν (cid:2)

(cid:11)
(cid:11)
(cid:11)
(cid:11)g(yh)

ν + A1

(cid:3)

(cid:7)

ρ(cid:2)yh(cid:2)ν

(cid:8)(cid:4)i(cid:4) (cid:2) A2(cid:2)yh(cid:2)B/2

ν

,

(cid:4)i(cid:4)>B

for a suitable A2 independent of h. (For the last inequality we have used that g(yh) is small.)

We shall now apply Lemma 2, estimating the various involved heights. In the present
application, it will be noted that w0 has not a special role, since it is automatically an almost
S-unit (rather than an almost S-integer).

We ﬁx (cid:6) = 1/BN 2 and put δ = (N + 3)(cid:6). For the rest of the proof, A3, A4, . . . will denote

positive numbers independent of B or h.

For large h we have, by (2) in the statement of Theorem 1 (and of the present proposition),

H −1(w0) (cid:1) (cid:2)yh(cid:2)A3

ν

and by (1) of Theorem 1 (again for large h)

H −1

S (w0) (cid:1) (cid:2)yh(cid:2)(cid:3)
ν.

Further, we get by (2), recalling that w = (w0, w1, . . . , wN ),

ˆH −1(w) (cid:1) (cid:2)yh(cid:2)A4BN

ν

.

Combining all these estimates, we obtain

(cid:7)

H(w0)HS(w0)N +1

(cid:8)−1 ˆH(w)−δ (cid:1) (cid:2)yh(cid:2)A3+(N +1)(cid:3)+A4BN δ

ν

.

Recalling our choices of δ and (cid:6), we ﬁnd that the exponent of (cid:2)yh(cid:2)ν in the last inequality is
bounded above by a number A5 independent of B or h. Therefore, in view of Eq. (3.2), the
assumption (ii) for Lemma 2 (with the present choice of (cid:6) and δ) is veriﬁed for all large h,
provided B has been chosen larger than 2A5.

Also, assumption (i) of the lemma (with the present choice of (cid:6)) is veriﬁed for all large h: this

is in fact an immediate consequence of assumption (1) of Theorem 1.

We conclude that for all large h, a suitable subsum of the cjwj vanishes. Since there are only
ﬁnitely many subsums to consider, we may assume in the sequel that the same subsum occurs
for all h.

Write the vanishing subsum in the form ci1wi1 + · · · + cik wik = 0. We apply the lemma of
Evertse (i.e. Lemma 3) to this equation, writing N in place of k and w = (ci1 wi1, . . . , cik wik ).
The assumptions are certainly veriﬁed for large h, e.g. by choosing d = 1/2(N + N 2).
In our original notation, we conclude that there exist a ﬁnite set Q and indices r, s, with

0 (cid:2) r < s (cid:2) N , such that crwr/csws ∈ Q.

For any ﬁxed choice of r < s and of q ∈ Q, the equation Mr(y)/Ms(y) = qcs/cr deﬁnes in
H a proper sub-coset of H. In fact, note that the relevant monomials are pairwise inequivalent
modulo H.

4e SÉRIE – TOME 38 – 2005 – N

◦ 1

S-UNIT POINTS ON ANALYTIC HYPERSURFACES

91

Since wj equals Mj(yh), we have proved that the sequence {yh} is contained in a ﬁnite union
of proper sub-cosets of H, whence {xh} is contained in a ﬁnite union of proper sub-cosets of
uH. This contradicts the minimality of uH with respect to {xh} and concludes the proof of the
ﬁrst part of the proposition (which sufﬁces to imply Theorem 1).

To prove the proposition completely, we note that, enlarging the cosets if necessary, we may
assume that they are maximal for f in the sense of Deﬁnition 4. Now it sufﬁces to apply
Theorem 2. (cid:1)

4. Proof of remaining statements

Proof of corollary. – Since O∗

S and
where ξ ∈ O∗
S has ﬁnitely many possibilities; hence in what follows we assume that ξ is ﬁxed.
Writing xizd in place of xi we easily see that it sufﬁces to prove the conclusion assuming that
x1 = ξ is ﬁxed. Note that this substitution leaves condition (i) unchanged.

S is ﬁnitely generated we may write x1 = zdξ where z ∈ O∗

√
We shall apply Theorem 1 with f (X) = d

ξ + X2 + · · · + Xn, as a Taylor series at the point
ξ, for some given determination of the dth root of ξ. Note that for any of the points (x2, . . . , xn)
in question, the value of f is in OS, for a suitable determination of the dth root of ξ (because
then the value coincides with yx). We may assume that the same determination holds for all of
the points.

Conditions (1), (3), (4) of Theorem 1 are automatically veriﬁed. Also, condition (2) follows
from the present condition (i). Let then uH be one of the ﬁnitely many translates in the
conclusion of Theorem 1, whose union contains all the points (x2, . . . , xn); note that here we
are working in Gn−1
m . Then f (X) = P (X) on uH, where P ∈ K[X2, . . . , Xn]. Because of the
deﬁnition of f , this means that on uH the identity P d(X2, . . . , Xn) = ξ + X2 + · · · + Xn holds.
(Recall that the “restriction” is interpreted formally.)

To read the identity in terms of the original coordinates, replace now Xj by Xjξ/X1. The coset
m; if uH contains (x2, . . . , xn) then u(cid:3)H (cid:3) contains (x1, . . . , xn).

uH becomes a coset u(cid:3)H (cid:3) in Gn
Also, multiplying the identity by X1 we get

X1 + · · · + Xn = ξ−1X1P d

(cid:12)

X2ξ
X1

, . . . ,

(cid:13)

,

Xnξ
X1

valid on u(cid:3)H (cid:3). This proves the corollary. (cid:1)

Proof of Theorem 3. – It is immediately seen that this follows from Proposition 3. In
fact, assumption (1) of Theorem 1 is automatic, because we are dealing with S-unit points.
Assumption (2) appears in the statement, and ﬁnally the growth condition of f (xh) is also
implied by the vanishing of these numbers, which is assumed in Theorem 3. Now, the conclusion
of Proposition 3 yields the conclusion of Theorem 3, since the ﬁnitely many exceptions may be
viewed as translates of the trivial 0-dimensional torus. (cid:1)

REFERENCES

[1] BOMBIERI E., ZANNIER U., Algebraic points on subvarieties of Gn

m, Internat. Math. Res. Notices 7

(1995) 333–347.

[2] BOMBIERI E., ZANNIER U., Heights of algebraic points on subvarieties of abelian varieties, Ann.

Scuola Norm Sup. Pisa Cl. Sci. XXIII (4) (1996) 4.

[3] CORVAJA P., ZANNIER U., Some new applications of the subspace theorem, Compositio Math. 131

(2002) 319–340.

ANNALES SCIENTIFIQUES DE L’ÉCOLE NORMALE SUPÉRIEURE

92

P. CORVAJA AND U. ZANNIER

[4] CORVAJA P., ZANNIER U., On the diophantine equation f (am, y) = bn, Acta Arith. 94 (1) (2000)

25–40.

[5] LAURENT M., Équations diophantiennes exponentielles, Inv. Math. 78 (1984) 299–327.
[6] MASSER D., A vanishing theorem for power series, Inv. Math. 67 (1982) 275–296.
[7] NISHIOKA K., Algebraic independence by Mahler’s method and S-unit equations, Compositio Math. 92

(1994) 87–110.

[8] SCHMIDT W.M., Heights of points on subvarieties of Gn
1994, Cambridge Univ. Press, LMS, 1996, pp. 199–213.

m, in: David S. (Ed.), Number Theory 1993–

[9] ZANNIER U., Some Applications of Diophantine Approximation to Diophantine Equations, Editrice

Forum, Udine, 2003.

(Manuscrit reçu le 11 décembre 2003 ;
accepté le 21 septembre 2004.)

Pietro CORVAJA
Dip. di Matematica e Informatica,
Via delle Scienze,
33100 Udine, Italy
E-mail: corvaja@dimi.uniud.it

Umberto ZANNIER
Scuola Normale Superiore,
Piazza dei Cavalieri, 7,
56100 Pisa, Italy
E-mail: u.zannier@sns.it

4e SÉRIE – TOME 38 – 2005 – N

◦ 1

