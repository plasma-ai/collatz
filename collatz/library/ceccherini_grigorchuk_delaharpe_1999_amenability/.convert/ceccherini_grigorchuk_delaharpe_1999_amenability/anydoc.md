AMENABILITY AND PARADOXICAL DECOMPOSITIONS FOR PSEUDOGROUPS AND FOR DISCRETE METRIC SPACES

TULLIO CECCHERINI-SILBERSTEIN, ROSTISLAV I. GRIGORCHUK, AND PIERRE DE LA HARPE

Abstract. This is an expostion of various aspects of amenability and paradoxical de- compositions for groups, group actions and metric spaces. First, we review the formalism of pseudogroups, which is well adapted to stating the alternative of Tarski, according to which a pseudogroup without invariant mean gives rise to paradoxical decompositions, and to defining a Følner condition. Using a Hall-Rado Theorem on matchings in graphs, we show then for pseudogroups that existence of an invariant mean is equivalent to the Følner condition; in the case of the pseudogroup of bounded perturbations of the identity on a locally finite metric space, these conditions are moreover equivalent to the negation of the Gromov’s so-called doubling condition, to isoperimetric conditions, to Kesten’s spectral condition for related simple random walks, and to various other conditions. We define also the minimal Tarski number of paradoxical decompositions associated to a non-amenable group action (an integer ≥ 4), and we indicate numerical estimates (Sections II.4 and IV.2). The final chapter explores for metric spaces the notion of supramenability, due for groups to Rosenblatt.

I. Introduction
The present exposition shows various aspects of amenability and non-amenability. Our initial motivation comes from a note on the Banach-Tarski paradox where Deuber, Si- monovitz and S´os indicate one kind of paradoxical decomposition for metric spaces, in relation with what they call an “exponential growth” property [DeSS]. Our first pur- pose is to revisit their work which, in our view, relates paradoxical decompositions with amenability rather than with growth (see in particular Observation 33 below). For this, we recall in Chapter II the formalism of set-theoretical pseudogroups which is arXiv:1603.04212v1 [math.GR] 14 Mar 2016well adapted to showing the many aspects of amenability: existence of invariant finitely additive measures, absence of paradoxical decompositions, existence of Følner sets and isoperimetric estimates. We also state one version of the basic Tarski alternative: a pseu- dogroup is either amenable or paradoxical. In Chapter III, we specialize the discussion to metric spaces and pseudogroups of bounded perturbations of the identity; metric spaces, there, are locally finite (except at the very end of the chapter). On one hand, this is an interesting class, with many examples given by

Date: March 15, 2016. 2000 Mathematics Subject Classification. 43A07, 22F05, 54E40, 05C63. Key words and phrases. amenability, paradoxical decomposition, pseudogroup, metric space. The authors acknowledge support from the Fonds National Suisse de la Recherche Scientifique.

2 T. CECCHERINI-SILBERSTEIN, R.I. GRIGORCHUK, AND P. DE LA HARPE

finitely generated groups. On the other hand, it provides a convenient setting for proving Følner characterization as stated in Chapter II. We discuss also the Kesten characterization in terms of simple random walks. For a group G which is not amenable, we estimate in Chapter IV the Tarski number T (G) ∈ {4, 5,..., ∞}, which indicates the minimal number of pieces involved in a paradox- ical decomposition of G. It is known that T (G) = 4 if and only if G has a subgroup which is free non abelian. We show that one has 5 ≤ T (G) ≤ 34 [respectively 6 ≤ T (G) ≤ 34] for some torsion-free groups [resp. () for some torsion groups] constructed by Ol’shanskii [Ol1], and 6 ≤ T B(m,n) ≤ 14 for B(m,n) a Burnside group on m ≥ 2 generators of odd exponent n ≥ 665 [Ady2]. Building upon the seminal 1929 paper by von Neumann [NeuJ], Rosenblatt has defined for groups a notion of supramenability. He has shown that supramenable groups include those of subexponential growth, and it is not known whether there are others. In Chapter V, we investigate supramenability for pseudogroups and for locally finite metric spaces; in particular, we describe a simple example of a graph which is both supramenable and of superexponential growth. We are grateful to Joseph Dodziuk, Vadim Kaimanovich, Alain Valette and Wolf- gang Woess for useful discussions and bibliographical informations, as well as to Laurent Bartholdi for Presentation 12, Example 74, and his critical reading of a preliminary version of this work. 1

## II. Amenable pseudogroups

## II.1. Pseudogroups

1. Definition. In the present set-theoretical context, a pseudogroup G of transformations of a set X is a set of bijections γ : S → T between subsets S,T of X which satisfies the following conditions (as listed, e.g., in [HS1]):
(i) the identity X → X is in G, (ii) if γ : S → T is in G, so is the inverse γ
−1 : T → S, (iii) if γ : S → T and δ : T → U are in G, so is their composition δγ : S → U, (iv) if γ : S → T is in G and if S ′ is a subset of S, the restriction γ|S ′ : S ′ → γ(S ′ ) is in G,

(v) if γ : S → T is a bijection between two subsets S,T of X and if there exists a finite partition S = ⊔1≤j≤nSjwith γ|Sjin G for j ∈ {1,...,n}, then γ is in G (where ⊔ denotes a disjoint union).
Property (v) expresses the fact that G is closed with respect to finite gluing up; together with (iv), they express the fact that, for a bijection γ, being in G is in some sense a local condition. 1 This post on arXiv is the published version (Proc. Steklov Inst. Math. 224 (1999), 57–97) with the following changes: (i) the caution following Definition 28, (ii) the addition of a missing hypothesis in Proposition 38 (we are grateful to Volker Diekert for having pointed out this omission to us), (iii) the updating of some references, and (iv) the correction of a few minor typos. Moreover, we have collected comments on several items in a new Chapter VI, after the first list of references.

AMENABILITY AND PARADOXICAL DECOMPOSITIONS 3

For γ : S → T in G, we write also α(γ) for the domain S of γ and ω(γ) for its range T. For “a pseudogroup G of transformations of a set X ”, we write shortly “a pseudogroup (G,X)”, or even “a pseudogroup G”.

2. Examples. (i) Any action of a group G on a set X generates a pseudogroup GG,X. More precisely, a bijection γ : S → T is in GG,X if there exists a finite partition S = ⊔1≤j≤nSj
and elements g₁,...,gn∈ G such that γ(x) = gj(x) for all x ∈ Sj,j ∈ {1,...,n}. If there
exists such a γ, the subsets S,T of X are sometimes said to be G-equidecomposable (or “endlich zerlegungsgleich” in [NeuJ]). In case G = X acts on itself by left multiplications, we write GG instead of GG,G. (ii) Piecewise isometries of a metric space X constitute a pseudogroup P iIs(X), gener- ated (in the obvious way) by the partial isometries between subsets of X. Observe that it may be much larger than the pseudogroup associated as in the previous example with the group of isometries of X; see for example the metric space obtained from the real line by gluing two hairs of different length at two distinct points of the line. (iii) For a metric space X, the pseudogroup W (X) of bounded perturbations of the identity consists of bijections γ : S → T such that supx∈Sd(γ(x),x) < ∞. In agreement with the main example of [DeSS], we like to call W (X) the pseudogroup of wobbling bijections; the notion seems to come from the important work by Laczkovich [Lacz]. See also Item 0.5.C1′′ in [Gro3]. (iv) Given a pseudogroup G of transformations of a set X and a subset A of X, the set of bijections γ ∈ G with α(γ) ⊂ A and ω(γ) ⊂ A constitute a pseudogroup of transformations of A, denoted below by G(A).

