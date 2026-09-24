## Towards a P´olya–Carlson dichotomy for algebraic dynamics

Jason Bell a, Richard Miles b, Thomas Ward c,∗

a Department of Pure Mathematics, University of Waterloo, ON, CANADA N2L 3G1 b School of Mathematics, University of East Anglia, NR4 7TJ, UK c Department of Mathematical Sciences, Durham University, DH1 3LE, UK

Abstract

We present results and background rationale in support of a P´olya–Carlson di- chotomy between rationality and a natural boundary for the analytic behaviour of dynamical zeta functions of compact group automorphisms.

1. Introduction Let θ : X → X be a continuous map on a compact metric space with the property that
Fθ(n) = |{x ∈ X | θ n x = x}|

is finite for all n > 1. The associated dynamical zeta function

∑ F θ

(n)
ζ θ

(z) = exp z
n n n>1

is an invariant of topological conjugacy for the map θ, and the analytic properties of the zeta function and weighted versions of it may be used to study orbit- growth and other properties of θ. In particular, for situations in which the zeta function has a finite positive radius of convergence and a meromorphic extension beyond the radius of convergence Tauberian methods may be used to relate

# arXiv:1307.2369v1 [math.DS] 9 Jul 2013

analytic properties of singularities of the zeta function to orbit-growth properties of the map. For smooth maps with sufficiently uniform hyperbolic behaviour, the zeta function is rational (see Manning [9]), and in particular hyperbolic toral automorphisms have this property. On the other hand, for some natural families of dynamical systems the arithmetic and analytic properties of the zeta function are known to be very different. The third author [24], for a family of isometric extensions of the full shift on p symbols (p a prime) parametrised by a probability space, shows that with the possible exception of two values of p the dynamical zeta function is not an algebraic function almost surely. Everest, Stangoe and

∗ Corresponding author.

Preprint submitted to Elsevier August 18, 2021

the third author [5] studied the specific automorphism of a compact group dual to the automorphism r 7→ 2r on Z[ 1 6], showing it to have a natural boundary on the circle |z| = 2 1 (we refer to Segal [22, Ch. 6] for a convenient introduction to the theory of complex functions with natural boundary). Buzzi [1] shows that a certain weighted random zeta function has a natural boundary. In a different direction, for dynamical systems with a polynomial growth bound on the number of periodic orbits, a more natural complex function that captures all the periodic point data is given by an orbit Dirichlet series, and many natural examples are known to have infinitely many singularities on the critical line with no lower bound on their separation by work of Everest, Stevens et al. [4], or even to have a natural boundary in calculations of Pakapongpun and the third author [15]. One of the fundamental links between the arithmetic properties of the co- efficients of a complex power series and its analytic behaviour is given by the P´olya–Carlson theorem [2], [16].

P´olya–Carlson Theorem. A power series with integer coefficients and radius of convergence 1 is either rational or has the unit circle as a natural boundary.

Unfortunately, while there are some natural group automorphisms whose zeta function has radius of convergence 1, many do not – and for most (in cardinality) it is not at all clear how to compute the radius of convergence without refined information about the arithmetic of linear recurrence sequences. The suggestion we wish to explore here is that there is a P´olya–Carlson dichotomy for group automorphisms in exactly the same sense: the zeta func- tion of a compact group automorphism is either rational or admits a natural boundary at its radius of convergence. We cannot prove this statement, but will show it for a large class of automorphisms of connected finite-dimensional groups (these groups are called solenoids). In addition, the arguments here do we hope make this suggestion plausible, and clarify what sort of issues would arise in attempting to prove the full statement. In addition to the P´olya–Carlson theorem, we will make essential use of the Hadamard quotient theorem (see van der Poorten [17] and Rumely [20]).

Hadamard Quotient ∑ Theorem. ∑ Let K be a field of characteristic zero, and suppose thatn>0bnz n andn>1cnz n in K[[z]] are expansions of rational functions. If there is a finitely-generated ring ∑ R over Z with an= c b n n ∈ R for all n > 1, thenn>0anz n is also the expansion of a rational function.

Given the fact that there are well-known arithmetical constraints on the possible sequences (Fθ(n)) of periodic point counts for any map (see Puri and the third author [18]), and additional (less well-known) constraints in the case of group automorphisms (see the thesis of Moss [13] for more details, or the survey of Staines et al. [12] for an example of linear recurrent divisibility sequence that counts periodic points for some map but that cannot be the periodic point count for a group automorphism), we should point out that the suggested dichotomy certainly cannot hold for all maps. To see this, notice for example that there is

( 2nn ) a continuous map θ with Fθ(n) = for all n > 1 (by work of Puri and the third author [18]) and so ∑ 1 Fθ(n)z n = √ − 1. n>1 1 − 4z

In the parameter space of all compact abelian group automorphisms over which we are suggesting the dichotomy holds, the results below are restricted in three different ways. Removing the assumption of connectedness — or at least dealing with the totally disconnected case — is likely to be relatively straight- forward because of the additional information available about the arithmetic properties of linear recurrence sequences over finite fields, and it is expected that the most interesting arithmetic questions occur in the connected setting considered here. The bound on the topological dimension of the compact group is needed to avoid Salem numbers, the familiar bane of several investigations in arithmetic and dynamics. Removing this bound on the face of it would in- volve subtle Diophantine problems involving linear forms in logarithms. The third way in which we restrict the cases we deal with concerns a subset S of a countable collection P of places of a number field. We are able to handle the situations in which S is finite or infinite but extremely thin, and the case in which P \ S is finite. Understanding the general case seems to require different techniques.

