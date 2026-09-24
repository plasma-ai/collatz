## Free Products in R. Thompson’s Group V

Collin Bleak Olga Salazar-D´ıaz


June 15, 2018


Abstract


We investigate free product structures in R. Thompson’s group V, primarily by studying the
topological dynamics associated with V ’s action on the Cantor Set. We show that the class of
free products which can be embedded into V includes the free product of any two finite groups,
the free product of any finite group with Q/Z, and the countable non-abelian free groups. We
also show the somewhat surprising result that Z [2] ∗ Z does not embed in V, even though V has
many embedded copies of Z [2] and has many embedded copies of free products of pairs of its
subgroups.

### 1 Introduction


We prove some results related to the subgroup structure of R. Thompson’s group V . In particular, we explore conditions on factor groups so that free products of non-trivial factors can
embed into V . Our first result shows that V contains many free products of various of the
isomorphism classes of its non-trivial subgroups. Our second theorem states that (although V
contains many free products as above and many copies of Z [2] ) the group Z [2] ∗ Z does not embed
into V . Of particular interest in this exploration is that the non-embedding result seems very
difficult to prove using algebraic methods (say, using a presentation of V ). The present authors
use topological dynamics (via the characterization of V as a group of homeomorphisms of the
Cantor Set C) to attain these results.

Let FPV denote the class of groups which


1. admit decompositions as free products of pairs of non-trivial subgroups, and


2. embed into V .


Also, let A denote the smallest class of groups so that


1. A contains all finite groups,


2. Z ∈A,


3. Q/Z ∈A, and


4. A is closed under


(a) isomorphism,
(b) passing to subgroup, and

(c) taking the direct product of any finite member with any member.


We now state our main results.


Theorem 1.1. If K1, K2 ∈A are non-trivial groups, then the group K1 ∗ K2 ∈FPV.


Some previously observed consequences of the above theorem are firstly, that V contains
embedded copies of all of the countable non-abelian free groups (an obvious fact), and secondly,
that V contains embedded copies of PSL(2, Z) [∼] = Z2 ∗ Z3 (T ≤ V, and recall that T is C [0]


conjugate to the group of PSL(2,Z) homeomorphisms of RP [1] with rational breaks in slope (see

[7, 13])).

On the other hand, the following theorem shows that while free products of groups in the
isomorphism classes of V ’s subgroups are often available in V, one cannot choose these subgroups
indiscriminately.


Theorem 1.2. The group Z [2] ∗ Z does not embed in FPV.


The original motivation for the work in this paper sprang from the question “Does Z [2] ∗ Z
embed in Thompson’s group V ?”, which was asked of the first author by Mark Sapir. Some
context is given below.

The team of Holt, R¨over, Rees and Thomas introduce and analyze the class of groups which
have context free co-word problem in [10]. They show this class of groups is nice in various
ways. For instance, it is closed under direct products, standard restricted wreath products
where the top group is in the subclass of groups with context-free word problem, passing to
finitely generated subgroups, and passing to finite index overgroups. They further conjecture
that the class is not closed under free product, and currently, one of the lead candidates for
proving this conjecture is (Z [2] ) ∗ Z.

In the paper [11], Lehnert and Schweitzer show that R. Thompson’s group V is a CFC group.
In particular, if Z [2] ∗ Z embeds in V, then it too would be a CFC group.

Thus, our chief result, in terms of this thread of the development of the theory of CFC
groups, simply says that Z [2] ∗ Z remains a reasonable candidate for proving the conjecture that
the class of CFC groups is not closed under free product.

There is another non-embedding result for V which is of interest in this context. Higman
in [9] uses his semi-normal forms to study the dynamics of automorphism groups Gn,r acting
on specific algebras (where n ≥ 2 and r are positive integers). Semi-normal forms can help
detect infinite orbits under these actions, and other nice properties of elements of the groups
Gn,r. In any case, V = G2,1 in Higman’s notation, and Higman shows in [9], using semi-normal
forms, that GL(3, Z) does not embed into Gn,r for any indices n and r. (Brin’s revealing
pair technology has many significant parallels with Higman’s semi-normal forms, though it was
developed independently.)

There is a technical dynamical property (∗) for subgroups of V, and a set D of subgroups
of V which satisfy (∗), which we call the demonstrative groups. These groups are easy to find
as factor subgroups of free product subgroups in V ; property (∗) is useful when attempting to
build Ping-Pong constructions (we will briefly discuss Fricke and Klein’s classical “Ping-Pong
Lemma” in the next section).

While we do not know that every group isomorphic to a group in D can be found in A, it is
not too hard to show that every group in A can embed in V as a group in D. Thus, Theorem
1.1 is actually a corollary of the following lemma.


Lemma 1.3. If K1, K2 ∈D are non-trivial groups then K1 ∗ K2 ∈FPV.


One reasonable place to try to extend the class A is to replace property (4.c) with closure
under the general extension of a finite member by any member, creating a class B. In this case
B would contain all of the virtually cyclic groups. It may be easy to prove that D contains
isomorphic copies of the virtually cyclic groups; the present authors have made no efforts in
that direction.

We state the following questions.


Question 1. Is it true that if G and H are non-trivial subgroups of V, with | G |≥ 3 and
⟨G, H⟩ [∼] = G ∗ H in V, then there are distinct non-empty sets PG and PH in C so that for any
non-trivial elements g ∈ G and h ∈ H we have PH g ⊂ PG and PGh ⊂ PH ?


Colloquially, must every free product of groups in V arise from a Ping-Pong in V ?
Let CFPV be the smallest class of groups which contains B and which is closed under


1. isomorphism,


2. passing to subgroups,


2


3. extending any finite member by any member, and


4. taking free products of any two of its members.


Question 2. Does FPV = CFPV?


On one final note, we should like to mention the Java software package which Roman Kogan
of SUNY Stony Brook wrote at the NSF funded Cornell Summer 2008 Mathematics Research
Experience for Undergraduates. His software provides a convenient interface for calculating and
storing products, inverses, and conjugation in the higher dimensional Thompson groups nV
created by Brin in [4] (and thus, in the R. Thompson groups F < T < V as well). While we
did not use the software to prove anything in this paper, we often used it during exploration to
verify that our initial constructions worked as intended.

The authors would like to thank Daniel Farley for his participation in early phases of this
project. The first author would also like to thank Mark Sapir for interesting discussions with
regards to the family of R. Thompson groups. This note arose as a consequence of one such
discussion.

### 2 Basic tools


In this section, we define the terminology of the paper, and state some easy or known facts that
will be useful for us in our arguments.


2.1 The Cantor Set


We define language and notation describing the Cantor Set, and various aspects and subsets
thereof.

We let T2 represent the infinite binary tree. We label the nodes of T2 by finite binary strings
in the usual fashion (thus, the node labelled 1101 corresponds to the node found by starting at
the root of T2, and travelling down to the right child twice, then to the left child, and finally
to the right child, see the diagram below). We identify the Cantor Set C with the infinite
descending paths from the root of T2, as is standard. We will say x ∈ C underlies a node n of
T2 if n is a node of T2 and the path for x passes through n. We will call the set of such points
the Cantor Set underlying n, and denote this set by Cn.

By way of example, the set of points in the Cantor Set underlying “1101” is given as the set
of elements of {0, 1} [N] which begin with the string “1101”. These correspond to all of the infinite
descending paths on T2 which start at the root and pass through the node “1101” labelled in
the diagram below.


Thus, for the example above, we have


C1101 = {(sn) ∈ C | (sn) = 1101s4s5s6 . . .}


3


For a finite collection S of points in C, we will specify that a neighborhood U of S is precisely
given as a finite union of the Cantor Sets underlying a finite set N of nodes of T2, where we
further require that for each point s ∈ S, there is precisely one node ns ∈N so that s underlies
the node ns. In particular, a neighborhood of point x in C will be thought of as the Cantor
Set underlying some node n of T2, where x underlies n. This specification of the usual notion
of neighborhood should cause the reader no confusion in the body of this paper. Given a set
S ⊂ C, we will call any open subset U ⊂ C containing S a general neighborhood of S. We shall
require the use of a general neighborhood only one time in this note.


2.2 R. Thompson’s group V


The group V is a specific collection of homeomorphisms of C, under the operation of composition.
Each such element u of V can be represented non-uniquely as a pair of finite binary subtrees of
T2, each with the same number n of leaves, together with an element σ ∈ Σn, the permutation
group on n letters.

We will write such a representation as u ∼ (D, R, σ), where D and R are our finite binary
trees, and σ is the permutation, as mentioned above. We will often call this simply a tree-pair,
and drop explicit mention of the permutation unless we need it in the course of events. We may
write P = (D, R) in this case, considering P to be a tree pair (with permutation) which guides
us as a rule defining the element u of V it is intended to represent. For the remainder of this
section, we will assume u and P are fixed for the purpose of discussion, and to help us define
terminology.

The rule which translates a tree-pair into a homeomorphism of the Cantor Set is as follows.
Consider D and R as subtrees of T2. For each leaf i of D (where i ∈{1, 2, . . ., n}), map the
Cantor Set underlying i in the unique orientation-preserving, bijective, affine fashion to the
Cantor Set underlying the leaf σ(i) of R. Thus D represents the domain, and R represents the
range.

