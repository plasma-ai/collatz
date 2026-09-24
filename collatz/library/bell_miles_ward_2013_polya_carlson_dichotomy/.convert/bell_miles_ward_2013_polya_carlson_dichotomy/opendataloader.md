arXiv:1307.2369v1 [math.DS] 9 Jul 2013

Towards a P´olya–Carlson dichotomy for algebraic dynamics

Jason Bella, Richard Milesb, Thomas Wardc,∗

aDepartment of Pure Mathematics, University of Waterloo, ON, CANADA N2L 3G1 bSchool of Mathematics, University of East Anglia, NR4 7TJ, UK cDepartment of Mathematical Sciences, Durham University, DH1 3LE, UK

Abstract

We present results and background rationale in support of a Po´lya–Carlson dichotomy between rationality and a natural boundary for the analytic behaviour of dynamical zeta functions of compact group automorphisms.

- 1. Introduction


Let θ : X → X be a continuous map on a compact metric space with the property that

Fθ(n) = |{x ∈ X | θnx = x}| is ﬁnite for all n 1. The associated dynamical zeta function

Fθ(n) n

zn

ζθ(z) = exp

n 1

is an invariant of topological conjugacy for the map θ, and the analytic properties of the zeta function and weighted versions of it may be used to study orbitgrowth and other properties of θ. In particular, for situations in which the zeta function has a ﬁnite positive radius of convergence and a meromorphic extension beyond the radius of convergence Tauberian methods may be used to relate analytic properties of singularities of the zeta function to orbit-growth properties of the map. For smooth maps with suﬃciently uniform hyperbolic behaviour, the zeta function is rational (see Manning [9]), and in particular hyperbolic toral automorphisms have this property. On the other hand, for some natural families of dynamical systems the arithmetic and analytic properties of the zeta function are known to be very diﬀerent. The third author [24], for a family of isometric extensions of the full shift on p symbols (p a prime) parametrised by a probability space, shows that with the possible exception of two values of p the dynamical zeta function is not an algebraic function almost surely. Everest, Stangoe and

∗Corresponding author.

Preprint submitted to Elsevier August 18, 2021

the third author [5] studied the speciﬁc automorphism of a compact group dual to the automorphism r  → 2r on Z[16], showing it to have a natural boundary on the circle |z| = 21 (we refer to Segal [22, Ch. 6] for a convenient introduction to the theory of complex functions with natural boundary). Buzzi [1] shows that a certain weighted random zeta function has a natural boundary. In a diﬀerent direction, for dynamical systems with a polynomial growth bound on the number of periodic orbits, a more natural complex function that captures all the periodic point data is given by an orbit Dirichlet series, and many natural examples are known to have inﬁnitely many singularities on the critical line with no lower bound on their separation by work of Everest, Stevens et al. [4], or even to have a natural boundary in calculations of Pakapongpun and the third author [15].

One of the fundamental links between the arithmetic properties of the coeﬃcients of a complex power series and its analytic behaviour is given by the Po´lya–Carlson theorem [2], [16].

P´olya–Carlson Theorem. A power series with integer coeﬃcients and radius of convergence 1 is either rational or has the unit circle as a natural boundary.

Unfortunately, while there are some natural group automorphisms whose zeta function has radius of convergence 1, many do not – and for most (in cardinality) it is not at all clear how to compute the radius of convergence without reﬁned information about the arithmetic of linear recurrence sequences.

The suggestion we wish to explore here is that there is a Po´lya–Carlson dichotomy for group automorphisms in exactly the same sense: the zeta function of a compact group automorphism is either rational or admits a natural boundary at its radius of convergence. We cannot prove this statement, but will show it for a large class of automorphisms of connected ﬁnite-dimensional groups (these groups are called solenoids). In addition, the arguments here do we hope make this suggestion plausible, and clarify what sort of issues would arise in attempting to prove the full statement.

In addition to the Po´lya–Carlson theorem, we will make essential use of the Hadamard quotient theorem (see van der Poorten [17] and Rumely [20]).

Hadamard Quotient Theorem. Let K be a ﬁeld of characteristic zero, and suppose that n 0 bnzn and n 1 cnzn in K[[z]] are expansions of rational functions. If there is a ﬁnitely-generated ring R over Z with an = b

cn ∈ R for all n 1, then n 0 anzn is also the expansion of a rational function.

n

Given the fact that there are well-known arithmetical constraints on the possible sequences (Fθ(n)) of periodic point counts for any map (see Puri and the third author [18]), and additional (less well-known) constraints in the case of group automorphisms (see the thesis of Moss [13] for more details, or the survey of Staines et al. [12] for an example of linear recurrent divisibility sequence that counts periodic points for some map but that cannot be the periodic point count for a group automorphism), we should point out that the suggested dichotomy certainly cannot hold for all maps. To see this, notice for example that there is

a continuous map θ with Fθ(n) = 2nn for all n 1 (by work of Puri and the third author [18]) and so

1 √1 − 4z − 1.

Fθ(n)zn =

n 1

In the parameter space of all compact abelian group automorphisms over which we are suggesting the dichotomy holds, the results below are restricted in three diﬀerent ways. Removing the assumption of connectedness — or at least dealing with the totally disconnected case — is likely to be relatively straightforward because of the additional information available about the arithmetic properties of linear recurrence sequences over ﬁnite ﬁelds, and it is expected that the most interesting arithmetic questions occur in the connected setting considered here. The bound on the topological dimension of the compact group is needed to avoid Salem numbers, the familiar bane of several investigations in arithmetic and dynamics. Removing this bound on the face of it would involve subtle Diophantine problems involving linear forms in logarithms. The third way in which we restrict the cases we deal with concerns a subset S of a countable collection P of places of a number ﬁeld. We are able to handle the situations in which S is ﬁnite or inﬁnite but extremely thin, and the case in which P \ S is ﬁnite. Understanding the general case seems to require diﬀerent techniques.

