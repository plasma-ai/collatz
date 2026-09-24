arXiv:1408.6884v1 [math.CV] 28 Aug 2014

# 3x + 1 INVERSE ORBIT GENERATING FUNCTIONS ALMOST ALWAYS HAVE NATURAL BOUNDARIES

JASON P. BELL AND JEFFREY C. LAGARIAS

ABSTRACT. The 3x + k function Tk(n) sends n to (3n + k)/2 resp. n/2, according as n is odd, resp. even, where k ≡ ±1 (mod 6). The map Tk(·) sends integers to integers, and for m ≥ 1 let n → m mean that m is in the forward orbit of n under iteration of Tk(·). We consider the generating functions fk,m(z) = n&gt;0,n→m zn, which are holomorphic in the unit disk. We give sufﬁcient conditions on (k,m) for the functions fk,m(z) have the unit circle {|z| = 1} as a natural boundary to analytic continuation. For the 3x + 1 function these conditions hold for all m ≥ 1 to show that f1,m(z) has the unit circle as a natural boundary except possibly for m = 1,2,4 and 8. The 3x + 1 Conjecture is equivalent to the assertion that f1,m(z) is a rational function of z for the remaining values m = 1,2,4,8.

1. INTRODUCTION The 3x + 1 function is given by

T(n) = T1(n) :=

2 if n is odd,

3n+1

2 if n is even.

n

(1.1)

The 3x + 1 problem (or Collatz problem) concerns the behavior of this map under iteration, restricted to the domain of positive integers N+. This domain is invariant under iteration, and it contains the periodic orbit {1, 2} of T, which is the only periodic orbit known on N+ at present. The 3x+1 Conjecture (or Collatz Conjecture) asserts that every positive integer under iteration enters this periodic orbit. The 3x + 1 conjecture appears to be intractable at present, see for example [13, 19] and for recent viewpoints [15] and [8].

The 3x − 1 function is given by

T−1(n) :=

2 if n is odd;

3n−1

2 if n is even.

n

(1.2)

It satisﬁes T−1(n) = −T1(−n). There is an analogous 3x − 1 problem concerning its behavior under iteration on the positive integers N+, which has recently been studied by Berg and Opfer [5]. This function has three known periodic orbits on N+, which are

{1}, {5, 7, 10} and {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34}.

The 3x − 1 Conjecture asserts that every integer m ≥ 1 under iteration by T−1 eventually enters one of these three periodic orbits. This conjecture also appears intractable at present.

Date: August 22, 2014, v4.3.

2010 Mathematics Subject Classiﬁcation. Primary 30B40; Secondary 11B83, 11K31, 26A18, 30B10, 37A45. The research of the second author was partially supported by NSF Grants DMS-1101373 and DMS-1401224.

1

More generally one may consider iteration of the 3x + k function, where k ≡ ±1 (mod6), given by

2 if n is odd;

3n+k

(1.3)

Tk(n) :=

2 if n is even.

n

The 3x + k functions were studied in [14], in connection with rational cycles for the 3x + 1 function. Those periodic orbits of the 3x ± k function restricted to the domain of all integers n having (n, k) = 1 are known to correspond to those rational cycles for the 3x + 1 problem whose members each have denominator k, when written in lowest terms.

We let T◦j(m) denote the j-th iterate of a map T : Z → Z, and denote the forward orbit of m by

Ok+(m) := {n : n = Tk◦j(m) for somej ≥ 0}. In terms of forward orbits the 3x + 1 Conjecture asserts that 1 ∈ O+(m) for each integer m ≥ 1. Additionally we deﬁne the backward orbit (or inverse orbit) of m by

Ok−(m) := {n : Tk◦j(n) := m, for some j ≥ 0}. The set OK−(m) comprises the forward orbit of m under the (multivalued) inverse map

T◦−1(n) = T1◦−1(n) :=

{2n} ifn ≡ 0, 1 (mod 3); {2n, 2n3−1} ifn ≡ 2 (mod 3).

(1.4)

The 3x + 1 Conjecture formulated in terms of backwards orbits asserts that O1−(1) = N+, where N+ denotes the set of positive integers.

The main objects of study of this paper are the backward orbit generating functions fk,m(z) :=

zn, (1.5)

n∈Ok−(m)∩N+

with k ≡ ±1 (mod 6) and m ∈ Z. The functions fk,m(z) are analytic functions of z in the open unit disk {z ∈ C : |z| &lt; 1}, and we consider the problem of when these generating functions are analytically continuable to larger domains in the complex plane.

Our main result, Theorem 1.1 below, formulates conditions characterizing for the 3x+k problem when the generating function of a ﬁnite union of backwards orbits is a rational function of z. There is a known dichotomy for analytic continuation of a class of functions including the type above: they either have the unit circle as a natural boundary to analytic continuation or else are rational functions (the P´olya-Carlson theorem). Using this dichotomy we deduce that for each k ∈ Z with (k, 6) = 1 and for almost all m ≥ 1 the functions fk,m(z) have the unit circle {|z| = 1} as a natural boundary to analytic continuation.

The functions fk,m(z) encode data on the orbit intersected with the positive integers. However with the proper choice two such functions one can cover the orbit on the negative integers as well. To see this, we ﬁrst note that the 3x + k function and the 3x − k function are conjugate under the involution J : Z → Z with J(x) = −x, i.e.

Tk ◦ J = J ◦ T−k, an operation which exchanges positive and negative integers. Consequently the behavior of the function Tk restricted to the negative integers exactly matches that of T−k restricted to the positive

