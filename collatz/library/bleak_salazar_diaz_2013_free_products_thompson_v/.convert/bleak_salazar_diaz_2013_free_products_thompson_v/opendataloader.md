arXiv:0911.0979v1 [math.GR] 5 Nov 2009

Free Products in R. Thompson’s Group V

Collin Bleak Olga Salazar-D´ıaz June 15, 2018

Abstract

We investigate free product structures in R. Thompson’s group V , primarily by studying the topological dynamics associated with V ’s action on the Cantor Set. We show that the class of free products which can be embedded into V includes the free product of any two ﬁnite groups, the free product of any ﬁnite group with Q/Z, and the countable non-abelian free groups. We also show the somewhat surprising result that Z2 ∗ Z does not embed in V , even though V has many embedded copies of Z2 and has many embedded copies of free products of pairs of its subgroups.

# 1 Introduction

We prove some results related to the subgroup structure of R. Thompson’s group V . In particular, we explore conditions on factor groups so that free products of non-trivial factors can embed into V . Our ﬁrst result shows that V contains many free products of various of the isomorphism classes of its non-trivial subgroups. Our second theorem states that (although V contains many free products as above and many copies of Z2) the group Z2 ∗Z does not embed into V . Of particular interest in this exploration is that the non-embedding result seems very diﬃcult to prove using algebraic methods (say, using a presentation of V ). The present authors use topological dynamics (via the characterization of V as a group of homeomorphisms of the Cantor Set C) to attain these results.

Let FPV denote the class of groups which

- 1. admit decompositions as free products of pairs of non-trivial subgroups, and
- 2. embed into V . Also, let A denote the smallest class of groups so that


- 1. A contains all ﬁnite groups,
- 2. Z ∈ A,
- 3. Q/Z ∈ A, and
- 4. A is closed under


- (a) isomorphism,
- (b) passing to subgroup, and
- (c) taking the direct product of any ﬁnite member with any member.


We now state our main results.

- Theorem 1.1. If K1, K2 ∈ A are non-trivial groups, then the group K1 ∗ K2 ∈ FPV.


Some previously observed consequences of the above theorem are ﬁrstly, that V contains embedded copies of all of the countable non-abelian free groups (an obvious fact), and secondly, that V contains embedded copies of PSL(2,Z) ∼= Z2 ∗ Z3 (T ≤ V , and recall that T is C0

conjugate to the group of PSL(2,Z) homeomorphisms of RP1 with rational breaks in slope (see [7, 13])).

On the other hand, the following theorem shows that while free products of groups in the isomorphism classes of V ’s subgroups are often available in V , one cannot choose these subgroups indiscriminately.

- Theorem 1.2. The group Z2 ∗ Z does not embed in FPV.


The original motivation for the work in this paper sprang from the question “Does Z2 ∗ Z embed in Thompson’s group V ?”, which was asked of the ﬁrst author by Mark Sapir. Some context is given below.

The team of Holt, Ro¨ver, Rees and Thomas introduce and analyze the class of groups which have context free co-word problem in [10]. They show this class of groups is nice in various ways. For instance, it is closed under direct products, standard restricted wreath products where the top group is in the subclass of groups with context-free word problem, passing to ﬁnitely generated subgroups, and passing to ﬁnite index overgroups. They further conjecture that the class is not closed under free product, and currently, one of the lead candidates for proving this conjecture is (Z2) ∗ Z.

In the paper [11], Lehnert and Schweitzer show that R. Thompson’s group V is a CFC group. In particular, if Z2 ∗ Z embeds in V , then it too would be a CFC group.

Thus, our chief result, in terms of this thread of the development of the theory of CFC groups, simply says that Z2 ∗ Z remains a reasonable candidate for proving the conjecture that the class of CFC groups is not closed under free product.

There is another non-embedding result for V which is of interest in this context. Higman in [9] uses his semi-normal forms to study the dynamics of automorphism groups Gn,r acting on speciﬁc algebras (where n ≥ 2 and r are positive integers). Semi-normal forms can help detect inﬁnite orbits under these actions, and other nice properties of elements of the groups Gn,r. In any case, V = G2,1 in Higman’s notation, and Higman shows in [9], using semi-normal forms, that GL(3,Z) does not embed into Gn,r for any indices n and r. (Brin’s revealing pair technology has many signiﬁcant parallels with Higman’s semi-normal forms, though it was developed independently.)

There is a technical dynamical property (∗) for subgroups of V , and a set D of subgroups of V which satisfy (∗), which we call the demonstrative groups. These groups are easy to ﬁnd as factor subgroups of free product subgroups in V ; property (∗) is useful when attempting to build Ping-Pong constructions (we will brieﬂy discuss Fricke and Klein’s classical “Ping-Pong Lemma” in the next section).

While we do not know that every group isomorphic to a group in D can be found in A, it is not too hard to show that every group in A can embed in V as a group in D. Thus, Theorem

- 1.1 is actually a corollary of the following lemma.


- Lemma 1.3. If K1, K2 ∈ D are non-trivial groups then K1 ∗ K2 ∈ FPV.


One reasonable place to try to extend the class A is to replace property (4.c) with closure under the general extension of a ﬁnite member by any member, creating a class B. In this case

- B would contain all of the virtually cyclic groups. It may be easy to prove that D contains isomorphic copies of the virtually cyclic groups; the present authors have made no eﬀorts in that direction.


We state the following questions.

- Question 1. Is it true that if G and H are non-trivial subgroups of V , with | G |≥ 3 and G,H ∼= G ∗ H in V , then there are distinct non-empty sets PG and PH in C so that for any


non-trivial elements g ∈ G and h ∈ H we have PHg ⊂ PG and PGh ⊂ PH?

Colloquially, must every free product of groups in V arise from a Ping-Pong in V ? Let CFPV be the smallest class of groups which contains B and which is closed under

- 1. isomorphism,
- 2. passing to subgroups,


- 3. extending any ﬁnite member by any member, and
- 4. taking free products of any two of its members.


- Question 2. Does FPV = CFPV?


On one ﬁnal note, we should like to mention the Java software package which Roman Kogan of SUNY Stony Brook wrote at the NSF funded Cornell Summer 2008 Mathematics Research Experience for Undergraduates. His software provides a convenient interface for calculating and storing products, inverses, and conjugation in the higher dimensional Thompson groups nV created by Brin in [4] (and thus, in the R. Thompson groups F &lt; T &lt; V as well). While we did not use the software to prove anything in this paper, we often used it during exploration to verify that our initial constructions worked as intended.

The authors would like to thank Daniel Farley for his participation in early phases of this project. The ﬁrst author would also like to thank Mark Sapir for interesting discussions with regards to the family of R. Thompson groups. This note arose as a consequence of one such discussion.

# 2 Basic tools

In this section, we deﬁne the terminology of the paper, and state some easy or known facts that will be useful for us in our arguments.

- 2.1 The Cantor Set


We deﬁne language and notation describing the Cantor Set, and various aspects and subsets thereof.

We let T2 represent the inﬁnite binary tree. We label the nodes of T2 by ﬁnite binary strings in the usual fashion (thus, the node labelled 1101 corresponds to the node found by starting at the root of T2, and travelling down to the right child twice, then to the left child, and ﬁnally to the right child, see the diagram below). We identify the Cantor Set C with the inﬁnite descending paths from the root of T2, as is standard. We will say x ∈ C underlies a node n of T2 if n is a node of T2 and the path for x passes through n. We will call the set of such points the Cantor Set underlying n, and denote this set by Cn.

By way of example, the set of points in the Cantor Set underlying “1101” is given as the set of elements of {0,1}N which begin with the string “1101”. These correspond to all of the inﬁnite descending paths on T2 which start at the root and pass through the node “1101” labelled in the diagram below.

Thus, for the example above, we have C1101 = {(sn) ∈ C | (sn) = 1101s4s5s6 ...}

For a ﬁnite collection S of points in C, we will specify that a neighborhood U of S is precisely given as a ﬁnite union of the Cantor Sets underlying a ﬁnite set N of nodes of T2, where we further require that for each point s ∈ S, there is precisely one node ns ∈ N so that s underlies the node ns. In particular, a neighborhood of point x in C will be thought of as the Cantor Set underlying some node n of T2, where x underlies n. This speciﬁcation of the usual notion of neighborhood should cause the reader no confusion in the body of this paper. Given a set S ⊂ C, we will call any open subset U ⊂ C containing S a general neighborhood of S. We shall require the use of a general neighborhood only one time in this note.