- 2. One-dimensional solenoids


A one-dimensional solenoid X has a Pontryagin dual group isomorphic to a subgroup of Q. Given an automorphism θ : X → X of a one-dimensional solenoid, the dual group naturally carries the structure of a module over a ring of the form Z[r±1], where r ∈ Q× and multiplication by r corresponds to application of the dual automorphism θ. To avoid trivial (from a dynamical point of view, non-ergodic) automorphisms, we assume r = ±1 throughout. For a more detailed account of these systems, we refer to the papers of Chothi, Everest and the third author [3] and the recent survey by Staines et al. [12]. Relevant background and references for all the results we will need on linear recurrence sequences may be found in the monograph of Everest, van der Poorten, Shparlinski and the third author [6].

There is a convenient formula for Fθ(n), which we shall use as the basis for our discussion. Since there may be uncountably many non-conjugate automorphisms of one-dimensional solenoids that share the same zeta function (we refer to Miles [11, Ex. 1] for an example), this not only avoids complex classiﬁcation problems for these systems but has the added advantage that no background in algebraic dynamics is needed to access the main results of this section; instead the formula (1) below serves as a starting point.

Let P(Q) denote the set of rational primes. For any x ∈ Q and S ⊂ P(Q), write |x|S = p∈S |x|p. Miles [11, Th. 3.1] shows that there is a distinguished set of primes T ⊂ P(Q) such that Fθ(n) = |rn−1|−T1, for all n 1, and that |r|p = 1

for all p ∈ T (see Miles [11, Rmk. 1]). Therefore, by the Artin product formula (see Weil [25, Sec. IV.4] for a complete treatment of the valuation theory of number ﬁelds used here) we have

Fθ(n) = |rn − 1| · |rn − 1|S, (1) where S = P(Q) \ T. Furthermore, |r|p = 1 necessarily implies that p ∈ S.

If T = ∅, then we obtain the trivial sequence (1,1,...), so we assume that T = ∅ throughout. In this section, we do not discuss further the problem of determining which dynamical systems give rise to the same formula (1), it is suﬃcient to note that for any r = ±1 and any S ⊂ P(Q) with |r|p = 1 for all p ∈ P(Q) \ S, the automorphism x  → rx on the ring R = Z[1p : p ∈ S] dualizes to an automorphism θ of the solenoid X = R, and its sequence of periodic point counts is given by (1). We refer to [3] for further details of this construction.

From now on, we assume that r ∈ Q \ {±1} is ﬁxed and consider the sequences (fS) deﬁned by fS(n) = |rn − 1| · |rn − 1|S for n 1 that arise by varying the set S. We also write FS(z) = n 1 fS(n)zn for the associated ordinary generating function. We are able to concentrate on the ordinary generating function rather than the zeta function (and hence have more ready access to the theory of linear recurrence sequences) because of the following fundamental relationship.

- Lemma 1. Let F(z) = n 1 Fθ(n)zn. If ζθ is rational then F is rational. If ζθ has analytic continuation beyond its circle of convergence, then so too does F. In particular, the existence of a natural boundary at the circle of convergence for F implies the existence of a natural boundary for ζθ. Proof. This follows from the fact that F(z) = zζθ′(z)/ζθ(z).

In order to handle the sequence fS = (fS(n)) more easily, we need a way to evaluate expressions of the form |rn − 1|p when |r|p = 1. To this end, the following lemma is useful, and we state this in the more general setting of number ﬁelds, since this will be needed in the next section. Moreover, it will be necessary to deal with number ﬁelds of unknown degree for the putative linear recurrence sequences that arise inside arguments by contradiction. Let K be an algebraic number ﬁeld, and let P(K) denote the set of places of K. For a place v ∈ P(K) with |ξ|v = 1, let Kv denote the residue class ﬁeld, let mv denote the multiplicative order of the image of ξ in K×v , and let ̺v denote the residue degree. We assume that | · |v is normalized so that the Artin product formula holds (we refer to Ramakrishnan and Valenza [19] or Weil [25, Sec. IV.4] for the details).

- Lemma 2. Let p be the characteristic of Kv. There exists a non-negative integer constant Dv 0 and a rational constant Cv &gt; 0, such that for any n ∈ N,


1 if mv ∤ n, Cv|n|̺

|ξn − 1|v =

pv if mv | n and ordp(n) &gt; Dv,

and |ξn − 1|v assumes at most ﬁnitely many values otherwise. Proof. See [10, Lem. 4.9], for example. Remark 3. The proof of [10, Lem. 4.9] shows in fact that Dv is the least positive integer D such that

ppD − 1|v, and also that

ppD+1 − 1|v = |p|v|ξm

|ξm

ppDv − 1|v.

v |ξm

Cv = |p|−D

v

Furthermore, in the particular case K = Q, Dp = 0 when p &gt; 2, and Dp ∈ {0,1} when p = 2.

We begin by establishing precisely when FS is rational. Theorem 4. The function FS is rational if and only if |r|p = 1 for all p ∈ S.

- Proof. Let S′ = {p ∈ S : |r|p = 1} and S′′ = {p ∈ S : |r|p &gt; 1}. Then fS(n) = |rn − 1||r|nS′′f(n),


where f(n) = |rn − 1|S′. If r = a/b, then without loss of generality we can assume that a &gt; |b| because ζθ = ζθ−1. Then

|rn − 1||r|nS′′ = an − bn ⇒ fS(n) = (an − bn)f(n), (2) and this shows immediately that FS is rational if S′ = ∅.