integers, with the latter encoded by the generating function above. Thus the two generating functions fk,m(z) and f−k,−m(z) between them give full information1 for the inverse orbit Ok−1(m) on Z.

For the special case k = ±1 corresponding to the 3x + 1 function and the 3x − 1 function respectively, the positive integers N+ and negative integers N− = −N+ are each bi-invariant sets for Tk; i.e., they are closed under forward and backward iteration. The conjugacy function J above shows that the 3x − 1 function on N+ has iterates matching those of the 3x + 1 function on the negative integers. In this special case we need only consider m ≥ 1, using f1,m(z) and f−1,m(z). The generating functions f1,m(z) = f−1,m(z) ≡ 0 for all m ≤ −1.

- 1.1. Main results. The results of this paper concern properties of generating functions for the set union of a ﬁnite number of backward orbits of the 3x + k map.


We ﬁrst observe that the backward orbits of a general function T : X → X have a trichotomy of

possible behaviors: Two distinct such orbits OT−(m1) and OT−(m2) either are disjoint or have one of them properly contained in the other. These three outcomes correspond to one of:

- (i) m1 ∈ OT−(m2);
- (ii) m2 ∈ OT−(m1);
- (iii) neither (i) nor (ii) holds.


It follows from this trichotomy that for any map T on a countable set X, the set union S of any ﬁnite collection of backward orbits can always be partitioned into a set of disjoint backward orbits of single elements, whose set union equals that of the whole collection.

Our main result characterizes when a ﬁnite union of backwards orbits has generating function that is a rational function.

- Theorem 1.1. Consider the 3x + k map Tk for an integer k ≡ ±1 (mod 6). The following two


conditions on a set union S = ℓi=1 Ok−(mi) of a ﬁnite set of backward orbits {Ok−(mi); 1 ≤ i ≤ ℓ} of Tk are equivalent.

- (1) The generating function of S restricted to N+, which is

g(z) :=

n∈S∩N+

zn,

is a rational function of z.

- (2) There is a set X of residue classes (mod |k|) and a positive integer k0 such that the rational function


za 1 − z|k|

zn =

h(z) =

,

n&gt;0 n( mod |k|) ∈X

a∈X 1≤a≤|k|

has power series coefﬁcients agreeing with g(z) for all n ≥ k0, so that g(z) − h(z) is a polynomial of degree at most k0 − 1. That is, the set of all n ≥ k0 belonging to S contains exactly those n ≥ k0 that belong to the union of the arithmetic progressions (mod |k|) in X.

If the equivalent conditions (1), (2) hold, then the set X of residue classes in (2) is closed under the action of the maps r  → 2r and r  → 3r acting on residue classes (mod |k|).

1For functions Tk that we consider no orbit contains m = 0 except for the single point orbit {0}.

We prove Theorem 1.1 in Section 3. The proof uses the Skolem-Mahler-Lech Theorem, whose statement we recall in Section 2, together with the trichotomy above. The logical status of this result is interesting: At present we do not know of a single case of a value k and a set union S where either of conditions (1) or (2) hold unconditionally. However if the 3x+1 conjecture is true then for k = 1 there exist inﬁnitely many examples of ﬁnite unions of backward orbits S where conditions (1)–(2) hold. See Section 6 for discussion of the case of general k ≡ ±1 (mod 6).

We deduce from Theorem 1.1 several consequences about backward orbit generating functions having natural boundaries, given in Theorems 1.2 - 1.4 below.

First we consider natural boundaries for the 3x + 1 function.

- Theorem 1.2. Consider the 3x + 1 map T1 on the positive integers N+. For the inverse orbit

generating functions f1,m(z) = n∈O−

1 (m) zn with starting value m ≥ 1 the following hold.

- (1) For each m ≥ 1 except possibly m = 1, 2, 4 and 8 the generating function f1,m(z) has the

unit circle {|z| = 1} as a natural boundary to analytic continuation.

- (2) If the 3x + 1 Conjecture is true, then for m = 1, 2, 4 and 8 the generating function f1,m(z)


analytically continues to a rational function of z. If the 3x + 1 Conjecture is false, then each of these four functions has the unit circle {|z| = 1} as a natural boundary to analytic continuation.

Secondly we consider natural boundaries for the 3x − 1 function.

- Theorem 1.3. Consider the 3x − 1 map T−1 on the positive integers N+. For every starting value

- m ≥ 1 the backward orbit generating function


f−1,m(z) =

n∈O−−1(m)

zn

has the unit circle {|z| = 1} as a natural boundary to analytic continuation.

This result proves a conjecture of Berg and Opfer [5, Conjecture 2.4], which concerns analytic continuability of the three functions η1(z) = f−1,1(z), η2(z) = f−1,5(z) and η3(z) = f−1,17(z). Theorems 1.2 and 1.3 are proved in Section 4 and make use of the P´olya-Carlson theorem given in Section 2.

Finally, in Section 5 we establish an analogous result for the general case k ≡ ±1 (mod6), which is less speciﬁc about exceptional cases.

- Theorem 1.4. Consider the 3x + k map Tk with k ≡ ±1 (mod6) on the positive integers N+. Then for all but ﬁnitely many starting values m ≥ 1 the backward orbit generating function fk,m(z) has the unit circle {|z| = 1} as a natural boundary to analytic continuation.


Establishing Theorem 1.4 involves two additional difﬁculties. First, the orbits of Tk for general k are more complicated than those for k = ±1; they can have several collections of residue classes (mod |k|) that are forward-and-backward invariant sets for the general 3x+k-function as given in Lemma 5.1. (There is only one such class for k = ±1.) Second, some orbits may simultaneously contain inﬁnitely many positive integers and inﬁnitely negative integers. This latter fact necessitated our deﬁnition of orbit generating functions in (1.5) to require intersecting the orbit with the set of positive integers.