Thoughout this note, we will have elements of V act on C on the right, so that if x ∈ C,
we will denote by xv the image of x under the action of v. If X ⊂ C, and v ∈ V, then we will
denote by Xv the set {xv|x ∈ X}. Following these conventions, if u is also an element of V, then
the symbols u [v] and [u, v] are defined by the equations u [v] = v [−][1] uv and [u, v] = u [−][1] v [−][1] uv =
(v [−][1] ) [u] - v = u [−][1] - u [v] .

If v ∈ V, we define Supp(v) = {x ∈ C | xv = x}. We now have the following standard lemma
from permutation group theory, which we use freely in the remainder.

Lemma 2.1. Let u, v ∈ V, then Supp(u [v] ) = Supp(u)v.



Finally, given v ∈ V and x ∈ C, we define the orbit of x under v to be the set



.




O (x, v) =



xv [k] | k ∈ Z




If this set does not have cardinality one, then we say that the orbit of x under v is non-trivial.
Other language to this effect is to be interpreted in the obvious fashion and should cause the
reader no confusion.

We note that given any v ∈ V, there is an induced “action” on “most” of the nodes of the
infinite binary tree T2, in the following sense. If we pass to any leaf l of a representative tree
pair for v, or any node m below l (lying further down some infinite descending path from the
root which passes through l), then the node l (or m) will be mapped to a node n of T2; that
is, the Cantor set underlying l (or m) will be carried affinely and bijectively to the Cantor Set
underlying n. We thus say lv = n or mv = n when we are thinking of the induced action of v
on nodes of T2. (Note, nodes above the leaves of the domain tree will very likely get “split” by
v, so that there is always a finite subset of T where this sort of induced action makes no sense.)


2.3 Revealing pairs


We will make use of Brin’s revealing pair technology (see [4]) in order to define interesting
subsets of the Cantor Set C for specific elements of V . The general argument can be given


4


without using revealing pairs, but they provide a useful context for our discussion. We will
define here everything which is required for this note. Lemmas and corollaries appearing in this
subsection before Lemma 2.4 can all either be found in [4] or in [12], or are easy consequences
of the results found therein.

For the tree pair P = (D, R), we can consider the common tree C = D ∩ R, which is the
finite rooted subtree of T2 with each node a node of both D and R. Each leaf of C is either the
root of a descending subtree of D, or the root of a descending subtree of R (in either such case,
we call these descending trees components of D\R or of R\D, as the case may be), or a leaf of
both D and R (in this case, we call the leaf a neutral leaf of P ).

The tree pair P is called a revealing pair if it satisfies two conditions. The first condition
is that for each complementary component X of D\R, X has a leaf rX which, under iteration
of the rule P, travels through the neutral leaves of C until it is finally mapped to the root of
X (rX is unique for X, and is called the repelling leaf of X or the repeller of X). The second
condition is similar; if nY is the root of a component Y of R\D, then iteration of the rule P has
nY travel through the neutral leaves of C until it finally maps beneath itself to a leaf lY of Y
(the leaf ly is called the attracting leaf of Y or the attractor of Y ). By the discussion preceeding
Lemma 10.2 of [4], each element in V has a revealing pair representative (and as before, this is
not unique).

Let v ∈ V . An easy consequence of Proposition 10.1 of [4] is that there is a minimal nonnegative power k so that v [k] acts on C with no non-trivial finite orbits. Set u = v [k], so that
u admits no non-trivial finite orbits in its action on C. Finally, let us assume P = (D, R) is
actually a revealing pair representing u.

We obtain a list of useful, obvious results, which we leave to the reader to verify. The phrase
“maps to” in this following lemma is referring to the action of w on nodes of T2.


Lemma 2.2. Suppose w ∈ V so that w admits no non-trivial finite orbits in its action on the
Cantor Set C. Suppose further that the revealing pair Pw = (Dw, Rw) represents w.


1. Any repeller rX of a component X of Dw\Rw always maps to the root of X by the rule
Pw.

2. The root nY of any component Y of Rw\Dw always maps to the attractor lY of Y by the
rule Pw.


3. The map w restricted to any Cantor Set underlying a node rX or nY as above is affine
with slope not equal to one.


4. Every point in C which is fixed by w and which does not underly a node rX or nY as above
lies under a neutral leaf n of the pair Pw upon which w must act as the identity.


We continue our discussion with the element u constructed previously.
By an application of the standard Contraction Lemma, we observe that if a leaf l of D is
mapped above or below itself in T2 by the rule P, then there will be a unique fixed point in
the Cantor Set underlying l (if l maps above itself, consider the inverse map u [−][1] in order to
force a contraction). Fixed points underlying repellers of D will be called repelling fixed points
of u, and fixed points underlying attractors in components of D\R will be called attracting fixed
points of u.


Corollary 2.3. Under the same hypothesies as in Lemma 2.2, for each repeller rx there is a
unique repelling fixed point px underlying it, and for each attractor lY there is a unique attracting
fixed point underlying it.


The diagram below illustrates a likely tree pair for such an element u. This particular treepair indicates that the element u has one repelling fixed point (under 0010) and two attracting
fixed points (under 10 and 11 respectively).


5


We call the repelling and attracting fixed points under the action of u the important points
of u, and denote the set of such as I(u).

Now, throughout the remainder of this paper, if we discuss the important points of an element
w of V, it is to be understood that w does not admit finite non-trivial orbits in its action on C.
In this case, given a revealing pair Q = (S, T ) representing w, the Cantor Set underlying each
root of a component of S\T represents a repelling basin for w, and the Cantor Set underlying a
root of a component of T \S represents an attracting basin for w.

Let {Ei} [n] i=1 [represent the] [components] [of] [D][\][R] [and] [let] [{][F][j] [}][m] j=1 [represent the] [components] [of]

R\D. For each i, Ei contains a repelling leaf, as defined above, and all other leaves of Ei are
called sources. Likewise, for each component Fj, there is an attracting leaf, as defined above, and
all other leaves are called sinks. For each source leaf s0, there is a path s0 = n0, n1, . . ., nt = sk
through neutral leaves n1, . . ., nt−1 of C, and then visiting a sink sk, so that u [p] will throw the
Cantor Set underlying s0 = n0 onto the Cantor Set underlying np for all indices 0 ≤ p ≤ t. We
call this path the source-sink chain s0 − sk for P . We can now make a bi-partite graph, whose
vertices are labelled by the repelling and attracting basins, and whose edges correspond with
and are labelled by source-sink chains connecting repelling basins to attracting basins. We call
this graph the flow graph for P . (In the presence of finite non-trivial orbits, the flow graph has
other information appended to it as in [1, 2]. Here, we only define the portions of the standard
flow graph required to support the discussion in the remainder of this note.)



Let {Ei} [n]




[n] i=1 [represent the] [components] [of] [D][\][R] [and] [let] [{][F][j] [}][m] j



For our example above, the flow graph is as diagrammed.


u−flow



10


11



00





Let X now represent a connected component of the flow graph for P . We can form a set,
the Cantor Set underlying X, by taking the union of the Cantor Sets underlying the attracting
and repelling basins of X, and underlying the neutral leaf nodes occuring in the source-sink
chain labels of the edges of X. This union is immediately independent of the revealing pair
representing u, so that we will also call it a component of support of u. We will define the
component support of u, denoted Supp(u), as the union of the components of support of u. We
note that Supp(u) actually is the topological closure of the support of u, since it consists of the
support of u together with the important points of u.

In particular, we have a useful lemma, which is easy to see if the above is understood.


6


Lemma 2.4. Let p ∈ C and g, h ∈ V so that they admit no finite non-trivial orbits and with
p ∈ I(g) ∩ I(h). Then, there is a node n in T2 so that


1. p underlies n,


2. Cn ⊂ Supp(g) ∩ Supp(h), and


3. the commutator [g, h] acts as the identity over Cn.


We now give three background lemmas from [1], including their proofs for completeness.


Lemma 2.5. Let g, h ∈ V so that they admit no finite non-trivial orbits, and so that g and h
commute. We then have I(g)∩I(h) = I(g)∩Supp(h) = I(h)∩Supp(g).


Proof. We show that if x ∈ I(g)∩Supp(h), then x ∈ I(h), from which the lemma immediately
follows.

If x is not an important point of h, then g must have infinitely many important points,
since the full orbit of x under that action of h consists of important points for the functions
g [(][h][n][)] = g.


Lemma 2.6. Let g, h ∈ V so that they admit no finite non-trivial orbits, and so that g and h
commute. Suppose X is a component of support for g, and Y is a component of support for h.
If X ∩ Y = ∅, then X ⊂ Supp(h) and Y ⊂ Supp(g).


Proof. Suppose x ∈ X ∩ Y . By Lemma 2.4, we can choose x so that x is not an important point
of g or of h.

Let x− = limn→∞ xg [−][n] and x+ = limn→∞ xg [n] . It is immediate that these limits exist and
that x−, x+ ∈ I(g).

We further see that both x− and x+ are important points for h by applying Lemma 2.5. For
example, if x+ is not in Supp(h) then there is n ∈ N with xg [n] h = xg [n] = xhg [n] .