- 2.2 R. Thompson’s group V

The group V is a speciﬁc collection of homeomorphisms of C, under the operation of composition. Each such element u of V can be represented non-uniquely as a pair of ﬁnite binary subtrees of T2, each with the same number n of leaves, together with an element σ ∈ Σn, the permutation group on n letters.

We will write such a representation as u ∼ (D,R,σ), where D and R are our ﬁnite binary trees, and σ is the permutation, as mentioned above. We will often call this simply a tree-pair, and drop explicit mention of the permutation unless we need it in the course of events. We may write P = (D,R) in this case, considering P to be a tree pair (with permutation) which guides us as a rule deﬁning the element u of V it is intended to represent. For the remainder of this section, we will assume u and P are ﬁxed for the purpose of discussion, and to help us deﬁne terminology.

The rule which translates a tree-pair into a homeomorphism of the Cantor Set is as follows. Consider D and R as subtrees of T2. For each leaf i of D (where i ∈ {1,2,...,n}), map the Cantor Set underlying i in the unique orientation-preserving, bijective, aﬃne fashion to the Cantor Set underlying the leaf σ(i) of R. Thus D represents the domain, and R represents the range.

Thoughout this note, we will have elements of V act on C on the right, so that if x ∈ C, we will denote by xv the image of x under the action of v. If X ⊂ C, and v ∈ V , then we will denote by Xv the set {xv|x ∈ X}. Following these conventions, if u is also an element of V , then the symbols uv and [u,v] are deﬁned by the equations uv = v−1uv and [u,v] = u−1v−1uv = (v−1)u · v = u−1 · uv.

If v ∈ V , we deﬁne Supp(v) = {x ∈ C | xv = x}. We now have the following standard lemma from permutation group theory, which we use freely in the remainder. Lemma 2.1. Let u,v ∈ V , then Supp(uv) = Supp(u)v.

Finally, given v ∈ V and x ∈ C, we deﬁne the orbit of x under v to be the set O (x,v) = xvk | k ∈ Z .

If this set does not have cardinality one, then we say that the orbit of x under v is non-trivial. Other language to this eﬀect is to be interpreted in the obvious fashion and should cause the reader no confusion.

We note that given any v ∈ V , there is an induced “action” on “most” of the nodes of the inﬁnite binary tree T2, in the following sense. If we pass to any leaf l of a representative tree pair for v, or any node m below l (lying further down some inﬁnite descending path from the root which passes through l), then the node l (or m) will be mapped to a node n of T2; that is, the Cantor set underlying l (or m) will be carried aﬃnely and bijectively to the Cantor Set underlying n. We thus say lv = n or mv = n when we are thinking of the induced action of v on nodes of T2. (Note, nodes above the leaves of the domain tree will very likely get “split” by

- v, so that there is always a ﬁnite subset of T where this sort of induced action makes no sense.)


- 2.3 Revealing pairs


We will make use of Brin’s revealing pair technology (see [4]) in order to deﬁne interesting subsets of the Cantor Set C for speciﬁc elements of V . The general argument can be given

without using revealing pairs, but they provide a useful context for our discussion. We will deﬁne here everything which is required for this note. Lemmas and corollaries appearing in this subsection before Lemma 2.4 can all either be found in [4] or in [12], or are easy consequences of the results found therein.

For the tree pair P = (D,R), we can consider the common tree C = D ∩ R, which is the ﬁnite rooted subtree of T2 with each node a node of both D and R. Each leaf of C is either the root of a descending subtree of D, or the root of a descending subtree of R (in either such case, we call these descending trees components of D\R or of R\D, as the case may be), or a leaf of both D and R (in this case, we call the leaf a neutral leaf of P).

The tree pair P is called a revealing pair if it satisﬁes two conditions. The ﬁrst condition is that for each complementary component X of D\R, X has a leaf rX which, under iteration of the rule P, travels through the neutral leaves of C until it is ﬁnally mapped to the root of X (rX is unique for X, and is called the repelling leaf of X or the repeller of X). The second condition is similar; if nY is the root of a component Y of R\D, then iteration of the rule P has nY travel through the neutral leaves of C until it ﬁnally maps beneath itself to a leaf lY of Y

(the leaf ly is called the attracting leaf of Y or the attractor of Y ). By the discussion preceeding Lemma 10.2 of [4], each element in V has a revealing pair representative (and as before, this is not unique).

Let v ∈ V . An easy consequence of Proposition 10.1 of [4] is that there is a minimal nonnegative power k so that vk acts on C with no non-trivial ﬁnite orbits. Set u = vk, so that u admits no non-trivial ﬁnite orbits in its action on C. Finally, let us assume P = (D,R) is actually a revealing pair representing u.

We obtain a list of useful, obvious results, which we leave to the reader to verify. The phrase “maps to” in this following lemma is referring to the action of w on nodes of T2.

- Lemma 2.2. Suppose w ∈ V so that w admits no non-trivial ﬁnite orbits in its action on the Cantor Set C. Suppose further that the revealing pair Pw = (Dw,Rw) represents w.


- 1. Any repeller rX of a component X of Dw\Rw always maps to the root of X by the rule Pw.
- 2. The root nY of any component Y of Rw\Dw always maps to the attractor lY of Y by the rule Pw.
- 3. The map w restricted to any Cantor Set underlying a node rX or nY as above is aﬃne with slope not equal to one.
- 4. Every point in C which is ﬁxed by w and which does not underly a node rX or nY as above lies under a neutral leaf n of the pair Pw upon which w must act as the identity.


We continue our discussion with the element u constructed previously. By an application of the standard Contraction Lemma, we observe that if a leaf l of D is mapped above or below itself in T2 by the rule P, then there will be a unique ﬁxed point in the Cantor Set underlying l (if l maps above itself, consider the inverse map u−1 in order to force a contraction). Fixed points underlying repellers of D will be called repelling ﬁxed points of u, and ﬁxed points underlying attractors in components of D\R will be called attracting ﬁxed points of u.

Corollary 2.3. Under the same hypothesies as in Lemma 2.2, for each repeller rx there is a unique repelling ﬁxed point px underlying it, and for each attractor lY there is a unique attracting ﬁxed point underlying it.

The diagram below illustrates a likely tree pair for such an element u. This particular treepair indicates that the element u has one repelling ﬁxed point (under 0010) and two attracting ﬁxed points (under 10 and 11 respectively).

We call the repelling and attracting ﬁxed points under the action of u the important points of u, and denote the set of such as I(u).

Now, throughout the remainder of this paper, if we discuss the important points of an element

- w of V , it is to be understood that w does not admit ﬁnite non-trivial orbits in its action on C. In this case, given a revealing pair Q = (S,T) representing w, the Cantor Set underlying each


- root of a component of S\T represents a repelling basin for w, and the Cantor Set underlying a
- root of a component of T\S represents an attracting basin for w.


Let {Ei}ni=1 represent the components of D\R and let {Fj}mj=1 represent the components of R\D. For each i, Ei contains a repelling leaf, as deﬁned above, and all other leaves of Ei are called sources. Likewise, for each component Fj, there is an attracting leaf, as deﬁned above, and all other leaves are called sinks. For each source leaf s0, there is a path s0 = n0,n1,...,nt = sk through neutral leaves n1,...,nt−1 of C, and then visiting a sink sk, so that up will throw the Cantor Set underlying s0 = n0 onto the Cantor Set underlying np for all indices 0 ≤ p ≤ t. We call this path the source-sink chain s0 − sk for P. We can now make a bi-partite graph, whose vertices are labelled by the repelling and attracting basins, and whose edges correspond with and are labelled by source-sink chains connecting repelling basins to attracting basins. We call this graph the ﬂow graph for P. (In the presence of ﬁnite non-trivial orbits, the ﬂow graph has other information appended to it as in [1, 2]. Here, we only deﬁne the portions of the standard ﬂow graph required to support the discussion in the remainder of this note.)