# 1.2. Complexity of backwards orbits in the 3x+1 problem. The 3x+1 Conjecture asserts that

the backward orbit O1−(1) has a simple form. However the simplicity of form of this statement seems to be an illusion that hides the difﬁculty of the problem. The results above show that most

backward orbits O1−(m) for variable m have considerable complexity; that is, they cannot have the regular structure required for the backward orbit generating function to be a rational function.

Indeed, the backward orbits of the 3x + k maps for different k appear to have an extremely complicated structure. The complexity of backward orbits was noted already for the 3x−1 problem by Berg and Opfer [5, Figure 1]. They presented numerical data of membership in the three disjoint backward orbits O−−1(1), O−−1(5), O−−1(17) in blocks of consecutive integers. Each of these three orbits appears experimentally to contain a positive density of integers, and the members of the different backward orbits appear to interlace in a complicated way on these blocks of integers. It would be interesting to formulate and study statistics which measure the amount of intertwining complexity between two disjoint backward orbits of a ﬁxed function Tk.

- 1.3. Effective Computability Issues. The computational problem of deciding whether, given in-

put data (k, m), the function fk,m(z) has {|z| = 1} as a natural boundary is not known to be effectively computable. There does exist a computational algorithm2 which, given k as input, if it halts, will list a ﬁnite exceptional set Ek ⊂ Z and a proof that for all integers m not in Ek, the generating function fk,m(z) has the unit circle as a natural boundary to analytic continuation. This algorithm is described at the end of Section 5. Standard conjectures analogous to the 3x + 1 Conjecture would imply that this algorithm will always halt. At present it remains an open problem to prove (or disprove) that this algorithm always halts.

There are two obstacles to proving effective computability for individual inputs (k, m).

- (1) There is no effective algorithm known which when given m1, m2 will determine whether the backward orbits of m1 and m2 under Tk are disjoint.
- (2) It is not known whether each bi-invariant component of the 3x + k map contains a ﬁnite cycle, although conjecturally this is always the case ([14, Sect. 3.1]).


Each of these obstacles appears to be an intractable problem at present.

- 1.4. Contents of paper. In Section 2 we recall several well known results on the structure of power series with integer coefﬁcients being rational functions or having a natural boundary to analytic continuation. In Section 3 we prove Theorem 1.1; in Section 4 we prove Theorems 1.2 and 1.3, and in Section 5 we prove Theorem 1.4.


In Section 6 we complement Theorem 1.2 by showing that standard conjectures on the iteration of the 3x+k maps imply that there will exist inﬁnitely many cases where a a ﬁnite sum of backward orbit generating functions is a rational function.

In the concluding section we describe other known results for different analytic generating functions associated to 3x + k mappings which are (or may sometimes be) rational functions.

2. PRELIMINARY FACTS The proofs of the paper use several well-known results in analytic function theory.

- 2.1. Fabry Gap Theorem. The following basic result on natural boundaries of analytic functions given by lacunary expansion can be applied to very special cases of backwards orbits above.


2By an algorithm we mean a procedure which can be programmedon a Turing machine. Such a procedure, however, is not certiﬁed to halt on all inputs.

Theorem 2.1. (Fabry Gap Theorem) Let f(z) = ∞j=0 ajzn

j be a power series a positive ﬁnite radius of convergence R, and have gaps between its exponents nj in the sense that

nj j

lim

= +∞.

j→∞

Then the disk BR(0) = {|z| &lt; R} is a maximal domain of holomorphy for f(z), i.e. the circle |z| = R is a natural boundary to analytic continuation.

The original result of Fabry [12] in 1896 proved this theorem under the weaker assumption that the exponents are lacunary in the sense that there is a constant C &gt; 1 such that nk+1/nk &gt; C for all sufﬁciently large k. The stronger result stated above is due to Faber [11] in 1906, see Remmert [18, p. 256]. There are now much stronger gap theorem results known, showing that if the average gap size tends to inﬁnity then there is a natural boundary, see [18, p. 256].

- Theorem 2.1 has an immediate application to the 3x+k problem based on the observation that for

any k ≡ ±1 (mod 6). the backwards orbit of any m ≡ 0 (mod 3) is Ok−1(m) = {2km : k ≥ 0}. It follows that for any positive m ≡ 0 (mod 3) the generating function of its inverse orbit

fk,m(z) =

n∈Ok−(m)

zn =

∞

n=0

zm2

n

satisﬁes the hypotheses of the Fabry gap theorem, so has {|z| = 1} as a natural boundary.

For the 3x+1 function T1 it has been conjectured that for m  ≡ 0 (mod 3) the expected number of inverse iterates below x is asymptotically bounded below by c(m)x for a positive constant, see [?, Conjecture A]. If such a conjecture were true, then the existing gap-type theorems do not apply to infer the existence of a natural boundary to analytic continuation. The main results of this paper are proved without appeal to the Fabry Gap Theorem.

2.2. P´olya-Carlson Theorem. The following dichotomy theorem was conjectured by P´olya [16] in 1915, and proved by Carlson [6] in 1921.

- Theorem 2.2. (P´olya-Carlson Theorem) Let f(z) = ∞n=0 anzn have integer coefﬁcients and have radius of convergence R = 1. Then exactly one of the following holds.

- (i) The power series f(z) has the circle {|z| = 1} as a natural boundary to analytic continuation;
- (ii) The power series f(z) can be analytically continued to a rational function of the form


p(z)