Now, as X underlies a connected component C of the flow graph of g, the set of important
points of g in X is actually contained in the component support of h. Therefore, some neighborhood of these points in X is actually contained in the component support of h. It now follows
that all of X must be contained in the component support of h, and by symmetry, all of Y must
be contained in the component support of g.


The following corollary follows from Lemma 2.6.


Corollary 2.7. Let g, h ∈ V so that they admit no finite non-trivial orbits, and so that g and
h commute. Let Cg (Ch) be the components of support of g (h) which intersect non-trivially the
components of support of h (g) non-trivially. Under these circumstances, we have


Supp(g) ∩ Supp(h) = ∪X∈Cg X = ∪Y ∈Ch Y.


We are finally ready to prove the following lemma, which provides a fundamental tool in our
later analysis.


Lemma 2.8. Let g, h ∈ V so that they admit no finite non-trivial orbits, and so that g and h
commute. Suppose X is a component of support for g, and Y is a component of support for h.
If X ∩ Y = ∅, then X = Y .


Proof. Suppose g, h, X, Y as in the first two sentences of the statement.

Let x ∈ X ∩ Y \I(g). Note that such an x exists and is not an important point for either g
or h. Define x+ = limn→∞ xg [n] as before.

Suppose there is m ∈ N so that xh [m] ∈ X.
Since x+ is an important point of h as well as g, if S is large enough, then xS = xg [S] will
be close enough to x+ that m applications of h to xS will result in a point still in a basin
of attraction of g containing x+ (recall such a basin is a Cantor Set underlying a root of a
complimentary component of Rg\Dg for some representative revealing pair Pg = (Dg, Rg) for
g). In particular, we see that xh [m] g [S] is not in X while xg [S] h [m] ∈ X.


7


Our result now follows from the connectivity of the component of the flow graph of g over
X, the connectivity of the component of the flow graph of h over Y, the fact that given any
important point p in X ∩ Y, there is a neighborhood Np of that point which is fully contained
in both X and Y, (so that all orbits in X under g which enter Np must be fully contained in Y
and all orbits in Y under h which enter Np must stay in X), and the fact that every point in X
or Y limits to the important points of g and h under repeated applications of g or h.


The following lemma is reminiscent of a similar result by Brin and Squier for elements of
Thompson’s group F (or actually, for PLo(I)) in [5], and the proof is philosophically the same
(although, the details here are slightly more complicated due to the presence of extra attractors
and repellers). This lemma combines very powerfully with the Lemma 2.8.


Lemma 2.9. Suppose that g, h ∈ V so that they admit no finite non-trivial orbits. Suppose
further that g and h have a common component of support X, and that the actions of g and h
commute over X. Then there are non-trivial powers m and n so that g [m] = h [n] over X.


Proof. Let us suppose g is represented by a revealing pair Pg = (Dg, Rg), so that given an
important point q of g, the phrase “the basin containing q” is well defined (ie., the Cantor
Set underlying the root of the complimentary component of Dg\Rg or of Rg\Dg which has a
repelling or attracting leaf as a node over q).

Fix p, an important point of both g and h in X. Since g and h are affine in a neighborhood
Np of p, there are non-trivial powers m and n so that g [m] = h [n] on Np. Now the element g [m] h [−][n]

is trivial on Np. For each x ∈ I(g) ∩ X where g [m] h [−][n] is fixed on some neighborhood of x, let Nx
be such a neighborhood, and let N be the union of these neighborhoods.

We now have that N is actually a neighborhood of I(g) ∩ X = I(h) ∩ X. Otherwise, there
is a pair r, a ∈ I(g) ∩ X with a an attracting fixed point of g and r a repelling fixed point
of g, where one of {a, r} is in N and the other is not in N, and where there is a sourcesink chain from the basin Br containing r to the basin Ba containing a (this follows from the
connectivity of the component of the flow graph of g over X). In the case that a ∈N, there is
x ∈ Supp(g [m] h [−][n] ) ∩ Br and a positive power k so that xg [k] ∈N ∩ Ba. In the case that r ∈N,
there is x ∈ Supp(g [m] h [−][n] ) ∩ Ba so that a negative power k has xg [k] ∈N ∩ Br. In either of these
cases, Lemma 2.1 now shows that (g [m] h [−][n] ) [g][k] has support where g [m] h [−][n] acts as the identity,
which is impossible since g commutes with g and with h.

Now again by Lemma 2.1, g [m] h [−][n] cannot have any support in X. Otherwise, for any x ∈
X ∩ Supp(g [m] h [−][n] ), there is a positive power k of g so that xg [k] is near to an attractor of g in X,
in particular, k can be taken large enough so that xg [k] ∈N . But then, (g [m] h [−][n] ) [g][k] has support
in N .

### 3 Some free products which do occur in V


In this section we prove Theorem 1.1. Our main constructive tool is the standard Ping-Pong
Lemma of Fricke and Klein [6].


3.1 Free product recognition


We give the version of the Ping-Pong Lemma essentially as it appears in [8].


Lemma 3.1. (Ping Pong Lemma)

Let G be a group acting on a set X and let H1, H2 be two subgroups of G such that |H1| ≥ 3
and |H2| ≥ 2. Suppose there exist two non-empty subsets X1 and X2 of X such that the following
hold:


  - X1 is not contained in X2,


8


  - for every h1 ∈ H1, h1 = 1 we have h1(X2) ⊂ X1,

  - for every h2 ∈ H2, h2 = 1 we have h2(X1) ⊂ X2,


Then the subgroup H = ⟨H1, H2⟩≤ G of G generated by H1 and H2 is equal to the free product
of H1 and H2:


H = H1 ∗ H2.


In order to make use the Ping-Pong Lemma, we first define a set of subgroups of V which
are easy to use as factors in free product decompositions.


3.2 Demonstrative groups


It is now time to define the demonstrative groups mentioned in the introduction. We will say
a subgroup G ≤ V is demonstrative if and only if there is a node n ∈T2 so that for every
non-trivial g ∈ G, g admits a revealing pair representation Pg = (Dg, Rg) so that n is a neutral
leaf of Pg and so that n is moved to a different node of T2 by the action of g. We call any
node p ∈T2 which satisfies the properties of n in the definition of a demonstrative group G a
demonstration node for G. As in the introduction, we denote the set of demonstrative subgroups
of V by the symbol D.

Recall that given n a node of T2, we denote by Cn the Cantor Set underlying n. The following
is an easy dynamical fact pertaining to demonstrative groups.


Lemma 3.2. Let G ≤ V . If G is a demonstrative group then there is a node n of T2 so that
for all g ∈ G,

Cng ∩ Cn = ∅.


Proof. If G is a demonstrative group, then by taking a demonstration node for G as our n we
will produce the desired result, since the Cantor Set underlying any non-fixed neutral leaf of a
tree pair P is moved entirely off itself by the element of V represented by P .


We now show that the set of demonstrative groups is closed under some nice operations.


Lemma 3.3. Suppose G and H are demonstrative groups, and G is finite. Then


1. every subgroup K ≤ H is demonstrative, and

2. there is a demonstrative group L with K [∼] = G × H.


Proof. The first point is immediate from the definition of a demonstrative group.

The second point requires a bit more care. Let m be a demonstration node for G. For each
element g ∈ G, let Pg = (Dg, Rg) be a revealing pair for g which has m as a neutral leaf. Since
G is finite, the orbit of m in T2 under the action of G is a finite collection Om of nodes of T2.

We note that Lemma 3.2 guarantees us that g1 = g2 ∈ G implies Cmg1 ∩ Cmg2 = ∅.
Let n be the demonstration node for H. We will find Hm, a copy of H, which is demonstrative
with demonstration node mn (concatenate the names of the nodes m and n in T2), where every
element of Hm commutes with every element of G, so that ⟨G, Hm⟩ [∼] = G × H.

We build Hm as follows. For every element h ∈ H, let Ph = (Dh, Rh) be a representative tree
pair for h which has n as a neutral leaf, in accord with the definition of H being demonstrative
with demonstration node n. We now build the tree pair Ph = (Dh, Rh) for h, the element of
Hm which will be the image of h under the embedding sending H to Hm.

Let T be a finite binary subtree in T2 with root the root of T2, which contains every node
in Om (there are infinitely many such if Om does not form the set of leaves for a finite binary
subtree of T2 with root the root of T2). Define Dh to be the extension of the tree T, where we
append the tree Dh to each of the leaves of T in Om. Define Rh to be the extension of T we
get when we append the tree Rh to each leaf of T in Om. Use the identity permutation on the
leaves of T not in Om, and for a particular node l ∈Om, use the corresponding permutation for
h on the leaves under l in the domain and range trees Dh and Rh.


9


It is immediate from construction that this produces a set of elements Hm so that ⟨Hm⟩ [∼] = H.
The node mn is demonstrative for Hm. It is also demonstrative for G. Let A be a tree which
has n as a node. Now, for each element g of G, simply append A to every leaf in the finite cycle
of neutral leaves containing m for the tree pair Pg, to make a new revealing tree pair for g which
now has the node mn as a neutral leaf (extending the permutation in the obvious fashion).