To prove the converse, we assume that S′ = ∅ and aim to show that the sequence fS does not satisfy a linear recurrence over Q, which will in turn imply that FS is irrational.

To begin with, assume that S is ﬁnite, so the sequence f = (f(n)) lies in a ﬁnitely generated extension of Z. For a contradiction, assume that fS is given by a linear recurrence relation. Then, using (2) and the Hadamard quotient theorem, it follows that f also satisﬁes a linear recurrence relation. Let q be a rational prime not in S, and deﬁne

n(e) = qe

mppD

,

p

p∈S′

where Dp is as in Lemma 2 and e 1. Applying Lemma 2, we see that f(kn(e)) = f(n(e))

whenever k is coprime to n(e). Hence the sequence f assumes inﬁnitely many values inﬁnitely often, and so it cannot satisfy a linear recurrence by a result of Myerson and van der Poorten [14, Prop. 2], giving a contradiction.

Now assume that S is inﬁnite and recall that S = P(Q). Using the Artin product formula and (2), if T = P(Q) \ S′, then

fS(n)fT(n) = |rn − 1||rn − 1|S′′ = |rn − 1||r|nS′′ = an − bn.

Note that both fS and fT are positive integer sequences and the product sequence fSfT satisﬁes a linear recurrence over Q. Moreover, by the Hadamard quotient theorem, fS satisﬁes a linear recurrence over Q if and only if fT satisﬁes a linear recurrence over Q.

Hence, if either fS or fT satisﬁes a linear recurrence, it follows that for n suﬃciently large we have

fS(n) =

d

Pi(n)αni (3)

i=1

and

fT(n) =

e

Qj(n)βjn, (4)

j=1

for some natural numbers d and e and rational polynomials P1,...,Pd,Q1,...,Qe,

and algebraic numbers α1,...,αd,β1,...,βe. Let N be a nonzero natural number with the property that NPi and NQj are integer polynomials and Nαi and Nβj are algebraic integers for i,j ∈ {1,...,d} × {1,...,e}. We let N′ denote the product of the norms of α1,...,αd and β1,...,βe.

Let p be a prime number that does not divide abNN′. We may then re-

gard α1,...,αd,β1,...,βe as elements of the algebraic closure Qp, and since p does not divide N, we have that

|αi|p,|βj| 1

for (i,j) ∈ {1,...,d} × {1,...,e}. Moreover, since p does not divide N′, we have

|αi|p = |βj|p = 1 for (i,j) ∈ {1,...,d} × {1,...,e}. Let G ∈ Q[x] be the monic polynomial of smallest degree that has α1,...,αd,β1,...,βe as zeros. Then, by construction, G has no coeﬃcients with denominators divisible by p when written in lowest terms. We note that G modulo p splits in some extension Fq of Fp, so there is some k 0 such that

k

|αp

i − αi|p &lt; 1 and

k

|βp

j − βj|p &lt; 1

k−1

for (i,j) ∈ {1,...,d} × {1,...,e}. In particular, we have |αp

i − 1|p &lt; 1 for i ∈ {1,...,d} and |βp

k−1

j − 1|p &lt; 1 for j ∈ {1,...,e}. We also have

|Pi(pk − 1) − Pi(−1)|p &lt; 1 and

|Qj(pk − 1) − Qj(−1)|p &lt; 1 for (i,j) ∈ {1,...,d} × {1,...,e} (simply because Pi and Qj are integral polynomials). It follows from (3) and (4) that p divides fS(pk − 1) if and only if p divides di=1 Pi(−1) and p divides fT(n) if and only if p divides ej=1 Qi(−1). Since fS(pk − 1)fT(pk − 1) = ap

k−1 − bp

k−1 ≡ 0 (mod p), we see that

  ≡ 0 (mod p)

 

e

d

Qi(−1)

Pi(−1)

j=1

i=1

for all suﬃciently large primes p. Hence one of di=1 Pi(−1) and ej=1 Qj(−1) must be zero. Without loss of generality, assume that di=1 Pi(−1) = 0. This means that p divides fS(pk − 1) for every prime p that does not divide abNN′. In particular, p  ∈ S for any such prime p.

Thus we may assume that S is ﬁnite and non-empty, and this case has been handled already.

We record two curious consequences for the special case of one-dimensional solenoids.

- Corollary 5. The function FS is rational if and only if the associated zeta function is rational.

Proof. The proof above shows that if FS is rational then fS(n) = an − bn with a &gt; |b| 1, in which case ζθ(z) = 11−−azbz . The other implication is covered by Lemma 1.

- Corollary 6. If FS has radius of convergence 1, then FS has the unit circle as a natural boundary.


Proof. The theorem above shows that if FS is rational, then fS(n) = an − bn, where a &gt; |b| 1, so FS has radius of convergence a1 &lt; 1. Thus, FS having radius of convergence 1 implies that FS is irrational, and the result follows from the Po´lya–Carlson Theorem itself.

As an example of Corollary 6, consider the case where P(Q)\S is ﬁnite and non-empty, so fS(n) grows polynomially in n (as fS corresponds to a sequence of periodic point counts for a system of ﬁnite combinatorial rank [4]), and FS has radius of convergence 1. Then the corollary shows that FS has a natural

boundary. Corollary 6 also applies to many of the cases where S is inﬁnite, but it is not straightforward to exibit examples.

We now turn our attention to ﬁnite S, for which the radius of convergence of FS is always strictly less than 1. It will be useful to consider certain rational functions that arise from congruence conditions, especially for our subsequent work involving Lambert series. The following (a generating function analogue of the Euler product construction for certain Dirichlet series) is readily established using a simple application of the inclusion-exclusion principle.