(1−zm)n for a polynomial p(z) ∈ Z[z] with m, n positive integers.

This results has since been strengthened and extended in various ways, see Remmert [18, p. 265] and Bell, Coons and Rowland [1].

2.3. Skolem-Mahler-Lech theorem. The Skolem-Mahler-Lech theorem has many different incarnations, for which see van der Poorten [17] and Everest et al [9, Chap. 2]. It can be formulated in terms of zeros of recurrence sequences or zeros of Taylor series coefﬁcients of rational functions; for more recent algebraic geometric versions, see [2]. We will use the following version.

- Theorem 2.3. (Skolem-Mahler-Lech theorem) Let R(z) ∈ C(z) be a rational function. Suppose that R(z) is holomorphic at z = 0 and let its Taylor series expansion around z = 0 be


∞

cnzn.

R(z) =

n=0

Then the set of indices of vanishing Taylor coefﬁcients Z(R; z = 0) := {n : cn = 0} can be partitioned into a ﬁnite (possibly empty) set of complete half-inﬁnite arithmetic progressions P(a; d)+ := {n : n ≡ a (mod d) with n &gt; 0}, for some modulus d, up to the inclusion or exclusion of a ﬁnite set.

Proof. This result is a consequence of two results given in [9]. The ﬁrst is a result showing that the Taylor coefﬁcients of a rational function R(z) satisfy a linear recurrence with constant coefﬁcients, with a converse stating that any Taylor expansion having this property is the Taylor expansion of a rational function ([9, Theorem 1.5]). The second result is the recurrence sequence form of the Skolem-Mahler-Lech theorem ([9, Theorem 2.1]). For a detailed proof of the latter result, see [17].

Rather remarkably, the known proofs of the Skolem-Mahler-Lech theorem use p-adic methods for some suitably chosen prime p, despite this theorem statement being an assertion over the complex numbers.

At present there is no general algorithm known to effectively determine the set of zero coefﬁcients of a rational function. There does exist an effectively computable algorithm to determine a set of arithmetic progressions satisfying the conclusion of the theorem, and in particular, there is an effectively computable algorithm to determine whether the exceptional set Z(R; z = 0) is ﬁnite or inﬁnite. Evertse, Shlickewei and Schmidt [10] establish an effective upper bound on the number of exceptional zeros in the case where Z(R; z = 0) is ﬁnite; they do not, however, obtain a bound on the size of such zeros.

3. BACKWARD ORBITS OF 3x + k MAPS AND THE SML PROPERTY

It is convenient to restate the conclusion of the Skolem-Mahler-Lech theorem as asserting a general property of sequences.

Deﬁnition 3.1. We say that a sequence {cn : n ≥ 0} of complex numbers has the SML property if the set {n ≥ 0 : cn = 0} can be partitioned into a ﬁnite set of half-inﬁnite arithmetic progressions

P+(a; d) := {n : n ≡ a (mod d) with n &gt; 0} (3.1)

plus a ﬁnite set (possibly empty). We now prove Theorem 1.1.

- Proof of Theorem 1.1. We set O := ℓi=1 Ok−(mi) ∩ N+. By the remark just before Theorem


1.1, we may assume without loss of generality that the Ok− are pairwise disjoint sets.

Suppose ﬁrst that property (2) holds. Then letting the members of X be the least nonnegative residues in the congruence classes (mod |k|) we may write

g(z) :=

zn =

n∈O

k0−1

zk

0+j

aizi +

,

1 − z|k|

j=0

j∈X

which certiﬁes that g(z) is a rational function, so property (1) holds. Now suppose property (1) holds. Then by hypothesis

g(z) =

ℓ

∞

cnzn

fk,m

(z) =

j

j=1

j=1

is a rational function, so the Skolem-Mahler-Lech theorem applies to show that S := {m : cm = 0} := N+ O

has the SML property, i.e. its members are eventually periodic modulo some ﬁnite modulus d ≥ 1, i.e

n ∈ S ⇒ n + d ∈ S for all n ≥ n0(d). (3.2) That is, S coincides with the set union of a ﬁnite set of complete arithmetic progressions

P(ai; d) := {n ≥ 1 : n ≡ a(mod d)},

up to the inclusion or exclusion of a ﬁnite set of exceptional values. We call a modulus d admissible if it has the eventual periodicity property (3.2). Here S is admissible if and only if its complement Sc := N+ S = O is admissible.

We ﬁrst consider the minimal admissible d for which such a property holds. Now we have a partition of all residue classes (mod d) given by X ∪ Y with

- X := {i (mod d) : P(i; d) ∩ Sc is ﬁnite}
- Y := {i (mod d) : P(i; d) ∩ S is ﬁnite}.


In particular, if a coset j (modd) contains inﬁnitely many elements of O then this coset must belong to X.

- Claim 1. The minimal admissible modulus d is odd.

- Proof. Suppose to the contrary that d = 2d′ were even. By minimality there must exist a residue class i (mod d) such that i(mod d) ∈ X while i + d′(mod d) in Y .

We assert that the residue class 2i (mod d) ∈ X. Pick a modulus mj such that there are inﬁnitely many inverse iterates of m in the class i(modd). Now for n ∈ X with n ∈ Ok−(mi) then 2n ∈ Ok−(mi). This gives inﬁnitely many elements of X in the residue class 2i (mod d), whence this entire residue class is in X. We conclude that all sufﬁciently large members of P(2i; d) belong to X.

However

Tk(2i + dn) = Tk(2(i + d′n)) = i + d′n,