2. One-dimensional solenoids A one-dimensional solenoid X has a Pontryagin dual group isomorphic to a subgroup of Q. Given an automorphism θ : X → X of a one-dimensional solenoid, the dual group naturally carries the structure of a module over a ring of the form Z[r
±1], where r ∈ Q × and multiplication by r corresponds to appli- cation of the dual automorphism θ̂. To avoid trivial (from a dynamical point of view, non-ergodic) automorphisms, we assume r 6= ±1 throughout. For a more detailed account of these systems, we refer to the papers of Chothi, Everest and the third author [3] and the recent survey by Staines et al. [12]. Relevant background and references for all the results we will need on linear recurrence sequences may be found in the monograph of Everest, van der Poorten, Shpar- linski and the third author [6]. There is a convenient formula for Fθ(n), which we shall use as the basis for our discussion. Since there may be uncountably many non-conjugate automor- phisms of one-dimensional solenoids that share the same zeta function (we refer to Miles [11, Ex. 1] for an example), this not only avoids complex classification problems for these systems but has the added advantage that no background in algebraic dynamics is needed to access the main results of this section; instead the formula (1) below serves as a starting point. Let P (Q) denote the set of rational primes. ∏ For any x ∈ Q and S ⊂ P (Q), write |x|S= p∈S |x|p. Miles [11, Th. 3.1] shows that there is a distinguished set of primes T ⊂ P (Q) such that Fθ(n) = |r n −1| − T 1, for all n > 1, and that |r|p= 1

for all p ∈ T (see Miles [11, Rmk. 1]). Therefore, by the Artin product formula (see Weil [25, Sec. IV.4] for a complete treatment of the valuation theory of number fields used here) we have

Fθ(n) = |r n − 1| · |r n − 1|S, (1)

where S = P (Q) \ T. Furthermore, |r|p6= 1 necessarily implies that p ∈ S. If T = ∅, then we obtain the trivial sequence (1, 1,.. .), so we assume that T 6= ∅ throughout. In this section, we do not discuss further the problem of determining which dynamical systems give rise to the same formula (1), it is sufficient to note that for any r 6= ±1 and any S ⊂ P (Q) with |r|p= 1 for all p ∈ P (Q) \ S, the automorphism x 7→ rx on the ring R = Z[ 1 p : p ∈ S]

dualizes to an automorphism θ of the solenoid X = R̂, and its sequence of periodic point counts is given by (1). We refer to [3] for further details of this construction. From now on, we assume that r ∈ Q \ {±1} is fixed and consider the se- quences (fS) defined by fS(n) = |r n − 1∑| · |r n − 1|Sfor n > 1 that arise by varying the set S. We also write FS (z) =n>1fS(n)z n for the associated ordi- nary generating function. We are able to concentrate on the ordinary generating function rather than the zeta function (and hence have more ready access to the theory of linear recurrence sequences) because of the following fundamental relationship. ∑ n Lemma 1. Let F (z) =n>1Fθ(n)z. If ζθis rational then F is rational. If ζθ has analytic continuation beyond its circle of convergence, then so too does F. In particular, the existence of a natural boundary at the circle of convergence for F implies the existence of a natural boundary for ζθ.

Proof. This follows from the fact that F (z) = zζθ′(z)/ζθ(z).

In order to handle the sequence fS= (fS(n)) more easily, we need a way to evaluate expressions of the form |r n − 1|pwhen |r|p= 1. To this end, the following lemma is useful, and we state this in the more general setting of number fields, since this will be needed in the next section. Moreover, it will be necessary to deal with number fields of unknown degree for the putative linear recurrence sequences that arise inside arguments by contradiction. Let K be an algebraic number field, and let P (K) denote the set of places of K. For a place v ∈ P (K) with |ξ|v= 1, let Kvdenote the residue class field, let mvdenote the multiplicative order of the image of ξ in K × v, and let ̺vdenote the residue degree. We assume that | · |vis normalized so that the Artin product formula holds (we refer to Ramakrishnan and Valenza [19] or Weil [25, Sec. IV.4] for the details).