For our example above, the ﬂow graph is as diagrammed.

u−flow

0001−1000

00

0000−010−110

- 10
- 11


Let X now represent a connected component of the ﬂow graph for P. We can form a set, the Cantor Set underlying X, by taking the union of the Cantor Sets underlying the attracting and repelling basins of X, and underlying the neutral leaf nodes occuring in the source-sink chain labels of the edges of X. This union is immediately independent of the revealing pair representing u, so that we will also call it a component of support of u. We will deﬁne the component support of u, denoted Supp(u), as the union of the components of support of u. We note that Supp(u) actually is the topological closure of the support of u, since it consists of the support of u together with the important points of u.

In particular, we have a useful lemma, which is easy to see if the above is understood.

- Lemma 2.4. Let p ∈ C and g, h ∈ V so that they admit no ﬁnite non-trivial orbits and with p ∈ I(g) ∩ I(h). Then, there is a node n in T2 so that

- 1. p underlies n,
- 2. Cn ⊂ Supp(g) ∩ Supp(h), and

- 3. the commutator [g,h] acts as the identity over Cn. We now give three background lemmas from [1], including their proofs for completeness.


- Lemma 2.5. Let g, h ∈ V so that they admit no ﬁnite non-trivial orbits, and so that g and h commute. We then have I(g)∩I(h) = I(g)∩Supp(h) = I(h)∩Supp(g). Proof. We show that if x ∈ I(g)∩Supp(h), then x ∈ I(h), from which the lemma immediately follows.

If x is not an important point of h, then g must have inﬁnitely many important points, since the full orbit of x under that action of h consists of important points for the functions g(h

n) = g.

- Lemma 2.6. Let g, h ∈ V so that they admit no ﬁnite non-trivial orbits, and so that g and h commute. Suppose X is a component of support for g, and Y is a component of support for h. If X ∩ Y = ∅, then X ⊂ Supp(h) and Y ⊂ Supp(g).


Proof. Suppose x ∈ X ∩Y . By Lemma 2.4, we can choose x so that x is not an important point of g or of h.

Let x− = limn→∞ xg−n and x+ = limn→∞ xgn. It is immediate that these limits exist and that x−,x+ ∈ I(g).

We further see that both x− and x+ are important points for h by applying Lemma 2.5. For example, if x+ is not in Supp(h) then there is n ∈ N with xgnh = xgn = xhgn.

Now, as X underlies a connected component C of the ﬂow graph of g, the set of important points of g in X is actually contained in the component support of h. Therefore, some neighborhood of these points in X is actually contained in the component support of h. It now follows that all of X must be contained in the component support of h, and by symmetry, all of Y must be contained in the component support of g.

The following corollary follows from Lemma 2.6.

- Corollary 2.7. Let g, h ∈ V so that they admit no ﬁnite non-trivial orbits, and so that g and


- h commute. Let Cg (Ch) be the components of support of g (h) which intersect non-trivially the components of support of h (g) non-trivially. Under these circumstances, we have


X = ∪Y∈C

Supp(g) ∩ Supp(h) = ∪X∈C

Y.

g

h

We are ﬁnally ready to prove the following lemma, which provides a fundamental tool in our later analysis.

- Lemma 2.8. Let g, h ∈ V so that they admit no ﬁnite non-trivial orbits, and so that g and h commute. Suppose X is a component of support for g, and Y is a component of support for h. If X ∩ Y = ∅, then X = Y .


Proof. Suppose g,h,X,Y as in the ﬁrst two sentences of the statement.

Let x ∈ X ∩ Y \I(g). Note that such an x exists and is not an important point for either g or h. Deﬁne x+ = limn→∞ xgn as before.

Suppose there is m ∈ N so that xhm  ∈ X.

Since x+ is an important point of h as well as g, if S is large enough, then xS = xgS will be close enough to x+ that m applications of h to xS will result in a point still in a basin of attraction of g containing x+ (recall such a basin is a Cantor Set underlying a root of a complimentary component of Rg\Dg for some representative revealing pair Pg = (Dg,Rg) for g). In particular, we see that xhmgS is not in X while xgShm ∈ X.

Our result now follows from the connectivity of the component of the ﬂow graph of g over X, the connectivity of the component of the ﬂow graph of h over Y , the fact that given any

- important point p in X ∩ Y , there is a neighborhood Np of that point which is fully contained in both X and Y , (so that all orbits in X under g which enter Np must be fully contained in Y and all orbits in Y under h which enter Np must stay in X), and the fact that every point in X or Y limits to the important points of g and h under repeated applications of g or h.

The following lemma is reminiscent of a similar result by Brin and Squier for elements of Thompson’s group F (or actually, for PLo(I)) in [5], and the proof is philosophically the same (although, the details here are slightly more complicated due to the presence of extra attractors and repellers). This lemma combines very powerfully with the Lemma 2.8.

Lemma 2.9. Suppose that g, h ∈ V so that they admit no ﬁnite non-trivial orbits. Suppose further that g and h have a common component of support X, and that the actions of g and h commute over X. Then there are non-trivial powers m and n so that gm = hn over X.

Proof. Let us suppose g is represented by a revealing pair Pg = (Dg,Rg), so that given an

- important point q of g, the phrase “the basin containing q” is well deﬁned (ie., the Cantor


Set underlying the root of the complimentary component of Dg\Rg or of Rg\Dg which has a repelling or attracting leaf as a node over q).

Fix p, an important point of both g and h in X. Since g and h are aﬃne in a neighborhood Np of p, there are non-trivial powers m and n so that gm = hn on Np. Now the element gmh−n is trivial on Np. For each x ∈ I(g)∩X where gmh−n is ﬁxed on some neighborhood of x, let Nx be such a neighborhood, and let N be the union of these neighborhoods.

We now have that N is actually a neighborhood of I(g) ∩ X = I(h) ∩ X. Otherwise, there is a pair r,a ∈ I(g) ∩ X with a an attracting ﬁxed point of g and r a repelling ﬁxed point of g, where one of {a,r} is in N and the other is not in N, and where there is a sourcesink chain from the basin Br containing r to the basin Ba containing a (this follows from the connectivity of the component of the ﬂow graph of g over X). In the case that a ∈ N, there is

- x ∈ Supp(gmh−n) ∩ Br and a positive power k so that xgk ∈ N ∩ Ba. In the case that r ∈ N, there is x ∈ Supp(gmh−n)∩Ba so that a negative power k has xgk ∈ N ∩ Br. In either of these


k

cases, Lemma 2.1 now shows that (gmh−n)g

has support where gmh−n acts as the identity, which is impossible since g commutes with g and with h.

Now again by Lemma 2.1, gmh−n cannot have any support in X. Otherwise, for any x ∈ X ∩Supp(gmh−n), there is a positive power k of g so that xgk is near to an attractor of g in X, in particular, k can be taken large enough so that xgk ∈ N. But then, (gmh−n)g

k

has support in N.

# 3 Some free products which do occur in V

In this section we prove Theorem 1.1. Our main constructive tool is the standard Ping-Pong Lemma of Fricke and Klein [6].

- 3.1 Free product recognition We give the version of the Ping-Pong Lemma essentially as it appears in [8].


- Lemma 3.1. (Ping Pong Lemma) Let G be a group acting on a set X and let H1, H2 be two subgroups of G such that |H1| ≥ 3


and |H2| ≥ 2. Suppose there exist two non-empty subsets X1 and X2 of X such that the following hold:

- X1 is not contained in X2,


- for every h1 ∈ H1, h1 = 1 we have h1(X2) ⊂ X1,
- for every h2 ∈ H2, h2 = 1 we have h2(X1) ⊂ X2,


Then the subgroup H = H1,H2 ≤ G of G generated by H1 and H2 is equal to the free product of H1 and H2:

H = H1 ∗ H2.

In order to make use the Ping-Pong Lemma, we ﬁrst deﬁne a set of subgroups of V which are easy to use as factors in free product decompositions.

- 3.2 Demonstrative groups