Since Hm acts the same way under every image of m under the action of G, we see that the
elements of G and the elements of Hm commute.


Remark 3.4. We note that from the proof above that if G is a finite demonstrative group with
demonstration node m and H is a demonstrative group with demonstration node n, then


1. when passing to a subgroup K ≤ G, we can still retain m as a demonstration node for K,
and


2. one can use the node mn as the demonstration node of the demonstrative direct product
representative of G × H.


Lemma 3.5. There are demonstrative embeddings of


1. Q/Z in V,


2. every non-trivial cyclic group in V, and


3. every finite group in V .


In all of these cases, we can find demonstrative embeddings with demonstration node “0”.


Proof. The embedding of Q/Z in V as given in Proposition 5.6 of [3] is demonstrative. In Figure
2 of that article, either of the quarters “01” and “11” can serve as demonstration nodes for the
embedded image of Q/Z in V . More generally, the node for “J2,1” given in the embedding
described in that article (which node is chosen by the reader), can serve as the demonstration
node for that embedding. We note that we can conjugate any choice of any such embedding of
Q/Z in V by an element θ of V which sends the node chosen for J2,1 to the node “0”. Our new
embedding will have the node “0” as a demonstration node.

It is quite easy to find demonstrative embeddings of non-trivial cyclic groups in V ; the
element g given by the revealing pair in the diagram below generates an infinite cyclic group
with demonstration node “0”.


P

g


2 3 1 4


We now show that for any fixed positive natural number n, the symmetric group on n letters
Sn has a demonstrative representation with demonstration node “0”.

Let T be a binary tree with n! leaves, which includes “0” as a leaf, with a secondary labeling
on leaves using the elements of Sn in some order (with the node “0” being labelled with the
identity element). Represent each element α of Sn by the tree pair (T, T ), and use the permutation which sends the node labelled m to the node labelled with the group element m · α. It
is immediate that this is a faithful representation of Sn, and that every node is moved by every


10


non-trivial element of Sn. In particular, the node “0” labelled by the identity element in our
initial labelling of T works as well as any other as our demonstration node.

Passing to a subgroup of a demonstrative group G with demonstration node m produces a
demonstrative group with demonstration node m by Lemma 3.3 and Remark 3.4, so every finite
group has a demonstrative representation with node “0” as a demonstration node.


In fact, by essentially the argument given above for the case of Q/Z, if we have a demonstrative grouphave the followingG [�], there is a conjugate versionlemma. G of G [�] with demonstration node “0”, we therefore


Lemma 3.6. Suppose G is a demonstrative subgroup of V . There is an isomorphic copy G0 of
G with demonstration node “0”, and another isomorphic copy G1 of G with demonstration node
“1”.


The following is an immediate consequence of Lemma 3.3, Lemma 3.5, the definition of the
demonstrative groups, and the definition of the class of groups A.


Corollary 3.7. If G is a group in the class A, then there is a demonstrative group K so that
G [∼] = K.


We are now ready to prove our first primary result.


Proof. (of Lemma 1.3 and therefore of Theorem 1.1): By Corollary 3.7, we need only show that
given two demonstrative groups, we can find a copy of their free product in V .

In general, this will follow easily from the Ping-Pong Lemma. We will need a separate
argument for Z2 ∗ Z2.

Let G and H be non-trivial demonstrative groups, not both isomorphic with Z2. Let X1 = C1
and X2 = C0, that is, the right and left halves of the Cantor Set, respectively.

Let G0 and H1 be the copies of G and H with demonstration nodes “0” and “1”, respectively
(as in Lemma 3.6).

We note that any non-trivial element of G0 takes the whole of the left half of the Cantor Set
C0 into the right half C1. Similarly, any non-trivial element of H1 takes the whole of the right
half of the Cantor Set into the left half of the Cantor Set. Therefore, by the Ping-Pong lemma,
the group ⟨G0, H1⟩ [∼] = G0 ∗ H1 = [∼] G ∗ H.

Now let G = ⟨g⟩ and H = ⟨h⟩, where g and h are represented by the tree pairs Pg = (Dg, Rg)
and Ph = (Dh, Rh) below. Both g and h are order two, so G [∼] = Z2 = [∼] H. However, direct
calculation shows that gh has infinite order. In particular, ⟨G, H⟩ [∼] = Z2 ∗ Z2.


11


### 4 Non-embedding results

We now begin to prove our second primary result, Theorem 1.2.

After we develop some algebraic processes with controlled topological dynamics, an algorithmic process will demonstrate the non-embedding of Z [2] ∗ Z into V .


4.1 Some commutators in Z [2] ∗ Z


Let X be a non-empty set. Let X [−][1] be a set disjoint from X in bijective correspondence
with X. If τ : X → X [−][1] is the bijection, for each a ∈ X, denote by a [−][1] the element τa. If
z ∈ X [−][1], denote by z [−][1] the element τ [−][1] (z). We will call X the alphabet, and for any element
a ∈ (X ∪ X [−][1] ), we will call a a letter. We will call any finite string of letters a word in X. If
w = w1w2 · · · wk is a word in X, then we will denote by w [−][1] the word wk [−][1][w] k [−] - [1] 1 [· · ·][ w] 1 [−][1][.] [For]



k [−][1][w] k [−] - [1]



k [−] - [1] 1 [· · ·][ w] 1 [−][1]



w = w1w2 · · · wk is a word in X, then we will denote by w [−][1] the word wk [w] k−1 [· · ·][ w] 1 [.] [For]

any integer n, define the expression w [n] as n successive occurrences of the word w if n ≥ 0, and
−n successive occurrences of the word w [−][1] if n < 0.

Now let a, b, and c be words in X. We will say that a word w in X is an (a, b, c)-commutator
if there are minimal integers n - 0, xi, yi, and zi with |xi| + |yi|̸ = 0 and zi = 0 for all indices
1 ≤ i ≤ n, so that


w = [a [x][1] b [y][1], [a [x][2] b [y][2], . . . [a [x][n][−][1] b [y][n][−][1], [a [x][n] b [y][n], c [z][n] ] [z][n][−][1] ] [z][n][−][2] . . .] [z][1] ].


Note that in this paper, the commutator bracket [u, v] will always represent the expression
u [−][1] v [−][1] uv, as before for general elements of V .

The following is immediate from the definition of an (a, b, c)-commutator.


Lemma 4.1. Suppose X is an alphabet with a, b, and c words in X, and let t be an (a, b, c)commutator. If w is an (a, b, t)-commutator, then w is an (a, b, c)-commutator.


In the next lemma, we abuse notation by treating words in the alphabet {a, b, c} as elements
of the group Z [2] ∗Z given by the presentation ⟨a, b, c | [a, b]⟩ (recall that by our definition, words in
an alphabet also include “inverse” letters). Given words w1, w2, . . .,wj, in the alphabet {a, b, c},
we denote by ⟨w1, w2, . . ., wj⟩ the subgroup of Z [2] ∗ Z generated by the elements represented by
these words. Henceforth, we will freely confuse words in an alphabet with group elements when
it seems unlikely to cause confusion.


Lemma 4.2. Let i, j, and k be integers, and define t = [a [i] b [j], c [k] ]. If |i| + |j|̸ = 0 and k = 0,
then ⟨a, b, d⟩ factors as ⟨a, b⟩∗⟨d⟩ [∼] = Z [2] ∗ Z.


Proof. Let

w = A0T0A1T1 . . . AnTn


where Ap ∈⟨a, b⟩ and Tp ∈⟨t⟩ for all valid indices p, where Xp = 1 for X ∈{A, T } except
possibly for A0 or Tn, and where if n = 0, one of A0, T0 is non-trivial in ⟨a, b⟩ and ⟨t⟩ respectively.
We say w is given in form (*).

We will have our lemma if we can show that w does not represent a trivial element in Z [2] ∗ Z.
We proceed by induction on n. We will use the phrase resultant form for any expression
written as
m

       - a [x][p] b [y][p] c [z][p]

p=0


where m is an integer with 0 ≤ m, |xp| + |yp|̸ = 0 if p > 0, and where zp = 0 if p < m. We note
that in all such forms, the resulting expression cannot represent the trivial element in Z [2] ∗ Z
unless m = x0 = y0 = z0 = 0.

We shall prove our result by showing that if w is given as in form (*), where we further have
that Tn = 1, then w will have resultant expression ending with one of the two forms (**) below


c [−][k] a [fi] b [fj] c [k]

c [−][k] a [−][fi] b [−][fj] c [k] a [i] b [j]


12



a [x][p] b [y][p] c [z][p]


(where in both forms f is a positive integer). In both cases w cannot be trivial in Z [2] ∗ Z.

The more general result then follows; elements of the form a [x] b [y] are not trivial in Z [2] ∗ Z if
|x| + |y|̸ = 0, and any element of Z [2] ∗ Z with a resultant expression ending with either of the
forms in (**) cannot be made trivial by a postmultiplication by a string a [x] b [y] for integer values
of x and y.

We now begin our induction.



1. Suppose w = A0T0.
In this base case, if A0 is trivial, the resultant form is t [z] for some z = 0. This expression
ends with one of the two forms in the list (**) (the resultant form depends on the sign of
z). In similar fashion, if both A0 and T0 are not trivial in ⟨a, b⟩ and ⟨t⟩ respectively, we
then have