Lemma 7. For a ﬁnite set of rational primes S, the function HS(z) = n 1 zn, where n runs over all positive integers with p ∤ n for all p ∈ S, is a rational

function of the form

dIzk

I

,

1 − zkI

I∈I

where I = I(S) is a ﬁnite indexing set, dI ∈ {−1,1}, and each kI ∈ N is divisible only by primes appearing in S.

For a singleton set, we write more brieﬂy H{p} = Hp. Thus, for example,

z3 1 − z3

z 1 − z −

.

H3(z) =

The next example is a simpliﬁed account of the case considered by Everest, Stangoe and the third author [5]. It gives a simple illustration of the irrational case in Theorem 4, and the functional equation found may be used to show the existence of a natural boundary in this case.

Example 8. For r = 2, consider F{2,3}, which is the ordinary generating function for the periodic point sequence for the map dual to x  → 2x on Z[16]. For this simple example, we can establish a functional equation to show that F{2,3} has a natural boundary. Let

|2n − 1|3zn,

F(z) =

n 1

so that F{2,3}(z) = F(2z)−F(z). Since F has radius of convergence 1, showing that the unit circle is a natural boundary for F is enough to prove that the

circle |z| = 21 is a natural boundary for F{2,3}. Since F(z) =

1 3

zn,

|n|3zn +

2∤n

2|n

we have F(z) = 31G(z2) + H2(z), where G(z) = n 1 |n|3zn. Furthermore, since H2 is rational, it is enough to show that G has the natural boundary |z| = 1 to establish this for F. Writing n = 3ek, where e 0 and 3 ∤ k, gives

1 3e

G(z) =

e 0

ek =

z3

3∤k

e 0

1 3 e 0

1 3e

e

H3(z3

) = H3(z) +

1 3e

e+1

H3(z3

).

It follows that G(z) = H3(z) + 31G(z3). Using this functional equation inductively, we deduce that there are dense singularites of G on the unit circle,

occuring at 3e-th roots of unity, e ∈ N.

In general, it is diﬃcult to establish functional equations of the same sort to demonstrate a natural boundary. However, for ﬁnite sets S, we are nonetheless able to identify distinguished singularites on the circle of convergence for FS that lead to a natural boundary, by means of the following calculation.

Theorem 9. Let S be a ﬁnite set of rational primes such that |r|p = 1 for all p ∈ S, and let F(z) = n 1 |rn −1|Szn. Then there is a constant E(S) &gt; 0 such that for any q ∈ S and any δ ∈ Z[1/q], with the possible exception of ﬁnitely many values of δ,

|F(λexp(2πδi))| → ∞ as λ → 1− whenever |δ|q &gt; qE(S).

Proof. Let mp denote the multiplicative order of r modulo p for any prime p in S, and note that |rn − 1|p = 1 if and only if mp | n by Lemma 2. Let T comprise the set of primes in S together with all those that divide mp for some p ∈ S. Choose δ ∈ Z[1/q] with

− ordq(δ) &gt; E(S) = 1 + max{ordt(mp) : t ∈ T,p ∈ S} and set E = − ordq(δ) − 1. We wish to consider the behaviour of F(z) when z = λexp(2πδi) and λ → 1−. To do this, we will split up the sum deﬁning F as follows. Let

J = p∈T pe

: 0 ep &lt; E for all p ∈ T and for any j ∈ J, let N(j) denote the set of positive integers n such that ordp(n) = ordp(j)

p

for all p | j and ordp(n) E for all p ∈ T with p ∤ j, so that {N(j)}j∈J forms a partition of N. Notice that

mp | n for some n ∈ N(j) ⇐⇒ mp | n for all n ∈ N(j) for any p ∈ S. Furthermore, if we deﬁne

S(j) = {p ∈ S : p ∤ j and mp | n for some n ∈ N(j)}, then by Lemma 2, for all n ∈ N(j),

|rn − 1|S = cj|n|S(j)

for some non-negative rational constant cj. Hence, we can write F(z) =

cj|n|S(j)zn

j∈J n∈N(j)

=

|n|S(j)zn

cj

n∈N(j)

j:S(j) =∅

G(z)

cj

+

j:S(j)=∅

zn.

n∈N(j)

The second series on the right-hand side (given by summands for which S(j) is empty) is a rational function with radius of convergence 1 by Lemma 7, so has only ﬁnitely many singularities on the circle of convergence |z| = 1. Therefore, for all but ﬁnitely many choices of δ ∈ Z[1/q], this second series is bounded as λ → 1−. From now on assume that δ has been chosen so as to avoid these singularities. To demonstrate the required conclusion of the theorem, it is suﬃcient to show that |G(z)| → ∞ as λ → 1−. For ease of notation, we now omit the clause S(j) = ∅ when writing G(z).

For any j ∈ J, let

U(j) = p∈S(j) pe

: ep E for all p ∈ S(j) , and

p

pE.

j′ = j

p∈T\S(j):p∤j

Note that any n ∈ N(j) can be written uniquely in the form n = uj′k with u in U(j) and p ∤ k for all p ∈ S′(j) = S(j) ∪ {p : p | j}. Hence,

cj u k

′k, (5)

zuj

G(z) =

j u∈U(j)

where k runs through all positive integers with p ∤ k for all p ∈ S′(j). Consider ﬁrst the terms in the series for which ordq(uj) &gt; E. In this case, zuj

′k and the inner sum comprises strictly positive real terms, and diverges as λ → 1−. To complete the proof, we will show that the sum of the remaining terms in the series for G(z) is bounded. For these terms, we have ordq(uj) E.

′k = λuj

First suppose q ∤ uj, so q  ∈ S(j) and q ∤ j, which implies that q  ∈ S′(j). Using Lemma 7 for the corresponding terms of G(z), the inner sum in (5) may be written as HS′(j)(zuj

′

). Moreover, the rational expression given in Lemma 7 shows that