hence half of the elements P(2i; d), those with n odd, arise as preimages under Tk of the residue class P(i+d′; d). Since all sufﬁciently large elements of X are the preimage under Tk of some other element of X, we conclude that inﬁnitely many elements of X fall into the class i + d′ (mod d), whence this class also belongs to X. But this contradicts the hypothesis that this class belonged to Y , and Claim 1 follows.

Claim 2. The minimal admissible modulus d is not divisible by 3.

- Proof. Suppose to the contrary that d = 3d′ were divisible by 3. Then there must exist a residue class i (modd) ∈ X, with at least one of i + d′ (modd) and i + 2d′ (mod d) in Y . By Claim 1 d is odd, so by replacing i by i + d if necessary we may assume that i is odd. The residue class i(mod d) contains all sufﬁciently large elements of form n = i + 2dn′ in X, and since these are odd numbers, with at most ℓ exceptions




3i + k 2

+ 3dn′ ∈ X.

Tk(n) =

This exhibits inﬁnitely many numbers 3i2+k (mod d) in X, so it follows that 3i2+k (mod d) belongs to X. However one has

3i + k 2

+ d(3n′ + 1) ⊂ P((3i + k)/2; d) and also

Tk(i + 2d′ + 2dn′) =

3i + k 2

Tk(i + d′ + (d + 2dn′)) =

+ d(3n′ + 1) ⊂ P((3i + k)/2; d).

Thus each residue class i + d′(modd) and i + 2d′(modd) contains inﬁnitely many elements of X, so both these residue classes must belong to X. This contradicts the fact that one of these classes is in Y and Claim 2 follows.

- Claim 3. The modulus d = |k| is an admissible modulus.


Proof. Since we now know the minimum admissible modulus d has (d, 6) = 1, by splitting into smaller residue classes as necessary we may obtain an admissible modulus d′ such that |k| divides d′, and (d′, 6) = 1. We now redeﬁne d ≥ 1 to be the minimal admissible modulus having the property that |k| divides d. The claim asserts that d = |k|.

Since (d, 6) = 1, both 2 and 3 are invertible (modd). By applying forward iteration, since

- n ∈ Ok−(mj) implies Tk(n) ∈ Ok−(mj) with at most one exception, and since each residue class (mod d) contains inﬁnitely many even integers and inﬁnitely many odd integers, we conclude that


i 2

i (mod d) ∈ X ⇒

(mod d) ∈ X. Since each congruence class (mod d) contains inﬁnitely many odd numbers, we also have i (mod d) ∈ X ⇒

3i + k 2

(mod d) ∈ X.

By applying a single step of backward iteration of Tk, and observing each residue class (mod d) has inﬁnitely many integers in each residue class (mod 6) we obtain

i (mod d) ∈ X ⇒ 2i (mod d) ∈ X.

- 2i − k

- 3


i (mod d) ∈ X ⇒

(mod d) ∈ X.

These results show that the set of residue classes (mod d) in X is closed under the action of the transfomations S1(r) = 2r and S2(r) = 3r2+k as well as under their inverses (S1)−1(r) = 2r and (S2)−1(r) = 2r3−k. Now set S3(r) := S1 ◦ S2(r) = 3r + k, with inverse map (S3)−1(r) = r−3k. One calculates the commutator map

S1S3(S1)−1(S3)−1(r) = r + k. and

S3S1(S3)−1(S1)−1(r) = r − k, We deduce that for all sufﬁciently large members of X,

n ∈ X ⇒ n + |k| ∈ X. This fact shows that we may choose the modulus d = |k|, proving Claim 3.

Claim 3 now establishes that the set of residue classes in both X ( mod |k|) is invariant under the action of the maps x  → 2x and x  → 3x + k ≡ 3x (mod |k|). It follows that the complementary set Y of residues is also invariant under these maps, which are invertible since (k, 6) = 1. This shows that property (2) holds, and also gives the extra invariance condition on the residue classes on X.

4. NATURAL BOUNDARIES FOR BACKWARD ORBITS OF 3x ± 1 FUNCTIONS

We use Theorem 1.1 to show the existence of natural boundaries for the generating functions of most backward orbits for the 3x ± 1 functions, as stated in Theorems 1.2 and 1.3.

- Proof of Theorem 1.2. (1) By the P´olya-Carlson Theorem, for O−(m) the associated generating function f1,m(z) will have {|z| = 1} as a natural boundary if and only if f1,m(z) is not a rational function. By Theorem 1.1, the orbit generating function f1,m(z) will be a rational function if and only if the backward orbit O1−(m) is eventually periodic modulo 1, i.e. it contains all sufﬁciently large integers n. To show a given backward orbit O1−(m) for m ≥ 1 has generating function f1,m(z) that is not a rational function, it sufﬁces to show there is another backward orbit O1(m′) disjoint from it for some m′ ≥ 1.

If the 3x + 1 Conjecture is false, then there exists a backward orbit O1−(m′) of positive integers disjoint from O1−(1), and these orbits are inﬁnite. It follows that f1,m(z) is not a rational function of z for all m ≥ 1, since the backward orbit O−1(m) must be disjoint from at least one of the orbits O1−(1) or O−(m).

If the 3x + 1 Conjecture is true, then for m = 1, 2, 4, 8 we have

f1,m(z) = (

∞

n=1

zn) − pm(z) =

z 1 − z

− pm(z),

in which pm(z) = 0, z, z + z2, z + z2 + z4, and all these f1,m(z) are rational functions. All other m ∈ N− then belong to one of m ∈ O1−(5) or m ∈ O1−(16). These two backward orbits are inﬁnite and are disjoint, which certiﬁes that the elements O1−(m) for such m are eventually periodic modulo 1, whence the contrapositive of Theorem 1.1 implies f1,m(z) is not a rational function.

