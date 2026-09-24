arXiv:math/0311030v2 [math.NT] 22 Apr 2004

A lower bound for the height of a rational function at S-unit points Pietro Corvaja Umberto Zannier

Abstract. Let a,b be given multiplicatively independent positive integers and let ǫ &gt; 0. In a recent paper written jointly also with Y. Bugeaud we proved the upper bound exp(ǫn) for gcd(an − 1,bn − 1); shortly afterwards we generalized this to the estimate gcd(u − 1,v − 1) &lt; max(|u|,|v|)ǫ, for multiplicatively independent S-units u,v ∈ Z. In a subsequent analysis of those results it turned out that a perhaps better formulation of them may be obtained in terms of the language of heights of algebraic numbers. In fact, the purposes of the present paper are: to generalize the upper bound for the g.c.d. to pairs of rational functions other than {u − 1,v − 1} and to extend the results to the realm of algebraic numbers, giving at the same time a new formulation of the bounds in terms of height functions and algebraic subgroups of G2m.

AMS Classiﬁcation: 11J25. Key words: Lower bounds for the height, Subspace Theorem, Linear tori.

- §1 Introduction. Let a,b be given multiplicatively independent positive integers and let ǫ &gt; 0. In the paper [1] a nearly best-possible upper bound exp(ǫn) for g.c.d.(an − 1,bn − 1) was proved, as the integer n tends to inﬁnity. In the subsequent paper [6] we observed (see Remark 1) that the combination of those arguments with [1] yields a generalization, where an,bn are replaced by multiplicatively independent S-units u,v ∈ Z. Namely the upper bound g.c.d.(u − 1,v − 1) &lt; max(|u|,|v|)ǫ holds with ﬁnitely many exceptions. (Full details for this can be obtained in a straightforward way from [1] and [6], as is done in [13] and [4].)


In a subsequent analysis of those results it turned out that a perhaps better formulation of them may be obtained in terms of the language of heights of algebraic numbers. This also suggested an extension to general number ﬁelds. Finally, in view of possible applications (like e.g. the one in [6], where a conjecture about the greatest prime factor of (ab + 1)(ac + 1) was settled) we have tried to replace u − 1,v − 1 with more general functions.

In fact, the purposes of the present paper are:

- (i) to generalize the upper bound for the g.c.d. to pairs of rational functions other than {u − 1,v − 1}

and

- (ii) to extend the results to the realm of algebraic numbers, giving at the same time a new formulation


of the bounds in terms of height functions and algebraic subgroups of G2m.

More precisely, note that a “good” upper bound for the g.c.d. of two integers amounts to a lower bound for the height of their ratio, essentially by their maximum height. With this in mind, we seek lower bounds for the height h(ϕ(u,v)), where ϕ is a rational function and u,v run along S-units in a number ﬁeld, for a ﬁnite set S. Equivalently, we may let (u,v) run through a ﬁnitely generated group Γ ⊂ G2m(Q). Our main results will give, under suitable assumptions, the expected lower bounds, with the possible exceptions of the pairs (u,v) contained in a ﬁnite union of proper algebraic subgroups (or translates) of G2m: these kind of subvarieties are certainly relevant in the context; for instance, a pair (u,v) lies in some proper algebraic subgroup of G2m if and only if u,v are multiplicatively dependent.

Before stating the results we observe that analogous investigations, from the quantitative point of view appear in [2] (for the gratest prime factor of (ab + 1)(ac + 1)(bc + 1)) and [3] (where some results of [7] are in part quantiﬁed).

We immediately proceed to give the formal statements.

Theorem 1. Let Γ ⊂ G2m(Q) be a ﬁnitely generated group, p(X,Y ),q(X,Y ) ∈ Q[X,Y ] be non constant coprime polynomials and suppose that not both of them vanish at (0,0). For every positive ǫ, the Zariski closure of the set of solutions (u,v) ∈ Γ to the inequality

h

- p(u,v)

- q(u,v)


&lt; h(p(u,v) : q(u,v) : 1) − ǫ · max{h(u),h(v)} (1.1)

is the union of ﬁnitely many translates of 1-dimensional subtori of G2m which can be eﬀectively determined and a ﬁnite set.

Note that, since h(x : y : 1) ≥ max{h(x),h(y)}, in (1.1) we can replace h(p(u,v) : q(u,v) : 1) with max{h(p(u,v)),h(q(u,v))} (but this would lead to a weaker statement). Also, we could have replaced (1.1) with the equivalent inequality

log− max{|p(u,v)|µ,|q(u,v)|µ} &lt; −ǫ max{h(u),h(v)}, (1.2)

µ∈MK

where log−(·) stands for min{0,log(·)}. (See the beginning of next section for conventions about valuations.)

Actually, the proof will go through (1.2) and we shall show later the equivalence. Note that the left side of (1.2) is an analogue of the g.c.d. (in a sense which considers also archimedean valuations), and for rational integers it is precisely its logarithm.

Theorem 1 easily implies the following corollary:

Corollary 1. Let Γ be as before. Then for multiplicatively independent pairs (u,v) ∈ Γ the height of the ratio (u − 1)/(v − 1) veriﬁes the asymptotic equivalence, as max{h(u),h(v)} → ∞:

h((u − 1)/(v − 1)) ∼ h(1 : u : v).

Note that, as before, this is (essentially) equivalent to the upper bound

log− max{|u − 1|µ,|v − 1|µ} &gt; −ǫ · max{h(u),h(v)}, (1.3)

µ∈MK

valid for all ǫ and all multiplicatively independent pairs (u,v) ∈ Γ apart a ﬁnite set depending on ǫ and Γ. Also, the main results of [1] and [6] are immediate consequences of this Corollary.

Our most general result is the following

Main Theorem. Let f(X,Y ) ∈ Q(X,Y ) be a rational function and Γ ⊂ G2m(Q) be a ﬁnitely generated subgroup. Denote by T1(X,Y ),...,TN(X,Y ) the monomials appearing in the numerator and denominator of f(X,Y ) and suppose that 1 ∈ {T1,...,TN}. Then for every ǫ &gt; 0 the Zariski closure of the set of solutions (u,v) ∈ Γ of the inequality

h(f(u,v)) &lt; (1 − ǫ)max{h(T1(u,v)),...,h(TN(u,v))} (1.4)

is a ﬁnite union of translates of proper subtori of G2m. Also, outside a ﬁnite union of translates of proper subtori of G2m, one has

h(v) 2 degX f

h(u) 2 degY f

. (1.5)

,

h(f(u,v)) &gt; (1 − ǫ)max

We shall now explain the strategy behind our proofs. For instance, to prove our Main Theorem above, observe ﬁrst that we can reduce to the case when f is deﬁned over a number ﬁeld K and Γ is the group (OS×)2 of points whose coordinates are S-units for a certain ﬁxed ﬁnite set of places S ⊂ MK. Now, put f(X,Y ) = pq((X,YX,Y)), where p,q ∈ K[X,Y ] are coprime polynomials; for every point (u,v) ∈ K2, where f is deﬁned, the height of f(u,v) is h(f(u,v)) = h(p(u,v) : q(u,v)). Hence it veriﬁes

h(f(u,v)) =

=

log max{|p(u,v)|µ,|q(u,v)|µ}

µ∈MK

log+ max{|p(u,v)|µ,|q(u,v)|µ} +

µ∈MK

µ∈MK