Lemma 2. Let p be the characteristic of Kv. There exists a non-negative integer constant Dv> 0 and a rational constant Cv> 0, such that for any n ∈ N, { n1 if mv∤ n, |ξ − 1|v=̺ v Cv|n|pif mv| n and ordp(n) > Dv,

and |ξ n − 1|vassumes at most finitely many values otherwise.

Proof. See [10, Lem. 4.9], for example.

Remark 3. The proof of [10, Lem. 4.9] shows in fact that Dvis the least positive integer D such that

mpp D+1 mpp D |ξ − 1|v= |p|v|ξ − 1|v,

and also that D − v mppv Cv= |p|v D|ξ − 1|v.

Furthermore, in the particular case K = Q, Dp= 0 when p > 2, and Dp∈ {0, 1} when p = 2.

We begin by establishing precisely when FS is rational.

Theorem 4. The function FS is rational if and only if |r|p6= 1 for all p ∈ S.

Proof. Let S ′ = {p ∈ S : |r|p= 1} and S ′′ = {p ∈ S : |r|p> 1}. Then

f S(n) = |r n − 1||r| n S′′ f (n),

where f (n) = |r n − 1|S′. If r = a/b, then without loss of generality we can assume that a > |b| because ζθ= ζθ−1. Then

|r n − 1||r| n S′′ = a n − b n ⇒ fS(n) = (a n − b n )f (n), (2)

and this shows immediately that FS is rational if S ′ = ∅. To prove the converse, we assume that S ′ 6= ∅ and aim to show that the sequence fSdoes not satisfy a linear recurrence over Q, which will in turn imply that FS is irrational. To begin with, assume that S is finite, so the sequence f = (f (n)) lies in a finitely generated extension of Z. For a contradiction, assume that fSis given by a linear recurrence relation. Then, using (2) and the Hadamard quotient theorem, it follows that f also satisfies a linear recurrence relation. Let q be a rational prime not in S, and define ∏ n(e) = q e mpp Dp, p∈S′

where Dpis as in Lemma 2 and e > 1. Applying Lemma 2, we see that

### f (kn(e)) = f (n(e))

whenever k is coprime to n(e). Hence the sequence f assumes infinitely many values infinitely often, and so it cannot satisfy a linear recurrence by a result of Myerson and van der Poorten [14, Prop. 2], giving a contradiction.

Now assume that S is infinite and recall that S 6= P (Q). Using the Artin product formula and (2), if T = P (Q) \ S ′, then

f S(n)fT(n) = |r n − 1||r n − 1|S′′ = |r n − 1||r| n S′′ = a n − b n.

Note that both fSand fTare positive integer sequences and the product se- quence fSfTsatisfies a linear recurrence over Q. Moreover, by the Hadamard quotient theorem, fSsatisfies a linear recurrence over Q if and only if fTsatisfies a linear recurrence over Q. Hence, if either fSor fTsatisfies a linear recurrence, it follows that for n sufficiently large we have

∑ d f S(n) = Pi(n)α n i(3) i=1

and ∑ e f T(n) = Qj(n)βjn, (4) j=1

for some natural numbers d and e and rational polynomials

P₁,..., Pd, Q₁,..., Qe,

and algebraic numbers α₁,..., αd, β₁,..., βe. Let N be a nonzero natural num- ber with the property that N Piand N Qjare integer polynomials and N αi and N βjare algebraic integers for i, j ∈ {1,..., d} × {1,..., e}. We let N ′

denote the product of the norms of α₁,..., αdand β₁,..., βe. Let p be a prime number that does not divide abN N ′. We may then re- gard α₁,..., αd, β₁,..., βeas elements of the algebraic closure Qp, and since p does not divide N, we have that

|αi|p, |βj|61

for (i, j) ∈ {1,..., d} × {1,..., e}. Moreover, since p does not divide N ′, we have |αi|p= |βj|p= 1

for (i, j) ∈ {1,..., d} × {1,..., e}. Let G ∈ Q[x] be the monic polynomial of smallest degree that has α₁,..., αd, β₁,..., βeas zeros. Then, by construc- tion, G has no coefficients with denominators divisible by p when written in lowest terms. We note that G modulo p splits in some extension Fqof Fp, so there is some k > 0 such that

p k |αi− αi|p< 1

and k |βjp− βj|p< 1

k −1 for (i, j) ∈ {1,..., d} × {1,..., e}. In particular, we have |αip− 1|p< 1 k −1 for i ∈ {1,..., d} and |βjp− 1|p< 1 for j ∈ {1,..., e}. We also have

|Pi(p k − 1) − Pi(−1)|p< 1

and |Qj(p k − 1) − Qj(−1)|p< 1

for (i, j) ∈ {1,..., d} × {1,..., e} (simply because Piand Qjare integral poly- nomials). It follows from (3) and (4) that p divides fS(p k − 1) if and only if p ∑d∑e dividesi=1Pi(−1) and p divides fT(n) if and only if p dividesj=1Qi(−1). k k p k −1 p k −1 Since fS(p − 1)fT(p − 1) = a − b ≡ 0 (mod p), we see that

( d )  e  ∑ ∑ Pi(−1)  Qi(−1) ≡ 0 (mod p) i=1 j=1

∑d∑e for all sufficiently large primes p. Hence one of i=1 Pi(−1) and j=1 Qj(−1) ∑d must be zero. Without loss of generality, assume thati=1Pi(−1) = 0. This means that p divides fS(p k − 1) for every prime p that does not divide abN N ′. In particular, p 6∈ S for any such prime p. Thus we may assume that S is finite and non-empty, and this case has been handled already.

We record two curious consequences for the special case of one-dimensional solenoids.

function FS

|Corollary 5. The|is rational|if and only|if the associated|zeta|
|---|---|---|---|---|
|function is rational.|||||
|Proof. The proof above shows that if FS||is rational then f|(n) = a|− b|
|with a > |b| > 1, in which case ζ|(z) =|. The other implication is covered|||

S n n

θ 11− −az bz

### by Lemma 1.

Corollary 6. If FS has radius of convergence 1, then FS has the unit circle as a natural boundary.

Proof. The theorem above shows that if FS is rational, then fS(n) = a n − b n, where a > |b| > 1, so FS has radius of convergence a 1 < 1. Thus, FS having radius of convergence 1 implies that FS is irrational, and the result follows from the P´olya–Carlson Theorem itself.

As an example of Corollary 6, consider the case where P (Q) \ S is finite and non-empty, so fS(n) grows polynomially in n (as fScorresponds to a sequence of periodic point counts for a system of finite combinatorial rank [4]), and FS has radius of convergence 1. Then the corollary shows that FS has a natural

boundary. Corollary 6 also applies to many of the cases where S is infinite, but it is not straightforward to exibit examples. We now turn our attention to finite S, for which the radius of convergence of FS is always strictly less than 1. It will be useful to consider certain rational functions that arise from congruence conditions, especially for our subsequent work involving Lambert series. The following (a generating function analogue of the Euler product construction for certain Dirichlet series) is readily established using a simple application of the inclusion-exclusion principle. ∑ n Lemma 7. For a finite set of rational primes S, the function HS (z) =n>1z, where n runs over all positive integers with p ∤ n for all p ∈ S, is a rational function of the form ∑ d I z k I k I, 1 − z I ∈I where I = I(S) is a finite indexing set, dI∈ {−1, 1}, and each kI∈ N is divisible only by primes appearing in S.

For a singleton set, we write more briefly H{p}= Hp. Thus, for example,

z z³ H₃(z) = − 3. 1 − z 1 − z

The next example is a simplified account of the case considered by Everest, Stangoe and the third author [5]. It gives a simple illustration of the irrational case in Theorem 4, and the functional equation found may be used to show the existence of a natural boundary in this case.

Example 8. For r = 2, consider F{2,3}, which is the ordinary generating func- tion for the periodic point sequence for the map dual to x 7→ 2x on Z[ 1 6]. For this simple example, we can establish a functional equation to show that F{2,3} has a natural boundary. Let ∑ F (z) = |2 n − 1|3z n, n>1

so that F{2,3}(z) = F (2z) − F (z). Since F has radius of convergence 1, showing that the unit circle is a natural boundary for F is enough to prove that the circle |z| = 2 1 is a natural boundary for F{2,3}. Since

1 ∑n∑n F (z) = |n|3z + z, 3 2|n 2∤n

1 2 ∑ n we have F (z) = 3 G(z) + H₂(z), where G(z) =n>1|n|3z. Furthermore, since H₂ is rational, it is enough to show that G has the natural boundary |z| = 1 to establish this for F. Writing n = 3 e k, where e > 0 and 3 ∤ k, gives ∑1∑e∑ 1 e 1 ∑ 1 e+1 G(z) = e z³ k = e H₃(z³) = H₃(z) + e H₃(z³). 3 3 3 3 e>0 3∤k e>0 e>0

It follows that G(z) = H₃(z) + 3 1 G(z³). Using this functional equation in- ductively, we deduce that there are dense singularites of G on the unit circle, occuring at 3 e -th roots of unity, e ∈ N.

In general, it is difficult to establish functional equations of the same sort to demonstrate a natural boundary. However, for finite sets S, we are nonetheless able to identify distinguished singularites on the circle of convergence for FS that lead to a natural boundary, by means of the following calculation.

Theorem 9. Let S be a∑finite set of rational primes such that |r|p= 1 for all p ∈ S, and let F (z) = n>1 |r n − 1|Sz n. Then there is a constant E(S) > 0 such that for any q ∈ S and any δ ∈ Z[1/q], with the possible exception of finitely many values of δ, |F (λ exp(2πδi))| → ∞

as λ → 1 − whenever |δ|q> q E(S).

Proof. Let mpdenote the multiplicative order of r modulo p for any prime p in S, and note that |r n − 1|p6= 1 if and only if mp| n by Lemma 2. Let T comprise the set of primes in S together with all those that divide mpfor some p ∈ S. Choose δ ∈ Z[1/q] with

− ordq(δ) > E(S) = 1 + max{ordt(mp) : t ∈ T, p ∈ S}

and set E = − ordq(δ) − 1. We wish to consider the behaviour of F (z) when

### z = λ exp(2πδi)

and λ → 1 −. To do this, we will split up the sum defining F as follows. Let {∏} J = p∈T p e p: 0 6 e p< E for all p ∈ T

and for any j ∈ J, let N (j) denote the set of positive integers n such that

### ordp(n) = ordp(j)

for all p | j and ordp(n) > E for all p ∈ T with p ∤ j, so that {N (j)}j∈Jforms a partition of N. Notice that

mp| n for some n ∈ N (j) ⇐⇒ mp| n for all n ∈ N (j)

for any p ∈ S. Furthermore, if we define

S(j) = {p ∈ S : p ∤ j and mp| n for some n ∈ N (j)},

then by Lemma 2, for all n ∈ N (j),

|r n − 1|S= cj|n|S(j)

for some non-negative rational constant cj. Hence, we can write ∑ ∑ F (z) = cj|n|S(j)z n

j∈J n∈N (j) ∑ ∑ ∑ ∑ = cj|n|S(j)z n + cjz n. j:S(j)6=∅ n∈N (j) j:S(j)=∅ n∈N (j) ︸ ︷︷ ︸ G(z)

The second series on the right-hand side (given by summands for which S(j) is empty) is a rational function with radius of convergence 1 by Lemma 7, so has only finitely many singularities on the circle of convergence |z| = 1. Therefore, for all but finitely many choices of δ ∈ Z[1/q], this second series is bounded as λ → 1 −. From now on assume that δ has been chosen so as to avoid these singularities. To demonstrate the required conclusion of the theorem, it is sufficient to show that |G(z)| → ∞ as λ → 1 −. For ease of notation, we now omit the clause S(j) 6= ∅ when writing G(z). For any j ∈ J, let {∏} U (j) = p∈S(j) p e p: e p> E for all p ∈ S(j),

and ∏ j ′ = j p E. p∈T \S(j):p∤j

Note that any n ∈ N (j) can be written uniquely in the form n = uj ′ k with u in U (j) and p ∤ k for all p ∈ S ′

(j) = S(j) ∪ {p : p | j}. Hence, ∑ ∑ c
j ∑′ G(z) = z uj k, (5) j u∈U (j) u k

where k runs through all positive integers with p ∤ k for all p ∈ S ′

(j). Consider uj k ′ uj k
′ first the terms in the series for which ordq(uj) > E. In this case, z = λ and the inner sum comprises strictly positive real terms, and diverges as λ → 1 −. To complete the proof, we will show that the sum of the remaining terms in the series for G(z) is bounded. For these terms, we have ordq(uj) 6 E. First suppose q ∤ uj, so q 6∈ S(j) and q ∤ j, which implies that q 6∈ S ′

(j).
Using Lemma 7 for the corresponding terms of G(z), the inner sum in (5) may uj ′ be written as HS′(j)(z). Moreover, the rational expression given in Lemma 7 shows that ∑ uj ′ 1 |HS′(j)(z)| 6 uj′kI, (6) ′ |1 − z | I ∈I(S (j))

and since q 6∈ S ′

(j), ordq(uj
′ kI) = ordq(uj ′ ) = E. Thus there is a con- stant M (δ, j) > 0 such that

uj k ′ I |1 − z | > M (δ, j).

Therefore, using (5) and (6), the sum of terms of G(z) for which q ∤ uj is bounded in absolute value by ∑ ∑ c j |I(S ′

(j))| ∑ cj|I(S
′

(j))| ∏ 1
= E. j u∈U (j) M (δ, j)u j M (δ, j) p∈S(j) p (1 − 1/p)

It remains to consider the terms of G(z) for which 0 < ordq(uj) < E. In this case, ordq(uj) = ordq(j) > 0, so q ∈ S ′

(j). Let S ′′
(j) = S ′
(j) \ {q}, and
notice that we may write

HS′(j)(w) = HS′′(j)(w) − HS′′(j)(w q ) ∑ ( w k IwqkI ) = dI k I − qkI ′′ 1 − w 1 − w I ∈I(S (j)) ∑ ( w k I+ w2kI+ · · · + w(q−1)kI ) = dI qkI, (7) ′′ 1 − w I ∈I(S (j))

where, q ∤ kIfor all I ∈ I(S ′′

(j)).
Once again, for the terms of G(z) with 0 < ordq(uj) < E, the inner sum uj ′ in (5) is HS′(j)(z), and using (7) we obtain the bound

uj ′∑ q − 1 |HS′(j)(z)| 6 uj′qkI

. (8)
′′ |1 − z | I ∈I(S (j))

### Furthermore, since

ordq(uj ′ qkI) = 1 + ordq(uj) 6 E,

uj qk ′ I there is a constant M (δ, j) > 0 such that |1 − z | > M (δ, j). Just as before we can use (5) and (8), to obtain a bound for the remaining terms of G(z).

Corollary 10. If S is finite and FS is irrational, then the circle of convergence of FS is a natural boundary for the function.

Proof. Exactly as in the proof of Theorem 4, and without loss of generality, we can assume that fS(n) is given by (2). Then, as in Example 8, write

FS (z) = F (az) − F (bz),

where F is given by Theorem 9. Since a > |b| and since F has the unit circle as a natural boundary, this shows that FS has the circle |z| = a 1 as a natural boundary.

In the next section we will give an alternative proof of Corollary 10 for higher-dimensional solenoids based on the P´olya–Carlson Theorem. However, this method does not explicitly reveal why the natural boundary occurs in the way that Theorem 9 does. To conclude this section, we consider the occurrence of natural boundaries for certain infinite sets of primes S. We begin with the following application of Fabry’s gap Theorem (see Segal [7, Sec. 6.4]).

Lemma 11. Let a > 1 and let g(n) be an integer-valued sequence satisfy- ing g(n) 6 a n for all n > 1. Suppose that g(n) does not satisfy a linear recurrence and suppose that for every real number s > 1 there is a sequence of natural numbers n₁ < n₂ < · · · with nj/j → ∞ such that∑g(n) < s n

for n 6∈ {n₁, n₂,.. .}. Then there is some R ∈ [ a 1, 1] such thatn>1g(n)z n

admits the circle |z| = R as its natural boundary.

Proof. Let R −1 = lim sup g(n) 1/n n→∞ and notice that a 1 6R6 1. If R = 1, then the P´olya–Carlson theorem im- mediately gives us the result. Let s ∈ (1, R 1 ), let N denote the set of natural numbers n such that g(n) < s n, and write {n₁, n₂,.. .} for the complement of N in the natural numbers. By assumption nj/j → ∞. Let ∑ G(z) = g(n)z n

n>1

and ∑ GN (z) = g(n)z n. n∈N Then GN has radius of convergence at least 1 s, which is strictly greater than R. Hence the set of singularities of G(z) − GN (z) that lie on the circle of radius R is identical to the set of singularities of G(z) on the circle of radius R. However ∑ G(z) − GN (z) = g(nj)z n j j

has the circle of radius R as its natural boundary by Fabry’s gap Theorem.

Lemma 12. Let p be a rational prime such that |r|p= 1. Then there is an integer constant A depending only on r such that ()n n −log(n) ℓplog(A) |r − 1|p 1< +, n n

where ℓpdenotes the smallest natural number n for which |r n − 1|p< 1 2.

Proof. First note that if p > 2, |r n − 1|p< 1/2 ⇐⇒ |r n − 1|p< 1, so ℓp= mp, where mpis as in Lemma 2, but this is not the case if p = 2. If n is not a multiple of ℓp, then |r n − 1| − p 16 2, by Lemma 2 and Remark 3, so the result is immediate. For n a multiple of ℓp, write n = ℓpp e k where p ∤ k and e > 0. Then, by Lemma 2 and Remark 3, n − ℓppek − ℓp − e ℓp e |r − 1|p 1= |r − 1|p 16 ℓp|r − 1|p 1p 6 A p,

where A is the height of r (so A is an integer constant depending only on r and is independent of p). Furthermore, ()n ℓ p e e log(p) + ℓplog(A) A p =, n

giving the desired result since e log(p) 6 log(n).

Theorem 13. Let S be a set of primes such that P (Q) \ S = {p₁ < p₂ < · · · } is infinite and satisfies log(pn+1) −→ ∞ pn

as n → ∞. Then FS admits some circle of radius R 6 1 as its natural boundary.

Proof. Let T = P (Q) \ S = {p₁ < p₂ <.. .}. By our earlier assumptions on S, |r|p= 1 for all p ∈ T. Furthermore fS(n) = |r n − 1| − T 1 by the Artin product formula. Let s > 1 and let C be a natural number with 2 log(A)/C < log(s)/2, where A is the constant appearing in Lemma 12. For each k, we let ℓkdenote the smallest natural number such that |r ℓ k− 1| p j< 1/2. Note that A ℓ k> p k and so ℓk> log(pk). On the other hand, ℓk6 pk− 1, when pk6= 2. Since

pk= o(log(pk+1))

and ℓk+1> log(pk+1), we see that ℓk+1/ℓk→ ∞. Assume that k is large enough to ensure that ℓi> Cℓi−1for i > k and

ℓ k−1> max{Cℓ₁,..., Cℓk−2}.

Let n be a natural number in ∏ {ℓk−1,..., ℓk− 1} that is not in {ℓk−1j : j 6 C}. Then we have fS(n) = i<k |r n − 1| − p i 1, since picannot divide fS(n) for i > k. Note that if n is not a multiple of ℓithen |r n − 1| − p i 1 > 1/2; if n is a multiple of ℓithen |r n − 1| − p i 1 6 s n i, where si6 log(n)/n + ℓilog(A)/n, by Lemma 12. Hence ∑ () ∑ ℓ log(fS(n)) log(n) ℓilog(A) k log(n)ilog(A) 6 + 6 +. n n n n n i<k i<k

Since ℓi/ℓi−1→ ∞, we see that for n sufficiently large we must have { log(fS(n)) k log(n)/n + 2ℓk−1log(a)/n if ℓk−1| n, < n k log(n)/n + o(1) if ℓk−1∤ n.

If n is a multiple of ℓk−1then we must have n > Cℓk−1by construction, and hence in either case we have

log(fS(n)) k log(n) log(s) < + n n 2

for k sufficiently large. We claim that k = o(n/ log(n)). To see this, it is sufficient to show that n = o(k log(k)). But n > ℓk−1and ℓk−1> log(pk−1); moreover, by assumption, log(log(pk−1))) > pk−3for k sufficiently large and since pk−3is necessarily greater than k for k large, we have

### n > ℓk−1> log(pk−1) > exp(k)

for k large, giving the claim. It follows that for k sufficiently large there are at most C values of n ∈ {ℓk−1,..., ℓk− 1} for which we have fS(n) > s n. Hence there is some constant B such that

|{n < ℓk+1: fS(n) > s n }| 6 Ck + B.

Let n₁ < n₂ < · · · be those natural numbers with the property that fS(n) > s n; that is, fS(n) > s n if and only if n = nifor some i. Then, given a natural number i, there is some k such that Ck + B < i 6 C(k + 1) + B. By the remarks above we have ni> ℓk+1. Thus

niℓk+1 > → ∞ i Ck + B + C

as k → ∞, since we have shown that ℓk> exp(k) for k sufficiently large. The result now follows from Lemma 11, taking g(n) = fS(n) and noting that g(n) does not satisfy a non-trivial linear recurrence by Theorem 4.

3. Higher-dimensional groups A compact connected abelian group X of dimension d > 1 has a Pontryagin dual group X̂ that is a subgroup of Q
d. For an automorphism θ : X → X, we use the following periodic point counting formula, taken from [11, Th. 1.1]. As before, Fθ(n) denotes the number of points fixed by the automorphism θ n, P (K) denotes the set of places ∏of the number field K, and for any set of places S in P (K), we write |x|S=v∈S|x|v.

Proposition 14. If θ : X → X is an ergodic automorphism of a finite di- mensional compact connected abelian group, then there exist algebraic number fields K₁,..., Kk, sets of finite places Tj⊂ P (Kj) and elements ξj∈ Kj, no one of which is a root of unity for j = 1,..., k, such that

∏ k Fθ(n) = |ξjn− 1| − T j 1

. (9)
j=1

The fields Kjand sets of places Tjappearing above depend only on X and θ, and are obtained by considering X̂ as a module over the Laurent polynomial ring Z[t ±1], where the module structure is given by identifying multiplication by t with the application of the dual map θ̂ (a standard procedure for the study of automorphisms of compact abelian groups, see Schmidt [21] for an overview). The precise method for obtaining the formula is constructive and is described in [11, Sec. 4]; it is useful to note from this that Kj= Q(ξj), j = 1,..., k. As in the one-dimensional case, applying the Artin product formula to (9) gives

∏ k Fθ(n) = |ξjn− 1|P j∞∪Sj, (10) j=1

where Pj∞denotes the set of infinite places of Kjand Sj= P (Kj)\Tj. It is also worth noting that [11, Rmk. 1] implies that |ξj|v= 1 for all v ∈ Tj, j = 1,..., k, as θ is an automorphism. The main result of this section is the following.

Theorem 15. Under the assumptions of Proposition 14, suppose that the prod- uct in (10) only involves finitely many places and that |ξj|v6= 1 for all v in Pj∞and j = 1,..., k. Then ζθis either rational or has a natural bound- ary at its circle of convergence, and the latter occurs if and only if |ξj|v= 1 for some v ∈ Sj, 1 6 j 6 k.

The condition that |ξj|v6= 1 for all v ∈ Pj∞, j = 1,..., k, is equivalent to the statement that none of the ξjhave algebraic conjugates on the unit circle. Hence, for example, the theorem applies if each ξjis a Pisot number. We remark that we do not believe the avoidance of conjugates on the unit circle is necessary for the dichotomy stated in the theorem, but it is essential in the proof we provide. Nonetheless, we obtain the following generalization of Corollary 10.

Corollary 16. If the dimension of X is at most 3 and the product in (10) comprises finitely many places, then ζθis rational or has a natural boundary at the circle of convergence.

Proof. If the dimension of X is at most 3 then each of the field extensions Kj|Q has degree at most 3. Therefore, if any algebraic conjugate of any ξjlies on the unit circle then ξjmust be a root of unity. However, this is precluded by the hypothesis of Proposition 14.

For the proof of Theorem 15 we use the following.

Lemma 17. Let S be a finite list of places of algebraic number fields and, for each v ∈ S, let ξvbe a non-unit root in the appropriate number field such that |ξv|v= 1. Then the function ∑ F (z) = f (n)z n, n>1 ∏ where f (n) = v∈S |ξvn−1|vfor n > 1, has the unit circle as a natural boundary.

Proof. We will use the notation of Lemma 2. First note that F has radius of convergence 1. For any function G that is analytic inside the unit circle and which can be analytically continued beyond it, both G ′ and z 7−→ zG ′

(z) can
also be analytically continued beyond it. Assume, for the purposes of a contradiction, ∑ that F has analytic continu- ation beyond the unit circle. Let ̺ =v∈S̺vbe the sum of all the residue degrees, and repeat the process of differentiating then multiplying by z pre- cisely∑̺ times, beginning with the function F and finally obtaining the func- tionn>1n ̺ f (n)z n, which by construction is analytic in a region strictly con- taining the open unit disc (by our initial observation). So too then is the func- tion G defined by ∑ G(z) = C n ̺ f (n)z n, n>1

∏ where C =v∈SCv−1, the constant Cvbeing given by Remark 3. Note that

lim sup(n ̺ f (n)) 1/n = 1, n→∞

so G also has radius of convergence 1. We claim that Cn ̺ f (n) is a positive integer for all n > 1. To see this, it is enough to notice that Cv−1n ̺ v |ξ n − 1|vis a positive integer for all n > 1, which is shown by Lemma 2. Since G has integer coefficients, radius of convergence 1 and analytic continuation beyond the unit circle, it is a rational funct ∑ ion by the P´olya–Carlson Theorem. Furthermore, H (z) = C n>1 n ̺ z n defines a rational function, and F is the Hadamard quotient of G by H. Since the sequence of coef- ficients f = (f (n)) is drawn from a finitely generated ring over Z, the Hadamard quotient theorem implies that F is also a rational function. Therefore, f is given by a linear recurrence sequence. Let pvdenote the characteristic of the residue field Kvand let q be a rational prime coprime to all pv ∏for each v ∈ S. Proceeding as in the proof of Theo- rem 4, define n(e) = q e v∈S mvp D v v, where Dvis given by Lemma 2 and e ∈ N. Then f (kn(e)) = f (n(e)) whenever k is coprime to n(e). Hence, the sequence f takes on infinitely many values infinitely often, which is not possible for a lin- ear recurrence sequence by the result of Myerson and van der Poorten [14]. This contradiction means that the assumption that F has analytic continuation beyond the unit circle is untenable.

Proof (of Theorem 15). Let Sj′= {v ∈ Sj: |ξj|v6= 1}, let

∏ k f (n) = |ξjn− 1|Sj\S j ′, j=1

and let ∏ k g(n) = |ξjn− 1|P j∞∪Sj ′. j=1

So, Fθ(n) = f (n)g(n) by (10). By the ultrametric property

∏ k g(n) = |ξj| n S j ′′ |ξjn− 1|P j∞, j=1

where Sj′′= {v ∈ Sj: |ξj|v> 1}. Extending the method of Smale [23] for toral automorphisms, we can expand the product over infinite places using an appropriate symmetric polynomial (see for example [10, Lem. 4.1]) to obtain an expression of the form ∑ g(n) = dIwIn, (11) I ∈I

where I is a finite indexing set, dI∈ {−1, 1} and wI∈ C.

Moreover, since |ξj|v6= 1 for all v ∈ Pj∞, j = 1,..., k, there is a dominant term wJin the expansion (11), for which

∏ k∏ ∏k∏ |wJ| = |ξj|S j ′′ max{|ξj|v, 1} = max{|ξj|v, 1}, j=1 v∈Pj∞j=1 v∈Pj∞∪P (Kj)

and |wJ| > |wI| for all I 6= J (note that log |wJ| is the topological entropy, as given by [8]). Furthermore, by (11),   ∑ ∑ f (n)(w I

z) n
ζ θ

(z) = exp  dI.
n I ∈I n>1

If Sj\ Sj′= ∅ for all j = 1,..., k, then f (n) ≡ 1, and it follows immediately that ζθis rational. Now suppose that Sj\ Sj′6= ∅ for some j. As noted in Lemma 1, we need only exhibit a natural boundary at the circle of convergence for ∑ ∑ dIf (n)(wIz) n

I ∈I n>1

to exibit one for ζθ(z). Moreover, lim supn→∞f (n) 1/n = 1, so for each I ∈ I, the series ∑ f (n)(wIz) n

n>1

has radius of convergence |wI| −1, and since |wJ| −1 < |wI| −1 for all I 6= J, this means that it suffices to show that the circle of convergence ∑ |z| = |wJ| −1

is a natural ∑ boundary forn>1f (n)(wIz) n. But this is the case precisely whenn>1f (n)z n has the unit circle as a natural boundary, and this has already been dealt with by Lemma 17.

### We conclude with the following example.

Example 18. Suppose X is a two dimensional solenoid, so X ֒ ̂ → Q². Consider an automorphism θ : X → X dual to multiplication by the matrix A = ( 2 1 1 1) on X̂. In the case X = T², θ is the well-known cat map which has dynamical zeta function (1 − z) 2 ζ θ

(z) =, (12) (1 − ξz)(1 − ηz)
√ −1 √ where ξ = (3 + 5)/2 and η = ξ = (3 − 5)/2. More generally, the method of [11, Sec. 4] shows that there are natural Z[ξ ±1]-module embed- dings Z[ξ ±1] ֒→ X̂ ֒→ Q(ξ), where X̂ is considered as a Z[ξ ±1]-module by identifying multiplication by A with multiplication by ξ. Dynamically, this means that the cat map on T² is always an algebraic factor of (X, θ). Further- more, the places appearing in (10) are a subset of P ∞ (Q(ξ)) ∪ P (Q(ξ)) and, by expanding the product over infinite places, this formula simplifies to

Fθ(n) = (ξ n + η n − 2)|ξ n − 1|S,

where S is the set of places v ∈ P (Q(ξ)) for which |·|vis unbounded on X̂ under the natural embedding X̂ ֒→ Q(ξ). In the case S = ∅, ζθis given by (12). In any other case when S is finite, ζθis shown to have a natural boundary on the circle |z| = η by Theorem 15.

References

[1] J. Buzzi, ‘Some remarks on random zeta functions’, Ergodic Theory Dynam. Systems 22 (2002), no. 4, 1031–1040.

[2] F. Carlson, ‘Uber ¨ ganzwertige Funktionen’, Math. Z. 11 (1921), no. 1-2, 1–23.

[3] V. Chothi, G. Everest, and T. Ward, ‘S-integer dynamical systems: peri- odic points’, J. Reine Angew. Math. 489 (1997), 99–132.

[4] G. Everest, R. Miles, S. Stevens, and T. Ward, ‘Dirichlet series for finite combinatorial rank dynamics’, Trans. Amer. Math. Soc. 362 (2010), no. 1, 199–227.

[5] G. Everest, V. Stangoe, and T. Ward, ‘Orbit counting with an isometric direction’, in Algebraic and topological dynamics, in Contemp. Math. 385, pp. 293–302 (Amer. Math. Soc., Providence, RI, 2005).

[6] G. Everest, A. van der Poorten, I. Shparlinski, and T. Ward, Recurrence sequences, in Mathematical Surveys and Monographs 104 (American Math- ematical Society, Providence, RI, 2003).

[7] F. Grunewald and D. Segal, ‘Decision problems concerning S-arithmetic groups’, J. Symbolic Logic 50 (1985), no. 3, 743–772.

[8] D. A. Lind and T. Ward, ‘Automorphisms of solenoids and p-adic entropy’, Ergodic Theory Dynam. Systems 8 (1988), no. 3, 411–419.

[9] A. Manning, ‘Axiom A diffeomorphisms have rational zeta functions’, Bull. London Math. Soc. 3 (1971), 215–220.

[10] R. Miles, ‘Zeta functions for elements of entropy rank-one actions’, Ergodic Theory Dynam. Systems 27 (2007), no. 2, 567–582.

[11] R. Miles, ‘Periodic points of endomorphisms on solenoids and related groups’, Bull. Lond. Math. Soc. 40 (2008), no. 4, 696–704.

[12] R. Miles, M. Staines, and T. Ward, Dynamical invariants for group auto- morphisms. [http://arxiv.org/abs/1306.6030](http://arxiv.org/abs/1306.6030).

[13] P. Moss, The arithmetic of realizable sequences (Ph.D. thesis, Univ. of East Anglia, 2003).

[14] G. Myerson and A. J. van der Poorten, ‘Some problems concerning recur- rence sequences’, Amer. Math. Monthly 102 (1995), no. 8, 698–705.

[15] A. Pakapongpun and T. Ward, ‘Orbits for products of maps’, Thai J. Math. (2013). To appear.

[16] G. P´olya, ‘Uber ¨ gewisse notwendige Determinantenkriterien f¨ur die Fort- setzbarkeit einer Potenzreihe’, Math. Ann. 99 (1928), no. 1, 687–706.

[17] A. J. v. d. Poorten, ‘Solution de la conjecture de Pisot sur le quotient de Hadamard de deux fractions rationnelles’, C. R. Acad. Sci. Paris S´er. I Math. 306 (1988), no. 3, 97–102.

[18] Y. Puri and T. Ward, ‘Arithmetic and growth of periodic orbits’, J. Integer Seq. 4 (2001), no. 2, Article 01.2.1, 18 pp.

[19] D. Ramakrishnan and R. J. Valenza, Fourier analysis on number fields, in Graduate Texts in Mathematics 186 (Springer-Verlag, New York, 1999).

[20] R. Rumely, ‘Notes on van der Poorten’s proof of the Hadamard quotient theorem. I, II’, in S´eminaire de Th´eorie des Nombres, Paris 1986–87, in Progr. Math. 75, pp. 349–382, 383–409 (Birkh¨auser Boston, Boston, MA,

1988).
[21] K. Schmidt, Dynamical systems of algebraic origin, in Progress in Mathe- matics 128 (Birkh¨auser Verlag, Basel, 1995).

[22] S. L. Segal, Nine introductions in complex analysis, in North-Holland Math- ematics Studies 208 (Elsevier Science B.V., Amsterdam, revised ed., 2008).

[23] S. Smale, ‘Differentiable dynamical systems’, Bull. Amer. Math. Soc. 73 (1967), 747–817.

[24] T. Ward, ‘Dynamical zeta functions for typical extensions of full shifts’, Finite Fields Appl. 5 (1999), no. 3, 232–239.

[25] A. Weil, Basic number theory, in Die Grundlehren der mathematischen Wissenschaften, Band 144 (Springer-Verlag New York, Inc., New York,

1967).