It is now time to deﬁne the demonstrative groups mentioned in the introduction. We will say a subgroup G ≤ V is demonstrative if and only if there is a node n ∈ T2 so that for every non-trivial g ∈ G, g admits a revealing pair representation Pg = (Dg,Rg) so that n is a neutral leaf of Pg and so that n is moved to a diﬀerent node of T2 by the action of g. We call any node p ∈ T2 which satisﬁes the properties of n in the deﬁnition of a demonstrative group G a demonstration node for G. As in the introduction, we denote the set of demonstrative subgroups of V by the symbol D.

Recall that given n a node of T2, we denote by Cn the Cantor Set underlying n. The following is an easy dynamical fact pertaining to demonstrative groups.

- Lemma 3.2. Let G ≤ V . If G is a demonstrative group then there is a node n of T2 so that for all g ∈ G,

Cng ∩ Cn = ∅.

Proof. If G is a demonstrative group, then by taking a demonstration node for G as our n we will produce the desired result, since the Cantor Set underlying any non-ﬁxed neutral leaf of a tree pair P is moved entirely oﬀ itself by the element of V represented by P.

We now show that the set of demonstrative groups is closed under some nice operations.

- Lemma 3.3. Suppose G and H are demonstrative groups, and G is ﬁnite. Then


- 1. every subgroup K ≤ H is demonstrative, and
- 2. there is a demonstrative group L with K ∼= G × H.


Proof. The ﬁrst point is immediate from the deﬁnition of a demonstrative group.

The second point requires a bit more care. Let m be a demonstration node for G. For each element g ∈ G, let Pg = (Dg,Rg) be a revealing pair for g which has m as a neutral leaf. Since G is ﬁnite, the orbit of m in T2 under the action of G is a ﬁnite collection Om of nodes of T2.

We note that Lemma 3.2 guarantees us that g1 = g2 ∈ G implies Cmg1 ∩ Cmg2 = ∅. Let n be the demonstration node for H. We will ﬁnd Hm, a copy of H, which is demonstrative

with demonstration node mn (concatenate the names of the nodes m and n in T2), where every element of Hm commutes with every element of G, so that G,Hm ∼= G × H.

We build Hm as follows. For every element h ∈ H, let Ph = (Dh,Rh) be a representative tree pair for h which has n as a neutral leaf, in accord with the deﬁnition of H being demonstrative with demonstration node n. We now build the tree pair Ph = (Dh,Rh) for h, the element of Hm which will be the image of h under the embedding sending H to Hm.

Let T be a ﬁnite binary subtree in T2 with root the root of T2, which contains every node in Om (there are inﬁnitely many such if Om does not form the set of leaves for a ﬁnite binary subtree of T2 with root the root of T2). Deﬁne Dh to be the extension of the tree T, where we append the tree Dh to each of the leaves of T in Om. Deﬁne Rh to be the extension of T we get when we append the tree Rh to each leaf of T in Om. Use the identity permutation on the leaves of T not in Om, and for a particular node l ∈ Om, use the corresponding permutation for

- h on the leaves under l in the domain and range trees Dh and Rh.


It is immediate from construction that this produces a set of elements Hm so that Hm ∼= H. The node mn is demonstrative for Hm. It is also demonstrative for G. Let A be a tree which

has n as a node. Now, for each element g of G, simply append A to every leaf in the ﬁnite cycle of neutral leaves containing m for the tree pair Pg, to make a new revealing tree pair for g which now has the node mn as a neutral leaf (extending the permutation in the obvious fashion).

Since Hm acts the same way under every image of m under the action of G, we see that the elements of G and the elements of Hm commute.

Remark 3.4. We note that from the proof above that if G is a ﬁnite demonstrative group with demonstration node m and H is a demonstrative group with demonstration node n, then

- 1. when passing to a subgroup K ≤ G, we can still retain m as a demonstration node for K, and
- 2. one can use the node mn as the demonstration node of the demonstrative direct product representative of G × H.


- Lemma 3.5. There are demonstrative embeddings of


- 1. Q/Z in V ,
- 2. every non-trivial cyclic group in V , and
- 3. every ﬁnite group in V .


In all of these cases, we can ﬁnd demonstrative embeddings with demonstration node “0”.

Proof. The embedding of Q/Z in V as given in Proposition 5.6 of [3] is demonstrative. In Figure 2 of that article, either of the quarters “01” and “11” can serve as demonstration nodes for the embedded image of Q/Z in V . More generally, the node for “J2,1” given in the embedding described in that article (which node is chosen by the reader), can serve as the demonstration node for that embedding. We note that we can conjugate any choice of any such embedding of Q/Z in V by an element θ of V which sends the node chosen for J2,1 to the node “0”. Our new embedding will have the node “0” as a demonstration node.

It is quite easy to ﬁnd demonstrative embeddings of non-trivial cyclic groups in V ; the element g given by the revealing pair in the diagram below generates an inﬁnite cyclic group with demonstration node “0”.

D R

g g

P

g

1 3

4 2 2 3 1 4

We now show that for any ﬁxed positive natural number n, the symmetric group on n letters Sn has a demonstrative representation with demonstration node “0”.

Let T be a binary tree with n! leaves, which includes “0” as a leaf, with a secondary labeling on leaves using the elements of Sn in some order (with the node “0” being labelled with the identity element). Represent each element α of Sn by the tree pair (T,T), and use the permutation which sends the node labelled m to the node labelled with the group element m · α. It is immediate that this is a faithful representation of Sn, and that every node is moved by every

non-trivial element of Sn. In particular, the node “0” labelled by the identity element in our initial labelling of T works as well as any other as our demonstration node.

Passing to a subgroup of a demonstrative group G with demonstration node m produces a demonstrative group with demonstration node m by Lemma 3.3 and Remark 3.4, so every ﬁnite group has a demonstrative representation with node “0” as a demonstration node.

In fact, by essentially the argument given above for the case of Q/Z, if we have a demonstrative group G, there is a conjugate version G of G with demonstration node “0”, we therefore have the following lemma.

- Lemma 3.6. Suppose G is a demonstrative subgroup of V . There is an isomorphic copy G0 of G with demonstration node “0”, and another isomorphic copy G1 of G with demonstration node “1”.


The following is an immediate consequence of Lemma 3.3, Lemma 3.5, the deﬁnition of the demonstrative groups, and the deﬁnition of the class of groups A.

- Corollary 3.7. If G is a group in the class A, then there is a demonstrative group K so that G ∼= K.


We are now ready to prove our ﬁrst primary result.

Proof. (of Lemma 1.3 and therefore of Theorem 1.1): By Corollary 3.7, we need only show that given two demonstrative groups, we can ﬁnd a copy of their free product in V .

In general, this will follow easily from the Ping-Pong Lemma. We will need a separate argument for Z2 ∗ Z2.

Let G and H be non-trivial demonstrative groups, not both isomorphic with Z2. Let X1 = C1 and X2 = C0, that is, the right and left halves of the Cantor Set, respectively.

Let G0 and H1 be the copies of G and H with demonstration nodes “0” and “1”, respectively (as in Lemma 3.6).

We note that any non-trivial element of G0 takes the whole of the left half of the Cantor Set

- C0 into the right half C1. Similarly, any non-trivial element of H1 takes the whole of the right half of the Cantor Set into the left half of the Cantor Set. Therefore, by the Ping-Pong lemma, the group G0,H1 ∼= G0 ∗ H1 ∼= G ∗ H.


Now let G = g and H = h , where g and h are represented by the tree pairs Pg = (Dg,Rg) and Ph = (Dh,Rh) below. Both g and h are order two, so G ∼= Z2 ∼= H. However, direct calculation shows that gh has inﬁnite order. In particular, G,H ∼= Z2 ∗ Z2.

# 4 Non-embedding results

We now begin to prove our second primary result, Theorem 1.2.

After we develop some algebraic processes with controlled topological dynamics, an algorithmic process will demonstrate the non-embedding of Z2 ∗ Z into V .

- 4.1 Some commutators in Z2 ∗ Z


Let X be a non-empty set. Let X−1 be a set disjoint from X in bijective correspondence with X. If τ : X → X−1 is the bijection, for each a ∈ X, denote by a−1 the element τa. If z ∈ X−1, denote by z−1 the element τ−1(z). We will call X the alphabet, and for any element a ∈ (X ∪ X−1), we will call a a letter. We will call any ﬁnite string of letters a word in X. If w = w1w2 ···wk is a word in X, then we will denote by w−1 the word wk−1wk−−11 ···w1−1. For any integer n, deﬁne the expression wn as n successive occurrences of the word w if n ≥ 0, and −n successive occurrences of the word w−1 if n &lt; 0.