log− max{|p(u,v)|µ,|q(u,v)|µ}

where log+(·) = max{0,log(·)} and log−(·) = min{0,log(·)}. Hence

h(f(u,v)) ≥ max{h(p(u,v)),h(q(u,v))} −

µ∈MK

log− max{|p(u,v)|µ,|q(u,v)|µ}.

log− max{|p(u,v)|µ,|q(u,v)|µ}. These estimates are the object of Propositions 1 and 4 and will be proved by using in an essential way the Subspace Theorem. While the techniques to prove lower bounds like in Proposition 1 are well known, to prove upper bounds as in Proposition 4 we need a new method, introduced in [5] and developed in [1] and [6], which consists in applying the Subspace Theorem to suitable linear combinations of S-units and S-integers.

We then need lower bounds for max{h(p(u,v)),h(q(u,v))} and for µ∈M

K

Acknowledgements. After the present paper was written, Prof. J. Silverman kindly sent us a preprint exploring related questions. Concerning the formulations in terms of heights, he goes further than us, relating with certain cases of Vojta’s conjecture: for instance he proves that Corollary 1 follows from the Vojta conjecture suitably applied to the blow-up of P21 at one point. A paper of Silverman in this respect is expected soon.

The authors are grateful to the referee for his comments.

- §2 Proofs. We start by recalling the deﬁnitions: log+ x := max{0,logx}, log− x := min{0,logx} x &gt; 0.


Note that these functions are nondecreasing.

In the sequel, K will denote a number ﬁeld, MK the set of places of K, M0 the subset of ﬁnite places; for a ﬁnite subset S ⊂ MK containing all archimedean places, let us denote by OS the ring of S-integers and by OS× its group of units (S-units). For a place µ ∈ MK, let us denote by | · |µ the corresponding absolute value, normalized with respect to K, i.e. in such a way that the product formula holds, and the absolute Weil height reads H(x) = exp(h(x)) = µ max{1,|x|µ}. For a point x = (x1,...,xn) ∈ Kn and a place µ ∈ MK, put |x|µ = maxi |xi|µ. For a point x = (x1 : ... : xn) ∈ Pn−1(K), put H(x) = µ max{|x1|µ,...,|xn|µ} =

µ |x|µ (where in the last term the point x is considered in Kn), and call it the height of the point x; note that it is well deﬁned in view of the product formula.

We beging by stating the so called Subspace Theorem, which represents the main technical tool in the present proofs.

Subspace Theorem. Let S be a ﬁnite set of absolute values of a number ﬁeld K, including the archimedean ones. For µ ∈ S, let L1,µ,...,LN,µ be linearly independent linear forms in N variables, deﬁned over K; let δ &gt; 0. Then the solution P = (x1,...,xN) ∈ KN \ {0} to the inequality

N

i=1

µ∈S

|Lj,µ(P)|µ |P|µ

&lt; H(P)−N−δ

are contained in ﬁnitely many proper subspaces of KN. For a proof, see [11,12]. In the sequel, we shall also make use of the following two lemmas:

- Lemma 1. Let K˜ be a number ﬁeld, ϕ(T) ∈ K˜(T) be a rational function of degree d. Then for t ∈ K˜, H(ϕ(t)) ≫ H(t)d,


where the constant appearing implicitely in the symbol ≫ can be eﬀectively determined.

The proof of Lemma 1 can be found for instance in [9]: it is a very particular case of Theorem B.2.5 of [9].

- Lemma 2. Let {T1(X,Y ),...,TM(X,Y )} be a set of non constant monomials in X,Y and suppose that degX Ti ≤ d1,degY Ti ≤ d2 for i = 1,...,M. Suppose also that the intersection of the M subgroups deﬁned by the equations Ti(X,Y ) = 1 is zero-dimensional. Let (u,v) ∈ (K×)2 be an algebraic point of G2m. Then


- 1

- 2


max{h(T1(u,v)),...,h(TM(u,v))} ≥

max

h(u) d2

,

h(v) d1

.

Proof. Denote by T ⊂ Z2 the set of exponents (i,j) appearing in the monomials T1,...,TM. The group generated by T in Z2 is of rank two by our assumption. Hence the set T contains two linearly independent points (i1,i2),(j1,j2). Hence Xd = (Xi

)−i

Y j

(Xj

)j

Y i

where d = i1j2 − i2j1 = 0. By substituting X,Y by u,v and considering the corresponding height one obtains

2

2

1

2

2

1

vi

|d| · h(u) ≤ |j2| · h(ui

1

) + |i2| · h(uj

1

2

) ≤ 2d2 max{h(ui

vj

1

2

vj

),h(uj

vi

)}.

2

1

2

Hence the maximum of the heights of the monomials is bounded from below by 12 hd(u)

. Of course the analogous inequality holds for h(v), thus proving the lemma.

2

The following proposition is essentially a corollary of Evertse’s paper [8]. For the readers’ convenience, we give here a complete proof.

- Proposition 1. Let S ⊂ MK and Γ ⊂ G2m(Q) be as above, f(X,Y ) ∈ K[X,Y,X−1,Y −1] be a regular function on G2m. Denote by T1(X,Y ),...,TN(X,Y ) the monomials in X,X−1,Y,Y −1 which appear in f and suppose that 1 ∈ {T1,...,TN}. Let ǫ &gt; 0 be ﬁxed. Then the solutions (u,v) ∈ Γ to the inequality


h(f(u,v)) &lt; (1 − ǫ)max{h(T1(u,v)),...,h(TN(u,v))} (2.1)

lie in the union of ﬁnitely many translates of 1-dimensional subtori of G2m, which can be eﬀectively determined, and a ﬁnite set. The same conclusion holds for the solutions to the inequality

log− |f(u,v)|µ &lt; −ǫ max{h(u),h(v)}. (2.2)

µ∈S

The idea of the proof is two-fold: ﬁrst, by an application of the Subspace Theorem, we obtain that the solutions to the above inequality belong to the union of ﬁnitely many proper subgroups. Then, a Liouvilletype argument enables to bound the degree of the minimal equations satisﬁed by any solution.

- Proof of Proposition 1. We shall ﬁrst prove our contention for the solutions to the inequality (2.1). Let us write


ai,jXiY j = b1T1 + ... + bNTN

f(X,Y ) =

(i,j)∈T

where T ⊂ Z2 is a ﬁnite set of cardinality N and, for (i,j) ∈ T, ai,j ∈ K× are nonzero algebraic numbers in K ordered as b1,...,bN.

We ﬁrst treat the (easier) case where T is contained in a line of Z2. In this case, there exists a rational function ϕ(T) ∈ K[T, T1 ] and a pair (i0,j0) such that identically

vj

f(u,v) = ϕ(ui

).

0

0

vj

Also, for (u,v) ∈ G2m(K), deg(ϕ) · h(ui

) ≥ max{h(T1(u,v)),... ,h(TN(u,v))}. So, by Lemma 1, there exists a computable constant c such that for all (u,v) ∈ G2m(K)

0

0

h(f(u,v)) ≥ max{h(T1(u,v)),...,h(TN(u,v))} − c. Then, if inequality (2.1) holds, the above lower bound gives

max{h(T1(u,v)),...,h(TN(u,v))} ≤ c/ǫ.

This implies that the pair (u,v) is contained in a ﬁnite translate of a subtorus of G2m deﬁned by an equation of the form