w = A0T0 = a [x] b [y] t [z] = a [x] b [y] (a [−][i] b [−][j] c [−][k] a [i] b [j] c [k] ) [z]


If z < 0, this word admits no simple cancellations in the group Z [2] ∗Z, and is thus effectively
in the resultant non-trivial form in Z [2] ∗ Z already (formally, we will need to re-arrange the
orders of some a’s and b’s after expanding the negative power z). In any case, the word
will end in the form c [−][k] a [−][i] b [−][j] c [k] a [i] b [j], which is in the bottom form of (**).
If z   - 0, then w simplifies as


w = a [x][−][i] b [y][−][j] c [−][k] a [i] b [j] c [k] (a [−][i] b [−][j] c [−][k] a [i] b [j] c [k] ) [z][−][1]


which again is a non-trivial resultant form in Z [2] ∗ Z, even if the leading a [x][−][i] and b [y][−][j]

terms are trivial. In particular, this word ends in the top form of (**).
2. Suppose now that n is some positive integer and we know by induction that for any
expression of the form



�m



Apt [s][p]



p=0


(where n - m ≥ 0, Ap = 1 for all p - 0, and sp = 0 for all p) the resultant form of our
word ends in one of the two forms in (**).
We now show that w has resultant form in the list (**).
To begin, we note that w can be expressed as


w = rAnt [s][n],


where r is expressed in resultant form and ends in one of the two forms in (**) (by our
induction hypothesis), where sn = 0, and where An is not trivial in ⟨a, b⟩.
There are now two cases in our analysis, each of which splits into two further subcases.
2.(a) Suppose r ends with the form c [−][k] a [fi] b [fj] c [k] where f - 0, |i| + |j|̸ = 0, and k = 0.
If sn < 0 we obtain the following


w = . . . c [−][k] a [fi] b [fj] c [k]     - An · c [−][k] a [−][i] b [−][j] c [k] a [i] b [j]     - . . . · c [−][k] a [−][i] b [−][j] c [k] a [i] b [j]


where there are −sn copies of c [−][k] a [−][i] b [−][j] c [k] a [i] b [j] at the end of this expression. In this
case there is aboslutely no internal cancelling, and the expression as written above is in
resultant form (recall, An is not trivial in ⟨a, b⟩). This expression is in the bottom form of
(**).
If sn - 0 we obtain


w = . . . c [−][k] a [fi] b [fj] c [k] An · a [−][i] b [−][j] c [−][k] a [i] b [j] c [k]     - . . . · a [−][i] b [−][j] c [−][k] a [i] b [j] c [k]


which either fails to cancel the An expression with a [−][i] b [−][j], in which case we obtain the
top form of (**), or which has An cancel with a [−][i] b [−][j], in which case the bold substring
above cancels so that we obtain the form


w = . . . c [−][k] a [fi] b [fj]              - a [i] b [j] c [k]              - . . . · a [−][i] b [−][j] c [−][k] a [i] b [j] c [k]

= . . . c [−][k] a [(][f] [+1)][i] b [(][f] [+1)][j] c [k]         - a [−][i] b [−][j] c [−][k] a [i] b [j] c [k]         - . . . · a [−][i] b [−][j] c [−][k] a [i] b [j] c [k]


13


in which case we again obtain the top form of (**), even in the case where sn = 1.
2.(b) Suppose instead that r ends in the form c [−][k] a [−][fi] b [−][fj] c [k] a [i] b [j] where f    - 0, |i| + |j|̸ = 0,
and k = 0.
If sn < 0 we obtain


w = . . . c [−][k] a [−][fi] b [−][fj] c [k] a [i] b [j]          - An · c [−][k] a [−][i] b [−][j] c [k] a [i] b [j]          - . . . · c [−][k] a [−][i] b [−][j] c [k] a [i] b [j] .


In the above there are −sn total occurrences of c [−][k] a [−][i] b [−][j] c [k] a [i] b [j] at the end of the expression.
If a [i] b [j]    - An is trivial in ⟨a, b⟩, then the expression reduces to the resultant form


w = . . . c [−][k] a [−][(][f] [+1)][i] b [−][(][f] [+1)][j] c [k] a [i] b [j]               - . . . · c [−][k] a [−][i] b [−][j] c [k] a [i] b [j]


which is in the lower form from (**), even when sn = −1. If a [i] b [j]   - An is not trivial in
⟨a, b⟩, then there is less reduction, and again we obtain an expression in the lower form
from (**).
If sn    - 0 we obtain


w = . . . c [−][k] a [−][fi] b [−][fj] c [k] a [i] b [j]         - An · a [−][i] b [−][j] c [−][k] a [i] b [j] c [k]         - . . . · a [−][i] b [−][j] c [−][k] a [i] b [j] c [k] .


In this expression there are sn copies of the subexpression a [−][i] b [−][j] c [−][k] a [i] b [j] c [k] at the end.
The bold subexpression a [i] b [j] ·An ·a [−][i] b [−][j] resolves to An, which is non-trivial, and there can
be no further reductions, so that we have a form where no ‘c’ sub-expressions can cancel,
and we obtain an expression in the upper form of (**).
Thus, in all cases, our expression for w ends in one of the forms (**).


The following follows from the previous two lemmas via a simple induction argument.


Lemma 4.3. Let Z [2] ∗ Z be presented as ⟨a, b, c|[a, b]⟩. If t is an (a, b, c)-commutator, then
⟨a, b, t⟩ factors as ⟨a, b⟩∗⟨t⟩ [∼] = Z [2] ∗ Z.


4.2 Z [2] ∗ Z cannot embed in V


We now create an algorithm, whose net effect will be to show that Z [2] ∗ Z does not embed into
V . We do this by taking a supposed embedding, and through a process of “improvements,” we
show that our embedded group actually admits torsion elements.

Throughout the remainder of the paper, we will assume G = ⟨a, b, c | [a, b]⟩ [∼] = Z [2] ∗ Z, and
that φ : G → V is an embedding. Define α = aφ, β = bφ, and γ = cφ.

Each subsubsection which follows carries out an algebraic selection of a subgroup of φ(G)
which must still be isomorphic to Z [2] ∗ Z for various reasons. The reader should imagine we have
improved our initial selection of φ at such times, so that we always enter the next subsubsection
with well defined versions of α, β, and γ. In each case, the selection will be motivated by
“improving” the dynamics of the interactions of α, β, and γ. The reader will need to note how
these dynamics are improving as we progress through the process.


4.2.1 Improve ⟨α, β, γ⟩ so it acts without non-trivial finite periodic orbits


Our first step is use Proposition 10.1 of [4] to pass to powers of α, β, and γ so that none of
the resulting elements admit non-trivial finite orbits. In this subsubsection we will also develop
some notation for various sets and quantities which will be important in the remainder.

By Lemma 2.8 we see that α and β have various components of support, some of which
may be common to both elements. Each of the remaining components of support of α or β will
be disjoint from the support of β or α, respectively. In particular, we can give name to these
sets as follows. Let {Ai} [r] i=1 [represent] [the] [components] [of] [support] [of] [α] [which] [are] [disjoint] [from]


14


the components of support of β. Let {Bj} [s]



the components of support of β. Let {Bj}j=1 [represent] [the] [components] [of] [support] [of] [β] [which]

are disjoint from the components of support of α. Finally, let {Ck} [t] [represent] [the] [common]



are disjoint from the components of support of α. Finally, let {Ck}k=1 [represent] [the] [common]

components of support of α and β.

For each component of support Ck, fix non-trivial integers mk and nk so that α [m][k] β [n][k] has
trivial action over Ck. These integers exist by Corollary 2.9.



4.2.2 Modify γ so that I(γ) ∩ (I(α) ∪ I(β)) = ∅


In this subsubsection we improve φ in stages. We repeatedly replace γ with (α, β, γ)-commutators.
Our goal is to arrange the components of support of the final version of γ so that the set of
important points of γ is disjoint from the sets of important points of both α and β. The resulting
group ⟨α, β, γ⟩ must still factor as ⟨α, β⟩∗⟨γ⟩ [∼] = Z [2] ∗ Z by Lemma 4.3.

Let S = I(γ) ∩ (I(α) ∪ I(β)). If S is non-empty, then define the (α, β, γ)-commutator


θ := [αβ, γ].


Otherwise, we already have the goal of the subsubsection and we can pass to the next subsubsection without modifying γ.

If x ∈ S, then either x is an important point of αβ, or αβ acts as the identity in a neighborhood of x (α and β may act as local inverses in a neighborhood of x). In either case, θ will
act as the identity in a neighborhood of x (either by invoking Lemma 2.4, or simply, if αβ acts
trivially near x, then the commutator resolves as γ [−][1] γ in a neighborhood of x).

Improve γ by replacing it with θ.
We now should mention a useful lemma.


Lemma 4.4. If y is an important point of α or β, and γ acts as the identity in some neighborhood My of y, then any (α, β, γ)-commutator τ will act as the identity in some neighborhood
Ny of y.