(v) From a pseudogroup (G,X) and an integer k ≥ 1, one obtains a pseudogroup Gkof
transformations of the direct product Xkof X and {1,...,k}, generated by the bijections of the form { ′ S × {j} −→ T × {j }

(x,j) 7−→ (γ(x),j ′ )

where γ : S → T is in G and 1 ≤ j,j ′ ≤ k.

3. Remarks. The above notion of pseudogroup of transformations is strongly motivated by the study of Banach-Tarski paradoxes, as shown by the first three observations below.
(i) The very definition of a paradoxical decomposition with respect to a group action
involves the associated pseudogroup as in Example 2.(i). (ii) Pseudogroups are easily restricted on subsets as in Example 2.(iv). This is important for the study of supramenability (see Chapter V below). (iii) Pseudogroups are easily induced on oversets, as in Example 2.(v). This is useful in the setting of a pseudogroup constituted by bijections with domains and range required to be in a given algebra (or σ-algebra) of subsets of X (for example the measurable sets of a measure space), and in corresponding variations on the Tarski alternative [HS1].

(iv) For a pseudogroup (G,X), the set { ∣} R = (x,y) ∈ X × X ∣ there exists γ ∈ G such that x ∈ α(γ) and y = γ(x)

is an equivalence relation. A natural problem is to study the existence of measures µ on X such that, for each measurable subset A of X of measure zero, the saturated set {x ∈ A | there exists a ∈ A with (x,a) ∈ R} has also measure zero, see [CoFW], [Kai2], [Kai3].

(v) In a topological context, Conditions (iv) and (v) in Definition 1 are usually replaced
by a condition involving restrictions to open subsets; see [Sac] and page 1 of [KoNo]. (vi) Consider a metric space X, the pseudogroup W (X) of Example 2.(iii), and a sub- space A of X. It is then remarkable (though straightforward to check) that the pseudogroup W (A) coincides with the restriction of W (X) to A in the sense of Example 2.(iv).

II.2. Amenability and paradoxical decompositions-the Tarski alternative

Let (G,X) be a pseudogroup. We denote by P (X) the set of all subsets of X.

4. Definitions. A G-invariant mean on X is a mapping µ : P (X) → [0, 1] which is (fa) finitely additive:
()µ(S¹ ∪(S₂) = ) µ(S₁) + µ(S₂) for S₁,S₂ ⊂ X with S₁ ∩ S₂ = ∅, (in) invariant: µ ω(γ) = µ α(γ) for all γ ∈ G, (no) normalized: µ(X) = 1.

More generally, for A ⊂ X, a G-invariant mean on X normalized on A is a mapping µ : P (X) → [0, ∞] which satisfies Conditions (fa) and (in) above, as well as

(no ′ ) µ(A) = 1.

The pseudogroup G is amenable if there exists a G-invariant mean on X, and the triple (G,X,A) is amenable if there exists a G-invariant mean on X normalized on A. These notions are essentially due to von Neumann [NeuJ].

5. Definition. A paradoxical G-decomposition of X is a partition X = X₁ ⊔ X₂ such that there exist γj∈ G with α(γj) = Xjand ω(γj) = X (j = 1, 2). A pseudogroup (G,X) is paradoxical if it has a paradoxical G-decomposition, or equiva- lently (because of Theorem 7 below) if it is not amenable.
6. Remarks. (i) There cannot exist such paradoxical G-decomposition if G is amenable. This is obvious, because (with the notation of Definitions 4 and 5) one cannot have 1 = µ(X) = µ(X₁) + µ(X₂) = 2 ! It is remarkable that there is no further obstruction, as Theorem 7 shows. (ii) Let G and H be two pseudogroups of transformations of the same set X, with G ⊂ H. If H is amenable, then so is G; if G is paradoxical, then so is H. This will be used for example in the proof of Theorem 25 (Item 36).
!! (iii) In short-hand, Definition 5 reads 2[X] = [X]. It has variations in the literature; for !! example, one may ask (n + 1)[X] ≤ n[X], or more precisely:

there exists an integer n ≥ 1 and elements γ₁,...,γN∈ G such that ∑ k |{j ∈ {1,...,N} | x ∈ α(γj)}| ≥ n + 1 for all x ∈ X, namely j=1 [α(γj)] ≥ (n + 1)[X], and ∣ ∣ ∑ k ∣ {j ∈ {1,...,N} | x ∈ ω(γ j )} ∣ ≤ n for all x ∈ X, namely [ω(γj)] ≤ n[X]. j=1 Then Remark (i) still holds for the same obvious kind of reason. Indeed, the variation is equivalent to Definition 5, as can be seen either with manipulations `a la Cantor-Bernstein (see for example [HS1]) or as a consequence of the following theorem.

7. Theorem (Tarski alternative). Let G be a pseudogroup of transformations of a set
X. Exactly one of the following holds:
- either G is amenable,
- or there exists a paradoxical G-decomposition of X.
Let moreover A be a non-empty subset of X and let G(A)be the pseudogroup obtained by restriction of G, as in Example 2.(iv). Exactly one of the following holds:

- either there exists a G-invariant mean on X normalized on A,
- or there exists a paradoxical G(A)-decomposition of A. The theorem originates in Tarski’s work: see [Tar3], as well as earlier papers by Tarski
([Tar1], [Tar2]). One proof for pseudogroups has been written up in [HS1]. Its starting point is an application of the Hahn-Banach theorem, to the Banach space ℓ ∞

(X) of bounded real-
valued functions on ()X, to the subspace () d ∞

(X) of finite linear combinations of functions
of the form χ ω(γ) − χ α(γ) for some γ ∈ G (where χ(A) denotes the characteristic function of A), and to the open cone C of functions F ∈ ℓ ∞

(X) such that infx∈XF (x) > 0;
one has to observe that G has an invariant mean if and only if d ∞

(X) ∩ C = ∅. This
proof uses also ideas of Banach, Cantor-Bernstein, Hausdorff, K¨onig, Kuratowski and von Neumann. We give here another proof, based on what we call the Hall-Rado theorem (Theorem

35), which is essentially the “K¨onig theorem” of [Wag]. More precisely, the first statement of Theorem 7 is a straightforward consequence of Theorem 25 and Theorem 32, and the second statement follows (see the sketch below). Much more complete information on all this can be found in Wagon’s book (see [Wag], in particular Corollary 9.2 on page 128). Important more recent work in this area include [DouF]. Let us sketch the proof of the second statement of the theorem. Assume that the pseudogroup G(A)is not paradoxical, so that, by the first statement, there exists a G(A)- invariant mean µA: P (A) → [0, 1]. Define then a mapping µ : P (X) → [0, ∞] as follows; for a subset Y of X, if there exists a partition Y = ⊔1≤j≤nYj
∑ and elements γ₁ : Y₁ → n
B₁,...,γn: Yn→ Bnin G with B₁,...,Bn⊂ A, then set µ(Y) =
j=1 µA(Bj); otherwise, set µ(Y) = ∞. Then one checks that µ is well defined and that it is a G-invariant mean on X normalized on A.

8. Remark. A famous theorem of E. Hopf can be expressed very much like Tarski’s alternative. Let T : X −→ X be an ergodic non-singular transformation of a finite probability space (X, B,m), with m non-atomic. Let [[T]] denote the set of all 1-1 non-singular transforma- tions φ : U → V such that φ(x) belongs to the T -orbit of x for all x ∈ U (with U,V ∈ B); this [[T]] is the full groupoid of T of Katznelson and Weiss [KaWe, page 324]. For two measurable subsets A,B of X, say that A is dominated by B, and write A ≺ B, if there exists a measurable subset B
′ of B with m(B \ B ′

)>0 and a bijective transformation
φ : A −→ B ′ in [[T]].

Hopf alternative. (i) In the situation above, exactly one of the following holds:

- there exists a T -invariant probability measure on (X, B) equivalent to m,
- one has X ≺ X.
(ii) Also, exactly one of the following holds:

- there exists a T -invariant infinite measure on (X, B) equivalent to m,
- one has X ≺ X, and there exists A ∈ B with m(A) > 0 such that A is not dominated
by A.

In other words, (i) says that there is a finite invariant measure in the measure class m if and only if X itself is not “Hopf-compressible”, and (ii) that there is an infinite invariant measure in the measure class m if and only if X is Hopf-compressible and some measurable subset of X of positive measure is not Hopf-compressible [Weis]. If there exists a T -invariant probability measure [respectively infinite measure] on (X, B) equivalent to m, then T is said to be of type II₁ [resp. of Type II∞].

## II.3. The case of groups

For any group G, we consider first the pseudogroup GG which is associated with the action of G on itself on the left, as in Example 2.(i). Let now G be a group generated by a finite set S. Let ℓS:G→N denote the corre- sponding word length function; thus ℓSassociates with g ∈ G the smallest integer n ≥ 0 for which there exist s₁,...,sn∈ S ∪ S −1 with g = s₁...sn. Let dLand dRdenote respectively the left and right invariant metrics on G defined by ( −1 ) dL(x,y) = ℓSx y ( −1 ) dR(x,y) = ℓSxy

for all x,y ∈ G. Besides GG, we consider also the pseudogroup P iIs(G) of piecewise isometries of the metric space (G,dL), as in Example 2.(ii), as well as the pseudogroup W (G) of bounded perturbations of the identity of the metric space (G,dR), as in Example 2.(iii). It is easy to check that the pseudogroup W (G) does not depend on the choice of S.

9. Observation With the notation above, one has GG = W (G) for any finitely generated group G.

Proof. It is obvious that GG ⊂ W (G). Conversely, let γ : U → V be in W (G). Set

k = sup dR(γ(x),x) x∈U B = { g ∈ G | ℓS(g) ≤ k}

and observe that B is a finite subset of G. For each g ∈ B, set

Ug= { x ∈ U | γ(x) = gx}.

One has U = ⊔g∈BUgand γ(x) = gx for all x ∈ Ug. Hence γ ∈ GG.

It is clear that GG ⊂ P iIs(G). It is also clear that GG 6= P iIs(G) in general (example: for G = Z generated by {1}, the isometry n 7→ −n is not in GZ).

10. Definition. A group G is amenable if the pseudogroup GG is amenable. If G is finitely generated, the previous observation shows that one may equivalently define G to be amenable if the pseudogroup W (G) is amenable.
11. On the class of amenable groups. Amenability may be viewed as a finiteness condition. One of the main problems is to understand various classes of amenable groups, for example those which are finitely generated or finitely presented. (Recall that a group is amenable if and only if all its finitely generated subgroups are amenable; see Theorem
1.2.7 in [Gre1] and Observation 19 below.) The following question, implicit in [NeuJ], was formulated explicitely by Day, at the end of Section 4 in [Day1]: does every non-amenable group contain a free group on 2 generators? As much as we know and despite several misleading allusions in the literature to some “von Neumann conjecture”, von Neumann himself has never conjectured that a non-amenable group should contain a non-abelian free subgroup! Day’s question was answered negatively by A. Yu. Ol’shanskii [Ol1], Adyan [Ady2] and Gromov [Gro2, Corollary 5.6.D]; the first two use cogrowth criteria (see Item 52 below) and Gromov uses Property (T). For infinite groups, this Property (T) of Kazhdan [Kaz] is (among other things) a strong form of non-amenability: see [Sch] and [CoWe]. However, when restricted to the class of linear groups (i.e. of groups which have faithful finite- dimensional linear representations), Day’s question can be answered positively: this follows from an important result due to Tits [Tit].
M. Day has defined the class EG of “elementary amenable groups”, which is the small-
est class of groups which contains finite groups and abelian groups, and which is closed under the four operations of (i) taking subgroups, (ii) forming factor groups, (iii) group extensions and (iv) upwards directed unions. He has asked (again in [Day1]) whether the class EG coincides with the class AG of all amenable groups (see also [Cho]). Today, we know that there are finitely generated groups in AG which are not in EG; this has first been shown using growth estimates ([Gri2], [Gri3]), and more recently by an elegant argument of Stepin (see [Ste], based on [Gri2]).

One knows also finitely presented groups in AG which are not in EG; more precisely, the finite presentation 〈 ∣ 〉 ∣ a² = b² = c² = d² = bcd = (ad) 4 = (adacac) 4 = 1 G = a,b,c,d,t ∣∣ −1 −1 −1 −1 t at = aca t bt = d t ct = b t dt = c

defines an amenable group which is not elementary amenable ([Gri6], [Gri7]).

12. Bartholdi’s presentation. It has later been shown that the group G of [Gri6] has a presentation with two generators only (namely a and t) and four relations of total length 109 = 2 + 19 + 32 + 56. Here are Bartholdi’s computations, where T stands for t
−1. The relations c = aTata, d = tcT and b = Tct show first that the relations c² = d² = b² = 1 may be deleted in the presentation above, and second that the generators b,c,d may also be deleted. Thus 〈 ∣ 〉 ∣ a² = TctctcT = (atcT) 4 = (atcTacac) 4 = 1 G = a,t ∣∣ 2 2 T ct = tcT

where c holds for aTata. The relation TctctcT = 1 implies T²ctctc = 1 = tcT²ctc (by conjugation), hence also (using c −1 = c) ( 2 )( 2

)−1 2 2 −1
1 = T ctctc tcT ctc = T ct (tcT)

using free simplifications, so that the relation T²ct² = tcT may also be deleted. Finally, one observes that atcT is conjugate to Tatc = (Tata) 2 so that (atcT) 4 = 1 may be written (Tata) 8 = 1, and one observes also that atcTacac is equal to ataTataTaaTataaaTata, so is conjugate to T²ataTat²aTata. One obtains finally Bartholdi’s presentation 〈 ∣ 〉 ∣ G = a,t ∣∣ a² = TaTatataTatataTataT = (Tata) 8 = (T²ataTat²aTata) 4 = 1.

13. Categorical considerations. For a given integer k, let Fkbe the free group on k generators {s₁,...,sk} and let Xkdenote the space of all marked groups on k generators, namely of all data Fk։ Γ, where ։ indicates a homomorphism onto. There is an appropriate topology on Xk, for which two quotients π : Fk։ Γ and π
′ : Fk։ Γ ′ are “near” each other if the corresponding Cayley graphs have balls of “large” radius around the unit element which are isomorphic. This makes Xka compact space; one shows for example that the closure of the subset of Xkcorresponding to finite groups contains the subset of Xkcorresponding to residually finite finitely generated groups. For details, see [Gri2], [Cha] and [Ste]. It would be interesting to find pairs (Y,Z) where

- Y is a compact subspace of Xk,
- Z is a “small” (e.g. countable) subset of Y, consisting of amenable groups,
- Y \ Z consists of non-elementary amenable groups, or more generally the set of elementary amenable groups in Y \ Z is of first category.

The point is that the space Y contains a dense Gδconsisting of amenable groups which are not elementary amenable. (As usual a Gδin Y is a countable intersection of open subsets of Y.) One such pair has been constructed in [Gri2] and analyzed in [Ste], with Z a countable set of virtually 2-step solvable groups and with Y \ Z consisting of infinite torsion groups. Understanding other such pairs would probably help us understanding the closures of AGk and of EGkin Xk, where AGk[respectively EGk] denotes the subspace of Xkcontaining marked groups π : Fk։ Γ with Γ amenable [resp. elementary amenable].

14. Variation on one question of Day. Let us denote by BG the smallest class of groups containing finitely generated groups of subexponential growth (see Definition 64) and closed with respect to the four operations of Day listed in 11 above, namely with respect to (i) taking subgroups, (ii) forming factor groups, (iii) group extensions and (iv) upwards directed unions. Question: does one have BG=AG ?
15. Other definitions of amenability for groups; topological groups. The natural setting for amenability of groups is that of topological groups, mainly locally compact groups. A substantial part of the theory consists in showing the equivalence of a large number of definitions. Let G be a Hausdorff topological group. Denote by C
b

(G) the Banach space of bounded
continuous functions from G to C, with the supremum norm. For ξ ∈ C b

(G) and g ∈ G,
letgξ ∈ C b

(G) be the function x → f (g
−1

x). Denote by UC
b

(G) the closed subspace of
C b

(G) of functions ξ for which the mapping g 7→gξ from G to C
b

(G) is continuous. The
following are known to be equivalent (see Theorem 3 in [Day2] and Theorem 4.2 in [Ric2]):

- there exists a left-invariant mean on UC
b

(G),
- any continuous action G×Q → Q of G by affine transformations of a non-empty compact convex subset Q of a Hausdorff locally convex topological vector space has a fixed point. The group G is amenable if these properties hold. In case G is assumed to be locally compact, here is a short list of other equivalent properties:
- there exists a left-invariant mean on C
b

(G),
- there exists a left-invariant mean on L
∞

(G),
- the unit representation of G is weakly contained in the left regular representation of G on L²(G),
- for any continuous action G × X → X of G by homeomorphisms of a non-empty compact space X, there exists a G-invariant probability measure on X. The last point, on G-invariant measures, goes back to a paper by Bogolyubov, see [Bogl], quoted by Anosov [Ano]. This paper, published in Ukrainian in 1939, has remained un- noticed; the paper does not quote von Neumann [NeuJ], and it is conceivable that Bo- golyubov has introduced independently the notion of amenability. About relations between amenability, growth and existence of invariant measures, we would also like to quote [Bekl].

The list above is very far from being complete! (See 16; other items could be: several formulations of the Følner property for locally compact groups, the Reiter-Glicksberg prop- erty, the existence of approximate units in the Fourier algebra, ...) See, e.g., the books [Gre1], [Pat] and [Wag], as well as [Rei, Chapter 8], [Eym2], [Zim, Chapter 4], [Wag, in particular Theorem 10.11] and [Lub, Chapter 2]. In case of a countable group (with the discrete topology), here is the most recent characterization of amenability with which one of the authors has been involved: a countable group G is amenable if and only if, for any action of G by homeomorphisms on the Cantor discontinuum K, there exists a probability measure on K which is invariant by G [GiH2].

We would like to point out that some attention has been given to topological groups which are not locally compact (in [Ric2, Section 4] among other places). For example, let U (H)stbe the group of unitary operators on a separable infinite dimensional Hilbert space H, with the strong topology; then U (H)stis amenable, namely there exists a left invariant mean on UC b (U (H)st), but there does not exist any left invariant mean on C b (U (H)st) [Har1, Har2]. Moreover, this group does have closed subgroups which are not amenable; indeed, if H = ℓ²(Fn) for a free group Fnof rank n ≥ 2, then U (H)sthas clearly a discrete subgroup isomorphic to Fn, as observed in [Har3]. Here is another example involving non locally compact topologies; let G be the group of real points of an R-algebraic group and let Γ be a subgroup of G which is dense for the Zariski topology; if Γ is amenable, so is G (see [Moo], and Theorem 4.1.15 in [Zim]).

Let us mention the following: for a locally compact group G which is almost connected (this means that the quotient of G by the connected component of 1 is compact), the three properties G is amenable, G does not contain a discrete subgroup which is free on 2 generators, G/r(G) is compact, are equivalent. This is due to Rickert: Theorem 5.5 in [Ric2], building on [Ric1]; see also Theorem 3.8 in [Pat]. Recall that the solvable radical r(G) of a locally compact group G is the largest connected closed normal solvable subgroup of G [Iwa]. (One may define similarly the amenable radical of G as the largest amenable closed normal subgroup of G; see Lemma 1 of Section 4 in [Day1] and Proposition 4.1.12 in [Zim].) This result of Rickert reduces in some sense the problem of understanding the class of amenable locally compact groups to totally disconnected groups; we believe moreover that the most important (and difficult) part of the problem is that which concerns finitely generated groups.

16. Cohomological definitions of amenability. There are various (co)homological characterizations of amenability. One is that of Johnson: a group G is amenable if and only if H¹(ℓ¹(G),M
∗ ) is reduced to {0} whenever M ∗ is a G-module dual to some Banach G-module M [Joh]. It follows that the bounded cohomology of an amenable group is always reduced to {0}; this is given

by Gromov (Section 3.0 in [Gro1]) together with a reference to an unpublished explanation of Philip Trauber-hence the name “Trauber theorem”. Another one is in terms of “uniformly finite homology”; it applies to finitely generated groups, and indeed to metric spaces in a much broader class. Such a space X is not uf amenable if and only if the group H₀ (X) is reduced to {0} (in this statement, one may take R as coefficients, or equivalently Z); this is one way to express that the Følner condition does not hold in X [BlW1]. It seems also appropriate to quote here a theorem of Brooks: let G be the covering group of a normal covering M of a compact manifold X; then G is amenable if and only if 0 is in the spectrum of the Laplace-Beltrami operator acting on the space of square-integrable functions on M (see [Bro], or the exposition in [Lot]). There are other conditions in terms of other “coarse” (co)homology theories of the groups, or in terms of K-theory of appropriate algebras associated with the group (see various papers by G. Elek, including [Ele2]). Let us mention that there are interesting cohomological consequences of amenability. For example, let G be a group which has an Eilenberg-MacLane space K(G, 1) which is a finite complex; if G is amenable, then G has Euler characteristic χ(G) = 0 (a particular case of Corollary 0.6 of Cheeger and Gromov [ChGr], who use ℓ²-cohomology methods, and also a result of B. Eckmann, who uses other methods [Eck]). Also, let G be the fundamental group of some closed 4-manifold M; if G is infinite and amenable, then χ(M) ≥ 0 [Eck].

17. Variations on amenability of groups. There are standard variations on the pseudogroup GG and the notion of amenability. One is to consider the pseudogroup GG×Gassociated as in Example 2.(i) with the action of G × G on G defined by (x,y) ◦ g = xgy
−1. It is classical that GG×Gis amenable if and only if GG is amenable. In other words: G has a left invariant mean if and only if G has a two-sided invariant mean (Lemma 1.1.1 and Lemma 1.1.3 in [Gre1]). Another variation is to consider the action of G on G \ {1} defined by x ◦ g = xgx −1

and the notion of inner amenability for a group. It is obvious that an amenable group is inner amenable. Straightforward examples (such as non-trivial direct products of free groups and amenable groups) show that there are non-amenable groups which are inner amenable. More on this in [BeHa], [Eff], [GiH1] and [HS2]. A third variation is to consider a subgroup H of G and the pseudogroup GG/H associated with the natural action of G on G/H. The subgroup H is said to be co-amenable in G if GG/H is amenable. There is a comprehensive analysis of this notion in [Eym1]; see also [Bekk], in particular Theorem 2.3. In case G = Fmis a free group of finite rank, a criterion for co-amenability of a subgroup in terms of cogrowth is given in [Gri1] (see Item 52 below). One may generalize actions of G on G/H to actions of G on locally compact spaces; co- amenability of H is then a particular case of a notion of amenability for actions known as amenability in the sense of Greenleaf [Gre2]. The notion of amenability for a group and that of co-amenability for a subgroup may both be viewed as particular cases of a notion for G-mappings, for which we refer to [AnaR]. In case of a group G with the discrete topology, it can be defined as follows. Let X,Y be

two Borel spaces given with measure classes µ,ν and with actions of G by non-singular invertible Borel mappings, and let φ : X → Y be a surjective Borel mapping such that φ∗(µ) = ν; thus there is a canonical linear isometric mapping by which we identify the Banach space L ∞ (Y,ν) with a closed G-invariant subspace of L ∞ (X,µ). Say the mapping φ is amenable if there exists a G-equivariant linear mapping E : L ∞ (X,µ) → L ∞ (Y,ν) which is a conditional expectation, namely which is positive and which restricts to the identity on L ∞ (Y,ν). Example 1: X=G and Y is reduced to one point; then X → Y is amenable if and only if G is amenable. Example 2: X = G/H for a subgroup H of G and Y is reduced to a point; then X → Y is amenable if and only if H is co-amenable in

G. Example 3: X = G×Z for a G-space Z (with G acting from the left on itself and diagonally on the product G × Z); then the projection G × Z → Z is amenable if and only if the action of G on Z is amenable in the sense of Zimmer [Zim, Section 4.3]. There are other notions, including the three following ones: K-amenability [Cun], weak amenability `a la Cowling-Haagerup [CowH], and a-T-menability `a la Gromov. (See 7.A and 7.E in [Gro3], and [BekCV]; in fact Gromov rediscovered the class of groups having “Property 3B” of Akemann and Walter in [AkWa].)
II.4. Tarski number of paradoxical group actions

Consider more generally the pseudogroup GG,X associated with a group action G × X → X (see again Example 2.(i)).

18. Definition. For γ : S → T in GG,X, define the Tarski number of γ as the small- est “number of pieces” n such that there exists a partition S = ⊔1≤j≤nSjand elements
g₁,...,gnin G with γ(x) = gj(x) for all x ∈ Sj,j ∈ {1,...,n}.
The Tarski number of a paradoxical GG,X -decomposition ⊔ X = X₁ X₂, γ₁ : X₁ → X, γ₂ : X₂ → X

as above is the sum of the Tarski number of γ₁ and of that of γ₂. It is clear that such a sum is an integer ≥ 4. When GG,X is not amenable, we define the Tarski number T (G,X) of the action G×X → X as the minimum of the Tarski numbers of the paradoxical GG,X -decompositions of X; when GG,X is amenable, we set T (G,X) = ∞. For a group G acting on itself by left multiplication, we write T (G) rather than T (G,G).

19. Observation. Let G be a group given together with a subgroup G
′ and a quotient group G ′′. It is straightforward that one has T (G) ≤ T (G ′ )

T (G) ≤ T (G ′′ ).

For example, for the first of these inequalities, view G as a disjoint union of cosets of G ′. Each group G has a finitely generated subgroup G ′ such that T (G ′ ) = T (G). Indeed, assuming G to be non-amenable, consider a paradoxical decomposition

G=X₁ ⊔... ⊔ Xm⊔ Y₁... ⊔ Yn= g₁X₁ ⊔... ⊔ gmXm= h₁Y₁ ⊔... ⊔ hnYn

containing m + n = T (G) pieces (where X₁,...,Xm,Y₁,...,Ynare subsets of G and
g₁,...,gm,h₁,...,hnare elements of G). Let G
′ be the subgroup of G generated by
{g₁,...,gm,h₁,...,hn}. Set X
i′ = Xi∩ G ′ for all i ∈ {1,...,m} and Y j′ = Yj∩ G ′ for all j ∈ {1,...,n}. Then

G ′ = X 1′ ⊔... ⊔ X m ′ ⊔ Y 1′ ... ⊔ Y n′ = g₁X 1′ ⊔... ⊔ gmX m ′ = h₁Y 1′ ⊔... ⊔ hnY n′

so that T (G ′ ) ≤ T (G). With the first inequality of the present observation, this shows that T (G ′ ) = T (G). (One may observe a fortiori that X 1′ ,...,Y n′ are non-empty.) It follows that one has ( ′ ) T (G) = inf T (G)

where the infimum is taken over all finitely generated subgroups G ′ of G. It should be interesting to study how the Tarski number behaves with respect to other group theoretical constructions such as extensions and HNN-constructions. In particular, for the latter, we have in mind some presentations of the Richard Thompson’s F group [CaFP]; recall that F is a group which does not have non-abelian free subgroups, which is an HNN-extension of itself [BrGe], that F is inner-amenable [Jol], that F has non-abelian free subsemigroups so that it is not supramenable (see Chapter V below), and that one does not know whether F is amenable or not.

20. Proposition (Jonsson, Dekker). For a group G, one has T (G) = 4 if and only
if G contains a non-abelian free subgroup.

Proof. For the free group F₂ on 2 generators g and h, it is classical that T (F₂) = 4; see,

e.g., Figure 4.1 in [Wag]. We recall this as follows. Set
() A₁ = W g ( −1 ) A₂ = W g () { −1 −2 } B₁ = W h ∪ 1,h,h,... ( −1 ) { −1 −2 } B₂ = W h r h,h,...

where W (x) denotes the subset of F₂ consisting of reduced words on {g,h} with x as first letter on the left, for x ∈ {g,g −1 ,h,h −1 }. Then ⊔ ⊔ ⊔ ⊔ ⊔ F₂ = A₁ A₂ B₁ B₂ = A₁ gA₂ = B₁ hB₂.

It follows that T (F₂) = 4. Observation 19 shows that T (G) = 4 for any group G containing a subgroup isomorphic to F₂.

Conversely, let G be a group with T (G) = 4, so that there exist subsets X₁,X₂,Y₁,Y₂ and elements g₁,g₂,h₁,h₂ in G such that ⊔ ⊔ ⊔ ⊔ ⊔ G=X₁ X₂ Y₁ Y₂ = g₁X₁ g₂X₂ = h₁Y₁ h₂Y₂.

−1 −1 Set g = g₁ g₂ and h = h₁ h₂. Then, one has successively ⊔ ⊔ X₁ = G r gX₂ = gX₁ gY₁ gY₂

X₁ ⊃ gX₁ ⊃ ... ⊃ g k−1 X₁ ⊃ g k Yj(k ≥ 1 and j = 1, 2) ⊔ ⊔ X₂ = G r g −1 X₁ = g −1 X₂ g −1 Y₁ g −1 Y₂

X₂ ⊃ g −1 X₂ ⊃ ... ⊃ g −k+1 X₂ ⊃ g −k Yj(k ≥ 1 and j = 1, 2)

so that

g k Yj⊂ X₁ ∪ X₂ for all k ∈ Z, k 6= 0 and j = 1, 2.

## One has similarly

h k Xj⊂ Y₁ ∪ Y₂ for all k ∈ Z, k 6= 0 and j = 1, 2.

Hence g and h generate in G a free subgroup of rank 2, by a classical lemma going back es- sentially to F. Klein, and sometimes known as the “table-tennis lemma” (see, e.g., [Har4]). The argument above is our rephrasing of the proof of Theorem 4.8 in [Wag].

Proposition 20 is an unpublished work from the 40’s by B. Jonsson (a student of Tarski) and is a particular case of results of Dekker published in the 50’s. For precise references, see the Notes of Chapter 4 in [Wag]. Let us also mention that, for a group G containing a non abelian free group and for an action G × X → X with stabilizers {g ∈ G | gx = x} which are abelian for all x ∈ X, the corresponding Tarski number is also given by T (G,X) = 4 (Theorem 4.5 in [Wag]).

21. Proposition. For a non-amenable torsion group G, one has T (G) ≥ 6. Proof. By Proposition 20 we know that T (G) ≥ 5. We assume that T (G) = 5, and we will reach a contradiction. The hypothesis implies that there exist subsets X₁,X₂,Y₁,Y₂,Y₃ and elements g₁,g₂,h₁,h₂,h₃ in G such that
⊔ ⊔ ⊔ ⊔ ⊔ ⊔ ⊔ G=X₁ X₂ Y₁ Y₂ Y₃ = g₁X₁ g₂X₂ = h₁Y₁ h₂Y₂ h₃Y₃.

Let n denote the order of g + g1−1g₂. As in the proof of Proposition 11, one has ( ⊔ ⊔) X₁ ⊃ gX₁ ⊃ ... ⊃ g n−1 X₁ ⊃ g n Y₁ Y₂ Y₃.

But now g n = 1 and this is absurd. Hence T (G) > 5.

22. Question. Does there exist a group G with Tarski number T (G) equal to 5 ? to 6 ? More generally, what are the possible values of T (G) ?

## II.5. Følner condition for pseudogroups

Let (G,X) be a pseudogroup of transformations. For a subset R of G and a subset A of X, we define the R-boundary of A as { ∣} ∣ there exists ρ ∈ R ∪ R−1 such that ∣ ∂RA = x ∈ X r A ∣. ∣ x ∈ α(ρ) and ρ(x) ∈ A

23. Definition. The pseudogroup (G,X) satisfies the Følner condition if
for any finite subset R of G and for any real number ǫ > 0

there exists a finite non-empty subset F = F (R,ǫ) of X

such that |∂RF | < ǫ|F |

where |F | denotes the cardinality of the set F.

24. Ahlfors and Følner. Ideas underlying the Følner condition go back at least to Ahlfors. (Følner does not refer to this work.) Ahlfors defines an open Riemann surface S to be regularly exhaustible if, for some appropriate metric g in the conformal class defined by the complex structure of S, there exists a nested sequence Ω₁ ⊂ Ω₂ ⊂ ... of domains
⋃ with smooth boundaries such that n≥1 Ωnis the whole surface and such that

|∂Ωn|g lim = 0 n→∞ |Ωn|g

where |Ω|gdenotes the area of a domain Ω and where |∂Ω|gdenotes the length of its boundary, both with respect to g. (A lemma of Ahlfors shows that this does not depend on the choice of g.) These sequences may be used to define averaging processes, as Ahlfors did first and as Følner did later. Using this notion, Ahlfors has developped a geometric approach to the Nevanlinna theory of distribution of values of meromorphic functions, known as Ahlfors theory of covering surfaces. In particular, he gave a generalization of the second main theorem of Nevanlinna on defect. (See Section 25 in Chapter III of [Ahl]; see also Chapter XIII in [Nev], Chapter 5 in [Hay], Theorem 6.5 on page 1223 of [Oss], [Sto] and [ZoK].) Amenability of coverings of Riemann surfaces can also be expressed in terms of Te- ichm¨uller spaces [McM2].

25. Theorem. A pseudogroup of transformations is amenable if and only if it satisfes the Følner condition. Følner’s original proof (for a group acting on itself by left multiplications) goes back to 1955 [Fol]. The proof has been simplified by Namioka [Nam] (who generalized Følner’s result to one-sided cancellative semigroups), and extended to group actions by Rosenblatt [Ros1]; the best place to read it is probably Section 2.1 of [Co1]. In case of a group G acting by conjugation on G r {1}, the proof can also be found in [BeHa], and it applies verbatim to an action of G on any set X. All these references use essentially techniques

of functional analysis. (See also Wagon’s comment about the implication (6) =⇒ (1) in Theorem 10.11 of [Wag].) The proof below, in Items 26 and 36, uses completely different techniques.

26. Beginning of the proof of Theorem 25. We prove here the implication “Følner condition ⇒ existence of an invariant mean”. Let M(X) denote the set of all means on X, namely of all finitely additive probability measures on X (see Conditions (fa) and (no) in Definition 4). Let ℓ
∞

(X) denote the
Banach space of all bounded functions on X, with the norm of uniform convergence; it is standard² that M(X) can be identified with a subset of the unit ball in the dual space of ℓ ∞

(X). It is also standard that the weak
∗ -topology makes M(X) into a compact space. For each finite non-empty subset F of X, we consider the mean   P (X ) −→ [0, 1] µF: |A ∩ F |  A 7−→ |F | in M(X). Consider also the set

N = { (R,ǫ) |R ⊂ G is finite, and ǫ ∈ R, ǫ > 0}

ordered by (R,ǫ) ≤ (R ′ ,ǫ ′ ) if R ⊂ R ′ and ǫ ≥ ǫ ′. Notation being as in Definition 23 of the Følner condition (which is now assumed to hold), ()

(∗) µF (R,ǫ)
(R,ǫ)∈N becomes a net. By compacity of M(X), this net has a cluster point, say µ (we use the terminology of [Kel, Chapter 2]). The proof consists in showing that µ is G-invariant; in other words, given a subset () A of X and a transformation γ in G with A ⊂ α(γ), one has to show that µ γ(A) = µ(A). We choose a number δ > 0. As µ is a cluster point of the family (∗), there exists (R,ǫ) ∈ N such that

(i) (R,ǫ) ≥ ({γ},δ), i.e., R ∋ γ and ǫ ≤ δ, (ii) |µF (R,ǫ)(A) − µ(A)| ≤ δ, ∣ () ()∣
(iii) ∣µ F (R,ǫ)γ(A) − µ γ(A) ∣ ≤ δ. From now on, we write F instead of F (R,ǫ). Define

Ai,i= { a ∈ A | a ∈ F and γ(a) ∈ F } = A ∩ F ∩ γ −1

(F),
Ai,o= { a ∈ A | a ∈ F and γ(a) ∈ ∂RF } = A ∩ F ∩ γ −1 (X r F),

Ao,i= { a ∈ A | a ∈ ∂RF and γ(a) ∈ F } = A ∩ (X r F) ∩ γ −1

(F),
Ao,o= { a ∈ A | a /∈ F and γ(a) ∈/ F } = A ∩ (X r F) ∩ γ −1 (X r F)

2 See footnote 37 in [NeuJ], where von Neumann refers in turn to Lebesgue’s “Le¸cons sur l’int´egration” (1905).

(think of “inside” for “i” and of “outside” for “o”). Observe that A = Ai,i⊔Ai,o⊔Ao,i⊔Ao,o, with the first three sets being finite. Observe also that (iv) A∩F = Ai,i⊔ Ai,oso that |A ∩ F | = |Ai,i| + |Ai,o|

(v) γ induces a bijection Ai,i⊔ Ao,i→ γ(A) ∩ F so that |γ(A) ∩ F | = |Ai,i| + |Ao,i|
## (vi) ∂RF ⊃ ∂{γ,γ−1}F ⊃ γ(Ai,o)∪Ao,i

so that |Ai,o| + |Ao,i| ≤ 2|∂RF | ≤ 2ǫ|F |.

It follows from (iv) to (vi) that ∣ ∣ (vii) ∣|γ(A) ∩ F | − |A ∩ F |∣ ≤ 2ǫ|F |.

Using the definition of the mean µFand the conclusion of the Følner condition, one may rewrite (vii) as ∣ () ∣ (viii) ∣µ Fγ(A) − µF(A)∣ ≤ 2ǫ so that one obtains finally ∣ () ∣ ∣µ γ(A) − µ(A)∣ ≤ 2δ + 2ǫ ≤ 4δ

using (ii), (iii) and (viii). As the choice of δ is arbitrary, this ends the proof of one implication of Theorem 25.

27. Remark. In case of a locally finite graph X with finitely many orbits of vertices under the full automorphism group (for example in case of a Cayley graph), Følner condition is equivalent to the existence of a nested sequence F₁ ⊂ F₂ ⊂ ... of finite subsets of the vertex set X⁰ such that ∪n≥1Fn= X⁰ and limn→∞|∂Fn|/|Fn| = 0; see our Section III.2 for amenable graphs and for the notation ∂Fn, and Theorem 4.39 in [Soa] for the equivalence. In the case of a group G acting on a set X, the Følner condition is most often expressed in a way involving the symmetric difference between a finite subset F of X and its image gF by some g ∈ G; for the equivalence of this with the analogue of our Definition 23, see Proposition 4.3 in [Ros1]. For groups, Følner condition implies the existence of Følner sets with extra tiling prop- erties, and this is useful for showing extensions to amenable groups of the Rohlin theorem from ergodic theory [OrWe]. III. Amenability and paradoxical decompositions for metric spaces
## III.1. Gromov condition and doubling condition

Let X be a metric space and let d denote the distance on X. For S,T ⊂ X, a mapping φ : S → T (not necessarily a bijection) is a bounded perturbation of the identity if supx∈Sd(φ(x),x) < ∞. We will denote by

B(X)

the collection of all these maps. (This would be an example of a “pseudo-semigroup”, but we will not use this term again below.)

As in Example 2.(iii), we denote by W (X) the pseudogroup of all bijections, between subsets of X, which are bounded perturbations of the identity. For a subset A of X and a real number k > 0, we denote by

Nk(A) = { x ∈ X | d(x,A) ≤ k}

the k-neighbourhood of A in X. Recall that a metric space is locally finite³ if its subsets of finite diameter are finite.

28. Definitions. A locally finite metric space X is said to be amenable [respectively paradoxical] if the pseudogroup W (X) is amenable [resp. paradoxical]. Caution. This definition is not convenient for non-locally finite metric spaces, because the pseudogroup W (R) is paradoxical. Indeed, the bijections
⋃ ⋃ γeven: [2n, 2n + 1[ −→ R and γodd: [2n + 1, 2n + 2[ −→ R n∈Z n∈Z

defined by γeven|[2n,2n+1[(t) = 2t − (2n + 1/2) and γodd|[2n+1,2n+2[(t) = 2t − (2n + 3/2), are in W (R) and define a paradoxical decomposition of R. A notion of amenability for some non-locally finite metric spaces is suggested in Remark

42.
29. Definition. A locally finite metric space X is said to satisfy the Gromov condition if there exists a mapping φ : X → X in B(X) such that
∣ ∣ ∣φ−1

(x)∣ ≥ 2
## for all x ∈ X.

This terminology refers in particular to the “lemme 6.17” in [GrLP], introduced there as “le meilleur moyen de montrer qu’un groupe est non-moyennable”; see also Item 0.5.C1′′ in [Gro3].

30. Definition. The locally finite metric space X satisfies the doubling condition if there exists a constant K > 0 such that
∣ ∣ ∣NK (F)∣ ≥ 2|F |

for any non-empty finite subset F of X. It is of course equivalent to ask that there exists a constant k > 0 and a number ǫ > 0 such that ∣ ∣ ∣N k(F )∣ ≥ (1 + ǫ)|F | for any non-empty finite subset F of X; indeed, this implies |NK (F)| ≥ 2|F | for any non-empty finite subset F of X, with K = nk and n an integer such that (1 + ǫ) n ≥ 2.

3 The terminology “discrete” of the 1999 published version is not appropriate. More on this in Chapter VI.

31. Bipartite graphs and matchings. Let B = Bip(Y,Z; E) be a bipartite graph with two classes Y,Z of vertices and with edge set E; by definition of “bipartite”, any edge e ∈ E is incident with one vertex in Y and one vertex in Z; we consider here simple graphs, namely graphs without loops and without multiple edges. Recall that, for integers k,l ≥ 1, a perfect (k,l)-matching of B is a subset M of E such that any y ∈ Y [respectively any z ∈ Z] is incident to exactly k edges in M [resp. l edges in M]. For a set F of vertices of B, we denote by ∂EF the set of vertices in B which are not in F, and are connected to some vertex of F by some e ∈ E. Let again X be a metric space, as earlier in the present section. With two subsets S,T ⊂ X and a real number K ≥ 0, one associates the bipartite graph BK (S,T) with vertex classes S and T, and with an edge connecting x ∈ S and y ∈ T whenever d(x,y) ≤ K; note that, by definition, S and T are disjoint in the vertex set of BK (S,T), even if they need not be as subsets of X. Observe that X is locally finite if and only if BK (X,X) is locally finite for all K ≥ 0.
32. Theorem. For a locally finite metric space X, the following conditions are equiva-
lent (with B(X) as before Definition 28).

(i) The space X is paradoxical.
∣ ∣ (ii) There exists a mapping φ : X → X in B(X) such that ∣φ −1

(x)∣ = 2 for all x ∈ X.
∣ ∣ (iii) There exists a mapping φ : X → X in B(X) such that ∣φ −1

(x)∣ ≥ 2 for all x ∈ X
(namely X satisfies the Gromov condition). (iv) The space X satisfies the doubling condition.

(v) There exists a real number K > 0 for which the bipartite graph BK (X,X) has a
perfect (2, 1)-matching. (vi) The pseudogroup W (X) does not satisfy the Følner condition.

33. Observations. As there are amenable groups of exponential growth, for example finitely generated solvable groups which are not virtually nilpotent, Conditions (ii) and (iii) are not connected to growth, as suggested in [DeSS], but indeed to amenability, as already observed in our Introduction. For a recent survey on growth and related matters, see [GriH]. Some of the implications of Theorem 32 may be made more precise. See for example Proposition 54 below.
34. Proof of Theorem 32.
(i) ⇐⇒ (ii). If X is paradoxical, there exists a partition X = X₁ ⊔ X₂ and two
bijections γj: Xj→ X in W (X). The mapping φ : X → X defined by φ(x) = γj(x) for x ∈ Xj(j = 1, 2) satisfies (ii). Conversely, given a mapping φ : X → X as in (ii), one uses the axiom of choice to order () the two points of φ −1

(x) for each x ∈ X, say as φ
−1

(x) = γ 1−1
(x),γ 2−1
(x). This provides
a paradoxical decomposition involving the mappings γ₁ and γ₂.

The implications (ii) =⇒ (iii) =⇒ (iv) are straightforward. Condition (v) is nothing but a rephrasing of Condition (ii).

(vi) =⇒ (iv). If W (X) does not satisfy the Følner condition, there exists ǫ > 0 and a non-empty finite subset R of W (X) such that, for any non-empty finite subset F of X, one has |F ∪ ∂RF | ≥ (1 + ǫ)|F |. Setting

C = max sup d(ρ(x),x) ρ∈R∪R−1x∈α(ρ)

(see Definition 1 for the notation α(ρ)), one has a fortiori ∣ ∣ ∣NC (F)∣ ≥ (1 + ǫ)|F |

for any non-empty finite subset F of X.

(i) =⇒ (vi). The contraposition not(vi) =⇒ not(i) may be checked as follows: if the
pseudogroup W (X) satisfies the Følner condition, it is amenable by Proof 26, so that W (X) is not paradoxical by the straightforward part of the Tarski alternative (Remark

6.(i)). We have now shown all but the right lowest ⇒ in the following diagram:
(v) (vi) m ⇓
(vi) ⇐ (i) ⇔ (ii) ⇒ (iii) ⇒ (iv) ⇒ (v)

For the last implication (iv) =⇒ (v), we follow [DeSS] and call upon a form of the Hall- Rado Theorem. More precisely, with the notation of Theorem 35 belo ∣ ∣ w and with k = K, (iv) implies that ∣∂EF ∣ ≥ 2|F | for any subset F of Y or of Z, so that (v) follows.

All what we will need about the Hall-Rado theorem can be found in [Mir] but, as a first background, we recommend also the discussion in Section III.3 of [Bol]. (Recall that “Hall” refers to Philip Hall.)

35 Theorem (Hall-Rado). Let B = Bip(Y,Z; E) be a locally finite bipartite graph and let k ≥ 1 be an integer. Assume that one has ∣ ∣ ∣∂ EF ∣ ≥ k|F | for all finite subsets F of Y ∣ ∣ ∣∂ EF ∣ ≥ |F | for all finite subsets F of Z.

Then there exists a perfect (k, 1)-matching of B.

On the proof. Consider the bipartite graph Bk= B (⊔1≤j≤kYj,Z; Ek) where ⊔1≤j≤kYj denotes a disjoint union of k copies of Y, and where, for each edge e ∈ E with ends y ∈ Y and z ∈ Z, there is one edge ej∈ Ekwith ends the vertex yj∈ Yjcorresponding to y and the vertex z, this for each j ∈ {1...k}. One the one hand, the hypothesis implies that ∣ ∣ ∣∂ EkF ∣ ≥ |F |

for all finite subset F of ⊔1≤j≤kYjor of Z. On the other hand, there exists a perfect (k, 1)-matching of B if and only if there exists a perfect (1, 1)-matching of Bk. It follows that one may assume k = 1 without loss of generality.

By the most usual form of the Hall-Rado theorem, there are subsets MY,MZ of E such that the edges in MY [respectively in MZ] are pairwise disjoint, and such that each y ∈ Y [resp. each z ∈ Z] is incident with exactly one edge in MY [resp. in MZ]; see, e.g., Theorem 4.2.1 in [Mir]. Thus MY ∪ MZ define a spanning subgraph of B whose connected components are either edges, or simple polygons with a number of edges which is even and at least 4, or infinite lines. (This argument is standard: see e.g. the middle of page 317 in [Nas].) One may color the edges of the latter subgraph in black and white such that each vertex of B is incident to exactly one black edge. The set of black edges thus obtained is a perfect (1, 1)-matching of B.

If k = 1, observe that the condition of the Theorem is also necessary for the existence of a perfect (1, 1)-matching. If k ≥ 2, it is not so (consider a complete bipartite graph with |Y | = 1 and |Z| = k), despite the statement following Definition 6 of [DeSS].

36. End of proof of Theorem 25. We show here the implication “existence of an invariant mean ⇒ Følner condition”, or rather its contraposition: we assume that (G,X) does not satisfy the Følner condition, and we have to prove that X has no G-invariant mean. First case: X is a metric space and G is the pseudogroup W (X). Implication (vi) =⇒ (i) of Theorem 32 shows that X is paradoxical, hence that X is not amenable. The proof of Theorem 25 is complete in this case. General case. If (G,X) does not satisfy the Følner condition, there exists a number ǫ > 0 and a non-empty finite subset R of G such that
## |∂RF | > ǫ|F |

for any non-empty finite subset F of X. Define a metric dRon X by  ∣   ∣ there exists ρ₁,...,ρn∈ R ∪ R −1 such that  ∣ ( dR(x,y) = min n ∈ N ∣ ())  ∣ ρ
nρn−1...ρ₁(x)... is defined and is equal to y 

with the understanding that dR(x,y) = ∞ if there exists no such n. One has a posteriori

|N₁(F )| ≥ (1 + ǫ)|F |

for any non-empty finite subset F of X, where the neighborhood N₁(F) refers to the metric dR(for the definition of N₁, see before Definition 28). Hence the pseudogroup W (X,dR) is not amenable by the previous case. As W (X,dR) ⊂ G, the pseudogroup G itself is not amenable either.

37. Definition. Recall that two metric spaces X,Y are quasi-isometric if there exist constants λ ≥ 1, C ≥ 0 and a mapping φ : X → Y such that
1 () d(x₁,x₂)−C ≤ d φ(x₁),φ(x₂) ≤ λd(x₁,x₂) + C λ for all x₁,x₂ ∈ X and () d y,φ(X) ≤ C for all y ∈ Y. Recall also that X and Y are Lipschitz equivalent if there exists a constant λ ≥ 1 and a bijection ψ : X → Y such that 1 () d(x₁,x₂) ≤ d ψ(x₁),ψ(x₂) ≤ λd(x₁,x₂) λ for all x₁,x₂ ∈ X. (See also Item 0.2.C in [Gro3].)

38. Proposition. Let X and Y be two uniformly locally finite metric spaces which are quasi-isometric. Then X is amenable [respectively paradoxical] if and only if Y is so. Proof. For uniformly locally finite⁴ metric spaces, the Gromov condition of Definition 29 is clearly invariant by quasi-isometry.
39. Examples. For each prime p, there are uncountably many 2-generated p-groups which are amenable and pairwise not quasi-isometric; see [Gri2] for p = 2 and [Gri3] for p ≥ 2.
40. Examples. There are uncountably many 2-generated torsion-free groups which are paradoxical and pairwise not quasi-isometric [Bow].
41. Remark. It is a result due independently to Volodymyr Nekrashevych [Nek1] and Kevin Whyte [Why] that two uniformly discrete non-amenable metric spaces X and Y are quasi-isometric if and only if they are Lipschitz equivalent. This answers a question of Gromov (Item 1.A
′ in [Gro3]); see also [Pap] and [Bogp] for partial answers.

42. Remark. Let (Ω,dΩ) be a metric space. A subset X of Ω is a separated net if there exists a constant r > 0 for which the two following properties hold: (i) dΩ(x,y) ≥ r for all x,y ∈ X, x 6= y, and (ii) X is a maximal subset of Ω for this property (this implies dΩ(ω,X) ≤ 2r for all ω ∈ Ω). Such nets exist by Zorn’s Lemma. If the metric space Ω is “slim and well-behaved” in the sense of [MaMT], for example if Ω is a Riemannian manifold with Ricci curvature bounded from below and the injectivity radius of the exponential map positive, then two nets in Ω are quasi-isometric to each other. (See Theorems 3.3 and 3.4 in [MaMT], as well as [Kan1], [Kan2] and [Nek1], [Nek2].) For such slim and well-behaved spaces, there are natural notions of amenability and paradoxes, 4 We are grateful to Volker Diekert for having pointed out to us the omission of uniform local finiteness in the hypotheses in our previous version.

defined via their nets; this has appeared in several places, including [BlW1]. Proposition 38 carries over to these spaces, by definition.

43. Examples. There are uncountably many Riemann surfaces of constant curvature −1 which are amenable as metric spaces, and which are pairwise not quasi-isometric [Gri5].
III.2. Graphs as metric spaces, isoperimetric constants

Let X = (X⁰,X¹) be a graph with vertex set X⁰ and with edge set X¹ (say X has no loops and no multiple edges, for simplicity). If X is connected, X⁰ is naturally a uniformly discrete metric space, the distance d(x,y) between two vertices x,y ∈ X⁰ being the minimal number of edges in a path between them. For a disconnected graph X, there are also notions of combinatorial distances. For example, if X is a subgraph of a connected graph Y which is clear from the context, one may restrict to X⁰ the distance defined on Y 0 as above. One may also set d(x,y) = ∞ for x,y in different connected components of X. In this section, we assume that X = (X⁰,X¹) is a graph given together with a metric d : X⁰ × X⁰ −→ R+such that d(x,y) is the combinatorial distance whenever x,y are vertices in the same connected component of X.

44. Definition. A locally finite graph X is said to be amenable or paradoxical if the metric space X⁰ is so in the sense of Definition 28. For a subset F of X⁰, the boundary ∂EF defined in graph theoretical terms in Item 31 (here E = X¹) coincides with N₁(F ) \ F, where N₁(F) is the neighborhood defined in metrical terms before Definition 28. We will write
## ∂F = N₁(F ) \ F

below.

45. Definition. The isoperimetric constant of the graph X is
{ ∣ } |∂F | ∣ 0 ι(X) = inf ∣ F ⊂ X is finite and non-empty. |F |

For example, ι(X) = 0 as soon as X is finite.

46. Variations. There are several variations on the definition of the isoperimetric constant in the literature, because a boundary ∂F could be defined using either vertices outside F as here (before Definition 45) or in [BeSc] and [McM1], or vertices inside F as in [Dod] or [CoSa], or vertices both inside and outside F as in [OrWe, page 24], or edges connecting vertices inside F to those outside F as in [BiMS] or [Kai1].

For example, denoting by ∂∗F the set of edges connecting a vertex of F to a vertex outside F, there is another isoperimetric constant { ∣ } |∂∗F | ∣ 0 ι ∗

(X) = inf ∣ F ⊂ X is finite and non-empty.
|F |

for the graph X. One has ι∗(X) ≥ ι(X); if X has maximal degree k, one has also ι∗(X) ≤ kι(X).

47. Example Let d be an integer, d ≥ 3. For a tree T in which every vertex is of degree at least d, the isoperimetric constant satisfies the inequality
## ι(T) ≥ d − 2.

If T is regular of degree d, then ι(T) = d − 2.

Proof. As we have not found a convenient published reference for this very standard fact, we indicate now a proof. We denote by T (d) the regular tree of degree d. Let F be a finite subset of the vertex set of T, let X denote the subgraph of T induced by F, let X₁,...,XN denote its connected components, and let Fidenote the vertex set of Xi, for i ∈ {1,...,N}. We claim that

|∂F | ≥ (d − 2)|F | + 2.

Assume first that X is connected. We proceed by induction on |F |. If |F | = 1, then |∂F | ≥ d = (d − 2)|F | + 2 and the claim is obvious. Assume now that |F | = k ≥ 2; let y ∈ F be a vertex of X -degree 1, and let Y be the subgraph of X induced by F \ {y}. One has ∗ () |∂F | ≥ |∂(F \ {y})| + d − 2 ≥ (d − 2) |F | − 1 + 2 + d − 2 = (d − 2)|F | + 2 ∗ where ≥ holds because of the induction hypothesis. (It is easy to check that |∂F | = (d − 2)|F | + 2 in case T = T (d).) Assume now that X has N ≥ 2 connected components, and proceed by induction on N. As T is a tree, one may assume the enumeration of the () Fi’s such that ∂F₁ has at most ⋃ one vertex in common with ∂ 2≤i≤N Fi. Then

∣ ∣ ∣ ( ⋃)∣ ∗∗∑ N ∣∂F ∣ ≥ |∂F₁| + ∣∂ Fi ∣ − 1 ≥ (d−2)|F₁ |+2+(d−2) |Fi|+2−1 > (d−2)|F |+2 2≤i≤N i=2 ∗∗ where ≥ holds because of the induction hypothesis. It follows that ι(T) ≥ d − 2, with equality for a d-regular tree.

Recall that a hanging chain of length k in a graph X is a path of length k (with k + 1 vertices, k − 1 so-called inner ones and the two end-vertices) with all inner vertices of degree 2 in X. It is obvious that, if X has hanging chains of arbitrarily large lengths, then ι(X) = 0. The following is a kind of converse, for trees.

48. Example Let T be a connected infinite locally finite tree without end-vertices and let k be an integer, k ≥ 2. If T has no hanging chain of length > k, then
1 ι(T) ≥. 2k Also ι(T) = 0 if and only if T has arbitrarily long hanging chains.

Proof: see the proof of Corollary 4.2 in [DeSS].

Other interesting estimates of isoperimetric constants appear, for example, in Section 4 of [McM1].

49. Definitions. On a locally finite graph X, there is a natural simple random walk with corresponding Markov operator T. Suppose for simplicity that X is connected and of bounded degree. ∑
Consider the Hilbert space ℓ²(X⁰, deg) of functions h from X⁰ to C such that x∈X0 deg(x)|h(x)| 2 < ∞, and the bounded self-adjoint operator T defined on this Hilbert space by 1 ∑ (Th)(x) = h(y) deg(x) y∼x

for h ∈ ℓ²(X⁰, deg), x ∈ X⁰, where y ∼ x indicates a summation over the neighbours y of the vertex x. The spectral radius of X is { ∣ 2 0 } ρ(X) = sup 〈h|Th〉 ∣ h ∈ ℓ (X, deg), ‖h‖2≤ 1 { ∣} = sup |λ| ∣ λ is in the spectrum of T.

Observe that 1 − T is a natural analogue on X of a Laplacian, so that 1 − ρ(X) is often referred to as the first eigenvalue of the Laplacian or (more appropriately) as the bottom of its spectrum. It is also known that, for a real number λ, the following are equivalent:

0 1 ∑

(i) there exists F : X →]0, ∞[ such that F (y) = λF (x),
deg(x) y∼x 1 ∑ 0 (ii) there exists F : X →]0, ∞[ such that F (y) ≤ λF (x), deg(x) y∼x (iii) one has λ ≥ ρ(X),

so that (i) and (ii) indicate alternative definitions of the spectral radius. In terms of the Laplace operator, (i) and (ii) are respectively conditions about (1 − λ)-harmonic and (1 − λ)-superharmonic functions. (For a proof in terms of graphs, see Proposition 1.5 in [DoKa]. But there are earlier proofs in the literature on irreducible stationary discrete Markov chains. The equivalence of (ii) and (iii) is standard; the equivalence with (i) is more delicate: [Harr] and [Pru].)

For x,y ∈ X⁰ and for an integer n ≥ 0, denote by p

(n) (x,y) the probability that a simple
random walk starting at x is at y after n steps. Then one has also √ n(n) ρ(X) = lim sup p (x,y); n→∞

in particular, the value of this lim sup is independent on x and y. From this probabilistic interpretation of ρ(X), one deduces easily that, for a connected graph √ X which is regular of degree d ≥ 2, one has ρ(X) ≥ 2 d − 1/d; equality holds if and only if X is a tree.

(More generally, for any transition kernel p : X⁰ × X⁰ → [0, ∞[ with reversible measure 0 ∑ 0 µ : X →]0, ∞[, so that z∈X0 p(x,z) = 1 and µ(x)p(x,y) = p(y,x)µ(y) for all x,y ∈ X, one introduces the Hilbert space ℓ²(X⁰,µ), and the self-adjoint operator √T defined by the kernel p on ℓ²(X⁰,µ). Then the norm of T is again equal to lim supn→∞ n p

(n) (x,y).)
50. Lemma (an isoperimetric inequality). For a graph X which is regular of degree d ≥ 2, one has
1 − ρ(X) ι(X) ≥ 4. ρ(X)

Proof. Let X¹ denote the set of oriented edges of X. (If X is finite, the cardinal of X¹ is twice the number of geometric edges of X.) Each e ∈ X¹ has a head e+∈ X⁰ and a tail e−∈ X⁰. For a function h ∈ ℓ²(X⁰,deg) with real values, one has ∑ ∑ ∑ 1∑(

)2
〈h|Th〉 = h(x) h(y) = h(e+)h(e−) = ‖h‖ 2 − h(e+) − h(e−). 0 1 2 1 x∈X y∼x e∈X e∈X

Let now F be a finite non-empty subset of X⁰, with boundary ∂F. Consider the function h ∈ ℓ²(X⁰,deg) defined by  1   √ if x ∈ F    d h(x) = 1   √ if x ∈ ∂F   2 d  0 otherwise

One has clearly () 2 1 ι(X)

(∗) ‖h‖ = |F | + |∂F | ≥ |F | 1 +.
4 4

One has also ()2 ∑ ∑ ()2 1 ∑ 1 h(e+) − h(e−) = h(y) − h(x) ≤ |∂F | d. 2 1 4d e∈X y∈∂F x∼y

Together with ( ∗ ), this implies that

〈h|Th〉 |∂F | ρ(X) ≥ 2 ≥1− (). ‖h‖ 4|F | 1 + ι(X) 4 |∂F | Taking the infimum over |F | one obtains

ι(X) ρ(X) ≥ 1 − 4ι(X) 1 + 4 and the lemma follows.

The previous lemma appears in several places (see N o 51 below). It is related to Theorem

3.1 of [BiMS], which is stated in terms of the constant ι∗(X) of our Item 46, and which shows that ι∗(X) ≥ 4(1 − ρ(X)). Recently, T. Smirnova-Nagnibeda has improved the latter to
d² ι ∗

(X) ≥ (1 − ρ(X)) d − 1
(the improvement comes from choosing a test-function, playing the role of the function h in the proof above, which is more efficient than the one chosen in [BiMS]). For a majoration of ι(X) in terms of 1 − ρ(X) and d (namely for an analogue of the “Cheeger’s inequality”), see Theorem 2.3 in [Dod] or Theorem 3.2 in [BiMS] (in each case with normalizations different from ours).

51. Theorem. Let X be a connected graph which is of bounded degree. The following are equivalent:

|(i)|X is paradoxical|(see Definition 44),|
|---|---|---|
|(ii)|ι(X) > 0|(see Definition 45),|
|(iii)|ρ(X) < 1|(see Definition 49),|
|(iv) (v)|p (x,y) = o(σ the simple random walk on X is transient.|for some σ ∈]0, 1[ and for all x,y ∈ X⁰|

(n) n
)

and they imply that

On the proof. The equivalence (i) ⇐⇒ (ii) is a reformulation of Theorem 25 on the Følner condition. The equivalence (ii) ⇐⇒ (iii) may be viewed as a discrete analogue of the Cheeger- Buser inequalities for Riemannian manifolds [Che], [Bus]. For graphs as in the present theorem, it can be found in [Dod], [Var], [DoKe], [DoKa], [Ger], [Anc], [Kai1]; there are also similar arguments showing appropriate estimates for finite graphs in several papers by Alon et alii, quoted in [Lub] (in particular near Propositions 4.2.4 and 4.2.5).

For (iii) ⇐⇒ (iv) and for equivalence with other conditions, see Theorem 4.27 in Soardi’s notes on Networks [Soa]. The implication (iii) =⇒ (v) is obvious. For groups, the equivalence

## amenability ⇐⇒ ρ(X) = 1

goes back to the pioneering papers of Kesten [Kes1], [Kes2]. See also [Day3] and the review in [Woe].

There are other conditions equivalent to (i) to (iv) above, for example in terms of norms of Markov operators on ℓ p -spaces; see [Kai1].

For locally finite graphs which are not necessarily of bounded degree, one has to modify some of the definitions above. Thus, for a finite set F of vertices of a graph X, one considers the sum ‖F ‖ of the degrees of the vertices in F, the number ‖∂F ‖ of edges with one end in F and the other end outside F, and the infimum ˜ι(X) of the quotients ‖∂F ‖/‖F ‖ (compare with Definition 45). For graphs of bounded degree, one has ˜ι(X) = 0 ⇐⇒ ι(X) = 0, but in general⁵ on may have ˜ι(X) = 0 and ι(X) > 0. By a particular case of a result of Kaimanovich (Theorem 5.1 in [Kai1]), one has ˜ι(X) > 0 ⇐⇒ ρ(X) < 1. Graphs of unbounded degree are also covered by the arguments in [DoKa] and [DoKe].

Graphs give rise to several kinds of algebras, and it is a natural question in each case to ask how the properties of Theorem 51 translate. For Gromov’s translation algebras (see the end of 8.C₂ in [Gro3]), there is a hint in [Ele1]. For other algebras associated with graphs (and more generally with oriented graphs), see [KPRR] and [KPR]. Amenable properties of certain kind of graphs (more precisely of bipartite graphs with appropriate weights) are also important in the study of subfactors; see various works by S. Popa, including [Pop1] and [Pop2]. Amenability has of course been one of the most important notions in the theory of operator algebras since the works of von Neumann. We will not discuss more of this here, but only refer to [Co2] and [Hel].

5 Here is an example shown to us by Vadim Kaimanovich. Let (h ) be a sequence of integers, all at j j≥1 least 2, and consider first a rooted tree Y in which a vertex at distance n of the root is of degree    ∑ k 

|| k + 2|if n =|h|jfor some|k ≥ 1,||
|---|---|---|---|---|---|---|
||   3|otherwise.|j=1||||
|Consider then the graph X obtained from Y||by adding, for each vertex x of Y||||∑k j=1|
|from the root (for some k), the ι(X) > 0 (because Y which are complete graphs on k + 2 vertices for k arbitrarily large). One has also ρ(X) = 1.|1 2(k + 1)(k + 2) edges between the successors of x in Y.|||||Then one has|

k + 2 if n = hjfor some k ≥ 1,

at distance n = hj

is a spanning tree for X) and ˜ι(X) = 0 (because X contains induced subgraphs

## IV. Estimates of Tarski numbers

IV.1. From relative growth to Tarski number of paradoxical decompositions

Let G be a finitely generated group, given as a quotient

## π : Fm−→ G

of the free group Fmon m generators s₁,...,sm, for some m ≥ 1. The purpose of the present section is to review notions which will be used in IV.2.

52. Recall: relative growth, spectral radius and isoperimetric constant. Let ℓ : Fm→ N denote the word length on Fmwith respect to s₁,...,sm. For each integer k ≥ 0, let σ(ker(π),k) denote the cardinality of the set { w ∈ ker(π) | ℓ(w) = k}. The relative growth of ker(π) (some authors say “the cogrowth of G”!) is, by definition,
√ k αker(π)= lim sup σ(ker(π),k). k→∞ √ If ker(π) 6= {1}, it is easy to check that 2m − 1 ≤ αker(π)≤ 2m − 1, and one shows √ more precisely that 2m − 1 < αker(π), see [Gri1]. The corresponding Cayley graph (with vertex set G and with an edge between two vertices x,y if and only if ℓ(xy −1

) = 1) has a spectral radius given by the formula
 √   2m − 1 √  if 1 ≤ α ≤ 2m − 1 m ρ = √ ( √)   2m − 1 2m − 1 α √  + √ if 2m − 1 < α ≤ 2m − 1 2m α 2m − 1

[Gri1]. It follows that the three conditions

α = 2m − 1 ρ = 1 G is amenable

are equivalent; the equivalence of the last two is due to Kesten, as already recalled in the proof of Theorem 51. √ (In the present setting for the formula giving ρ as a function of α, one has 1 ≤ α ≤ 2m − 1 if and only if α = 1, if and only if ker(π) = {1}; but the formula makes sense and is correct for subgroups of √ Fmwhich need not be normal, and then the range 1 ≤ α ≤ 2m − 1 is meaningful.)

53. Isoperimetric constant and doubling characteristic distance. Let X be a graph, with its set X⁰ of vertices viewed as a metric space for the combinatorial distance d as in Section III.2. A doubling characteristic distance for X is (if it exists) an integer K for which the doubling condition of Definition 30 holds, namely an integer K such that
## |NK (F)| ≥ 2|F |

for any non-empty finite subset F of X⁰. If the isoperimetric constant ι(X) of Definition 45 is strictly positive, the integer ⌈ ⌉ log 2 KX = log(1 + ι(X))

is clearly a doubling characteristic distance, where ⌈t⌉ indicates the least integer larger than or equal to t.

54. Proposition. Let X be a graph with isoperimetric constant ι(X) > 0; define KX
as in the previous paragraph. Then there exists a paradoxical decomposition involving a partition X⁰ = X₁₀ ⊔ X₂₀ and two bounded perturbations of the identity φi: X j0 → X⁰ in W (X⁰) such that sup d(φj(x),x) ≤ KX (j = 1, 2). x∈Xj0

Proof: this is a quantitative phrasing of the implication (iv) =⇒ (i) of Theorem 32, and follows from our Proof 34.

55. Four functions. Let m be an integer, m ≥ 2.(
)]]

|√2m−1|√2m−1 α −1|
|---|---|
|2m|α √2m|

√√2m−1 For α ∈] 2m − 1, 2m − 1], set ρm(α) = + ∈ m, 1. 1−ρ For ρ ∈]0, 1], set ι(ρ) = 4 ρ ∈ [0, ∞[. ⌈ ⌉ log 2 For ι ∈ [0, ∞[, set K(ι) = log(1+ι)
∈ {1, 2, 3,..., ∞}, with ⌈...⌉ as in 53.
m(2m−1)K−1 For K ∈ {1, 2, 3,..., ∞}, set bm(K) = m−1. Observe that α 7→ ρm(α) and K 7→ bm(K) are increasing, while ρ 7→ ι(ρ) and ι 7→ K(ι) are decreasing. Observe also that, in the Cayley graph of a group G with respect to a set of m generators, a ball of radius K has at most bm(K) elements, and precisely bm(K) elements in case G is free on m generators.

56. Theorem. Let G = Fm/N be a group given as a quotient of the free group on m generators by a normal subgroup N 6= {1}. Let αGdenote the corresponding relative growth and let ι(X) denote the isoperimetric constant of the corresponding Cayley graph X (see Definition 45 and Item 52). Using the notation of the previous number, one has:
(i) if αG≤ α for some α ≤ 2m − 1, the Tarski number of G satisfies
(

())
T (G) ≤ 2bmK ι (ρm(α)),

(ii) if ι(X) ≥ ι for some ι ≥ 0, then () T (G) ≤ 2bmK(ι).

Proof. For (i), one has ι(X) ≥ ι (ρm(α)) by the formula of Item 52 and by the isoperimetric inequality of Lemma 50, and this implies KX ≤ K (ι (ρm(α))). If φj: X j0 → X⁰ are as in Proposition 54, one may write Xj0as a finite disjoint union of the sets {} Aj,g= x ∈ X j0 | φj(x) = gx

for g in the ball BG(KX) = {g ∈ G | ℓ(g) ≤ KX} (compare with Observation 9), this for j = 1 and j = 2. As |BG(KX)| ≤ bm(KX), this ends the proof of (i). The end of the argument shows also (ii).

57. Comments and examples. Observe that we have argued with the Cayley graph of G related to the right-invariant distance d(x,y) = ℓ (xy
−1 ) on G, so that the left- multiplications x 7→ gx are bounded perturbations of the identity. Let us now test the inequalities of Theorem 56.

(i) Let F₂ denote the free group of rank 2 and let X denote the Cayley graph of F₂ with
respect to some free basis (X is of course a regular tree of degree 4). Kesten [Kes1] has √ computed the spectral value of the corresponding simple random walk as ρ(X) = 23 ≈ ⌈ ⌉ 1−ρ(X) log 2

0.86603 so that ι(X) ≥ 4
ρ(X) ≈ 0.6188. Hence KX = log(1.6188) = 2 is a doubling characteristic distance. The resulting estimate (

. 2 )
T (F₂) ≤ 2|BF²(2)| = 2 23 − 1 = 34

compares rather badly with the correct value T (F₂) = 4. A similar computation with the Cayley graph √ Y of F₃ with respect to a free basis gives ρ(Y) = 35 ≈ 0.7454, so that ι(Y) ≥ 1.366. Hence K = 1 is a doubling characteristic distance. Consequently T (F₃) ≤ 2|BF³(1)| = 14. As F₃ is a subgroup of F₂ one may improve the previous estimate to T (F₂) ≤ 14

by Observation 19. (ii) Consider again the Cayley graph X of F₂. Its ⌈ isoperimetric ⌉ constant is precisely log 2 ι(X) = deg(X)−2 = 2 by Example 47. Hence KX = log 3 = 1 is a doubling characteristic distance; thus T (F₂) ≤ 2|BF²(1)| = 10,

which compares better than the previous estimate with T (F₂) = 4. These computations indicate that some effort should be given to sharpen the isoperi- metric inequality of Lemma 50 used above (see Question 62.(a)).

IV.2. Tarski number for Ol’shanskii groups and for Burnside groups

58. On Ol’shanskii groups. We consider first a family of groups investigated in [Ol1]. (See also [Ol2] both for this family and for other ones, discovered by the same author, and

relevant for the subject discussed here.) For any ǫ > 0, there exists one of these groups given as a quotient π : F₂ ։ G for which the relative growth αGsatisfies √ √ 3 < αG≤ 3 + ǫ

and which is consequently non-amenable. Moreover Ol’shanskii has shown that these groups do not have any non-abelian free subgroups; thus their Tarski number satisfy T (G) ≥ 5, and T (G) ≥ 6 in case of torsion groups (Proposition 21). From the rela- tive growth extimate above and from Theorem 56 (see also the first computation of Item

57), one obtains the following.
59. Proposition. There exists a two-generator non-amenable torsion-free group G with- out non-abelian free subgroup, for which the Tarski number T (G) satisfies
## 5 ≤ T (G) ≤ 34.

There exist a two-generator non-amenable torsion group G, with all proper subgroups cyclic, for which 6 ≤ T (G) ≤ 34. (The constructions of these groups are due to Ol’shanskii.)

60. On Burnside groups. We consider next the Burnside group B(m,n), given as the quotient of the free group Fmof rank m ≥ 2 by the normal subgroup generated by {x n } x∈Fm, for an odd integer n ≥ 665. It is obvious that B(m,n) does not contain any free group not reduced to {1}. It is known that B(m,n) is infinite, indeed of exponential growth (see VI.2.16 in [Ady1]), and indeed not amenable [Ady2]. From Theorem 3 and the last but one line in⁶ [Ady2], one has the relative growth estimate
1 + 1 +

5.69
α ≤ (2m − 1)2 15 57

|2|||
|---|---|---|
|3|√ 43|√ 3 √ √ 9 √ 9 3|
|log 2|||
|log(1.540)|||
|. 2|√ √ √ 5|√ √25|
||65 25|5|

where 1 2 + 15 1 +

557.69 is strictly smaller than, but near,.
√ ( 3 ) 3 For m = 2, Theorem 56 shows that one has successively α < 9, hence ρ <3+ ≈ ⌈ ⌉ 1−ρ(X)

0.881, hence ι(X) ≥ 4
ρ(X) ≈ 0.540, hence K = = 2, hence finally () T (B(2,n)) ≤ 2|BF²(2)| = 2 23 − 1 = 34. √ ( 3 ) 3 For m = 3, the corresponding computations give α < 25, hence ρ <3+ ≈

0.772, hence ι ≥ 1.181, hence K = 1, hence finally
## T (B(3,n)) ≤ 2|BF³(1)| = 14.

6 There are printing mistakes in the English version of [Ady2]. In Theorem 3 of this paper, first the C should read G, and second the exponent of (2m − 1) should read [ ( ())]

|||[1 β|4 (|((|δR)))]||
|---|---|---|---|---|---|---|
|(with the largest parenthesis () as above). replaced by|15 1+557 .69|2 + γR|+ δRlog Also, in the last but one line of the paper,|e 1 +|4γR 6 1!|15 1+57 6should be|

() 2m−1

, which is indeed a number strictly smaller than

Let m₁,m₂ be such that 2 ≤ m₁ ≤ m₂ ≤ ∞ and let n be as above. It follows from general principles on relatively free groups in varieties of groups that B(m₂,n) has a subgroup isomorphic to B(m₁,n); see [NeuH], Statements 12.62 and 13.41. It is also known that B(m₁,n) has a subgroup isomorphic to B(m₂,n

( ); see [Sir], and also) (
§)35.2 in [Ol2]. Thus, it follows from Observation 10 that one has T B(m,n) = T B(3,n) for any m ≥ 2. This and Proposition 21 show the following.

61. Theorem. For m ≥ 2 and for n odd and at least 665, the Tarski number of the Burnside group B(m,n) satisfies
() 6≤T B(m,n) ≤ 14.

Let us mention that it is unknown whether, for n large, B(m,n) has infinite amenable quotients. (A question of Stepin, which is Problem 9.7 of [Kou].) Similarly, one could ask what are the Tarski numbers of non-amenable quotients of these groups.

62. Questions of continuity. Question (a): given ǫ > 0, does there exist δ > 0 such that, for any quotient group G of a free group F with spectral radius satisfying ρ(G) < ρ(F) + δ, one has necessarily an estimate ι(G) > ι(F) − ǫ for the isoperimetric constants ? More generally, can one sharpen
1−ρ(X) the inequality ι(X) ≥ 4 ρ(X) of Lemma 50? Question (b): given δ > 0, does there exist η > 0 such that, for any quotient group G of a free group F with minimal growth rate satisfying ω(G) > ω(F) − η, one has necessarily an estimate ρ(G) < ρ(F) + δ? (For ω(G), see [GriH]. If the free group F above is of rank √ m and is considered together 2m−1 with a free basis, recall that ω(F) = 2m − 1, ρ(F) = m, and ι(F) = 2m − 2. The coefficients ρ(G) and ι(G) are of course taken with respect to the images in G of free generators in F.) Assume the two questions above have affirmative answers; then: (i) for a convenient group G of Ol’shanskii, ι(G) ≥ 2 − ǫ, and K = 1, and consequently T (G) ≤ 10; (ii) for the Burnside groups B(2,n) of Theorem 61 with n large enough, one would have () ( ω(G))≥ 3 − ǫ (VI.2.16 in [Ady1]), and K = 1, and consequently also T B(m,n) = T B(2,n) ≤ 10 for any m ≥ 2 and n odd large enough.

V. Supramenability
V.1. Supramenability and subexponential growth
63. Definition. A pseudogroup (G,X) is supramenable if the pseudogroup (G(A),A) de- fined in Example 2.(iv) is amenable for any nonempty subset A of X. In case of a pseudogroup W (X), Remark 3.(vi) shows that one may read this definition in two ways. More precisely, a locally finite metric space X is supramenable if, for any subspace A of X, one has

(i) the metric space A is amenable, i.e. the pseudogroup W (A) is amenable,
or equivalently (ii) the restriction W (X)(A)of the pseudogroup W (X) to A is amenable. Observe that supramenability of uniformly locally finite metric spaces is invariant by quasi- isometry, because of Proposition 38.

A finitely generated group is supramenable if it so as a metric space, for the combinatorial distance on its Cayley graph with respect to a finite generating set (this definition of supramenability does not depend on the choice of the generating set). This notion, due to Rosenblatt [Ros2], carries over to not necessarily finitely generated groups, and indeed to topological groups, but we will not use this below.

64. Definition. Let X be a locally finite metric space; for a point x ∈ X and a number
X r ≥ 0, we denote by β (r) the cardinality of the closed ball of radius r around x in X. The x space X is of √ rX subexponential growth if lim sup β (r) = 1 x r→∞ √ rX exponential growth if 1 < lim sup βx(r) < ∞ r→∞ √ rX superexponential growth if lim sup β (r) = ∞. x r→∞

Observe⁷ that any of these holds for some x ∈ X if and only if it holds for all x ∈ X, and ′ ′ ′ also if and only if it holds for any pair (X,x) with X quasi-isometric to X. In particular, subexponential growth and exponential growth make sense for finitely generated groups, without any mention of a generating set.

65. Lemma. Inside a locally finite metric space of subexponential growth, any subspace is also of subexponential growth. Proof. For a subspace Y of a space X, one may choose in the previous definition the point
Y X x inside Y. Then the lemma follows from the obvious inequality β (r) ≤ β (r), for all x x r ≥ 0.

For historical perspective, let us recall that a simple argument going back to [AdVS] shows that a finitely generated group which is of subexponential growth is amenable, and indeed supramenable (Theorem 4.6 in [Ros2]). As a consequence, one has ι(X) = 0 for any Cayley graph X of a finitely generated group of subexponential growth. There are further connections between growth and isoperimetry, due to Varopoulos and others. More precisely, consider for example a finitely generated G group G generated by a finite set S, the corresponding growth function β defined by S G β (n) = | { g ∈ G | the S-word length of g is at most n} | S 7 Unlike in some other places of this paper (such as Proof 36), we insist here that the distance between two points of X is always finite.

for all n ≥ 0, and the isoperimetric profile IS G defined by

IS G

(n) = max min |∂F | m≤n F ⊂X⁰, |F |=m
for all n ≥ 1, where X⁰ denotes the vertex set of the Cayley graph of G with respect to S (namely X⁰ = G!); then, for various classes of groups, there are quite precise estimates relating the growth function β S G and the isoperimetric profile IS G; see in particular [CoSa] and [PiSa]. In our context, the argument of [AdVS] provides the following result.

66. Theorem. A locally finite metric space of subexponential growth is supramenable. Proof. Let X be a locally finite metric space of subexponential growth. By the previous lemma, it is enough to show that X is amenable; we will show that X satisfies the Følner condition. Consider a finite subset R in the pseudogroup W (X), a point x₀ ∈ X and a number ǫ > 0. Set
⌈ ⌉

C = max sup d(x,ρ(x)). ρ∈R∪R−1x∈α(ρ)

As √ lim sup r β x X 0

(r) = 1
r→∞ there exists a strictly increasing sequence of integers (rk) k≥1 such that

β x X 0 (rk+ C) lim X = 1. k→∞ β x 0 (rk)

Set Fk= ball of radius rkcentered at x₀ in X for all k ≥ 1. As ∂RFk⊂ NC Fkr Fkfor all k ≥ 1, one has

|∂RFk| lim = 0 k→∞ |Fk|

so that (Fk) k≥1 is a “Følner sequence” (see Definition 23), and this ends the proof.

The following criterium for graphs will be used in Section V.2. Recall that a metric space X is long-range connected if there is a constant C > 0 such that every two points x and y in X can be joined by a finite chain of points

x₀ = x, x₁, ..., xn= y

such that d(xi−1,xi)≤C for all i ∈ {1,...,n} (see Item 0.2-A₂ in [Gro3]).

67. Proposition. A connected locally finite graph is supramenable if and only if all its long-range connected subgraphs are amenable. Proof of the non-trivial implication. Given a graph X which is not supramenable, we have to show that there exists a long-range connected subset Z of its vertex set X⁰ which is not amenable (as a metric space, for the combinatorial distance of X). By hypothesis, there exists a subset Y of X⁰ and a mapping φ : Y → Y such that supy∈Yd(φ(y),y) ≤ C for some constant C ≥ 0, and such that |φ
−1

(y)| ≥ 2 for all y ∈ Y.
Set Z = NC (Y), and let (Zi) i∈I be an enumeration of the connected components of Z. For all i ∈ I, set Yi= Y ∩ Zi. As φ is a C-bounded perturbation of the identity, one has φ −1 (Yi)⊂Zi, and it follows that φ −1 (Yi)⊂Yi, for all i ∈ I. Hence Yiis paradoxical for each i ∈ I.

V.2. Examples with trees
Let S₂ denote the free semigroup on two generators. From the natural word length, one defines on S₂ a metric making it a uniformly locally finite metric space which is of expo- nential growth, and indeed paradoxical. Thus, any finitely generated group containing a subsemigroup isomorphic to S₂ has a paradoxical subspace (the group being viewed as a metric space), and consequently is not supramenable.

68. Question. Does there exist a finitely generated group which is amenable, not supra- menable, and without subsemigroup isomorphic to S₂? This question is due to Rosenblatt, who conjectured the answer to be negative (see [Ros2], just after Theorem 4.6 and after Corollary 4.20); he also observed the following alternative for a finitely generated solvable group: either the group has a nilpotent subgroup of finite index, and then the group is supramenable, or the group contains S₂ as a subsemigroup, and then the group is not supramenable (Theorems 4.7 and 4.12 in [Ros2]). However, Question 68 has been answered positively by the second author as follows.
69. Examples [Gri4]. For each prime p, there exist uncountably many finitely generated p-groups which are
- of exponential growth,
- without any subsemigroup isomorphic to S₂,
- amenable,
- not supramenable.
On the proof. This involves wreath products⁸ G=Cp≀ H, where Cpdenotes a cyclic group of order p and where H is one of the p-groups of intermediate growth constructed in [Gri2, Gri3]. To show that G is not supramenable, the idea is to construct a paradoxical binary subtree in an appropriate Cayley graph of G. As a torsion group, G does not contain S₂. The two other claims are straightforward. 8 In the English translation of [Gri4], the Russian word for “wreath product” has been incorrectly translated as “amalgamated product”!

70. Question. Does there exist a finitely generated group which is supramenable and of exponential growth ? This question, formulated as Item 12.9.a and Problem C.12 of [Wag], is still open. One way to make the question more precise is recorded as Problem 16.11 in the Kourovka Notebook [Kou]: does there exist a finitely generated semigroup S with cancellation having subexponential growth and such that the group of left quotients G = S
−1 S has exponential growth? (The group of quotients would exist, because the so-called “Ore condition” holds; see for example Sections 1.10 and 12.4 in [ClPr].) The point is that such a semigroup of subexponential growth is supramenable and that a group of quotients of a supramenable semigroup is a supramenable group. Here is however a straightforward construction.

71. Example. There exists a locally finite metric space which is of superexponential growth and which is supramenable. Proof. Consider a sequence (dk)
k≥0 of integers ≥ 2 and a sequence (hk) k≥1 of integers ≥ 1. Let X be a rooted tree in which a vertex at distance n of the root is of degree    ∑ k  d if n = h k j   j=1  2 otherwise

(given the two sequences, this completely defines the tree up to isomorphism). If lim infk→∞hk= ∞, a long-range connected subspace Y of the vertex set of X cannot satisfy the Gromov condition (compare with Proposition 35 above, i.e. with Corollary 4.2 of [DeSS]). It follows from Proposition 67 that X is supramenable. Now the growth sequence of X with respect to the root, say x₀, satisfies

∏ k ∑ k β x X 0 (n + 1) ≥ djfor n = hj, j=0 j=1

so that, if the sequence (dk) k≥0 is increasing rapidly enough, one has √ lim sup m βx X 0

(m) = ∞
m→∞

(∑) j
and X is of superexponential growth. For example, if dj= i=1 hi!, then

X βx 0 (n + 1) ≥ dk= n! ∑ k √ whenever n = j=1 hj, and this implies lim supm→∞ m β x X 0

(m) = ∞ by Stirling’s formula.
72. Variation on the previous example. There exists a graph of bounded degree which is of exponential growth and which is supramenable.

Proof. Consider a rooted tree X in which a vertex at distance n of the root is of degree 2 if (k − 1)k ≤ n < k² for some k ≥ 1, 3 if k² ≤ n < k(k + 1) for some k ≥ 1. The growth function of X with respect to the root satisfies k(k+1) X () k(k+1) 22≤ β k(k + 1) ≤ 32

for all k ≥ 1, so that X is clearly of exponential growth. Example 48 implies that X is supramenable.

73. Question. Let G and H be two finitely generated groups which are supramenable; is the product G × H supramenable ? This question appears in [Ros2] (just before Proposition 4.21), and the answer is still unknown. Here is however an example, for which we are grateful to Laurent Bartholdi.
74. Example. There exist two supramenable locally finite metric spaces X,Y such that the direct product X × Y is not supramenable, for the metric defined by
() dX×Y(x₁,y₁), (x₂,y₂) = dX(x₁,x₂) + dY(y₁,y₂).

Proof. Let (hk) k≥1 be a strictly increasing sequence of integers ≥ 1. Let X be a rooted tree in which a vertex at distance n of the root is of degree    ∑ 2k 2 ∑ k+1  3 if h ≤ n < h for some k ≥ 0, j j   j=0 j=1  2 otherwise ∑ 2k (with j=0 hj= 0 for k = 0). And let Y be a rooted tree in which a vertex at distance n of the root is of degree    2 ∑ k+1 2 ∑ k+2  3 if h ≤ n < h for some k ≥ 0, j j   j=1 j=1  2 otherwise.

Observe that both X and Y are supramenable, because each of their infinite connected subgraphs has arbitrarily large hanging chains. Observe also that, for each integer n, there is either in X or in Y a vertex of degree 3 at distance n of the relevant root. It follows that the product of the two metric spaces defined by X and Y, for the distance dX×Ydefined above, contains a paradoxical tree. Consequently, X × Y is not supramenable.

75. Paradoxical subtrees in paradoxical graphs. It is known that a paradoxical graph contains a paradoxical tree [BeSc]. It is unknown whether a connected paradoxical graph necessarily contains a paradoxical tree which is spanning, i.e. which contains all vertices of the original graph (this is Problem 2 in Section 4 of [DeSS]).

However, Benjamini and Schramm have shown that, if X is a paradoxical graph with ι(X) ≥ n for some integer n ≥ 2, then X has a spanning forest of which every connected component is a tree with one vertex of degree n − 1 and all other vertices of degree n + 1. This implies that X has a paradoxical spanning tree.

76. A question of V. Trofimov. This appears as Problem 12.87 in the Kourovka Notebook [Kou]. Let X be a connected undirected graph without loops and multiple edges and suppose that its automorphism group Aut(X) acts transitively on the vertices. Is it true that one of the following holds?
(i) the stabilizer of a vertex of X is finite, (ii) the action of Aut(X) on the vertices of X admits a non-trivial imprimitivity system σ
with finite blocks for which the stabilizer of a vertex of the factor-graph X/σ in Aut(X/σ) is finite, (iii) there exists a natural number n such that the graph, obtained from X by adding edges connecting distinct vertices the distance between which in X is at most n, contains a tree all of whose vertices have valence 3. If the answer to this question was positive, this would imply that a graph of subexpo- nential growth having a transitive group of automorphisms is essentially a Cayley graph of a group.

References

[AdVS] G.M. Adel’son-Vel’skii and Yu. A. Sreider, The Banach mean on groups, Uspehi Mat. Nauk. (N.S.) 12 (1957) no. 6(78), 131–136. [Ady1] S.I. Adyan, The Burnside problem and identites in groups, Springer, Ergebnisse der Math. 95, 1979 [Russian original: Nauka, 1975]. [Ady2] S.I. Adyan, Random walks on free periodic groups, Math. USSR Izvestiya 21:3 (1983), 425-434 [Russian original: Izv. Akad. Nauk SSSR Ser. Mat. 46 (1982), no. 6, 1139–1149, 1343]. [Ahl] L. Ahlfors, Zur Theorie der Uberlagerungsfl¨achen ¨, Acta Math. 65 (1935), 157-194. [AkWa] C.A. Akemann and M.E. Walter, Unbounded negative definite functions, Canadian J. Math. 33 (1981), 862-871. [AnaR] C. Anantharaman-Delaroche and J. Renault, Amenable groupoids, With a foreword by Georges Skandalis and Appendix B by E. Germain. Monographie de L’Enseignement Math´ematique 36, 2000. [Anc] A. Ancona, Th´eorie du potentiel sur les graphes et les vari´et´es in “Ecole d’´et´e de probabilit´es de ´ Saint-Flour XVIII - 1988”, Springer Lecture Notes in Math. 1427 (1990), 4–112. [Ano] D.V. Anosov, On the contribution of N.N. Bogolyubov to the theory of dynamical systems, Russian Math. Surveys 49:5 (1994), 5–20. [BeHa] E. B´edos et P. de la Harpe, Moyennabilit´e int´erieure des groupes : d´efinitions et exemples, Enseign. Math. 32 (1986), 139–157. [Bekk] M.E.B. Bekka, Amenable unitary representations of locally compact groups, Invent. Math. 100 (1990), 383–401. [BekCV] M.E.B. Bekka, P.A. Cherix and A. Valette, Proper affine isometric actions of amenable groups, in “Novikov conjectures, index theorems and rigidity, vol 2”, S.C. Ferry, A. Ranicki and J. Rosenberg Eds, London Math. Soc. Lecture Note Series 227, Cambridge Univ. Press, 1995. [Bekl] L.A. Beklaryan, On the classification of groups of orientation-preserving homeomorphisms of R. I. Invariant measures. II. Projectively-invariant measures, Math. USSR Sbornik 187 (1996), 335–364 and 469–494.

[BeSc] I. Benjamini and O. Schramm, Every graph with a positive Cheeger constant contains a tree with a positive Cheeger constant, GAFA, Geom. Funct. Anal. 7 (1997), 403–419. [BiMS] N.L. Biggs, B. Mohar and J. Shawe-Taylor, The spectral radius of infinite graphs, Bull. London Math. Soc. 20 (1988), 116–120. [BlW1] J. Block and S. Weinberger, Aperiodic tilings, positive scalar curvature, and amenability of spaces,

J. of the Amer. Math. Soc. 5 (1992), 907–918.
[BlW2] J. Block and S. Weinberger, Large scale homology theories and geometry, in “Geometric topology, Studies in Advanced Mathematics, Volume 2, Part 1”, W.H. Kazez Ed., American Math. Soc. (1997), 522–569. [Bogl] N.N. Bogolyubov, On some ergodic properties of continuous transformation groups, Nauch. Zap. Kiev Univ. Phys.-Mat. Sb. 4:3 (1939), 45–53 (see also N.N. Bogolyubov, Seclected works, vol 1, Naukova Dumka, Kiev 1969. pp. 561–569). [Bogp] O.V. Bogopolski, Infinite commensurable hyperbolic groups are bi-Lipschitz equivalent, Algebra and Logic, 36, no. 3 (1997), 155–163. [Bol] B. Bollob´as, Graph theory, an introductory course, Springer, Graduate Texts in Mathematics 63,

1979.
[Bow] B.H. Bowditch, Continuously many quasiisometry classes of 2-generator groups, Comment. Math. Helv. 73 (1998) 232–236. [Bro] R. Brooks, The fundamental group and the spectrum of the Laplacian, Comment. Math. Helv. 56 (1981), 581–598. [BrGe] K.S. Brown and R. Geoghegan, An infinite-dimensional torsion-free F P∞group, Invent. Math. 77 (1984), 367–381. [Bus] P. Buser, A note on the isoperimetric constant, Ann. Sci. Ecole Norm. Sup. 15 (1982), 213–230. [CaFP] J.W. Cannon, W.J. Floyd and W.R. Parry, Introductory notes on Richard Thompson’s groups, Enseign. Math. 42 (1996), 215–256. [Cha] C. Champetier, L’espace des groupes de type fini, Topology 39 (2000), 657-680. [Che] J. Cheeger, A lower bound for the smallest eigenvalue of the Laplacian, in “Problems in Analysis”,

R.C. Gunning Ed., Princeton Univ. Press (1970), 195–199.
[ChGr] J. Cheeger and M. Gromov, L₂-cohomology and group cohomology, Topology 25 (1986), 189–215. [Cho] C. Chou, Elementary amenable groups, Illinois J. Math. 24 (1980), 396–407. [ClPr] A.H. Clifford and G.B. Preston, The algebraic theory of semigroups, Volumes I and II, Mathematical Surveys 7, Amer. Math. Soc. 1961 and 1967. [Co1] A. Connes, On the classification of von Neumann algebras and their automorphisms, Symposia Math. 20 (1976), 435–478. [Co2] A. Connes, Noncommutative geometry, Academic Press, 1994. [CoFW] A. Connes, J. Feldman and B. Weiss, An amenable equivalence relation is generated by a single transformation, Ergod. Th. & Dynam. Sys. 1 (1981), 431–450. [CoWe] A. Connes and B. Weiss, Property T and asymptotically invariant sequences, Israel J. Math. 37 (1980), 209–210. [CoSa] T. Coulhon and L. Saloff-Coste, Isop´erim´etrie pour les groupes et les vari´et´es, Revista Mat. Iberoamericana 9 (1993), 293–314. [Cun] J. Cuntz, K-theoretic amenability for discrete groups, J. f¨ur reine angew. Math. 344 (1983), 180–195. [CowH] M. Cowling and U. Haagerup, Completely bounded multipliers of the Fourier algebra of a simple Lie group of real rank one, Invent. Math. 96 (1989), 507–549. [Day1] M.M. Day, Amenable semigroups, Illinois J. Math. 1 (1957), 509–544. [Day2] M.M. Day, Fixed-point theorems for compact convex sets, Illinois J. Math. 5 (1961), 585–590. [Day3] M.M. Day, Convolutions, means, and spectra, Illinois J. Math. 8 (1964), 100–111. [DeSS] W.A. Deuber, M. Simonovitz and V.T. S´os, A note on paradoxical metric spaces, Studia Math. 30 (1995), 7–23.

[Dod] J. Dodziuk, Difference equations, isoperimetric inequality, and transience of certain random walks, Trans. Amer. Math. Soc. 284 (1984), 787–794. [DoKa] J. Dodziuk and L. Karp, Spectra and function theory for combinatorial Laplacians, Contemp. Math. 73 (1988), 25–40. [DoKe] J. Dodziuk and W.S. Kendall, Combinatorial Laplacians and isoperimetric inequality, in “From local times to global geometry, control and physics”, K.D. Elworthy Ed., Pitman Research Notes in Math. Series 150 (1986), 68–74. [DouF] R. Dougherty and M. Foreman, Banach-Tarski decompositions using sets with the property of Baire, J. Amer. Math. Soc. 7 (1994), 75–124. [Eck] B. Eckmann, Amenable groups and Euler characteristic, Comment. Math. Helv. 67 (1992), 383–393. [Eff] E.G. Effros, Property Γ and Inner Amenability, Proc. Amer. Math. Soc. 47 (1975), 483–486. [Ele1] G. Elek, The K-theory of Gromov’s translation algebras and the amenability of discrete groups, Proc. Amer. Math. Soc. 125 (1997), no. 9, 2551–2553. [Ele2] G. Elek, Amenability, ℓp-homologies and translation invariant functionals, J. Austral. Math. Soc. Ser. A 65 (1998), no. 1, 111–119. [Eym1] P. Eymard, Moyennes invariantes et repr´esentations unitaires, Springer Lecture Notes in Math. 300, 1972. [Eym2] P. Eymard, Initiation `a la th´eorie des groupes moyennables, Springer Lecture Notes in Math. 497 (1975), 89–107. [Fol] E. Følner, On groups with full Banach mean value, Math. Scand. 3 (1955), 243–254. [Ger] P. Gerl, Random walks on graphs with a strong isoperimetric inequality, J. Theoret. Probab. 1 (1988), 171–187. [GiH1] T. Giordano and P. de la Harpe, Groupes de tresses et moyennabilit´e int´erieure, Arkiv f¨or Mat. 29 (1991), 63–72. [GiH2] T. Giordano and P. de la Harpe, Moyennabilit´e des groupes d´enombrables et actions sur les espaces de Cantor, C. R. Acad. Sci. Paris S´er. I Math. 324 (1997), no. 11, 1255–1258. [Gre1] F.P. Greenleaf, Invariant means on topological groups and their applications, Van Nostrand, 1969. [Gre2] F.P. Greenleaf, Amenable actions of locally compact groups, J. Functional Analysis 4 (1969), 295–

315.
[Gri1] R.I. Grigorchuk, Symmetrical random walks on discrete groups, in “Multicomponent random sys- tems”, R.L. Dobrushin, Ya. G. Sinai and D. Griffeath Eds, Advances in Probability and Related Topics 6 (Dekker 1980), 285–325. [Gri2] R.I. Grigorchuk, The growth degrees of finitely generated groups and the theory of invariant means, Math. USSR Izv. 25 (1985), 259–300 [Russian original: Izv. Akad. Nauk. SSSR Ser. Mat. 48 (1984), no. 5, pp. 939–985]. [Gri3] R.I. Grigorchuk, Degrees of growth of p-groups and torsion–free groups, Math. USSR Sbornik 54 (1986), 185–205 [Russian original: Mat. Sb. (N.S.) 126(168) (1985), no. 2, pp. 194–214, 286]. [Gri4] R.I. Grigorchuk, supramenability and the problem of occurence of free semigroups, Functional Anal- ysis and its Applications 21:1 (1987), 64–66 [Russian original: pp. 74–75]. [Gri5] R.I. Grigorchuk, Topological and metric types of surfaces that regularly cover a closed surface, Math. USSR Izvestiya 34:3 (1990), 517–553 [Russian original: Izv. Akad. Nauk SSSR Ser. Mat. 53 (1989), no. 3, pp. 498–536, 671]. [Gri6] R.I. Grigorchuk, On a problem of Day on nonelementary amenable groups in the class of finitely presented groups, Math. Notes 60:5 (1996), 580–582 [Russian original: pp. 774–775]. [Gri7] R.I. Grigorchuk, An example of a finitely presented amenable group which does not belong to the class EG, Mat. Sb. 189, (1998), no. 1, 79-100. [GriH] R.I. Grigorchuk and P. de la Harpe, On problems related to growth, entropy and spectrum in group theory, J. Dynamical and Control Systems 3 (1997), 51–89. [GrLP] M. Gromov, J. Lafontaine and P. Pansu, Structures m´etriques pour les vari´et´es riemanniennes, Cedic / F. Nathan, 1981.

[Gro1] M. Gromov, Volume and bounded cohomology, Publ. IHES ´ 56 (1982), 1–99. [Gro2] M. Gromov, Hyperbolic groups, in “Essays in Group Theory”, S.M. Gerstern Ed., M.S.R.I. Publ. 8, Springer (1987), 75–263. [Gro3] M. Gromov, Asymptotic invariants of infinite groups, Volume 2 of “Geometric group theory”, Ed.

G.A. Niblo and M.A. Roller, London Math. Soc. Lecture Note Series 182, 1993.
[Har1] P. de la Harpe, Moyennabilit´e de quelques groupes topologiques de dimension infinie, C. R. Acad. Sci. Paris S´er. A-B 277 (1973), A1037–A1040. [Har2] P. de la Harpe, Moyennabilit´e du groupe unitaire et propri´et´e P de Schwartz des alg`ebres de von Neumann, in “Alg`ebres d’op´erateurs (S´em., Les Plans-sur-Bex, 1978)”, Springer Lecture Notes in Math. 725 (1979), 220–227. [Har3] P. de la Harpe, Classical groups and classical Lie algebras of operators, in “Operator algebras and applications”, Proc. Sympos. Pure Math., Amer. Math. Soc. 38 - 1 (1982), 477–513. [Har4] P. de la Harpe, Free groups in linear groups, Enseign. Math. 29 (1983), 129–144. [HS1] P. de la Harpe and G. Skandalis, Un r´esultat de Tarski sur les actions moyennables de groupes et les partitions paradoxales, Enseign. Math. 32 (1986), 121–138. [HS2] P. de la Harpe and G. Skandalis, Les r´eseaux dans les groupes semi-simples ne sont pas int´erieurement moyennables, Enseign. Math. 40 (1994), 291–311. [Harr] T.E. Harris, Transient Markov chains with stationary measures, Proc. Amer. Math. Soc. 8 (1957), 937–942. [Hay] W.K. Hayman, Meromorphic functions, Oxford University Press, 1964. [Hel] A. Ya. Helemskii, The homology of Banach and topological algebras, Kluwer Academic Publishers, 1989 [Russian original: Moscow University Press, 1986]. [Iwa] K. Iwasawa, On some types of topological groups, Annals of Math. 50 (1949), 507–557. [Joh] B.E. Johnson, Cohomology in Banach algebras, Mem. Amer. Math. Soc. 127, 1972. [Jol] P. Jolissaint, Moyennabilit´e int´erieure du groupe F de Thompson, C.R Acad. Sci. Paris S´er. I 325 (1997), no. 1, 61–64. [Kai1] V. Kaimanovich, Dirichlet norms, capacities and generalized isoperimetric inequalities for Markov operators, Potential Analysis 1 (1992), 61–82. [Kai2] V. Kaimanovich, Equivalence relations with amenable leaves need not be amenable, in “Topology, ergodic theory, real algebraic geometry”, Amer. Math. Soc. Transl. Ser. 2, 202 (2001) 151–166. [Kai3] V. Kaimanovich, Amenability, hyperfiniteness, and isoperimetric inequalities, C. R. Acad. Sci. Paris

S. I Math. 325 (1997), no. 9, 999–1004.
[Kan1] M. Kanai, Rough isometries and the parabolicity of Riemannian manifolds, J. Math. Soc. Japan 38 (1986), 227–238. [Kan2] M. Kanai, Analytic inequalities, and rough isometries between non-compact Riemannian manifolds, in “Curvature and topology of Riemannian manifolds-Proceedings, Katata 1985”, Springer Lecture Notes in Math. 1201 (1986), 122–137. [KaWe] Y. Katznelson and B. Weiss, The classification of non-singular actions, revisited, Ergod. Th. & Dynam. Sys. 11 (1991), 333–348. [Kaz] D. Kazhdan, Connection of the dual space of a group with the structure of its closed subgroups, Funct. Anal. and its Appl. 1 (1967), 63–65 [Russian original: Funkcional. Anal. i Priloˇzen. 1 (1967) 71–74]. [Kel] J.L. Kelley, General topology, Van Nostrand, 1955. [Kes1] H. Kesten, Symmetric random walks on groups, Trans. Amer. Math. Soc. 92 (1959), 336–354. [Kes2] H. Kesten, Full Banach mean values on countable groups, Math. Scand. 7 (1959), 146–156. [KoNo] S. Kobayashi and K. Nomizu, Foundations of differential geometry, Volume I, Interscience, 1963. [Kou] V.D. Mazurov and E.I. Khukhro (Editors), Unsolved problems in group theory-The Kourovka notebook, thirteenth augmented edition, Russian Academy of Sciences, Siberian Division, Novosibirsk,

1995.

[KPR] A. Kumjian, D. Pask and I. Raeburn, Cuntz-Krieger algebras of directed graphs, Pacific journal of mathematics 184 (1998), no. 1, 161–174. [KPRR] A. Kumjian, D. Pask, I. Raeburn and J. Renault, Graphs, groupoids, and Cuntz-Krieger algebras,

J. Functional Analysis 144 (1997), 505–541.
[Lacz] M. Laczkovich, Equidecomposability and discrepancy; a solution of Tarski’s circle squaring problem,

J. reine angew. Math. (Crelle’s Journal) 404 (1990), 17–117.
[Lot] J. Lott, The zero-in-the-spectrum question, Enseign. Math. 42 (1996), 341–376. [Lub] A. Lubotzky, Discrete groups, expanding graphs and invariant measures, Birkh¨auser, 1994. [McM1] C. McMullen, Amenability, Poincar´e series and quasiconformal maps, Invent. Math. 97 (1989), 95–127. [McM2] C. McMullen, Riemann surfaces and the geometrization of 3-manifolds, Bull. Amer. Math. Soc. (N.S.) 27 (1992), 207–216. [MaMT] S. Markvorsen, S. McGuiness and C. Thomassen, Transient random walks on graphs and metric spaces with applications to hyperbolic surfaces, Proc. London Math. Soc. (3) 64 (1992), 1–20. [Mir] L. Mirsky, Transversal theory, Academic Press, 1971. [Moh] B. Mohar, Isoperimetric inequalities, growth, and the spectrum of graphs, Linear Algebra Appl. 103 (1988), 119–131. [Moo] C.C. Moore, Amenable subgroups of semisimple groups and proximal flows, Israel J. Math. 34 (1979), 121–138. [Nam] I. Namioka, Følner’s condition for amenable semi-groups, Math. Scand. 15 (1964), 18–28. [Nas] C.St.J.A. Nash-Williams, Marriage in denumerable societies, J. Combinatorial Theory A 19 (1975), 335–366. [Nek1] V. Nekrashevych, On equivalence of nets in hyperbolic spaces, Dopov. Nats. Akad. Nauk Ukr., Mat. Prirodozn. Tekh. Nauki (1997), no. 11, 18–21. [Nek2] V. Nekrashevych, Quasi-isometric hyperbolic groups are bi-Lipschitz equivalent, Dopov. Nats. Akad. Nauk Ukr., Mat. Prirodozn. Tekh. Nauki (1998), no. 1, 32–35. [NeuH] H. Neumann, Varieties of groups, Springer, 1967. [NeuJ] J. von Neumann, Zur allgemeinen Theorie des Masses, Fund. Math. 13 (1929), 73–116 and 333 (= Collected works, vol. I, pp. 599–643). [Nev] R. Nevanlinna, Analytic functions, Springer, 1970 [Second German edition 1953]. [Ol1] A. Yu. Ol’shanskii, On the problem of the existence of an invariant mean on a group, Russian Math. Surveys 35:4 (1980), 180–181 [Russian original: Uspekhi Mat. Nauk. 35:4 (1980) pp. 199–200]. [Ol2] A. Yu. Ol’shanskii, Geometry of defining relations in groups, Kluwer Academic Publishers 1991 [Russian original: Nauka Publ., Moscow, 1989]. [OrWe] D.S. Ornstein and B. Weiss, Entropy and isomorphism theorems for actions of amenable groups,

J. d’Analyse Math. 48 (1987), 1–141.
[Oss] R. Ossermann, The isoperimetric inequality, Bull. Amer. Math. Soc. 84 (1978), 1182–1238. [Pap] P. Papasoglu, Homogeneous trees are bi-Lipschitz equivalent, Geom. Dedicata 54 (1995), 301–306. [Pat] A.T. Paterson, Amenability, Math. Surveys and Monographs 29, Amer. Math. Soc., 1988. [PiSa] C. Pittet and L. Saloff-Coste, Amenable groups, isoperimetric profiles and random walks, in “Geo- metric group theory down under (Canberra, 1996)”, de Gruyter (1999), 293–316. [Pop1] S. Popa, Classification of subfactors and of their endomorphisms, CBMS Lecture Notes 86 Amer. Math. Soc., 1995. [Pop2] S. Popa, Amenability in the theory of subfactors, Operator algebras and quantum field theory (Rome, 1996), 199–211, Int. Press, Cambridge, MA, 1997. [Pru] W.E. Pruitt, Eigenvalues of non-negative matrices, Ann. Math. Stat. 35 (1964), 1797–1800. [Rei] H. Reiter, Classical harmonic analysis and locally compact groups, Oxford University Press, 1968. [Ric1] N.W. Rickert, Some properties of locally compact groups, J. Austral. Math. Soc. 7 (1967), 433–454. [Ric2] N.W. Rickert, Amenable groups and groups with the fixed point property, Trans. Amer. Math. Soc. 127 (1967), 221–232.

[Ros1] J.M. Rosenblatt, A generalization of Følner’s condition, Math. Scand. 33 (1973), 153–170. [Ros2] J.M. Rosenblatt, Invariant measures and growth conditions, Trans. Amer. Math. Soc. 193 (1974), 33–53. [Sac] R. Sacksteder, Foliations and pseudogroups, American J. Math. 87 (1965), 79–102. [Sch] K. Schmidt, Amenability, Kazhdan’s property T, strong ergodicity and invariant means for ergodic group-actions, Ergod. Th. & Dynam. Sys. 1 (1981), 223–236. [Sir] V.L. Sirvanjan, Embedding the group B(∞, n) in the group B(2, n), Math. USSR Izvestiya 10:1 (1976), 181-189 [Russian original: Izv. Akad. Nauk SSSR Ser. Mat. 40 (1976), no. 1, pp. 190-208]. [Soa] P.M. Soardi, Potential theory on infinite networks, Springer Lecture Notes in Math. 1590, 1994. [Ste] A.M. Stepin, Approximation of groups and group actions, the Cayley topology, in “Ergodic theory of Z d -actions”, M. Pollicott and K. Schmidt Eds, Cambridge Univ. Press (1996), 475–484. [Sto] S. Sto¨ılov, Teoria functiilor de o variabila complexa, vol. II, Editura Academiei R. S. Romania, 1954. [Tar] A. Tarski, Collected papers (4 volumes), Birkh¨auser, 1986. [Tar1] A. Tarski, Sur les fonctions additives dans les classes abstraites et leurs applications au probl`eme de la mesure, C.R. S´eances Soc. Sci. Lettres Varsovie, Cl III 22 (1929), 114–117 (= [Tar], vol. 1, pp. 245-248). [Tar2] A. Tarski, Algebraische Fassung des Massproblems, Fund. Math. 31 (1938), 47–66 (= [Tar], vol. 2, pp. 453-472). [Tar3] A. Tarski, Cardinal algebras, Oxford University Press, 1949. [Tit] J. Tits, Free Subgroups in Linear Groups, J. of Algebra 20 (1979), 250–270. [Var] N. Varopoulos, Isoperimetric inequalities and Markov chains, J. Functional Analysis 63 (1985), 215–239. [Wag] S. Wagon, The Banach-Tarski paradox, Cambridge University Press, 1985. [Weis] B. Weiss, Orbit equivalence of nonsingular actions, in “Th´eorie ergodique, Les Plans-sur-Bex, 23-29 mars 1980”, Monographie de L’Enseignement Math´ematique 29, 1981, 77–107. [Why] K. Whyte, Amenability, bilipschitz equivalence, and the von Neumann conjecture, Duke Math. J. 99 (1999), no 1, 93–112. [Woe] W. Woess, Random walks on infinite graphs and groups-a survey on selected topics, Bull. London Math. Soc. 26 (1994), 1–60. [Zim] R.J. Zimmer, Ergodic theory and semi-simple groups, Birkh¨auser, 1984. [ZoK] V.A. Zorich and V.M. Kesel’man, On the conformal type of a Riemannian manifold, Functional Analysis and its Applications 30:2 (1996), 106–117 [Russian Original: pp. 40-55].

## VI. Comments and corrections (March 2016)

On the article by Deuber, Simonovits and S´os, and their terminology of expo- nential growth. There is an annotated version of the 1995 version, dated 2004 [DeSS–04], and an exposition of related material [ElSo–05]. In the annotated version, the authors ob- serve that their terminology of exponential growth is not standard in the group theory literature.

On No. 11 and elementary amenable groups. Let B₀ denote the class consisting of all finite groups and the infinite cyclic group. The following fact was shown by Chou and refined by Osin [Osin–02, Theorem 2.1]: the class EG of elementary amenable groups is the smallest class of groups which contains the trivial group {1}, which is closed under taking direct limits, and which is such that a group G is in EG whenever there exists an extension {1} → N → G → Q → {1} with N ∈ EG and Q ∈ B₀.

Nekrashevych [Nekr] has recently discovered examples of finitely generated infinite groups that are simple, periodic, and of intermediate growth. In particular they are amenable (be- cause of intermediate growth) and not elementary amenable (either because infinite finitely generated simple groups cannot be elementary amenable, or because infinite finitely gen- erated periodic groups cannot be elementary amenable – both observations go back to Chou).

On No. 13 and the space of marked groups. The space of marked groups has received a considerable amount of attention. Besides the articles cited in No. 13, we indicate [ChGu–05], [CoGP–07], and [BCGS–14]. See also [WeWi, Corollary 6.25] for an original proof of the existence of finitely generated groups that are amenable and are not elementary amenable: in the appropriate space of marked groups, the set of amenable groups is Borel and the set of elementary amenable groups is not.

On No. 14 and subexponentially amenable groups. There are amenable groups (i.e. groups in AG) that are not subexponentially amenable (i.e. not in BG). Indeed, the so-called Basilica group was first shown to be not in BG [GrZu–02], and later shown to be amenable [BaVi–05]. The method of Bartholdi and Virag was streamlined and generalized in [Kaim–05]. Further examples can be found in [Ersc–06], [Brie–09], [BaKN–10]. The finitely generated amenable simple groups that appear in [JuMo–13] are also amenable and not subexponentially amenable.

On Nos. 15 and 24, Ahlfors’ notion of regular exhaustion, and Bogolyubov’s ideas on amenability for topological groups. In [Roe–88], there is a discussion of regular exhaustion, introduced by Ahlfors in 1935 [Ahl]. In [GrHa], there is a discussion of Bogolyubov’s ideas on amenability, in his 1939 article [BogL] which went almost unnoticed. There is an exposition of basic material on amenability of topological groups (and the important case of locally compact groups) in Chapter II.G of [BeHV–08].

On No. 15, amenability of groups and cellular automata. Let G be a group and A a finite set. Equip AG = {u : G → A} with its prodiscrete topology (i.e. the topology of pointwise convergence) and with the shift action of G defined by gu(h) := u(g −1

h) for
all g,h ∈ G and u ∈ AG. A cellular automaton over G is a continuous map τ : AG → AG that is G-equivariant, i.e., satisfies τ (gu) = gτ (u) for all g ∈ G and u ∈ AG. For two maps u,v ∈ AG write u ≈ v if they coincide outside of a finite subset of G. It is clear that ≈ is an equivalence relation. A map τ : AG → AG is said to be pre-injective if its restriction to each ≈-equivalence class is injective. Then the Garden of Eden theorem [CeMS–99] (see also [Gro–99b]), originally established by Moore [Moo–63] and Myhill [Myh–63] for G=Z, states that a cellular automaton over an amenable group is surjective if and only if it is pre-injective. It follows from[Bart–10] that if a group G is non-amenable then there exist cellular automata over G that are surjective but not pre-injective. Thus, the Garden of Eden theorem yields a characterization of amenability for groups in terms of cellular automata. For more on the Garden of Eden theorem (consequences and variations) we refer to [CeCo–10].

On No. 17, inner amenability, and coamenability. An old question on inner amenabil- ity from [Eff] has been solved in [Vaes–12]. Several claims of Theorem 5 in [BeHa] have to be corrected, as in [Stal–06, Section 3]. For the notion of coamenability of a subgroup of a group, see also [MoPo–03] and [Pest–03].

On Definition 18, Question 22, and Tarski numbers. There are other definitions of Tarski numbers, see [ErSP–15, Appendix A]. Since 1999, there has been some progress on understanding of Tarski numbers. For example, there are 2-generated non-amenable groups with arbitrarily large Tarski numbers, there are groups which we know have Tarski number exactly 5, or 6, and every number τ ≥ 4 is the Tarski number of some faithful transitive action of a finitely generated free group. See [OzSa–13], [ErSP–15], [Gola–a], and [Gola–b].

On Definition 29 and the reference [GrLP]. In its second edition, this book has been considerably expanded [Gro–99a].

On Definition 30 and the terminology “doubling condition”. It is unfortunate that this terminology is used in several incompatible meanings. Some authors use them in our sense, see e.g. [Kapo–02]. But many more authors use them in a completely different meaning, most often for metric spaces with measures, and occasionally for metric spaces as such; see e.g. [Gro–99a], [Hein–01] and [LoVi–07]. More precisely, a metric space X is called doubling if there exists a constant C > 0 such that, for all d > 0, any subset of X of diameter at most d can be covered by C subsets of X of diametrer at most d/2 [Hein–01, Definition 10.13]. The doubling metric spaces are precisely the spaces of finite Assouad dimension; compare [Hein–01, Definition 10.15]. In retrospect, our terminology for the notion of Defintion 30 was unfortunate. A change of terminology there should have some effect on the terminology “doubling characteristic distance” of No. 53.

On Section III.1, discrete and locally finite metric spaces, and uniform notions. In the published version, just before Defintion 28, we have unfortunately used the word “discrete” for what should be “locally finite”. For a metric space (X,d), the four following properties should not be confused:

- (X,d) is discrete if, for every x ∈ X, there exists δx> 0 such that d(x,y) ≥ δx for all y ∈ X r {x}; note that (X,d) is discrete if and only if the topology on X defined by d is discrete;
- (X,d) is uniformly discrete if there exists δ > 0 such that d(x,y) ≥ δ for all x,y ∈ X such that x 6= y;
- (X,d) is locally finite if every subset of X of finite diameter is finite;
- (X,d) is uniformly locally finite if, for every D ≥ 0, there exists a constant C such that every subset of X of diameter at most D has at most C elements.
Note that a discrete metric space is locally finite if and only if it is proper, i.e. if and only if its closed balls are compact. Note also that a uniformly locally finite metric space need not be uniformly discrete (example: the subspace {n ∈ Z | n ≥ 1} ∪ {n + 2 −n | n ≥ 1} of

the real line). Let X be a connected graph, and (X⁰,d) its vertex set together with the combinatorial distance function; then X⁰ is always uniformly discrete, and X⁰ is locally finite [respectively uniformly locally finite] if and only if X is locally finite [respectively of bounded degree]. In the present version (unlike in the published version), we have used “locally finite” instead of “discrete” in Nos. 28 to 36. Proposition 38, on invariance of amenability by quasi-isometries, holds for uniformly locally finite metric spaces.

An example in [DiMW]. Here is the last example of [DiMW], showing that the hypothesis of uniform local finiteness cannot be deleted in Proposition 38. Consider the graph X defined as follows:

· it has vertices (n, 1) for all n ∈ Z with n ≥ −1, and (n,k) for all n ≥ 1 and k ∈ N such that 2 ≤ k ≤ 2 n; · it has edges connecting (n, 1) to (n + 1, 1) for all n ∈ Z with n ≥ −1, and (n, 1) to (n,k) for all n ≥ 1 and k ∈ N such that 2 ≤ k ≤ 2 n.

Observe that X is locally finite and not uniformly locally finite. Denote by X⁰ the vertex set of this graph, considered as a metric space for the combinatorial metric, say d; observe that X⁰ is a uniformly discrete metric space. Let Φ : X⁰ 7−→ X⁰ be the mapping defined as follows:

· Φ(−1, 1) = Φ(0, 1) = (−1, 1); · Φ(n,k) = Φ(n,k + 2 n−1 ) = (n − 1,k) for all n ≥ 1 and k with 1 ≤ k ≤ 2 n−1.

Then Φ is a bounded perturbation of the identity and all its fibers have two elements, in other terms d(Φ(x),x) ≤ 3 and |Φ −1

(x)| = 2 for all x ∈ X⁰.
Hence X⁰ satisfies the Gromov condition of Definition 29, and X⁰ is paradoxical by Theo- rem 32. Consider also the subgraph of this graph with vertex set Y 0 = {(n, 1) | n ∈ Z,n ≥ −1} and edges connecting (n, 1) to (n + 1, 1) for all n ∈ Z with n ≥ −1; observe that this graph is a half line, and that the corresponding discrete metric space Y is amenable. There is an obvious quasi-isometry from X⁰ to Y 0, that maps (n,k) to (n, 1) for all (n,k) ∈ X⁰. Yet X⁰ is paradoxical and Y 0 amenable.

On metric spaces for which amenability could make sense. Logically, Definitions 28, 29, 30 would make sense for every metric space. In Theorem 32 implications

(v) (vi) m ⇓
(vi) ⇐ (i) ⇔ (ii) ⇒ (iii) ⇒ (iv)

would still be correct. But local finiteness is important for our proof of (iv) ⇒ (v). Indeed, Hall-Rado Theorem, No. 35, does not carry over to arbitrary bipartite graphs, as the following example shows.

Consider the bipartite graph B = B(Y,Z; E) of which the vertex set is the disjoint union of two sets given with bijections with the integers, say α : Y −→ N and β : Z −→ N (recall that N contains 0), and the edge set is

E = {(y,z) ∈ Y × Z | α(y) = β(z) + 1} ⊔ {(y,z) ∈ Y × Z | α(y) = 0}.

in other terms, α −1 (n + 1) ∈ Y has a unique neighbour β −1

(n) for all n ≥ 0, and the set
of neighbours of α −1

(0) is the whole of Z. Then |∂EF | ≥ |F | for all every finite subset
F of either Y or Z, but there does not exist any (1, 1)-matching of B, i.e. B satisfies the hypothesis of Hall-Rado Theorem, but not the conclusion. We wish to stress that local finiteness is important for our Theorem 32, and than an even stronger condition, uniform local finiteness, is important for Proposition 38.

On Remark 42 and metric spaces for which amenability does make sense. A subspace Y of a metric space X is cobounded if supx∈Xd(x,Y) < ∞. A subspace Y of X which is both uniformly discrete and cobounded is a net, as defined in Remark 42, also called a metric lattice [CoHa, Section 3.C]. An application of Zorn Lemma shows that every metric space contains metric lattices. A metric space X is uniformly coarsely proper if there exists R₀ ≥ 0 such that, for every R ≥ 0, there exists an integer N such that every ball of radius R in X can be covered by N balls of radius R₀, equivalently if X contains a uniformly locally finite metric lattice (for this equivalence, and others, see [CoHa, Proposition 3.D.16]). For uniformly coarsely metric spaces, amenability makes good sense, and is invariant by coarse equivalence, in particular is invariant by quasi-isometry.

On Lemma 50 and an isoperimetric inequality. A better inequality than that of the end of No. 50 appears in [Moha–88, Theorem 3.1(b)]. Particularized to our situation (regular graph) and with our notation, it reads

d² ι ∗

(X) ≥ (1 − ρ(X)) d − 1 − (1 − ρ(X))
(note that ρ(X) ≤ 1). We are grateful to T. Nagnibeda for this reference.

On No. 52 and the formula expressing ρ in terms of α. For an elaboration of this formula, see [Bart–99]. There, Bartholdi establishes an equality between two generating functions, one related to numbers of circuits of length n in some appropriate graph, and the other related to numbers of circuits of length n with no backtracking in the same graph; the formula of No. 52 is then obtained as the equality between the radii of convergence of these two formal power series.

On No. 61 and infinite amenable quotients of Burnside groups. The existence of such quotients still appears as an open question in a more recent edition of the Kourovka Notebook [Kour–15].

On Question 62.b and amenable quotients of Fmhaving large growth rate. Let G be a finitely generated group and S a finite generating set. For every integer k ≥ 0, denote by β S G

(k) the number of elements g ∈ G that can be written as products of at

most k elements in√S ∪ S −1. The exponential growth rate of the pair (G,S) is the limit ω(G,S) = limk→∞ k β S G

(k); the existence of the limit follows from the submultiplicativity
of the sequence (β S G

(k))k≥0.
The answer to the analogue for exponential growth rates of Question (b) in No. 62 is negative; indeed the following is shown in [ArGG–05]. Consider an integer m ≥ 2 and the free group Fmof rank m; there exists a sequence (Nn)n≥1of normal subgroups of Fmsuch that the quotient group Gn:= Fm/Nnis amenable for all n ≥ 1 and limn→∞ω(Gn,Sn) = 2m − 1, where Snstands for the image of a free generating set of Fmby the canonical projection of Fmonto Gn. Moreover, the sequence (Nn)n≥1can be chosen such that Gnis abelian-by-nilpotent for all n ≥ 1, or metabelian-by-finite for all n ≥ 1.

The minimal growth rate of a finitely generated group G is the number ω(G) = infSω(G,S), where the infimum is taken over all finite generating sets S of G. For a group which can be generated by m elements, it is standard that 1 ≤ ω(G) ≤ 2m − 1, with equality on the right if and only if G is free of rank m. For this and more on minimal growth rates, see [GriH]. As much as we know, Question 62.b itself, on ω(G), is still open: For m ≥ 2, does there exist a sequence (Nn)n≥1of normal subgroups of Fmsuch that the quotient group Gn= Fm/Nnis amenable for all n ≥ 1 and limn→∞ω(Gn) = 2m − 1?

A misprint in No. 62. Watch out: with the normalization chosen in our paper (the √ √ same as in the original paper [Kest–59]), ρ(Fm) = 2m − 1/m; the value 2m − 1 of the published version of our paper is a misprint.

On No. 63, and equivalent definitions of supramenability for groups. The fol- lowing is established (among other things) in [KeMR–13]. For a group G (which need not be finitely generated), the following conditions are equivalent:

- G is supramenable,
- every cocompact action of G on a locally compact Hausdorff space admits a non- zero invariant Radon measure,
- there is no injective Lipschitz map from the free group of rank two to G.
A map f from a group G to a group H is Lipschitz if, for every finite subset S of G, there exists a finite subset T of H such that f (x)f (y) −1 ∈ T for every x,y ∈ G with xy −1 ∈ S.

On No. 64, and types of growth for locally finite metric spaces. The notions of this definition, i.e. subexponential growth, exponential growth, and superexponential growth, should be restricted to uniformly locally finite metric spaces (rather than to discrete metric spaces as in the 1999 publication). Note that they are meaningfull for locally finite metric spaces, but in this context they are not invariant by quasi-isometry. See the example given above in the comment on Proposition 38, or [CoHa, Example 3.D.7].

On isoperimetric profiles, as in the remark that follows Lemma 65. For precise estimates of various isoperimetric profiles – or, equivalently, of the corresponding Følner functions – see [Ersc–03].

On the terminology used for Proposition 67: coarsely connected metric spaces. Rather than “long-range connected”, here is the terminology used in various places, in- cluding [CoHa]: a metric space X is coarsely connected if there exists a constant C > 0 ′ such that for every pair of points (x,x) in X, there exists a finite sequence of points ′
(x₀ = x,x₁,...,xn= x) in X such that d(xi−1,xi)≤C for all i ∈ {1,...,n}. The point
is that coarse connectedness is invariant by coarse equivalence.

On Questions 70 and 73 on supramenable groups. At the best of our knowledge, these two questions are still open:

- does there exist a supramenable group of exponential growth? (Rosenblatt’s question);
- is it true that the direct product of two supramenable groups is always supra- menable?
On Question 76, of Trofimov. This appears still as an open question in a more recent edition of the Kourovka Notebook [Kour–15].

References

[ArGG–05] G.N. Arzhantseva, V.S. Guba and L. Guyot, Growth rates of amenable groups, J. Group Theory 8 (2005), no.3, 389–394. [Bart–99] L. Bartholdi, Counting paths in graphs, Enseign. Math. 45 (1999), 83–131. [Bart–10] L. Bartholdi, Gardens of Eden and amenability on cellular automata, J. Eur. Math. Soc. (JEMS), 12 (2010), 241–248. [BaVi–05] L. Bartholdi and B. Vir´ag, Amenability via random walks, Duke Math. J. 130 (2005), 39–56. [BaKN–10] L. Bartholdi, V. Kaimanovich and V. Nekrashevych, On amenability of automata groups, Duke Math. J. 154 (2010), 575–598. [BeHV–08] B. Bekka, P. de la Harpe and A. Valette, Kazhdan’s Property (T), Cambridge University Press, 2008. [BCGS–14] R. Bieri, Y. Cornulier, L. Guyot and R. Strebel, Infinite presentability of groups and conden- sation, J. Inst. Math. Jussieu 13 (2014), 811–848. [Brie–09] J. Brieussel, Amenability and non-uniform growth of some directed automorphisms groups of rooted tree, Math. Z. 263 (2009), 265–293. [CeCo–10] T. Ceccherini-Silberstein and M. Coornaert, Cellular automata and groups, Springer Mono- graphs in Mathematics, Berlin, 2010. [CeMS–99] T. Ceccherini-Silberstein, A. Mach`ı, and F. Scarabotti, Amenable groups and cellular au- tomata, Ann. Inst. Fourier (Grenoble), 49 (1999), 673–685. [ChGu–05] C. Champetier and V. Guirardel, Limit groups as limits of free groups, Israel J. Math. 146 (2005), 1–75. [CoGP–07] Y. de Cornulier, L. Guyot and W. Pitsch, On the isolated points in the space of groups, J. Algebra 307 (2007), 254–277. [CoHa] Y. de Cornulier and P. de la Harpe, Metric geometry of locally compact groups, Book project, arXiv:1403.3796v3, 2 Feb 2015. [DeSS–04] W.A. Deuber, M. Simonovitz and V.T. S´os, A note on paradoxical metric spaces, Studia Math. 30 (1995), 7–23. Annotated version, 2004, available on http://mta.renyi.hu/ miki/walter07.pdf [DiMW] V. Diekert, A. Myasnikov and A. Weiss, Amenability of Schreier graphs and strongly generic algorithms for the conjugacy problem, arXiv:1501.05579v1, 22 Jan 2015.

[ElSo–05]

[Ersc–03]

[Ersc–06] [ErSP–15]

[Gola–a] [Gola–b] [GrZu–02]

[GrHa]

[Gro–99a]

[Gro–99b]

[Harp–00] [Hein–01] [JuMo–13]

[Kaim–05]

[Kapo–02]

[KeMR–13]

[Kest–59] [Kour–15]

[LoVi–07]

[Moha–88]

[MoPo–03]

[Moo–63]

[Myh–63]

[Nekr]

[OzSa–13]

[Osin–02] [Pest–03]

G. Elek and V.T. S´os, Paradoxical decompositions, Walter Deuber Memorial volume, Combin. Probab. Comput. 14 (2005), no. 1-2, 81–105. A, Erschler, On isoperimetric profiles of finitely generated groups, Geom. Ded. 100 (2003), 157–171.
A. Erschler, Piecewise automatic groups, Duke Math. J. 134 (2006), 591–613.
M. Ershov, G. Golan and M. Sapir, The Tarski number of groups, Adv. Math. 284 (2015), 21–53.
G. Golan, Groups with Tarski number 5, arXiv:1406.2097v1, 9 Jun 2014.
G. Golan, Tarski numbers of group actions, arXiv:1406.5689v1, 22 Jun 2014.
R. Grigorchuk and A. Zuk, On a torsion-free weakly branch group defined by a three state automaton, Internat. J. Algebra Comput. 12 (2002), 223–246.
R. Grigorchuk and P. de la Harpe, Amenability and ergodic properties of topological groups: from Bogolyubov onwards, arXiv:1404.7030v2, 23 Jul 2015.
M. Gromov, with appendices by J. Katz, P. Pansu, and S. Semmes, Metric structures for Riemannian and non-Riemannian spaces, edited by J. Lafontaine and P. Pansu, Birkh¨auser,
1999. [Based on the 1981 French original Structures m´etriques pour les vari´et´es riemanniennes, Cedic, 1981.]
M. Gromov, Endomorphisms of symbolic algebraic varieties, J. Eur. Math. Soc. (JEMS), 1 (1999), 109–197.
P. de la Harpe, Topics in geometric group theory, The University of Chicago Press, 2000.
J. Heinonen, Lectures on analysis on metric spaces, Springer, 2001.
K. Juschenko and N. Monod, Cantor systems, piecewise translations and simple amenable groups, Ann. of Math. (2) 178 (2013), 775–787.
V. Kaimanovich, “M¨unchhausen trick” and amenability of self-similar groups, Int. J. Algebra Comput. 15 (2005), 907–937.
I. Kapovich, The nonamenability of Schreier graphs for infinite index quasiconvex subgroups of hyperbolic groups, Enseign. Math. (2) 48 (2002), 359–375.
J. Kellerhals, N. Monod and M. Rørdam, Non-supramenable groups acting on locally compact spaces, Doc. Math. 18 (2013), 1597–1626.
H. Kesten, Symmetric random walks on groups, Trans. Amer. Math. Soc. 92 (1959), 336–354.
V.D. Mazurov and E.I. Khukhro (Editors), Unsolved problems in group theory-The Kourovka notebook, No. 18, arXiv:1401.0300v6, 1 Jun 2015.
J. Lott and C. Villani, Weak curvature conditions and functional inequalities, J. Funct. Anal. 245 (2007), no. 1, 311–333.
B. Mohar, Isoperimetric inequalities, growth, and the spectrum of graphs, Linear Algebra Appl. 13 (1988), 119–131.
N. Monod and S. Popa, On co-amenability for groups and von Neumann algebras, C.R. Math. Acad. Sci. Soc. R. Can. 25 (2003), no 3, 82–87.
E.F. Moore, Machine models of self-reproduction, vol. 14 of Proc. Symp. Appl. Math., Amer- ican Mathematical Society, Providence, 1963, pp. 17–34.
J. Myhill, The converse of Moore’s Garden-of-Eden theorem, Proc. Amer. Math. Soc., 14 (1963), 685–686.
V. Nekrashevych Palindromic subshifts and simple periodic groups of intermediate growth, arXiv:1601.01033v2, 22 Feb 2016.
N. Ozawa and M. Sapir, Non-amenable groups with arbitrarily large Tarski number?, Math- overflow Question 137678, July 25, 2013.
D. Osin, Elementary classes of groups, Mat. Zametki (1) 72 (2002), 84–93.
V. Pestov, On some questions of Eymard and Bekka concerning amenability of homogeneous spaces and induced representations, C.R. Math. Acad. Sci. Soc. R. Can. 25 (2003), no 3, 76–81.

[Roe–88] J. Roe, An index theorem on open manifolds. I, II, J. Differential Geom. 27, no. 1 (1988), 87–113, 115–136. [Stal–06] Y. Stalder, Moyennabilit´e int´erieure et extensions HNN, Ann. Inst. Fourier 56 no. 2 (2006), 309–323. [Vaes–12] S. Vaes, An inner amenable group whose von Neumann algebra does not have property Gamma, Acta Math. 208 (2012), no 2, 389–394. [WeWi] P. Wesolek and J. Williams, Chain conditions, elementary amenable groups, and descriptive set theory, arXiv:1410.0975v4, 5 Feb 2015.

Dipartimento di Ingegneria, Universita` del Sannio, C.so Garibaldi 107, 82100 Ben- evento, Italy E-mail address : tceccher@mat.uniroma3.it

Mathematics Department, Texas A & M University, College Station, TX 77843-3368, USA E-mail address : grigorch@math.tamu.edu

Section de Math´ematiques, Section de math´ematiques, 2–4 rue du Li`evre C.P. 64. CH 1211 Gen`eve 4. Switzerland E-mail address : Pierre.delaHarpe@unige.ch