vj

ui

= λ

0

0

where λ ∈ K is an algebraic number with h(λ) ≤ c/ǫ. This implies our contention in that particular case. We now consider the generic case where the subset T ⊂ Z2 is not contained in a line. As we have already remarked, we can choose a ﬁnite set S of places of K containing the archimedean

ones such that the subgroup Γ is contained in (OS×)2. Now, for each solution (u,v) ∈ (OS×)2 of the inequality (2.1) and each µ ∈ S, let k(u,v;µ) be an index in {1,...,N} for which the quantity |Tk(u,v)|µ is maximal.

By partitioning the set of solutions of inequality (2.1) in at most N subsets, and working separately with each subset, we can suppose that for each µ ∈ S, k(u,v;µ) =: kµ does not depend on (u,v).

Let us deﬁne, for each µ ∈ S, N linearly independent linear forms in T1,...,TN as follows: for i = kµ, put Li,µ = Ti, while for i = kµ, put

Lk

µ,µ = b1T1 + ... + bNTN.

Note that for each µ ∈ S, the above deﬁned linear forms are indeed independent, since all coeﬃcients bi are nonzero.

For a solution (u,v) ∈ (OS×)2 of the inequality (2.1) we put P = P(u,v) = (T1(u,v),...,TN(u,v)) ∈ OSN, so that for each µ ∈ S we have Lk

µ,µ(P) = f(u,v). Note that, by Lemma 2 and the assumption that T is not contained in a line, the height of P tends to inﬁnity on every inﬁnite sequence of points (u,v) ∈ K2. We now consider the double product

N

|Li,µ(P)|µ |P|µ

; (2.3)

i=1

µ∈S

an application of the Subspace Theorem to the above double product will give what we want. We note that, since the coordinates of P are S-integers (in fact even S-units), the quantity µ∈S |P|µ equals the height H(P) of P. We can then rewrite the above double product as

N

|Li,µ(P)|µ |P|µ

= H(P)−N · (

i=1

µ∈S

µ∈S

|f(u,v)|µ) · (

µ∈S

N

|Ti(u,v)|µ) ·

i=1

µ∈S

µ,µ(u,v)−1|µ. (2.4)

|Tk

Clearly, the inequality µ∈S |f(u,v)|µ ≤ H(f(u,v)) holds and by assumption (2.1) we also have H(f(u,v)) &lt; max{H(T1(u,v)),...,H(TN(u,v))}1−ǫ. In turn, since by assumption 1 ∈ {T1,...,TN}, the height of P is larger then the maximum of the heights of its coordinates. Then from (2.1) it follows that H(f(u,v)) &lt; H(P)1−ǫ.

µ,µ(u,v)|µ is equal to the height H(P), by the choice of the kµ. Hence the double product (2.3) can be bounded as

Also the third factor in (2.4) equals 1 since all the Ti(u,v) are S-units. The last factor µ∈S |Tk

N

i=1

µ∈S

|Li,µ(P)|µ |P|µ

≤ H(P)−N−ǫ.

The Subspace Theorem, applied with δ = ǫ, asserts that the points P arising from the solutions (u,v) to the inequality (2.1) lie in ﬁnitely many hyperplanes. Then we obtain ﬁnitely many equations of the form ψj(u,v) = 0 (j = 1,...,M), such that: (i) ψj(X,Y ) (j = 1,...,M) are irreducible polynomials in K¯[X,Y ]; (ii) all but ﬁnitely many solutions of (2.1) satisfy one of these equations and (iii) each such equation has inﬁnitely many solutions in S-units (u,v) ∈ (OS×)2. By a Theorem of Lang [10, Tm. 7.3, p. 207], each equation ψj(X,Y ) = 0 deﬁnes a translate of a proper subtorus. Every translate of a proper subtorus is either a point or a curve deﬁned by an equation of the form

UpV q = w (2.5)

for coprime p,q and nonzero w ∈ K×. Our next goal is to show that the pairs (p,q) such that inﬁnitely many solutions of (2.1) satisfy the above equation (2.5) can be eﬀectively determined.

Fix such a translate, given by (2.5), and suppose it contains inﬁnitely many solutions (u,v) ∈ (OS×)2 to the inequality (2.1). For each (u,v) ∈ (OS×)2, write

u = tq, v = s−p

where t,s lie in a ﬁxed number ﬁeld K˜. The relation upvq = w can be rewritten as (t/s)pq = w; so that (t/s)p is a q-th root of w. Select one such root w. We obtain the parametrization

- u = tq
- v = wt−p


(2.6)

Then, using the above parametrization, we can write

f(u,v) = f(tq,wt−p) =: ϕ(t), (2.7) for a rational function ϕ(t) ∈ K˜(t).

Note that in our case the function ϕ(t) in (2.7) can be written as

ai,jwjtqi−pj =

cltl

ϕ(t) =

l∈Z

(i,j)∈T

where, for every l ∈ Z,

ai,jwj,

cl =

(i,j)∈T : qi−pj=l

the last sum running over those pairs (i,j) ∈ T with qi − pj = l. Since the degree d of ϕ(t) is at least max{|l| : cl = 0}, Lemma 1 implies that

h(f(u,v)) = h(ϕ(t)) ≥ max{|l| : cl = 0}h(t) + O(1)

Now, if l = qi − pj, for a pair (i,j) ∈ T, the height of the corresponding monomial uivj is |l|h(t) + O(1). Hence, if all the coeﬃcients cl, for l of the form l = qi − pj for at least one (i,j) ∈ T, are nonzero, we have the inequality

h(f(u,v)) ≥ max{h(T1(u,v)),...,h(TN(u,v))} + O(1)

which contradicts (2.1) for large values of max{h(T1(u,v)),...,h(TN(u,v))} (recall that by Lemma 2 such a maximum does tend to inﬁnity, so we indeed obtain a contradiction with the hypothesis that the given subgroups contains inﬁnitely many solutions of (2.1)). Hence some cl must vanish, which means that, after the substitution (2.6), some cancellation occurs among the monomials T1,...,TN. This fact implies that there exist two distinct pairs of exponents (i,j),(i′,j′) ∈ T such that qi − pj = qi′ − pj′, so (p,q) veriﬁes a (non trivial) equation of the form

q(i − i′) − p(j − j′) = 0.

Each such equation has exactely two solutions in coprime integers p,q ∈ Z, which can be eﬀectively determined. This proves the ﬁrst contention in Proposition 1.

We shall now obtain the same conclusion under assumption (2.2). Chosing linear forms as before, we arrive again at equality (2.4). As we have already remarked, the third factor equals 1, since Ti(u,v) are S-units for all i = 1,...,N. The product of the second and fourth factors in (2.4) can be rewritten as

(

|f(u,v)|µ)

µ∈S

µ∈S

µ,µ(u,v)−1|µ = 

|Tk



 

µ∈S

min{1,|f(u,v)|µ}

·

µ∈S

max{1,|f(u,v|µ)}

 ·

µ∈S

µ,µ(u,v)−1|µ.

|Tk

Clearly, for every µ ∈ S,

max{1,|f(u,v)|µ} ≤ max{1,|N|µ} · max{|b1|µ,...,||bN|µ} · |Tk

µ,µ(u,v)|µ,

so we have  

max{1,|f(u,v)|µ}

µ,µ(u,v)−1|µ = O(1).

|Tk



µ∈S