1 |1 − zuj′kI

′

|HS′(j)(zuj

, (6)

)|

|

I∈I(S′(j))

and since q  ∈ S′(j), ordq(uj′kI) = ordq(uj′) = E. Thus there is a constant M(δ,j) &gt; 0 such that

′kI| &gt; M(δ,j).

|1 − zuj

Therefore, using (5) and (6), the sum of terms of G(z) for which q ∤ uj is bounded in absolute value by

cj|I(S′(j))| M(δ,j)u

=

j u∈U(j)

j

cj|I(S′(j))| M(δ,j)

1 pE(1 − 1/p)

.

p∈S(j)

It remains to consider the terms of G(z) for which 0 &lt; ordq(uj) &lt; E. In this case, ordq(uj) = ordq(j) &gt; 0, so q ∈ S′(j). Let S′′(j) = S′(j) \ {q}, and notice that we may write

HS′(j)(w) = HS′′(j)(w) − HS′′(j)(wq)

wk

wqk

I

I

dI

=

−

1 − wkI

1 − wqkI

I∈I(S′′(j))

+ ··· + w(q−1)k

+ w2k

wk

I

I

I

dI

=

1 − wqkI

I∈I(S′′(j))

, (7)

where, q ∤ kI for all I ∈ I(S′′(j)).

Once again, for the terms of G(z) with 0 &lt; ordq(uj) &lt; E, the inner sum in (5) is HS′(j)(zuj

′

), and using (7) we obtain the bound

′

|HS′(j)(zuj

)|

Furthermore, since

q − 1 |1 − zuj′qkI

. (8)

|

I∈I(S′′(j))

ordq(uj′qkI) = 1 + ordq(uj) E, there is a constant M(δ,j) &gt; 0 such that |1 − zuj

′qkI| &gt; M(δ,j). Just as before we can use (5) and (8), to obtain a bound for the remaining terms of G(z). Corollary 10. If S is ﬁnite and FS is irrational, then the circle of convergence of FS is a natural boundary for the function. Proof. Exactly as in the proof of Theorem 4, and without loss of generality, we can assume that fS(n) is given by (2). Then, as in Example 8, write

FS(z) = F(az) − F(bz), where F is given by Theorem 9. Since a &gt; |b| and since F has the unit circle as a natural boundary, this shows that FS has the circle |z| = a1 as a natural boundary.

In the next section we will give an alternative proof of Corollary 10 for higher-dimensional solenoids based on the Po´lya–Carlson Theorem. However, this method does not explicitly reveal why the natural boundary occurs in the way that Theorem 9 does.

To conclude this section, we consider the occurrence of natural boundaries for certain inﬁnite sets of primes S. We begin with the following application of Fabry’s gap Theorem (see Segal [7, Sec. 6.4]).

- Lemma 11. Let a &gt; 1 and let g(n) be an integer-valued sequence satisfying g(n) an for all n 1. Suppose that g(n) does not satisfy a linear recurrence and suppose that for every real number s &gt; 1 there is a sequence of natural numbers n1 &lt; n2 &lt; ··· with nj/j → ∞ such that g(n) &lt; sn for n  ∈ {n1,n2,...}. Then there is some R ∈ [a1,1] such that n 1 g(n)zn admits the circle |z| = R as its natural boundary.

Proof. Let

R−1 = limsup

n→∞

g(n)1/n

and notice that a1 R 1. If R = 1, then the Po´lya–Carlson theorem immediately gives us the result. Let s ∈ (1, R1 ), let N denote the set of natural numbers n such that g(n) &lt; sn, and write {n1,n2,...} for the complement of N in the natural numbers. By assumption nj/j → ∞. Let

G(z) =

n 1

g(n)zn

and

GN(z) =

n∈N

g(n)zn.

Then GN has radius of convergence at least 1s, which is strictly greater than R. Hence the set of singularities of G(z) − GN(z) that lie on the circle of radius R is identical to the set of singularities of G(z) on the circle of radius R. However

G(z) − GN(z) =

j

g(nj)zn

j

has the circle of radius R as its natural boundary by Fabry’s gap Theorem.

- Lemma 12. Let p be a rational prime such that |r|p = 1. Then there is an integer constant A depending only on r such that


n

ℓp log(A) n

log(n) n

|rn − 1|−p 1 &lt;

,

+

where ℓp denotes the smallest natural number n for which |rn − 1|p &lt; 12.

Proof. First note that if p &gt; 2, |rn − 1|p &lt; 1/2 ⇐⇒ |rn − 1|p &lt; 1, so ℓp = mp, where mp is as in Lemma 2, but this is not the case if p = 2. If n is not a multiple of ℓp, then |rn − 1|−p 1 2, by Lemma 2 and Remark 3, so the result is immediate. For n a multiple of ℓp, write n = ℓppek where p ∤ k and e 0. Then, by Lemma 2 and Remark 3,

ppek − 1|−p 1 ℓp|rℓ

pe,

− 1|−p 1pe Aℓ

|rn − 1|−p 1 = |rℓ

p

p

where A is the height of r (so A is an integer constant depending only on r and is independent of p). Furthermore,

pe =

Aℓ

p

e log(p) + ℓp log(A) n

n

,

giving the desired result since e log(p) log(n). Theorem 13. Let S be a set of primes such that P(Q) \ S = {p1 &lt; p2 &lt; ···} is inﬁnite and satisﬁes

log(pn+1) pn −→ ∞ as n → ∞. Then FS admits some circle of radius R 1 as its natural boundary.

- Proof. Let T = P(Q) \ S = {p1 &lt; p2 &lt; ...}. By our earlier assumptions