- Proof of Theorem 1.3. For the 3x − 1 function, it is known that O−−1(1), O−−1(5) and O−−1(17) are


inﬁnite disjoint sets. It follows that for any m ≥ 1 the elements in the backward orbit O−−1(m) cannot be eventually periodic modulo 1. The contrapositive of Theorem 1.1 for k = −1 implies

that f−1,m(z) is not a rational function. By the P´olya-Carlson theorem it then must have the unit circle {|z| = 1} as a natural boundary to analytic continuation.

5. NATURAL BOUNDARIES FOR BACKWARD ORBITS OF 3x + k FUNCTIONS

We ﬁrst discuss complications in the iteration of general 3x+ k maps compared with the 3x±1 maps, and then prove Theorem 1.4.

The behavior of general 3x+k maps under iteration exhibit three features not occurring for 3x±1 maps. The ﬁrst of these additional features is that the domain Z splits into various bi-invariant sets for Tk, as follows.

Lemma 5.1. For k ≡ ±1 (mod 6), partition the congruence classes (mod |k|) into bi-invariant sets under the action of the group generated by multiplication by 2 and 3 on (Z/kZ)∗. Then for 1 ≤ a ≤ |k| each of the sets

P(2i3ja; |k|)

Xa,k :=

i,j≥1

is forward invariant and backward invariant under Tk.

Proof. Using (|k|, 6) = 1 the two transformations acting on the ﬁnite group Z/kZ given by S1(r) = 2r and S2(r) = 3r2+k are invertible and so form a group. The proof of Claim 3 of Theorem 1.2 shows that this group is generated by S1(r) and S3(r) = 3r. The projections on Z/kZ of the sets Xa,k are minimal sets closed under the action of these generators. The forward and backward invariance of these sets immediately follows from this fact.

The second additional feature of general 3x+ k maps is that for positive divisors d of k, each of the sets

Sd,k :=

P(a; |k|)

a:(a,|k|)=d

is bi-invariant set for Tk, and is a disjoint unions of classes Xa,k. Furthermore the map Md of multiplication by d has

Md S1,k/d = Sd,k. It deﬁnes a conjugacy map between Tk/d and Tk restricted to these invariant sets, i.e.

Mk/dTk/d(n) = TkMk/d(n) for all n ∈ S1,k/d. This conjugacy also applies at the level of the smaller bi-invariant sets Xa,k, for if (a, k) = d then Md Xa/d,k/d = Xa,k,

The third additional feature is that 3x + k maps may contain backward orbits that have inﬁnite intersection with both N+ and with the negative integers N−. As an example of a backward orbit unbounded for positive and negative integers, take any k &gt; 0 with k ≡ 5 (mod 6) and the

backward orbit Ok−(1). We have 2−3k ∈ Ok−(1), hence

{(2 − k)2j, 2j : j ≥ 1} {2j : j ≥ 1} ⊂ Ok−(1). There are only ﬁnitely many such exceptional orbits, and each of them contains an odd integer in the “critical interval” [−k, −1].

- Proof of Theorem 1.4. We treat separately the action of Tk on each bi-invariant subset Xa,k of Z given by Lemma 5.1. There are ﬁnitely many such subsets, so it sufﬁces to prove for each Xa,k that for all but ﬁnitely many m ∈ Xa,k with m ≥ 1 the generating function fk,m(z) has {|z| = 1} as a natural boundary. By the P´olya-Carlson theorem this is equivalent to the assertion that fk,m(z) is a rational function for only ﬁnitely many m ∈ Xa,k with m ≥ 1. (Here the condition m ≥ 1 must be imposed in the hypothesis of Theorem 1.4 because there always exist inﬁnitely many negative


m with Ok−(m) ⊂ N− whence fk,m(z) = 0 is a rational function.)

Now suppose that m ∈ Xa,k∩N+ is such that fk,m(z) is a rational function. Then by criterion (2) of Theorem 1.2, the backward orbit Ok−(m) (which is inﬁnite) must contain all sufﬁciently large positive integers in Xa,k. However a backward orbit Ok−(m) cannot have this property whenever there exists another m′ ∈ Xa,k ∩N+ such that Ok−(m′) is disjoint from Ok−(m). Since all backward

orbits on positive integers are inﬁnite, the ﬁnitely many elements Xa,k ∩ N+ Ok−(m) must by trichotomy have backward orbits intersecting Ok−(m), and therefore containing it. By replacing

- m with such an element, we may enlarge the backward orbit, and thus in a ﬁnite number of steps


arrive at a single positive element m′ whose backward orbit Ok−(m) contains all of Xa,k ∩ N+. We now study this backward orbit; note that it may contain some negative integers. There are two cases to consider.

Case 1. The backward orbit O−(m′) is a tree.

This tree must necessarily branch at a lowest point where both subtrees at the branch contain inﬁnitely many positive integers, otherwise its density on the positive integers in Xa,k would be zero, contradicting that it covers all positive integers in Xa,k. That is, there can be at most a ﬁnite number of branchings where only one of the two branch subtrees contain positive integers. Go to the lowest such branching where both subtrees have positive integers, hence inﬁnitely many such integers. Let m1, m2 be the lowest nodes in these two subtrees. Now Ok−(m1) and Ok−(m2) cover all but ﬁnitely many elements of Xa,k ∩ N+ and each certiﬁes that all nodes in the other have backward orbit generating functions having {|z| = 1} as a natural boundary.

Case 2. The backward orbit O−(m′) contains a periodic orbit.