µ∈S

Now from (2.4) we obtain (recall that the third factor in (2.4) equals 1)

N

i=1

µ∈S

|Li,µ(P)|µ |P|µ

≪ H(P)−N ·

min{1,|f(u,v)|µ)}

µ∈S

where the constant implicit in the symbol ≪ does not depend on (u,v). The inequality (2.2) reads

min{1,|f(u,v)|µ)} &lt; max{H(u),H(v)}−ǫ.

µ∈S

Clearly, H(P) ≤ max{H(u),H(v)}D for a positive constant D (which can be taken to be 2 max{|i| + |j| : (i,j) ∈ T}). Then from the last displayed inequality we obtain

N

|Li,µ(P)|µ |P|µ

≪ H(P)−N−ǫ/D.

i=1

µ∈S

The Subspace Theorem, applied with δ = ǫ/(2D), say, asserts that all points P(u,v) are contained in the union of ﬁnitely many hyperplanes. The ﬁnal argument to obtain the conclusion is exactely the same as in the previous case, so we do not repeat it.

Our next goal is to prove an “explicit” version of Corollary 1, which will be used in the subsequent proofs of Theorem 1 and the Main Theorem. Corollary 1 can be refrased by saying that if the ratio (u − 1)/(v − 1) has “small” height, where u and v belong to a given ﬁnitely generated multiplicative group, then, apart ﬁnitely many exceptions, the pair (u,v) veriﬁes a multiplicative dependence relation, i.e. a relation of the form

up · vq = 1

for a vector (p,q) ∈ Z2 \ {(0,0)}. In other words, the point (u,v) ∈ G2m belongs to a one-dimensional subgroup. Note that if u and v are not both roots of unity, then vectors (p,q) ∈ Z2 such that the above relation holds form a rank-one subgroup. The following Proposition 2 quantiﬁes the above mentioned Corollary, in the sense that it permits to explicitely obtain the dependence relations satisﬁed by all but ﬁnitely many exceptions to the inequality (1.3).

- Proposition 2. Let K be a number ﬁeld, S a ﬁnite set of places as before and ǫ &gt; 0 a real number. All but ﬁnitely many solutions (u,v) ∈ (OS×)2 to the inequality


log− max{|u − 1|µ,|v − 1|µ} &lt; −ǫ · max{h(u),h(v)} (2.8)

µ∈MK

are contained in ﬁnitely many 1-dimensional subgroups of G2m which can be eﬀectively determined. Namely they are deﬁned by an equation of the form up = vq for coprime integers p,q with max{|p|,|q|} ≤ ǫ−1.

- Proof of Proposition 2. Let us suppose that (ui,vi) is an inﬁnite sequence in (OS×)2 verifying the above inequality (2.8). We shall prove the existence of ﬁnitely many pairs (p,q) ∈ Z2 \ {(0,0)} such that for all but ﬁnitely many indices, ui and vi veriﬁe one dependence relation of the form upvq = 1 (in particular for


all but ﬁnitely many indices, ui,vi are multiplicatively dependent). We shall later show how to bound the size of p and q. In the sequel, we will drop the index i for convenience of notation.

First of all, notice that by Ridout’s theorem (the case N = 2 of the above Subspace Theorem) for all but ﬁnitely many (u,v) ∈ Γ we have

min{1,|u − 1|µ} &gt; H(u)−ǫ, and

µ∈S

min{1,|v − 1|µ} &gt; H(v)−ǫ.

µ∈S

Hence we clearly have that apart ﬁnitely many pairs (u,v) ∈ (OS×)2

ǫ 2

log− max{|u − 1|µ,|v − 1|µ} &gt; −

µ∈S

· max{h(u),h(v)};

so all but ﬁnitely many solutions of (2.8) also verify

log− max{|u − 1|µ,|v − 1|µ} =

µ∈MK\S

ǫ 2

log max{|u − 1|µ,|v − 1|µ} &lt; −

µ∈MK\S

· max{h(u),h(v)}. (2.8′)

We can suppose (since the expressions (2.8) , (2.8’) are symmetric in u,v) that H(v) ≥ H(u). Let us denote by S+ (resp. S−), the subset of S made up of those absolute values µ such that |v|µ &gt; 1 (resp. |v|µ ≤ 1). Since there are only ﬁnitely many choices for the pair S+,S−, we can partition the solutions in a ﬁnite number of subsets for which S+ and S− are constant. From now on, we shall work separately with each subset.

Now the proof follows the same lines as [6]. Let (u,v) be a pair in (OS×)2, satisfying inequality (2.8’). We write, for a positive integer j,

uj − 1 v − 1

. (2.9) Note that

zj(u,v) = zj :=

zj = z1 · (uj−1 + ... + u + 1). (2.10) Fix an integer h &gt; 0 and consider the identity

1 v − 1

=

1 v

1 v

1 1 − v−1

=

·

v−h 1 − v−1

1 + v−1 + ... + v−h+1 +

.

Let us ﬁx a second integer k &gt; 0. Then for j ∈ {1,...,k} we obtain, on multiplying by uj − 1 in the above identity,

v−h−1 v − 1

zj = (uj − 1) · v−1 + v−2 + ... + v−h +

.

For µ ∈ S+, we then derive the inequality (in fact an equality)

|zj − ujv−1 − ... − ujv−h + v−1 + ... + v−h|µ ≤ |uj − 1|µ ·

|v|µ−h−1 |1 − v|µ

. (2.11)

We put N = hk + h + k; for convenience we shall write vectors in KN as x = (x1,...,xN) = (z1,...,zk,y0,1,...,y0,h,...,yk,1,...,yk,h).

In this notation we choose linear forms with integral coeﬃcients as follows. For j = 1,...,k, and µ ∈ S+, we put

Lj,µ = zj + y0,1 + ...y0,h − yj,1 − ... − yj,h, while, for (j,µ)  ∈ {1,...,k} × S+ we put

Lj,µ = xj.

Observe that for each µ ∈ S, the linear forms are indeed linearly independent. For a given pair (u,v) we also set

P = P(u,v) = (z1,...,zk,v−1,...,v−h,uv−1,...,uv−h,...,ukv−1 ...,ukv−h). Note that all the coordinates of P apart the ﬁrst k of them are S-units.

To apply the Subspace Theorem we have to estimate the double product Nj=1 µ∈S |Lj,µ|P(|P)|µ

at points P = P(u,v). First note that for j &gt; k,

µ

|Lj,µ(P)|µ = 1

µ∈S

since all the involved linear forms are projections on the coordinates, which are S-units. Then

N

|Lj,µ(P)|µ |P|µ

=

j=k+1 µ∈S

|P|−µN+k. (2.12)

µ∈S

Let now j be an index in {1,...,k}. For µ ∈ S−, we recall that Lj,µ(P) = zj = (uj − 1)/(v − 1), so in particular

|uj − 1|µ |v − 1|µ

|Lj,µ(P)|µ |P|µ

· |P|−µ1. (2.13) For µ ∈ S+ we use (2.11) which gives, since Lj,µ(P) coincides with the left side term of (2.11),

≤

|v|−µh |1 − v|µ

|Lj,µ(P)|µ ≤ |uj − 1|µ ·

so, since |uj − 1|µ ≤ max{1,|2|µ} · max{1,|u|µ}j,

1 |1 − v|µ

|Lj,µ(P)|µ |P|µ