Proof. We show that if p, q are integers with |p|+|q| > 0, z = 0 is an integer, and τ = [α [p] β [q], γ [z] ],
then y has a neighborhood Ny so that τ acts as the identity on Ny. The general lemma then
follows by an easy induction.

Let p, q, z and τ as in the previous paragraph. We have


τ = (γ [−][1] ) [α][p][β][q]                    - γ.


In particular, the support of τ is contained in the union Supp(γ)∪ Supp(γ)α [p] β [q] . Let My be a
neighborhood of y disjoint from the action of γ, and let m be the node of T2 corresponding to
My. Pass deeply into T2 beneath the node m to find a node n which has y underlying n, and
so that α [p] β [q] acts affinely over the Cantor Set Ny underlying n, and so that Nyα [−][p] β [−][q] ⊂My.
It is immediate that such a node n exists. As Supp(γ) lies outside of My, the action of α [p] β [q]

cannot throw the support of γ into Ny.


If our new γ has new important points in common with the important points of α or the
important points of β, then return to the beginning of this subsubsection, observing that by the
lemma we have just proven, any further versions of γ that we create will act as the identity in
a neighborhood of the set S which we defined in the beginning of this section.

This process must stop, since the important points of α and β are finite in number. The
final version γ that we have created has no important points in common with the important
points of α or the important points of β.

Proceed to the next subsubsection.


15


4.2.3 Improve γ so that Supp(γ) ∩ (I(α) ∪ I(β)) = ∅


This process requires a bit more care.

We may suppose immediately that I(γ) ∩ (I(α) ∪ I(β)) = ∅, or we could not have entered
this subsubsection in our algorithm.

If Supp(γ) does not contain any of the important points of α or β, then proceed to the next
subsubsection, otherwise continue in this subsection.

Suppose x is an important point of α or β which is in the support of γ. We must carefully
consider two cases, depending on the dynamics of α near y = xγ [−][1] .

In the first case, y is disjoint from the support of α.
In this case, define θ = [α, γ] = α [−][1] γ [−][1] αγ. We observe the following.


xθ = xα · γ [−][1] αγ = xγ [−][1] αγ = yαγ = yγ = x


So x is fixed by θ.
If x is an important point of α, then unless y is also an important point of α, x will be
an important point of θ as well; the initial invocation of α [−][1] acts as an affine map fixing x
with slope not equal to one in a neighborhood of x, while the latter invocation of α acts as the
identity near y. If y is an important point of α as well, then x will be an important point for
θ only if the slope of α in small neighborhoods of x is not the same as the slope of α in small
neighbrohoods of y (otherwise, θ will act as the identity in some neighborhood of x).

If x is not an important point of α, then x is an important point of β which must be disjoint
from the component support of α. In this case, α acts as the identity in a neighborhood of x.
Therefore, θ will either have x as an important point (if y is an important point of α) or act as
the identity in a neighborhood of x.

Suppose instead that y is not disjoint from the support of α. Then either y is in a common
component of support Ck of α and β, or y is in a component of support Ai for α for some index
i. In the first case we can use Corollary 2.9 to find p, q non-trivial integers so that α [p] β [q] acts
trivially over Ck, while in the second case, take p = 0 and q = 1, so that again α [p] β [q] is trivial
over Ai. In either case, define θ = [α [p] β [q], γ], and θ will have x as an important point if x is an
important point of α [p] β [q], as in the previous discussion, or θ will act trivially in a neighborhood
of x.

Now replace γ by θ. If γ has any important points in common with the important points
of α or β, return to the previous subsubsection. Otherwise, if there are any further important
points of α or β in the support of γ, then return to the beginning of this subsubsection. Finally,
if none of the important points of α or β are in the component support of γ, we can proceed to
the next subsubsection.

Note that if we had Supp(γ) ∩ (I(α) ∪ I(β)) = ∅ at the beginning of this subsubsection,
then the cardinality of that intersection is reduced by at least one by the process here (no
new points of I(α) ∪ I(β) enter the support of γ under this process by Lemma 4.4). Further,
again by Lemma 4.4, this subsubsection will only force the algorithm to return to the previous
subsubsection a finite number of times, and the cardinality of Supp(γ) ∩ (I(α) ∪ I(β)) does not
increase when we apply the process of the previous section. Therefore, the algorithm given to
this point eventually passes to the next subsubsection, and at that time none of the important
points of α or of β are in the component support of γ.


4.2.4 Finding torsion where none can exist


We can now assume that there is a neighborhood of the important points of α and β so that γ
acts trivially over this neighborhood.

In this section, we find an element in ⟨α, β, γ⟩, which is the φ-image of a non-trivial element
of Z [2] ∗ Z, but where orbit dynamics show that the image element must actually either be trivial,
or torsion with order two, three, or six. Thus, φ cannot actually embed Z [2] ∗ Z into V .

We first note the effects of conjugating γ by powers of α and β, assuming the details of our
current dynamical situation with respect to important points and supports.


16


Lemma 4.5. Suppose δ, ǫ, and θ are elements in V with the properties that


1. δ and ǫ commute,


2. none of δ, ǫ or θ admit non-trivial finite orbits in their action on the Cantor Set,


3. the support of θ is disjoint from a neighborhood of the important points of δ and ǫ.


There are infinitely many pairs of non-zero integers x and y so that


Supp(θ [δ][x][ǫ][y] ) ∩ Supp(θ) ∩ (Supp(δ) ∪ Supp(ǫ)) = ∅.


Proof. The lemma follows immediately from the observation that there are non-zero integers
i and j so that δ [i] ǫ [j] is non-trivial over every component of common support of δ and ǫ (since
there are only finitely many such components), and thus over every component of support of δ
and ǫ. Now for large enough integers n, setting x = ni and y = nj produces integers so that
δ [x] ǫ [y] throws the support of θ entirely off of itself within the supports of δ and ǫ (the resulting
support within the support of δ and ǫ will be near to the important points of δ and ǫ).


Thus we may use conjugation of γ by powers of α and β to find non-trivial elements in
⟨α, β, γ⟩ whose actions within the supports of α and β are disjoint from the action of γ.

Let x and y be the integers guaranteed by Lemma 4.5, where α plays the role of δ, β plays
the role of β, and γ plays the role of θ. Define ω = [γ, γ [α][x][β][y] ], noting in passing that [c, c [a][x][b][y] ] is
not trivial in Z [2] ∗ Z.

Note that the component support of ω is contained in the set Γ = Supp(γ) ∪ Supp(γ [α][x][β][y] ).
One can now demonstrate by direct calculation that every x ∈ Γ must travel, under the action
of ⟨ω⟩, along an orbit of length either one, two, or three. This implies that the order of ω is
one, two, three, or six, which contradicts the fact that ω is a non-trivial element in a torsion
free group. In particular, there can be no embedding of Z [2] ∗ Z in V .

The remainder of this subsubsection verifies the calculation mentioned in the previous paragraph. The discussion is highly technical. We first carefully define fifteen disjoint subsets of the
potential support of ω. Then, we analyze the flow of points in these sets under the action of
⟨ω⟩.

To assist the reader in tracking this process, the following schematic provides an informal
guide to the arrangements of the fifteen sets in the context of the actions of γ, θ, and α [x] β [y] .



































17


Defining sets and notation:


To simplfy notation, set θ = γ [α][x][β][y] . Set


I = I(γ) ∪ I(θ).


While the important points of γ and θ cannot be important points of ω, the dynamical analysis
of the action of ω is greatly assisted by paying careful attention to a neighborhood of the points
in I.

The set I decomposes as a disjoint union of six sets, some of which might be empty.


I = Rc ∪ Rg ∪ Rt ∪ Ac ∪ Ag ∪ At


Here, Rc is the set of repelling fixed points of γ and θ which lie outside of the support of α [x] β [y] .
We note in passing that this is the same set for both γ and θ (subscript c denotes the word
“common”).

Similarly, Ac is the set of attracting fixed points of γ and θ which lie outside the support of
α [x] β [y] .

The sets Rg and Ag are respectively the sets of repelling and attracting fixed points of γ
which happen to lie in the support of α [x] β [y] .

The sets Rt and At are respectively the sets of repelling and attracting fixed points of θ
which lie in the support of α [x] β [y] . One sees immediately that Rt = Rgα [x] β [y] and At = Rtα [x] β [y] .

For each x ∈ Rc, let nx denote a node of T2 so that x ∈Cnx ⊂ Supp(γ) and so that
Cnx ∩ Supp(α [x] β [y] ) = ∅. Similarly, for each y ∈ Ac, let nˆy denote a node of T2 so that y ∈Cny ⊂
Supp(γ) and so that Cny ∩ Supp(α [x] β [y] ) = ∅.

For each x ∈ Rg, let nx denote a node of T2 so that x ∈Cnx ⊂ Supp(γ) and so that
Cnx ∩ Supp(α [x] β [y] ) = Cnx. Similarly, for each y ∈ Ag, let nˆy denote a node of T2 so that
y ∈Cnˆy ⊂ Supp(γ) and so that Cnˆy ∩ Supp(α [x] β [y] ) = Cnˆy .