In this case m′ itself must be in the periodic orbit, and O−(m′) consists of this periodic orbit plus a ﬁnite number of trees that enter it under forward iteration. Let m1, . . ., mk denote the lowest node in each such tree that does not belong to the periodic orbit. If there are more than two such trees containing a positive element, then together they certify that all positive elements m′′ in all these trees have generating functions fk,m′′(z) having {|z| = 1} as a natural boundary. In this case only the elements of the periodic orbit itself have fk,m′′(z) being a rational function. If, however, there is exactly one tree entering the periodic orbit, then we must go backward to the ﬁrst branching node in this tree such that both subtrees contain positive elements, and repeat the argument in Case 1. This latter case will occur for the 3x+1 function if the 3x+1 Conjecture is true, taking m′ = 1 in that case.

6. EXISTENCE OF FINITE BACKWARD ORBITS COVERING ALMOST ALL POSITIVE INTEGERS Standard conjectures for the 3x + k problem on the integers when (k, 6) = 1 (see [14]) assert

that the following hold.

- (i) (Finite Cycles Conjecture) There are only ﬁnitely many periodic orbits of Tk on the integers Z.
- (ii) (Divergent Trajectories Conjecture) There are no divergent trajectories of Tk, i.e. for no integer m is its forward orbit Ok+(m) of inﬁnite cardinality.


The ﬁrst conjecture follows from the Finite Primitive Cycles Conjecture made in [14], taken over all the divisors of k. The second conjecture is a generalization of the Divergent Trajectories Conjecture given for the 3x + 1 problem in [13, Sect. 2.7]; the heuristic argument justifying it applies just as well to the 3x + k problem with gcd(k, 6) = 1.

We will show these two conjectures together imply the existence of collections of orbits satisfying the hypotheses (1)–(2) of Theorem 1.1. We make some preliminary deﬁnitions.

- Deﬁnition 6.1. Two analytic functions f1(z), f2(z) will be called rationally equivalent if their difference f1(z) − f2(z) is a rational function. Otherwise they are rationally inequivalent.


- Deﬁnition 6.2. Two collections of analytic functions (f1(z), f2(z), . . ., fn(z)) and (g1(z), . . . , gm(z)) are called rationally equivalent if there is a one-to-one correspondence of rationally equivalent


pairs (fi(z), gσ(i)(z)) where if the sequences are of unequal length one is padded with zeros to be the same length, and σ is a permutation of indices of that length. Otherwise they are rationally inequivalent.

Theorem 6.3. Suppose that the Finite Cycles Conjecture and the Divergent Trajectories Conjecture both hold for Tk. Then for each set X of residue classes (mod |k|) that is closed under the action of the maps r  → 2r and r  → 3r acting on residue classes (mod|k|) there are inﬁnitely many different ﬁnite collections of disjoint backward orbits of form {Ok−(mi); 1 ≤ i ≤ ℓ} (with all

- mi &gt; 0) that are pairwise rationally inequivalent, such that:


- (1) all orbits Ok−(mi) take values only in residue classes in X;
- (2) all sufﬁciently large positive integers in congruence classes in X belong to their set union: S := ℓi=1 Ok−(mi).


In all these cases the associated generating function gS(z) := n∈S∩N+ zn is a rational function. Proof. The truth of the Divergent Trajectories Conjecture implies that each integer enters a periodic orbit under forward iteration. The truth of the Finite Cycles Conjecture predicts there are ﬁnitely many cycles, call their generators {mi : 1 ≤ i ≤ ℓ}, taking mi the element of smallest absolute value in each cycle, making if positive if there is a tie.

We need only consider those backward orbits Ok−(mi) that contain inﬁnitely many positive integers, which is the same as those that contain at least one positive integer. The collection of these ﬁnite sets of backward orbits whose members mi belong to Xa,k in Lemma 5.1 will cover Xa,k ∩ N+. They are disjoint backward orbits, and

xn,

fk,m

(z) =

i

n∈Xa,k∩N+

mi∈Xa,k

which is a rational function. Thus we obtain a ﬁnite sum of generating functions of elements in each Xa,k that is rational function.

To get inﬁnitely many distinct such identities we trace back their trees of inverse iterates. We note that at each step one has the set partition identity

O−(m) = {m} ∪ 

Ok−(m′)

.



{m′ : Tk(m′)=m}

This identity allows us to replace the generating function of the left side element by the sum of generating functions of the right side. We may then drop the generating function of the one element set, and we get another identity. Whenever a branching of the backward iterate trees occurs we split the partition of Xa,k into one larger set. Some of these inverse iterate trees must inﬁnitely branch, otherwise there will not be enough elements in the inverse image to cover all elements of Xa,k ∩ N+, so we obtain an inﬁnite set of ﬁnite collections of backward orbit sets on X = Xa,k for which property (2) holds.

In the process above, each time a node is split we get a new collection of orbits whose associated collection of generating functions are rationally inequivalent to each such set that was constructed earlier. Here we use the criterion of Theorem 1.2 to certify the two new functions are rationally inequivalent to the function they replace and to each other, and to all other generating functions in the current partition.

7. CONCLUDING REMARKS

We describe some related problems for 3x+1-type iterations which involve generating functions with integer coefﬁcients which are (or sometimes may be) rational functions.

Berg and Meinardus [3] (see also [4]) introduced a set of generating functions for encoding information about 3x+1 iterates, given by power series with integer coefﬁcients. They introduced for each ﬁxed m ≥ 1 and for k = 1 the function

gk(m)(z) :=

∞

Tk◦m(n)zn, (7.1)

n=1