≤ max{1,|2|µ} · max{1,|u|µ}j ·

Then, from (2.13), (2.14), we have

· |v|−µh · |P|−µ1. (2.14)

k

· |P|−µ1

 · 

≤ 

|v|−µh

k

k

|Lj,µ(P)|µ |P|µ

1 |1 − v|µ

max{1,|2|µ} · max{1,|u|µ}j ·

.







j=1 µ∈S

j=1 µ∈S

µ∈S+

Now, using the fact that µ∈S max{1,|2|µ} ≤ H(2) = 2 (and the analogue estimates for the products of max{1,|u|µ} and |1−1v|

), and using also the equality H(v) = µ∈S+ |v|µ, we obtain

µ

k

|Lj,µ(P)|µ |P|µ

≤ H(v)−hk(2H(u))1+...+kH(1 − v)k

j=1 µ∈S

|P|−µk. (2.15)

µ∈S

Finally, from (2.12), (2.15) we obtain

≤ 

|P|−µN+k

N

|Lj,µ(P)|µ |P|µ

2

H(v)−hk(2H(u))k

H(1 − v)k

|P|−µk.



j=1 µ∈S

µ∈S

µ∈S

Observe that the product of the ﬁrst and last factors can be written as

−N

 

|P|µ



µ∈S

= H(P)−N · 



µ ∈S

N

|P|µ

.



Hence we can rewrite the above inequality as

N

|P|µ

≤ H(P)−N 

N

|Lj,µ(P)|µ |P|µ

2

H(v)−hk(2H(u))k

H(1 − v)k (2.16)





j=1 µ∈S

µ ∈S

Our next goal will be to estimate the quantity µ ∈S |P|µ. Now, observe that the only coordinates which are not S-integers are the ﬁrst k, i.e. z1,...,zk, and, for j = 1,...,k,

uj − 1 v − 1

= z1 · (uj−1 + uj−2 + ... + u + 1);

zj =

also, the factor uj−1 + ... + u + 1 is an S-integer, so the only contribution comes from the ﬁrst factor z1 = (u − 1)/(v − 1); hence we have the bound

Now, we have

|P|µ ≤

max 1,

µ ∈S

µ ∈S

- u − 1

- v − 1 µ


.

max 1,

µ ∈S

- u − 1

- v − 1 µ


1 |v − 1|µ

=

· max{|u − 1|µ,|v − 1|µ} ≤ H(v − 1)

µ ∈S

µ ∈S

we now use the hypothesis that our pairs (u,v) satisfy (2.8’) so that

max{|u − 1|µ,|v − 1|µ};

max{|u − 1|µ,|v − 1|µ} &lt; H(v)−ǫ/2,

µ ∈S

so ﬁnally

|P|µ ≤ H(v − 1) · H(v)−ǫ/2.

µ ∈S

Using the above estimate and the fact that H(1 − v) ≤ 2H(v), we can rewrite (2.16) as

N

|Lj,µ(P)|µ |P|µ

- ≤ H(v)−hkH(P)−NH(v)(1−ǫ/2)N2N(2H(u))k

2

(2H(v))k

- ≤ H(v)−hkH(P)−NH(v)(1−ǫ/2)N2N(2H(v))k


j=1 µ∈S

2+k.

(2.17)

Since N = hk + h + k, the exponent of H(v) can be estimate (at least when k ≥ 2), by

ǫ 2

1 −

N + k2 + k − hk &lt; −

ǫ 2

hk + h + k + k2 + k ≤ −

ǫ 2

hk + h + 2k2.

By choosing k &gt; 4ǫ we obtain that for large enough h (in particular h &gt; 2k2 + 1), ǫhk/2 − h − 2k2 =: ǫ0 &gt; 0. Choose k,h in such a way. From (2.17) we then obtain that the double product is bounded as

N

|Lj,µ(P)|µ |P|µ

≤ H(P)−NH(v)−ǫ

0

j=1 µ∈S

2

· 2N+k+k

. (2.18)

Our next goal, in view of the application of the Subspace Theorem, will be to compare the height of P with the height of v. A rough estimate gives

H(P) ≤ H(u)kH(v)hH(1 − v) ≤ H(u)k2H(v)h+1 ≤ H(v)h+k+2

at least for H(v) ≥ 2, which we may suppose. Hence

H(v)−ǫ

0

−ǫ0 h+k+2

≤ H(P)

so that, for δ := ǫ

h+k+3 and large values of H(v), we obtain from (2.18)

0

N

|Lj,µ(P)|µ |P|µ

≤ H(P)−N−δ

j=1 µ∈S

Now we are able to apply the Subspace Theorem, which implies there exist ﬁnitely many hyperplanes containing all the points P. Choose one such hyperplane, containing inﬁnitely many points P. Then we obtain an equation of the kind

uk − 1 v − 1

u − 1 v − 1

+ ... + η1

ηk

ρi,jujvi = 0, (2.19)

+

i,j

where the sum runs over the pairs (i,j) ∈ {−1,...,−h}×{0,...,k}. Here η1,...,ηk and the ρi,j are elements of the number ﬁeld K, not all zero. By multiplying by vh(v − 1) we obtain that the point (u,v) lies in the aﬃne curve given by the equation

ηkV h(Uk − 1) + ... + η1V h(U − 1) + (V − 1)

i,j

ρi,jUjV h+i = 0.

We pause to show that this equation is non trivial, so it deﬁnes in fact a curve. If the left side term vanishes identically, then the binomial (V − 1) would divide ηkV h(Uk − 1) + ... + η1V h(U − 1), which implies that η1 = ... = ηk = 0. But then all coeﬃcients ρi,j would vanish, contrary to the assumption.

In view of (2.19), inﬁnitely many points (u,v) lie in the curve deﬁned by the above equation. Then, by the mentioned theorem of Lang [L, Thm. 7.3, p.207], all such points lie in the union of ﬁnitely many translates of subtori of G2m; every translate of a proper subtorus is either a point or a curve deﬁned by an equation of the form (2.5) for coprime p,q. The remaining of the proof is similar to the last part of the proof of Proposition 1: Fix such a translate and suppose it contains inﬁnitely many solutions (u,v) ∈ (OS×)2 to the inequality (2.8). For each (u,v) ∈ (OS×)2, write

u = tq, v = s−p

where t,s lie in a ﬁxed number ﬁeld K˜. As in the proof of Proposition 1, we arrive at the parametrization (2.6). Then

tq − 1 wt−p − 1

- u − 1

- v − 1


=: ϕ(t), (2.20) say.

=

Now, we distinguish four cases: First Case: pq &gt; 0 and wq = 1.

q−1

In this case the rational function ϕ in (2.20), which can be written as ϕ(t) = −tp · t

tp−w, has degree |p|+|q| (note that the numerator and denominator are coprime polynomials in t, or in t−1). So, in this case, we have H((u − 1)/(v − 1)) ≫ H(u) · H(v), i.e.

h((u − 1)/(v − 1)) ≥ h(u) + h(v) + O(1) where the implied constant in the O(1) term does not depend on u,v. Since h((u − 1)/(v − 1)) = h(u − 1 : v − 1) ≤ h(u) + h(v) +

log− max{|u − 1|µ,|v − 1|µ} + O(1),

µ∈MK

we obtain from the above inequalities and from (2.8) a uniform bound for the max{h(u),h(v)}, contrary to the assumption that the given subgroup contains inﬁnitely many solutions to the inequality (2.3).