on S, |r|p = 1 for all p ∈ T. Furthermore fS(n) = |rn − 1|−T1 by the Artin product formula.

Let s &gt; 1 and let C be a natural number with 2 log(A)/C &lt; log(s)/2, where A is the constant appearing in Lemma 12. For each k, we let ℓk denote the smallest natural number such that |rℓ

&lt; 1/2. Note that Aℓ

&gt; pk and so ℓk &gt; log(pk). On the other hand, ℓk pk − 1, when pk = 2. Since

− 1|pj

k

k

pk = o(log(pk+1)) and ℓk+1 &gt; log(pk+1), we see that ℓk+1/ℓk → ∞. Assume that k is large enough to ensure that ℓi &gt; Cℓi−1 for i k and ℓk−1 &gt; max{Cℓ1,...,Cℓk−2}.

Let n be a natural number in {ℓk−1,...,ℓk − 1} that is not in {ℓk−1j : j C}. Then we have fS(n) = i&lt;k |rn − 1|−pi1, since pi cannot divide fS(n) for i k. Note that if n is not a multiple of ℓi then |rn − 1|−pi1 1/2; if n is a multiple of ℓi then |rn − 1|−pi1 sni , where si log(n)/n + ℓi log(A)/n, by Lemma 12. Hence

log(fS(n)) n i&lt;k

log(n) n

+

ℓi log(A) n

k log(n) n

ℓi log(A) n

+

.

i&lt;k

Since ℓi/ℓi−1 → ∞, we see that for n suﬃciently large we must have

log(fS(n)) n

k log(n)/n + 2ℓk−1 log(a)/n if ℓk−1 | n, k log(n)/n + o(1) if ℓk−1 ∤ n.

&lt;

If n is a multiple of ℓk−1 then we must have n &gt; Cℓk−1 by construction, and hence in either case we have

log(fS(n)) n

&lt;

k log(n) n

log(s) 2

+

for k suﬃciently large. We claim that k = o(n/ log(n)). To see this, it is suﬃcient to show that n = o(k log(k)). But n ℓk−1 and ℓk−1 &gt; log(pk−1); moreover, by assumption, log(log(pk−1))) &gt; pk−3 for k suﬃciently large and since pk−3 is necessarily greater than k for k large, we have

n ℓk−1 log(pk−1) &gt; exp(k)

for k large, giving the claim. It follows that for k suﬃciently large there are at most C values of n ∈ {ℓk−1,...,ℓk − 1} for which we have fS(n) &gt; sn. Hence there is some constant B such that

|{n &lt; ℓk+1 : fS(n) &gt; sn}| Ck + B.

Let n1 &lt; n2 &lt; ··· be those natural numbers with the property that fS(n) &gt; sn; that is, fS(n) &gt; sn if and only if n = ni for some i. Then, given a natural number i, there is some k such that Ck+B &lt; i C(k+1)+B. By the remarks above we have ni &gt; ℓk+1. Thus

ni i

ℓk+1 Ck + B + C → ∞

&gt;

as k → ∞, since we have shown that ℓk exp(k) for k suﬃciently large. The result now follows from Lemma 11, taking g(n) = fS(n) and noting that g(n) does not satisfy a non-trivial linear recurrence by Theorem 4.

3. Higher-dimensional groups

A compact connected abelian group X of dimension d 1 has a Pontryagin dual group X that is a subgroup of Qd. For an automorphism θ : X → X, we use the following periodic point counting formula, taken from [11, Th. 1.1]. As before, Fθ(n) denotes the number of points ﬁxed by the automorphism θn, P(K) denotes the set of places of the number ﬁeld K, and for any set of places S in P(K), we write |x|S = v∈S |x|v.

Proposition 14. If θ : X → X is an ergodic automorphism of a ﬁnite dimensional compact connected abelian group, then there exist algebraic number ﬁelds K1,...,Kk, sets of ﬁnite places Tj ⊂ P(Kj) and elements ξj ∈ Kj, no one of which is a root of unity for j = 1,...,k, such that

Fθ(n) =

k

|ξjn − 1|−Tj1. (9)

j=1

The ﬁelds Kj and sets of places Tj appearing above depend only on X and θ, and are obtained by considering X as a module over the Laurent polynomial ring Z[t±1], where the module structure is given by identifying multiplication by t with the application of the dual map θ (a standard procedure for the study of automorphisms of compact abelian groups, see Schmidt [21] for an overview). The precise method for obtaining the formula is constructive and is described in [11, Sec. 4]; it is useful to note from this that Kj = Q(ξj), j = 1,...,k. As in the one-dimensional case, applying the Artin product formula to (9) gives

Fθ(n) =

k

|ξjn − 1|P∞

j ∪Sj, (10)

j=1

where Pj∞ denotes the set of inﬁnite places of Kj and Sj = P(Kj)\Tj. It is also worth noting that [11, Rmk. 1] implies that |ξj|v = 1 for all v ∈ Tj, j = 1,...,k, as θ is an automorphism. The main result of this section is the following.

Theorem 15. Under the assumptions of Proposition 14, suppose that the product in (10) only involves ﬁnitely many places and that |ξj|v = 1 for all v in Pj∞ and j = 1,...,k. Then ζθ is either rational or has a natural boundary at its circle of convergence, and the latter occurs if and only if |ξj|v = 1 for some v ∈ Sj, 1 j k.

The condition that |ξj|v = 1 for all v ∈ Pj∞, j = 1,...,k, is equivalent to the statement that none of the ξj have algebraic conjugates on the unit circle. Hence, for example, the theorem applies if each ξj is a Pisot number. We remark that we do not believe the avoidance of conjugates on the unit circle is necessary for the dichotomy stated in the theorem, but it is essential in the proof we provide. Nonetheless, we obtain the following generalization of Corollary 10.