For each x ∈ Rt, let nx denote a node of T2 so that x ∈Cnx ⊂ Supp(θ) and so that
Cnx ∩ Supp(α [x] β [y] ) = Cnx. Similarly, for each y ∈ At, let nˆy denote a node of T2 so that
y ∈Cnˆy ⊂ Supp(θ) and so that Cnˆy ∩ Supp(α [x] β [y] ) = Cnˆy .

All of the nodes nx and nˆy chosen above can be chosen in such a fashion as to have all of
the various properties mentioned above, as well as the further property that given any distinct
pair of nodes, the underlying Cantor Sets of the nodes are disjoint. We assume that the nodes
have been chosen in such a fashion. The reader may verify that such choices can be made.

Let R = Rc ∪ Rg ∪ Rt, and let A = Ac ∪ Ag ∪ At, and set


Nr = ∪x∈RCnx

Na = ∪y∈ACnˆy .

                


The set Nr is a neighborhood of the repelling fixed points of γ and θ, which we will use often
in our calculations below. A modified version of Na will play the role of a similar neighborhood
around the attractors. [�]

There is an integer K  - 0 so that Nrγ [K] ∪Nrθ [K] ∪ N [�] a = Supp(γ) ∪ Supp(θ). Replace γ by
γ [K], and redefine θ as γ [α][x][β][y] using the new γ. We now have


Nrγ ∪Nrθ ∪ N [�] a = Supp(γ) ∪ Supp(θ).


For each x ∈ R, set Ux = Cnx. For each y ∈ A, set Vy = Cnˆy \(Nrγ ∪Nrθ). Given x ∈ Rc,
Rg, or Rt respectively, we may denote Ux by Ux [c][,] [U][ g] x [,] [or] [U][ t] x [for] [clarity.] [Similarly,] [given] [y] [∈] [A][c][,]



Rg, or Rt respectively, we may denote Ux by Ux [c][,] [U][ g] x [,] [or] [U][ t] x [for] [clarity.] [Similarly,] [given] [y] [∈] [A][c][,]

Ag, or At, we may denote Vy by Vy [c][,] [V] y [g][,] [or] [V] y [t] [respectively.]



y [c][,] [V] y [g]



y [g][,] [or] [V] y [t]



x [c][,] [U][ g] x




[ g] x [,] [or] [U][ t] x



Ag, or At, we may denote Vy by Vy [c][,] [V] y [g][,] [or] [V] y [t] [respectively.]

Set Na = ∪y∈AVy. This is a generalized neighborhood of the attracting fixed points of γ and
θ lying entirely in the supports of γ and θ.

Denote by M the set (Supp(γ)∪Supp(θ))\(Nr ∪Na). This is the set of potential support of ω
away from the neighborhoods of the attracting and repelling fixed points of γ and θ. (The set M


18


is the “middle” of the potential support of ω.) The set M decomposes as a disjoint union of sets
Mc = M \Supp(α [x] β [y] ), Mg = M ∩ Supp(γ) ∩ Supp(α [x] β [y] ), and Mt = M ∩ Supp(θ) ∩ Supp(α [x] β [y] ).

We now use M to further decompose the sets Ux and Vy for x ∈ R and y ∈ A.
Given x ∈ Ux set

Ux,1 = {x ∈ Ux | xγ ∈ M or xθ ∈ M }


and set Ux,2 = Ux\Ux,1. (At least two applications of γ or θ are required for a point in Ux,2
to leave Ux.) Extend this notation in the obvious fashion so that Ux,i [c] [,] [U][ g] [,] [and] [U][ t] x,i [are] [well]



x,i [c] [,] [U][ g]




[ g] x,i [,] [and] [U][ t]



to leave Ux.) Extend this notation in the obvious fashion so that Ux,i [c] [,] [U] x,i [,] [and] [U][ t] x,i [are] [well]

defined for i = 1 or i = 2. We will not need larger values of i (i loosely represents minimal
“escape time” from Ux under the actions of γ or θ) for the analysis to follow.



Finally, and in similar fashion, given y ∈ R, define


Vy,1 = Vy ∩ (Mθ ∪ Mγ)



y,i [c] [,] [V] [g]



and set Vy,2 = Vy\Vy,1. Extend this notation in like fashion so that the sets V [c]



y,i [g] [,] [and] [V] [t]



y, y y, y,i y,i y,i

are well defined for indices i = 1 and i = 2.

We have now defined the fifteen types of (pairwise disjoint) subsets of the potential support
of ω which we will require in our analysis of the action of ω on C. In particular, these are Ux,i [c] [,]

U [g] [,] [U][ t] [,] [V] [c] [,] [V] [g] [,] [V] [t] [,] [M][c][,] [M][g][,] [and] [M][t][,] [where] [i][ = 1] [or] [i][ = 2.]



x,i [g] [,] [U][ t]




[ t] x,i [,] [V] [c]



x,i [c] [,] [V] x,i [g]



x,i [g] [,] [V] [t]



Ux,i [,] [U][ t] x,i [,] [V] x,i [c] [,] [V] x,i [,] [V] x,i [t] [,] [M][c][,] [M][g][,] [and] [M][t][,] [where] [i][ = 1] [or] [i][ = 2.]

Analysis of dynamics:
We are now ready to prove the following lemma.



Lemma 4.6. The element ω defined above has order 1, 2, 3 or 6.


Proof. The support of ω is contained in the union of the support of γ and the support of θ. In
particular, we need to trace the orbits of the points in each of the fifteen sets defined in the
paragraph just before the “Analysis of dynamics” header.

That effort is simplified by the fact that the action of ⟨ω⟩ in many of those sets is trivial (as
one might expect, given that ω is a commutator).

We perform the orbit calculations for some of the sets before confirming the statement in
the last paragraph, in order to acquaint the reader with a method of orbit calculation.

In the diagram below, if there are several arrows leaving a node, this represents the fact
that a point may move to distinct locations depending on further subdivisions within the fifteen
sets. It often occurs that a previous choice at a branch makes later choices invalid. In our first
calculation, we will draw such invalid possibilities with a “dotted” arrow. Arrows are sometimes
decorated with strings to help explain the dynamics.

If x ∈ R, in the diagrams below, we will drop the occurrence of x from the names of the
repulsive sets Ux, [c] 1 [,] [U][ c] x,2 [,] [U][ g] x,1 [,] [U][ g] x,2 [,] [U][ t] x,1 [,] [and] [U][ t] x,1 [,] [writing] [instead] [names] [such] [as] [U][ c] 1 [.] [We] [will]

treat the attractive V sets in similar fashion. This should lead to no confusion.

The reader may be assisted in following the calculations below by recalling that Mt =
Mgα [x] β [y], U∗ [t] [=] [U][ g] ∗ [α][x][β][y][,] [V] ∗ [t] [=] [V] ∗ [g][α][x][β][y][,] [and] [that] [these] [sets] [are] [“parallel”] [in] [some] [sense] [due]




[ c] x,2 [,] [U][ g] x,




[ g] x,2 [,] [U][ t]




[ t] x,1 [,] [and] [U][ t]



x, [c] 1 [,] [U][ c]




[ g] x,1 [,] [U][ g]




[ t] x,1 [,] [writing] [instead] [names] [such] [as] [U][ c] 1



∗ [t] [=] [U][ g] ∗



∗ [t] [=] [V] ∗ [g]



Mgα [x] β [y], U∗ [t] [=] [U][ g] ∗ [α][x][β][y][,] [V] ∗ [t] [=] [V] ∗ [g][α][x][β][y][,] [and] [that] [these] [sets] [are] [“parallel”] [in] [some] [sense] [due]

to the relationship O(p, θ) = O(p, γ)α [x] β [y] for p ∈ C. The reader should also observe that
γ|V∗c [=][ θ][|][V] ∗ [c] [and] [γ][−][1][|][U] ∗ [c] [=][ θ][−][1][|][U] ∗ [c] [for] [∗] [= 1] [or] [∗] [= 2.]
We now begin to trace orbits.




[ g] ∗ [α][x][β][y][,] [V] ∗ [t]



19


Assume x0 ∈ Mc.



1 [c] θ [−][1] x2 ∈ U c2



Mc x1 ∈ U1 [c]


γ [−][1]

[�����������������]



c2 γ x1 θ



x0 ∈ Mc



γ [−][1]



θ



x0


Mt



γ [−][1]



1 [g] θ= [−][1]



����=�γ��θ���x [�] 4 ∈ V1 [t]



1



x3 ∈ U1 [g]



= [−][1] x3 γ x0 θ



x5 ∈ V1 [c]



1



x4


x5


x6



γ [−][1] θ [−][1] γ

= x4 x0


γ



γ [−][1] x0 θ [−][1] x8 ∈ U t1 =γ x8 θ x0



x6 ∈ V1 [g] =θ x6



V1 [c]



γ [−][1]


γ [−][1]



x0


Mg



θ [−][1] x7 ∈ U t1 =γ x7 θ x0



In this example, each diagram component represents the possibilities of one application of
ω. Under the action of ⟨ω⟩, the point x0 had potential orbits of length one ({x0}), of length two
({x0, x5}), and of length three ({x0, x4, x6}).

We now free the symbols xi used in the above calculation, so that we can enter into similar
calculations below with different values for the xi. Whenever we are about to trace the orbits
of one of the fifteen sets, we will assume the variables xi are unbound and available.