Second Case: pq &gt; 0 and wq = 1.

First of all, note that in this case w = wq = 1, so that the dependence relation (2.5) takes the form upvq = 1. Also, the rational function ϕ(t) has degree |p|+|q|−1, since the polynomials tp(tq −1), and tp −w have a greatest common divisor of degree one. Then from the parametrization (2.6), we clearly obtain

h(1 : u − 1 : v − 1) ≤ (|p| + |q|)h(t) + O(1) and from Lemma 1

h((u − 1)/(v − 1)) ≥ (|p| + |q| − 1)h(t). Since we always have

h((u − 1)/(v − 1)) = h(u − 1 : v − 1) ≤ h(1 : u − 1 : v − 1) +

µ∈MK

log− max{|u − 1|µ,|v − 1|µ}

we deduce

(|p| + |q| − 1)h(t) ≤ (|p| + |q|)h(t) +

µ∈MK

log− max{|u − 1|µ,|v − 1|µ} + O(1)

from which

log− max{|u − 1|µ,|v − 1|µ} ≤ h(t) + O(1).

−

µ∈MK

Since h(t) = max{h(u),h(v)}(max{|p|,|q|})−1, the above inequality can be satisﬁed by inﬁnitely many solutions of (2.8) only if max{|p|,|q|} ≤ ǫ−1, as wanted.

Third Case: pq &lt; 0 and wq = 1.

Now, the rational function ϕ has degree max{|p|,|q|}, so, by Lemma 1, we have H((u − 1)/(v − 1)) ≫ max{H(u),H(v)}, i.e.

h(u − 1 : v − 1) ≥ max{h(u),h(v)} + O(1). (2.21)

Note that in this case it follows from the parametrization (2.6) that u and v are, apart from a constant w, positive powers of a same element t (or t−1). From this fact it easily follows that

h(1 : u : v) = max{h(u),h(v)} + O(1). (2.22) Using again the inequality

h(u − 1 : v − 1) ≤ h(1 : u : v) +

µ∈MK

log− max{|u − 1|µ,|v − 1|µ}

we obtain from (2.21) and (2.22) max{h(u),h(v)} + O(1) ≤ h(u − 1 : v − 1) ≤ max{h(u),h(v)} +

µ∈MK

log− max{|u − 1|µ,|v − 1|µ}.

Then from (2.8) we obtain, as before, a uniform upper bound for the max{h(u),h(v)}, contrary to the assumption that our subgroup contains inﬁnitely many solutions of (2.8).

Fourth Case: pq &lt; 0 and wq = 1.

Then from the parametrization (2.6) we obtain, as in the Second Case, upvq = 1, i.e. a multiplicative dependence relation as wanted.

Now, since p,q are coprime and of opposite sign, the rational function ϕ(t) = (tq − 1)/(t−p − 1) has degree d = max{|q| − 1,|p| − 1}. Then the Lemma 1 gives

h((u − 1)/(v − 1)) ≥ max{|q| − 1,|p| − 1}h(t) + O(1) = (max{|q|,|p|} − 1)h(t) + O(1)

On the other hand, the above estimates, inequality (2.18) (which still holds), (2.19) and (2.8) give

h(u − 1 : v − 1) ≤ max{|q|,|p|}h(t) − ǫ max{|q|,|p|}h(t), so that we ﬁnally obtain

(max{|q|,|p|} − 1)h(t) + O(1) ≤ max{|q|,|p|}h(t) − ǫ max{|q|,|p|}h(t) which gives max{|q|,|p|} ≤ ǫ−1, as wanted.

Notice that we have also proved that, in the only cases when inﬁnitely many solutions can occur (i.e. the second and fourth cases), the constant w in (2.5) equals 1. In other terms, the minimal dependence relation has coprime exponents, i.e. the inﬁnite families of solutions of (2.8) are contained in ﬁnitely many connected one-dimensional subgroups.

From Proposition 2 we easily obtain the following statement:

- Proposition 3. Let S, as before, be a ﬁnite set of places of a number ﬁeld K containing the archimedean ones, θ,η be nonzero elements of K, ǫ &gt; 0. The solutions (u,v) ∈ (OS×)2 to the inequality

µ∈MK

log− max{|u − θ|µ,|v − η|µ} &lt; −ǫ · max{h(u),h(v)}

are contained in ﬁnitely many translates of proper subgroups of G2m. Those of dimension one can be eﬀectively determined.

Proof. Fix θ,η ∈ K×. By enlarging S, we can suppose that they both are S-units. Now, note that

µ∈MK

log− max{|u − θ|µ,|v − η|µ} =

µ∈MK

log− max{|uθ−1 − 1|µ,|vη−1 − 1|µ} + O(1).

Then Proposition 2 implies that apart ﬁnitely many exceptions, the pairs (uθ−1,vη−1) are contained in ﬁnitely many one-dimensional subgroups, which can be eﬀectivley determined; this in turn implies that the pairs (u,v), apart ﬁnitely many of them, are contained in ﬁnitely many translates of one-dimensional subgroups, which can be eﬀectively determined.

The following Proposition represents a particular but crucial case of Theorem 1.

- Proposition 4. Let r(X),s(X) ∈ Q[X] be two non zero polynomials. Then for every ǫ &gt; 0, all but ﬁnitely many solutions (u,v) ∈ (OS×)2 to the inequality


log− max{|r(u)|µ,|s(v)|µ} &lt; −ǫ · (max{h(u),h(v)}) (2.23)

µ∈MK\S

are contained in ﬁnitely many translates of one-dimensional subgroups of G2m, which can be eﬀectively determined. Moreover, if r(X) and s(X) do not both vanish at 0, the same conclusion holds for the solutions to the inequality

log− max{|r(u)|µ,|s(v)|µ} &lt; −ǫ · (max{h(u),h(v)}) (2.24)

µ∈MK

Proof . We begin by observing that the points (u,v) such that r(u) · s(v) = 0 are contained in a ﬁnite union of translates of proper subtori; hence we will tacitely disregard these pairs. Also, for each constant C, the pairs (u,v) ∈ (OS×)2 such that max{h(u),h(v)} ≤ C are ﬁnite in number, so they certainly lie in ﬁnitely many translates of proper subtori. For this reason, we can restrict our attention to “large” solutions of the inequality (2.23) or (2.24). Let us write

- r(X) = r0Xa(X − θ1)a

1

···(X − θm)a

m

,

- s(X) = s0Xb(X − η1)b


···(X − ηn)b

;

1

n

here a and b are non-negative integers with ab = 0, a1,...,am, b1,...,bn are positive integers and θ1,...,θm, (resp. η1,...,ηn) are pairwise distinct nonzero algebraic numbers in a number ﬁeld K. We shall ﬁrst prove the ﬁrst part of the Proposition, so we shall estimate the relevant sum for µ running in the complement of S. Let, for each place µ ∈ MK \ S, δµ be the minimum of the set

{|θi − θj|µ, for (i,j) ∈ {1,...,m} × {1,...,m},(i = j)} ∪ {|ηi − ηj|µ, for (i,j) ∈ {1,...,n} × {1,...,n},(i = j)} ∪ {|θ1|µ,...,|θm|µ,|η1|µ,...,|ηn|µ}.

Clearly, δµ &gt; 0 for all µ and δµ = 1 for all but ﬁnitely many places. Let us divide the places of MK \ S in two classes A and B: namely,

