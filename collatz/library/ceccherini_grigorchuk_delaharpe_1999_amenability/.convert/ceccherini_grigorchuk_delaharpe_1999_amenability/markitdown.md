|     | AMENABILITY  |                         | AND | PARADOXICAL |     |          | DECOMPOSITIONS |        |             |        | FOR |
| --- | ------------ | ----------------------- | --- | ----------- | --- | -------- | -------------- | ------ | ----------- | ------ | --- |
|     | PSEUDOGROUPS |                         |     | AND         | FOR | DISCRETE |                | METRIC |             | SPACES |     |
|     | TULLIO       | CECCHERINI-SILBERSTEIN, |     |             |     |          | ROSTISLAV      | I.     | GRIGORCHUK, |        |     |
6102 raM 41  ]RG.htam[  1v21240.3061:viXra
|     |     |     |     | AND | PIERRE | DE  | LA HARPE |     |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | -------- | --- | --- | --- | --- |
Abstract.
|     |     | This | is an | expostion | of various | aspects | of amenability |     | and | paradoxical | de- |
| --- | --- | ---- | ----- | --------- | ---------- | ------- | -------------- | --- | --- | ----------- | --- |
compositions for groups,groupactions andmetric spaces. First, we review the formalism
of pseudogroups, which is well adapted to stating the alternative of Tarski, according to
whichapseudogroupwithoutinvariantmeangivesrisetoparadoxicaldecompositions,and
to defining a Følner condition. Using a Hall-Rado Theorem on matchings in graphs, we
showthenforpseudogroupsthatexistenceofaninvariantmeanisequivalenttotheFølner
condition; in the case of the pseudogroup of bounded perturbations of the identity on a
locallyfinite metricspace,theseconditionsaremoreoverequivalenttothenegationofthe
Gromov’s so-called doubling condition, to isoperimetric conditions, to Kesten’s spectral
conditionforrelatedsimplerandomwalks,andtovariousotherconditions. Wedefinealso
the minimal Tarski number of paradoxical decompositions associated to a non-amenable
group action (an integer 4), and we indicate numerical estimates (Sections II.4 and
≥
IV.2). The final chapter explores for metric spaces the notion of supramenability, due for
|     | groups to | Rosenblatt. |     |     |     |     |     |     |     |     |     |
| --- | --------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
I. Introduction
The present exposition shows various aspects of amenability and non-amenability. Our
initial motivation comes from a note on the Banach-Tarski paradox where Deuber, Si-
monovitz and S´os indicate one kind of paradoxical decomposition for metric spaces, in
relation with what they call an “exponential growth” property [DeSS]. Our first pur-
pose is to revisit their work which, in our view, relates paradoxical decompositions with
amenability rather than with growth (see in particular Observation 33 below).
For this, we recall in Chapter II the formalism of set-theoretical pseudogroups which is
well adapted to showing the many aspects of amenability: existence of invariant finitely
additive measures, absence of paradoxical decompositions, existence of Følner sets and
isoperimetric estimates. We also state one version of the basic Tarski alternative: a pseu-
| dogroup | is either | amenable |     | or paradoxical. |     |     |     |     |     |     |     |
| ------- | --------- | -------- | --- | --------------- | --- | --- | --- | --- | --- | --- | --- |
InChapterIII,wespecializethediscussiontometricspacesandpseudogroupsofbounded
perturbations of the identity; metric spaces, there, are locally finite (except at the very end
of the chapter). On one hand, this is an interesting class, with many examples given by
| Date: | March 15,   | 2016.   |                 |     |        |        |              |     |     |     |     |
| ----- | ----------- | ------- | --------------- | --- | ------ | ------ | ------------ | --- | --- | --- | --- |
| 2000  | Mathematics | Subject | Classification. |     | 43A07, | 22F05, | 54E40,05C63. |     |     |     |     |
Key words and phrases. amenability, paradoxicaldecomposition, pseudogroup, metric space.
The authors acknowledge support from the Fonds National Suisse de la Recherche Scientifique.
1

2 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
finitely generated groups. On the other hand, it provides a convenient setting for proving
Følnercharacterization asstatedinChapter II.Wediscuss alsotheKesten characterization
| in terms |     | of simple |     | random | walks. |     |     |     |     |     |     |     |     |
| -------- | --- | --------- | --- | ------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
For a group G which is not amenable, we estimate in Chapter IV the Tarski number
(G) 4,5,..., , which indicates theminimal number ofpieces involved ina paradox-
| T   | ∈   | {   | ∞}  |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ical decomposition of G. It is known that (G) = 4 if and only if G has a subgroup which
T
is free non abelian. We show that one has 5 (G) 34 [respectively 6 (G) 34] for
|     |     |     |     |     |     |     | ≤   | T ≤ |     |     | ≤   | T ≤ |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
some torsion-free groups [resp. for some torsion groups] constructed by Ol’shanskii [Ol1],
and 6 B(m,n) 14 for B(m,n) a Burnside group on m 2 generators of odd
|          | ≤   | T        |             | ≤       |     |     |     |     |     | ≥   |     |     |     |
| -------- | --- | -------- | ----------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| exponent |     | n        | 665 [Ady2]. |         |     |     |     |     |     |     |     |     |     |
|          |     | (cid:0)≥ |             | (cid:1) |     |     |     |     |     |     |     |     |     |
Building upon the seminal 1929 paper by von Neumann [NeuJ], Rosenblatt has defined
for groups a notion of supramenability. He has shown that supramenable groups include
those of subexponential growth, and it is not known whether there are others. In Chapter
V, we investigate supramenability for pseudogroups and for locally finite metric spaces; in
particular, we describe a simple example of a graph which is both supramenable and of
| superexponential |     |     | growth. |     |     |     |     |     |     |     |     |     |     |
| ---------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
We are grateful to Joseph Dodziuk, Vadim Kaimanovich, Alain Valette and Wolf-
gang Woess for useful discussions and bibliographical informations, as well as to Laurent
Bartholdi for Presentation 12, Example 74, and his critical reading of a preliminary version
of this work.1
|     |     |     |     |     | II. | Amenable | pseudogroups |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | ------------ | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | II.1.    | Pseudogroups |     |     |     |     |     |     |
1. Definition. In the present set-theoretical context, a pseudogroup of transformations
G
of a set X is a set of bijections γ: S T between subsets S,T of X which satisfies the
→
| following |       | conditions |      | (as listed, | e.g.,     | in      | [HS1]): |      |     |     |     |     |     |
| --------- | ----- | ---------- | ---- | ----------- | --------- | ------- | ------- | ---- | --- | --- | --- | --- | --- |
| (i)       | the   | identity   | X    | X           | is in     | ,       |         |      |     |     |     |     |     |
|           |       |            |      | →           | G         |         |         |      |     |     |     |     |     |
| (ii)      | if γ: | S          | T is | in ,        | so is the | inverse | γ 1:    | T S, |     |     |     |     |     |
−
|     |     | →   |     | G   |     |     |     | →   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(iii) if γ: S T and δ: T U are in , so is their composition δγ: S U,
|     |     | →   |     |     | →   |     | G   |     |     |     | →   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(iv) if γ: S T is in and if S is a subset of S, the restriction γ S : S γ(S ) is in ,
|     |     |     |     |     |     | ′   |     |     |     |     | ′ ′ | ′   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | →   |     | G   |     |     |     |     |     | |   | →   |     | G   |
(v) if γ: S T is a bijection between two subsets S,T of X and if there exists a finite
→
partition S = S with γ S in for j 1,...,n , then γ is in (where
|     |         |     |          | 1 j     | n j |     | j   |     |     |     |     |     |     |
| --- | ------- | --- | -------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |         |     |          | ⊔ ≤ ≤   |     | |   | G   | ∈ { | }   |     |     | G   | ⊔   |
|     | denotes | a   | disjoint | union). |     |     |     |     |     |     |     |     |     |
Property (v) expresses the fact that is closed with respect to finite gluing up; together
G
with (iv), they express the fact that, for a bijection γ, being in is in some sense a local
G
condition.
1This post on arXiv is the published version (Proc. Steklov Inst. Math. 224 (1999), 57–97) with
the following changes: (i) the caution following Definition 28, (ii) the addition of a missing hypothesis
in Proposition 38 (we are grateful to Volker Diekert for having pointed out this omission to us), (iii) the
| updating |     | of some | references, |     | and (iv) | the correction | of  | a few minor | typos. |     |     |     |     |
| -------- | --- | ------- | ----------- | --- | -------- | -------------- | --- | ----------- | ------ | --- | --- | --- | --- |
Moreover, we have collected comments on several items in a new Chapter VI, after the first list of
references.

|     |     | AMENABILITY |     | AND | PARADOXICAL |     | DECOMPOSITIONS |     |     | 3   |
| --- | --- | ----------- | --- | --- | ----------- | --- | -------------- | --- | --- | --- |
For γ: S T in , we write also α(γ) for the domain S of γ and ω(γ) for its range T.
|     | →   | G   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
For “a pseudogroup of transformations of a set X” , we write shortly “a pseudogroup
G
| ( ,X)”, | or even | “a pseudogroup |     | ”.  |     |     |     |     |     |     |
| ------- | ------- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
| G       |         |                |     | G   |     |     |     |     |     |     |
2. Examples. (i)Anyaction of a groupGonasetX generatesapseudogroup . More
G,X
G
precisely, a bijection γ: S T is in if there exists a finite partition S = S
|     |     |     |     |     | G,X |     |     |     |     | 1 j n j |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
|     |     |     | →   |     | G   |     |     |     | ⊔   | ≤ ≤     |
and elements g ,...,g G such that γ(x) = g (x) for all x S ,j 1,...,n . If there
|     | 1   | n   |     |     |     | j   |     | j     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
|     |     |     | ∈   |     |     |     |     | ∈ ∈ { | }   |     |
exists such a γ, the subsets S,T of X are sometimes said to be G-equidecomposable (or
| “endlich | zerlegungsgleich” |     | in  | [NeuJ]). |     |     |     |     |     |     |
| -------- | ----------------- | --- | --- | -------- | --- | --- | --- | --- | --- | --- |
In case G = X acts on itself by left multiplications, we write instead of .
|     |     |     |     |     |     |     |     | G   | G,G |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     | G   | G   |     |
(ii) Piecewise isometries of a metric space X constitute a pseudogroup i s(X), gener-
P I
ated (in the obvious way) by the partial isometries between subsets of X. Observe that it
may be much larger than the pseudogroup associated as in the previous example with the
group of isometries of X; see for example the metric space obtained from the real line by
gluing two hairs of different length at two distinct points of the line.
(iii)ForametricspaceX,thepseudogroup (X)ofbounded perturbations ofthe identity
W
consists of bijections γ: S T such that sup d(γ(x),x) < . In agreement with the
|     |     |     | →   |     |     | x   | S   | ∞   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
main example of [DeSS], we like to call (X) t∈h e pseudogroup of wobbling bijections; the
W
notion seems to come from the important work by Laczkovich [Lacz]. See also Item 0.5.C
1′′
in [Gro3].
(iv) Given a pseudogroup of transformations of a set X and a subset A of X, the set of
G
bijections γ with α(γ) A and ω(γ) A constitute a pseudogroup of transformations
|               | ∈ G   |     | ⊂   |     | ⊂   |     |     |     |     |     |
| ------------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| of A, denoted | below | by  | .   |     |     |     |     |     |     |     |
(A)
G
(v) From a pseudogroup ( ,X) and an integer k 1, one obtains a pseudogroup of
k
|     |     |     | G   |     |     |     | ≥   |     |     | G   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
transformations of the direct product X of X and 1,...,k , generated by the bijections
k
|     |     |     |     |     |     |     | {   | }   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
of the form
|     |     |     |     | S   | j   |     | T j |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
′
|     |     |     |     | ×{      | }   | −→  | ×{      | }   |     |     |
| --- | --- | --- | --- | ------- | --- | --- | ------- | --- | --- | --- |
|     |     |     |     | ( (x,j) |     |     | (γ(x),j | ′ ) |     |     |
7−→
| where γ: | S T | is in | and 1 | j,j | k.  |     |     |     |     |     |
| -------- | --- | ----- | ----- | --- | --- | --- | --- | --- | --- | --- |
′
|     | →   | G   |     | ≤   | ≤   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
3. Remarks. The above notion of pseudogroup of transformations is strongly motivated
by the study of Banach-Tarski paradoxes, as shown by the first three observations below.
(i) The very definition of a paradoxical decomposition with respect to a group action
| involves | the associated |     | pseudogroup |     | as in Example |     | 2.(i). |     |     |     |
| -------- | -------------- | --- | ----------- | --- | ------------- | --- | ------ | --- | --- | --- |
(ii) Pseudogroups areeasily restricted onsubsets as in Example 2.(iv). This is important
| for the study | of  | supramenability |     | (see | Chapter | V   | below). |     |     |     |
| ------------- | --- | --------------- | --- | ---- | ------- | --- | ------- | --- | --- | --- |
(iii) Pseudogroups are easily induced on oversets, as in Example 2.(v). This is useful in
the setting of a pseudogroup constituted by bijections with domains and range required to
be in a given algebra (or σ-algebra) of subsets of X (for example the measurable sets of a
measure space), and in corresponding variations on the Tarski alternative [HS1].

4 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
| (iv) | For | a pseudogroup |     | (   | ,X), the | set |     |     |     |     |     |     |
| ---- | --- | ------------- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
G
|     |     | = (x,y) | X   | X   | there | exists | γ   | such | that x | α(γ) and | y = | γ(x) |
| --- | --- | ------- | --- | --- | ----- | ------ | --- | ---- | ------ | -------- | --- | ---- |
|     | R   |         | ∈   | ×   |       |        | ∈   | G    |        | ∈        |     |      |
is an equiva (cid:8) lence relation. A(cid:12) natural problem is to study the existence of mea (cid:9) sures µ
(cid:12)
on X such that, for each measurable subset A of X of measure zero, the saturated set
x A there exists a A with (x,a) has also measure zero, see [CoFW], [Kai2],
| {   | ∈ | |     |     | ∈   |     |     | ∈ R} |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
[Kai3].
(v) In a topological context, Conditions (iv) and (v) in Definition 1 are usually replaced
by a condition involving restrictions to open subsets; see [Sac] and page 1 of [KoNo].
(vi) Consider a metric space X, the pseudogroup (X) of Example 2.(iii), and a sub-
W
spaceAofX. Itisthenremarkable(thoughstraightforwardtocheck) thatthepseudogroup
(A) coincides with the restriction of (X) to A in the sense of Example 2.(iv).
| W   |     |     |     |     |     | W   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
II.2. Amenability and paradoxical decompositions - the Tarski alternative
Let ( ,X) be a pseudogroup. We denote by (X) the set of all subsets of X.
|     | G   |     |     |     |     |     |     | P   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
4. Definitions. A -invariant mean on X is a mapping µ: (X) [0,1] which is
|     |     |     | G   |     |     |     |     |     |     | P → |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(fa) finitely additive: µ(S 1 S 2 ) = µ(S 1 )+µ(S 2 ) for S 1 ,S 2 X with S 1 S 2 = ,
|      |     |             |         |         | ∪       |         |         |     |     | ⊂   |     | ∩ ∅ |
| ---- | --- | ----------- | ------- | ------- | ------- | ------- | ------- | --- | --- | --- | --- | --- |
| (in) |     | invariant:  | µ       | ω(γ)    | = µ     | α(γ)    | for all | γ   | ,   |     |     |     |
|      |     |             |         |         |         |         |         | ∈ G |     |     |     |     |
| (no) |     | normalized: |         | µ(X)    | = 1.    |         |         |     |     |     |     |     |
|      |     |             | (cid:0) | (cid:1) | (cid:0) | (cid:1) |         |     |     |     |     |     |
More generally, for A X, a -invariant mean on X normalized on A is a mapping
|     |     |     |     | ⊂   | G   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
µ: (X) [0, ] which satisfies Conditions (fa) and (in) above, as well as
|      | P   | → ∞  |      |     |     |     |     |     |     |     |     |     |
| ---- | --- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| (no) |     | µ(A) | = 1. |     |     |     |     |     |     |     |     |     |
′
The pseudogroup is amenable if there exists a -invariant mean on X, and the triple
|     |     |     | G   |     |     |     |     | G   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
( ,X,A) is amenable if there exists a -invariant mean on X normalized on A. These
| G       |     |                 |     |        |     |         | G       |     |     |     |     |     |
| ------- | --- | --------------- | --- | ------ | --- | ------- | ------- | --- | --- | --- | --- | --- |
| notions |     | are essentially |     | due to | von | Neumann | [NeuJ]. |     |     |     |     |     |
5. Definition. A paradoxical -decomposition of X is a partition X = X X such that
1 2
|       |       |     |      |     | G     |     |       |        |         |     | ⊔   |     |
| ----- | ----- | --- | ---- | --- | ----- | --- | ----- | ------ | ------- | --- | --- | --- |
| there | exist | γ   | with | α(γ | ) = X | and | ω(γ ) | = X (j | = 1,2). |     |     |     |
|       |       | j   |      | j   |       | j   | j     |        |         |     |     |     |
|       |       | ∈   | G    |     |       |     |       |        |         |     |     |     |
A pseudogroup ( ,X) is paradoxical if it has a paradoxical -decomposition, or equiva-
|        |          |     | G          |     |          |       |        |           |     | G   |     |     |
| ------ | -------- | --- | ---------- | --- | -------- | ----- | ------ | --------- | --- | --- | --- | --- |
| lently | (because |     | of Theorem |     | 7 below) | if it | is not | amenable. |     |     |     |     |
6. Remarks. (i) There cannot exist such paradoxical -decomposition if is amenable.
|     |     |     |     |     |     |     |     |     | G   |     | G   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
This is obvious, because (with the notation of Definitions 4 and 5) one cannot have
| 1 = | µ(X) | = µ(X | )+µ(X | )   | = 2 ! |     |     |     |     |     |     |     |
| --- | ---- | ----- | ----- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
|     |      |       | 1     | 2   |       |     |     |     |     |     |     |     |
It is remarkable that there is no further obstruction, as Theorem 7 shows.
(ii) Let and be two pseudogroups of transformations of the same set X, with .
|     |     | G   | H   |     |     |     |     |     |     |     |     | G ⊂ H |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
If is amenable, then so is ; if is paradoxical, then so is . This will be used for
| H       |     |        |          |         | G   | G     |      |     |     | H   |     |     |
| ------- | --- | ------ | -------- | ------- | --- | ----- | ---- | --- | --- | --- | --- | --- |
| example |     | in the | proof of | Theorem | 25  | (Item | 36). |     |     |     |     |     |
!!
(iii) In short-hand, Definition 5 reads 2[X] = [X]. It has variations in the literature; for
!!
| example, |     | one may | ask | (n+1)[X] |     | n[X], | or  | more precisely: |     |     |     |     |
| -------- | --- | ------- | --- | -------- | --- | ----- | --- | --------------- | --- | --- | --- | --- |
≤

|       |         |            | AMENABILITY |     | AND          | PARADOXICAL |          | DECOMPOSITIONS |      |      |                   | 5   |
| ----- | ------- | ---------- | ----------- | --- | ------------ | ----------- | -------- | -------------- | ---- | ---- | ----------------- | --- |
| there | exists  | an integer |             | n 1 | and elements |             | γ ,...,γ |                | such | that |                   |     |
|       |         |            |             |     |              |             | 1        | N              |      |      |                   |     |
|       |         |            |             | ≥   |              |             |          | ∈              | G    | k    |                   |     |
| j     | 1,...,N |            | x α(γ       | )   | n+1          | for         | all x    | X, namely      |      |      | [α(γ )] (n+1)[X], |     |
|       |         |            |             | j   |              |             |          |                |      | j=1  | j                 |     |
| |{ ∈  | {       | }          | | ∈         | }|  | ≥            |             |          | ∈              |      |      | ≥                 |     |
and
kP
| j   | 1,...,N |     | x   | ω(γ ) | n   | for all | x   | X, namely |     | [ω(γ | )] n[X]. |     |
| --- | ------- | --- | --- | ----- | --- | ------- | --- | --------- | --- | ---- | -------- | --- |
| { ∈ | {       | }   | | ∈ | j     | } ≤ |         | ∈   |           |     | j=1  | j ≤      |     |
Then Remark (i) still holds for the same obvious kind of reason. Indeed, the variation is
| (cid:12) |     |     |     |     | (cid:12) |     |     |     | P   |     |     |     |
| -------- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
| (cid:12) |     |     |     |     | (cid:12) |     |     |     |     |     |     |     |
equivalent to Definition 5, as can be seen either with manipulations a` la Cantor-Bernstein
(see for example [HS1]) or as a consequence of the following theorem.
7. Theorem (Tarski alternative). Let be a pseudogroup of transformations of a set
G
| X. Exactly | one | of        | the following |     | holds: |     |     |     |     |     |     |     |
| ---------- | --- | --------- | ------------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
| - either   | is  | amenable, |               |     |        |     |     |     |     |     |     |     |
G
| - or there | exists |     | a paradoxical |     | -decomposition |     |     | of X. |     |     |     |     |
| ---------- | ------ | --- | ------------- | --- | -------------- | --- | --- | ----- | --- | --- | --- | --- |
G
Let moreover A be a non-empty subset of X and let be the pseudogroup obtained by
|     |     |     |     |     |     |     |     | G (A) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
restriction of , as in Example 2.(iv). Exactly one of the following holds:
G
| - either | there | exists | a   | -invariant | mean | on  | X   | normalized | on  | A,  |     |     |
| -------- | ----- | ------ | --- | ---------- | ---- | --- | --- | ---------- | --- | --- | --- | --- |
G
| - or there | exists |     | a paradoxical |     | -decomposition |     |     | of A. |     |     |     |     |
| ---------- | ------ | --- | ------------- | --- | -------------- | --- | --- | ----- | --- | --- | --- | --- |
G (A)
The theorem originates in Tarski’s work: see [Tar3], as well as earlier papers by Tarski
| ([Tar1], | [Tar2]). |     |     |     |     |     |     |     |     |     |     |     |
| -------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
One proof for pseudogroups has been written up in [HS1]. Its starting point is an
application of the Hahn-Banach theorem, to the Banach space ℓ (X) of bounded real-
∞
valued functions on X, to the subspace d (X) of finite linear combinations of functions
∞
of the form χ ω(γ) χ α(γ) for some γ (where χ(A) denotes the characteristic
|     |     |     | −   |     |     |     | ∈ G |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
function of A), and to the open cone of functions F ℓ (X) such that inf F(x) > 0;
|     |     |         |         |         |           |     |     |     | ∞   |     | x X |     |
| --- | --- | ------- | ------- | ------- | --------- | --- | --- | --- | --- | --- | --- | --- |
|     |     | (cid:0) | (cid:1) | (cid:0) | (cid:1) C |     |     | ∈   |     |     | ∈   |     |
one has to observe that has an invariant mean if and only if d (X) = . This
∞
|     |     |     |     | G   |     |     |     |     |     |     | ∩ C ∅ |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
proof uses also ideas of Banach, Cantor-Bernstein, Hausdorff, Ko¨nig, Kuratowski and von
Neumann.
We give here another proof, based on what we call the Hall-Rado theorem (Theorem
35), which is essentially the “K¨onig theorem” of [Wag]. More precisely, the first statement
of Theorem 7 is a straightforward consequence of Theorem 25 and Theorem 32, and the
| second statement |     | follows |     | (see the | sketch | below). |     |     |     |     |     |     |
| ---------------- | --- | ------- | --- | -------- | ------ | ------- | --- | --- | --- | --- | --- | --- |
Much more complete information on all this can be found in Wagon’s book (see [Wag],
in particular Corollary 9.2 on page 128). Important more recent work in this area include
[DouF].
Let us sketch the proof of the second statement of the theorem. Assume that the
pseudogroup is not paradoxical, so that, by the first statement, there exists a -
|     |     | (A) |     |     |     |     |     |     |     |     |     | (A) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | G   |     |     |     |     |     |     |     |     |     | G   |
invariant mean µ : (A) [0,1]. Define then a mapping µ: (X) [0, ] as follows;
|     |     | A   | P   | →   |     |     |     |     |     | P   | → ∞ |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
for a subset Y of X, if there exists a partition Y = Y and elements γ : Y
|     |     |     |     |     |     |     |     | ⊔   | 1 j n | j   | 1   | 1 → |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
B ,...,γ : Y B in with B ,...,B A, then set µ ≤ (Y ≤ ) = n µ (B ); otherwis e,
| 1   | n n |     | n   |     | 1   | n   |     |     |     |     | A j |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | →   | G   |     |     | ⊂   |     |     |     | j=1 |     |     |
set µ(Y) = . Then one checks that µ is well defined and that it is a -invariant mean
|                 | ∞   |     |     |     |     |     |     |     |     | P   | G   |     |
| --------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| on X normalized |     | on  | A.  |     |     |     |     |     |     |     |     |     |

6 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
8. Remark. A famous theorem of E. Hopf can be expressed very much like Tarski’s
alternative.
Let T: X X be an ergodic non-singular transformation of a finite probability space
−→
(X, ,m), with m non-atomic. Let [[T]] denote the set of all 1-1 non-singular transforma-
B
tions φ: U V such that φ(x) belongs to the T-orbit of x for all x U (with U,V );
|     | →   |     |     |     |     |     |     |     | ∈   | ∈ B |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
this [[T]] is the full groupoid of T of Katznelson and Weiss [KaWe, page 324]. For two
measurable subsets A,B of X, say that A is dominated by B, and write A B, if there
≺
exists a measurable subset B ′ of B with m(B B ′ ) > 0 and a bijective transformation
\
| φ: A | B in | [[T]]. |     |     |     |     |     |     |     |     |
| ---- | ---- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
′
−→
Hopf alternative. (i) In the situation above, exactly one of the following holds:
- there exists a T-invariant probability measure on (X, ) equivalent to m,
B
| - one | has X | X.  |     |     |     |     |     |     |     |     |
| ----- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≺
| (ii) Also, | exactly | one | of the | following | holds: |     |     |     |     |     |
| ---------- | ------- | --- | ------ | --------- | ------ | --- | --- | --- | --- | --- |
- there exists a T-invariant infinite measure on (X, ) equivalent to m,
B
- one has X X, and there exists A with m(A) > 0 such that A is not dominated
|     |     | ≺   |     |     | ∈ B |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
by A.
In other words, (i) says that there is a finite invariant measure in the measure class m if
and only if X itself is not “Hopf-compressible”, and (ii) that there is an infinite invariant
measure in the measure class m if and only if X is Hopf-compressible and some measurable
| subset | of X of | positive | measure | is  | not Hopf-compressible |     |     | [Weis]. |     |     |
| ------ | ------- | -------- | ------- | --- | --------------------- | --- | --- | ------- | --- | --- |
If there exists a T-invariant probability measure [respectively infinite measure] on (X, )
B
equivalent to m, then T is said to be of type II [resp. of Type II ].
1
∞
|     |     |     |     | II.3. | The case | of groups |     |     |     |     |
| --- | --- | --- | --- | ----- | -------- | --------- | --- | --- | --- | --- |
For any group G, we consider first the pseudogroup which is associated with the action
G
G
| of G on | itself on | the | left, as | in Example | 2.(i). |     |     |     |     |     |
| ------- | --------- | --- | -------- | ---------- | ------ | --- | --- | --- | --- | --- |
Let now G be a group generated by a finite set S. Let ℓ : G N denote the corre-
S
→
sponding word length function; thus ℓ associates with g G the smallest integer n 0 for
S
|     |     |     |     |     | 1   |     | ∈   |     |     | ≥   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
which there exist s ,...,s S S with g = s ...s . Let d and d denote respectively
|          |           | 1         | n ∈ | ∪       | −            | 1          | n       | L   | R   |     |
| -------- | --------- | --------- | --- | ------- | ------------ | ---------- | ------- | --- | --- | --- |
| the left | and right | invariant |     | metrics | on G defined | by         |         |     |     |     |
|          |           |           |     |         | d (x,y) =    | ℓ x        | 1y      |     |     |     |
|          |           |           |     |         | L            | S −        |         |     |     |     |
|          |           |           |     |         | d (x,y) =    | ℓ xy       | 1       |     |     |     |
|          |           |           |     |         | R            | S(cid:0) − | (cid:1) |     |     |     |
| for all  | x,y G.    |           |     |         |              |            |         |     |     |     |
(cid:0) (cid:1)
∈
Besides , we consider also the pseudogroup i s(G) of piecewise isometries of the
G
|     | G   |     |     |     |     | P   | I   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
metric space (G,d ), as in Example 2.(ii), as well as the pseudogroup (G) of bounded
|     |     | L   |     |     |     |     |     |     | W   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
perturbations of the identity of the metric space (G,d ), as in Example 2.(iii). It is easy
R
to check that the pseudogroup (G) does not depend on the choice of S.
W
9. Observation With the notation above, one has = (G) for any finitely generated
G
|     |     |     |     |     |     | G   |     | W   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
group G.

|     |     | AMENABILITY |     |     | AND PARADOXICAL |     |     | DECOMPOSITIONS |     |     | 7   |
| --- | --- | ----------- | --- | --- | --------------- | --- | --- | -------------- | --- | --- | --- |
Proof. It is obvious that (G). Conversely, let γ: U V be in (G). Set
G
|     |     |     | G   | ⊂ W |        |          |     |     | →   | W   |     |
| --- | --- | --- | --- | --- | ------ | -------- | --- | --- | --- | --- | --- |
|     |     |     |     | k   | = supd | (γ(x),x) |     |     |     |     |     |
R
x U
∈
|     |     |     |     | B   | =   | g G | ℓ (g) | k   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
S
|             |      |      |          |        | {   | ∈      | |    | ≤    | }   |     |     |
| ----------- | ---- | ---- | -------- | ------ | --- | ------ | ---- | ---- | --- | --- | --- |
| and observe | that | B is | a finite | subset | of  | G. For | each | g B, | set |     |     |
∈
|     |     |     |     | U   | = x | U   | γ(x) | = gx | .   |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | ---- | --- | --- | --- |
g
|         |     |       |     |        | {      | ∈ |   |     |       | }   |     |         |
| ------- | --- | ----- | --- | ------ | ------ | ----- | --- | ----- | --- | --- | ------- |
| One has | U = | U     | and | γ(x) = | gx for | all x | U . | Hence | γ . |     | (cid:3) |
|         |     | g B g |     |        |        |       | g   |       | G   |     |         |
|         | ⊔   | ∈     |     |        |        |       | ∈   |       | ∈ G |     |         |
It is clear that i s(G). It is also clear that = i s(G) in general (example:
|         |             | G   |      |                |     |     |     | G      |        |     |     |
| ------- | ----------- | --- | ---- | -------------- | --- | --- | --- | ------ | ------ | --- | --- |
|         |             | G   | ⊂ P  | I              |     |     |     | G      | 6 P I  |     |     |
| for G = | Z generated |     | by 1 | , the isometry |     | n   | n   | is not | in Z). |     |     |
|         |             |     | {    | }              |     | 7→  | −   |        | G      |     |     |
10. Definition. A group G is amenable if the pseudogroup is amenable.
G
G
If G is finitely generated, the previous observation shows that one may equivalently
| define G | to be | amenable | if  | the pseudogroup |     |     | (G) | is amenable. |     |     |     |
| -------- | ----- | -------- | --- | --------------- | --- | --- | --- | ------------ | --- | --- | --- |
W
11. On the class of amenable groups. Amenability may be viewed as a finiteness
condition. One of the main problems is to understand various classes of amenable groups,
for example those which are finitely generated or finitely presented. (Recall that a group
is amenable if and only if all its finitely generated subgroups are amenable; see Theorem
| 1.2.7 in | [Gre1] | and Observation |     | 19  | below.) |     |     |     |     |     |     |
| -------- | ------ | --------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
The following question, implicit in [NeuJ], was formulated explicitely by Day, at the
end of Section 4 in [Day1]: does every non-amenable group contain a free group on 2
generators? As much as we know and despite several misleading allusions in the literature
to some “von Neumann conjecture”, von Neumann himself has never conjectured that a
| non-amenable |     | group | should | contain | a non-abelian |     | free | subgroup! |     |     |     |
| ------------ | --- | ----- | ------ | ------- | ------------- | --- | ---- | --------- | --- | --- | --- |
Day’s question was answered negatively by A. Yu. Ol’shanskii [Ol1], Adyan [Ady2] and
Gromov [Gro2, Corollary 5.6.D]; the first two use cogrowth criteria (see Item 52 below)
and Gromov uses Property (T). For infinite groups, this Property (T) of Kazhdan [Kaz] is
(among other things) a strong form of non-amenability: see [Sch] and [CoWe]. However,
when restricted to the class of linear groups (i.e. of groups which have faithful finite-
dimensional linear representations), Day’s question canbe answered positively: this follows
| from an | important | result | due | to Tits | [Tit]. |     |     |     |     |     |     |
| ------- | --------- | ------ | --- | ------- | ------ | --- | --- | --- | --- | --- | --- |
M. Day has defined the class EG of “elementary amenable groups”, which is the small-
est class of groups which contains finite groups and abelian groups, and which is closed
under the four operations of (i) taking subgroups, (ii) forming factor groups, (iii) group
extensions and (iv) upwards directed unions. He has asked (again in [Day1]) whether the
class EG coincides with the class AG of all amenable groups (see also [Cho]).
Today, we know that there are finitely generated groups in AG which are not in EG;
this has first been shown using growth estimates ([Gri2], [Gri3]), and more recently by an
| elegant | argument | of  | Stepin | (see [Ste], | based | on  | [Gri2]). |     |     |     |     |
| ------- | -------- | --- | ------ | ----------- | ----- | --- | -------- | --- | --- | --- | --- |

8 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
One knows also finitely presented groups in AG which are not in EG; more precisely, the
finite presentation
|     |     |     |           |     | a2  | b2    | c2 d2 |       | (ad)4 | (adacac)4 |     |     |     |
| --- | --- | --- | --------- | --- | --- | ----- | ----- | ----- | ----- | --------- | --- | --- | --- |
|     |     |     |           |     | =   | =     | =     | = bcd | =     | =         | =   | 1   |     |
|     | G   | =   | a,b,c,d,t |     |     |       |       |       |       |           |     |     |     |
|     |     |     |           |     | 1at |       | 1bt   |       | 1ct   | 1dt       |     |     |     |
|     |     | *   |           |     | t − | = aca | t −   | = d   | t − = | b t −     | = c | +   |     |
(cid:12)
(cid:12)
defines an amenable group w(cid:12) hich is not elementary amenable ([Gri6], [Gri7]).
(cid:12)
12. Bartholdi’s presentation. It has later been shown that the group G of [Gri6] has a
presentation with two generators only (namely a and t) and four relations of total length
1.
109 = 2+19+32+56. Here are Bartholdi’s computations, where T stands for t −
The relations c = aTata, d = tcT and b = Tct show first that the relations c2 = d2 =
b2 = 1 may be deleted in the presentation above, and second that the generators b,c,d
| may | also be | deleted. | Thus |     |      |         |           |     |               |     |     |     |     |
| --- | ------- | -------- | ---- | --- | ---- | ------- | --------- | --- | ------------- | --- | --- | --- | --- |
|     |         |          |      |     | a2 = | TctctcT | = (atcT)4 |     | = (atcTacac)4 | =   | 1   |     |     |
|     |         | G        | =    | a,t |      |         |           |     |               |     |     |     |     |
|     |         |          | *    |     |      | T2ct2   | = tcT     |     |               |     | +   |     |     |
(cid:12)
(cid:12)
where c holds for aTata. T(cid:12)he relation TctctcT = 1 implies T2ctctc = 1 = tcT2ctc (by
(cid:12)
| conjugation), |     | hence | also | (using | c   | 1 = c) |     |     |     |     |     |     |     |
| ------------- | --- | ----- | ---- | ------ | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
−
|     |     |     |     | 1 = | T2ctctc |     | tcT2ctc | 1 = | T2ct2(tcT)− | 1   |     |     |     |
| --- | --- | --- | --- | --- | ------- | --- | ------- | --- | ----------- | --- | --- | --- | --- |
−
th(cid:1)e(cid:0)relation(cid:1)T2ct2
using free simplifications, so(cid:0)that = tcT may also be deleted. Finally,
one observes that atcT is conjugate to Tatc = (Tata)2 so that (atcT)4 = 1 may be written
(Tata)8 = 1, and one observes also that atcTacac is equal to ataTataTaaTataaaTata, so
is conjugate to T2ataTat2aTata. One obtains finally Bartholdi’s presentation
G = a,t a2 = TaTatataTatataTataT = (Tata)8 = (T2ataTat2aTata)4 = 1 .
|     | (cid:28) | (cid:12) |     |     |     |     |     |     |     |     |     |     | (cid:29) |
| --- | -------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- |
(cid:12)
(cid:12)
(cid:12)
13. Categorical considerations. For a given integer k, let F be the free group on k
k
generators s ,...,s and let X denote the space of all marked groups on k generators,
|     |     | 1   | k   |     |     | k   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | {   | }   |     |     |     |     |     |     |     |     |     |     |
namely of all data F ։ Γ, where ։ indicates a homomorphism onto. There is an
k
|     |     |     |     |     |     |     |     |     |     | ։   |     | ։   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
appropriate topology on X , for which two quotients π: F Γ and π : F Γ are
|     |     |     |     | k   |     |     |     |     | k   |     | ′   | k   | ′   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
“near” each other if the corresponding Cayley graphs have balls of “large” radius around
the unit element which are isomorphic. This makes X a compact space; one shows for
k
example that the closure of the subset of X corresponding to finite groups contains the
k
subset of X corresponding to residually finite finitely generated groups. For details, see
k
| [Gri2],  | [Cha] | and            | [Ste]. |          |      |       |             |     |     |     |     |     |     |
| -------- | ----- | -------------- | ------ | -------- | ---- | ----- | ----------- | --- | --- | --- | --- | --- | --- |
| It would |       | be interesting |        | to       | find | pairs | (Y,Z) where |     |     |     |     |     |     |
|          | Y     | is a compact   |        | subspace |      | of X  | ,           |     |     |     |     |     |     |
|          | •     |                |        |          |      |       | k           |     |     |     |     |     |     |
Z is a “small” (e.g. countable) subset of Y, consisting of amenable groups,
•
Y Z consists of non-elementary amenable groups, or more generally
|     | •   | \   |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the set of elementary amenable groups in Y Z is of first category.
\

|     |     |     | AMENABILITY |     |     | AND | PARADOXICAL |     | DECOMPOSITIONS |     |     |     | 9   |
| --- | --- | --- | ----------- | --- | --- | --- | ----------- | --- | -------------- | --- | --- | --- | --- |
The point is that the space Y contains a dense G consisting of amenable groups which are
δ
not elementary amenable. (As usual a G in Y is a countable intersection of open subsets
δ
of Y.)
One such pair has been constructed in [Gri2] and analyzed in [Ste], with Z a countable
set of virtually 2-step solvable groups and with Y Z consisting of infinite torsion groups.
\
Understanding other such pairs would probably help us understanding the closures of AG
k
and of EG in X , where AG [respectively EG ] denotes the subspace of X containing
|     |     | k   | k   |     | k   |     |     | k   |     |     |     | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
։
marked groups π: F k Γ with Γ amenable [resp. elementary amenable].
14. Variation on one question of Day. Let us denote by BG the smallest class of
groups containing finitely generated groups of subexponential growth (see Definition 64)
and closed with respect to the four operations of Day listed in 11 above, namely with
respect to (i) taking subgroups, (ii) forming factor groups, (iii) group extensions and (iv)
| upwards   |     | directed | unions. |      |       |     |     |     |     |     |     |     |     |
| --------- | --- | -------- | ------- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
| Question: |     | does     | one     | have | BG=AG | ?   |     |     |     |     |     |     |     |
15. Other definitions of amenability for groups; topological groups. The natural
setting for amenability of groups is that of topological groups, mainly locally compact
groups. A substantial part of the theory consists in showing the equivalence of a large
| number | of  | definitions. |     |     |     |     |     |     |     |     |     |     |     |
| ------ | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
b(G)
Let G be a Hausdorff topological group. Denote by the Banach space of bounded
C
b(G)
continuous functions from G to C, with the supremum norm. For ξ and g G,
|     |     |     |     |     |     |     |     |     |     |     | ∈ C |     | ∈   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
let ξ b(G) be the function x f(g 1x). Denote by b(G) the closed subspace of
|     | g   |     |     |     |     |     | −   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | ∈ C |     |     |     |     | →   |     |     |     | UC  |     |     |     |
b(G) of functions ξ for which the mapping g ξ from G to b(G) is continuous. The
g
| C   |     |     |     |     |     |     |     | 7→  |     |     | C   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
following are known to be equivalent (see Theorem 3 in [Day2] and Theorem 4.2 in [Ric2]):
| there | exists | a   | left-invariant |     | mean | on  | b(G), |     |     |     |     |     |     |
| ----- | ------ | --- | -------------- | --- | ---- | --- | ----- | --- | --- | --- | --- | --- | --- |
| •     |        |     |                |     |      |     | UC    |     |     |     |     |     |     |
any continuous actionG Q QofG byaffinetransformationsofa non-emptycompact
| •   |     |     |     |     | × → |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
convex subset Q of a Hausdorff locally convex topological vector space has a fixed point.
The group G is amenable if these properties hold. In case G is assumed to be locally
| compact, |        | here is | a short        | list | of other | equivalent |          | properties: |     |     |     |     |     |
| -------- | ------ | ------- | -------------- | ---- | -------- | ---------- | -------- | ----------- | --- | --- | --- | --- | --- |
| there    | exists | a       | left-invariant |      | mean     | on         | b(G),    |             |     |     |     |     |     |
| •        |        |         |                |      |          |            | C        |             |     |     |     |     |     |
| there    | exists | a       | left-invariant |      | mean     | on         | L ∞ (G), |             |     |     |     |     |     |
•
the unit representation of G is weakly contained in the left regular representation of G
•
on L2(G),
for any continuous actionG X X of G by homeomorphisms of a non-empty compact
| •     |     |       |        |               | ×   | →           |     |     |         |     |     |     |     |
| ----- | --- | ----- | ------ | ------------- | --- | ----------- | --- | --- | ------- | --- | --- | --- | --- |
| space | X,  | there | exists | a G-invariant |     | probability |     |     | measure | on  | X.  |     |     |
The last point, on G-invariant measures, goes back to a paper by Bogolyubov, see [Bogl],
quoted by Anosov [Ano]. This paper, published in Ukrainian in 1939, has remained un-
noticed; the paper does not quote von Neumann [NeuJ], and it is conceivable that Bo-
golyubov hasintroduced independently thenotionofamenability. Aboutrelations between
amenability, growth and existence of invariant measures, we would also like to quote [Bekl].

10 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
The list above is very far from being complete! (See 16; other items could be: several
formulationsof theFølnerproperty forlocallycompact groups, theReiter-Glicksberg prop-
erty, the existence of approximate units in the Fourier algebra, ...) See, e.g., the books
[Gre1], [Pat] and [Wag], as well as [Rei, Chapter 8], [Eym2], [Zim, Chapter 4], [Wag, in
particular Theorem 10.11] and [Lub, Chapter 2]. In case of a countable group (with the
discrete topology), here is the most recent characterization of amenability with which one
of the authors has been involved: a countable group G is amenable if and only if, for any
action of G by homeomorphisms on the Cantor discontinuum K, there exists a probability
measure on K which is invariant by G [GiH2].
We would like to point out that some attention has been given to topological groups
which are not locally compact (in [Ric2, Section 4] among other places). For example, let
( ) be the group of unitary operators on a separable infinite dimensional Hilbert space
st
U H
, with the strong topology; then ( ) is amenable, namely there exists a left invariant
st
H U H
mean on b( ( ) ), but there does not exist any left invariant mean on b( ( ) )
st st
UC U H C U H
[Har1, Har2]. Moreover, this group does have closed subgroups which are not amenable;
indeed, if = ℓ2(F ) for a free group F of rank n 2, then ( ) has clearly a discrete
n n st
H ≥ U H
subgroup isomorphic to F , as observed in [Har3]. Here is another example involving non
n
locally compact topologies; let G be the group of real points of an R-algebraic group and
let Γ be a subgroup of G which is dense for the Zariski topology; if Γ is amenable, so is G
(see [Moo], and Theorem 4.1.15 in [Zim]).
Let us mention the following: for a locally compact group G which is almost connected
(this means that the quotient of G by the connected component of 1 is compact), the three
properties
G is amenable,
G does not contain a discrete subgroup which is free on 2 generators,
G/r(G) is compact,
are equivalent. This is due to Rickert: Theorem 5.5 in [Ric2], building on [Ric1]; see also
Theorem 3.8 in [Pat]. Recall that the solvable radical r(G) of a locally compact group
G is the largest connected closed normal solvable subgroup of G [Iwa]. (One may define
similarly the amenable radical of G as the largest amenable closed normal subgroup of G;
see Lemma 1 of Section 4 in [Day1] and Proposition 4.1.12 in [Zim].)
This result of Rickert reduces in some sense the problem of understanding the class
of amenable locally compact groups to totally disconnected groups; we believe moreover
that the most important (and difficult) part of the problem is that which concerns finitely
generated groups.
16. Cohomological definitions of amenability. There are various (co)homological
characterizations of amenability.
One is that of Johnson: a group G is amenable if and only if H1(ℓ1(G),M ) is reduced
∗
to 0 whenever M is a G-module dual to some Banach G-module M [Joh]. It follows
∗
{ }
that the bounded cohomology of an amenable group is always reduced to 0 ; this is given
{ }

|     |     |     |     | AMENABILITY |     |     | AND PARADOXICAL |     | DECOMPOSITIONS |     | 11  |
| --- | --- | --- | --- | ----------- | --- | --- | --------------- | --- | -------------- | --- | --- |
by Gromov (Section 3.0 in [Gro1]) together with a reference to an unpublished explanation
| of  | Philip | Trauber |     | - hence | the | name | “Trauber | theorem”. |     |     |     |
| --- | ------ | ------- | --- | ------- | --- | ---- | -------- | --------- | --- | --- | --- |
Another one is in terms of “uniformly finite homology”; it applies to finitely generated
groups, and indeed to metric spaces in a much broader class. Such a space X is not
amenable if and only if the group Huf(X) is reduced to 0 (in this statement, one may
0
{ }
take R as coefficients, or equivalently Z); this is one way to express that the Følner
| condition |     | does | not | hold | in X | [BlW1]. |     |     |     |     |     |
| --------- | --- | ---- | --- | ---- | ---- | ------- | --- | --- | --- | --- | --- |
It seems also appropriate to quote here a theorem of Brooks: let G be the covering group
of a normal covering M of a compact manifold X; then G is amenable if and only if 0 is
in the spectrum of the Laplace-Beltrami operator acting on the space of square-integrable
| functions |     | on  | M (see | [Bro], | or  | the | exposition | in [Lot]). |     |     |     |
| --------- | --- | --- | ------ | ------ | --- | --- | ---------- | ---------- | --- | --- | --- |
There are other conditions in terms of other “coarse” (co)homology theories of the
groups, or in terms of K-theory of appropriate algebras associated with the group (see
| various |     | papers | by  | G. Elek, | including |     | [Ele2]). |     |     |     |     |
| ------- | --- | ------ | --- | -------- | --------- | --- | -------- | --- | --- | --- | --- |
Let us mention that there are interesting cohomological consequencesof amenability. For
example, let G be a group which has an Eilenberg-MacLane space K(G,1) which is a finite
complex; if G is amenable, then G has Euler characteristic χ(G) = 0 (a particular case of
ℓ2-cohomology
Corollary 0.6 of Cheeger and Gromov [ChGr], who use methods, and also
a result of B. Eckmann, who uses other methods [Eck]). Also, let G be the fundamental
group of some closed 4-manifold M; if G is infinite and amenable, then χ(M) 0 [Eck].
≥
17. Variations on amenability of groups. There are standard variations on the
| pseudogroup |     |     | and | the | notion | of  | amenability. |     |     |     |     |
| ----------- | --- | --- | --- | --- | ------ | --- | ------------ | --- | --- | --- | --- |
G
G
One is to consider the pseudogroup associated as in Example 2.(i) with the action
|     |     |     |     |     |     |     | G   | G   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | G × |     |     |     |     |
of G G on G defined by (x,y) g = xg y 1. It is classical that is amenable if and
|     |     |     |     |     |     |     |     | −   |     | G G |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | ×   |     |     |     |     | ◦   |     |     |     | G × |     |
only if is amenable. In other words: G has a left invariant mean if and only if G has a
|     |     | G G |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
two-sided invariant mean (Lemma 1.1.1 and Lemma 1.1.3 in [Gre1]).
Another variation is to consider the action of G on G 1 defined by x g = xgx 1
−
|     |     |     |     |     |     |     |     |     | \ { | } ◦ |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and the notion of inner amenability for a group. It is obvious that an amenable group
is inner amenable. Straightforward examples (such as non-trivial direct products of free
groups and amenable groups) show that there are non-amenable groups which are inner
| amenable. |     | More |     | on this | in [BeHa], |     | [Eff], | [GiH1] and | [HS2]. |     |     |
| --------- | --- | ---- | --- | ------- | ---------- | --- | ------ | ---------- | ------ | --- | --- |
A third variation is to consider a subgroup H of G and the pseudogroup associated
G/H
G
with the natural action of G on G/H. The subgroup H is said to be co-amenable in G
if is amenable. There is a comprehensive analysis of this notion in [Eym1]; see also
G/H
G
[Bekk], in particular Theorem 2.3. In case G = F is a free group of finite rank, a criterion
m
for co-amenability of a subgroup in terms of cogrowth is given in [Gri1] (see Item 52 below).
One may generalize actions of G on G/H to actions of G on locally compact spaces; co-
amenability of H is then a particular case of a notion of amenability for actions known as
| amenability |     |     | in the | sense | of Greenleaf |     | [Gre2]. |     |     |     |     |
| ----------- | --- | --- | ------ | ----- | ------------ | --- | ------- | --- | --- | --- | --- |
The notion of amenability for a group and that of co-amenability for a subgroup may
bothbeviewed asparticularcasesofanotionforG-mappings, forwhichwereferto[AnaR].
In case of a group G with the discrete topology, it can be defined as follows. Let X,Y be

12 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
two Borel spaces given with measure classes µ,ν and with actions of G by non-singular
invertible Borel mappings, and let φ: X Y be a surjective Borel mapping such that
→
φ (µ) = ν; thus there is a canonical linear isometric mapping by which we identify the
∗
Banach space L (Y,ν) with a closed G-invariant subspace of L (X,µ). Say the mapping
∞ ∞
φ is amenable if there exists a G-equivariant linear mapping E: L (X,µ) L (Y,ν)
∞ ∞
→
which is a conditional expectation, namely which is positive and which restricts to the
identity on L (Y,ν). Example 1: X = G and Y is reduced to one point; then X Y
∞
→
is amenable if and only if G is amenable. Example 2: X = G/H for a subgroup H of G
and Y is reduced to a point; then X Y is amenable if and only if H is co-amenable in
→
G. Example 3: X = G Z for a G-space Z (with G acting from the left on itself and
×
diagonally on the product G Z); then the projection G Z Z is amenable if and only
× × →
if the action of G on Z is amenable in the sense of Zimmer [Zim, Section 4.3].
There are other notions, including the three following ones: K-amenability [Cun], weak
amenability `a la Cowling-Haagerup [CowH], and a-T-menability a` la Gromov. (See 7.A
and 7.E in [Gro3], and [BekCV]; in fact Gromov rediscovered the class of groups having
“Property 3B” of Akemann and Walter in [AkWa].)
II.4. Tarski number of paradoxical group actions
Consider more generally the pseudogroup associated with a group action G X X
G,X
G × →
(see again Example 2.(i)).
18. Definition. For γ: S T in , define the Tarski number of γ as the small-
G,X
→ G
est “number of pieces” n such that there exists a partition S = S and elements
1 j n j
⊔ ≤ ≤
g ,...,g in G with γ(x) = g (x) for all x S ,j 1,...,n .
1 n j j
∈ ∈ { }
The Tarski number of a paradoxical -decomposition
G,X
G
X = X X , γ : X X , γ : X X
1 2 1 1 2 2
→ →
as above is the sum of the TGarski number of γ and of that of γ . It is clear that such a
1 2
sum is an integer 4.
≥
When isnotamenable, wedefinetheTarski number (G,X)oftheactionG X
G,X
G T × →
X as the minimum of the Tarski numbers of the paradoxical -decompositions of X;
G,X
G
when is amenable, we set (G,X) = . For a group G acting on itself by left
G,X
G T ∞
multiplication, we write (G) rather than (G,G).
T T
19. Observation. Let G be a group given together with a subgroup G and a quotient
′
group G . It is straightforward that one has
′′
(G) (G)
′
T ≤ T
(G) (G ).
′′
T ≤ T
For example, for the first of these inequalities, view G as a disjoint union of cosets of G.
′
Each group G has a finitely generated subgroup G such that (G) = (G). Indeed,
′ ′
T T
assuming G to be non-amenable, consider a paradoxical decomposition
G = X ... X Y ... Y = g X ... g X = h Y ... h Y
1 m 1 n 1 1 m m 1 1 n n
⊔ ⊔ ⊔ ⊔ ⊔ ⊔ ⊔ ⊔

AMENABILITY AND PARADOXICAL DECOMPOSITIONS 13
containing m + n = (G) pieces (where X ,...,X ,Y ,...,Y are subsets of G and
1 m 1 n
T
g ,...,g ,h ,...,h are elements of G). Let G be the subgroup of G generated by
1 m 1 n ′
g ,...,g ,h ,...,h . Set X = X G for all i 1,...,m and Y = Y G for
{
1 m 1 n
}
i′ i
∩
′
∈ { }
j′ j
∩
′
all j 1,...,n . Then
∈ { }
G = X ... X Y ... Y = g X ... g X = h Y ... h Y
′ 1′
⊔ ⊔
m′
⊔
1′
⊔
n′ 1 1′
⊔ ⊔
m m′ 1 1′
⊔ ⊔
n n′
so that (G) (G). With the first inequality of the present observation, this shows that
′
T ≤ T
(G) = (G). (One may observe a fortiori that X ,...,Y are non-empty.) It follows
T
′
T
1′ n′
that one has
(G) = inf (G)
′
T T
where the infimum is taken over all finitely gen(cid:0)erated(cid:1)subgroups G
′
of G.
It should be interesting to study how the Tarski number behaves with respect to other
group theoretical constructions such as extensions and HNN-constructions. In particular,
for the latter, we have in mind some presentations of the Richard Thompson’s F group
[CaFP]; recall that F is a group which does not have non-abelian free subgroups, which is
an HNN-extension of itself [BrGe], that F is inner-amenable [Jol], that F has non-abelian
free subsemigroups so that it is not supramenable (see Chapter V below), and that one
does not know whether F is amenable or not.
20. Proposition (Jonsson, Dekker). For a group G, one has (G) = 4 if and only
T
if G contains a non-abelian free subgroup.
Proof. For the free group F on 2 generators g and h, it is classical that (F ) = 4; see,
2 2
T
e.g., Figure 4.1 in [Wag]. We recall this as follows. Set
A = W g
1
A = W g 1
2 (cid:0) −(cid:1)
B = W h 1,h 1,h 2,...
1 (cid:0) (cid:1) − −
∪
B = W h 1 r h 1,h 2,...
2 (cid:0) (cid:1)− (cid:8) − − (cid:9)
where W(x) denotes the subset of F c(cid:0)onsi(cid:1)sting(cid:8)of reduced w(cid:9)ords on g,h with x as first
2
{ }
letter on the left, for x g,g 1,h,h 1 . Then
− −
∈ { }
F = A A B B = A gA = B hB .
2 1 2 1 2 1 2 1 2
G G G G G
It follows that (F ) = 4.
2
T
Observation 19 shows that (G) = 4 for any group G containing a subgroup isomorphic
T
to F .
2
Conversely, let G be a group with (G) = 4, so that there exist subsets X ,X ,Y ,Y
1 2 1 2
T
and elements g ,g ,h ,h in G such that
1 2 1 2
G = X X Y Y = g X g X = h Y h Y .
1 2 1 2 1 1 2 2 1 1 2 2
G G G G G

14 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
| Set g | = g | 1g and | h    | = h | 1h . Then, |       | one | has successively |     |       |     |        |     |     |
| ----- | --- | ------ | ---- | --- | ---------- | ----- | --- | ---------------- | --- | ----- | --- | ------ | --- | --- |
|       | 1−  | 2      |      | −1  | 2          |       |     |                  |     |       |     |        |     |     |
|       |     | X =    | GrgX |     | = gX       |       | gY  | gY               |     |       |     |        |     |     |
|       |     | 1      |      | 2   |            | 1     | 1   |                  | 2   |       |     |        |     |     |
|       |     |        |      |     |            | gkG1X |     | GgkY             |     |       |     |        |     |     |
|       |     | X      | gX   | ... |            | −     |     |                  | (k  | 1 and | j   | = 1,2) |     |     |
|       |     | 1 ⊃    | 1    | ⊃   | ⊃          |       | 1 ⊃ | j                |     | ≥     |     |        |     |     |
Grg
|     |     | X = |      | 1X  | =   | g 1X |       | g 1Y | g   | 1Y  |       |     |      |     |
| --- | --- | --- | ---- | --- | --- | ---- | ----- | ---- | --- | --- | ----- | --- | ---- | --- |
|     |     | 2   |      | −   | 1   | −    | 2     | −    | 1 − | 2   |       |     |      |     |
|     |     | X   | g 1X |     | ... | g    | k+1GX | g    | GkY | (k  | 1 and | j = | 1,2) |     |
|     |     | 2   | −    | 2   |     | −    |       | 2    | − j |     |       |     |      |     |
|     |     | ⊃   |      | ⊃   |     | ⊃    |       | ⊃    |     | ≥   |       |     |      |     |
so that
gkY
|     |               |     |     | X   | X   | for | all | k   | Z,  | k = 0 | and j | = 1,2. |     |     |
| --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | ----- | ------ | --- | --- |
|     |               |     | j ⊂ | 1   | ∪ 2 |     |     |     | ∈   | 6     |       |        |     |     |
| One | has similarly |     |     |     |     |     |     |     |     |       |       |        |     |     |
hkX
|     |     |     |     | Y   | Y   | for | all | k   | Z,  | k = 0 | and j | = 1,2. |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | ----- | ------ | --- | --- |
|     |     |     | j   | ⊂ 1 | ∪ 2 |     |     |     | ∈   | 6     |       |        |     |     |
Hence g and h generate in G a free subgroup of rank 2, by a classical lemma going back es-
sentially to F. Klein, and sometimes known as the “table-tennis lemma” (see, e.g., [Har4]).
The argument above is our rephrasing of the proof of Theorem 4.8 in [Wag]. (cid:3)
Proposition 20 is an unpublished work from the 40’s by B. Jonsson (a student of Tarski)
and is a particular case of results of Dekker published in the 50’s. For precise references,
| see the | Notes | of  | Chapter | 4   | in [Wag]. |     |     |     |     |     |     |     |     |     |
| ------- | ----- | --- | ------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Let us also mention that, for a group G containing a non abelian free group and for an
action G X X with stabilizers g G gx = x which are abelian for all x X, the
|     | ×   | →   |     |     |     |     | { ∈ | |   | }   |     |     |     | ∈   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
corresponding Tarski number is also given by (G,X) = 4 (Theorem 4.5 in [Wag]).
T
21. Proposition. For a non-amenable torsion group G, one has (G) 6.
|     |     |     |     |     |     |     |     |     |     |     | T   | ≥   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. By Proposition 20 we know that (G) 5. We assume that (G) = 5, and we
|            |     |                  |     |     |     |     |     | T   | ≥   |     |     | T   |     |     |
| ---------- | --- | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| will reach |     | a contradiction. |     |     |     |     |     |     |     |     |     |     |     |     |
ThehypothesisimpliesthatthereexistsubsetsX ,X ,Y ,Y ,Y andelementsg ,g ,h ,h ,h
|      |      |      |     |     |     |     |     |     | 1   | 2 1 | 2 3 |     | 1 2 1 | 2 3 |
| ---- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
| in G | such | that |     |     |     |     |     |     |     |     |     |     |       |     |
|      | G    | = X  | X   |     | Y   | Y   | Y = | g X | g   | X = | h Y | h Y | h Y . |     |
|      |      |      | 1   | 2   | 1   | 2   | 3   | 1   | 1   | 2 2 | 1 1 | 2 2 | 3 3   |     |
|      |      |      | G   | G   | G   | G   |     |     | G   |     | G   | G   |       |     |
|      |      |      |     |     | +   | 1g  |     |     |     |     |     |     |       |     |
Let n denote the order of g g 1− . As in the proof of Proposition 11, one has
2
|     |     |     | X   | gX      |         | ... | gn    | 1X  | gn   | Y          | Y Y | .        |         |     |
| --- | --- | --- | --- | ------- | ------- | --- | ----- | --- | ---- | ---------- | --- | -------- | ------- | --- |
|     |     |     | 1   |         | 1       |     |       | − 1 |      | 1          | 2   | 3        |         |     |
|     |     |     |     | ⊃       | ⊃       |     | ⊃     |     | ⊃    |            |     |          |         |     |
|     |     |     |     |         |         |     |       |     |      | (cid:16) G | G   | (cid:17) |         |     |
|     | gn  |     |     |         |         |     |       |     |      |            |     |          | (cid:3) |     |
| But | now | = 1 | and | this is | absurd. |     | Hence | (G) | > 5. |            |     |          |         |     |
T
22. Question. Does there exist a group G with Tarski number (G) equal to 5 ? to 6 ?
T
| More | generally, |     | what | are the | possible |     | values | of  | (G) | ?   |     |     |     |     |
| ---- | ---------- | --- | ---- | ------- | -------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
T

|     |     |     | AMENABILITY |        | AND       | PARADOXICAL |     | DECOMPOSITIONS |     |     |     | 15  |
| --- | --- | --- | ----------- | ------ | --------- | ----------- | --- | -------------- | --- | --- | --- | --- |
|     |     |     | II.5.       | Følner | condition |             | for | pseudogroups   |     |     |     |     |
Let ( ,X) be a pseudogroup of transformations. For a subset of and a subset A of
| G     |        |     |           |     |         |     |     |     |     | R G |     |     |
| ----- | ------ | --- | --------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
| X, we | define | the | -boundary |     | of A as |     |     |     |     |     |     |     |
R
|     |     |     |     |     | there    | exists |      | ρ     | 1 such | that |     |     |
| --- | --- | --- | --- | --- | -------- | ------ | ---- | ----- | ------ | ---- | --- | --- |
|     |     |     |     |     | rA       |        |      |       | −      |      |     |     |
|     |     | ∂   | A = | x X |          |        |      | ∈ R∪R |        |      | .   |     |
|     |     | R   | (   | ∈   | (cid:12) | x      | α(ρ) | and   | ρ(x)   | A    | )   |     |
|     |     |     |     |     |          | ∈      |      |       |        | ∈    |     |     |
(cid:12)
(cid:12)
23. Definition. The pseudogroup ((cid:12) ,X) satisfies the Følner condition if
(cid:12)G
|     |     | for   | any    | finite subset |           | of  | and for | any | real number | ǫ >  | 0   |     |
| --- | --- | ----- | ------ | ------------- | --------- | --- | ------- | --- | ----------- | ---- | --- | --- |
|     |     |       |        |               | R         | G   |         |     |             |      |     |     |
|     |     | there | exists | a finite      | non-empty |     | subset  | F   | = F( ,ǫ)    | of X |     |     |
R
|       |           | such | that            | ∂   | F < ǫ  | F      |     |     |     |     |     |     |
| ----- | --------- | ---- | --------------- | --- | ------ | ------ | --- | --- | --- | --- | --- | --- |
|       |           |      |                 | | R | | |    | |      |     |     |     |     |     |     |
| where | F denotes |      | the cardinality |     | of the | set F. |     |     |     |     |     |     |
| |     | |         |      |                 |     |        |        |     |     |     |     |     |     |
24. Ahlfors and Følner. Ideas underlying the Følner condition go back at least to
Ahlfors. (Følner does not refer to this work.) Ahlfors defines an open Riemann surface S
to be regularly exhaustible if, for some appropriate metric g in the conformal class defined
by the complex structure of S, there exists a nested sequence Ω Ω ... of domains
|     |     |     |     |     |     |     |     |     |     | 1 2 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
⊂ ⊂
with smooth boundaries such that Ω is the whole surface and such that
|     |     |     |     |     | n   | 1 n |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≥
|     |     |     |     |     | S   | ∂Ω  |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n g
|     |     |     |     |     | lim | |   | | = | 0   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Ω
|     |     |     |     |     | n   |     | n g |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | →∞  | |   | |   |     |     |     |     |     |
where Ω denotes the area of a domain Ω and where ∂Ω denotes the length of its
|     | g   |     |     |     |     |     |     |     | g   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     | | | |     |     |     |     |     |     |     | | | |     |     |     |
boundary, both with respect to g. (A lemma of Ahlfors shows that this does not depend
on the choice of g.) These sequences may be used to define averaging processes, as Ahlfors
| did first | and | as Følner |     | did later. |     |     |     |     |     |     |     |     |
| --------- | --- | --------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
Usingthisnotion, Ahlforshasdevelopped ageometricapproachtotheNevanlinnatheory
of distribution of values of meromorphic functions, known as Ahlfors theory of covering
surfaces. In particular, he gave a generalization of the second main theorem of Nevanlinna
on defect. (See Section 25 in Chapter III of [Ahl]; see also Chapter XIII in [Nev], Chapter
| 5 in [Hay], | Theorem |     | 6.5 | on page | 1223 | of [Oss], | [Sto] | and | [ZoK].) |     |     |     |
| ----------- | ------- | --- | --- | ------- | ---- | --------- | ----- | --- | ------- | --- | --- | --- |
Amenability of coverings of Riemann surfaces can also be expressed in terms of Te-
| ichmu¨ller | spaces |     | [McM2]. |     |     |     |     |     |     |     |     |     |
| ---------- | ------ | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
25. Theorem. A pseudogroup of transformations is amenable if and only if it satisfes the
Følner condition.
Følner’s original proof (for a group acting on itself by left multiplications) goes back to
1955 [Fol]. The proof has been simplified by Namioka [Nam] (who generalized Følner’s
result to one-sided cancellative semigroups), and extended to group actions by Rosenblatt
[Ros1]; the best place to read it is probably Section 2.1 of [Co1]. In case of a group G
acting by conjugation on G r 1 , the proof can also be found in [BeHa], and it applies
{ }
verbatim to an action of G on any set X. All these references use essentially techniques

16 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
of functional analysis. (See also Wagon’s comment about the implication (6) = (1) in
⇒
Theorem 10.11 of [Wag].)
The proof below, in Items 26 and 36, uses completely different techniques.
26. Beginning of the proof of Theorem 25. We prove here the implication “Følner
condition existence of an invariant mean”.
⇒
Let (X) denote the set of all means on X, namely of all finitely additive probability
M
measures on X (see Conditions (fa) and (no) in Definition 4). Let ℓ (X) denote the
∞
Banach space of all bounded functions on X, with the norm of uniform convergence; it is
standard2 that (X) can be identified with a subset of the unit ball in the dual space of
M
ℓ (X). It is also standard that the weak -topology makes (X) into a compact space.
∞ ∗
M
For each finite non-empty subset F of X, we consider the mean
(X) [0,1]
P −→
µ : A F
F
 A | ∩ |
 7−→ F
| |
in (X). Consider also the set

M
= ( ,ǫ) is finite, and ǫ R, ǫ > 0
N { R |R ⊂ G ∈ }
ordered by
( ,ǫ) ( ,ǫ) if and ǫ ǫ.
′ ′ ′ ′
R ≤ R R ⊂ R ≥
Notation being as in Definition 23 of the Følner condition (which is now assumed to hold),
( ) µ
∗ F( R ,ǫ) ( R ,ǫ) ∈N
becomes a net. By compacity(cid:0)of (X(cid:1)), this net has a cluster point, say µ (we use the
M
terminology of [Kel, Chapter 2]). The proof consists in showing that µ is -invariant; in
G
other words, given a subset A of X and a transformation γ in with A α(γ), one has
G ⊂
to show that µ γ(A) = µ(A).
We choose a number δ > 0. As µ is a cluster point of the family ( ), there exists
(cid:0) (cid:1) ∗
( ,ǫ) such that
R ∈ N
(i) ( ,ǫ) ( γ ,δ), i.e., γ and ǫ δ,
R ≥ { } R ∋ ≤
(ii) µ (A) µ(A) δ,
F( ,ǫ)
| R − | ≤
(iii) µ γ(A) µ γ(A) δ.
F( ,ǫ)
R − ≤
From now on, we write F (cid:12)instead
(cid:0)
of F(
(cid:1)
,ǫ).
(cid:0)
Defin
(cid:1)
e(cid:12)
(cid:12) R (cid:12)
A = a A a F and γ(a) F = A F γ 1(F),
i,i −
{ ∈ | ∈ ∈ } ∩ ∩
A = a A a F and γ(a) ∂ F = A F γ 1(X rF),
i,o −
{ ∈ | ∈ ∈ R } ∩ ∩
A = a A a ∂ F and γ(a) F = A (X rF) γ 1(F),
o,i −
{ ∈ | ∈ R ∈ } ∩ ∩
A = a A a / F and γ(a) / F = A (X rF) γ 1(X rF)
o,o −
{ ∈ | ∈ ∈ } ∩ ∩
2See footnote 37 in [NeuJ], where von Neumann refers in turn to Lebesgue’s “Lec¸ons sur l’int´egration”
(1905).

AMENABILITY AND PARADOXICAL DECOMPOSITIONS 17
(thinkof“inside” for“i” andof“outside” for“o”). ObservethatA = A A A A ,
i,i i,o o,i o,o
⊔ ⊔ ⊔
with the first three sets being finite. Observe also that
(iv) A F = A A so that A F = A + A
i,i i,o i,i i,o
∩ ⊔ | ∩ | | | | |
(v) γ induces a bijection A A γ(A) F
i,i o,i
⊔ → ∩
so that γ(A) F = A + A
i,i o,i
| ∩ | | | | |
(vi) ∂ F ∂ γ,γ−1 F γ(A i,o ) A o,i
R ⊃ { } ⊃ ∪
so that A + A 2 ∂ F 2ǫ F .
i,o o,i
| | | | ≤ | R | ≤ | |
It follows from (iv) to (vi) that
(vii) γ(A) F A F 2ǫ F .
| ∩ |−| ∩ | ≤ | |
Using the definition of the mean (cid:12)µ
F
and the conclusion(cid:12) of the Følner condition, one may
(cid:12) (cid:12)
rewrite (vii) as
(viii) µ γ(A) µ (A) 2ǫ
F F
− ≤
so that one obtains finally
(cid:12) (cid:0) (cid:1) (cid:12)
(cid:12) (cid:12)
µ γ(A) µ(A) 2δ +2ǫ 4δ
− ≤ ≤
using (ii), (iii) and (viii).(cid:12) A
(cid:0)
s the
(cid:1)
choice o(cid:12)f δ is arbitrary, this ends the proof of one
implication of Theorem 25. (cid:12) (cid:12) (cid:3)
27. Remark. Incase of a locallyfinite graphX with finitely many orbits of vertices under
the full automorphism group (for example in case of a Cayley graph), Følner condition is
equivalent to the existence of a nested sequence F F ... of finite subsets of the
1 2
⊂ ⊂
vertex set X0 such that F = X0 and lim ∂F / F = 0; see our Section III.2 for
n 1 n n n n
∪ ≥ →∞| | | |
amenable graphs and for the notation ∂F , and Theorem 4.39 in [Soa] for the equivalence.
n
In the case of a group G acting on a set X, the Følner condition is most often expressed
in a way involving the symmetric difference between a finite subset F of X and its image
gF by some g G; for the equivalence of this with the analogue of our Definition 23, see
∈
Proposition 4.3 in [Ros1].
For groups, Følner condition implies the existence of Følner sets with extra tiling prop-
erties, and this is useful for showing extensions to amenable groups of the Rohlin theorem
from ergodic theory [OrWe].
III. Amenability and paradoxical decompositions for metric spaces
III.1. Gromov condition and doubling condition
Let X be a metric space and let d denote the distance on X.
ForS,T X, amappingφ: S T (notnecessarilyabijection)isabounded perturbation
⊂ →
of the identity if sup d(φ(x),x) < . We will denote by
x ∈ S ∞
(X)
B
the collection of all these maps. (This would be an example of a “pseudo-semigroup”, but
we will not use this term again below.)

18 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
As in Example 2.(iii), we denote by (X) the pseudogroup of all bijections, between
W
| subsets | of              | X, which | are        | bounded | perturbations |     |     | of the | identity. |     |     |     |     |
| ------- | --------------- | -------- | ---------- | ------- | ------------- | --- | --- | ------ | --------- | --- | --- | --- | --- |
| For     | a subset        |          | A of X and | a       | real number   |     | k > | 0, we  | denote by |     |     |     |     |
|         |                 |          |            |         | (A)           | =   | x X | d(x,A) | k         |     |     |     |     |
|         |                 |          |            | N       | k             | {   | ∈   | |      | ≤ }       |     |     |     |     |
| the     | k-neighbourhood |          | of A       | in X.   |               |     |     |        |           |     |     |     |     |
finite3
Recall that a metric space is locally if its subsets of finite diameter are finite.
28. Definitions. A locally finite metric space X is said to be amenable [respectively
paradoxical] if the pseudogroup (X) is amenable [resp. paradoxical].
W
Caution. This definition is not convenient for non-locally finite metric spaces, because
| the | pseudogroup |     | (R) | is paradoxical. |     | Indeed, |     | the bijections |     |     |     |     |     |
| --- | ----------- | --- | --- | --------------- | --- | ------- | --- | -------------- | --- | --- | --- | --- | --- |
W
|         | γ       | :      | [2n,2n+1[     |     |             | R             | and | γ   | : [2n+1,2n+2[ |       |     | R         |     |
| ------- | ------- | ------ | ------------- | --- | ----------- | ------------- | --- | --- | ------------- | ----- | --- | --------- | --- |
|         | even    |        |               |     |             |               |     | odd |               |       |     |           |     |
|         |         |        |               |     | −→          |               |     |     |               |       |     | −→        |     |
|         |         |        | Z             |     |             |               |     |     | Z             |       |     |           |     |
|         |         | n      |               |     |             |               |     |     | n             |       |     |           |     |
|         |         |        | [∈            |     |             |               |     |     | [∈            |       |     |           |     |
| defined | by      | γ      | (t)           | =   | 2t (2n+1/2) |               | and | γ   |               | (t) = | 2t  | (2n+3/2), | are |
|         |         | even   | [2n,2n+1[     |     |             |               |     | odd | [2n+1,2n+2[   |       |     |           |     |
|         |         |        | |             |     | −           |               |     |     | |             |       | −   |           |     |
| in      | (R) and | define | a paradoxical |     |             | decomposition |     | of  | R.            |       |     |           |     |
W
A notion of amenability for some non-locally finite metric spaces is suggested in Remark
42.
29. Definition. A locally finite metric space X is said to satisfy the Gromov condition if
| there | exists | a mapping | φ:  | X   | X   | in (X) | such | that |     |     |     |     |     |
| ----- | ------ | --------- | --- | --- | --- | ------ | ---- | ---- | --- | --- | --- | --- | --- |
|       |        |           |     |     | →   | B      |      |      |     |     |     |     |     |
1(x)
|     |     |     |     |     |     | φ   | −   | 2   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≥
| for all | x   | X.  |     |     |     | (cid:12) |     | (cid:12) |     |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | -------- | --- | -------- | --- | --- | --- | --- | --- |
|         | ∈   |     |     |     |     | (cid:12) |     | (cid:12) |     |     |     |     |     |
This terminology refers in particular to the “lemme 6.17” in [GrLP], introduced there
as “le meilleur moyen de montrer qu’un groupe est non-moyennable”; see also Item 0.5.C
1′′
in [Gro3].
30. Definition. The locally finite metric space X satisfies the doubling condition if there
| exists | a constant |     | K > 0 | such | that |     |     |     |     |     |     |     |     |
| ------ | ---------- | --- | ----- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
|        |            |     |       |      |      |     | (F) | 2 F |     |     |     |     |     |
K
|         |           |     |        |        |                | N        |          | ≥ | | |   |     |     |     |     |
| ------- | --------- | --- | ------ | ------ | -------------- | -------- | -------- | --- | --- | --- | --- | --- | --- |
| for any | non-empty |     | finite | subset | F of(cid:12)X. |          | (cid:12) |     |     |     |     |     |     |
|         |           |     |        |        |                | (cid:12) | (cid:12) |     |     |     |     |     |     |
It is of course equivalent to ask that there exists a constant k > 0 and a number ǫ > 0
such that
|     |     |     |     |     |     | (F) |     | (1+ǫ) | F   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
k
|     |     |     |     |     |     | N   | ≥   |     | | | |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
for any non-empty finite subset F of X; indeed, this implies (F) 2 F for any
|     |     |     |     |     | (cid:12)     |     | (cid:12)  |     |     | K   |     |       |     |
| --- | --- | --- | --- | --- | ------------ | --- | --------- | --- | --- | --- | --- | ----- | --- |
|     |     |     |     |     | w(cid:12)ith |     | =(cid:12) |     |     | | N | | ≥ | | | n |     |
non-empty finite subset F of X, K nk and n an integer s u ch tha t (1+ ǫ) 2.
≥
3The terminology “discrete” of the 1999 published versionis not appropriate. More on this in Chapter
VI.

|     |     | AMENABILITY |     |     | AND PARADOXICAL | DECOMPOSITIONS |     |     | 19  |
| --- | --- | ----------- | --- | --- | --------------- | -------------- | --- | --- | --- |
31. Bipartite graphs and matchings. Let B = Bip(Y,Z;E) be a bipartite graph
with two classes Y,Z of vertices and with edge set E; by definition of “bipartite”, any edge
e E is incident with one vertex in Y and one vertex in Z; we consider here simple graphs,
∈
namely graphs without loops and without multiple edges. Recall that, for integers k,l 1,
≥
a perfect (k,l)-matching of B is a subset M of E such that any y Y [respectively any
∈
| z Z] | is incident | to  | exactly | k edges | in M [resp. | l edges in | M]. |     |     |
| ---- | ----------- | --- | ------- | ------- | ----------- | ---------- | --- | --- | --- |
∈
For a set F of vertices of B, we denote by ∂ F the set of vertices in B which are not in
E
| F, and | are connected |     | to some | vertex | of F by | some e E. |     |     |     |
| ------ | ------------- | --- | ------- | ------ | ------- | --------- | --- | --- | --- |
∈
Let again X be a metric space, as earlier in the present section. With two subsets
S,T X andarealnumberK 0,oneassociatesthebipartitegraphB (S,T)withvertex
K
| ⊂   |     |     |     | ≥   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
classes S and T, and with an edge connecting x S and y T whenever d(x,y) K;
|     |     |     |     |     |     | ∈   | ∈   |     | ≤   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
note that, by definition, S and T are disjoint in the vertex set of B (S,T), even if they
K
need not be as subsets of X. Observe that X is locally finite if and only if B (X,X) is
K
| locally | finite for | all K | 0.  |     |     |     |     |     |     |
| ------- | ---------- | ----- | --- | --- | --- | --- | --- | --- | --- |
≥
32. Theorem. For a locally finite metric space X, the following conditions are equiva-
| lent (with | (X) | as before |     | Definition | 28). |     |     |     |     |
| ---------- | --- | --------- | --- | ---------- | ---- | --- | --- | --- | --- |
B
| (i) The | space | X is | paradoxical. |     |     |     |     |     |     |
| ------- | ----- | ---- | ------------ | --- | --- | --- | --- | --- | --- |
(ii) There exists a mapping φ: X X in (X) such that φ 1(x) = 2 for all x X.
−
|     |     |     |     |     | → B |     |     |     | ∈   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(iii) There exists a mapping φ: X X in (X) such that φ 1(x) 2 for all x X
−
|         |             |     |            |     | →           | B   | (cid:12) | (cid:12) ≥ | ∈   |
| ------- | ----------- | --- | ---------- | --- | ----------- | --- | -------- | ---------- | --- |
| (namely | X satisfies |     | the Gromov |     | condition). |     | (cid:12) | (cid:12)   |     |
|         |             |     |            |     |             |     | (cid:12) | (cid:12)   |     |
(iv) The space X satisfies the doubling condition. (cid:12) (cid:12)
(v) There exists a real number K > 0 for which the bipartite graph B (X,X) has a
K
perfect (2,1)-matching.
(vi) The pseudogroup (X) does not satisfy the Følner condition.
W
33. Observations. As there are amenable groups of exponential growth, for example
finitely generated solvable groups which are not virtually nilpotent, Conditions (ii) and
(iii) are not connected to growth, as suggested in [DeSS], but indeed to amenability, as
| already | observed | in our | Introduction. |        |                      |     |         |     |     |
| ------- | -------- | ------ | ------------- | ------ | -------------------- | --- | ------- | --- | --- |
| For a   | recent   | survey | on            | growth | and related matters, | see | [GriH]. |     |     |
Some of the implications of Theorem 32 may be made more precise. See for example
| Proposition | 54  | below.  |     |     |     |     |     |     |     |
| ----------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
| 34. Proof   | of  | Theorem |     | 32. |     |     |     |     |     |
(i) (ii). If X is paradoxical, there exists a partition X = X 1 X 2 and two
| ⇐⇒  |     |     |     |     |     |     |     | ⊔   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
bijections γ : X X in (X). The mapping φ: X X defined by φ(x) = γ (x)
|       | j    | j      |           |       |     |     |     |     | j   |
| ----- | ---- | ------ | --------- | ----- | --- | --- | --- | --- | --- |
|       |      | →      |           | W     |     |     | →   |     |     |
| for x | X (j | = 1,2) | satisfies | (ii). |     |     |     |     |     |
j
∈
Conversely, given a mapping φ: X X as in (ii), one uses the axiom of choice to order
|     |     |     | 1(x) |     | →   | 1(x) | 1(x),γ | 1(x) |     |
| --- | --- | --- | ---- | --- | --- | ---- | ------ | ---- | --- |
the two points of φ for each x X, say as φ = γ 1− 2− . This provides
|               |     | −             |     |           | ∈            | −       |         |         |     |
| ------------- | --- | ------------- | --- | --------- | ------------ | ------- | ------- | ------- | --- |
| a paradoxical |     | decomposition |     | involving | the mappings | γ 1 and | γ 2 .   |         |     |
|               |     |               |     |           |              |         | (cid:0) | (cid:1) |     |
The implications (ii) = (iii) = (iv) are straightforward. Condition (v) is nothing
|                  |     |              |     | ⇒     | ⇒   |     |     |     |     |
| ---------------- | --- | ------------ | --- | ----- | --- | --- | --- | --- | --- |
| but a rephrasing |     | of Condition |     | (ii). |     |     |     |     |     |

20 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
(vi) = (iv). If (X) does not satisfy the Følner condition, there exists ǫ > 0 and a
|     |     | ⇒   | W   |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
non-empty finite subset of (X) such that, for any non-empty finite subset F of X,
|     |     |     |     | R     | W   |         |     |     |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | ------- | --- | --- | --- | --- | --- | --- |
| one | has | F ∂ | F   | (1+ǫ) | F . | Setting |     |     |     |     |     |     |
|     |     | | ∪ | | ≥ |       | | | |         |     |     |     |     |     |     |
R
|     |     |     |     |     | C   | = max |     | sup  | d(ρ(x),x) |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | ---- | --------- | --- | --- | --- |
|     |     |     |     |     |     | ρ     | −1x | α(ρ) |           |     |     |     |
∈R∪R
∈
| (see | Definition |     | 1 for | the notation |     | α(ρ)), | one | has a | fortiori |     |     |     |
| ---- | ---------- | --- | ----- | ------------ | --- | ------ | --- | ----- | -------- | --- | --- | --- |
|      |            |     |       |              |     | (F)    |     | (1+ǫ) | F        |     |     |     |
C
|     |     |           |        |        |             | N        | ≥        |     | | | |     |     |     |
| --- | --- | --------- | ------ | ------ | ----------- | -------- | -------- | --- | --- | --- | --- | --- |
| for | any | non-empty | finite | subset | F(cid:12)of | X.       | (cid:12) |     |     |     |     |     |
|     |     |           |        |        |             | (cid:12) | (cid:12) |     |     |     |     |     |
(i) = (vi). The contraposition not(vi) = not(i) may be checked as follows: if the
|     | ⇒   |     |     |     |     |     |     | ⇒   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
pseudogroup (X) satisfies the Følner condition, it is amenable by Proof 26, so that
W
(X) is not paradoxical by the straightforward part of the Tarski alternative (Remark
W
6.(i)).
We have now shown all but the right lowest in the following diagram:
⇒
|     |     |     |      |     |     | (v)  |     |       |     | (vi) |     |     |
| --- | --- | --- | ---- | --- | --- | ---- | --- | ----- | --- | ---- | --- | --- |
|     |     |     |      |     |     | m    |     |       |     | ⇓    |     |     |
|     |     |     | (vi) |     | (i) | (ii) |     | (iii) |     | (iv) | (v) |     |
|     |     |     |      | ⇐   |     | ⇔    | ⇒   |       | ⇒   | ⇒    |     |     |
For the last implication (iv) = (v), we follow [DeSS] and call upon a form of the Hall-
⇒
Rado Theorem. More precisely, with the notation of Theorem 35 below and with k = K,
(cid:3)
(iv) implies that ∂ F 2 F for any subset F of Y or of Z, so that (v) follows.
E
|     |     |     |          | ≥        | | | |     |     |     |     |     |     |     |
| --- | --- | --- | -------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | (cid:12) | (cid:12) |     |     |     |     |     |     |     |     |
All what we w(cid:12)ill ne(cid:12)ed about the Hall-Rado theorem can be found in [Mir] but, as a
first background, we recommend also the discussion in Section III.3 of [Bol]. (Recall that
| “Hall” |     | refers to | Philip | Hall.) |     |     |     |     |     |     |     |     |
| ------ | --- | --------- | ------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
35 Theorem (Hall-Rado). Let B = Bip(Y,Z;E) be a locally finite bipartite graph and
| let | k 1 | be an | integer. | Assume | that | one | has |     |     |     |     |     |
| --- | --- | ----- | -------- | ------ | ---- | --- | --- | --- | --- | --- | --- | --- |
≥
|     |     |     |     | ∂ F | k   | F   | for all | finite | subsets | F of | Y   |     |
| --- | --- | --- | --- | --- | --- | --- | ------- | ------ | ------- | ---- | --- | --- |
E
|     |     |     |     |                     | ≥ | | |   |         |        |         |      |     |     |
| --- | --- | --- | --- | ------------------- | --- | --- | ------- | ------ | ------- | ---- | --- | --- |
|     |     |     |     | (cid:12)∂ F(cid:12) |     | F   | for all | finite | subsets | F of | Z.  |     |
E
|      |       |        |                                         | (cid:12) (cid:12) | ≥ | | |   |     |     |     |     |     |     |
| ---- | ----- | ------ | --------------------------------------- | ----------------- | --- | --- | --- | --- | --- | --- | --- | --- |
| Then | there | exists | a pe(cid:12)rfect(cid:12)(k,1)-matching |                   |     |     | of  | B.  |     |     |     |     |
(cid:12) (cid:12)
On the proof. Consider the bipartite graph B = B( Y ,Z;E ) where Y
|     |     |     |     |     |     |     |     | k   | ⊔   | 1 j k | j k | ⊔ 1 j k j |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --------- |
|     |     |     |     |     |     |     |     |     |     | ≤ ≤   |     | ≤ ≤       |
denotes a disjoint union of k copies of Y, and where, for each edge e E with ends y Y
|     |     |     |     |     |     |     |     |     |     |     | ∈   | ∈   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and z Z, there is one edge e E with ends the vertex y Y corresponding to y and
|     |        |         |       |                | j     | k       |     |      |     | j   | j   |     |
| --- | ------ | ------- | ----- | -------------- | ----- | ------- | --- | ---- | --- | --- | --- | --- |
|     | ∈      |         |       |                | ∈     |         |     |      |     | ∈   |     |     |
| the | vertex | z, this | for   | each j         | 1...k | .       |     |      |     |     |     |     |
|     |        |         |       |                | ∈ {   | }       |     |      |     |     |     |     |
| One | the    | one     | hand, | the hypothesis |       | implies |     | that |     |     |     |     |
|     |        |         |       |                |       | ∂       | F   | F    |     |     |     |     |
Ek
|     |     |     |     |     |     |          |          | ≥ | | |   |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | -------- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | (cid:12) | (cid:12) |     |     |     |     |     |
|     |     |     |     |     |     | (cid:12) | (cid:12) |     |     |     |     |     |

AMENABILITY AND PARADOXICAL DECOMPOSITIONS 21
for all finite subset F of Y or of Z. On the other hand, there exists a perfect
1 j k j
⊔ ≤ ≤
(k,1)-matching of B if and only if there exists a perfect (1,1)-matching of B . It follows
k
that one may assume k = 1 without loss of generality.
By the most usual form of the Hall-Rado theorem, there are subsets M ,M of E such
Y Z
that the edges in M [respectively in M ] are pairwise disjoint, and such that each y Y
Y Z
∈
[resp. each z Z] is incident with exactly one edge in M [resp. in M ]; see, e.g.,
Y Z
∈
Theorem 4.2.1 in [Mir]. Thus M M define a spanning subgraph of B whose connected
Y Z
∪
components are either edges, or simple polygons with a number of edges which is even and
at least 4, or infinite lines. (This argument is standard: see e.g. the middle of page 317 in
[Nas].)
One may color the edges of the latter subgraph in black and white such that each vertex
of B is incident to exactly one black edge. The set of black edges thus obtained is a perfect
(1,1)-matching of B. (cid:3)
If k = 1, observe that the condition of the Theorem is also necessary for the existence of
a perfect (1,1)-matching. If k 2, it is not so (consider a complete bipartite graph with
≥
Y = 1 and Z = k), despite the statement following Definition 6 of [DeSS].
| | | |
36. End of proof of Theorem 25. We show here the implication “existence of an
invariant mean Følner condition”, or rather its contraposition: we assume that ( ,X)
⇒ G
does not satisfy the Følner condition, and we have to prove that X has no -invariant
G
mean.
Firstcase: X isametricspaceand isthepseudogroup (X). Implication(vi) = (i)
G W ⇒
of Theorem 32 shows that X is paradoxical, hence that X is not amenable. The proof of
Theorem 25 is complete in this case.
General case. If ( ,X) does not satisfy the Følner condition, there exists a number
G
ǫ > 0 and a non-empty finite subset of such that
R G
∂ F > ǫ F
| R | | |
for any non-empty finite subset F of X. Define a metric d on X by
R
there exists ρ ,...,ρ 1 such that
1 n −
∈ R∪R
d (x,y) = min n N
R  ∈ (cid:12)ρ
n
ρ
n 1
...ρ
1
(x)... is defined and is equal toy
 (cid:12) − 
(cid:12) (cid:16) (cid:17)
(cid:12) (cid:0) (cid:1)
with the understanding that d (x,y) = if there exists no such n. One has a posteriori
 (cid:12) 
R ∞
(F) (1+ǫ) F
1
|N | ≥ | |
for any non-empty finite subset F of X, where the neighborhood (F) refers to the metric
1
N
d (for the definition of , see before Definition 28). Hence the pseudogroup (X,d )
1
R N W R
is not amenable by the previous case. As (X,d ) , the pseudogroup itself is not
amenable either. W R ⊂ G G (cid:3)

22 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
37. Definition. Recall that two metric spaces X,Y are quasi-isometric if there exist
constants λ 1, C 0 and a mapping φ: X Y such that
≥ ≥ →
1
d(x ,x ) C d φ(x ),φ(x ) λd(x ,x )+C
1 2 1 2 1 2
λ − ≤ ≤
for all x ,x X and (cid:0) (cid:1)
1 2
∈
d y,φ(X) C
≤
for all y Y.
(cid:0) (cid:1)
∈
Recall also that X and Y are Lipschitz equivalent if there exists a constant λ 1 and a
≥
bijection ψ: X Y such that
→
1
d(x ,x ) d ψ(x ),ψ(x ) λd(x ,x )
1 2 1 2 1 2
λ ≤ ≤
for all x ,x X. (See also Item 0.2.C(cid:0)in [Gro3].) (cid:1)
1 2
∈
38. Proposition. Let X and Y be two uniformly locally finite metric spaces which are
quasi-isometric. Then X is amenable [respectively paradoxical] if and only if Y is so.
Proof. For uniformly locally finite4 metric spaces, the Gromov condition of Definition 29
is clearly invariant by quasi-isometry. (cid:3)
39. Examples. For each prime p, there are uncountably many 2-generated p-groups
which are amenable and pairwise not quasi-isometric; see [Gri2] for p = 2 and [Gri3] for
p 2.
≥
40. Examples. There are uncountably many 2-generated torsion-free groups which are
paradoxical and pairwise not quasi-isometric [Bow].
41. Remark. It is a result due independently to Volodymyr Nekrashevych [Nek1] and
Kevin Whyte [Why] that two uniformly discrete non-amenable metric spaces X and Y are
quasi-isometric if and only if they are Lipschitz equivalent. This answers a question of
Gromov (Item 1.A in [Gro3]); see also [Pap] and [Bogp] for partial answers.
′
42. Remark. Let (Ω,d ) be a metric space. A subset X of Ω is a separated net if there
Ω
exists a constant r > 0 for which the two following properties hold: (i) d (x,y) r for
Ω
≥
all x,y X, x = y, and (ii) X is a maximal subset of Ω for this property (this implies
∈ 6
d (ω,X) 2r for all ω Ω). Such nets exist by Zorn’s Lemma.
Ω
≤ ∈
If the metric space Ω is “slim and well-behaved” in the sense of [MaMT], for example if
Ω is a Riemannian manifold with Ricci curvature bounded from below and the injectivity
radiusoftheexponential mappositive, thentwo netsinΩarequasi-isometric toeachother.
(See Theorems 3.3 and 3.4 in [MaMT], as well as [Kan1], [Kan2] and [Nek1], [Nek2].) For
such slim and well-behaved spaces, there are natural notions of amenability and paradoxes,
4We are grateful to Volker Diekert for having pointed out to us the omissionof uniform local finiteness
in the hypotheses in our previous version.

|     |     |     | AMENABILITY |     | AND | PARADOXICAL |     |     | DECOMPOSITIONS |     |     |     | 23  |
| --- | --- | --- | ----------- | --- | --- | ----------- | --- | --- | -------------- | --- | --- | --- | --- |
defined via their nets; this has appeared in several places, including [BlW1]. Proposition
| 38 carries | over | to  | these | spaces, | by  | definition. |     |     |     |     |     |     |     |
| ---------- | ---- | --- | ----- | ------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
43. Examples. There are uncountably many Riemann surfaces of constant curvature
1 which are amenable as metric spaces, and which are pairwise not quasi-isometric [Gri5].
−
|     |     | III.2. | Graphs | as  | metric |     | spaces, |     | isoperimetric |     | constants |     |     |
| --- | --- | ------ | ------ | --- | ------ | --- | ------- | --- | ------------- | --- | --------- | --- | --- |
Let X = (X0,X1) be a graph with vertex set X0 and with edge set X1 (say X has no
X0
loops and no multiple edges, for simplicity). If X is connected, is naturally a uniformly
X0
discretemetricspace, thedistanced(x,y)betweentwo verticesx,y beingtheminimal
∈
| number | of edges | in  | a path | between |     | them. |     |     |     |     |     |     |     |
| ------ | -------- | --- | ------ | ------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
For a disconnected graph X, there are also notions of combinatorial distances. For
example, if X is a subgraph of a connected graph Y which is clear from the context, one
|     |     | X0  |     |     |     |     | Y0  |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
may restrict to the distance defined on as above. One may also set d(x,y) = for
∞
| x,y in | different | connected |     | components |     |     | of X. |     |     |     |     |     |     |
| ------ | --------- | --------- | --- | ---------- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
In this section, we assume that X = (X0,X1) is a graph given together with a metric
d: X0 X0 R such that d(x,y) is the combinatorial distance whenever x,y are
+
|          | ×      | −→   |           |     |           |     |     |     |     |     |     |     |     |
| -------- | ------ | ---- | --------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
| vertices | in the | same | connected |     | component |     | of  | X.  |     |     |     |     |     |
44. Definition. A locally finite graph X is said to be amenable or paradoxical if the
| metric | space | X0 is | so in | the sense |     | of Definition |     | 28. |     |     |     |     |     |
| ------ | ----- | ----- | ----- | --------- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- |
For a subset F of X0, the boundary ∂ F defined in graph theoretical terms in Item 31
E
(here E = X1) coincides with (F) F, where (F) is the neighborhood defined in
|          |       |        |            |     | 1   |     |      |       | 1   |     |     |     |     |
| -------- | ----- | ------ | ---------- | --- | --- | --- | ---- | ----- | --- | --- | --- | --- | --- |
|          |       |        |            |     | N   | \   |      |       | N   |     |     |     |     |
| metrical | terms | before | Definition |     | 28. | We  | will | write |     |     |     |     |     |
|          |       |        |            |     |     | ∂F  | =    | (F)   | F   |     |     |     |     |
1
|     |     |     |     |     |     |     | N   |     | \   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
below.
| 45. Definition. |     | The | isoperimetric |     |     | constant |     | of the | graph | X is |     |     |     |
| --------------- | --- | --- | ------------- | --- | --- | -------- | --- | ------ | ----- | ---- | --- | --- | --- |
∂F
X0
|              |     | ι(X) | =   | inf      | | | | F            |         | is finite |     | and non-empty |     | .        |     |
| ------------ | --- | ---- | --- | -------- | --- | ------------ | ------- | --------- | --- | ------------- | --- | -------- | --- |
|              |     |      |     |          | F   | ⊂            |         |           |     |               |     |          |     |
|              |     |      |     | (cid:26) | | | | (cid:12)     |         |           |     |               |     | (cid:27) |     |
| For example, |     | ι(X) | = 0 | as soon  | as  | X(cid:12) is | finite. |           |     |               |     |          |     |
(cid:12)
46. Variations. Thereareseveralvariationsonthedefinitionoftheisoperimetricconstant
| in the | literature, | because |     | a boundary |     | ∂F  | could | be  | defined | using |     |     |     |
| ------ | ----------- | ------- | --- | ---------- | --- | --- | ----- | --- | ------- | ----- | --- | --- | --- |
either vertices outside F as here (before Definition 45) or in [BeSc] and [McM1],
| or vertices |     | inside | F as   | in [Dod] |         | or [CoSa], |       |        |      |      |     |     |     |
| ----------- | --- | ------ | ------ | -------- | ------- | ---------- | ----- | ------ | ---- | ---- | --- | --- | --- |
| or vertices |     | both   | inside | and      | outside | F          | as in | [OrWe, | page | 24], |     |     |     |
or edges connecting vertices inside F to those outside F as in [BiMS] or [Kai1].

24 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
For example, denoting by ∂ F the set of edges connecting a vertex of F to a vertex
∗
outside F, there is another isoperimetric constant
∂ F
ι (X) = inf | ∗ | F X0 is finite and non-empty .
∗ F ⊂
(cid:26) | | (cid:12) (cid:27)
for the graph X. One has ι (X) ι((cid:12)X); if X has maximal degree k, one has also ι (X)
(cid:12)
∗ ≥ ∗ ≤
kι(X).
47. Example Let d be an integer, d 3. For a tree T in which every vertex is of degree
≥
at least d, the isoperimetric constant satisfies the inequality
ι(T) d 2.
≥ −
If T is regular of degree d, then ι(T) = d 2.
−
Proof. As we have not found a convenient published reference for this very standard fact,
we indicate now a proof. We denote by T(d) the regular tree of degree d.
Let F be a finite subset of the vertex set of T, let X denote the subgraph of T induced
by F, let X ,...,X denote its connected components, and let F denote the vertex set of
1 N i
X , for i 1,...,N . We claim that
i
∈ { }
∂F (d 2) F +2.
| | ≥ − | |
Assume first that X is connected. We proceed by induction on F . If F = 1, then
| | | |
∂F d = (d 2) F + 2 and the claim is obvious. Assume now that F = k 2; let
| | ≥ − | | | | ≥
y F be a vertex of X-degree 1, and let Y be the subgraph of X induced by F y . One
∈ \{ }
has
∂F ∂(F y ) +d 2 ∗ (d 2) F 1 +2+d 2 = (d 2) F +2
| | ≥ | \{ } | − ≥ − | |− − − | |
where ∗ holds because of the induction hy (cid:0) pothesis (cid:1) . (It is easy to check that ∂F =
≥ | |
(d 2) F +2 in case T = T(d).)
− | |
Assume now that X has N 2 connected components, and proceed by induction on N.
≥
As T is a tree, one may assume the enumeration of the F ’s such that ∂F has at most
i 1
one vertex in common with ∂ F . Then
2 i N i
≤≤
(cid:0)S (cid:1) N
∂F ∂F + ∂ F 1 ∗∗ (d 2) F +2+(d 2) F +2 1 > (d 2) F +2
1 i 1 i
≥ | | − ≥ − | | − | | − − | |
(cid:12) (cid:12) (cid:12) (cid:16)2 ≤[ i ≤ N (cid:17) (cid:12) X i=2
(cid:12) (cid:12) (cid:12) (cid:12)
where ∗∗ holds because of the induction hypothesis.
≥
It follows that ι(T) d 2, with equality for a d-regular tree. (cid:3)
≥ −
Recall that a hanging chain of length k in a graph X is a path of length k (with k +1
vertices, k 1 so-called inner ones and the two end-vertices) with all inner vertices of
−
degree 2 in X. It is obvious that, if X has hanging chains of arbitrarily large lengths, then
ι(X) = 0. The following is a kind of converse, for trees.

|     |     |     | AMENABILITY |     |     | AND PARADOXICAL |     | DECOMPOSITIONS |     |     |     |     | 25  |
| --- | --- | --- | ----------- | --- | --- | --------------- | --- | -------------- | --- | --- | --- | --- | --- |
48. Example Let T be a connected infinite locally finite tree without end-vertices and let
| k   | be an | integer, | k 2. |     |     |     |     |     |     |     |     |     |     |
| --- | ----- | -------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≥
|     | If T | has no hanging |     | chain | of length | >   | k, then |     |     |     |     |     |     |
| --- | ---- | -------------- | --- | ----- | --------- | --- | ------- | --- | --- | --- | --- | --- | --- |
1
|     |     |     |     |     |     |     | ι(T) | .   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | ≥    | 2k  |     |     |     |     |     |
Also ι(T) = 0 if and only if T has arbitrarily long hanging chains.
| Proof: |     | see the | proof of | Corollary |     | 4.2 in | [DeSS]. |     |     |     |     |     | (cid:3) |
| ------ | --- | ------- | -------- | --------- | --- | ------ | ------- | --- | --- | --- | --- | --- | ------- |
Other interesting estimates of isoperimetric constants appear, for example, in Section 4
of [McM1].
49. Definitions. On a locally finite graph X, there is a natural simple random walk
with corresponding Markov operator T. Suppose for simplicity that X is connected and of
bounded degree. Consider the Hilbert space ℓ2(X0, deg) of functions h from X0 to C such
that deg(x) h(x) 2 < , and the bounded self-adjoint operator T defined on this
|         |     | x X0   |     |     |         |     |     |     |      |     |     |     |     |
| ------- | --- | ------ | --- | --- | ------- | --- | --- | --- | ---- | --- | --- | --- | --- |
|         |     | s∈pace | |   | |   | ∞       |     |     |     |      |     |     |     |     |
| Hilbert |     | by     |     |     |         |     |     |     |      |     |     |     |     |
|         | P   |        |     |     |         |     | 1   |     |      |     |     |     |     |
|         |     |        |     |     | (Th)(x) |     | =   |     | h(y) |     |     |     |     |
deg(x)
y x
X∼
for h ℓ2(X0, deg), x X0, where y x indicates a summation over the neighbours y of
|     | ∈      |        |          | ∈      |     | ∼    |          |       |     |     |     |     |     |
| --- | ------ | ------ | -------- | ------ | --- | ---- | -------- | ----- | --- | --- | --- | --- | --- |
| the | vertex | x. The | spectral | radius |     | of X | is       |       |     |     |     |     |     |
|     |        |        | ρ(X)     | =      | sup | h Th | h ℓ2(X0, | deg), |     | h   | 1   |     |     |
2
|     |     |     |     |     |         | h | | i ∈             |              |     | k k ≤ |         |     |     |
| --- | --- | --- | --- | --- | ------- | --- | --------------- | ------------ | --- | ----- | ------- | --- | --- |
|     |     |     |     | =   | sup     | λ   | λ(cid:12) is in | the spectrum |     | of    | T       | .   |     |
|     |     |     |     |     | (cid:8) |     |                 |              |     |       | (cid:9) |     |     |
|     |     |     |     |     |         | | | | (cid:12)        |              |     |       |         |     |     |
Observe that 1 T is a natural(cid:8)analo(cid:12)gue on X of a Laplacian, so th(cid:9)at 1 ρ(X) is often
|     |     |     | −   |     |     | (cid:12) |     |     |     |     |     | −   |     |
| --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
referred to as the first eigenvalue of the Laplacian or (more appropriately) as the bottom
of its spectrum.
It is also known that, for a real number λ, the following are equivalent:
1
|     |     | (i) there | exists |     | F: X0 | ]0, | [ such | that |        |     | F(y) | = λF(x), |     |
| --- | --- | --------- | ------ | --- | ----- | --- | ------ | ---- | ------ | --- | ---- | -------- | --- |
|     |     |           |        |     |       | →   | ∞      |      | deg(x) |     |      |          |     |
|     |     |           |        |     |       |     |        |      |        |     | y x  |          |     |
X∼
1
X0
|     |     | (ii) there | exists |     | F:  | ]0, | [ such | that |        |     | F(y) | λF(x), |     |
| --- | --- | ---------- | ------ | --- | --- | --- | ------ | ---- | ------ | --- | ---- | ------ | --- |
|     |     |            |        |     |     | →   | ∞      |      | deg(x) |     |      | ≤      |     |
|     |     |            |        |     |     |     |        |      |        |     | y x  |        |     |
X∼
|     |     | (iii) one | has | λ   | ρ(X), |     |     |     |     |     |     |     |     |
| --- | --- | --------- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
≥
so that (i) and (ii) indicate alternative definitions of the spectral radius. In terms of
the Laplace operator, (i) and (ii) are respectively conditions about (1 λ)-harmonic and
−
(1 λ)-superharmonic functions. (For a proof in terms of graphs, see Proposition 1.5 in
−
[DoKa]. But there are earlier proofs in the literature on irreducible stationary discrete
Markov chains. The equivalence of (ii) and (iii) is standard; the equivalence with (i) is
| more | delicate: |     | [Harr] | and [Pru].) |     |     |     |     |     |     |     |     |     |
| ---- | --------- | --- | ------ | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

26 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
For x,y X0 and for an integer n 0, denote by p(n)(x,y) the probability that a simple
∈ ≥
random walk starting at x is at y after n steps. Then one has also
ρ(X) = limsup n p(n)(x,y);
n
→∞ q
in particular, the value of this limsup is independent on x and y. From this probabilistic
interpretation of ρ(X), one deduces easily that, for a connected graph X which is regular
of degree d 2, one has ρ(X) 2√d 1/d; equality holds if and only if X is a tree.
≥ ≥ −
(More generally, for any transition kernel p: X0 X0 [0, [ with reversible measure
× → ∞
µ: X0 ]0, [, so that p(x,z) = 1 and µ(x)p(x,y) = p(y,x)µ(y) for all x,y X0,
→ ∞ z X0 ∈
one introduces the Hilbert s∈pace ℓ2(X0,µ), and the self-adjoint operator T defined by the
P
kernel p on ℓ2(X0,µ). Then the norm of T is again equal to limsup n p(n)(x,y).)
n
→∞
p
50. Lemma (an isoperimetric inequality). For a graph X which is regular of degree
d 2, one has
≥
1 ρ(X)
ι(X) 4 − .
≥ ρ(X)
Proof. Let X1 denote the set of oriented edges of X. (If X is finite, the cardinal of X1 is
twice the number of geometric edges of X.) Each e X1 has a head e X0 and a tail
+
∈ ∈
e X0. For a function h ℓ2(X0,deg) with real values, one has
− ∈ ∈
1 2
h Th = h(x) h(y) = h(e )h(e ) = h 2 h(e ) h(e ) .
+ +
h | i − k k − 2 − −
x X∈ X0 X y ∼ x e X∈ X1 e X∈ X1(cid:16) (cid:17)
Let now F be a finite non-empty subset of X0, with boundary ∂F. Consider the function
h ℓ2(X0,deg) defined by
∈
1
if x F
√d ∈

h(x) = 1
  if x ∂F
 

2√d ∈
0 otherwise



One has clearly  
1 ι(X)
( ) h 2 = F + ∂F F 1+ .
∗ k k | | 4| | ≥ | | 4
(cid:18) (cid:19)
One has also
1 2 2 1
h(e ) h(e ) = h(y) h(x) ∂F d .
+
2 − − − ≤ | | 4d
e X∈ X1(cid:16) (cid:17) y X∈ ∂F X x ∼ y (cid:16) (cid:17)

|          |      |     | AMENABILITY |         | AND  | PARADOXICAL |     | DECOMPOSITIONS |     |     |     | 27  |
| -------- | ---- | --- | ----------- | ------- | ---- | ----------- | --- | -------------- | --- | --- | --- | --- |
| Together | with | (   | ), this     | implies | that |             |     |                |     |     |     |     |
∗
|     |     |     |     |      | h Th |     |     |     | ∂F   |     |     |     |
| --- | --- | --- | --- | ---- | ---- | --- | --- | --- | ---- | --- | --- | --- |
|     |     |     |     | ρ(X) | h |  | i   | 1   |     | | |  | .   |     |     |
|     |     |     |     |      | ≥ h  | 2 ≥ | −   |     | ι(X) |     |     |     |
|     |     |     |     |      |      |     |     | 4 F | 1+   |     |     |     |
|     |     |     |     |      | k k  |     |     |     | 4    |     |     |     |
| |
|        |     |         |      |     |             |     |     | (cid:16) |     | (cid:17) |     |     |
| ------ | --- | ------- | ---- | --- | ----------- | --- | --- | -------- | --- | -------- | --- | --- |
| Taking | the | infimum | over | ∂F  | one obtains |     |     |          |     |          |     |     |
|        |     |         |      | |   | |           |     |     |          |     |          |     |     |
F
|     |     |     |     | |   | |   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ι(X)
|     |     |     |     |     | ρ(X) | 1   |      | 4    |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | ---- | ---- | --- | --- | --- | --- |
|     |     |     |     |     |      | ≥   | − 1+ | ι(X) |     |     |     |     |
4
| and | the lemma | follows. |     |     |     |     |     |     |     |     |     | (cid:3) |
| --- | --------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
Theprevious lemma appearsinseveral places (see No 51below). It is relatedto Theorem
3.1 of [BiMS], which is stated in terms of the constant ι (X) of our Item 46, and which
shows that ι (X) 4(1 ρ(X)). Recently, T. Smirnova-Nagnibeda ∗ has improved the latter
|     |     | ∗   | ≥   | −   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
to
d2
|     |     |     |     |     | ι (X) |     | (1  | ρ(X)) |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | ----- | --- | --- | --- | --- |
|     |     |     |     |     | ∗     | ≥ d | 1   | −     |     |     |     |     |
−
(the improvement comes from choosing a test-function, playing the role of the function h
in the proof above, which is more efficient than the one chosen in [BiMS]).
For a majoration of ι(X) in terms of 1 ρ(X) and d (namely for an analogue of the
−
“Cheeger’s inequality”), see Theorem 2.3 in [Dod] or Theorem 3.2 in [BiMS] (in each case
| with | normalizations |     | different |     | from ours). |     |     |     |     |     |     |     |
| ---- | -------------- | --- | --------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
51. Theorem. Let X be a connected graph which is of bounded degree. The following are
equivalent:
|     | (i)        |      | X         | is paradoxical |         | (see | Definition |      | 44),       |                 |     |     |
| --- | ---------- | ---- | --------- | -------------- | ------- | ---- | ---------- | ---- | ---------- | --------------- | --- | --- |
|     | (ii)       |      | ι(X)      | > 0            |         | (see | Definition |      | 45),       |                 |     |     |
|     | (iii)      |      | ρ(X)      | < 1            |         | (see | Definition |      | 49),       |                 |     |     |
|     | (iv)       |      | p(n)(x,y) |                | = o(σn) | for  | some       | σ    | ]0,1[      | and for all x,y | X0  |     |
|     |            |      |           |                |         |      |            | ∈    |            |                 | ∈   |     |
| and | they imply | that |           |                |         |      |            |      |            |                 |     |     |
|     |            | (v)  |           | the simple     | random  | walk | on         | X is | transient. |                 |     |     |
On the proof. The equivalence (i) (ii) is a reformulation of Theorem 25 on the Følner
⇐⇒
condition.
The equivalence (ii) (iii) may be viewed as a discrete analogue of the Cheeger-
⇐⇒
Buser inequalities for Riemannian manifolds [Che], [Bus]. For graphs as in the present
theorem, it can be found in [Dod], [Var], [DoKe], [DoKa], [Ger], [Anc], [Kai1]; there are
also similar arguments showing appropriate estimates for finite graphs in several papers by
Alon et alii, quoted in [Lub] (in particular near Propositions 4.2.4 and 4.2.5).

28 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
For(iii) (iv)andforequivalence withotherconditions, seeTheorem4.27inSoardi’s
⇐⇒
| notes on | Networks    | [Soa].  |     |             |     |     |
| -------- | ----------- | ------- | --- | ----------- | --- | --- |
| The      | implication | (iii) = | (v) | is obvious. |     |     |
⇒
| For groups, | the | equivalence |             |     |      |     |
| ----------- | --- | ----------- | ----------- | --- | ---- | --- |
|             |     |             | amenability |     | ρ(X) | = 1 |
⇐⇒
goes back to the pioneering papers of Kesten [Kes1], [Kes2]. See also [Day3] and the review
(cid:3)
in [Woe].
There are other conditions equivalent to (i) to (iv) above, for example in terms of norms
| of Markov | operators | on  | ℓp-spaces; | see [Kai1]. |     |     |
| --------- | --------- | --- | ---------- | ----------- | --- | --- |
For locally finite graphs which are not necessarily of bounded degree, one has to modify
someofthedefinitionsabove. Thus, forafinitesetF ofvertices ofagraphX, oneconsiders
the sum F of the degrees of the vertices in F, the number ∂F of edges with one end in
|     | k k |     |     |     |     | k k |
| --- | --- | --- | --- | --- | --- | --- |
F andthe other endoutside F, andthe infimum˜ι(X) ofthe quotients ∂F / F (compare
k k k k
with Definition 45). For graphs of bounded degree, one has ˜ι(X) = 0 ι(X) = 0, but
| general5 |     |     |     |     |     | ⇐⇒  |
| -------- | --- | --- | --- | --- | --- | --- |
in on may have ˜ι(X) = 0 and ι(X) > 0. By a particular case of a result of
Kaimanovich (Theorem 5.1 in [Kai1]), one has ˜ι(X) > 0 ρ(X) < 1.
⇐⇒
Graphs of unbounded degree are also covered by the arguments in [DoKa] and [DoKe].
Graphs give rise to several kinds of algebras, and it is a natural question in each case to
ask how the properties of Theorem 51 translate. For Gromov’s translation algebras (see the
end of 8.C in [Gro3]), there is a hint in [Ele1]. For other algebras associated with graphs
2
(and more generally with oriented graphs), see [KPRR] and [KPR]. Amenable properties
of certain kind of graphs (more precisely of bipartite graphs with appropriate weights) are
also important in the study of subfactors; see various works by S. Popa, including [Pop1]
and [Pop2].
Amenability has of course been one of the most important notions in the theory of
operator algebras since the works of von Neumann. We will not discuss more of this here,
| but only | refer to | [Co2] and | [Hel]. |     |     |     |
| -------- | -------- | --------- | ------ | --- | --- | --- |
5Here
is an example shown to us by Vadim Kaimanovich. Let (h j ) be a sequence of integers, all at
j≥1
least 2, and consider first a rooted tree Y in which a vertex at distance n of the root is of degree
k
|     |     |     | k+2 | if n= | h for some | k 1, |
| --- | --- | --- | --- | ----- | ---------- | ---- |
j
|     |     |     |    |     |     | ≥   |
| --- | --- | --- | --- | --- | --- | --- |
j=1
|     |     |     |  | X           |     |     |
| --- | --- | --- | --- | ----------- | --- | --- |
|     |     |     | 3   | otherwis e. |     |     |
btained k
Consider then the graph X o from Y by adding, for each vertex x of Y at distance n = h
j=1 j
1
from the root (for some k), the 2 (k +1)(k+2) edges between the successors of x in Y. Then one has
P
ι(X) > 0 (because Y is a spanning tree for X) and ˜ι(X) = 0 (because X contains induced subgraphs
which are complete graphs on k+2 vertices for k arbitrarily large). One has also ρ(X)=1.

AMENABILITY AND PARADOXICAL DECOMPOSITIONS 29
IV. Estimates of Tarski numbers
IV.1. From relative growth to Tarski number of paradoxical
decompositions
Let G be a finitely generated group, given as a quotient
π : F G
m
−→
of the free group F on m generators s ,...,s , for some m 1. The purpose of the
m 1 m
≥
present section is to review notions which will be used in IV.2.
52. Recall: relative growth, spectral radius and isoperimetric constant. Let
ℓ: F N denote the word length on F with respect to s ,...,s . For each integer
m m 1 m
→
k 0, let σ(ker(π),k) denote the cardinality of the set w ker(π) ℓ(w) = k . The
≥ { ∈ | }
relative growth of ker(π) (some authors say “the cogrowth of G”!) is, by definition,
α = limsup k σ(ker(π),k).
ker(π)
k
→∞
p
If ker(π) = 1 , it is easy to check that √2m 1 α 2m 1, and one shows
ker(π)
6 { } − ≤ ≤ −
more precisely that √2m 1 < α , see [Gri1].
ker(π)
−
The corresponding Cayley graph (with vertex set G and with an edge between two
vertices x,y if and only if ℓ(xy 1) = 1) has a spectral radius given by the formula
−
√2m 1
− if 1 α √2m 1
m ≤ ≤ −
ρ = 
√2m 1 √2m 1 α

  − − + if √2m 1 < α 2m 1
2m α √2m 1 − ≤ −
(cid:18) − (cid:19)

[Gri1]. It follows that the three conditions

α = 2m 1
−
ρ = 1
G is amenable
are equivalent; the equivalence of the last two is due to Kesten, as already recalled in the
proof of Theorem 51. (In the present setting for the formula giving ρ as a function of α,
one has 1 α √2m 1 if and only if α = 1, if and only if ker(π) = 1 ; but the formula
≤ ≤ − { }
makes sense and is correct for subgroups of F which need not be normal, and then the
m
range 1 α √2m 1 is meaningful.)
≤ ≤ −
53. Isoperimetric constant and doubling characteristic distance. Let X be a
graph, with its set X0 of vertices viewed as a metric space for the combinatorial distance
d as in Section III.2. A doubling characteristic distance for X is (if it exists) an integer K
for which the doubling condition of Definition 30 holds, namely an integer K such that
(F) 2 F
K
|N | ≥ | |

30 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
for any non-empty finite subset F of X0. If the isoperimetric constant ι(X) of Definition
45 is strictly positive, the integer
log2
K =
X
log(1+ι(X))
(cid:24) (cid:25)
is clearly a doubling characteristic distance, where t indicates the least integer larger
⌈ ⌉
than or equal to t.
54. Proposition. Let X be a graph with isoperimetric constant ι(X) > 0; define K
X
as in the previous paragraph. Then there exists a paradoxical decomposition involving a
partition X0 = X0 X0 and two bounded perturbations of the identity φ : X0 X0 in
1 ⊔ 2 i j →
(X0) such that
W
sup d(φ (x),x) K (j = 1,2).
j X
≤
x X0
∈ j
Proof: this is a quantitative phrasing of the implication (iv) = (i) of Theorem 32, and
⇒
follows from our Proof 34. (cid:3)
55. Four functions. Let m be an integer, m 2.
≥
For α ]√2m 1,2m 1], set ρ (α) = √2m 1 √2m 1 + α √2m 1,1 .
∈ − − m 2m − α − √2m 1 ∈ m −
−
For ρ ]0,1], set ι(ρ) = 41 ρ [0, [. (cid:16) (cid:17) i i
−
∈ ρ ∈ ∞
For ι [0, [, set K(ι) = log2 1,2,3,..., , with ... as in 53.
∈ ∞ log(1+ι) ∈ { ∞} ⌈ ⌉
For K ∈ { 1,2,3,..., ∞} , slet b m (Km) = m(2m m − 1 1 )K − 1.
Observe that α ρ (α) and K b (K) are i−ncreasing, while ρ ι(ρ) and ι K(ι) are
m m
7→ 7→ 7→ 7→
decreasing. Observe also that, in the Cayley graph of a group G with respect to a set of m
generators, a ball of radius K has at most b (K) elements, and precisely b (K) elements
m m
in case G is free on m generators.
56. Theorem. Let G = F /N be a group given as a quotient of the free group on m
m
generators by a normal subgroup N = 1 . Let α denote the corresponding relative growth
G
6 { }
and let ι(X) denote the isoperimetric constant of the corresponding Cayley graph X (see
Definition 45 and Item 52). Using the notation of the previous number, one has:
(i) if α α for some α 2m 1, the Tarski number of G satisfies
G
≤ ≤ −
(G) 2b K ι(ρ (α)) ,
m m
T ≤
(cid:18) (cid:19)
(cid:16) (cid:17)
(ii) if ι(X) ι for some ι 0, then
≥ ≥
(G) 2b K(ι) .
m
T ≤
(cid:0) (cid:1)

|     |     |     | AMENABILITY |     | AND | PARADOXICAL |     |     | DECOMPOSITIONS |     |     |     | 31  |
| --- | --- | --- | ----------- | --- | --- | ----------- | --- | --- | -------------- | --- | --- | --- | --- |
Proof. For (i), one has ι(X) ι(ρ (α)) by the formula of Item 52 and by the isoperimetric
m
≥
inequality of Lemma 50, and this implies K K(ι(ρ (α))). If φ : X0 X0 are as in
|     |     |     |     |     |     |     | X ≤ |     | m   |     | j j → |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
Proposition 54, one may write X0 as a finite disjoint union of the sets
j
|     |     |     |     | A   | =   | x   | X0  | φ (x) | = gx |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | ---- | --- | --- | --- | --- |
|     |     |     |     |     | j,g |     |     | j     |      |     |     |     |     |
|     |     |     |     |     |     | ∈   | j | |       |      |     |     |     |     |
for g in the ball BG(K ) = g G (cid:8)ℓ(g) K (compar(cid:9)e with Observation 9), this for
|     |     |     | X   |     |     |     | X   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     | {   | ∈   | |   | ≤   | }   |     |     |     |     |     |
j = 1 and j = 2. As BG(K ) b (K ), this ends the proof of (i). The end of the
|     |     |     | |   |     | X | ≤ | m   | X   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:3)
| argument | shows | also | (ii). |     |     |     |     |     |     |     |     |     |     |
| -------- | ----- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
57. Comments and examples. Observe that we have argued with the Cayley graph
of G related to the right-invariant distance d(x,y) = ℓ(xy 1) on G, so that the left-
−
multiplications x gx are bounded perturbations of the identity.
7→
| Let | us now | test the | inequalities |     | of  | Theorem | 56. |     |     |     |     |     |     |
| --- | ------ | -------- | ------------ | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
(i) Let F denote the free group of rank 2 and let X denote the Cayley graph of F with
|     | 2   |     |     |     |     |     |     |     |     |     |     | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
respect to some free basis (X is of course a regular tree of degree 4). Kesten [Kes1] has
computed the spectral value of the corresponding simple random walk as ρ(X) = √3
|                |         |           |      |           |         |          |       |               |            |                |     |               | 2 ≈ |
| -------------- | ------- | --------- | ---- | --------- | ------- | -------- | ----- | ------------- | ---------- | -------------- | --- | ------------- | --- |
|                |         |           |      | 41 ρ (X   | )       |          |       |               |            | lo g 2         |     |               |     |
| 0.86603        | so that | ι(X)      |      | −         |         | 0.6188.  | Hence | K             | =          |                | = 2 | is a doubling |     |
|                |         |           |      | ρ( X      | )       |          |       |               | X          | log( 1 .6 188) |     |               |     |
|                |         |           | ≥    |           | ≈       |          |       |               |            |                |     |               |     |
| characteristic |         | distance. | The  | resulting |         | estimate |       |               |            |                |     |               |     |
|                |         |           |      |           |         |          |       |               | l          |                | m   |               |     |
|                |         |           |      |           |         | BF2(2)   |       | 2.32          |            |                |     |               |     |
|                |         |           |      | (F        | ) 2     |          | =     | 2             | 1 =        | 34             |     |               |     |
|                |         |           |      | T 2       | ≤ |     |          | |     |               | −          |                |     |               |     |
| compares       | rather  | badly     | with | the       | correct | value    |       | (F(cid:0) ) = | 4. (cid:1) |                |     |               |     |
2
T
A similar computation with the Cayley graph Y of F with respect to a free basis gives
3
√5
ρ(Y) = 0.7454, so that ι(Y) 1.366. Hence K = 1 is a doubling characteristic
3
|     | ≈   |     |     |     |     | ≥   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
distance. Consequently (F ) 2 BF3(1) = 14. As F is a subgroup of F one may
|         |              |     |          | 3   |     |     |     |     | 3   |     |     | 2   |     |
| ------- | ------------ | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|         |              |     |          | T   | ≤   | |   | |   |     |     |     |     |     |     |
| improve | the previous |     | estimate |     | to  |     |     |     |     |     |     |     |     |
|         |              |     |          |     |     | (F  | )   | 14  |     |     |     |     |     |
2
|                |     |     |     |     |     | T   | ≤   |     |     |     |     |     |     |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| by Observation |     | 19. |     |     |     |     |     |     |     |     |     |     |     |
(ii) Consider again the Cayley graph X of F . Its isoperimetric constant is precisely
2
log2
ι(X) = deg(X) 2 = 2by Example47. HenceK = = 1isadoubling characteristic
|     |     |     |     |     |     |     |     | X   | log3 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
−
| distance; | thus |     |     |     |     |     |     |     |     |     |     |     |     |
| --------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|           |      |     |     |     |     |     |     | l   | m   |     |     |     |     |
BF2(1)
|     |     |     |     |     | (F  | )   | 2   | =   | 10, |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | T   | 2 ≤ | |   | |   |     |     |     |     |     |
which compares better than the previous estimate with (F 2 ) = 4.
T
These computations indicate that some effort should be given to sharpen the isoperi-
| metric | inequality | of  | Lemma | 50  | used | above | (see | Question | 62.(a)). |     |     |     |     |
| ------ | ---------- | --- | ----- | --- | ---- | ----- | ---- | -------- | -------- | --- | --- | --- | --- |
IV.2. Tarski number for Ol’shanskii groups and for Burnside groups
58. On Ol’shanskii groups. We consider first a family of groups investigated in [Ol1].
(See also [Ol2] both for this family and for other ones, discovered by the same author, and

32 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
relevant for the subject discussed here.) For any ǫ > 0, there exists one of these groups
։
given as a quotient π: F G for which the relative growth α satisfies
|     |     |     | 2   |     |     |     |     |      | G   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
|     |     |     |     |     | √3  |     |     | √3+ǫ |     |     |     |     |
< α
G ≤
and which is consequently non-amenable. Moreover Ol’shanskii has shown that these
groups do not have any non-abelian free subgroups; thus their Tarski number satisfy
(G) 5, and (G) 6 in case of torsion groups (Proposition 21). From the rela-
| T ≥ |     | T   | ≥   |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
tive growth extimate above and from Theorem 56 (see also the first computation of Item
| 57), one | obtains | the | following. |     |     |     |     |     |     |     |     |     |
| -------- | ------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
59. Proposition. There exists a two-generator non-amenable torsion-free group G with-
out non-abelian free subgroup, for which the Tarski number (G) satisfies
T
|     |     |     |     |     | 5   |     | (G) | 34. |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | ≤ T |     | ≤   |     |     |     |     |
There exist a two-generatornon-amenabletorsion group G, with all proper subgroups cyclic,
for which
|                    |     |     |          |        | 6   |     | (G)              | 34. |     |     |     |     |
| ------------------ | --- | --- | -------- | ------ | --- | --- | ---------------- | --- | --- | --- | --- | --- |
|                    |     |     |          |        |     | ≤ T |                  | ≤   |     |     |     |     |
| (The constructions |     |     | of these | groups | are | due | to Ol’shanskii.) |     |     |     |     |     |
60. On Burnside groups. We consider next the Burnside group B(m,n), given as
the quotient of the free group F of rank m 2 by the normal subgroup generated by
m
≥
xn , for an odd integer n 665. It is obvious that B(m,n) does not contain any
}x Fm
| { gr∈oup |     |     |     |     | ≥   |     |     |     |     |     |     |     |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
free not reduced to 1 . It is known that B(m,n) is infinite, indeed of exponential
{ }
| growth | (see VI.2.16 |     | in [Ady1]), |     | and indeed |     | not | amenable | [Ady2]. |     |     |     |
| ------ | ------------ | --- | ----------- | --- | ---------- | --- | --- | -------- | ------- | --- | --- | --- |
FromTheorem3andthelastbutonelinein6[Ady2], onehastherelativegrowthestimate
|       |         |      |             |         |     |       |     | 1+ 1 +5 | .6 9 |     |     |     |
| ----- | ------- | ---- | ----------- | ------- | --- | ----- | --- | ------- | ---- | --- | --- | --- |
|       |         |      |             |         | α   | (2m   | 1)2 | 1 5     | 5 7  |     |     |     |
|       |         |      |             |         | ≤   |       | −   |         |      |     |     |     |
| where | 1 + 1 + | 5.69 | is strictly | smaller |     | than, | but | near,   | 2.   |     |     |     |
|       | 2 15    | 57   |             |         |     |       |     |         | 3    |     |     |     |
√39
Form = 2,Theorem56showsthatonehassuccessively α < √3 9,henceρ < √3 √3 +
√39
|        |            |     |          |     |        |        |     |            |            |         | 4        | √3 ≈     |
| ------ | ---------- | --- | -------- | --- | ------ | ------ | --- | ---------- | ---------- | ------- | -------- | -------- |
|        |            |     | 41 ρ(X)  |     |        |        |     |            | log2       |         | (cid:16) | (cid:17) |
| 0.881, | hence ι(X) |     | −        |     | 0.540, | hence  | K = |            | = 2, hence | finally |          |          |
|        |            | ≥   | ρ(X)     | ≈   |        |        |     | log(1.540) |            |         |          |          |
|        |            |     |          |     |        | BF2(2) |     | l 2.32     | m          |         |          |          |
|        |            |     | (B(2,n)) |     |        | 2      | =   | 2          | 1 = 34.    |         |          |          |
|        |            |     | T        |     | ≤      | |      | |   |            | −          |         |          |          |
For m = 3, the corresponding computations give α(cid:0)< √3 25,(cid:1)hence ρ < √5 √5 + √325
|     |     |     |     |     |     |     |     |     |     | 6   | √325 √5 | ≈   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- |
0.772, hence ι 1.181, hence K = 1, hence finally (cid:16) (cid:17)
≥
BF3(1)
|     |     |     |     |     | (B(3,n)) |     | 2   |     | = 14. |     |     |     |
| --- | --- | --- | --- | --- | -------- | --- | --- | --- | ----- | --- | --- | --- |
|     |     |     |     | T   |          | ≤   | |   |     | |     |     |     |     |
6There are printing mistakes in the English version of [Ady2]. In Theorem 3 of this paper, first the C
| should read | G, and | second | the | exponent | of  | (2m | 1) should | read |     |     |     |     |
| ----------- | ------ | ------ | --- | -------- | --- | --- | --------- | ---- | --- | --- | --- | --- |
−
|     |     |     |     | 1   | β   | 4   |     |     | δ   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
R
|     |     |     |     | +   | +   | log2m−1 |     | e 1+     |                      |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | -------- | -------------------- | --- | --- | --- |
|     |     |     |     | 2   | γ δ |         |     |          | 4γ                   |     |     |     |
|     |     |     |     | "   | R   | R       |     | (cid:18) | R (cid:17)(cid:19)!# |     |     |     |
(cid:16)
1 6
(with the largest parenthesis () as above). Also, in the last but one line of the paper, + should be
15 57
| replaced | by 1 + | 5.69 , which | is  | indeed | a number | strictly |     | smaller | than 1 ! |     |     |     |
| -------- | ------ | ------------ | --- | ------ | -------- | -------- | --- | ------- | -------- | --- | --- | --- |
|          | 15     | 57           |     |        |          |          |     |         | 6        |     |     |     |

|     |     | AMENABILITY |     | AND | PARADOXICAL | DECOMPOSITIONS |     |     |     |     | 33  |
| --- | --- | ----------- | --- | --- | ----------- | -------------- | --- | --- | --- | --- | --- |
Letm ,m besuch that2 m m andlet nbeasabove. Itfollowsfromgeneral
|     | 1 2 |     |     | 1   | 2   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | ≤   | ≤   | ≤ ∞ |     |     |     |     |     |     |
principles on relatively free groups in varieties of groups that B(m ,n) has a subgroup
2
isomorphic to B(m ,n); see [NeuH], Statements 12.62 and 13.41. It is also known that
1
B(m ,n) has a subgroup isomorphic to B(m ,n); see [Sir], and also 35.2 in [Ol2]. Thus,
| 1   |     |     |     |     | 2   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
§
it follows from Observation 10 that one has B(m,n) = B(3,n) for any m 2.
|      |                 |     |         |                | T       |         | T       |     |         | ≥   |     |
| ---- | --------------- | --- | ------- | -------------- | ------- | ------- | ------- | --- | ------- | --- | --- |
| This | and Proposition |     | 21 show | the following. |         |         |         |     |         |     |     |
|      |                 |     |         |                | (cid:0) | (cid:1) | (cid:0) |     | (cid:1) |     |     |
61. Theorem. For m 2 and for n odd and at least 665, the Tarski number of the
≥
| Burnside | group | B(m,n) | satisfies |     |                 |     |     |     |     |     |     |
| -------- | ----- | ------ | --------- | --- | --------------- | --- | --- | --- | --- | --- | --- |
|          |       |        |           | 6   | B(m,n)          | 14. |     |     |     |     |     |
|          |       |        |           | ≤   | T               | ≤   |     |     |     |     |     |
|          |       |        |           |     | (cid:0) (cid:1) |     |     |     |     |     |     |
Let us mention that it is unknown whether, for n large, B(m,n) has infinite amenable
quotients. (A question of Stepin, which is Problem 9.7 of [Kou].) Similarly, one could ask
what are the Tarski numbers of non-amenable quotients of these groups.
| 62. Questions |     | of continuity. |     |     |     |     |     |     |     |     |     |
| ------------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Question (a): given ǫ > 0, does there exist δ > 0 such that, for any quotient group G
of a free group F with spectral radius satisfying ρ(G) < ρ(F)+δ, one has necessarily an
estimate ι(G) > ι(F) ǫ for the isoperimetric constants ? More generally, can one sharpen
−
| the inequality | ι(X) |     | 41 ρ(X) | of Lemma | 50? |     |     |     |     |     |     |
| -------------- | ---- | --- | ------- | -------- | --- | --- | --- | --- | --- | --- | --- |
−
≥ ρ(X)
Question (b): given δ > 0, does there exist η > 0 such that, for any quotient group G of
a free group F with minimal growth rate satisfying ω(G) > ω(F) η, one has necessarily
−
| an estimate | ρ(G) | < ρ(F)+δ? |     |     |     |     |     |     |     |     |     |
| ----------- | ---- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(For ω(G), see [GriH]. If the free group F above is of rank m and is considered together
√2m
with a free basis, recall that ω(F) = 2m 1, ρ(F) = 1, and ι(F) = 2m 2. The
m −
|     |     |     |     |     | −   |     |     |     |     | −   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
coefficients ρ(G) and ι(G) are of course taken with respect to the images in G of free
| generators | in F.) |     |     |     |     |     |     |     |     |     |     |
| ---------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Assume the two questions above have affirmative answers; then: (i) for a convenient
group G of Ol’shanskii, ι(G) 2 ǫ, and K = 1, and consequently (G) 10; (ii) for the
|     |     |     | ≥   | −   |     |     |     | T   | ≤   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Burnside groups B(2,n) of Theorem 61 with n large enough, one would have ω(G) 3 ǫ
≥ −
(VI.2.16 in [Ady1]), and K = 1, and consequently also B(m,n) = B(2,n) 10
|         |         |                 |       |                    |                    |     | T       |         | T       |         | ≤   |
| ------- | ------- | --------------- | ----- | ------------------ | ------------------ | --- | ------- | ------- | ------- | ------- | --- |
| for any | m 2 and | n odd           | large | enough.            |                    |     |         |         |         |         |     |
|         | ≥       |                 |       |                    |                    |     | (cid:0) | (cid:1) | (cid:0) | (cid:1) |     |
|         |         |                 |       | V. Supramenability |                    |     |         |         |         |         |     |
|         | V.1.    | Supramenability |       |                    | and subexponential |     |         | growth  |         |         |     |
63. Definition. A pseudogroup ( ,X) is supramenable if the pseudogroup ( ,A) de-
(A)
|     |     |     |     | G   |     |     |     |     |     | G   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
fined in Example 2.(iv) is amenable for any nonempty subset A of X.
In case of a pseudogroup (X), Remark 3.(vi) shows that one may read this definition
W
in two ways. More precisely, a locally finite metric space X is supramenable if, for any
| subspace | A of X, | one | has |     |     |     |     |     |     |     |     |
| -------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

34 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
(i) the metric space A is amenable, i.e. the pseudogroup (A) is amenable,
W
or equivalently
(ii) the restriction (X) of the pseudogroup (X) to A is amenable.
|     |     |     | W   | (A) |     |     | W   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Observe that supramenability ofuniformly locally finite metric spaces is invariant by quasi-
| isometry, | because |     | of Proposition |     | 38. |     |     |     |     |     |
| --------- | ------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- |
Afinitely generatedgroupissupramenableifitsoasametricspace, forthecombinatorial
distance on its Cayley graph with respect to a finite generating set (this definition of
supramenability does not depend on the choice of the generating set).
This notion, due to Rosenblatt [Ros2], carries over to not necessarily finitely generated
groups, and indeed to topological groups, but we will not use this below.
64. Definition. Let X be a locally finite metric space; for a point x X and a number
∈
r 0, we denote by βX(r) the cardinality of the closed ball of radius r around x in X. The
x
≥
| space          | X is | of  |        |     |     |        |         |     |     |     |
| -------------- | ---- | --- | ------ | --- | --- | ------ | ------- | --- | --- | --- |
| subexponential |      |     | growth | if  |     | limsup | r βX(r) | =   | 1   |     |
x
r
|     |     |     |     |     |     | →∞  | p   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
r βX(r)
| exponential |     | growth |     | if  |     | 1 < limsup |     | <   |     |     |
| ----------- | --- | ------ | --- | --- | --- | ---------- | --- | --- | --- | --- |
|             |     |        |     |     |     |            | x   |     | ∞   |     |
r
→∞
p
| superexponential |     |     | growth | if  |     | limsup | r βX(r) | =   | .   |     |
| ---------------- | --- | --- | ------ | --- | --- | ------ | ------- | --- | --- | --- |
x
|     |     |     |     |     |     | r   |     |     | ∞   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | →∞  | p   |     |     |     |
Observe7 that any of these holds for some x X if and only if it holds for all x X, and
∈ ∈
also if and only if it holds for any pair (X ,x) with X quasi-isometric to X. In particular,
|     |     |     |     |     |     | ′ ′ | ′   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
subexponential growth and exponential growth make sense for finitely generated groups,
| without | any | mention | of  | a generating |     | set. |     |     |     |     |
| ------- | --- | ------- | --- | ------------ | --- | ---- | --- | --- | --- | --- |
65. Lemma. Inside a locally finite metric space of subexponential growth, any subspace
| is also | of subexponential |     |     | growth. |     |     |     |     |     |     |
| ------- | ----------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
Proof. For a subspace Y of a space X, one may choose in the previous definition the point
x inside Y. Then the lemma follows from the obvious inequality βY(r) βX(r), for all
|     |     |     |     |     |     |     |     |     |     | x x |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≤
r 0. (cid:3)
≥
For historical perspective, let us recall that a simple argument going back to [AdVS]
shows that a finitely generated group which is of subexponential growth is amenable, and
| indeed | supramenable |     | (Theorem |     | 4.6 | in [Ros2]). |     |     |     |     |
| ------ | ------------ | --- | -------- | --- | --- | ----------- | --- | --- | --- | --- |
As a consequence, one has ι(X) = 0 for any Cayley graphX of a finitely generated group
of subexponential growth. There arefurther connections between growth andisoperimetry,
due to Varopoulos and others. More precisely, consider for example a finitely generated
group G generated by a finite set S, the corresponding growth function βG defined by
S
|     |     | βG(n) | =   | g   | G the | S-word length | of  | g is | at most | n   |
| --- | --- | ----- | --- | --- | ----- | ------------- | --- | ---- | ------- | --- |
S
|     |     |     |     | |{  | ∈ | |     |     |     |     | }|  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
7Unlike in some other places of this paper (such as Proof 36), we insist here that the distance between
| two points | of  | X is always | finite. |     |     |     |     |     |     |     |
| ---------- | --- | ----------- | ------- | --- | --- | --- | --- | --- | --- | --- |

|         |      | AMENABILITY |               |     | AND | PARADOXICAL |            |     | DECOMPOSITIONS |     |     | 35  |
| ------- | ---- | ----------- | ------------- | --- | --- | ----------- | ---------- | --- | -------------- | --- | --- | --- |
| for all | n 0, | and the     | isoperimetric |     |     | profile     | IG defined |     | by             |     |     |     |
S
≥
|     |     |     |     | IG(n) | =   | max |     | min |     | ∂F  |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
S
|     |     |     |     |     |     | m   | n F | X0, F | =m  | | | |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
|     |     |     |     |     |     | ≤   | ⊂   | |     | |   |     |     |     |
X0
for all n 1, where denotes the vertex set of the Cayley graph of G with respect to
≥
X0
S (namely = G!); then, for various classes of groups, there are quite precise estimates
relating the growth function βG and the isoperimetric profile IG; see in particular [CoSa]
|     |     |     |     | S   |     |     |     |     |     | S   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and [PiSa].
In our context, the argument of [AdVS] provides the following result.
66. Theorem. A locally finite metric space of subexponential growth is supramenable.
Proof. Let X be a locally finite metric space of subexponential growth. By the previous
lemma, it is enough to show that X is amenable; we will show that X satisfies the Følner
condition.
Consider a finite subset in the pseudogroup (X), a point x X and a number
0
|     |     |     |     | R   |     |     |     | W   |     |     | ∈   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ǫ > 0. Set
|     |     |     |     | C   | =   | max | sup | d(x,ρ(x)) |     | .   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |
−1x
|     |     |     |     |     | &ρ  |      | α(ρ) |     |     | '   |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ---- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | ∈R∪R | ∈    |     |     |     |     |     |
As
βX(r)
|     |     |     |     |     | limsup |     | r   | =   | 1   |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
x0
r
|     |     |     |     |     |     | →∞  | q   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
there exists a strictly increasing sequence of integers (r k ) such that
|     |     |     |     |     |     |     |     |     |     | k 1 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≥
|     |     |     |     |     |     | βX(r | +C)    |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ------ | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | x0   | k      |     |     |     |     |     |
|     |     |     |     |     | lim |      |        | =   | 1.  |     |     |     |
|     |     |     |     |     |     |      | β X (r | )   |     |     |     |     |
|     |     |     |     |     | k   |      | x k    |     |     |     |     |     |
|     |     |     |     |     | →∞  |      | 0      |     |     |     |     |     |
Set
|         |      | F     | =   | ball of | radius |        | r centered |     | at  | x in | X   |     |
| ------- | ---- | ----- | --- | ------- | ------ | ------ | ---------- | --- | --- | ---- | --- | --- |
|         |      |       | k   |         |        |        | k          |     |     | 0    |     |     |
| for all | k 1. |       |     |         |        |        |            |     |     |      |     |     |
|         | ≥    |       | rF  |         |        |        |            |     |     |      |     |     |
| As ∂    | F    | F     |     | for all | k      | 1, one | has        |     |     |      |     |     |
|         | k ⊂  | N C k | k   |         | ≥      |        |            |     |     |      |     |     |
R
|     |     |     |     |     |     |     | ∂ F |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k
|     |     |     |     |     |     | lim | | R   | | = | 0   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | k   | F     |     |     |     |     |     |
|     |     |     |     |     |     | →∞  | | k | |     |     |     |     |     |
so that (F ) is a “Følner sequence” (see Definition 23), and this ends the proof. (cid:3)
k
k 1
≥
The following criterium for graphs will be used in Section V.2. Recall that a metric
space X is long-range connected if there is a constant C > 0 such that every two points x
| and y | in X can | be joined |     | by a | finite | chain | of points |     |     |     |     |     |
| ----- | -------- | --------- | --- | ---- | ------ | ----- | --------- | --- | --- | --- | --- | --- |
|       |          |           |     |      | x      | = x,  | x , ...   | , x | = y |     |     |     |
|       |          |           |     |      | 0      |       | 1         | n   |     |     |     |     |
such that
|     |     |     |     |     |     | d(x | ,x ) | C   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | i   | 1 i  | ≤   |     |     |     |     |
−
| for all | i 1,...,n |     | (see | Item | 0.2-A | in  | [Gro3]). |     |     |     |     |     |
| ------- | --------- | --- | ---- | ---- | ----- | --- | -------- | --- | --- | --- | --- | --- |
2
|     | ∈ { | }   |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

36 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
67. Proposition. A connected locally finite graph is supramenable if and only if all its
| long-range | connected |     | subgraphs | are | amenable. |     |     |     |     |     |     |
| ---------- | --------- | --- | --------- | --- | --------- | --- | --- | --- | --- | --- | --- |
Proof of the non-trivial implication. Given a graph X which is not supramenable, we have
to show that there exists a long-range connected subset Z of its vertex set X0 which is not
amenable (as a metric space, for the combinatorial distance of X).
By hypothesis, there exists a subset Y of X0 and a mapping φ: Y Y such that
→
sup d(φ(y),y) C for some constant C 0, and such that φ 1(y) 2 for all y Y.
| y Y |     |     |     |     |     |     |     |     | −   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     | ≤   |     |     |     | ≥   |     |     | |   | | ≥ | ∈   |
Set Z∈ = (Y), and let (Z ) be an enu meration of the con n ected c omponents o f Z.
|     | C   |     |     | i i I |     |     |     |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
N
For all i I, set Y = Y Z . ∈As φ is a C-bounded perturbation of the identity, one has
|     |     | i   |     | i   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1(Y | ∈   |     | ∩   |     | 1(Y |     |     |     |     |     |     |
φ ) Z , and it follows that φ ) Y , for all i I. Hence Y is paradoxical for
| − i    | ⊂ i |     |     |     | −   | i ⊂ | i   | ∈   |     | i   |         |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
| each i | I.  |     |     |     |     |     |     |     |     |     | (cid:3) |
∈
|     |     |     |     | V.2. | Examples |     | with | trees |     |     |     |
| --- | --- | --- | --- | ---- | -------- | --- | ---- | ----- | --- | --- | --- |
Let denote the free semigroup on two generators. From the natural word length, one
2
S
defines on a metric making it a uniformly locally finite metric space which is of expo-
2
S
nential growth, and indeed paradoxical. Thus, any finitely generated group containing a
subsemigroup isomorphic to has a paradoxical subspace (the group being viewed as a
2
S
| metric space), |     | and consequently |     | is  | not | supramenable. |     |     |     |     |     |
| -------------- | --- | ---------------- | --- | --- | --- | ------------- | --- | --- | --- | --- | --- |
68. Question. Does there exist a finitely generated group which is amenable, not supra-
| menable, | and | without | subsemigroup |     | isomorphic |     | to  | ?   |     |     |     |
| -------- | --- | ------- | ------------ | --- | ---------- | --- | --- | --- | --- | --- | --- |
2
S
ThisquestionisduetoRosenblatt, whoconjecturedtheanswertobenegative(see[Ros2],
just after Theorem 4.6 and after Corollary 4.20); he also observed the following alternative
for a finitely generated solvable group: either the group has a nilpotent subgroup of finite
index, and then the group is supramenable, or the group contains as a subsemigroup,
2
S
and then the group is not supramenable (Theorems 4.7 and 4.12 in [Ros2]).
However, Question 68 has been answered positively by the second author as follows.
69. Examples [Gri4]. For each prime p, there exist uncountably many finitely generated
| p-groups       | which | are     |     |     |     |     |     |     |     |     |     |
| -------------- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| of exponential |       | growth, |     |     |     |     |     |     |     |     |     |
•
| without | any | subsemigroup |     | isomorphic |     | to  | ,   |     |     |     |     |
| ------- | --- | ------------ | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
2
| •   |     |     |     |     |     |     | S   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
amenable,
•
| not | supramenable. |     |     |     |     |     |     |     |     |     |     |
| --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
•
products8
On the proof. This involves wreath G = C p H, where C p denotes a cyclic
≀
group of order p and where H is one of the p-groups of intermediate growth constructed
| in [Gri2, | Gri3]. |     |     |     |     |     |     |     |     |     |     |
| --------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ToshowthatGisnotsupramenable, theideaistoconstructaparadoxicalbinarysubtree
in an appropriate Cayley graph of G. As a torsion group, G does not contain . The two
|              |     |                      |     |     |     |     |     |     |     | S 2 |         |
| ------------ | --- | -------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
| other claims |     | are straightforward. |     |     |     |     |     |     |     |     | (cid:3) |
8In the English translation of [Gri4], the Russian word for “wreath product” has been incorrectly
| translated | as “amalgamatedproduct”! |     |     |     |     |     |     |     |     |     |     |
| ---------- | ------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

|     |     |     | AMENABILITY |     | AND | PARADOXICAL |     | DECOMPOSITIONS |     |     | 37  |
| --- | --- | --- | ----------- | --- | --- | ----------- | --- | -------------- | --- | --- | --- |
70. Question. Does there exist a finitely generated group which is supramenable and of
| exponential | growth |     | ?   |     |     |     |     |     |     |     |     |
| ----------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
This question, formulated as Item 12.9.a and Problem C.12 of [Wag], is still open.
Oneway tomake thequestion moreprecise is recorded asProblem16.11inthe Kourovka
Notebook [Kou]: does there exist a finitely generated semigroup S with cancellation having
subexponential growth and such that the group of left quotients G = S 1S has exponential
−
growth? (The group of quotients would exist, because the so-called “Ore condition” holds;
see for example Sections 1.10 and 12.4 in [ClPr].) The point is that such a semigroup of
subexponential growth is supramenable and that a group of quotients of a supramenable
| semigroup | is         | a supramenable |                 | group. |               |     |     |     |     |     |     |
| --------- | ---------- | -------------- | --------------- | ------ | ------------- | --- | --- | --- | --- | --- | --- |
| Here      | is however | a              | straightforward |        | construction. |     |     |     |     |     |     |
71. Example. There exists a locally finite metric space which is of superexponential
| growth | and which | is  | supramenable. |     |     |     |     |     |     |     |     |
| ------ | --------- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. Consider a sequence (d ) of integers 2 and a sequence (h ) of integers 1.
|     |     |     |     | k       | k 0 |     |     |     |     | k k 1     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --------- | --- |
|     |     |     |     | which≥a |     |     | ≥   |     |     | of≥degree | ≥   |
Let X be a rooted tree in vertex at distance n of the root is
k
|     |     |     |     |     | d   |     | if  | n = | h   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | k   |     |     |     | j   |     |     |

j=1
|     |     |     |     |    |     |     |     | X   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

|     |     |     |     |    | 2   |     | otherwise |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |
(given the two sequences, this completely defines the tree up to isomorphism).

If liminf h = , a long-range connected subspace Y of the vertex set of X cannot
k k
|     | →∞  |     | ∞   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
satisfy the Gromov condition (compare with Proposition 35 above, i.e. with Corollary 4.2
of [DeSS]). It follows from Proposition 67 that X is supramenable.
Now the growth sequence of X with respect to the root, say x , satisfies
0
|     |     |     |         |     |     | k   |     |     | k   |     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | βX(n+1) |     |     | d   | for | n   | =   | h , |     |
|     |     |     | x0      |     |     | j   |     |     |     | j   |     |
≥
|     |     |     |     |     |     | j=0 |     |     | j=1 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | Y   |     |     | X   |     |     |
so that, if the sequence (d ) is increasing rapidly enough, one has
k k 0
≥
|     |     |     |     |     | limsup | m   | βX(m) | =   |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | ----- | --- | --- | --- | --- |
x0
|     |     |     |     |     | m   |     |     | ∞   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
→∞
q
j
and X is of superexponential growth. For example, if d = h !, then
|     |     |     |     |     |         |     |     | j    |          | i=1 i    |     |
| --- | --- | --- | --- | --- | ------- | --- | --- | ---- | -------- | -------- | --- |
|     |     |     |     |     |         |     |     |      | (cid:16) | (cid:17) |     |
|     |     |     |     |     | βX(n+1) |     | d   | = n! | P        |          |     |
|     |     |     |     |     | x0      |     | k   |      |          |          |     |
≥
whenever n = k h , and this implies limsup βX(m) = by Stirling’s formula.
|     |     |     | j   |     |     |     |     | m   |     |     |         |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
|     |     | j=1 |     |     |     |     | m   | x0  |     | ∞   |         |
|     |     |     |     |     |     |     | →∞  |     |     |     | (cid:3) |
|     |     | P   |     |     |     |     |     | p   |     |     |         |
72. Variation on the previous example. There exists a graph of bounded degree which
| is of exponential |     | growth | and | which | is  | supramenable. |     |     |     |     |     |
| ----------------- | --- | ------ | --- | ----- | --- | ------------- | --- | --- | --- | --- | --- |

38 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
Proof. Consider a rooted tree X in which a vertex at distance n of the root is of degree
| 2 if (k | 1)k | n < | k2 for | some | k   | 1,  |     |     |     |     |
| ------- | --- | --- | ------ | ---- | --- | --- | --- | --- | --- | --- |
|         | −   | ≤   |        |      | ≥   |     |     |     |     |     |
k2
| 3 if       | n <      | k(k +1) | for  | some    | k       | 1.     |                |     |         |     |
| ---------- | -------- | ------- | ---- | ------- | ------- | ------ | -------------- | --- | ------- | --- |
|            | ≤        |         |      |         | ≥       |        |                |     |         |     |
| The growth | function |         | of X | with    | respect | to the | root satisfies |     |         |     |
|            |          |         |      | k(k +1) | βX      |        |                |     | k(k +1) |     |
|            |          |         |      | 2 2     |         | k(k    | +1)            | 3   | 2       |     |
|            |          |         |      |         | ≤       |        |                | ≤   |         |     |
for all k 1, so that X is clearly of exponential (cid:0) growth. (cid:1) Example 48 implies that X is
≥
supramenable. (cid:3)
73. Question. Let G and H be two finitely generated groups which are supramenable; is
| the product | G   | H supramenable |     |     | ?   |     |     |     |     |     |
| ----------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
×
This question appears in [Ros2] (just before Proposition 4.21), and the answer is still
unknown. Here is however an example, for which we are grateful to Laurent Bartholdi.
74. Example. There exist two supramenable locally finite metric spaces X,Y such that
the direct product X Y is not supramenable, for the metric defined by
×
|     |     |     | d (x | ,y  | ),(x ,y | ) = | d (x | ,x )+d | (y  | ,y ). |
| --- | --- | --- | ---- | --- | ------- | --- | ---- | ------ | --- | ----- |
|     |     |     | X Y  | 1 1 | 2       | 2   | X    | 1 2    | Y 1 | 2     |
×
|     |     |     | (cid:0) |     |     | (cid:1) |     |     |     |     |
| --- | --- | --- | ------- | --- | --- | ------- | --- | --- | --- | --- |
Proof. Let (h ) be a strictly increasing sequence of integers 1. Let X be a rooted
k k 1
≥
| tree in which | a   | v≥ertex | at distance |       | n of | the root | is of | degree |      |      |
| ------------- | --- | ------- | ----------- | ----- | ---- | -------- | ----- | ------ | ---- | ---- |
|               |     |         |             | 2k    |      |          | 2k+1  |        |      |      |
|               |     | 3       | if          |       | h    | n <      | h     | for    | some | k 0, |
|               |     |         |             |       | j    |          | j     |        |      |      |
|               |     |        |             |       | ≤    |          |       |        |      | ≥    |
|               |     |        |             | X j=0 |      |          | X j=1 |        |      |      |

|     |     | 2  | otherwise |     |     |     |     |     |     |     |
| --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
2k 
(with h = 0  for k = 0). And let Y be a rooted tree in which a vertex at distance n
j=0 j
| of the root | is of | degree |     |     |     |     |     |     |     |     |
| ----------- | ----- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
P
|     |     |     |     | 2k+1 |     |     | 2k+2 |     |          |      |
| --- | --- | --- | --- | ---- | --- | --- | ---- | --- | -------- | ---- |
|     |     | 3   | if  |      | h   | n < | h    |     | for some | k 0, |
|     |     |     |     |      | j ≤ |     | j    |     |          | ≥    |

|     |     |     |     | j=1 |     |     | j=1 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |    |     | X   |     |     | X   |     |     |     |
 2
otherwise.
Observe that both  X and Y are supramenable, because each of their infinite connected

subgraphs has arbitrarily large hanging chains. Observe also that, for each integer n, there
is either in X or in Y a vertex of degree 3 at distance n of the relevant root. It follows that
the product of the two metric spaces defined by X and Y, for the distance d defined
X Y
× (cid:3)
above, contains a paradoxical tree. Consequently, X Y is not supramenable.
×
75. Paradoxical subtrees in paradoxical graphs. It is known that a paradoxical
graph contains a paradoxical tree [BeSc]. It is unknown whether a connected paradoxical
graph necessarily contains a paradoxical tree which is spanning, i.e. which contains all
vertices of the original graph (this is Problem 2 in Section 4 of [DeSS]).

|     |     | AMENABILITY |     | AND | PARADOXICAL | DECOMPOSITIONS | 39  |
| --- | --- | ----------- | --- | --- | ----------- | -------------- | --- |
However, Benjamini and Schramm have shown that, if X is a paradoxical graph with
ι(X) n for some integer n 2, then X has a spanning forest of which every connected
| ≥   |     |     |     | ≥   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
component is a tree with one vertex of degree n 1 and all other vertices of degree n+1.
−
| This implies |     | that X has | a paradoxical |     | spanning tree. |     |     |
| ------------ | --- | ---------- | ------------- | --- | -------------- | --- | --- |
76. A question of V. Trofimov. This appears as Problem 12.87 in the Kourovka
Notebook [Kou]. Let X be a connected undirected graph without loops and multiple edges
and suppose that its automorphism group Aut(X) acts transitively on the vertices. Is it
| true that | one        | of the following |          | holds? |            |     |     |
| --------- | ---------- | ---------------- | -------- | ------ | ---------- | --- | --- |
| (i) the   | stabilizer | of               | a vertex | of X   | is finite, |     |     |
(ii)theactionofAut(X)onthevertices ofX admitsanon-trivial imprimitivity system σ
with finite blocks for which the stabilizer of a vertex of the factor-graph X/σ in Aut(X/σ)
is finite,
(iii) there exists a natural number n such that the graph, obtained from X by adding
edges connecting distinct vertices the distance between which in X is at most n, contains
| a tree | all of whose | vertices |     | have valence | 3.  |     |     |
| ------ | ------------ | -------- | --- | ------------ | --- | --- | --- |
If the answer to this question was positive, this would imply that a graph of subexpo-
nential growth having a transitive group of automorphisms is essentially a Cayley graph
of a group.
References
[AdVS] G.M.Adel’son-Vel’skiiandYu.A.Sreider,TheBanach meanongroups,UspehiMat.Nauk.(N.S.)
| 12  | (1957) | no. 6(78), | 131–136. |     |     |     |     |
| --- | ------ | ---------- | -------- | --- | --- | --- | --- |
95,
[Ady1] S.I. Adyan, The Burnside problem and identites in groups, Springer, Ergebnisse der Math.
| 1979 | [Russian | original: | Nauka, | 1975]. |     |     |     |
| ---- | -------- | --------- | ------ | ------ | --- | --- | --- |
[Ady2] S.I. Adyan, Random walks on free periodic groups, Math. USSR Izvestiya 21:3 (1983), 425-434
[Russian original: Izv. Akad. Nauk SSSR Ser. Mat. 46 (1982), no. 6, 1139–1149,1343].
[Ahl] L. Ahlfors, Zur Theorie der U¨berlagerungsfl¨achen, Acta Math. 65 (1935), 157-194.
33
[AkWa] C.A. Akemann and M.E. Walter, Unbounded negative definite functions, Canadian J. Math.
| (1981), | 862-871. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
[AnaR] C. Anantharaman-Delaroche and J. Renault, Amenable groupoids, With a foreword by Georges
Skandalis and Appendix B by E. Germain.Monographiede L’EnseignementMath´ematique 36,2000.
[Anc] A. Ancona, Th´eorie du potentiel sur les graphes et les vari´et´es in “E´cole d’´et´e de probabilit´es de
1427
Saint-Flour XVIII - 1988”, Springer Lecture Notes in Math. (1990), 4–112.
[Ano] D.V. Anosov, On the contribution of N.N. Bogolyubov to the theory of dynamical systems, Russian
49:5
| Math. | Surveys |     | (1994), | 5–20. |     |     |     |
| ----- | ------- | --- | ------- | ----- | --- | --- | --- |
[BeHa] E.B´edosetP.delaHarpe,Moyennabilit´e int´erieuredes groupes: d´efinitions etexemples,Enseign.
| Math. | 32  | (1986), 139–157. |     |     |     |     |     |
| ----- | --- | ---------------- | --- | --- | --- | --- | --- |
100
[Bekk] M.E.B. Bekka, Amenable unitary representations of locally compact groups, Invent. Math.
| (1990), | 383–401. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
[BekCV] M.E.B. Bekka, P.A. Cherix and A. Valette, Proper affine isometric actions of amenable groups,
in“Novikovconjectures,index theoremsandrigidity,vol2”,S.C.Ferry,A.RanickiandJ.Rosenberg
Eds, London Math. Soc. Lecture Note Series 227, Cambridge Univ. Press, 1995.
R.
[Bekl] L.A. Beklaryan, On the classification of groups of orientation-preserving homeomorphisms of I.
Invariant measures. II. Projectively-invariant measures, Math. USSR Sbornik 187 (1996), 335–364
and 469–494.

40 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
[BeSc] I. Benjamini and O.Schramm, Every graph with a positive Cheeger constant contains a tree with a
7
| positive Cheeger | constant, | GAFA, Geom. | Funct. | Anal. (1997), | 403–419. |
| ---------------- | --------- | ----------- | ------ | ------------- | -------- |
[BiMS] N.L. Biggs, B. Mohar and J. Shawe-Taylor, The spectral radius of infinite graphs, Bull. London
| Math. Soc. | 20 (1988), 116–120. |     |     |     |     |
| ---------- | ------------------- | --- | --- | --- | --- |
[BlW1] J.BlockandS.Weinberger,Aperiodic tilings, positive scalar curvature, and amenability of spaces,
| J. of the | Amer. Math. | Soc. 5 (1992), | 907–918. |     |     |
| --------- | ----------- | -------------- | -------- | --- | --- |
[BlW2] J. Block and S. Weinberger, Large scale homology theories and geometry, in “Geometric topology,
StudiesinAdvancedMathematics,Volume 2,Part1”,W.H.KazezEd.,AmericanMath.Soc.(1997),
522–569.
[Bogl] N.N. Bogolyubov, On some ergodic properties of continuous transformation groups, Nauch. Zap.
Kiev Univ. Phys.-Mat. Sb. 4:3 (1939), 45–53 (see also N.N. Bogolyubov, Seclected works, vol 1,
| Naukova | Dumka, Kiev | 1969. pp. 561–569). |     |     |     |
| ------- | ----------- | ------------------- | --- | --- | --- |
[Bogp] O.V.Bogopolski,Infinitecommensurablehyperbolic groups arebi-Lipschitz equivalent,Algebraand
| Logic, 36, | no. 3 (1997), | 155–163. |     |     |     |
| ---------- | ------------- | -------- | --- | --- | --- |
63,
[Bol] B. Bollob´as, Graph theory, an introductory course, Springer, Graduate Texts in Mathematics
1979.
[Bow] B.H. Bowditch, Continuously many quasiisometry classes of 2-generator groups, Comment. Math.
73
| Helv. | (1998) 232–236. |     |     |     |     |
| ----- | --------------- | --- | --- | --- | --- |
[Bro] R. Brooks, The fundamental group and the spectrum of the Laplacian, Comment. Math. Helv. 56
| (1981), 581–598. |     |     |     |     |     |
| ---------------- | --- | --- | --- | --- | --- |
[BrGe] K.S.BrownandR.Geoghegan,An infinite-dimensional torsion-free FP group,Invent.Math. 77
∞
| (1984), 367–381. |     |     |     |     |     |
| ---------------- | --- | --- | --- | --- | --- |
15
[Bus] P. Buser, A note on the isoperimetric constant, Ann. Sci. Ecole Norm. Sup. (1982), 213–230.
[CaFP] J.W. Cannon, W.J. Floyd and W.R. Parry, Introductory notes on Richard Thompson’s groups,
42
| Enseign. | Math. (1996), | 215–256. |     |     |     |
| -------- | ------------- | -------- | --- | --- | --- |
[Cha] C. Champetier, L’espace des groupes de type fini, Topology 39 (2000), 657-680.
[Che] J. Cheeger, A lower bound for the smallest eigenvalue of the Laplacian, in “Problems in Analysis”,
| R.C. Gunning | Ed., Princeton | Univ. Press | (1970), | 195–199. |     |
| ------------ | -------------- | ----------- | ------- | -------- | --- |
[ChGr] J. Cheeger and M. Gromov, L2-cohomology and group cohomology, Topology 25 (1986), 189–215.
24
[Cho] C. Chou, Elementary amenable groups, Illinois J. Math. (1980), 396–407.
[ClPr] A.H.CliffordandG.B.Preston,Thealgebraictheoryofsemigroups,VolumesIandII,Mathematical
| Surveys | 7, Amer. Math. | Soc. 1961 and | 1967. |     |     |
| ------- | -------------- | ------------- | ----- | --- | --- |
[Co1] A. Connes, On the classification of von Neumann algebras and their automorphisms, Symposia
| Math. 20         | (1976), 435–478. |           |          |              |     |
| ---------------- | ---------------- | --------- | -------- | ------------ | --- |
| [Co2] A. Connes, | Noncommutative   | geometry, | Academic | Press, 1994. |     |
[CoFW] A. Connes, J. Feldman and B. Weiss, An amenable equivalence relation is generated by a single
| transformation, | Ergod. | Th. & Dynam. | Sys. 1 (1981), | 431–450. |     |
| --------------- | ------ | ------------ | -------------- | -------- | --- |
37
[CoWe] A. Connes and B. Weiss, Property T and asymptotically invariant sequences, Israel J. Math.
| (1980), 209–210. |     |     |     |     |     |
| ---------------- | --- | --- | --- | --- | --- |
[CoSa] T. Coulhon and L. Saloff-Coste, Isop´erim´etrie pour les groupes et les vari´et´es, Revista Mat.
9
| Iberoamericana | (1993), | 293–314. |     |     |     |
| -------------- | ------- | -------- | --- | --- | --- |
[Cun] J.Cuntz,K-theoreticamenabilityfordiscretegroups,J.fu¨rreineangew.Math.344(1983),180–195.
[CowH] M. Cowling and U. Haagerup, Completely bounded multipliers of the Fourier algebra of a simple
| Lie group | of real rank one, | Invent. Math. | 96 (1989), | 507–549. |     |
| --------- | ----------------- | ------------- | ---------- | -------- | --- |
[Day1] M.M. Day, Amenable semigroups , Illinois J. Math. 1 (1957), 509–544.
5
[Day2] M.M. Day, Fixed-point theorems for compact convex sets, Illinois J. Math. (1961), 585–590.
[Day3] M.M. Day, Convolutions, means, and spectra, Illinois J. Math. 8 (1964), 100–111.
30
[DeSS] W.A. Deuber, M.SimonovitzandV.T. So´s,A note on paradoxical metric spaces, Studia Math.
| (1995), 7–23. |     |     |     |     |     |
| ------------- | --- | --- | --- | --- | --- |

|     |     | AMENABILITY |     |     | AND PARADOXICAL | DECOMPOSITIONS |     | 41  |
| --- | --- | ----------- | --- | --- | --------------- | -------------- | --- | --- |
[Dod] J. Dodziuk, Difference equations, isoperimetric inequality, and transience of certain random walks,
284
| Trans. Amer. |     | Math. | Soc. | (1984), | 787–794. |     |     |     |
| ------------ | --- | ----- | ---- | ------- | -------- | --- | --- | --- |
[DoKa] J. Dodziuk and L. Karp, Spectra and function theory for combinatorial Laplacians, Contemp.
| Math. 73 | (1988), | 25–40. |     |     |     |     |     |     |
| -------- | ------- | ------ | --- | --- | --- | --- | --- | --- |
[DoKe] J. Dodziuk and W.S. Kendall, Combinatorial Laplacians and isoperimetric inequality, in “From
local times to global geometry, control and physics”, K.D. Elworthy Ed., Pitman Research Notes in
150
| Math. Series |     | (1986), | 68–74. |     |     |     |     |     |
| ------------ | --- | ------- | ------ | --- | --- | --- | --- | --- |
[DouF] R. Dougherty and M. Foreman, Banach-Tarski decompositions using sets with the property of
| Baire, J. | Amer. | Math. | Soc. | 7 (1994), | 75–124. |     |     |     |
| --------- | ----- | ----- | ---- | --------- | ------- | --- | --- | --- |
Comment.Math.Helv.67(1992),383–393.
| [Eck] B.Eckmann,Amenable |     |     | groups | and | Euler characteristic, |     |     |     |
| ------------------------ | --- | --- | ------ | --- | --------------------- | --- | --- | --- |
[Eff] E.G. Effros, Property Γ and Inner Amenability, Proc. Amer. Math. Soc. 47 (1975), 483–486.
[Ele1] G.Elek,TheK-theoryofGromov’stranslationalgebrasandtheamenabilityofdiscretegroups,Proc.
125
| Amer. Math. | Soc. |     | (1997), | no. | 9, 2551–2553. |     |     |     |
| ----------- | ---- | --- | ------- | --- | ------------- | --- | --- | --- |
[Ele2] G. Elek, Amenability, ℓ -homologies and translation invariant functionals, J. Austral. Math. Soc.
p
| Ser. A 65 | (1998), | no. | 1, 111–119. |     |     |     |     |     |
| --------- | ------- | --- | ----------- | --- | --- | --- | --- | --- |
[Eym1] P. Eymard, Moyennes invariantes et repr´esentations unitaires, Springer Lecture Notes in Math.
300,
1972.
497
[Eym2] P.Eymard,Initiation `a la th´eorie des groupes moyennables, SpringerLecture Notes inMath.
| (1975), | 89–107. |     |     |     |     |     |     |     |
| ------- | ------- | --- | --- | --- | --- | --- | --- | --- |
3
[Fol] E. Følner, On groups with full Banach mean value, Math. Scand. (1955), 243–254.
[Ger] P.Gerl,Randomwalksongraphswithastrongisoperimetricinequality,J.Theoret.Probab.1(1988),
171–187.
29
[GiH1] T.GiordanoandP.de laHarpe, Groupes de tresses et moyennabilit´e int´erieure,Arkivf¨orMat.
| (1991), | 63–72. |     |     |     |     |     |     |     |
| ------- | ------ | --- | --- | --- | --- | --- | --- | --- |
[GiH2] T.GiordanoandP.delaHarpe,Moyennabilit´e des groupes d´enombrables et actions sur les espaces
de Cantor, C. R. Acad. Sci. Paris S´er. I Math. 324 (1997), no. 11, 1255–1258.
[Gre1] F.P. Greenleaf, Invariant means on topological groups and their applications, Van Nostrand, 1969.
4
[Gre2] F.P. Greenleaf, Amenable actions of locally compact groups, J. Functional Analysis (1969), 295–
315.
[Gri1] R.I. Grigorchuk, Symmetrical random walks on discrete groups, in “Multicomponent random sys-
tems”, R.L. Dobrushin, Ya. G. Sinai and D. Griffeath Eds, Advances in Probability and Related
| Topics 6 | (Dekker | 1980), | 285–325. |     |     |     |     |     |
| -------- | ------- | ------ | -------- | --- | --- | --- | --- | --- |
[Gri2] R.I. Grigorchuk,The growth degrees of finitely generated groups and the theory of invariant means,
Math. USSR Izv. 25 (1985), 259–300 [Russian original: Izv. Akad. Nauk. SSSR Ser. Mat. 48 (1984),
| no. 5, pp. | 939–985]. |     |     |     |     |     |     |     |
| ---------- | --------- | --- | --- | --- | --- | --- | --- | --- |
[Gri3] R.I. Grigorchuk, Degrees of growth of p-groups and torsion–free groups, Math. USSR Sbornik 54
(1986), 185–205[Russian original: Mat. Sb. (N.S.) 126(168)(1985), no. 2, pp. 194–214,286].
[Gri4] R.I.Grigorchuk,supramenability and the problem of occurence of free semigroups,FunctionalAnal-
| ysis and | its Applications |     | 21:1 | (1987), | 64–66 [Russian | original: | pp. 74–75]. |     |
| -------- | ---------------- | --- | ---- | ------- | -------------- | --------- | ----------- | --- |
[Gri5] R.I.Grigorchuk,Topological andmetrictypes ofsurfaces thatregularlycover aclosedsurface,Math.
|     |     | 34:3 |     |     |     |     | 53  |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- |
USSR Izvestiya (1990), 517–553[Russian original: Izv. Akad. Nauk SSSR Ser. Mat. (1989),
| no. 3, pp. | 498–536,671]. |     |     |     |     |     |     |     |
| ---------- | ------------- | --- | --- | --- | --- | --- | --- | --- |
[Gri6] R.I. Grigorchuk, On a problem of Day on nonelementary amenable groups in the class of finitely
presented groups, Math. Notes 60:5 (1996), 580–582 [Russian original: pp. 774–775].
[Gri7] R.I. Grigorchuk, An example of a finitely presented amenable group which does not belong to the
189,
| class EG, | Mat. | Sb. | (1998), | no. | 1, 79-100. |     |     |     |
| --------- | ---- | --- | ------- | --- | ---------- | --- | --- | --- |
[GriH] R.I.GrigorchukandP.de la Harpe, On problems related to growth, entropy and spectrum in group
3
| theory, | J. Dynamical |     | and Control |     | Systems (1997), | 51–89. |     |     |
| ------- | ------------ | --- | ----------- | --- | --------------- | ------ | --- | --- |
[GrLP] M. Gromov, J. Lafontaine and P. Pansu, Structures m´etriques pour les vari´et´es riemanniennes,
| Cedic / | F. Nathan, | 1981. |     |     |     |     |     |     |
| ------- | ---------- | ----- | --- | --- | --- | --- | --- | --- |

42 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
[Gro1] M. Gromov, Volume and bounded cohomology, Publ. IHE´S 56 (1982), 1–99.
[Gro2] M. Gromov, Hyperbolic groups, in “Essays in Group Theory”, S.M. Gerstern Ed., M.S.R.I. Publ.
| 8, Springer | (1987), | 75–263. |     |     |     |
| ----------- | ------- | ------- | --- | --- | --- |
[Gro3] M. Gromov, Asymptotic invariants of infinite groups, Volume 2 of “Geometric group theory”, Ed.
182,
G.A. Niblo and M.A. Roller, London Math. Soc. Lecture Note Series 1993.
[Har1] P. de la Harpe, Moyennabilit´e de quelques groupes topologiques de dimension infinie, C. R. Acad.
277
| Sci. Paris | S´er. A-B |     | (1973), A1037–A1040. |     |     |
| ---------- | --------- | --- | -------------------- | --- | --- |
[Har2] P. de la Harpe, Moyennabilit´e du groupe unitaire et propri´et´e P de Schwartz des alg`ebres de von
Neumann, in “Alg`ebres d’op´erateurs (S´em., Les Plans-sur-Bex, 1978)”, Springer Lecture Notes in
725
| Math. | (1979), | 220–227. |     |     |     |
| ----- | ------- | -------- | --- | --- | --- |
[Har3] P. de la Harpe, Classical groups and classical Lie algebras of operators, in “Operator algebras and
38 - 1
applications”, Proc. Sympos. Pure Math., Amer. Math. Soc. (1982), 477–513.
29
[Har4] P. de la Harpe, Free groups in linear groups, Enseign. Math. (1983), 129–144.
[HS1] P. de la Harpe and G. Skandalis, Un r´esultat de Tarski sur les actions moyennables de groupes et
32
| les partitions | paradoxales, |     | Enseign. | Math. | (1986), 121–138. |
| -------------- | ------------ | --- | -------- | ----- | ---------------- |
[HS2] P. de la Harpe and G. Skandalis, Les r´eseaux dans les groupes semi-simples ne sont pas
40
| int´erieurement | moyennables, |     | Enseign. | Math. | (1994), 291–311. |
| --------------- | ------------ | --- | -------- | ----- | ---------------- |
8
[Harr] T.E. Harris, Transient Markov chains with stationary measures, Proc. Amer. Math. Soc. (1957),
937–942.
[Hay] W.K. Hayman, Meromorphic functions, Oxford University Press, 1964.
[Hel] A. Ya. Helemskii, The homology of Banach and topological algebras, Kluwer Academic Publishers,
| 1989 [Russian | original: |     | Moscow University |     | Press, 1986]. |
| ------------- | --------- | --- | ----------------- | --- | ------------- |
50
[Iwa] K. Iwasawa, On some types of topological groups, Annals of Math. (1949), 507–557.
[Joh] B.E. Johnson, Cohomology in Banach algebras, Mem. Amer. Math. Soc. 127, 1972.
325
[Jol] P. Jolissaint, Moyennabilit´e int´erieure du groupe F de Thompson, C.R Acad. Sci. Paris S´er. I
| (1997), no. | 1, 61–64. |     |     |     |     |
| ----------- | --------- | --- | --- | --- | --- |
[Kai1] V. Kaimanovich, Dirichlet norms, capacities and generalized isoperimetric inequalities for Markov
1
| operators, | Potential | Analysis | (1992), | 61–82. |     |
| ---------- | --------- | -------- | ------- | ------ | --- |
[Kai2] V. Kaimanovich, Equivalence relations with amenable leaves need not be amenable, in “Topology,
202
ergodic theory, real algebraic geometry”,Amer. Math. Soc. Transl. Ser. 2, (2001) 151–166.
[Kai3] V.Kaimanovich,Amenability, hyperfiniteness, andisoperimetric inequalities,C.R.Acad.Sci.Paris
| S. I Math. | 325 | (1997), | no. 9, 999–1004. |     |     |
| ---------- | --- | ------- | ---------------- | --- | --- |
[Kan1] M. Kanai, Rough isometries and the parabolicity of Riemannian manifolds, J. Math. Soc. Japan
| 38 (1986), | 227–238. |     |     |     |     |
| ---------- | -------- | --- | --- | --- | --- |
[Kan2] M.Kanai,Analyticinequalities, androughisometries betweennon-compactRiemannianmanifolds,
in “Curvature and topology of Riemannian manifolds - Proceedings, Katata 1985”,Springer Lecture
| Notes in | Math. | 1201 (1986), | 122–137. |     |     |
| -------- | ----- | ------------ | -------- | --- | --- |
[KaWe] Y. Katznelson and B. Weiss, The classification of non-singular actions, revisited, Ergod. Th. &
| Dynam. Sys. | 11  | (1991), | 333–348. |     |     |
| ----------- | --- | ------- | -------- | --- | --- |
[Kaz] D. Kazhdan, Connection of the dual space of a group with the structure of its closed subgroups,
1
Funct. Anal. and its Appl. (1967), 63–65 [Russian original: Funkcional. Anal. i Priloˇzen. 1 (1967)
71–74].
| [Kel] J.L. Kelley, | General | topology, | Van | Nostrand, | 1955. |
| ------------------ | ------- | --------- | --- | --------- | ----- |
[Kes1] H. Kesten, Symmetric random walks on groups, Trans. Amer. Math. Soc. 92 (1959), 336–354.
[Kes2] H. Kesten, Full Banach mean values on countable groups, Math. Scand. 7 (1959), 146–156.
[KoNo] S. Kobayashiand K. Nomizu, Foundations of differential geometry, Volume I, Interscience, 1963.
[Kou] V.D. Mazurov and E.I. Khukhro (Editors), Unsolved problems in group theory - The Kourovka
notebook, thirteenth augmented edition, RussianAcademy ofSciences,Siberian Division,Novosibirsk,
1995.

|     |     | AMENABILITY |     | AND | PARADOXICAL | DECOMPOSITIONS | 43  |
| --- | --- | ----------- | --- | --- | ----------- | -------------- | --- |
[KPR] A. Kumjian, D. Pask and I. Raeburn, Cuntz-Krieger algebras of directed graphs, Pacific journal of
184
| mathematics |     | (1998), | no. | 1, 161–174. |     |     |     |
| ----------- | --- | ------- | --- | ----------- | --- | --- | --- |
[KPRR] A.Kumjian,D.Pask,I.RaeburnandJ.Renault,Graphs, groupoids, and Cuntz-Krieger algebras,
| J. Functional |     | Analysis | 144 | (1997), 505–541. |     |     |     |
| ------------- | --- | -------- | --- | ---------------- | --- | --- | --- |
[Lacz] M.Laczkovich,Equidecomposability and discrepancy; asolution of Tarski’s circle squaring problem,
| J. reine | angew. | Math. | (Crelle’s | Journal) | 404 (1990), | 17–117. |     |
| -------- | ------ | ----- | --------- | -------- | ----------- | ------- | --- |
42
[Lot] J. Lott, The zero-in-the-spectrum question, Enseign. Math. (1996), 341–376.
[Lub] A. Lubotzky, Discrete groups, expanding graphs and invariant measures, Birkh¨auser, 1994.
[McM1] C. McMullen, Amenability, Poincar´e series and quasiconformal maps, Invent. Math. 97 (1989),
95–127.
[McM2] C. McMullen, Riemann surfaces and the geometrization of 3-manifolds, Bull. Amer. Math. Soc.
27
| (N.S.) | (1992), | 207–216. |     |     |     |     |     |
| ------ | ------- | -------- | --- | --- | --- | --- | --- |
[MaMT] S. Markvorsen,S. McGuiness and C. Thomassen, Transient random walks on graphs and metric
spaces with applications to hyperbolic surfaces, Proc. London Math. Soc. (3) 64 (1992), 1–20.
| [Mir] L. Mirsky, | Transversal |     | theory, | Academic | Press, | 1971. |     |
| ---------------- | ----------- | --- | ------- | -------- | ------ | ----- | --- |
[Moh] B.Mohar,Isoperimetric inequalities, growth, and thespectrum of graphs,LinearAlgebraAppl.103
| (1988), | 119–131. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
34
[Moo] C.C. Moore, Amenable subgroups of semisimple groups and proximal flows, Israel J. Math.
| (1979), | 121–138. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
15
[Nam] I. Namioka, Følner’s condition for amenable semi-groups, Math. Scand. (1964), 18–28.
[Nas] C.St.J.A.Nash-Williams, Marriage in denumerable societies, J.CombinatorialTheoryA19(1975),
335–366.
[Nek1] V.Nekrashevych,Onequivalence ofnets in hyperbolic spaces,Dopov.Nats.Akad.NaukUkr.,Mat.
| Prirodozn.Tekh. |     | Nauki | (1997), | no. 11, | 18–21. |     |     |
| --------------- | --- | ----- | ------- | ------- | ------ | --- | --- |
[Nek2] V.Nekrashevych,Quasi-isometrichyperbolicgroupsarebi-Lipschitz equivalent,Dopov.Nats.Akad.
| Nauk Ukr.,         | Mat. | Prirodozn. |     | Tekh. Nauki | (1998),         | no. 1, 32–35. |     |
| ------------------ | ---- | ---------- | --- | ----------- | --------------- | ------------- | --- |
| [NeuH] H. Neumann, |      | Varieties  |     | of groups,  | Springer, 1967. |               |     |
13
[NeuJ] J. von Neumann, Zur allgemeinen Theorie des Masses, Fund. Math. (1929), 73–116 and 333
| (= Collected | works, |     | vol. I, | pp. 599–643). |     |     |     |
| ------------ | ------ | --- | ------- | ------------- | --- | --- | --- |
[Nev] R. Nevanlinna, Analytic functions, Springer, 1970 [Second German edition 1953].
[Ol1] A.Yu.Ol’shanskii,On the problem of the existence of an invariant mean on a group, RussianMath.
Surveys 35:4 (1980), 180–181[Russian original: Uspekhi Mat. Nauk. 35:4 (1980) pp. 199–200].
[Ol2] A. Yu. Ol’shanskii, Geometry of defining relations in groups, Kluwer Academic Publishers 1991
| [Russian | original: | Nauka | Publ., | Moscow, | 1989]. |     |     |
| -------- | --------- | ----- | ------ | ------- | ------ | --- | --- |
[OrWe] D.S. Ornstein and B. Weiss, Entropy and isomorphism theorems for actions of amenable groups,
| J. d’Analyse | Math. | 48  | (1987), | 1–141. |     |     |     |
| ------------ | ----- | --- | ------- | ------ | --- | --- | --- |
[Oss] R. Ossermann, The isoperimetric inequality, Bull. Amer. Math. Soc. 84 (1978), 1182–1238.
54
[Pap] P. Papasoglu, Homogeneous trees are bi-Lipschitz equivalent, Geom. Dedicata (1995), 301–306.
[Pat] A.T. Paterson, Amenability, Math. Surveys and Monographs 29, Amer. Math. Soc., 1988.
[PiSa] C. Pittet and L. Saloff-Coste, Amenable groups, isoperimetric profiles and random walks, in “Geo-
metric group theory down under (Canberra, 1996)”, de Gruyter (1999), 293–316.
[Pop1] S. Popa, Classification of subfactors and of their endomorphisms, CBMS Lecture Notes 86 Amer.
| Math. Soc., | 1995. |     |     |     |     |     |     |
| ----------- | ----- | --- | --- | --- | --- | --- | --- |
[Pop2] S. Popa, Amenability in the theory of subfactors, Operator algebras and quantum field theory
| (Rome, | 1996), | 199–211,Int. |     | Press, Cambridge, | MA, | 1997. |     |
| ------ | ------ | ------------ | --- | ----------------- | --- | ----- | --- |
35
[Pru] W.E. Pruitt, Eigenvalues of non-negative matrices, Ann. Math. Stat. (1964), 1797–1800.
[Rei] H. Reiter, Classical harmonic analysis and locally compact groups, Oxford University Press, 1968.
7
[Ric1] N.W. Rickert, Some properties of locally compact groups, J.Austral.Math.Soc. (1967),433–454.
[Ric2] N.W. Rickert, Amenable groups and groups with the fixed point property, Trans. Amer. Math. Soc.
| 127 (1967), | 221–232. |     |     |     |     |     |     |
| ----------- | -------- | --- | --- | --- | --- | --- | --- |

44 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
[Ros1] J.M. Rosenblatt, A generalization of Følner’s condition, Math. Scand. 33 (1973), 153–170.
[Ros2] J.M. Rosenblatt, Invariant measures and growth conditions, Trans. Amer. Math. Soc. 193 (1974),
33–53.
[Sac] R. Sacksteder, Foliations and pseudogroups, American J. Math. 87 (1965), 79–102.
[Sch] K. Schmidt, Amenability, Kazhdan’s property T, strong ergodicity and invariant means for ergodic
group-actions, Ergod. Th. & Dynam. Sys. 1 (1981), 223–236.
[Sir] V.L. Sirvanjan, Embedding the group B( ,n) in the group B(2,n), Math. USSR Izvestiya 10:1
∞
(1976), 181-189[Russian original: Izv. Akad. Nauk SSSR Ser. Mat. 40 (1976), no. 1, pp. 190-208].
[Soa] P.M. Soardi, Potential theory on infinite networks, Springer Lecture Notes in Math. 1590, 1994.
[Ste] A.M. Stepin, Approximation of groups and group actions, the Cayley topology, in “Ergodictheory of
Zd-actions”, M. Pollicott and K. Schmidt Eds, Cambridge Univ. Press (1996), 475–484.
[Sto] S.Sto¨ılov,Teoria functiilor de o variabila complexa, vol. II,EdituraAcademieiR.S.Romania,1954.
[Tar] A. Tarski, Collected papers (4 volumes), Birkh¨auser, 1986.
[Tar1] A. Tarski, Sur les fonctions additives dans les classes abstraites et leurs applications au probl`eme
de la mesure, C.R. S´eances Soc. Sci. Lettres Varsovie, Cl III 22 (1929), 114–117(= [Tar], vol. 1, pp.
245-248).
[Tar2] A. Tarski, Algebraische Fassung des Massproblems, Fund. Math. 31 (1938), 47–66 (= [Tar], vol. 2,
pp. 453-472).
[Tar3] A. Tarski, Cardinal algebras, Oxford University Press, 1949.
[Tit] J. Tits, Free Subgroups in Linear Groups, J. of Algebra 20 (1979), 250–270.
[Var] N. Varopoulos, Isoperimetric inequalities and Markov chains, J. Functional Analysis 63 (1985),
215–239.
[Wag] S. Wagon, The Banach-Tarski paradox, Cambridge University Press, 1985.
[Weis] B.Weiss,Orbit equivalence of nonsingular actions,in“Th´eorieergodique,LesPlans-sur-Bex,23-29
mars 1980”, Monographie de L’Enseignement Math´ematique 29, 1981, 77–107.
[Why] K. Whyte, Amenability, bilipschitz equivalence, and the von Neumann conjecture, Duke Math. J.
99 (1999), no 1, 93–112.
[Woe] W. Woess, Random walks on infinite graphs and groups - a survey on selected topics, Bull. London
Math. Soc. 26 (1994), 1–60.
[Zim] R.J. Zimmer, Ergodic theory and semi-simple groups, Birkh¨auser,1984.
[ZoK] V.A. Zorich and V.M. Kesel’man, On the conformal type of a Riemannian manifold, Functional
Analysis and its Applications 30:2 (1996), 106–117[Russian Original: pp. 40-55].
VI. Comments and corrections (March 2016)
On the article by Deuber, Simonovits and So´s, and their terminology of expo-
nential growth. There is anannotated version of the 1995 version, dated 2004[DeSS–04],
and an exposition of related material [ElSo–05]. In the annotated version, the authors ob-
serve that their terminology of exponential growth is not standard in the group theory
literature.
On No. 11 and elementary amenable groups. Let B denote the class consisting of
0
all finite groups and the infinite cyclic group. The following fact was shown by Chou and
refined by Osin [Osin–02, Theorem 2.1]: the class EG of elementary amenable groups is
the smallest class of groups which contains the trivial group 1 , which is closed under
{ }
taking direct limits, and which is such that a group G is in EG whenever there exists an
extension 1 N G Q 1 with N EG and Q B .
0
{ } → → → → { } ∈ ∈

AMENABILITY AND PARADOXICAL DECOMPOSITIONS 45
Nekrashevych[Nekr]hasrecentlydiscoveredexamplesoffinitelygeneratedinfinitegroups
that are simple, periodic, and of intermediate growth. In particular they are amenable (be-
cause of intermediate growth) andnot elementary amenable (either because infinite finitely
generated simple groups cannot be elementary amenable, or because infinite finitely gen-
erated periodic groups cannot be elementary amenable – both observations go back to
Chou).
On No. 13 and the space of marked groups. The space of marked groups has
received a considerable amount of attention. Besides the articles cited in No. 13, we
indicate [ChGu–05], [CoGP–07], and [BCGS–14].
See also [WeWi, Corollary 6.25] for anoriginal proof of the existence of finitely generated
groups that are amenable and are not elementary amenable: in the appropriate space of
marked groups, the set of amenable groups is Borel and the set of elementary amenable
groups is not.
On No. 14 and subexponentially amenable groups. There are amenable groups
(i.e. groups in AG) that are not subexponentially amenable (i.e. not in BG). Indeed, the
so-called Basilica group was first shown to be not in BG [GrZu–02], and later shown to be
amenable [BaVi–05]. The method of Bartholdi and Virag was streamlined and generalized
in [Kaim–05]. Further examples can be found in [Ersc–06], [Brie–09], [BaKN–10]. The
finitely generated amenable simple groups that appear in [JuMo–13] are also amenable
and not subexponentially amenable.
On Nos. 15 and 24, Ahlfors’ notion of regular exhaustion, and Bogolyubov’s
ideas on amenability for topological groups. In [Roe–88], there is a discussion of
regular exhaustion, introduced by Ahlfors in 1935 [Ahl]. In [GrHa], there is a discussion of
Bogolyubov’s ideas onamenability, in his 1939article [BogL] which went almost unnoticed.
There is an exposition of basic material on amenability of topological groups (and the
important case of locally compact groups) in Chapter II.G of [BeHV–08].
On No. 15, amenability of groups and cellular automata. Let G be a group and
A a finite set. Equip AG = u: G A with its prodiscrete topology (i.e. the topology
{ → }
of pointwise convergence) and with the shift action of G defined by gu(h) := u(g 1h) for
−
all g,h G and u AG. A cellular automaton over G is a continuous map τ: AG AG
∈ ∈ →
that is G-equivariant, i.e., satisfies τ(gu) = gτ(u) for all g G and u AG. For two maps
∈ ∈
u,v AG write u v if they coincide outside of a finite subset of G. It is clear that
∈ ≈ ≈
is an equivalence relation. A map τ: AG AG is said to be pre-injective if its restriction
→
to each -equivalence class is injective. Then the Garden of Eden theorem [CeMS–99]
≈
(see also [Gro–99b]), originally established by Moore [Moo–63] and Myhill [Myh–63] for
G = Z, states that a cellular automaton over an amenable group is surjective if and only
if it is pre-injective. It follows from[Bart–10] that if a group G is non-amenable then there
exist cellular automata over G that are surjective but not pre-injective. Thus, the Garden
of Eden theorem yields a characterization of amenability for groups in terms of cellular
automata. For more on the Garden of Eden theorem (consequences and variations) we
refer to [CeCo–10].

46 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
OnNo.17, inner amenability, and coamenability. Anoldquestiononinneramenabil-
| ity from | [Eff] has been | solved in [Vaes–12]. |     |     |     |     |
| -------- | -------------- | -------------------- | --- | --- | --- | --- |
Several claims of Theorem 5 in [BeHa] have to be corrected, as in [Stal–06, Section 3].
For the notion of coamenability of a subgroup of a group, see also [MoPo–03] and
[Pest–03].
On Definition 18, Question 22, and Tarski numbers. There are other definitions
of Tarski numbers, see [ErSP–15, Appendix A]. Since 1999, there has been some progress
on understanding of Tarski numbers. For example, there are 2-generated non-amenable
groups with arbitrarily large Tarski numbers, there are groups which we know have Tarski
number exactly 5, or 6, and every number τ 4 is the Tarski number of some faithful
≥
transitive action of a finitely generated free group. See [OzSa–13], [ErSP–15], [Gola–a],
and [Gola–b].
On Definition 29 and the reference [GrLP]. In its second edition, this book has been
| considerably | expanded | [Gro–99a]. |     |     |     |     |
| ------------ | -------- | ---------- | --- | --- | --- | --- |
On Definition 30 and the terminology “doubling condition”. It is unfortunate
that this terminology is used in several incompatible meanings. Some authors use them in
our sense, see e.g. [Kapo–02]. But many more authors use them in a completely different
meaning, most often for metric spaces with measures, and occasionally for metric spaces
| as such; | see e.g. [Gro–99a], | [Hein–01] | and [LoVi–07]. |     |     |     |
| -------- | ------------------- | --------- | -------------- | --- | --- | --- |
More precisely, a metric space X is called doubling if there exists a constant C > 0 such
that, for all d > 0, any subset of X of diameter at most d can be covered by C subsets of
X of diametrer at most d/2 [Hein–01, Definition 10.13]. The doubling metric spaces are
precisely the spaces of finite Assouad dimension; compare [Hein–01, Definition 10.15].
In retrospect, our terminology for the notion of Defintion 30 was unfortunate.
A change of terminology there should have some effect on the terminology “doubling
| characteristic | distance” | of No. 53. |     |     |     |     |
| -------------- | --------- | ---------- | --- | --- | --- | --- |
On Section III.1, discrete and locally finite metric spaces, and uniform notions.
In the published version, just before Defintion 28, we have unfortunately used the word
| “discrete” | for what | should be “locally | finite”. |     |     |     |
| ---------- | -------- | ------------------ | -------- | --- | --- | --- |
For a metric space (X,d), the four following properties should not be confused:
(X,d) is discrete if, for every x X, there exists δ > 0 such that d(x,y) δ
|     | •   |     | ∈   |     | x   | ≥ x |
| --- | --- | --- | --- | --- | --- | --- |
r
for all y X x ; note that ( X,d) is discrete if and only if the topolog y on
∈ { }
|     | X defined | by d is discrete; |     |     |     |     |
| --- | --------- | ----------------- | --- | --- | --- | --- |
(X,d) is uniformly discrete if there exists δ > 0 such that d(x,y) δ for all
|     | •     |             |      |     |     | ≥   |
| --- | ----- | ----------- | ---- | --- | --- | --- |
|     | x,y X | such that x | = y; |     |     |     |
|     | ∈     |             | 6    |     |     |     |
(X,d) is locally finite if every subset of X of finite diameter is finite;
•
(X,d) is uniformly locally finite if, for every D 0, there exists a constant C
|     | •   |     |     |     | ≥   |     |
| --- | --- | --- | --- | --- | --- | --- |
such that every subset of X of diameter at most D has at most C elements.
Note that a discrete metric space is locally finite if and only if it is proper, i.e. if and only
if its closed balls are compact. Note also that a uniformly locally finite metric space need
not be uniformly discrete (example: the subspace n Z n 1 n+2 n n 1 of
−
|     |     |     |     | { ∈ | | ≥ }∪{ | | ≥ } |
| --- | --- | --- | --- | --- | ------- | ----- |

|     |     |     | AMENABILITY |     | AND | PARADOXICAL |     | DECOMPOSITIONS |     |     |     |     | 47  |
| --- | --- | --- | ----------- | --- | --- | ----------- | --- | -------------- | --- | --- | --- | --- | --- |
the real line). Let X be a connected graph, and (X0,d) its vertex set together with the
combinatorial distance function; then X0 is always uniformly discrete, and X0 is locally
finite [respectively uniformly locally finite] if and only if X is locally finite [respectively of
| bounded | degree]. |     |     |     |     |     |     |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In the present version (unlike in the published version), we have used “locally finite”
instead of “discrete” in Nos. 28 to 36. Proposition 38, on invariance of amenability by
| quasi-isometries, |     | holds | for | uniformly |     | locally | finite | metric | spaces. |     |     |     |     |
| ----------------- | --- | ----- | --- | --------- | --- | ------- | ------ | ------ | ------- | --- | --- | --- | --- |
An example in [DiMW]. Hereisthelastexampleof[DiMW], showingthatthehypothesis
| of uniform | local | finiteness |           | cannot | be          | deleted | in  | Proposition |     | 38. |     |     |     |
| ---------- | ----- | ---------- | --------- | ------ | ----------- | ------- | --- | ----------- | --- | --- | --- | --- | --- |
| Consider   | the   | graph      | X defined |        | as follows: |         |     |             |     |     |     |     |     |
|            | it    | has        | vertices  | (n,1)  | for         | all n   | Z   | with n      | 1,  |     |     |     |     |
|            | ·     |            |           |        |             |         | ∈   | ≥           | −   |     | 2n; |     |     |
|            | and   | (n,k)      | for       | all n  | 1           | and k   | N   | such that   | 2   | k   |     |     |     |
|            |       |            |           |        | ≥           |         | ∈   |             |     | ≤ ≤ |     |     |     |
it has edges connecting (n,1) to (n+1,1) for all n Z with n 1,
|     | ·   |       |     |       |         |     |       |     |      | ∈    |     | ≥ − |     |
| --- | --- | ----- | --- | ----- | ------- | --- | ----- | --- | ---- | ---- | --- | --- | --- |
|     | and | (n,1) | to  | (n,k) | for all | n   | 1 and | k N | such | that | 2 k | 2n. |     |
|     |     |       |     |       |         | ≥   |       | ∈   |      |      | ≤   | ≤   |     |
Observe that X is locally finite and not uniformly locally finite. Denote by X0 the vertex
set of this graph, considered as a metric space for the combinatorial metric, say d; observe
that X0 is a uniformly discrete metric space. Let Φ : X0 X0 be the mapping defined
7−→
as follows:
|     | Φ(     | 1,1) | = Φ(0,1) |     | = (  | 1,1); |      |         |     |       |        |     |       |
| --- | ------ | ---- | -------- | --- | ---- | ----- | ---- | ------- | --- | ----- | ------ | --- | ----- |
|     | ·      | −    |          | +2n | − 1) |       |      |         |     |       |        |     | 2n 1. |
|     | Φ(n,k) |      | = Φ(n,k  |     |      | = (n  | 1,k) | for all | n   | 1 and | k with | 1 k |       |
|     | ·      |      |          |     | −    |       | −    |         | ≥   |       |        | ≤   | ≤ −   |
Then Φ is a bounded perturbation of the identity and all its fibers have two elements, in
other terms
|     |     |     |           |     |     |     | 1(x) |     |         |     | X0. |     |     |
| --- | --- | --- | --------- | --- | --- | --- | ---- | --- | ------- | --- | --- | --- | --- |
|     |     |     | d(Φ(x),x) |     | 3   | and | Φ −  | = 2 | for all | x   |     |     |     |
|     |     |     |           |     | ≤   | |   |      | |   |         | ∈   |     |     |     |
Hence X0 satisfies the Gromov condition of Definition 29, and X0 is paradoxical by Theo-
Y0
rem 32. Consider also the subgraph of this graph with vertex set = (n,1) n Z,n
|     |     |     |     |     |     |     |     |     |     |     | {   | |   | ∈ ≥ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1 and edges connecting (n,1) to (n+1,1) for all n Z with n 1; observe that this
| − } |     |     |     |     |     |     |     |     | ∈   |     | ≥ − |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
graph is a half line, and that the corresponding discrete metric space Y is amenable.
There is an obvious quasi-isometry from X0 to Y0, that maps (n,k) to (n,1) for all
|       | X0. | X0  |                |     |     | Y0  |           |     |     |     |     |     |     |
| ----- | --- | --- | -------------- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- |
| (n,k) | Yet |     | is paradoxical |     | and |     | amenable. |     |     |     |     |     |     |
∈
On metric spaces for which amenability could make sense. Logically, Definitions
28, 29, 30 would make sense for every metric space. In Theorem 32 implications
|     |     |     |      |     |     |     | (v)  |       |     | (vi) |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | ---- | ----- | --- | ---- | --- | --- | --- |
|     |     |     |      |     |     |     | m    |       |     | ⇓    |     |     |     |
|     |     |     | (vi) |     | (i) |     | (ii) | (iii) |     | (iv) |     |     |     |
|     |     |     |      | ⇐   |     | ⇔   |      | ⇒     | ⇒   |      |     |     |     |
would still be correct. But local finiteness is important for our proof of (iv) (v). Indeed,
⇒
Hall-Rado Theorem, No. 35, does not carry over to arbitrary bipartite graphs, as the
| following | example | shows. |     |     |     |     |     |     |     |     |     |     |     |
| --------- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

48 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
Consider the bipartite graph B = B(Y,Z;E) of which the vertex set is the disjoint union
of two sets given with bijections with the integers, say α : Y N and β : Z N
|         |      |            |     |     |          |        |     |       |     | −→  |      | −→    |
| ------- | ---- | ---------- | --- | --- | -------- | ------ | --- | ----- | --- | --- | ---- | ----- |
| (recall | that | N contains | 0), | and | the edge | set is |     |       |     |     |      |       |
|         | E    | = (y,z)    | Y   | Z   | α(y) =   | β(z)+1 |     | (y,z) | Y   | Z   | α(y) | = 0 . |
|         |      | {          | ∈   | ×   | |        |        | }⊔{ |       | ∈   | × | |      | }     |
in other terms, α 1(n+1) Y has a unique neighbour β 1(n) for all n 0, and the set
|     |     | −   |     | ∈   |     |     |     |     | −   |     | ≥   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1(0)
of neighbours of α − is the whole of Z. Then ∂ F F for all every finite subset
|     |     |     |     |     |     |     |     | | E | | ≥ | | |   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
F of either Y or Z, but there does not exist any (1,1)-matching of B, i.e. B satisfies the
| hypothesis |     | of Hall-Rado | Theorem, |     | but | not the | conclusion. |     |     |     |     |     |
| ---------- | --- | ------------ | -------- | --- | --- | ------- | ----------- | --- | --- | --- | --- | --- |
We wish to stress that local finiteness is important for our Theorem 32, and than an
even stronger condition, uniform local finiteness, is important for Proposition 38.
On Remark 42 and metric spaces for which amenability does make sense. A
subspace Y of a metric space X is cobounded if sup d(x,Y) < . A subspace Y of
|     |     |     |     |     |     |     |     | x   | X   | ∞   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
X which is both uniformly discrete and cobounded i∈s a net, as de fined in Remark 42,
also called a metric lattice [CoHa, Section 3.C]. An application of Zorn Lemma shows
that every metric space contains metric lattices. A metric space X is uniformly coarsely
proper if there exists R 0 such that, for every R 0, there exists an integer N such
|     |     |     | 0 ≥ |     |     |     |     | ≥   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
that every ball of radius R in X can be covered by N balls of radius R , equivalently if
0
X contains a uniformly locally finite metric lattice (for this equivalence, and others, see
| [CoHa, | Proposition |     | 3.D.16]). |     |     |     |     |     |     |     |     |     |
| ------ | ----------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
For uniformly coarsely metric spaces, amenability makes good sense, and is invariant by
| coarse | equivalence, | in  | particular |     | is invariant |     | by quasi-isometry. |     |     |     |     |     |
| ------ | ------------ | --- | ---------- | --- | ------------ | --- | ------------------ | --- | --- | --- | --- | --- |
On Lemma 50 and an isoperimetric inequality. A better inequality than that of
the end of No. 50 appears in [Moha–88, Theorem 3.1(b)]. Particularized to our situation
| (regular | graph) | and | with our | notation, |     | it reads |     |     |     |     |     |     |
| -------- | ------ | --- | -------- | --------- | --- | -------- | --- | --- | --- | --- | --- | --- |
d2
|     |     |     | ι   | (X) |       |     |       | (1  | ρ(X)) |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | ----- | --- | ----- | --- | --- | --- |
|     |     |     |     |     | ≥ d 1 | (1  | ρ(X)) |     | −     |     |     |     |
∗
|     |     |     |     |     | −   | −   | −   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(note that ρ(X) 1). We are grateful to T. Nagnibeda for this reference.
≤
On No. 52 and the formula expressing ρ in terms of α. For an elaboration of this
formula, see [Bart–99]. There, Bartholdi establishes an equality between two generating
functions, one related to numbers of circuits oflength n in some appropriategraph, and the
other related to numbers of circuits of length n with no backtracking in the same graph;
the formula of No. 52 is then obtained as the equality between the radii of convergence of
| these | two formal | power | series. |     |     |     |     |     |     |     |     |     |
| ----- | ---------- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
On No. 61 and infinite amenable quotients of Burnside groups. The existence of
such quotients still appears as an open question in a more recent edition of the Kourovka
| Notebook | [Kour–15]. |     |     |     |     |     |     |     |     |     |     |     |
| -------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
On Question 62.b and amenable quotients of F having large growth rate. Let
m
G be a finitely generated group and S a finite generating set. For every integer k 0,
≥
denote by βG(k) the number of elements g G that can be written as products of at
S
∈

|     |     |     | AMENABILITY |     |     | AND PARADOXICAL |     |     | DECOMPOSITIONS |     |     |     | 49  |
| --- | --- | --- | ----------- | --- | --- | --------------- | --- | --- | -------------- | --- | --- | --- | --- |
most k elements in S S 1. The exponential growth rate of the pair (G,S) is the limit
−
∪
ω(G,S) = lim k βG(k); the existence of the limit follows from the submultiplicativity
|     |     | k   |     | S   |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
→ ∞
| of the | sequence | (   | βG(k)) | .   |     |     |     |     |     |     |     |     |     |
| ------ | -------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|        |          |     | Sp     | k 0 |     |     |     |     |     |     |     |     |     |
≥
The answer to the analogue for exponential growth rates of Question (b) in No. 62 is
negative; indeed the following is shown in [ArGG–05]. Consider an integer m 2 and the
≥
free group F of rank m; there exists a sequence (N ) of normal subgroups of F such
|     |     | m   |     |     |     |     |     | n   | n 1 |     |     |     | m   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≥
that the quotient group G := F /N is amenable for all n 1 and lim ω(G ,S ) =
|     |     |     |     | n   |     | m n |     |     |     |     | n   |     | n n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     |     | ≥   |     | →∞  |     |     |
2m 1, where S stands for the image of a free generating set of F by the canonical
|     |     |     | n   |     |     |     |     |     |     |     | m   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
−
projection of F onto G . Moreover, the sequence (N ) can be chosen such that G is
|     |     | m   |     | n   |     |     |     |     | n n 1 |     |     |     | n   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
abelian-by-nilpotent for all n 1, or metabelian-by-finite ≥ for all n 1.
|     |     |     |     |     | ≥   |     |     |     |     | ≥   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Theminimalgrowth rate ofafinitelygeneratedgroupGisthenumberω(G) = inf ω(G,S),
S
where the infimum is taken over all finite generating sets S of G. For a group which can
be generated by m elements, it is standard that 1 ω(G) 2m 1, with equality on the
|     |     |     |     |     |     |     |     | ≤   | ≤   | −   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
right if and only if G is free of rank m. For this and more on minimal growth rates, see
[GriH].
As much as we know, Question 62.b itself, on ω(G), is still open: For m 2, does
≥
there exist a sequence (N ) of normal subgroups of F such that the quotient group
|     |     |     |     | n   | n 1 |     |     |     | m   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
≥
| G = | F /N | is amenable |     | for | all | n 1 and | lim | ω(G | ) = | 2m 1? |     |     |     |
| --- | ---- | ----------- | --- | --- | --- | ------- | --- | --- | --- | ----- | --- | --- | --- |
| n   | m    | n           |     |     |     |         |     | n   | n   |       |     |     |     |
|     |      |             |     |     |     | ≥       |     | →∞  |     | −     |     |     |     |
A misprint in No. 62. Watch out: with the normalization chosen in our paper (the
|     |     |     |     |     |     |     |     | √2m |     |     | √2m |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
same as in the original paper [Kest–59]), ρ(F ) = 1/m; the value 1 of the
|           |         |     |        |       |     |             | m   |     | −   |     |     | −   |     |
| --------- | ------- | --- | ------ | ----- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
| published | version |     | of our | paper | is  | a misprint. |     |     |     |     |     |     |     |
On No. 63, and equivalent definitions of supramenability for groups. The fol-
lowing is established (among other things) in [KeMR–13]. For a group G (which need not
| be finitely | generated), |               |     | the following |     | conditions |     | are equivalent: |     |     |     |     |     |
| ----------- | ----------- | ------------- | --- | ------------- | --- | ---------- | --- | --------------- | --- | --- | --- | --- | --- |
|             | G is        | supramenable, |     |               |     |            |     |                 |     |     |     |     |     |
•
every cocompact action of G on a locally compact Hausdorff space admits a non-
•
|     | zero | invariant | Radon |     | measure, |     |     |     |     |     |     |     |     |
| --- | ---- | --------- | ----- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
there is no injective Lipschitz map from the free group of rank two to G.
•
A map f from a group G to a group H is Lipschitz if, for every finite subset S of G, there
exists a finite subset T of H such that f(x)f(y) 1 T for every x,y G with xy 1 S.
|     |     |     |     |     |     |     |     | −   |     |     |     |     | −   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     | ∈   |     |     | ∈   |     | ∈   |
On No. 64, and types of growth for locally finite metric spaces. Thenotionsofthis
definition, i.e. subexponential growth, exponential growth, and superexponential growth,
should be restricted to uniformly locally finite metric spaces (rather than to discrete metric
| spaces | as in | the 1999 | publication). |     |     |     |     |     |     |     |     |     |     |
| ------ | ----- | -------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Note that they are meaningfull for locally finite metric spaces, but in this context they
are not invariant by quasi-isometry. See the example given above in the comment on
| Proposition |     | 38, or | [CoHa, | Example |     | 3.D.7]. |     |     |     |     |     |     |     |
| ----------- | --- | ------ | ------ | ------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
On isoperimetric profiles, as in the remark that follows Lemma 65. For precise
estimates of various isoperimetric profiles – or, equivalently, of the corresponding Følner
| functions | –   | see [Ersc–03]. |     |     |     |     |     |     |     |     |     |     |     |
| --------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

50 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
On the terminology used for Proposition 67: coarsely connected metric spaces.
Rather than “long-range connected”, here is the terminology used in various places, in-
cluding [CoHa]: a metric space X is coarsely connected if there exists a constant C > 0
such that for every pair of points (x,x) in X, there exists a finite sequence of points
′
(x = x,x ,...,x = x) in X such that d(x ,x ) C for all i 1,...,n . The point
| 0       | 1      | n             | ′   |     |           |     | i 1       | i            |     |     |
| ------- | ------ | ------------- | --- | --- | --------- | --- | --------- | ------------ | --- | --- |
|         |        |               |     |     |           |     | −         | ≤            | ∈ { | }   |
| is that | coarse | connectedness |     | is  | invariant |     | by coarse | equivalence. |     |     |
On Questions 70 and 73 on supramenable groups. At the best of our knowledge,
| these two | questions |     | are still | open: |     |     |     |     |     |     |
| --------- | --------- | --- | --------- | ----- | --- | --- | --- | --- | --- | --- |
does there exist a supramenable group of exponential growth? (Rosenblatt’s
•
question);
is it true that the direct product of two supramenable groups is always supra-
•
menable?
On Question 76, of Trofimov. This appears still as an open question in a more recent
| edition | of the | Kourovka | Notebook |     | [Kour–15]. |     |     |     |     |     |
| ------- | ------ | -------- | -------- | --- | ---------- | --- | --- | --- | --- | --- |
References
[ArGG–05] G.N. Arzhantseva, V.S. Guba and L. Guyot, Growth rates of amenable groups, J. Group
8
|     | Theory |     | (2005), | no.3, | 389–394. |     |     |     |     |     |
| --- | ------ | --- | ------- | ----- | -------- | --- | --- | --- | --- | --- |
[Bart–99] L. Bartholdi, Counting paths in graphs, Enseign. Math. 45 (1999), 83–131.
[Bart–10] L. Bartholdi, Gardens of Eden and amenability on cellular automata, J. Eur. Math. Soc.
|     | (JEMS), | 12  | (2010), | 241–248. |     |     |     |     |     |     |
| --- | ------- | --- | ------- | -------- | --- | --- | --- | --- | --- | --- |
[BaVi–05] L. BartholdiandB. Vir´ag, Amenability via random walks, Duke Math. J. 130 (2005),39–56.
[BaKN–10] L. Bartholdi, V. Kaimanovich and V. Nekrashevych, On amenability of automata groups,
|     | Duke | Math. | J. 154 | (2010), | 575–598. |     |     |     |     |     |
| --- | ---- | ----- | ------ | ------- | -------- | --- | --- | --- | --- | --- |
[BeHV–08] B. Bekka, P. de la Harpe and A. Valette, Kazhdan’s Property (T), Cambridge University
Press, 2008.
[BCGS–14] R. Bieri,Y. Cornulier,L. Guyot andR. Strebel, Infinite presentability of groups and conden-
13
|     | sation, | J.  | Inst. Math. | Jussieu |     | (2014), | 811–848. |     |     |     |
| --- | ------- | --- | ----------- | ------- | --- | ------- | -------- | --- | --- | --- |
[Brie–09] J. Brieussel, Amenability and non-uniform growth of some directed automorphisms groups of
263
|     | rooted | tree, | Math. | Z.  | (2009), | 265–293. |     |     |     |     |
| --- | ------ | ----- | ----- | --- | ------- | -------- | --- | --- | --- | --- |
[CeCo–10] T. Ceccherini-Silberstein and M. Coornaert, Cellular automata and groups, Springer Mono-
|     | graphs | in  | Mathematics, |     | Berlin, | 2010. |     |     |     |     |
| --- | ------ | --- | ------------ | --- | ------- | ----- | --- | --- | --- | --- |
[CeMS–99] T. Ceccherini-Silberstein, A. Mach`ı, and F. Scarabotti, Amenable groups and cellular au-
|     | tomata, | Ann. | Inst. | Fourier | (Grenoble), |     | 49  | (1999), 673–685. |     |     |
| --- | ------- | ---- | ----- | ------- | ----------- | --- | --- | ---------------- | --- | --- |
146
[ChGu–05] C. Champetier and V. Guirardel, Limit groups as limits of free groups, Israel J. Math.
(2005), 1–75.
[CoGP–07] Y. de Cornulier, L. Guyot and W. Pitsch, On the isolated points in the space of groups, J.
307
|     | Algebra |     | (2007), | 254–277. |     |     |     |     |     |     |
| --- | ------- | --- | ------- | -------- | --- | --- | --- | --- | --- | --- |
[CoHa] Y.de CornulierandP.dela Harpe, Metric geometry of locally compact groups, Bookproject,
|     | arXiv:1403.3796v3,2 |     |     | Feb | 2015. |     |     |     |     |     |
| --- | ------------------- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
[DeSS–04] W.A. Deuber, M. Simonovitz and V.T. So´s, A note on paradoxical metric spaces, Studia
|     | Math.                | 30  | (1995), | 7–23. | Annotated         |     | version, | 2004,available | on  |     |
| --- | -------------------- | --- | ------- | ----- | ----------------- | --- | -------- | -------------- | --- | --- |
|     | http://mta.renyi.hu/ |     |         |       | miki/walter07.pdf |     |          |                |     |     |
[DiMW] V. Diekert, A. Myasnikovand A. Weiss, Amenability of Schreier graphs and strongly generic
|     | algorithms |     | for the | conjugacy |     | problem, | arXiv:1501.05579v1,22 |     | Jan 2015. |     |
| --- | ---------- | --- | ------- | --------- | --- | -------- | --------------------- | --- | --------- | --- |

|     |     | AMENABILITY |     |     | AND | PARADOXICAL | DECOMPOSITIONS | 51  |
| --- | --- | ----------- | --- | --- | --- | ----------- | -------------- | --- |
[ElSo–05] G.ElekandV.T.So´s,Paradoxical decompositions,WalterDeuberMemorialvolume,Combin.
14
|     | Probab. | Comput. |     | (2005), | no. | 1-2, 81–105. |     |     |
| --- | ------- | ------- | --- | ------- | --- | ------------ | --- | --- |
[Ersc–03] A, Erschler, On isoperimetric profiles of finitely generated groups, Geom. Ded. 100 (2003),
157–171.
134
[Ersc–06] A. Erschler, Piecewise automatic groups, Duke Math. J. (2006), 591–613.
[ErSP–15] M. Ershov, G. Golan and M. Sapir, The Tarski number of groups, Adv. Math. 284 (2015),
21–53.
[Gola–a] G. Golan, Groups with Tarski number 5, arXiv:1406.2097v1,9 Jun 2014.
[Gola–b] G. Golan, Tarski numbers of group actions, arXiv:1406.5689v1,22 Jun 2014.
[GrZu–02] R. Grigorchuk and A. Zuk, On a torsion-free weakly branch group defined by a three state
|     | automaton, | Internat. |     | J. Algebra |     | Comput. | 12 (2002), 223–246. |     |
| --- | ---------- | --------- | --- | ---------- | --- | ------- | ------------------- | --- |
[GrHa] R. Grigorchuk and P. de la Harpe, Amenability and ergodic properties of topological groups:
|     | from Bogolyubov |     | onwards, |     | arXiv:1404.7030v2,23 |     | Jul 2015. |     |
| --- | --------------- | --- | -------- | --- | -------------------- | --- | --------- | --- |
[Gro–99a] M. Gromov, with appendices by J. Katz, P. Pansu, and S. Semmes, Metric structures for
Riemannian and non-Riemannian spaces, edited by J. Lafontaine and P. Pansu, Birkh¨auser,
1999.[Basedonthe1981FrenchoriginalStructuresm´etriquespourlesvari´et´esriemanniennes,
Cedic, 1981.]
1
[Gro–99b] M. Gromov, Endomorphisms of symbolic algebraic varieties, J. Eur. Math. Soc. (JEMS),
(1999), 109–197.
[Harp–00] P. de la Harpe, Topics in geometric group theory, The University of Chicago Press, 2000.
[Hein–01] J. Heinonen, Lectures on analysis on metric spaces, Springer, 2001.
[JuMo–13] K. Juschenko and N. Monod, Cantor systems, piecewise translations and simple amenable
178
|     | groups, | Ann. | of Math. | (2) | (2013), | 775–787. |     |     |
| --- | ------- | ---- | -------- | --- | ------- | -------- | --- | --- |
[Kaim–05] V.Kaimanovich,“Mu¨nchhausen trick” and amenability of self-similar groups,Int.J.Algebra
15
|     | Comput. |     | (2005), | 907–937. |     |     |     |     |
| --- | ------- | --- | ------- | -------- | --- | --- | --- | --- |
[Kapo–02] I. Kapovich, The nonamenability of Schreier graphs for infinite index quasiconvex subgroups
|     | of hyperbolic |     | groups, | Enseign. | Math. | (2) | 48 (2002), 359–375. |     |
| --- | ------------- | --- | ------- | -------- | ----- | --- | ------------------- | --- |
[KeMR–13] J.Kellerhals,N.MonodandM.Rørdam,Non-supramenable groups acting on locally compact
|     | spaces, | Doc. | Math. | 18 (2013), | 1597–1626. |     |     |     |
| --- | ------- | ---- | ----- | ---------- | ---------- | --- | --- | --- |
groups,Trans.Amer.Math.Soc.92(1959),336–354.
| [Kest–59] | H.Kesten,Symmetric |     |     | random | walks | on  |     |     |
| --------- | ------------------ | --- | --- | ------ | ----- | --- | --- | --- |
[Kour–15] V.D.MazurovandE.I.Khukhro(Editors),Unsolvedproblemsingrouptheory-TheKourovka
|     | notebook, | No. | 18, arXiv:1401.0300v6,1 |     |     |     | Jun 2015. |     |
| --- | --------- | --- | ----------------------- | --- | --- | --- | --------- | --- |
[LoVi–07] J.LottandC.Villani, Weak curvature conditions and functional inequalities, J.Funct. Anal.
|     | 245 (2007), | no. | 1, 311–333. |     |     |     |     |     |
| --- | ----------- | --- | ----------- | --- | --- | --- | --- | --- |
[Moha–88] B. Mohar, Isoperimetric inequalities, growth, and the spectrum of graphs, Linear Algebra
|     | Appl. | 13 (1988), | 119–131. |     |     |     |     |     |
| --- | ----- | ---------- | -------- | --- | --- | --- | --- | --- |
[MoPo–03] N.MonodandS.Popa,On co-amenability for groups and von Neumann algebras,C.R.Math.
25
|     | Acad. | Sci. Soc. | R. Can. |     | (2003), | no 3, | 82–87. |     |
| --- | ----- | --------- | ------- | --- | ------- | ----- | ------ | --- |
[Moo–63] E.F.Moore, Machine models of self-reproduction, vol.14 ofProc.Symp. Appl. Math.,Amer-
|     | ican Mathematical |     | Society, |     | Providence,1963, |     | pp. 17–34. |     |
| --- | ----------------- | --- | -------- | --- | ---------------- | --- | ---------- | --- |
14
[Myh–63] J. Myhill, The converse of Moore’s Garden-of-Eden theorem, Proc. Amer. Math. Soc.,
(1963), 685–686.
[Nekr] V. Nekrashevych Palindromic subshifts and simple periodic groups of intermediate growth,
|     | arXiv:1601.01033v2,22 |     |     | Feb | 2016. |     |     |     |
| --- | --------------------- | --- | --- | --- | ----- | --- | --- | --- |
[OzSa–13] N. Ozawa and M. Sapir, Non-amenable groups with arbitrarily large Tarski number?, Math-
|     | overflow | Question | 137678,July |     | 25, | 2013. |     |     |
| --- | -------- | -------- | ----------- | --- | --- | ----- | --- | --- |
[Osin–02] D. Osin, Elementary classes of groups, Mat. Zametki (1) 72 (2002), 84–93.
[Pest–03] V. Pestov, On some questions of Eymard and Bekka concerning amenability of homogeneous
spaces and induced representations, C.R. Math. Acad. Sci. Soc. R. Can. 25 (2003), no 3,
76–81.

52 T. CECCHERINI-SILBERSTEIN,R.I. GRIGORCHUK,ANDP. DE LA HARPE
[Roe–88] J. Roe, An index theorem on open manifolds. I, II, J. Differential Geom. 27, no. 1 (1988),
87–113,115–136.
[Stal–06] Y. Stalder, Moyennabilit´e int´erieure et extensions HNN, Ann. Inst. Fourier 56 no. 2 (2006),
309–323.
[Vaes–12] S. Vaes, An inner amenable group whose von Neumann algebra does not have property
Gamma, Acta Math. 208 (2012), no 2, 389–394.
[WeWi] P. Wesolek and J. Williams, Chain conditions, elementary amenable groups, and descriptive
set theory, arXiv:1410.0975v4,5 Feb 2015.
Dipartimento di Ingegneria, Universita` del Sannio, C.so Garibaldi 107, 82100 Ben-
evento, Italy
E-mail address: tceccher@mat.uniroma3.it
Mathematics Department, Texas A & M University, College Station, TX 77843-3368,
USA
E-mail address: grigorch@math.tamu.edu
Section de Math´ematiques, Section de math´ematiques, 2–4 rue du Li`evre C.P. 64. CH
1211 Gen`eve 4. Switzerland
E-mail address: Pierre.delaHarpe@unige.ch