In each of the calculations below, we will no longer draw explicit “dotted arrows” for potential
branches which cannot actually occur given previous information within the calculation.

Suppose x0 ∈ Mt.



�����θ�� [−] �x [1][�] 1 ∈ U1 [t]



1 [t] =γ x1 θ x0



x0 ∈ Mt


x3



γ [−][1]



γ [−][1] x2 θ [−][1] x3 ∈ U c2 γ x2 θ x0




[−] θ [−][1]

= x0



θ [−][1]



1 [c] γ x3 ∈ Mg =θ x3



x2 ∈ U1 [c]



We thus see that the orbits of points in Mt are either trivial or of length two under the action
of ⟨ω⟩.


20


Suppose now that x0 ∈ Mg.



1 [g] θ= [−][1]



g x1 ∈ U1 [g]

�����γ� [−] �� [1] - [�]




[−][1] γ θ

= x1 x0 = x0



x0 ∈ Mg



γ [−][1]



γ [−][1]



1 [c] θ [−][1] x3 ∈ U c2



x2 ∈ U1 [c]



c2 γ x2 θ x4 ∈ Mt



x4



γ= [−][1] x4 θ [−][1] x2 γ x0 =θ x0



So the points in Mg also have only trivial orbits or orbits of length two under the action of ⟨ω⟩.

Armed with these previous examples the reader should now be able to check that if an initial
point p has p ∈ U# [∗] [,] [then for any valid values of the symbols # and][ ∗][,][ ω] [fixes][ p][.] [For][ p][ ∈] [V] 2 [∗] [with]

∗ not “c”, it is also easy to see that pω = p. Thus, we have seen that our lemma is supported
over the sets Mc, Mg, Mt, U1 [c][,] [U][ c] 2 [,] [U][ g][,] [U][ g][,] [U][ t] 1 [,] [U][ t] 2 [,] [V] [g] [and] [V] 2 [t][.] [There remain four sets to check.]



# [∗] [,] [then for any valid values of the symbols # and][ ∗][,][ ω] [fixes][ p][.] [For][ p][ ∈] [V] 2 [∗]



Mc, Mg, Mt, U1 [c][,] [U][ c] 2 [,] [U][ g] 1 [,] [U][ g] 2 [,] [U][ t] 1 [,] [U][ t] 2 [,] [V] 2 [g] [and] [V] 2 [t][.] [There remain four sets to check.]

Suppose now that x0 ∈ V2 [c][.]



2 [c][.]



γ [−][1]
2 [c]



2 [c] x1 ∈ V1 [c]

       

γ−1

[�����������������]



x0 ∈ V2 [c]



1 [c] θ [−][1]



θ [−][1]



γ−1



1 x2 ∈ Mc

�����θ� [−] - [1] �� [�]



x3 ∈ Mt



γ x1 θ x0


=γ x3 θ x1



2 [c] θ [−][1]



2 [c] x5 ∈ V1 [c]

�����θ� [−] �� [1] - [�]



x4 ∈ V2 [c]



1 [c] γ x4 θ x0



θ [−][1]



2 [c] γ x4 θ x0



x6 ∈ V2 [c]



θ= [−][1] x7 γ x1 θ x0



x1



γ [−][1]
x7 ∈ Mg



In particular, the orbits in C under the action of ⟨ω⟩ which actually intersect V2 [c] [are either trivial]

or of length two.



Suppose now x0 ∈ V1 [c][.]



γ [−][1]
1 [c]



1 [c] x1 ∈ V1 [c]

       

γ−1

[�����������������]



x0 ∈ V1 [c]



1 [c] θ [−][1]



θ [−][1]



γ−1



1 x2 ∈ Mc

�����θ� [−] - [1] �� [�]



x3 ∈ Mt



γ x1 θ x0


=γ x3 θ x1



2 [c] θ [−][1]



1 [c] γ x4 θ x0



x4 ∈ V2 [c]



2 [c] x5 ∈ V1 [c]

�����θ� [−] �� [1] - [�]



θ [−][1]



2 [c] γ x4 θ x0



x6 ∈ V2 [c]



θ [−][1] γ θ

= x7 x1 x0



x1



γ [−][1]
x7 ∈ Mg



Thus, every orbit under the action of ⟨ω⟩ which intersects V1 [c] [is] [either] [trivial] [or] [of] [order] [two.]


21


Suppose now x0 ∈ V1 [t][.]



γ [−][1]
1 [t] =



x1 ∈ Mt
������θ� [−] �� [1] - [�]



x0 ∈ V1 [t]




[−][1] θ [−][1]

= x0



θ [−][1]



x2 ∈ Mc



=γ x1 θ x0


γ x3 ∈ V1 [g] =θ x3



1 [t] =γ x4 θ x2



x3


x2



γ [−][1] θ [−][1]
x2



γ [−][1]
x6 ∈ U g1



g1 θ= [−][1]



������θ� [−] �� [1] �x [�] 4 ∈ U1 [t]



θ [−][1]



1 [c] γ x2 θ x0



x5 ∈ U1 [c]



= [−][1] x6 γ x2 θ x0



In this case, it is possible for points in V [t]



In this case, it is possible for points in V1 [t] [to] [be] [in] [orbits] [of] [order] [one,] [two,] [or] [three] [under] [the]

action of ⟨ω⟩.



Finally, suppose x0 ∈ V1 [g]



1 [.]



γ [−][1]
1 [g]



x0 ∈ V1 [g]



1 x1 ∈ Mg

�����γ� [−] �� [1] - [�]



θ= [−][1] x1 γ x0 =θ x0



γ [−][1]



1 [t] =γ x3 θ x2



c x3 ∈ U1 [t]

�����θ� [−] �� [1] - [�]



x2 ∈ Mc



θ [−][1]



θ [−][1]



1 [c] γ x2 θ x5 = x0α [x] β [y] ∈ V1 [t]



x4 ∈ U1 [c]



= [−][1] x6 γ x2 θ x5 = x0α [x] β [y] ∈ V1 [t]



x2


x5



γ [−][1]
x6 ∈ U g1



γ= [−][1] x5 θ [−][1] x2 γ x0 =θ x0



g1 θ= [−][1]



Hence, under the action of ⟨ω⟩, we see V1 [g] [is] [also] [a] [set] [where] [orbits] [in] [C] [which] [interesect] [V] 1 [g]

may be of order one, two, or three.

We have now shown that if p ∈ C, then the cardinality of O(p, ω) is one, two, or three. We
conclude that the order of ω divides six.


We have therefore found a contradiction to the existence of our supposed embedding of Z [2] ∗Z
into V ; the element ω is the image of a non-trivial element of Z [2] ∗ Z under an embedding, so ω
must have infinite order. In particular, there are no injections from Z [2] ∗ Z into V .


22


### References


[1] Hannah Abbot-Smith, Collin Bleak, Alison Gordon, Garrett Graham, Jacob Hughes,

Francesco Matucci, and Jenya Sapir, Centralizers in R. Thompson’s group V, (2009), 1–30,
in preparation.


[2] Nathan Barker, k-simultaneous conjugacy problem in Thompson’s group v, Newcastle upon

Tyne, 2009, dissertation, in preparation.


[3] Collin Bleak, Martin Kassabov, and Francesco Matucci, Structure theorems for subgroups

of homeomorphism groups, submitted (2009), 1–28. arXiv:0910.0218.


[4] Matthew G. Brin, Higher dimensional Thompson groups, Geom. Dedicata 108 (2004),

163–192. MR MR2112673 (2005m:20008)


[5] Matthew G. Brin and Craig C. Squier, Groups of piecewise linear homeomorphisms of the

real line, Invent. Math. 79 (1985), no. 3, 485–498.


[6] Robert Fricke and Felix Klein, Vorlesungen ¨uber die theorie der automorphen functionen,

vol. 2, B. G. Teubner, Leipzig, 1912.

[7] E [´] Ghys and V. Sergiescu, Sur un groupe remarquable de diff´eomorphismes du cercle, Com
ment. Math. Helv. 62 (1987), 185–239.


[8] de la Harpe, Topics in geometric group theory, Chicago Lectures in Mathematics, University

of Chicago Press, 2000.


[9] Graham Higman, Finitely presented infinite simple groups, Department of Pure Mathemat
ics, Department of Mathematics, I.A.S. Australian National University, Canberra, 1974,
Notes on Pure Mathematics, No. 8 (1974).


[10] D. E. Holt, S. E. Rees, C. E. R¨over, and R. M. Thomas, Groups with context-free co-word

problem, J. London Math. Soc. 71 (2005), no. 3, 643–657.


[11] J. Lehnert and P. Schweitzer, The co-word problem for the Higman-Thompson group

is context-free, Bull. Lond. Math. Soc. 39 (2007), no. 2, 235–241. MR MR2323454
(2008f:20064)


[12] Olga Patricia Salazar-D´ıaz, Thompson’s group V from a dynamical viewpoint, Binghamton

University, 2006, Dissertation.


[13] Takashi Tsuboi, Group generated by half transvections, Kodai Math. J. 28 (2005), no. 3,

463–482. MR MR2194538


23