δµ 2

A := {µ ∈ MK |there exist i ∈ {1,...,m} and j ∈ {1,...,n} such that |u − θi|µ &lt;

δµ 2

and |v − ηj|µ &lt;

}

while B is its complement in the subset of MK \S composed by the places µ such that max{|r(u)|µ,|s(v)|µ} &lt;

1. Then the left side of (2.23) becomes

log−(max{|r(u)|µ,|s(v)|µ}) =

µ∈MK\S

log−(max{|r(u)|µ,|s(v)|µ}) +

µ∈A

log−(max{|r(u)|µ,|s(v)|µ}).

µ∈B

The second term is simply bounded independently of u,v by

log−(max{|r(u)|µ,|s(v)|µ}) ≥ −h(r0) − h(s0) + max{deg r,deg s}

µ∈B

µ∈B

δµ 2

log−

. (2.25)

To estimate the ﬁrst term, let us notice that for each µ ∈ A there exists exactely one pair (iµ,jµ) ∈ {1,...,m} × {1,...,n} such that |u − θi

|µ &lt; δ2µ. Then, for each such place µ, we can bound

|µ &lt; δ2µ, and |v − ηj

µ

µ

log− max{|r(u)|µ,|s(v)|µ} ≥ log− |r0|µ + log− |s0|µ + max{deg r,deg s} log−

δµ 2

+ log− max{|u − θi

µ

|µaiµ,|v − ηj

µ

|bµjµ},

(2.26)

where we have used the fact that |u|aµ = |v|bµ = 1 for µ ∈ MK \ S. Again the quantity

δµ 2

(log− |r0|µ + log− |s0|µ + max{deg r,deg s} log−

−

)

µ∈A

is bounded independently of u,v simply by h(r0) + h(s0) + max{deg(r),deg(s)} µ∈A log− δ2µ. It remains to estimate the term

|bµjµ}

|µaiµ,|v − ηj