Corollary 16. If the dimension of X is at most 3 and the product in (10) comprises ﬁnitely many places, then ζθ is rational or has a natural boundary at the circle of convergence.

Proof. If the dimension of X is at most 3 then each of the ﬁeld extensions Kj|Q has degree at most 3. Therefore, if any algebraic conjugate of any ξj lies on the unit circle then ξj must be a root of unity. However, this is precluded by the hypothesis of Proposition 14.

For the proof of Theorem 15 we use the following.

Lemma 17. Let S be a ﬁnite list of places of algebraic number ﬁelds and, for each v ∈ S, let ξv be a non-unit root in the appropriate number ﬁeld such that |ξv|v = 1. Then the function

f(n)zn,

F(z) =

n 1

where f(n) = v∈S |ξvn−1|v for n 1, has the unit circle as a natural boundary. Proof. We will use the notation of Lemma 2. First note that F has radius of convergence 1. For any function G that is analytic inside the unit circle and which can be analytically continued beyond it, both G′ and z  −→ zG′(z) can also be analytically continued beyond it.

Assume, for the purposes of a contradiction, that F has analytic continu-

ation beyond the unit circle. Let ̺ = v∈S ̺v be the sum of all the residue degrees, and repeat the process of diﬀerentiating then multiplying by z pre-

cisely ̺ times, beginning with the function F and ﬁnally obtaining the function n 1 n̺f(n)zn, which by construction is analytic in a region strictly containing the open unit disc (by our initial observation). So too then is the function G deﬁned by

n̺f(n)zn,

G(z) = C

n 1

where C = v∈S Cv−1, the constant Cv being given by Remark 3. Note that limsup

(n̺f(n))1/n = 1,

n→∞

so G also has radius of convergence 1.

We claim that Cn̺f(n) is a positive integer for all n 1. To see this, it is enough to notice that Cv−1n̺

|ξn − 1|v is a positive integer for all n 1, which is shown by Lemma 2. Since G has integer coeﬃcients, radius of convergence 1 and analytic continuation beyond the unit circle, it is a rational function by the Po´lya–Carlson Theorem. Furthermore, H(z) = C n 1 n̺zn deﬁnes a rational function, and F is the Hadamard quotient of G by H. Since the sequence of coefﬁcients f = (f(n)) is drawn from a ﬁnitely generated ring over Z, the Hadamard quotient theorem implies that F is also a rational function. Therefore, f is given by a linear recurrence sequence.

v

Let pv denote the characteristic of the residue ﬁeld Kv and let q be a rational prime coprime to all pv for each v ∈ S. Proceeding as in the proof of Theorem 4, deﬁne n(e) = qe v∈S mvpD

v v, where Dv is given by Lemma 2 and e ∈ N. Then f(kn(e)) = f(n(e)) whenever k is coprime to n(e). Hence, the sequence f takes on inﬁnitely many values inﬁnitely often, which is not possible for a linear recurrence sequence by the result of Myerson and van der Poorten [14]. This contradiction means that the assumption that F has analytic continuation beyond the unit circle is untenable.

Proof (of Theorem 15). Let Sj′ = {v ∈ Sj : |ξj|v = 1}, let

k

|ξjn − 1|Sj\Sj′,

f(n) =

j=1

and let

k

|ξjn − 1|P∞

j ∪Sj′.

g(n) =

j=1

So, Fθ(n) = f(n)g(n) by (10). By the ultrametric property

k

|ξj|nSj′′|ξjn − 1|P∞

,

g(n) =

j

j=1

where Sj′′ = {v ∈ Sj : |ξj|v &gt; 1}. Extending the method of Smale [23] for toral automorphisms, we can expand the product over inﬁnite places using an appropriate symmetric polynomial (see for example [10, Lem. 4.1]) to obtain an expression of the form

dIwIn, (11)

g(n) =

I∈I

where I is a ﬁnite indexing set, dI ∈ {−1,1} and wI ∈ C.

Moreover, since |ξj|v = 1 for all v ∈ Pj∞, j = 1,...,k, there is a dominant term wJ in the expansion (11), for which

k

k

max{|ξj|v,1},

|ξj|S′′

max{|ξj|v,1} =

|wJ| =

j

j=1 v∈Pj∞∪P(Kj)

j=1

v∈Pj∞

and |wJ| &gt; |wI| for all I = J (note that log |wJ| is the topological entropy, as given by [8]). Furthermore, by (11),

 

 .

f(n)(wIz)n n

ζθ(z) = exp

dI

I∈I

n 1

If Sj \ Sj′ = ∅ for all j = 1,...,k, then f(n) ≡ 1, and it follows immediately that ζθ is rational.

Now suppose that Sj \ Sj′ = ∅ for some j. As noted in Lemma 1, we need only exhibit a natural boundary at the circle of convergence for

dI

I∈I

f(n)(wIz)n

n 1

to exibit one for ζθ(z). Moreover, limsupn→∞ f(n)1/n = 1, so for each I ∈ I, the series

f(n)(wIz)n

n 1

has radius of convergence |wI|−1, and since |wJ|−1 &lt; |wI|−1 for all I = J, this means that it suﬃces to show that the circle of convergence |z| = |wJ|−1 is a natural boundary for n 1 f(n)(wIz)n. But this is the case precisely when n 1 f(n)zn has the unit circle as a natural boundary, and this has already been dealt with by Lemma 17.

We conclude with the following example.

Example 18. Suppose X is a two dimensional solenoid, so X ֒→ Q2. Consider an automorphism θ : X → X dual to multiplication by the matrix A = (21 11) on X. In the case X = T2, θ is the well-known cat map which has dynamical zeta function

