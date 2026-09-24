3x + 1 **INVERSE ORBIT GENERATING FUNCTIONS ALMOST ALWAYS HAVE** **NATURAL BOUNDARIES**

JASON P. BELL AND JEFFREY C. LAGARIAS

|ABSTRACT.|The 3x + k function T|k(n) sends n to (3n + k)/2 resp. n/2, according as n is odd,||
|---|---|---|---|
|resp. even, where k ≡ ±1 (mod 6). The map T|||k(·) sends integers to integers, and for m ≥ 1 let|
|n → m mean that m is in the forward orbit of|||n under iteration of T|
|functions f|k,m(z) =|zn, which are holomorphic in the unit disk.||
|conditions on (k, m) for the functions f to analytic continuation. For the 3x + 1 function these conditions hold for all m ≥ 1 to show that f1,m(z) has the unit circle as a natural boundary except possibly for m = 1, 2, 4 and 8. The 3x + 1 Conjecture is equivalent to the assertion that f values m = 1, 2, 4, 8.||k,m|(z) have the unit circle {|z| = 1} as a natural boundary 1,m(z) is a rational function of z for the remaining|

∑ k

(·). We consider the generating
n>0,n→m We give sufficient

1. INTRODUCTION
The 3x + 1 function is given by { 3n+1 if n is odd, T (n) = T₁(n) := n 2 (1.1) 2 if n is even.

The 3x + 1 *problem* (or *Collatz problem*) concerns the behavior of this map under iteration, re- stricted to the domain of positive integers N +. This domain is invariant under iteration, and it contains the periodic orbit {1, 2} of T, which is the only periodic orbit known on N + at present. The 3x +1 *Conjecture* (or *Collatz Conjecture*) asserts that every positive integer under iteration en- ters this periodic orbit. The 3x + 1 conjecture appears to be intractable at present, see for example [13, 19] and for recent viewpoints [15] and [8]. The 3x − 1 function is given by { 3n−1 if n is odd; T (n) := 2 (1.2)

# arXiv:1408.6884v1 [math.CV] 28 Aug 2014−1 n

2 if n is even.

It satisfies T−1(n) = −T₁(−n). There is an analogous 3x − 1 problem concerning its behavior under iteration on the positive integers N +, which has recently been studied by Berg and Opfer [5]. This function has three known periodic orbits on N +, which are

{1}, {5, 7, 10} and {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34}.

The 3x − 1 *Conjecture* asserts that every integer m ≥ 1 under iteration by T−1eventually enters one of these three periodic orbits. This conjecture also appears intractable at present.

*Date*: August 22, 2014, v4.3. 2010 *Mathematics Subject Classification.* Primary 30B40; Secondary 11B83, 11K31, 26A18, 30B10, 37A45. The research of the second author was partially supported by NSF Grants DMS-1101373 and DMS-1401224.

More generally one may consider iteration of the 3x + k *function*, where k ≡ ±1 (mod 6), given by { 3n+k if n is odd; Tk(n) := n 2 (1.3) 2 if n is even.

The 3x + k functions were studied in [14], in connection with rational cycles for the 3x + 1 function. Those periodic orbits of the 3x ± k function restricted to the domain of all integers n having (n, k) = 1 are known to correspond to those rational cycles for the 3x + 1 problem whose members each have denominator k, when written in lowest terms. We let T ◦j

(m) denote the j-th iterate of a map T : Z → Z, and denote the *forward orbit* of m
by + ◦j O k

(m) := {n : n = T
k

(m) for some j ≥ 0}.
In terms of forward orbits the 3x + 1 Conjecture asserts that 1 ∈ O +

(m) for each integer m ≥ 1.
Additionally we define the *backward orbit* (or *inverse orbit*) of m by − ◦j O k

(m) := {n : T
k

(n) := m, for some j ≥ 0}.
The set OK −

(m) comprises the forward orbit of m under the (multivalued) inverse map
{ ◦−1 {2n} if n ≡ 0, 1 (mod 3); T (n) = T 1◦−1

(n) :=
2n−1 (1.4) {2n, 3 } if n ≡ 2 (mod 3).

The 3x + 1 Conjecture formulated in terms of backwards orbits asserts that O 1−

(1) = N +, where
N + denotes the set of positive integers. The main objects of study of this paper are the *backward orbit generating functions* ∑ fk,m(z) := z n, (1.5) n∈Ok −

(m)∩N+
with k ≡ ± 1 (mod 6) and m ∈ Z. The functions fk,m(z) are analytic functions of z in the open unit disk {z ∈ C : |z| < 1}, and we consider the problem of when these generating functions are analytically continuable to larger domains in the complex plane. Our main result, Theorem 1.1 below, formulates conditions characterizing for the 3x+k problem when the generating function of a finite union of backwards orbits is a rational function of z. There is a known dichotomy for analytic continuation of a class of functions including the type above: they either have the unit circle as a natural boundary to analytic continuation or else are rational functions (the P´olya-Carlson theorem). Using this dichotomy we deduce that for each k ∈ Z with (k, 6) = 1 and for almost all m ≥ 1 the functions fk,m(z) have the unit circle {|z| = 1} as a natural boundary to analytic continuation. The functions fk,m(z) encode data on the orbit intersected with the positive integers. However with the proper choice two such functions one can cover the orbit on the negative integers as well. To see this, we first note that the 3x + k function and the 3x − k function are conjugate under the involution J : Z → Z with J (x) = −x, i.e.

Tk◦J=J◦T−k,

an operation which exchanges positive and negative integers. Consequently the behavior of the function Tkrestricted to the negative integers exactly matches that of T−krestricted to the positive

integers, with the latter encoded by the generating function above. Thus the two generating func- tions fk,m(z) and f−k,−m(z) between them give full information¹ for the inverse orbit O k −1

(m) on
Z. For the special case k = ±1 corresponding to the 3x + 1 function and the 3x − 1 function respectively, the positive integers N
+ and negative integers N − = −N + are each bi-invariant sets for Tk; i.e., they are closed under forward and backward iteration. The conjugacy function J above shows that the 3x − 1 function on N + has iterates matching those of the 3x + 1 function on the negative integers. In this special case we need only consider m ≥ 1, using f1,m(z) and f−1,m(z). The generating functions f1,m(z) = f−1,m(z) ≡ 0 for all m ≤ −1.

1.1. **Main results.** The results of this paper concern properties of generating functions for the set union of a finite number of backward orbits of the 3x + k map. We first observe that the backward orbits of a general function T : X → X have a trichotomy of possible behaviors: Two distinct such orbits OT
− (m₁) and OT − (m₂) either are disjoint or have one of them properly contained in the other. These three outcomes correspond to one of:

(i) m₁ ∈ OT
− (m₂); − (ii) m₂ ∈ OT (m₁); (iii) neither (i) nor (ii) holds. It follows from this trichotomy that for any map T on a countable set X, the set union S of any finite collection of backward orbits can always be partitioned into a set of *disjoint* backward orbits of single elements, whose set union equals that of the whole collection. Our main result characterizes when a finite union of backwards orbits has generating function that is a rational function.

**Theorem 1.1.** *Consider the* 3x + k *map* Tk*for an integer* k ≡ ±1 (mod 6)*. The following two* ⋃ ℓ − − *conditions on a set union* S = i=1 O k (mi) *of a finite set of backward orbits* {O k (mi); 1 ≤ i ≤ ℓ} *of* Tk*are equivalent.*

(1) *The generating function of* S *restricted to* N
+ *, which is* ∑ g(z) := z n, n∈S∩N+

*is a rational function of* z*.*

(2) *There is a set* X *of residue classes* (mod |k|) *and a positive integer* k₀ *such that the ratio-* *nal function*
∑ ∑ z a h(z) = z n = |k|, n>0 a∈X 1 − z n( mod |k|) ∈X 1≤a≤|k| *has power series coefficients agreeing with* g(z) *for all* n ≥ k₀*, so that* g(z) − h(z) *is a* *polynomial of degree at most* k₀ − 1*. That is, the set of all* n ≥ k₀ *belonging to* S *contains* *exactly those* n ≥ k₀ *that belong to the union of the arithmetic progressions* (mod |k|) *in* X*.* *If the equivalent conditions (1), (2) hold, then the set* X *of residue classes in (2) is closed under* *the action of the maps* r 7→ 2r *and* r 7→ 3r *acting on residue classes* (mod |k|)*.*

For functions Tkthat we consider no orbit contains m = 0 except for the single point orbit {0}.

We prove Theorem 1.1 in Section 3. The proof uses the Skolem-Mahler-Lech Theorem, whose statement we recall in Section 2, together with the trichotomy above. The logical status of this result is interesting: At present we do not know of a single case of a value k and a set union S where either of conditions (1) or (2) hold unconditionally. However if the 3x + 1 conjecture is true then for k = 1 there exist infinitely many examples of finite unions of backward orbits S where conditions (1)–(2) hold. See Section 6 for discussion of the case of general k ≡ ±1 (mod 6). We deduce from Theorem 1.1 several consequences about backward orbit generating functions having natural boundaries, given in Theorems 1.2 - 1.4 below. First we consider natural boundaries for the 3x + 1 function.

**Theorem 1.2.** *Consider the* 3x + 1 *map* T₁ *on the positive integers* N + *. For the inverse orbit* ∑ n *generating functions* f1,m(z) = n∈O −

(m) z *with starting value* m ≥ 1 *the following hold.*
1

*(1) For each* m ≥ 1 *except possibly* m = 1, 2, 4 *and* 8 *the generating function* f1,m(z) *has the*
*unit circle* {|z| = 1} *as a natural boundary to analytic continuation.*

*(2) If the* 3x + 1 *Conjecture is true, then for* m = 1, 2, 4 *and* 8 *the generating function* f1,m(z)
*analytically continues to a rational function of* z*. If the* 3x + 1 *Conjecture is false, then each of* *these four functions has the unit circle* {|z| = 1} *as a natural boundary to analytic continuation.*

Secondly we consider natural boundaries for the 3x − 1 function.

**Theorem 1.3.** *Consider the* 3x − 1 *map* T−1*on the positive integers* N + *. For every starting value* m ≥ 1 *the backward orbit generating function* ∑ f−1,m(z) = z n

n∈O− −1

(m)
*has the unit circle* {|z| = 1} *as a natural boundary to analytic continuation.*

This result proves a conjecture of Berg and Opfer [5, Conjecture 2.4], which concerns analytic continuability of the three functions η₁(z) = f−1,1(z), η₂(z) = f−1,5(z) and η₃(z) = f−1,17(z). Theorems 1.2 and 1.3 are proved in Section 4 and make use of the P´olya-Carlson theorem given in Section 2. Finally, in Section 5 we establish an analogous result for the general case k ≡ ±1 (mod 6), which is less specific about exceptional cases.

**Theorem 1.4.** *Consider the* 3x + k *map* Tk*with* k ≡ ±1 (mod 6) *on the positive integers* N + *.* *Then for all but finitely many starting values* m ≥ 1 *the backward orbit generating function*fk,m(z) *has the unit circle* {|z| = 1} *as a natural boundary to analytic continuation.*

Establishing Theorem 1.4 involves two additional difficulties. First, the orbits of Tkfor general k are more complicated than those for k = ±1; they can have several collections of residue classes ( mod |k|) that are forward-and-backward invariant sets for the general 3x + k-function as given in Lemma 5.1. (There is only one such class for k = ±1.) Second, some orbits may simultaneously contain infinitely many positive integers and infinitely negative integers. This latter fact necessi- tated our definition of orbit generating functions in (1.5) to require intersecting the orbit with the set of positive integers.

1.2. **Complexity of backwards orbits in the** 3x + 1 **problem.** The 3x + 1 Conjecture asserts that the backward orbit O
1−

(1) has a simple form. However the simplicity of form of this statement
seems to be an illusion that hides the difficulty of the problem. The results above show that most

backward orbits O1−(m) for variable m have considerable complexity; that is, they cannot have the regular structure required for the backward orbit generating function to be a rational function. Indeed, the backward orbits of the 3x + k maps for different k appear to have an extremely complicated structure. The complexity of backward orbits was noted already for the 3x−1 problem by Berg and Opfer [5, Figure 1]. They presented numerical data of membership in the three disjoint backward orbits O − −1

(1), O − −1
(5), O − −1 (17) in blocks of consecutive integers. Each of these three
orbits appears experimentally to contain a positive density of integers, and the members of the different backward orbits appear to interlace in a complicated way on these blocks of integers. It would be interesting to formulate and study statistics which measure the amount of intertwining complexity between two disjoint backward orbits of a fixed function Tk.

1.3. **Effective Computability Issues.** The computational problem of deciding whether, given in- put data (k, m), the function fk,m(z) has {|z| = 1} as a natural boundary is not known to be effectively computable. There does exist a computational algorithm² which, given k as input, *if it* *halts,* will list a finite exceptional set Ek⊂ Z and a proof that for all integers m not in Ek, the generating function fk,m(z) has the unit circle as a natural boundary to analytic continuation. This algorithm is described at the end of Section 5. Standard conjectures analogous to the 3x + 1 Con- jecture would imply that this algorithm will always halt. At present it remains an open problem to prove (or disprove) that this algorithm always halts. There are two obstacles to proving effective computability for individual inputs (k, m).
(1) There is no effective algorithm known which when given m₁, m₂ will determine whether the backward orbits of m₁ and m₂ under Tkare disjoint.
(2) It is not known whether each bi-invariant component of the 3x + k map contains a finite cycle, although conjecturally this is always the case ([14, Sect. 3.1]).
Each of these obstacles appears to be an intractable problem at present.

1.4. **Contents of paper.** In Section 2 we recall several well known results on the structure of power series with integer coefficients being rational functions or having a natural boundary to analytic continuation. In Section 3 we prove Theorem 1.1; in Section 4 we prove Theorems 1.2 and 1.3, and in Section 5 we prove Theorem 1.4. In Section 6 we complement Theorem 1.2 by showing that standard conjectures on the iteration of the 3x+k maps imply that there will exist infinitely many cases where a a finite sum of backward orbit generating functions is a rational function. In the concluding section we describe other known results for different analytic generating func- tions associated to 3x + k mappings which are (or may sometimes be) rational functions.
2. PRELIMINARY FACTS
The proofs of the paper use several well-known results in analytic function theory.

2.1. **Fabry Gap Theorem.** The following basic result on natural boundaries of analytic functions given by lacunary expansion can be applied to very special cases of backwards orbits above. By an algorithm we mean a procedure which can be programmed on a Turing machine. Such a procedure, however, is not certified to halt on all inputs.

∑ ∞ n **Theorem 2.1.** *(*Fabry Gap Theorem) *Let* f (z) = j=0 ajz j *be a power series a positive finite* *radius of convergence* R*, and have gaps between its exponents* nj*in the sense that* nj lim = +∞. j→∞ j

*Then the disk* BR(0) = {|z| < R} *is a maximal domain of holomorphy for* f (z)*, i.e. the circle* |z| = R *is a natural boundary to analytic continuation.*

The original result of Fabry [12] in 1896 proved this theorem under the weaker assumption that the exponents are lacunary in the sense that there is a constant C > 1 such that nk+1/nk> C for all sufficiently large k. The stronger result stated above is due to Faber [11] in 1906, see Remmert [18, p. 256]. There are now much stronger gap theorem results known, showing that if the average gap size tends to infinity then there is a natural boundary, see [18, p. 256]. Theorem 2.1 has an immediate application to the 3x+k problem based on the observation that for any k ≡ ±1 (mod 6). the backwards orbit of any m ≡ 0 (mod 3) is O k −1

(m) = {2 k
m : k ≥ 0}. It follows that for any positive m ≡ 0 (mod 3) the generating function of its inverse orbit ∑ ∑ ∞ n fk,m(z) = z n = z m2

n∈Ok −

(m) n=0
satisfies the hypotheses of the Fabry gap theorem, so has {|z| = 1} as a natural boundary. For the 3x + 1 function T₁ it has been conjectured that for m 6≡ 0 ( mod 3) the expected number of inverse iterates below x is asymptotically bounded below by c(m)x for a positive constant, see [**?**, Conjecture A]. If such a conjecture were true, then the existing gap-type theorems do not apply to infer the existence of a natural boundary to analytic continuation. The main results of this paper are proved without appeal to the Fabry Gap Theorem.

2.2. **Polya-Carlson Theorem. ´** The following dichotomy theorem was conjectured by P´olya [16] in 1915, and proved by Carlson [6] in 1921.
∑ ∞ n **Theorem 2.2.** *(*P´olya-Carlson Theorem) *Let* f (z) = n=0 anz *have integer coefficients and have* *radius of convergence* R = 1*. Then exactly one of the following holds.*

(i) *The power series* f (z) *has the circle* {|z| = 1} *as a natural boundary to analytic continu-* *ation;* (ii) *The power series* f (z) *can be analytically continued to a rational function of the form* p(z) (1−zm)n
*for a polynomial* p(z) ∈ Z[z] *with* m, n *positive integers.*

This results has since been strengthened and extended in various ways, see Remmert [18, p. 265] and Bell, Coons and Rowland [1].

2.3. **Skolem-Mahler-Lech theorem.** The Skolem-Mahler-Lech theorem has many different in- carnations, for which see van der Poorten [17] and Everest et al [9, Chap. 2]. It can be formulated in terms of zeros of recurrence sequences or zeros of Taylor series coefficients of rational functions; for more recent algebraic geometric versions, see [2]. We will use the following version. **Theorem 2.3.** (Skolem-Mahler-Lech theorem) *Let* R(z) ∈ C(z) *be a rational function. Suppose* *that* R(z) *is holomorphic at* z = 0 *and let its Taylor series expansion around* z = 0 *be*
∑ ∞ R(z) = cnz n. n=0

*Then the set of indices of vanishing Taylor coefficients* Z(R; z = 0) := {n : cn= 0} *can* *be partitioned into a finite (possibly empty) set of complete half-infinite arithmetic progressions* P (a; d) + := {n : n ≡ a (mod d) *with* n > 0}*, for some modulus* d*, up to the inclusion or exclu-* *sion of a finite set.*

*Proof.* This result is a consequence of two results given in [9]. The first is a result showing that the Taylor coefficients of a rational function R(z) satisfy a linear recurrence with constant coefficients, with a converse stating that any Taylor expansion having this property is the Taylor expansion of a rational function ([9, Theorem 1.5]). The second result is the recurrence sequence form of the Skolem-Mahler-Lech theorem ([9, Theorem 2.1]). For a detailed proof of the latter result, see [17].

Rather remarkably, the known proofs of the Skolem-Mahler-Lech theorem use p-adic methods for some suitably chosen prime p, despite this theorem statement being an assertion over the com- plex numbers. At present there is no general algorithm known to effectively determine the set of zero coeffi- cients of a rational function. There does exist an effectively computable algorithm to determine a set of arithmetic progressions satisfying the conclusion of the theorem, and in particular, there is an effectively computable algorithm to determine whether the exceptional set Z(R; z = 0) is finite or infinite. Evertse, Shlickewei and Schmidt [10] establish an effective upper bound on the number of exceptional zeros in the case where Z(R; z = 0) is finite; they do not, however, obtain a bound on the size of such zeros.

3. BACKWARD ORBITS OF 3x + k MAPS AND THE SML PROPERTY
It is convenient to restate the conclusion of the Skolem-Mahler-Lech theorem as asserting a general property of sequences.

*Definition* 3.1*.* We say that a sequence {cn: n ≥ 0} of complex numbers has the *SML property* if the set {n ≥ 0 : cn= 0} can be partitioned into a finite set of half-infinite arithmetic progressions

P + (a; d) := {n : n ≡ a (mod d) with n > 0} (3.1)

## plus a finite set (possibly empty).

We now prove Theorem 1.1. ( ⋃) ℓ − + *Proof of Theorem 1.1.* We set O := i=1 O k (mi) ∩ N. By the remark just before Theorem −

1.1, we may assume without loss of generality that the O
k are pairwise disjoint sets. Suppose first that property (2) holds. Then letting the members of X be the least nonnegative residues in the congruence classes (mod |k|) we may write

∑ k ∑ 0 −1 ∑ z k 0 +j g(z) := z n = aiz i + |k|, 1 − z n∈O j=0 j∈X

which certifies that g(z) is a rational function, so property (1) holds. Now suppose property (1) holds. Then by hypothesis

∑ ℓ ∑ ∞ g(z) = fk,m j

(z) = cnz
n

j=1 j=1

is a rational function, so the Skolem-Mahler-Lech theorem applies to show that

S := {m : cm= 0} := N + r O

has the SML property, i.e. its members are eventually periodic modulo some finite modulus d ≥ 1,

i.e
n ∈ S ⇒ n + d ∈ S for all n ≥ n₀(d). (3.2)

That is, S coincides with the set union of a finite set of complete arithmetic progressions

P (ai; d) := {n ≥ 1 : n ≡ a(mod d)},

up to the inclusion or exclusion of a finite set of exceptional values. We call a modulus d *admissible* if it has the eventual periodicity property (3.2). Here S is admissible if and only if its complement S c := N + r S = O is admissible. We first consider the minimal admissible d for which such a property holds. Now we have a partition of all residue classes (mod d) given by X ∪ Y with

X := {i (mod d) : P (i; d) ∩ S c is finite} Y := {i (mod d) : P (i; d) ∩ S is finite}.

In particular, if a coset j (modd) contains infinitely many elements of O then this coset must belong to X.

**Claim 1.** *The minimal admissible modulus* d *is odd.*

*Proof.* Suppose to the contrary that d = 2d ′ were even. By minimality there must exist a residue class i (mod d) such that i (mod d) ∈ X while i + d ′ (mod d) in Y. We assert that the residue class 2i (mod d) ∈ X. Pick a modulus mjsuch that there are infin- itely many inverse iterates of m in the class i (mod d). Now for n ∈ X with n ∈ O k − (mi) then − 2n ∈ O k (mi). This gives infinitely many elements of X in the residue class 2i (mod d), whence this entire residue class is in X. We conclude that all sufficiently large members of P (2i; d) belong to X. However Tk(2i + dn) = Tk(2(i + d ′

n)) = i + d
′ n,

hence half of the elements P (2i; d), those with n odd, arise as preimages under Tkof the residue class P (i+d ′; d). Since all sufficiently large elements of X are the preimage under Tkof some other element of X, we conclude that infinitely many elements of X fall into the class i + d ′ (mod d), whence this class also belongs to X. But this contradicts the hypothesis that this class belonged to Y, and Claim 1 follows.

**Claim 2.** *The minimal admissible modulus* d *is not divisible by* 3*.*

*Proof.* Suppose to the contrary that d = 3d ′ were divisible by 3. Then there must exist a residue class i (mod d) ∈ X, with at least one of i + d ′ (mod d) and i + 2d ′ (mod d) in Y. By Claim 1 d is odd, so by replacing i by i + d if necessary we may assume that i is odd. The residue class i (mod d) contains all sufficiently large elements of form n = i + 2dn ′ in X, and since these are odd numbers, with at most ℓ exceptions

3i + k ′ Tk(n) = + 3dn ∈ X.

This exhibits infinitely many numbers 3i2+k (mod d) in X, so it follows that 3i2+k (mod d) belongs to X. However one has

′ ′ 3i + k ′ Tk(i + 2d + 2dn) = + d(3n + 1) ⊂ P ((3i + k)/2; d) 2 and also ′ ′ 3i + k ′ Tk(i + d + (d + 2dn)) = + d(3n + 1) ⊂ P ((3i + k)/2; d). 2 Thus each residue class i + d ′ (mod d) and i + 2d ′ (mod d) contains infinitely many elements of X, so both these residue classes must belong to X. This contradicts the fact that one of these classes is in Y and Claim 2 follows.

**Claim 3.** *The modulus* d = |k| *is an admissible modulus.*

*Proof.* Since we now know the minimum admissible modulus d has (d, 6) = 1, by splitting into smaller residue classes as necessary we may obtain an admissible modulus d ′ such that |k| divides d ′, and (d ′, 6) = 1. We now redefine d ≥ 1 to be the minimal admissible modulus having the property that |k| divides d. The claim asserts that d = |k|. Since (d, 6) = 1, both 2 and 3 are invertible (mod d). By applying forward iteration, since − − n ∈ O k (mj) implies Tk(n) ∈ O k (mj) with at most one exception, and since each residue class ( mod d) contains infinitely many even integers and infinitely many odd integers, we conclude that

i i (mod d) ∈ X ⇒ (mod d) ∈ X. 2 Since each congruence class (mod d) contains infinitely many odd numbers, we also have

3i + k i (mod d) ∈ X ⇒ (mod d) ∈ X. 2 By applying a single step of backward iteration of Tk, and observing each residue class (mod d) has infinitely many integers in each residue class (mod 6) we obtain

i (mod d) ∈ X ⇒ 2i (mod d) ∈ X.

2i − k i (mod d) ∈ X ⇒ (mod d) ∈ X. 3 These results show that the set of residue classes (mod d) in X is closed under the action of the transfomations S₁(r) = 2r and S₂(r) = 3r2+k as well as under their inverses (S₁) −1

(r) = 2 r and
(S₂) −1

(r) = 2r3−k
. Now set S₃(r) := S₁ ◦ S₂(r) = 3r + k, with inverse map (S₃) −1

(r) = r− 3 k
. One calculates the commutator map

S₁S₃(S₁) −1 (S₃) −1

(r) = r + k.
and −1 −1 S₃S₁(S₃) (S₁) (r) = r − k,

We deduce that for all sufficiently large members of X,

n ∈ X ⇒ n + |k| ∈ X.

This fact shows that we may choose the modulus d = |k|, proving Claim 3.

Claim 3 now establishes that the set of residue classes in both X ( mod |k|) is invariant under the action of the maps x 7→ 2x and x 7→ 3x + k ≡ 3x (mod |k|). It follows that the complementary set Y of residues is also invariant under these maps, which are invertible since (k, 6) = 1. This shows that property (2) holds, and also gives the extra invariance condition on the residue classes on X.

4. NATURAL BOUNDARIES FOR BACKWARD ORBITS OF 3x ± 1 FUNCTIONS
We use Theorem 1.1 to show the existence of natural boundaries for the generating functions of most backward orbits for the 3x ± 1 functions, as stated in Theorems 1.2 and 1.3.

*Proof of Theorem 1.2.* (1) By the P´olya-Carlson Theorem, for O−(m) the associated generating function f1,m(z) will have {|z| = 1} as a natural boundary if and only if f1,m(z) is not a rational function. By Theorem 1.1, the orbit generating function f1,m(z) will be a rational function if and only if the backward orbit O 1−

(m) is eventually periodic modulo 1, i.e. it contains all sufficiently
large integers n. To show a given backward orbit O 1−

(m) for m ≥ 1 has generating function
f1,m(z) that is not a rational function, it suffices to show there is another backward orbit O₁(m ′ ) disjoint from it for some m ′ ≥ 1. If the 3x + 1 Conjecture is false, then there exists a backward orbit O 1− (m ′ ) of positive integers disjoint from O 1−

(1), and these orbits are infinite. It follows that f1,m(z) is not a rational function
of z for all m ≥ 1, since the backward orbit O −1

(m) must be disjoint from at least one of the orbits
O1−(1) or O −

(m).
If the 3x + 1 Conjecture is true, then for m = 1, 2, 4, 8 we have

∑ ∞ z f1,m(z) = ( z n ) − pm(z) = − pm(z), 1 − z n=1

in which pm(z) = 0, z, z + z², z + z² + z⁴, and all these f1,m(z) are rational functions. All other m ∈ N − then belong to one of m ∈ O1−(5) or m ∈ O1−(16). These two backward orbits are infinite and are disjoint, which certifies that the elements O 1−

(m) for such m are eventually
periodic modulo 1, whence the contrapositive of Theorem 1.1 implies f1,m(z) is not a rational function.

*Proof of Theorem 1.3.* For the 3x − 1 function, it is known that O − −1

(1), O − −1
(5) and O − −1
(17) are infinite disjoint sets. It follows that for any m ≥ 1 the elements in the backward orbit O − −1

(m)
cannot be eventually periodic modulo 1. The contrapositive of Theorem 1.1 for k = −1 implies that f−1,m(z) is not a rational function. By the P´olya-Carlson theorem it then must have the unit circle {|z| = 1} as a natural boundary to analytic continuation.

5. NATURAL BOUNDARIES FOR BACKWARD ORBITS OF 3x + k FUNCTIONS
We first discuss complications in the iteration of general 3x + k maps compared with the 3x ± 1 maps, and then prove Theorem 1.4. The behavior of general 3x+k maps under iteration exhibit three features not occurring for 3x±1 maps. The first of these additional features is that the domain Z splits into various bi-invariant sets for Tk, as follows.

**Lemma 5.1.** *For* k ≡ ±1 (mod 6)*, partition the congruence classes* (mod |k|) *into bi-invariant* *sets under the action of the group generated by multiplication by* 2 *and* 3 *on* (Z/kZ) ∗ *. Then for* 1 ≤ a ≤ |k| *each of the sets* ⋃ Xa,k:= P (2 i 3 j a; |k|) i,j≥1 *is forward invariant and backward invariant under* Tk*.*

*Proof.* Using (|k|, 6) = 1 the two transformations acting on the finite group Z/kZ given by S₁(r) = 2r and S₂(r) = 3r2+k are invertible and so form a group. The proof of Claim 3 of Theorem 1.2 shows that this group is generated by S₁(r) and S₃(r) = 3r. The projections on Z/kZ of the sets Xa,kare minimal sets closed under the action of these generators. The forward and backward invariance of these sets immediately follows from this fact.

The second additional feature of general 3x + k maps is that for positive divisors d of k, each of the sets ⋃ Sd,k:= P (a; |k|) a:(a,|k|)=d is bi-invariant set for Tk, and is a disjoint unions of classes Xa,k. Furthermore the map Mdof multiplication by d has () MdS1,k/d= Sd,k.

It defines a conjugacy map between Tk/dand Tkrestricted to these invariant sets, i.e.

Mk/dTk/d(n) = TkMk/d(n) for all n ∈ S1,k/d.

This conjugacy also applies at the level of the smaller bi-invariant sets Xa,k, for if (a, k) = d then () MdXa/d,k/d= Xa,k,

The third additional feature is that 3x + k maps may contain backward orbits that have infi- nite intersection with both N + and with the negative integers N −. As an example of a backward orbit unbounded for positive and negative integers, take any k > 0 with k ≡ 5 (mod 6) and the backward orbit O k −

(1). We have
2− 3 k ∈ O k −

(1), hence ⋃
{(2 − k)2 j, 2 j : j ≥ 1} {2 j : j ≥ 1} ⊂ O k −

(1).
There are only finitely many such exceptional orbits, and each of them contains an odd integer in the “critical interval” [−k, −1].

*Proof of Theorem 1.4.* We treat separately the action of Tkon each bi-invariant subset Xa,kof Z given by Lemma 5.1. There are finitely many such subsets, so it suffices to prove for each Xa,kthat for all but finitely many m ∈ Xa,kwith m ≥ 1 the generating function fk,m(z) has {|z| = 1} as a natural boundary. By the P´olya-Carlson theorem this is equivalent to the assertion that fk,m(z) is a rational function for only finitely many m ∈ Xa,kwith m ≥ 1. (Here the condition m ≥ 1 must be imposed in the hypothesis of Theorem 1.4 because there always exist infinitely many negative − − m with O k

(m) ⊂ N whence fk,m(z) = 0 is a rational function.)
Now suppose that m ∈ Xa,k∩N + is such that fk,m(z) is a rational function. Then by criterion (2) of Theorem 1.2, the backward orbit O k −

(m) (which is infinite) must contain all sufficiently large
positive integers in Xa,k. However a backward orbit O k −

(m) cannot have this property whenever
there exists another m ′ ∈ Xa,k∩ N + such that O k − (m ′ ) is disjoint from O k −

(m). Since all backward

() + − orbits on positive integers are infinite, the finitely many elements Xa,k∩ N r O k

(m) must by
trichotomy have backward orbits intersecting O k −

(m), and therefore containing it. By replacing
m with such an element, we may enlarge the backward orbit, and thus in a finite number of steps arrive at a single positive element m ′ whose backward orbit Ok−(m) contains all of Xa,k∩ N +. We now study this backward orbit; note that it may contain some negative integers. There are two cases to consider.

**Case 1.** *The backward orbit* O − (m ′ ) *is a tree.*

This tree must necessarily branch at a lowest point where both subtrees at the branch contain infinitely many positive integers, otherwise its density on the positive integers in Xa,kwould be zero, contradicting that it covers all positive integers in Xa,k. That is, there can be at most a finite number of branchings where only one of the two branch subtrees contain positive integers. Go to the lowest such branching where both subtrees have positive integers, hence infinitely many such integers. Let m₁, m₂ be the lowest nodes in these two subtrees. Now O k − (m₁) and O k − (m₂) cover all but finitely many elements of Xa,k∩ N + and each certifies that all nodes in the other have backward orbit generating functions having {|z| = 1} as a natural boundary.

**Case 2.** *The backward orbit* O − (m ′ ) *contains a periodic orbit.*

In this case m ′ itself must be in the periodic orbit, and O − (m ′ ) consists of this periodic orbit plus a finite number of trees that enter it under forward iteration. Let m₁,..., mkdenote the lowest node in each such tree that does not belong to the periodic orbit. If there are more than two such trees containing a positive element, then together they certify that all positive elements m ′′ in all these trees have generating functions fk,m′′ (z) having {|z| = 1} as a natural boundary. In this case only the elements of the periodic orbit itself have fk,m′′ (z) being a rational function. If, however, there is exactly one tree entering the periodic orbit, then we must go backward to the first branching node in this tree such that both subtrees contain positive elements, and repeat the argument in Case

1. This latter case will occur for the 3x + 1 function if the 3x + 1 Conjecture is true, taking m
′ = 1 in that case.

6. EXISTENCE OF FINITE BACKWARD ORBITS COVERING ALMOST ALL POSITIVE INTEGERS Standard conjectures for the 3x + k problem on the integers when (k, 6) = 1 (see [14]) assert that the following hold.
(i) (*Finite Cycles Conjecture*) There are only finitely many periodic orbits of Tkon the integers
Z.
(ii) (*Divergent Trajectories Conjecture*) There are no divergent trajectories of Tk, i.e. for no integer m is its forward orbit O k +

(m) of infinite cardinality.
The first conjecture follows from the Finite Primitive Cycles Conjecture made in [14], taken over all the divisors of k. The second conjecture is a generalization of the Divergent Trajectories Conjecture given for the 3x + 1 problem in [13, Sect. 2.7]; the heuristic argument justifying it applies just as well to the 3x + k problem with gcd(k, 6) = 1. We will show these two conjectures together imply the existence of collections of orbits satisfy- ing the hypotheses (1)–(2) of Theorem 1.1. We make some preliminary definitions.

*Definition* 6.1*.* Two analytic functions f₁(z), f₂(z) will be called *rationally equivalent* if their difference f₁(z) − f₂(z) is a rational function. Otherwise they are *rationally inequivalent*.

*Definition* 6.2*.* Two collections of analytic functions (f₁(z), f₂(z),..., fn(z)) and (g₁(z),..., gm(z)) are called *rationally equivalent* if there is a one-to-one correspondence of rationally equivalent pairs (fi(z), gσ(i)(z)) where if the sequences are of unequal length one is padded with zeros to be the same length, and σ is a permutation of indices of that length. Otherwise they are *rationally* *inequivalent*.

**Theorem 6.3.** *Suppose that the Finite Cycles Conjecture and the Divergent Trajectories Conjec-* *ture both hold for* Tk*. Then for each set* X *of residue classes* (mod |k|) *that is closed under the* *action of the maps* r 7→ 2r *and* r 7→ 3r *acting on residue classes* (mod |k|) *there are infinitely* *many different finite collections of disjoint backward orbits of form* {O k − (mi); 1 ≤ i ≤ ℓ} *(with all* mi> 0*) that are pairwise rationally inequivalent, such that:* −

(1) *all orbits* O
k (mi) *take values only in residue classes in* X*;*

(2) *all sufficiently large positive integers in congruence classes in* X *belong to their set union:* ⋃
ℓ − S := i=1 O k (mi). ∑ n *In all these cases the associated generating function* gS(z) := n∈S∩N+ z *is a rational function.*

*Proof.* The truth of the Divergent Trajectories Conjecture implies that each integer enters a periodic orbit under forward iteration. The truth of the Finite Cycles Conjecture predicts there are finitely many cycles, call their generators {mi: 1 ≤ i ≤ ℓ}, taking mithe element of smallest absolute value in each cycle, making if positive if there is a tie. We need only consider those backward orbits O k − (mi) that contain infinitely many positive in- tegers, which is the same as those that contain at least one positive integer. The collection of these finite sets of backward orbits whose members mibelong to Xa,kin Lemma 5.1 will cover Xa,k∩ N +. They are disjoint backward orbits, and ∑ ∑ fk,m i

(z) = x
n, mi∈Xa,k n∈Xa,k∩N+

which is a rational function. Thus we obtain a finite sum of generating functions of elements in each Xa,kthat is rational function. To get infinitely many distinct such identities we trace back their trees of inverse iterates. We note that at each step one has the set partition identity   ⋃ O −

(m) = {m} ∪  O
k − (m ′ ). {m′: Tk(m′)=m} This identity allows us to replace the generating function of the left side element by the sum of generating functions of the right side. We may then drop the generating function of the one element set, and we get another identity. Whenever a branching of the backward iterate trees occurs we split the partition of Xa,kinto one larger set. Some of these inverse iterate trees must infinitely branch, otherwise there will not be enough elements in the inverse image to cover all elements of Xa,k∩ N +, so we obtain an infinite set of finite collections of backward orbit sets on X = Xa,kfor which property (2) holds. In the process above, each time a node is split we get a new collection of orbits whose associated collection of generating functions are rationally inequivalent to each such set that was constructed earlier. Here we use the criterion of Theorem 1.2 to certify the two new functions are rationally inequivalent to the function they replace and to each other, and to all other generating functions in the current partition.

7. CONCLUDING REMARKS
We describe some related problems for 3x+1-type iterations which involve generating functions with integer coefficients which are (or sometimes may be) rational functions. Berg and Meinardus [3] (see also [4]) introduced a set of generating functions for encoding information about 3x + 1 iterates, given by power series with integer coefficients. They introduced for each fixed m ≥ 1 and for k = 1 the function

∑ ∞

(m) n
g k

(z) := Tk◦m(n)z, (7.1) n=1
which encodes the teration exactly m times, where the input value varies. One may call these functions m*-th iterate generating functions.* These functions converge on the open unit disk {|z| < 1}. Berg and Meinardus [3, Theorem 2] showed that for each m ≥ 1 these functions are rational functions of z, and determined properties of these rational functions: all of their poles fall on the circle {|z| = 1}, comprise a subset of the 2 m -th roots of unity, and are at most double poles. Chamberland [7] extended their results to general k ≡ ±1 (mod 6), and to more general maps (qx + k maps), and studied the structure of these rational functions in more detail. Berg and Meinardus [3] also introduced for fixed n ≥ 1 and k = 1 the *forward orbit generating* *functions* ∑ ∞ hk,n(w) := T k◦m

(n)w m
. (7.2)
m=0 which encode the complete sequence of forward iterates of a fixed integer n. These power series have integer coefficients, but their radii of convergence are not known in general. For given Tk and starting value n ≥ 1, if the forward orbit of n is eventually periodic then the power series for hk,n(w) will converge on {|w| < 1} and hk,m(w) will be a rational function of w. In particular if the 3x + 1 Conjecture is true, then all h1,n(w) will be rational functions. In the remaining case that the forward orbit O k +

(n) is a divergent trajectory, Berg and Meinardus only assert that the radius
of the disk on which the series converges must be at least 3 2. One might expect that hk,n(w) will not be a rational function of w in this case, but justifying this expectation is an open problem. Thirdly Berg and Meinardus [3] introduced for k = 1 the bivariate generating functions

∑ ∞ ∑ ∞ Fk(z, w) := Tk◦m(n)z n w m. m=0 n=0 They gave a system of functional equations which this generating function satisfies, see [3, Theo- rem 4]. It is not known whether this function is ever a bivariate rational function.

REFERENCES

[1] J. P. Bell, M. Coons and E. Rowland, The rational-transcendental dichotomy of Mahler functions, J. Integer Seq. **16** (2013), no. 2, Article 13.2.10, 11 pp. [2] J. P. Bell and J. C. Lagarias, A Skolem-Mahler-Lech theorem for iterated automorphisms of K-algebras, Cana- dian J. Math., in press, online first, 2014-02-10. [3] L. Berg and G. Meinardus, Functional equations connected with the Collatz problem, Results in Math.**25** (1994), 1–12. [4] L. Berg and G. Meinardus, The 3n + 1 Collatz problem and functional equations, Rostock Math. Kolloq. **48** (1995), 11–18.

[5] L. Berg and G. Opfer, An analytic approach to the Collatz 3n+1 problem for negative start values, Computational Methods and Function Theory,**13** (2013), 225–236. [DOI 10.1007/s40315-013-0017-z] [6] F. Carlson, Uber Potenzreihen mit ganzzahlingen Koeffizienten, Math. Z ¨ etischrift **9** (1921), 1–13. [7] M. Chamberland, Averaging structure in the 3x + 1 problem, preprint 2013. [8] J. H. Conway, On Unsettleable Arithmetical Problems, Amer. Math. Monthly **120** (2013), No. 3, 192–198. [9] G. Everest, A. van der Poorten, I. Shparlinski and T. Ward, *Recurrence Sequences,* Amer. Math. Soc.: Providence, RI 2003. [10] J.-H. Evertse, H. P. Schlickewei, and W. M. Schmidt, Linear equations in variables which lie in a multiplicative group. Ann. of Math. (2) **155** (2002), no. 3, 807–836. [11] G. Faber, Uber potenzreihen mit unendlich vielen verschwindenden Ko ¨ effiziienten, Sitz. Ber. K¨oningl. Bayer. Akad. Wiss. Math.-Phys. Kl.**36** (1906 581–583 [12] E. Fabry, Sur les points singuliers d’une fonction donn ´ee par son d´evellopement en s´erie et l’impossibilit´e du prolongement analytique dans les cas tr`es g´en´eraux, Ann. Sci. Ec. Norm. Sup. ´ **13**, Ser. 3, (1896), 367–399. [13] J. C. Lagarias, The 3x + 1 problem and its generalizations, Amer. Math. Monthly **92** (1985), 3–23. [14] J. C. Lagarias, The set of rational cycles of the 3x + 1 function, Acta Arith.**56** (1990), no. 1, 33–53. [15] J. C. Lagarias (Editor), *The Ultimate Challenge: The* 3x + 1 *Problem,* American Math. Soc., Providence, RI

2010.
[16] G. P´olya, Uber Potenzreihen mit ganzzahligen Koeffizienten, Math. An ¨ nalen **77** (1916), no. 4, 497–513. [In- cluded in: *Collected Papers: Vol. 1: Singularities of analytic functions. Edited by R. P. Boas*, MIT Press: Cam- bridge, Mass. -London 1974.] [17] A. van der Poorten, Some facts that should be better known, especially about rational functions, in: *Number* *Theory and Applications (Banff, AB 1988)*, Kluwer Acad. Publ., Dordrecht 1989, pp. 497–528. [18] R. Remmert, *Classical Topics in Complex Function Theory,* Translated by Leslie Kay. Springer-Verlag: New York 1998. [19] G. J. Wirsching, *The Dynamical System Generated by the* 3n + 1 *Problem,* Lecture Notes in Mathematics 1681, Springer: New York 1998.

DEPT. OF MATHEMATICS, UNIVERSITY OF WATERLOO, WATERLOO, ON *E-mail address*: jpbell@uwaterloo.ca

DEPT. OF MATHEMATICS, UNIVERSITY OF MICHIGAN, ANN ARBOR, MI 48109-1043, USA *E-mail address*: lagarias@umich.edu