which encodes the teration exactly m times, where the input value varies. One may call these functions m-th iterate generating functions. These functions converge on the open unit disk {|z| &lt; 1}. Berg and Meinardus [3, Theorem 2] showed that for each m ≥ 1 these functions are rational functions of z, and determined properties of these rational functions: all of their poles fall on the circle {|z| = 1}, comprise a subset of the 2m-th roots of unity, and are at most double poles. Chamberland [7] extended their results to general k ≡ ±1 (mod6), and to more general maps (qx + k maps), and studied the structure of these rational functions in more detail.

Berg and Meinardus [3] also introduced for ﬁxed n ≥ 1 and k = 1 the forward orbit generating functions

∞

Tk◦m(n)wm. (7.2)

hk,n(w) :=

m=0

which encode the complete sequence of forward iterates of a ﬁxed integer n. These power series have integer coefﬁcients, but their radii of convergence are not known in general. For given Tk and starting value n ≥ 1, if the forward orbit of n is eventually periodic then the power series for hk,n(w) will converge on {|w| &lt; 1} and hk,m(w) will be a rational function of w. In particular if the 3x+1 Conjecture is true, then all h1,n(w) will be rational functions. In the remaining case that the forward orbit Ok+(n) is a divergent trajectory, Berg and Meinardus only assert that the radius of the disk on which the series converges must be at least 32. One might expect that hk,n(w) will not be a rational function of w in this case, but justifying this expectation is an open problem. Thirdly Berg and Meinardus [3] introduced for k = 1 the bivariate generating functions

∞

Fk(z, w) :=

m=0

∞

Tk◦m(n)znwm.

n=0

They gave a system of functional equations which this generating function satisﬁes, see [3, Theorem 4]. It is not known whether this function is ever a bivariate rational function.

REFERENCES

- [1] J. P. Bell, M. Coons and E. Rowland, The rational-transcendental dichotomy of Mahler functions, J. Integer Seq. 16 (2013), no. 2, Article 13.2.10, 11 pp.
- [2] J. P. Bell and J. C. Lagarias, A Skolem-Mahler-Lech theorem for iterated automorphisms of K-algebras, Canadian J. Math., in press, online ﬁrst, 2014-02-10.
- [3] L. Berg and G. Meinardus, Functional equations connected with the Collatz problem, Results in Math. 25 (1994), 1–12.
- [4] L. Berg and G. Meinardus, The 3n + 1 Collatz problem and functional equations, Rostock Math. Kolloq. 48


(1995), 11–18.

- [5] L. Berg and G. Opfer, An analytic approachto the Collatz 3n+1 problem for negative start values, Computational Methods and Function Theory, 13 (2013), 225–236. [DOI 10.1007/s40315-013-0017-z]
- [6] F. Carlson, Uber¨ Potenzreihen mit ganzzahlingen Koefﬁzienten, Math. Zetischrift 9 (1921), 1–13.
- [7] M. Chamberland, Averaging structure in the 3x + 1 problem, preprint 2013.
- [8] J. H. Conway, On Unsettleable Arithmetical Problems, Amer. Math. Monthly 120 (2013), No. 3, 192–198.
- [9] G. Everest, A. van der Poorten, I. Shparlinski and T. Ward, Recurrence Sequences, Amer. Math. Soc.: Providence, RI 2003.
- [10] J.-H. Evertse, H. P. Schlickewei, and W. M. Schmidt, Linear equations in variables which lie in a multiplicative group. Ann. of Math. (2) 155 (2002), no. 3, 807–836.
- [11] G. Faber, Uber¨ potenzreihen mit unendlich vielen verschwindenden Koefﬁziienten, Sitz. Ber. Ko¨ningl. Bayer. Akad. Wiss. Math.-Phys. Kl. 36 (1906 581–583
- [12] E. Fabry, Sur les points singuliers d’une fonction donne´e par son de´vellopement en se´rie et l’impossibilite´ du prolongement analytique dans les cas tre`s ge´ne´raux, Ann. Sci. Ec.´ Norm. Sup. 13, Ser. 3, (1896), 367–399.
- [13] J. C. Lagarias, The 3x + 1 problem and its generalizations, Amer. Math. Monthly 92 (1985), 3–23.
- [14] J. C. Lagarias, The set of rational cycles of the 3x + 1 function, Acta Arith. 56 (1990), no. 1, 33–53.
- [15] J. C. Lagarias (Editor), The Ultimate Challenge: The 3x + 1 Problem, American Math. Soc., Providence, RI 2010.
- [16] G. Po´lya, Uber¨ Potenzreihen mit ganzzahligen Koefﬁzienten, Math. Annalen 77 (1916), no. 4, 497–513. [Included in: Collected Papers: Vol. 1: Singularities of analytic functions. Edited by R. P. Boas, MIT Press: Cambridge, Mass. -London 1974.]
- [17] A. van der Poorten, Some facts that should be better known, especially about rational functions, in: Number Theory and Applications (Banff, AB 1988), Kluwer Acad. Publ., Dordrecht 1989, pp. 497–528.
- [18] R. Remmert, Classical Topics in Complex Function Theory, Translated by Leslie Kay. Springer-Verlag: New York 1998.
- [19] G. J. Wirsching, The Dynamical System Generated by the 3n + 1 Problem, Lecture Notes in Mathematics 1681, Springer: New York 1998.


DEPT. OF MATHEMATICS, UNIVERSITY OF WATERLOO, WATERLOO, ON E-mail address: jpbell@uwaterloo.ca

DEPT. OF MATHEMATICS, UNIVERSITY OF MICHIGAN, ANN ARBOR, MI 48109-1043, USA E-mail address: lagarias@umich.edu