Now let a, b, and c be words in X. We will say that a word w in X is an (a,b,c)-commutator if there are minimal integers n &gt; 0, xi, yi, and zi with |xi| + |yi| = 0 and zi = 0 for all indices 1 ≤ i ≤ n, so that

by

w = [ax

1

1

...]z

]z

]z

,cz

by

,[ax

by

,...[ax

by

,[ax

].

n−2

n−1

n

n

n

n−1

n−1

1

2

2

Note that in this paper, the commutator bracket [u,v] will always represent the expression u−1v−1uv, as before for general elements of V .

The following is immediate from the deﬁnition of an (a,b,c)-commutator.

- Lemma 4.1. Suppose X is an alphabet with a, b, and c words in X, and let t be an (a,b,c)commutator. If w is an (a,b,t)-commutator, then w is an (a,b,c)-commutator.


In the next lemma, we abuse notation by treating words in the alphabet {a,b,c} as elements of the group Z2∗Z given by the presentation a,b,c | [a,b] (recall that by our deﬁnition, words in an alphabet also include “inverse” letters). Given words w1, w2, ...,wj, in the alphabet {a,b,c}, we denote by w1,w2,...,wj the subgroup of Z2 ∗ Z generated by the elements represented by these words. Henceforth, we will freely confuse words in an alphabet with group elements when it seems unlikely to cause confusion.

- Lemma 4.2. Let i, j, and k be integers, and deﬁne t = [aibj,ck]. If |i| + |j| = 0 and k = 0, then a,b,d factors as a,b ∗ d ∼= Z2 ∗ Z.


Proof. Let

w = A0T0A1T1 ...AnTn

where Ap ∈ a,b and Tp ∈ t for all valid indices p, where Xp = 1 for X ∈ {A,T} except possibly for A0 or Tn, and where if n = 0, one of A0, T0 is non-trivial in a,b and t respectively. We say w is given in form (*).

We will have our lemma if we can show that w does not represent a trivial element in Z2∗Z. We proceed by induction on n. We will use the phrase resultant form for any expression

written as m

cz

by

ax

p

p

p

p=0

where m is an integer with 0 ≤ m, |xp| + |yp| = 0 if p &gt; 0, and where zp = 0 if p &lt; m. We note that in all such forms, the resulting expression cannot represent the trivial element in Z2 ∗ Z unless m = x0 = y0 = z0 = 0.

We shall prove our result by showing that if w is given as in form (*), where we further have

that Tn = 1, then w will have resultant expression ending with one of the two forms (**) below c−kafibfjck c−ka−fib−fjckaibj

(where in both forms f is a positive integer). In both cases w cannot be trivial in Z2 ∗ Z.

The more general result then follows; elements of the form axby are not trivial in Z2 ∗ Z if |x| + |y| = 0, and any element of Z2 ∗ Z with a resultant expression ending with either of the forms in (**) cannot be made trivial by a postmultiplication by a string axby for integer values of x and y.

We now begin our induction.

- 1. Suppose w = A0T0.

In this base case, if A0 is trivial, the resultant form is tz for some z = 0. This expression ends with one of the two forms in the list (**) (the resultant form depends on the sign of z). In similar fashion, if both A0 and T0 are not trivial in a,b and t respectively, we then have

w = A0T0 = axbytz = axby(a−ib−jc−kaibjck)z

If z &lt; 0, this word admits no simple cancellations in the group Z2∗Z, and is thus eﬀectively in the resultant non-trivial form in Z2 ∗Z already (formally, we will need to re-arrange the orders of some a’s and b’s after expanding the negative power z). In any case, the word will end in the form c−ka−ib−jckaibj, which is in the bottom form of (**).

If z &gt; 0, then w simpliﬁes as w = ax−iby−jc−kaibjck(a−ib−jc−kaibjck)z−1

which again is a non-trivial resultant form in Z2 ∗ Z, even if the leading ax−i and by−j terms are trivial. In particular, this word ends in the top form of (**).

- 2. Suppose now that n is some positive integer and we know by induction that for any


expression of the form

m

Apts

p

p=0

(where n &gt; m ≥ 0, Ap = 1 for all p &gt; 0, and sp = 0 for all p) the resultant form of our word ends in one of the two forms in (**). We now show that w has resultant form in the list (**). To begin, we note that w can be expressed as

w = rAnts

,

n

where r is expressed in resultant form and ends in one of the two forms in (**) (by our induction hypothesis), where sn = 0, and where An is not trivial in a,b . There are now two cases in our analysis, each of which splits into two further subcases.

- 2.(a) Suppose r ends with the form c−kafibfjck where f &gt; 0, |i| + |j| = 0, and k = 0. If sn &lt; 0 we obtain the following


w = ...c−kafibfjck · An · c−ka−ib−jckaibj · ... · c−ka−ib−jckaibj

where there are −sn copies of c−ka−ib−jckaibj at the end of this expression. In this case there is aboslutely no internal cancelling, and the expression as written above is in resultant form (recall, An is not trivial in a,b ). This expression is in the bottom form of (**).

If sn &gt; 0 we obtain w = ...c−kafibfjckAn · a−ib−jc−kaibjck · ... · a−ib−jc−kaibjck

which either fails to cancel the An expression with a−ib−j, in which case we obtain the top form of (**), or which has An cancel with a−ib−j, in which case the bold substring above cancels so that we obtain the form

w = ...c−kafibfj · aibjck · ... · a−ib−jc−kaibjck = ...c−ka(f+1)ib(f+1)jck · a−ib−jc−kaibjck · ... · a−ib−jc−kaibjck

in which case we again obtain the top form of (**), even in the case where sn = 1.

- 2.(b) Suppose instead that r ends in the form c−ka−fib−fjckaibj where f &gt; 0, |i|+|j| = 0, and k = 0. If sn &lt; 0 we obtain


w = ...c−ka−fib−fjckaibj · An · c−ka−ib−jckaibj · ... · c−ka−ib−jckaibj.

In the above there are −sn total occurrences of c−ka−ib−jckaibj at the end of the expression.

If aibj · An is trivial in a,b , then the expression reduces to the resultant form

w = ...c−ka−(f+1)ib−(f+1)jckaibj · ... · c−ka−ib−jckaibj which is in the lower form from (**), even when sn = −1. If aibj · An is not trivial in

a,b , then there is less reduction, and again we obtain an expression in the lower form from (**). If sn &gt; 0 we obtain

w = ...c−ka−fib−fjckaibj · An · a−ib−jc−kaibjck · ... · a−ib−jc−kaibjck.

In this expression there are sn copies of the subexpression a−ib−jc−kaibjck at the end. The bold subexpression aibj ·An·a−ib−j resolves to An, which is non-trivial, and there can be no further reductions, so that we have a form where no ‘c’ sub-expressions can cancel, and we obtain an expression in the upper form of (**).

Thus, in all cases, our expression for w ends in one of the forms (**).

The following follows from the previous two lemmas via a simple induction argument.

- Lemma 4.3. Let Z2 ∗ Z be presented as a,b,c|[a,b] . If t is an (a,b,c)-commutator, then a,b,t factors as a,b ∗ t ∼= Z2 ∗ Z.


## 4.2 Z2 ∗ Z cannot embed in V

We now create an algorithm, whose net eﬀect will be to show that Z2 ∗ Z does not embed into V . We do this by taking a supposed embedding, and through a process of “improvements,” we show that our embedded group actually admits torsion elements.

Throughout the remainder of the paper, we will assume G = a,b,c | [a,b] ∼= Z2 ∗ Z, and that φ : G → V is an embedding. Deﬁne α = aφ, β = bφ, and γ = cφ.

Each subsubsection which follows carries out an algebraic selection of a subgroup of φ(G) which must still be isomorphic to Z2∗Z for various reasons. The reader should imagine we have improved our initial selection of φ at such times, so that we always enter the next subsubsection with well deﬁned versions of α, β, and γ. In each case, the selection will be motivated by “improving” the dynamics of the interactions of α, β, and γ. The reader will need to note how these dynamics are improving as we progress through the process.

- 4.2.1 Improve α,β,γ so it acts without non-trivial ﬁnite periodic orbits


Our ﬁrst step is use Proposition 10.1 of [4] to pass to powers of α, β, and γ so that none of the resulting elements admit non-trivial ﬁnite orbits. In this subsubsection we will also develop some notation for various sets and quantities which will be important in the remainder.

By Lemma 2.8 we see that α and β have various components of support, some of which may be common to both elements. Each of the remaining components of support of α or β will be disjoint from the support of β or α, respectively. In particular, we can give name to these sets as follows. Let {Ai}ri=1 represent the components of support of α which are disjoint from

the components of support of β. Let {Bj}sj=1 represent the components of support of β which are disjoint from the components of support of α. Finally, let {Ck}tk=1 represent the common components of support of α and β.

For each component of support Ck, ﬁx non-trivial integers mk and nk so that αm

βn

has trivial action over Ck. These integers exist by Corollary 2.9.

k

k

- 4.2.2 Modify γ so that I(γ) ∩ (I(α) ∪ I(β)) = ∅


In this subsubsection we improve φ in stages. We repeatedly replace γ with (α,β,γ)-commutators. Our goal is to arrange the components of support of the ﬁnal version of γ so that the set of important points of γ is disjoint from the sets of important points of both α and β. The resulting group α,β,γ must still factor as α,β ∗ γ ∼= Z2 ∗ Z by Lemma 4.3.

Let S = I(γ) ∩ (I(α) ∪ I(β)). If S is non-empty, then deﬁne the (α,β,γ)-commutator θ := [αβ,γ].

Otherwise, we already have the goal of the subsubsection and we can pass to the next subsubsection without modifying γ.

If x ∈ S, then either x is an important point of αβ, or αβ acts as the identity in a neighborhood of x (α and β may act as local inverses in a neighborhood of x). In either case, θ will act as the identity in a neighborhood of x (either by invoking Lemma 2.4, or simply, if αβ acts trivially near x, then the commutator resolves as γ−1γ in a neighborhood of x).

Improve γ by replacing it with θ. We now should mention a useful lemma.

- Lemma 4.4. If y is an important point of α or β, and γ acts as the identity in some neighborhood My of y, then any (α,β,γ)-commutator τ will act as the identity in some neighborhood Ny of y.


Proof. We show that if p, q are integers with |p|+|q| &gt; 0, z = 0 is an integer, and τ = [αpβq,γz], then y has a neighborhood Ny so that τ acts as the identity on Ny. The general lemma then follows by an easy induction.

Let p, q, z and τ as in the previous paragraph. We have τ = (γ−1)α

pβq · γ.

In particular, the support of τ is contained in the union Supp(γ)∪ Supp(γ)αpβq. Let My be a neighborhood of y disjoint from the action of γ, and let m be the node of T2 corresponding to My. Pass deeply into T2 beneath the node m to ﬁnd a node n which has y underlying n, and so that αpβq acts aﬃnely over the Cantor Set Ny underlying n, and so that Nyα−pβ−q ⊂ My. It is immediate that such a node n exists. As Supp(γ) lies outside of My, the action of αpβq cannot throw the support of γ into Ny.

If our new γ has new important points in common with the important points of α or the important points of β, then return to the beginning of this subsubsection, observing that by the lemma we have just proven, any further versions of γ that we create will act as the identity in a neighborhood of the set S which we deﬁned in the beginning of this section.

This process must stop, since the important points of α and β are ﬁnite in number. The ﬁnal version γ that we have created has no important points in common with the important points of α or the important points of β.

Proceed to the next subsubsection.

- 4.2.3 Improve γ so that Supp(γ) ∩ (I(α) ∪ I(β)) = ∅

This process requires a bit more care.

We may suppose immediately that I(γ) ∩ (I(α) ∪ I(β)) = ∅, or we could not have entered this subsubsection in our algorithm.

If Supp(γ) does not contain any of the important points of α or β, then proceed to the next subsubsection, otherwise continue in this subsection.

Suppose x is an important point of α or β which is in the support of γ. We must carefully

consider two cases, depending on the dynamics of α near y = xγ−1. In the ﬁrst case, y is disjoint from the support of α. In this case, deﬁne θ = [α,γ] = α−1γ−1αγ. We observe the following.

xθ = xα · γ−1αγ = xγ−1αγ = yαγ = yγ = x

So x is ﬁxed by θ. If x is an important point of α, then unless y is also an important point of α, x will be an important point of θ as well; the initial invocation of α−1 acts as an aﬃne map ﬁxing x with slope not equal to one in a neighborhood of x, while the latter invocation of α acts as the identity near y. If y is an important point of α as well, then x will be an important point for θ only if the slope of α in small neighborhoods of x is not the same as the slope of α in small neighbrohoods of y (otherwise, θ will act as the identity in some neighborhood of x).

If x is not an important point of α, then x is an important point of β which must be disjoint from the component support of α. In this case, α acts as the identity in a neighborhood of x. Therefore, θ will either have x as an important point (if y is an important point of α) or act as the identity in a neighborhood of x.

Suppose instead that y is not disjoint from the support of α. Then either y is in a common component of support Ck of α and β, or y is in a component of support Ai for α for some index i. In the ﬁrst case we can use Corollary 2.9 to ﬁnd p, q non-trivial integers so that αpβq acts trivially over Ck, while in the second case, take p = 0 and q = 1, so that again αpβq is trivial over Ai. In either case, deﬁne θ = [αpβq,γ], and θ will have x as an important point if x is an important point of αpβq, as in the previous discussion, or θ will act trivially in a neighborhood of x.

Now replace γ by θ. If γ has any important points in common with the important points of α or β, return to the previous subsubsection. Otherwise, if there are any further important points of α or β in the support of γ, then return to the beginning of this subsubsection. Finally, if none of the important points of α or β are in the component support of γ, we can proceed to the next subsubsection.

Note that if we had Supp(γ) ∩ (I(α) ∪ I(β)) = ∅ at the beginning of this subsubsection, then the cardinality of that intersection is reduced by at least one by the process here (no new points of I(α) ∪ I(β) enter the support of γ under this process by Lemma 4.4). Further, again by Lemma 4.4, this subsubsection will only force the algorithm to return to the previous subsubsection a ﬁnite number of times, and the cardinality of Supp(γ) ∩ (I(α) ∪ I(β)) does not increase when we apply the process of the previous section. Therefore, the algorithm given to this point eventually passes to the next subsubsection, and at that time none of the important points of α or of β are in the component support of γ.

- 4.2.4 Finding torsion where none can exist


We can now assume that there is a neighborhood of the important points of α and β so that γ acts trivially over this neighborhood.

In this section, we ﬁnd an element in α,β,γ , which is the φ-image of a non-trivial element of Z2∗Z, but where orbit dynamics show that the image element must actually either be trivial, or torsion with order two, three, or six. Thus, φ cannot actually embed Z2 ∗ Z into V .

We ﬁrst note the eﬀects of conjugating γ by powers of α and β, assuming the details of our current dynamical situation with respect to important points and supports.

- Lemma 4.5. Suppose δ, ǫ, and θ are elements in V with the properties that


- 1. δ and ǫ commute,
- 2. none of δ, ǫ or θ admit non-trivial ﬁnite orbits in their action on the Cantor Set,
- 3. the support of θ is disjoint from a neighborhood of the important points of δ and ǫ.


There are inﬁnitely many pairs of non-zero integers x and y so that Supp(θδ

xǫy) ∩ Supp(θ) ∩ (Supp(δ) ∪ Supp(ǫ)) = ∅. Proof. The lemma follows immediately from the observation that there are non-zero integers

- i and j so that δiǫj is non-trivial over every component of common support of δ and ǫ (since there are only ﬁnitely many such components), and thus over every component of support of δ and ǫ. Now for large enough integers n, setting x = ni and y = nj produces integers so that δxǫy throws the support of θ entirely oﬀ of itself within the supports of δ and ǫ (the resulting support within the support of δ and ǫ will be near to the important points of δ and ǫ).


Thus we may use conjugation of γ by powers of α and β to ﬁnd non-trivial elements in α,β,γ whose actions within the supports of α and β are disjoint from the action of γ.

Let x and y be the integers guaranteed by Lemma 4.5, where α plays the role of δ, β plays the role of β, and γ plays the role of θ. Deﬁne ω = [γ,γα

xby] is not trivial in Z2 ∗ Z.

xβy], noting in passing that [c,ca

Note that the component support of ω is contained in the set Γ = Supp(γ) ∪ Supp(γαxβy). One can now demonstrate by direct calculation that every x ∈ Γ must travel, under the action of ω , along an orbit of length either one, two, or three. This implies that the order of ω is one, two, three, or six, which contradicts the fact that ω is a non-trivial element in a torsion free group. In particular, there can be no embedding of Z2 ∗ Z in V .

The remainder of this subsubsection veriﬁes the calculation mentioned in the previous paragraph. The discussion is highly technical. We ﬁrst carefully deﬁne ﬁfteen disjoint subsets of the potential support of ω. Then, we analyze the ﬂow of points in these sets under the action of

ω .

To assist the reader in tracking this process, the following schematic provides an informal guide to the arrangements of the ﬁfteen sets in the context of the actions of γ, θ, and αxβy.

Uc

1

2

PSfrag replacements

Mc

Ug

Ut

Mg Mt

1

1 1 1

2

2 2 2

Vg

Vt

Mc

αxβy

1

2

Vc

Deﬁning sets and notation: To simplfy notation, set θ = γα

xβy. Set I = I(γ) ∪ I(θ).

While the important points of γ and θ cannot be important points of ω, the dynamical analysis of the action of ω is greatly assisted by paying careful attention to a neighborhood of the points in I.

The set I decomposes as a disjoint union of six sets, some of which might be empty. I = Rc ∪ Rg ∪ Rt ∪ Ac ∪ Ag ∪ At

Here, Rc is the set of repelling ﬁxed points of γ and θ which lie outside of the support of αxβy. We note in passing that this is the same set for both γ and θ (subscript c denotes the word “common”).

Similarly, Ac is the set of attracting ﬁxed points of γ and θ which lie outside the support of αxβy.

The sets Rg and Ag are respectively the sets of repelling and attracting ﬁxed points of γ which happen to lie in the support of αxβy.

The sets Rt and At are respectively the sets of repelling and attracting ﬁxed points of θ which lie in the support of αxβy. One sees immediately that Rt = Rgαxβy and At = Rtαxβy.

⊂ Supp(γ) and so that Cn

For each x ∈ Rc, let nx denote a node of T2 so that x ∈ Cn

x

∩ Supp(αxβy) = ∅. Similarly, for each y ∈ Ac, let nˆy denote a node of T2 so that y ∈ Cn

⊂ Supp(γ) and so that Cn

y

x

∩ Supp(αxβy) = ∅. For each x ∈ Rg, let nx denote a node of T2 so that x ∈ Cn

y

⊂ Supp(γ) and so that Cn

x

- x

∩ Supp(αxβy) = Cn

x

. Similarly, for each y ∈ Ag, let nˆy denote a node of T2 so that

- y ∈ Cnˆ


∩ Supp(αxβy) = Cnˆ

⊂ Supp(γ) and so that Cnˆ

. For each x ∈ Rt, let nx denote a node of T2 so that x ∈ Cn

y

y

y

⊂ Supp(θ) and so that Cn

x

- x

∩ Supp(αxβy) = Cn

x

. Similarly, for each y ∈ At, let nˆy denote a node of T2 so that

- y ∈ Cnˆ


∩ Supp(αxβy) = Cnˆ

⊂ Supp(θ) and so that Cnˆ

.

y

y

y

All of the nodes nx and nˆy chosen above can be chosen in such a fashion as to have all of the various properties mentioned above, as well as the further property that given any distinct pair of nodes, the underlying Cantor Sets of the nodes are disjoint. We assume that the nodes have been chosen in such a fashion. The reader may verify that such choices can be made.

Let R = Rc ∪ Rg ∪ Rt, and let A = Ac ∪ Ag ∪ At, and set Nr = ∪x∈RCn

- x

Na = ∪y∈ACnˆ

- y


.

The set Nr is a neighborhood of the repelling ﬁxed points of γ and θ, which we will use often in our calculations below. A modiﬁed version of Na will play the role of a similar neighborhood around the attractors.

There is an integer K &gt; 0 so that NrγK ∪ NrθK ∪ Na = Supp(γ) ∪ Supp(θ). Replace γ by γK, and redeﬁne θ as γα

xβy using the new γ. We now have

Nrγ ∪ Nrθ ∪ Na = Supp(γ) ∪ Supp(θ). For each x ∈ R, set Ux = Cn

\(Nrγ ∪ Nrθ). Given x ∈ Rc, Rg, or Rt respectively, we may denote Ux by Uxc, Uxg, or Uxt for clarity. Similarly, given y ∈ Ac, Ag, or At, we may denote Vy by Vyc, Vyg, or Vyt respectively.

. For each y ∈ A, set Vy = Cnˆ

y

x

Set Na = ∪y∈AVy. This is a generalized neighborhood of the attracting ﬁxed points of γ and θ lying entirely in the supports of γ and θ.

Denote by M the set (Supp(γ)∪Supp(θ))\(Nr∪Na). This is the set of potential support of ω away from the neighborhoods of the attracting and repelling ﬁxed points of γ and θ. (The set M

is the “middle” of the potential support of ω.) The set M decomposes as a disjoint union of sets Mc = M\Supp(αxβy), Mg = M ∩Supp(γ)∩Supp(αxβy), and Mt = M ∩Supp(θ)∩Supp(αxβy).

We now use M to further decompose the sets Ux and Vy for x ∈ R and y ∈ A. Given x ∈ Ux set

Ux,1 = {x ∈ Ux | xγ ∈ M or xθ ∈ M}

and set Ux,2 = Ux\Ux,1. (At least two applications of γ or θ are required for a point in Ux,2 to leave Ux.) Extend this notation in the obvious fashion so that Ux,ic , Ux,ig , and Ux,it are well deﬁned for i = 1 or i = 2. We will not need larger values of i (i loosely represents minimal “escape time” from Ux under the actions of γ or θ) for the analysis to follow.

Finally, and in similar fashion, given y ∈ R, deﬁne Vy,1 = Vy ∩ (Mθ ∪ Mγ)

and set Vy,2 = Vy\Vy,1. Extend this notation in like fashion so that the sets Vy,ic , Vy,ig , and Vy,it are well deﬁned for indices i = 1 and i = 2.

We have now deﬁned the ﬁfteen types of (pairwise disjoint) subsets of the potential support of ω which we will require in our analysis of the action of ω on C. In particular, these are Ux,ic , Ux,ig , Ux,it , Vx,ic , Vx,ig , Vx,it , Mc, Mg, and Mt, where i = 1 or i = 2.

Analysis of dynamics: We are now ready to prove the following lemma. Lemma 4.6. The element ω deﬁned above has order 1, 2, 3 or 6.

Proof. The support of ω is contained in the union of the support of γ and the support of θ. In particular, we need to trace the orbits of the points in each of the ﬁfteen sets deﬁned in the paragraph just before the “Analysis of dynamics” header.

That eﬀort is simpliﬁed by the fact that the action of ω in many of those sets is trivial (as one might expect, given that ω is a commutator).

We perform the orbit calculations for some of the sets before conﬁrming the statement in the last paragraph, in order to acquaint the reader with a method of orbit calculation.

In the diagram below, if there are several arrows leaving a node, this represents the fact that a point may move to distinct locations depending on further subdivisions within the ﬁfteen sets. It often occurs that a previous choice at a branch makes later choices invalid. In our ﬁrst calculation, we will draw such invalid possibilities with a “dotted” arrow. Arrows are sometimes decorated with strings to help explain the dynamics.

If x ∈ R, in the diagrams below, we will drop the occurrence of x from the names of the

repulsive sets Ux,c 1, Ux,c 2, Ux,g 1, Ux,g 2, Ux,t 1, and Ux,t 1, writing instead names such as U1c. We will treat the attractive V sets in similar fashion. This should lead to no confusion.

The reader may be assisted in following the calculations below by recalling that Mt =

Mgαxβy, U∗t = U∗gαxβy, V∗t = V∗gαxβy, and that these sets are “parallel” in some sense due to the relationship O(p,θ) = O(p,γ)αxβy for p ∈ C. The reader should also observe that

and γ−1|Uc

= θ−1|Uc

γ|Vc

= θ|V c

for ∗ = 1 or ∗ = 2. We now begin to trace orbits.

∗

∗

∗

∗

Assume x0 ∈ Mc.

−1

x0 ∈ Mc γ

−1

x2 ∈ U2c γ x1 θ

x1 ∈ U1c θ

x0

θ

γ−1

Mt

= x3 γ x0 θ

−1

x3 ∈ U1g θ

- x4 ∈ V1t
- x5 ∈ V1c


θ

=γ

−1

−1

x0 γ

x4 γ

= x4 θ

x6 ∈ V1g =θ x6

γ

V1c

−1

−1

x5 γ

x7 ∈ U1t =γ x7 θ x0

x0 θ

γ−1

Mg

−1

x8 ∈ U1t =γ x8 θ x0

x6 γ

−1

x0 θ

In this example, each diagram component represents the possibilities of one application of ω. Under the action of ω , the point x0 had potential orbits of length one ({x0}), of length two ({x0,x5}), and of length three ({x0,x4,x6}).

We now free the symbols xi used in the above calculation, so that we can enter into similar calculations below with diﬀerent values for the xi. Whenever we are about to trace the orbits of one of the ﬁfteen sets, we will assume the variables xi are unbound and available.

In each of the calculations below, we will no longer draw explicit “dotted arrows” for potential branches which cannot actually occur given previous information within the calculation.

Suppose x0 ∈ Mt.

−1

−1

x0 ∈ Mt γ

= x0 θ

- x1 ∈ U1t =γ x1 θ x0

- x2 ∈ U1c γ x3 ∈ Mg =θ x3


θ−1

−1

x3 γ

x3 ∈ U2c γ x2 θ x0

−1

x2 θ

We thus see that the orbits of points in Mt are either trivial or of length two under the action of ω .

Suppose now that x0 ∈ Mg.

−1

x0 ∈ Mg γ

γ−1

−1

= x1 γ x0 =θ x0

x1 ∈ U1g θ

x3 ∈ U2c γ x2 θ x4 ∈ Mt

−1

x2 ∈ U1c θ

−1

x4 γ

x2 γ x0 =θ x0

−1

= x4 θ

So the points in Mg also have only trivial orbits or orbits of length two under the action of ω . Armed with these previous examples the reader should now be able to check that if an initial

point p has p ∈ U#∗ , then for any valid values of the symbols # and ∗, ω ﬁxes p. For p ∈ V2∗ with ∗ not “c”, it is also easy to see that pω = p. Thus, we have seen that our lemma is supported

over the sets Mc, Mg, Mt, U1c, U2c, U1g, U2g, U1t, U2t, V2g and V2t. There remain four sets to check. Suppose now that x0 ∈ V2c.

−1

−1

- x2 ∈ Mc γ x1 θ x0

- x3 ∈ Mt =γ x3 θ x1


x0 ∈ V2c γ

x1 ∈ V1c θ

θ−1

γ−1

−1

- x5 ∈ V1c γ x4 θ x0

- x6 ∈ V2c γ x4 θ x0


x4 ∈ V2c θ

θ−1

−1

−1

x1 γ

= x7 γ x1 θ x0

x7 ∈ Mg θ

In particular, the orbits in C under the action of ω which actually intersect V2c are either trivial or of length two.

Suppose now x0 ∈ V1c.

−1

−1

- x2 ∈ Mc γ x1 θ x0

- x3 ∈ Mt =γ x3 θ x1


x0 ∈ V1c γ

x1 ∈ V1c θ

θ−1

γ−1

- x5 ∈ V1c γ x4 θ x0

- x6 ∈ V2c γ x4 θ x0


−1

x4 ∈ V2c θ

θ−1

−1

−1

= x7 γ x1 θ x0 Thus, every orbit under the action of ω which intersects V1c is either trivial or of order two.

x1 γ

x7 ∈ Mg θ

Suppose now x0 ∈ V1t.

−1

−1

x0 ∈ V1t γ

- x1 ∈ Mt =γ x1 θ x0

- x2 ∈ Mc γ x3 ∈ V1g =θ x3


= x0 θ

θ−1

−1

−1

- x4 ∈ U1t =γ x4 θ x2

- x5 ∈ U1c γ x2 θ x0


x3 γ

x2 θ

θ−1

−1

−1

x2 γ

= x6 γ x2 θ x0

x6 ∈ U1g θ

In this case, it is possible for points in V1t to be in orbits of order one, two, or three under the action of ω .

Finally, suppose x0 ∈ V1g.

−1

x0 ∈ V1g γ

−1

= x1 γ x0 =θ x0

x1 ∈ Mg θ

γ−1

−1

x2 ∈ Mc θ

θ−1

- x3 ∈ U1t =γ x3 θ x2

- x4 ∈ U1c γ x2 θ x5 = x0αxβy ∈ V1t


−1

−1

= x6 γ x2 θ x5 = x0αxβy ∈ V1t

x2 γ

x6 ∈ U1g θ

−1

−1

x5 γ

x2 γ x0 =θ x0

= x5 θ

Hence, under the action of ω , we see V1g is also a set where orbits in C which interesect V1g may be of order one, two, or three.

We have now shown that if p ∈ C, then the cardinality of O(p,ω) is one, two, or three. We conclude that the order of ω divides six.

We have therefore found a contradiction to the existence of our supposed embedding of Z2∗Z into V ; the element ω is the image of a non-trivial element of Z2 ∗ Z under an embedding, so ω must have inﬁnite order. In particular, there are no injections from Z2 ∗ Z into V .

# References

- [1] Hannah Abbot-Smith, Collin Bleak, Alison Gordon, Garrett Graham, Jacob Hughes, Francesco Matucci, and Jenya Sapir, Centralizers in R. Thompson’s group V, (2009), 1–30, in preparation.
- [2] Nathan Barker, k-simultaneous conjugacy problem in Thompson’s group v, Newcastle upon Tyne, 2009, dissertation, in preparation.
- [3] Collin Bleak, Martin Kassabov, and Francesco Matucci, Structure theorems for subgroups of homeomorphism groups, submitted (2009), 1–28. arXiv:0910.0218.
- [4] Matthew G. Brin, Higher dimensional Thompson groups, Geom. Dedicata 108 (2004), 163–192. MR MR2112673 (2005m:20008)
- [5] Matthew G. Brin and Craig C. Squier, Groups of piecewise linear homeomorphisms of the real line, Invent. Math. 79 (1985), no. 3, 485–498.
- [6] Robert Fricke and Felix Klein, Vorlesungen ¨uber die theorie der automorphen functionen, vol. 2, B. G. Teubner, Leipzig, 1912.
- [7] E´ Ghys and V. Sergiescu, Sur un groupe remarquable de diﬀe´omorphismes du cercle, Comment. Math. Helv. 62 (1987), 185–239.
- [8] de la Harpe, Topics in geometric group theory, Chicago Lectures in Mathematics, University of Chicago Press, 2000.
- [9] Graham Higman, Finitely presented inﬁnite simple groups, Department of Pure Mathematics, Department of Mathematics, I.A.S. Australian National University, Canberra, 1974, Notes on Pure Mathematics, No. 8 (1974).
- [10] D. E. Holt, S. E. Rees, C. E. Ro¨ver, and R. M. Thomas, Groups with context-free co-word problem, J. London Math. Soc. 71 (2005), no. 3, 643–657.
- [11] J. Lehnert and P. Schweitzer, The co-word problem for the Higman-Thompson group is context-free, Bull. Lond. Math. Soc. 39 (2007), no. 2, 235–241. MR MR2323454 (2008f:20064)
- [12] Olga Patricia Salazar-D´ıaz, Thompson’s group V from a dynamical viewpoint, Binghamton University, 2006, Dissertation.
- [13] Takashi Tsuboi, Group generated by half transvections, Kodai Math. J. 28 (2005), no. 3, 463–482. MR MR2194538