log− max{|u − θi

µ

µ

µ∈A

in the quantity appearing in (2.26). This can be rewritten as

log− max{|u − θi|µaiµ,|v − ηj|bµjµ}

(i,j)∈{1,...,m}×{1,...,n} µ∈Ai,j

where we deﬁne Ai,j to be the subset of A composed of the places µ for which (iµ,jµ) = (i,j). Proposition 3, applied with ǫ/(2(deg r)(deg s)) instead of ǫ, gives for each pair (i,j) the upper bound

ǫ 2(deg r)(deg s)

log− max{|u − θi|µ,|v − ηj|µ} ≥ −

· max{h(u),h(v)} (2.27)

µ∈Ai,j

for (u,v) ∈ (OS×)2 outside a ﬁnite union of translates of proper subgroups, of which those of dimension one can be eﬀectively determined. Then, outside the union of such exceptional subvarieties, we get from (2.25),

(2.26) and (2.27),

ǫ 2

log− max{|r(u)|µ,|s(v)|µ} ≥ −

µ∈MK\S

max{h(u),h(v)} + O(1). (2.28)

This clearly implies the ﬁrst part of Proposition 4. We shall now estimate the relevant sum for µ running over the places in S. Recall that by hypothesis one at least between the exponents a and b vanishes. Suppose that b = 0, say. We shall apply Ridout’s theorem (i.e. the case N = 2 of the Subspace Theorem) to give a lower bound for log− |s(v)|µ, valid for all but ﬁnitely many v (of course, in our situation, we could also apply the stronger Baker’s bound for linear forms in logarithms). For each µ ∈ S, we denote by jµ ∈ {1,...,n} an index such that for all j = 1,...,n

|µ ≤ |v − ηj|µ. Then

|v − ηj

µ

|degµ s. By Ridout’s theorem we have that for all but ﬁnitely many S-units v ∈ OS×, |v − ηj

|s(v)|µ ≥ |s0|µ · |v − ηj

µ

ǫ

ǫ 3(deg s)|S|

|µ &gt; H(v)−

3(degs)|S| ≥ max{H(u),H(v)}−

µ

so that, for all but ﬁnitely many v ∈ OS×,

log− max{|r(u)|µ,|s(v)|µ} ≥

µ∈S

ǫ 3

log− |s(v)|µ ≥ −

µ∈S

max{h(u),h(v)} + O(1). (2.29)

Putting together (2.28) and (2.29) we obtain that outside the union of a ﬁnite set and a ﬁnite number of eﬀectively computable translates of one dimensional subgroups we have

log− max{|r(u)|µ,|s(v)|µ} ≥ −

µ∈S

- 5

- 6


ǫ · max{h(u),h(v)} + O(1)

from which the Proposition follows immediately. Proof of Theorem 1. We start by remarking that it suﬃces to prove that the relevant set is contained in

a ﬁnite union of translates of proper subtori of G2m. This is very easy to see directly, since we are working in dimension 2; in any case, this equivalence follows from a well-known theorem of M. Laurent (see e.g. [13]). This remark applies also to the Main Theorem.

To go on with the proof, we may clearly assume that the polynomials p(X,Y ),q(X,Y ) are deﬁned over a number ﬁeld K and that Γ is the group (OS×)2 for a suitable ﬁnite subset S of MK.

We ﬁrst slightly transform the relevant inequality. Observe that, by deﬁnition, h(p(u,v) : q(u,v) : 1) =

log max{|p(u,v)|µ,|q(u,v)|µ,1}

µ∈MK

=

max{0,logmax{|p(u,v)|µ,|q(u,v)|µ}}.

µ∈MK

Then, using the formula max{0,log(·)} = log+(·) = log(·) − log−(·), we can write

h(p(u,v) : q(u,v) : 1) =

log max{|p(u,v)|µ,|q(u,v)|µ} −

µ∈MK

µ∈MK

log− max{|p(u,v)|µ,|q(u,v)|µ}

= h(p(u,v) : q(u,v)) −

µ∈MK

log− max{|p(u,v)|µ,|q(u,v)|µ}.

Note that h(p(u,v)/q(u,v)) = h(p(u,v) : q(u,v)) so the Theorem is reduced to proving that the solutions to the inequality

log− max{|p(u,v)|µ,|q(u,v)|µ} &lt; −ǫ max{h(u),h(v)} (2.30)

µ∈MK

are contained in ﬁnitely many translates of proper subtori of G2m, of which those of dimension one can be eﬀectively determined. We shall prove this contention, by estimating separately the two subsums

µ∈MK\S log− max{|p(u,v)|µ,|q(u,v)|µ} and µ∈S log− max{|p(u,v)|µ,|q(u,v)|µ}. Let us begin with the second. By hypothesis not both p(X,Y ) and q(X,Y ) vanish at the origin; suppose, for instance, that p(0,0) = 0. We apply Proposition 1, with f(X,Y ) = p(X,Y ) and ǫ/2 instead of ǫ. Then (the second part of) Proposition 1 states that, outside the union of a ﬁnite set and ﬁnitely many eﬀectively computable translates of one dimensional subgroups, one has

ǫ 2

log− |p(u,v)|µ &gt; −

µ∈S

max{h(u),h(v)}

so clearly

ǫ 2

log− max{|p(u,v)|µ,|q(u,v)|µ} &gt; −

µ∈S

max{h(u),h(v)}. (2.31)

To estimate the sum for µ running over the complement of S, we argue as follows: Since p(X,Y ),q(X,Y ) are coprime polynomials, there exist polynomials A(X,Y ), B(X,Y ),C(X,Y ), D(X,Y ) ∈ OS[X,Y ] and nonzero polynomials r(X),s(Y ) such that

A(X,Y )p(X,Y ) + B(X,Y )q(X,Y ) = r(X) C(X,Y )p(X,Y ) + D(X,Y )q(X,Y ) = s(Y )

Clearly, for a place µ  ∈ S and S-unit point (u,v), we can bound by 1 the quantities |A(u,v)|µ,|B(u,v)|µ, |C(u,v)|µ,|D(u,v)|µ. Then

log− max{|r(u)|µ,|s(v)|µ}.

log− max{|p(u,v)|µ,|q(u,v)|µ} ≥

µ∈MK\S

µ∈MK\S

The last quantity can be bounded, using Proposition 4, by −(ǫ/2)max{h(u),h(v)} on the S-unit points (u,v) outside a ﬁnite union of translates of proper subgroups of G2m. This inequality, combined with (2.31), concludes the proof of Theorem 1.

Proof of Corollary 1. We could derive Corollary 1 both from Theorem 1 and from Proposition 2. We choose the latter possibility. We always have

h((u − 1)/(v − 1)) = h(u − 1 : v − 1) =

log max{|u − 1|v,|v − 1|µ}

µ∈MK

log max{1,|u − 1|v,|v − 1|µ} = h(1 : u − 1 : v − 1).

≤

µ∈MK

Also, h(1 : u − 1 : v − 1) ≤ h(1 : u : v) + O(1). So in particular

h((u − 1)/(v − 1)) h(1 : u : v)

lim sup

≤ 1.

(u,v)

We shall prove the non trivial inequality

lim inf

(u,v)∈Γ

h((u − 1/(v − 1)) h(1 : u : v)

≥ 1,

where now the limit is taken only over the multiplicative independent pairs (u,v) ∈ Γ. This means that given a positive ǫ, only ﬁnitely many such pairs should verify the inequality

h((u − 1)/(v − 1)) &lt; (1 − ǫ)h(1 : u : v). As we have already remarked,

h((u − 1)/(v − 1)) ≥ h(1 : u − 1 : v − 1) +

µ∈MK

log− max{|u − 1|µ,|v − 1|µ}

and by Proposition 2 all but ﬁnitely many multiplicative independent pairs (u,v) ∈ Γ satisfy

log− max{|u − 1|µ,|v − 1|µ} ≥ −ǫ max{h(u),h(v)} ≥ −ǫh(1 : u : v).

µ∈MK

Proof of Main Theorem. Let us write f(X,Y ) = p(X,Y )/q(X,Y ) for polynomials p(X,Y ),q(X,Y ) deﬁned over a number ﬁeld K. Note that the hypothesis that 1 ∈ {T1(X,Y ),...,TN(X,Y )} appearing on the Main Theorem is equivalent to the hypothesis in Theorem 1 that p(X,Y ),q(X,Y ) do not both vanish at (0,0). The Main Theorem then follows essentially from Proposition 1 and Theorem 1. We have just to compare the maximum of the heights of the monomials appearing in the development of p(X,Y ),q(X,Y ) with the maximum of the heights of u and v. This is the object of Lemma 2.

First of all, note that (the elementary) Lemma 1 immediately implies the result in a stronger form if all the non constant monomials Ti(X,Y ) vanish on a same one-dimensional subtorus. In fact, in such a case, the function f(X,Y ) could be written as f(X,Y ) = ϕ(XaY b) for a suitable one-variable rational function ϕ(T) ∈ K(T) and a pair (a,b) ∈ Z2; in that case the proof is exactely the same as in the corresponding case of the proof of Proposition 1. So we suppose that the set of monomials {T1,...,TN} \ {1} satisﬁes the hypothesis of Lemma 2.

Fix a positive ǫ. Since h(f(u,v)) = h(p(u,v) : q(u,v)), we have

h(f(u,v)) ≥ max{h(p(u,v)),h(q(u,v))} +

µ∈MK

log− max{|p(u,v)|µ,|q(u,v)|µ}; (2.32)

by Proposition 1 the ﬁrst summand is bounded from below as max{h(p(u,v)),h(q(u,v))} ≥ (1 − ǫ/2)max{h(T1(u,v)),...,h(TN(u,v))} (2.33)

outside a ﬁnite union of translates of proper subgroups. From the proof of Theorem 1 (see inequality (2.31)), the second summand in (2.32) is bounded, outside a ﬁnite union of translates of proper subgroups of G2m, as

ǫ 4 max{degX p,degY p,degX q,degY q}

log− max{|p(u,v)|µ,|q(u,v)|µ} &gt; −

max{h(u),h(v)}

µ∈MK

so by Lemma 2 we have

ǫ 2

log− max{|p(u,v)|µ,|q(u,v)|µ} &gt; −

µ∈MK

max{h(T1(u,v)),...,h(TN(u,v))}. (2.34)

Putting together (2.32), (2.33) and (2.34) we obtain that the solutions to (1.4) are contained in a ﬁnite union of proper translates, as wanted. Using this fact and Lemma 2 we obtain (1.5).

References

- [1] Y. Bugeaud, P. Corvaja, U. Zannier, An upper bound for the G.C.D. of an − 1 and bn − 1, Math. Zeit. 243 (2003), 79-84.


- [2] Y. Bugeaud, F. Luca, A quantitative upper bound for the greatest prime factor of (ab+1)(ac+1)(bc+1), to appear in Acta Arith..
- [3] C. Fuchs, An upper bound for the G.C.D. of two linear recurring sequences, Math. Slovaca 53 (2003), 21-42.
- [4] S. Hernandez, F. Luca, On the largest prime factor of (ab + 1)(ac + 1)(bc + 1), to appear in Bol. Soc. Mat. Mexicana.
- [5] P. Corvaja, U. Zannier, Diophantine equations with power sums and universal Hilbert sets, Indagationes Math., N.S. 9 (3) (1998), 317-332.
- [6] P. Corvaja, U. Zannier, On the greatest prime factor of (ab + 1)(ac + 1). Proceedings American Math. Soc. 131,6 (2003), 1705-1709.
- [7] P. Corvaja, U. Zannier, Finiteness of integral values for the ratio of two linear recurrences, Inv. Math 149 (2002), 431-451.
- [8] J.H. Evertse, On sums of S-units and linear recurrences, Compositio Math., 53 (1984), 225-244.
- [9] M. Hindry, J.H. Silverman, Diophantine Geometry, Springer-Verlag, 2000.
- [10] S. Lang Fundamentals of Diophantine Geometry, Graduate Texts in Mathematics , Springer Verlag.
- [11] W.M. Schmidt, Diophantine Approximation, Springer-Verlag LNM 785.
- [12] W.M. Schmidt, Diophantine Approximations and Diophantine Equations, Springer-Verlag LNM 1467, 1991.
- [13] U. Zannier, Some applications of Diophantine Approximation to Diophantine Equations, Forum Editrice, Udine (2003).


P. Corvaja U. Zannier Dip. di Matematica e Informatica Ist. Univ. Arch. - D.C.A. Via delle Scienze S. Croce, 191 33100 - Udine (ITALY) 30135 Venezia (ITALY) corvaja@dimi.uniud.it zannier@iuav.it