(1 − z)2 (1 − ξz)(1 − ηz)

ζθ(z) =

, (12) where ξ = (3 + √5)/2 and η = ξ−1 = (3 −

√5)/2. More generally, the method of [11, Sec. 4] shows that there are natural Z[ξ±1]-module embeddings Z[ξ±1 ] ֒→ X ֒→ Q(ξ), where X is considered as a Z[ξ±1]-module by identifying multiplication by A with multiplication by ξ. Dynamically, this means that the cat map on T2 is always an algebraic factor of (X,θ). Furthermore, the places appearing in (10) are a subset of P∞(Q(ξ)) ∪ P(Q(ξ)) and, by expanding the product over inﬁnite places, this formula simpliﬁes to

Fθ(n) = (ξn + ηn − 2)|ξn − 1|S,

where S is the set of places v ∈ P(Q(ξ)) for which |·|v is unbounded on X under the natural embedding X ֒→ Q(ξ). In the case S = ∅, ζθ is given by (12). In any other case when S is ﬁnite, ζθ is shown to have a natural boundary on the circle |z| = η by Theorem 15.

References

- [1] J. Buzzi, ‘Some remarks on random zeta functions’, Ergodic Theory Dynam. Systems 22 (2002), no. 4, 1031–1040.
- [2] F. Carlson, ‘Uber¨ ganzwertige Funktionen’, Math. Z. 11 (1921), no. 1-2, 1–23.
- [3] V. Chothi, G. Everest, and T. Ward, ‘S-integer dynamical systems: periodic points’, J. Reine Angew. Math. 489 (1997), 99–132.
- [4] G. Everest, R. Miles, S. Stevens, and T. Ward, ‘Dirichlet series for ﬁnite combinatorial rank dynamics’, Trans. Amer. Math. Soc. 362 (2010), no. 1, 199–227.
- [5] G. Everest, V. Stangoe, and T. Ward, ‘Orbit counting with an isometric direction’, in Algebraic and topological dynamics, in Contemp. Math. 385, pp. 293–302 (Amer. Math. Soc., Providence, RI, 2005).
- [6] G. Everest, A. van der Poorten, I. Shparlinski, and T. Ward, Recurrence sequences, in Mathematical Surveys and Monographs 104 (American Mathematical Society, Providence, RI, 2003).
- [7] F. Grunewald and D. Segal, ‘Decision problems concerning S-arithmetic groups’, J. Symbolic Logic 50 (1985), no. 3, 743–772.
- [8] D. A. Lind and T. Ward, ‘Automorphisms of solenoids and p-adic entropy’, Ergodic Theory Dynam. Systems 8 (1988), no. 3, 411–419.
- [9] A. Manning, ‘Axiom A diﬀeomorphisms have rational zeta functions’, Bull. London Math. Soc. 3 (1971), 215–220.
- [10] R. Miles, ‘Zeta functions for elements of entropy rank-one actions’, Ergodic Theory Dynam. Systems 27 (2007), no. 2, 567–582.
- [11] R. Miles, ‘Periodic points of endomorphisms on solenoids and related groups’, Bull. Lond. Math. Soc. 40 (2008), no. 4, 696–704.
- [12] R. Miles, M. Staines, and T. Ward, Dynamical invariants for group automorphisms. http://arxiv.org/abs/1306.6030.
- [13] P. Moss, The arithmetic of realizable sequences (Ph.D. thesis, Univ. of East Anglia, 2003).


- [14] G. Myerson and A. J. van der Poorten, ‘Some problems concerning recurrence sequences’, Amer. Math. Monthly 102 (1995), no. 8, 698–705.
- [15] A. Pakapongpun and T. Ward, ‘Orbits for products of maps’, Thai J. Math.

(2013). To appear.

- [16] G. Po´lya, ‘Uber¨ gewisse notwendige Determinantenkriterien f¨ur die Fortsetzbarkeit einer Potenzreihe’, Math. Ann. 99 (1928), no. 1, 687–706.
- [17] A. J. v. d. Poorten, ‘Solution de la conjecture de Pisot sur le quotient de Hadamard de deux fractions rationnelles’, C. R. Acad. Sci. Paris Se´r. I Math. 306 (1988), no. 3, 97–102.
- [18] Y. Puri and T. Ward, ‘Arithmetic and growth of periodic orbits’, J. Integer Seq. 4 (2001), no. 2, Article 01.2.1, 18 pp.
- [19] D. Ramakrishnan and R. J. Valenza, Fourier analysis on number ﬁelds, in Graduate Texts in Mathematics 186 (Springer-Verlag, New York, 1999).
- [20] R. Rumely, ‘Notes on van der Poorten’s proof of the Hadamard quotient theorem. I, II’, in Se´minaire de The´orie des Nombres, Paris 1986–87, in Progr. Math. 75, pp. 349–382, 383–409 (Birkha¨user Boston, Boston, MA, 1988).
- [21] K. Schmidt, Dynamical systems of algebraic origin, in Progress in Mathematics 128 (Birkha¨user Verlag, Basel, 1995).
- [22] S. L. Segal, Nine introductions in complex analysis, in North-Holland Mathematics Studies 208 (Elsevier Science B.V., Amsterdam, revised ed., 2008).
- [23] S. Smale, ‘Diﬀerentiable dynamical systems’, Bull. Amer. Math. Soc. 73

(1967), 747–817.

- [24] T. Ward, ‘Dynamical zeta functions for typical extensions of full shifts’, Finite Fields Appl. 5 (1999), no. 3, 232–239.
- [25] A. Weil, Basic number theory, in Die Grundlehren der mathematischen Wissenschaften, Band 144 (Springer-Verlag New York, Inc., New York, 1967).


