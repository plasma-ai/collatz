approximation∗
| Arithmetic |     | holonomy         | bounds and | effective  | Diophantine |       |
| ---------- | --- | ---------------- | ---------- | ---------- | ----------- | ----- |
|            |     | Frank Calegari†, | Vesselin   | Dimitrov‡, | and Yunqing | Tang§ |
Abstract. Inthispaper,weexploreseveralthreadsarisingfromourrecentjointworkonarithmeticholonomy
bounds,whichwereoriginallydevisedtoprovenewirrationalityresultsbasedonthemethodofApérylimits. We
proposeanewmethodtoaddresseffectiveDiophantineapproximationontheprojectivelineandthemultiplicative
5202 tcO 5  ]TN.htam[  1v65140.0152:viXra
group. This method, and all our other results in the paper, emerged from quantifying our holonomy bounds in a
way that directly yields effective measures of irrationality and linear independence. Applying these to a dihedral
algebraicconstruction,wederivegoodeffectiveirrationalitymeasuresforhighorderrootsofanalgebraicnumber,
in an approach that might be considered a multivalent continuation of the classical hypergeometric method of
Thue, Siegel, and Baker. A well-known Dirichlet approximation argument of Bombieri allows one to derive from
thistheclassicaleffectiveDiophantinetheorems,hithertoonlyapproachablebyBaker’slinearformsinlogarithms
or by Bombieri’s equivariant Thue–Siegel method. These include the algorithmic resolution of the two-variable
S-unit equation, the Thue–Mahler equation, and the hyperelliptic and superelliptic equations, as well as the
Baker–FeldmaneffectivepowersharpeningofLiouville’stheorem. Wealsogivesomeotherapplications,including
irrationality measures for the classical L(2,χ ) and the 2-adic ζ(5), and a new proof of the transcendence of π.
−3
Due to space limitations, a full development of these ideas will be deferred to future work.
1 Effective Diophantine approximation on G m . Denote by h : G m (Q) → [0,∞) the canonical
logarithmicabsoluteWeilheightonthemultiplicativegroupofthefieldofalgebraicnumbers,andbyH :=exp(h)
itsexponentiated(“multiplicative”)version. WerefertoBombieriandGubler’sbook[23,§1.5.7]forthedefinitions
and basic properties of these notions, and in particular [23, § 1.4.3] for the normalization |·| we will be using of
v
theabsolutevalueintheplacev ∈M ofanumberfieldK. Thesearethenormalizations(seealsosubsection1.1)
K
suchthat,withlog+(t):=max(0,log|t|)andα∈Qisarbitrary,wehaveh(α)= (cid:80) log+|α|
v independently
v∈MK
| of a choice | of number | field K containing | α.  |     |     |     |
| ----------- | --------- | ------------------ | --- | --- | --- | --- |
AlandmarktheoreminDiophantineanalysistakesonthefollowingminimalisticbutstructurallyrobustform.
Theorem
|            | 1.1.    | Consider the | following data: |     |     |     |
| ---------- | ------- | ------------ | --------------- | --- | --- | --- |
| • a number | field   | K;           |                 |     |     |     |
| • a place  | v of K; |              |                 |     |     |     |
• a finitely generated subgroup Γ<K× of the multiplicative group G (K)=K×;
m
| • a positive | number | ε>0. |     |     |     |     |
| ------------ | ------ | ---- | --- | --- | --- | --- |
From these data, one can extract an effectively computable function C(K,v,Γ,ε) ∈ R, for which the following
Diophantineboundednesspropertytakesplace: ForeveryA∈K×,allsolutionsγ ∈ΓoftheDiophantineinequality
≤H(γ)−ε
| (1.1) |     |     | |1−Aγ| |     |     |     |
| ----- | --- | --- | ------ | --- | --- | --- |
v
| satisfy the | effective | height bound |                          |     |     |     |
| ----------- | --------- | ------------ | ------------------------ | --- | --- | --- |
| (1.2)       |           |              | h(γ)≤C(K,v,Γ,ε)(1+h(A)). |     |     |     |
∗2020MathematicsSubjectClassification.
11J68,11J72
†TheUniversityofChicago,5734SUniversityAve,Chicago,IL60637,USA.SupportedinpartbyNSFGrantsDMS-2001097and
| DMS-2450123. | (fcale@math.uchicago.edu) |     |     |     |     |     |
| ------------ | ------------------------- | --- | --- | --- | --- | --- |
‡DepartmentofMathematics,CaliforniaInstituteofTechnology,Pasadena,CA91125,USA.(dimitrov@caltech.edu)
§DepartmentofMathematics,UniversityofCalifornia,Berkeley,EvansHall,Berkeley,CA94720,USA.SupportedinpartbyNSF
| GrantDMS-2231958andaSloanResearchFellowship. |     |     | (yunqing.tang@berkeley.edu). |     |     |     |
| -------------------------------------------- | --- | --- | ---------------------------- | --- | --- | --- |
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

OnegoalofthispaperistooutlineanewproofofTheorem1.1. Webegin,however,withanabridgedhistory.
Theorem 1.1 was first proved by Alan Baker [7] in the Archimedean case (enhancing his original method for
lower bounds on linear forms in logarithms in many variables through ideas of Stark and Feldman), and Kunrui
Yu [65] in the nonarchimedean case. The effectivity clause is the important one—it is the feature allowing for an
algorithmicoutputofallsolutionstomanyDiophantineequationsandinequalities(inthespiritofHilbert’sTenth
Problem). In contrast, the mere existence of some C(K,v,Γ,ε) ∈ R follows easily from Roth’s (or indeed from
Siegel’s)ineffectiveDiophantineexponentofanarbitraryalgebraicnumber,asGelfondobservedbasedonSiegel’s
argument with collecting coset representatives under a high degree isogeny [r] : G → G . (See, for example,
m m
[62, Theorem 1.9] for how the A = 1 case follows ineffectively from Roth’s theorem. The general argument
for A∈K× is similar and implicit in this reduction scheme, see also section 4 below.)
By a standard and easy argument (see [23, § 5.4.3]), the special case A = 1 of Theorem 1.1 (formulated as
Theorem5.4.1in[23])providesaneffectiveheightboundonthegeneralS-unitequationx+y =1intwovariables,
to be solved in the group of S-units x,y ∈O× in a number field K, with S ⊂M signifying an arbitrary finite
K,S K
set of places that contains all Archimedean places, namely:
(cid:26) (cid:18) (cid:19)(cid:27)
1
(1.3) h(x)+h(y)≤log16+2max C K,v,O× , .
v∈S K,S 2|S|
Inturn,bytheclassicalargumentsofSiegelandMahler(see[23,§5.3]or[42,§9.6]),aneffectiveheightbound(1.3)
leads in theory to an algorithmic resolution of the general Thue–Mahler F(x,y) ∈ O× and superelliptic
K,S
ym = f(x) equations in S-integers x,y ∈ O , and more broadly to compute the set of integral points on
K,S
various other (although far from all) affine algebraic curves. Here, F(x,y)∈K[x,y] is an arbitrary homogeneous
form and f(x) ∈ K[x] is an arbitrary polynomial. Furthermore, the linear dependence in Equation (1.2) on the
parameter h(A), which in the Archimedean case is formulated and proved as Baker’s Theorem 1.10 in [30, §§ 1,
4, 11, E], also allows one (via the Thue equation, see [30, §§ 4.3, 4.4]) to derive a form of the Baker–Feldman
theorem[43]ontheeffectiveimprovementµ (α)≤degα−ϵ(Q(α))ofLiouville’sDiophantineexponentd=degα
eff
for an arbitrary algebraic number of a degree d≥3.
The best (known) dependence
t
(cid:89)
(1.4) C(K,v,Γ,ε)≪ (1+h(ξ ))
[K:Q],v,ε,t i
i=1
on the heights of a set of generators ξ ,...,ξ of Γ (apart from an absolute numerical coefficient involved, which
1 t
however is frequently quite important in practical applications) comes from Baker’s theory of linear forms in
logarithms in many variables, cf. [9] or [61, 62] in the Archimedean case, and [66, 67, 68] in the nonarchimedean
case. Note that the ultimate Baker–Wüstholz dependency in the form (1.4) eliminates the special role of the
coset AΓ, and A=1 is no longer any loss of generality in this formulation. The form (1.4) has no reason to have
any finality; the most optimistic folklore conjecture closely related to abc speculates that the product in (1.4)
should get replaced by a sum. For simplicity of the exposition, we shall hence stick to the minimalistic essential
formofTheorem1.1,includingthedistinguishedcosetparameterAintheshapeofBaker’sSharpening II[7],and
we abstain from pursuing here the refinement to the form (1.4). A number of different and easier proofs [16, 29],
[30, § 4.1], [62, Corollary 10.18] of Theorem 1.1 were obtained using Bombieri’s geometry of numbers argument.
ThemostrudimentaryformofBombieri’sidea[30,Lemma4.2]goesbacktoanobservationofStark[58,page262]
whichwewilluseourselvesinsection4. Thisargumentonlyrequiresrelativelysimpler-to-provebounds[51,52,31]
for two logarithms, and in particular it does not require the optimal (logarithmic) dependence on the variables
of the linear form (or the exponents, as one frequently says). What they do require, however, is that they come
with Waldschmidt’s optimal range of uniformity in the arguments (inputs) of the logarithms. (This feature was
firstintroducedin[61, parameter M on page 179], seealso[62, Theorem 9.1 (ii) with the modified parameter B].)
Once the reduction to softer bounds on linear forms in two logarithms (given Waldschmidt’s uniformity
feature) had been made, it opened up a second and more algebraic path to Theorem 1.1 independent from the
analytic theory of linear forms in logarithms. This was carried out by Bombieri in the 1990s, grounded in a
Galois equivariant form of the Thue–Siegel principle found by Bombieri, van der Poorten, and Vaaler [18, 24]. A
generalandcompletelyexplicitbound(1.2),whichforlargeenoughh(A)isalsooftheBaker–Wüstholzform(1.4)
(althoughwithaninferiordependenceontheimplicitparameters[K :Q],v,ε, andt=rank(Γ)), canbefoundin
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

Bombieri[17]intheArchimedeancase,andBombieri–Cohen[21]and[22]inthenonarchimedeancase. Bombieri’s
original work [17] was founded upon Viola’s geometric form [60] of Dyson’s nonvanishing lemma, whereupon the
introduction of an extrapolation parameter thereafter in [21, 22] denoted “M” led in [21] (worked out in detail
only in the nonarchimedean case) to a logarithmically improved implicit coefficient in the final estimate of the
form (1.4). Finally in [22] the appeal to Viola’s theorem was bypassed and replaced by an elementary Wronskian
argument, and the final implicit coefficient in the form (1.4) (once again for h(A)≫ 1, and worked out
[K:Q],v,ε,t
| there | in the | nonarchimedean | case) | was improved | some further. |     |     |     |     |     |
| ----- | ------ | -------------- | ----- | ------------ | ------------- | --- | --- | --- | --- | --- |
Ultimately, both the Baker–Waldschmidt and the Thue–Siegel (Bombieri) paths to Theorem 1.1 (the only
known proofs) remain fairly complicated, and there is no easy path known to such a theorem, even in the
special case A = 1. This is despite the central role of Theorem 1.1 in modern Diophantine analysis, and after
several decades of intensive research (see [30, 8, 10, 54] for a panorama of this subject, and to [19, 20, 39] for
an introduction to the paradigm’s history and some speculation about its future in the light of the famous and
elusive abc conjecture). In this paper, we give a new—and perhaps simpler—proof of Theorem 1.1 by applying
our quantitative arithmetic holonomy bounds that we develop below. Explicit bounds will be given in a future
paperaswecontinuetoexplorethepotentialofthemethodweoutlinehere. Twolongstandingunsolvedproblems
in the area are to give an effective height bound on the multivariable S-unit equation, and to effectivize Thue’s
(cid:112)
theorem for general algebraic numbers besides those of the binomial form r a/b.
1.1 Notation. As we already said in the introduction, all our conventions and notations for heights
and absolute values are the ones found in Bombieri and Gubler’s book [23]. We spell out, in particular, that
|     |     |     |     | p−[K v: | Q p ] | [ K v | :R ] |     |     |     |
| --- | --- | --- | --- | ------- | ----- | ----- | ---- | --- | --- | --- |
|·| is normalized so that |p| = [K : Q ] if v | p, and |x| = |x| [ K :Q ] for v | ∞ and |·| the Euclidean
|     | v   |     | v   |     |     | v ∞ |     |     | ∞   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
norm on K v ⊂ C. We let D v (R) and D v (R) denote the open and closed unit discs of radius R in C v ,
and T (R) = ∂D (R) := {|x| = R}; we sometimes omit the subscript when v = ∞, and we also abridge
|     | v   | v   | v   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
D := D (1), D := D (1), T := T (1). More generally, we follow the notation of [34]. We will use c , c ,...
|     | v v | v v | v   | v   |     |     |     |     |     | 0 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
to denote a sequence of effective constants readily computable in a constructive function of a datum indicated
within (possibly empty) brackets. Similarly, the Vinogradov symbols ≪, ≍, and ≫ used without subscripts will
imply absolute effective constants, and in general implicit constants that are effectively and straightforwardly
computable in terms of the data listed in the subscript. The semantical meaning of every occurrence of those
symbols is that effective implicit conditions can be written down for which the given statement holds.
|     | 2 Arithmetic | holonomy |     | bounds: | a quantitative | theory. |     |     |     |     |
| --- | ------------ | -------- | --- | ------- | -------------- | ------- | --- | --- | --- | --- |
2.1 Holonomy bounds and irrationality. Let us recall the framework in [34, § 1.2, § 2] for proving the
irrationalityofcertainperiodsη. Westart(typically)withA(x)∈Z x andB(x)∈Q x suchthatB(x)−ηA(x)
haslargerconvergenceradiusthanbothA(x)andB(x)aspowerserie(cid:74)si(cid:75)nR x . Byana(cid:74)lo(cid:75)gywith[59,15],wecallη
t(cid:74)ha(cid:75)t φ∗(B(x)−ηA(x))
an Apéry limit. We pick a holomorphic mapping φ:(D,0)→(C,0) such is meromorphic
on D⊂D. We then bound the largest number of Q(x)-linearly independent power series f ,...,f ∈Q x such
|     |     |     |     |     |     |     |     |     | 1 m |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
thatthedenominatorsoftheircoefficientshavethesameshape(orbetter)asthoseofB(x),andadditiona(cid:74)lly(cid:75)
that
φ∗f is meromorphic on D for all i. If we assume for contradiction that η ∈ Q, then we can take some of these
i
f ’s to be B(x)−ηA(x) and its derivatives, but there may exist (unconditionally) additional such functions. Our
i
holonomy bound (see Theorem 2.1 below) provides an upper bound of m in terms of φ and denominator types
when |φ′(0)| is sufficiently large comparing to the denominators. We deduce that η ∈/ Q precisely when we find
more functions f (including B(x)−ηA(x) and its derivatives) than the upper bound provided by the following
i
| theorem | proved | in [34, Theorem |     | 2.5.1]. |     |     |     |     |     |     |
| ------- | ------ | --------------- | --- | ------- | --- | --- | --- | --- | --- | --- |
Theorem 2.1. Consider two positive integers m,r ∈N and an m×r rectangular array of nonnegative real
>0
numbers b := (cid:0) b (cid:1) , all of whose columns have the form 0 = b = ··· = b < b = ··· =
|     |     | i,j |     |     |     |     | 1,j |     | uj,j uj+1,j |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- |
1≤i≤m,1≤j≤r
b =: b , ∀j = 1,...,r, for some u ∈ {0,1,...,m} depending on the column. Let σ := b +...+b , i =
| m,j | j   |     |     | j   |            |     |            |     | i i,1 | i,r |
| --- | --- | --- | --- | --- | ---------- | --- | ---------- | --- | ----- | --- |
|     |     |     |     |     | m          |     |            | r   |       |     |
|     |     |     |     |     | 1 (cid:88) |     | 1 (cid:88) |     |       |     |
1,...,m be the i-th row sum, and define τ(b):= (2i−1)σ =σ − u2b ∈[0,σ ].
|     |     |     |     |     | m2  | i m | m2  | j   | j m |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | i=1 |     | j=1 |     |     |     |
Consider a holomorphic mapping φ:(D,0)→(C,0) as above with derivative (conformal size) satisfying the
condition log|φ′(0)| > τ(b). Suppose there exists an m-tuple f ,...,f ∈ Q x of Q(x)-linearly independent
|     |     |     |     |     |     | 1 m |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:74) (cid:75)
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

| formal | functions |     | with | denominator | types | of the | form |     |     |     |     |     |     |
| ------ | --------- | --- | ---- | ----------- | ----- | ------ | ---- | --- | --- | --- | --- | --- | --- |
∞
|       |     |     |     |        | (cid:88)    |     |                    | xn  |         |     |       |     |     |
| ----- | --- | --- | --- | ------ | ----------- | --- | ------------------ | --- | ------- | --- | ----- | --- | --- |
| (2.1) |     |     |     | f (x)= | a           |     |                    |     |         | ,   | a ∈Z, |     |     |
|       |     |     |     | i      | i,n[1,...,b |     |                    |     |         |     | i,n   |     |     |
|       |     |     |     |        |             |     | i,1 ·n]···[1,...,b |     | i,r ·n] |     |       |     |     |
n=0
such that f (φ(z))∈C z is the germ of a meromorphic function on |z|<1 for all i=1,...,m; assume that all
i
|     |     |     | Then(cid:74) | (cid:75) |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | ------------ | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
f i are holonomic.
|       |     |     |     |     | (cid:82)(cid:82) | log|φ(z)−φ(w)|µ |     |      | (z)µ | (w)  |     |     |     |
| ----- | --- | --- | --- | --- | ---------------- | --------------- | --- | ---- | ---- | ---- | --- | --- | --- |
|       |     |     |     |     |                  |                 |     | Haar |      | Haar |     |     |     |
| (2.2) |     |     |     |     | m≤               | T2              |     |      |      |      | .   |     |     |
log|φ′(0)|−τ(b)
|     | Let⃗b:=(b |     |     | V(φ,⃗b) |     |     |     |     |     |     | φ∗f |     |     |
| --- | --------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1 ,...,b r ) and denote the Q(x)-span of power series f where is meromorphic on D and
∞
|       |     |     |     |       | (cid:88) |           |                  | xn  |       |     |     |     |     |
| ----- | --- | --- | --- | ----- | -------- | --------- | ---------------- | --- | ----- | --- | --- | --- | --- |
| (2.3) |     |     |     | f(x)= | a        |           |                  |     |       | , a | ∈Z. |     |     |
|       |     |     |     |       |          | n[1,...,b |                  |     |       |     | n   |     |     |
|       |     |     |     |       |          |           | 1 ·n]···[1,...,b |     | r ·n] |     |     |     |     |
n=0
|      | log|φ′(0)|> |     | (cid:80)r |               |     |          |     |             |        |      | V(φ,⃗b). |     |     |
| ---- | ----------- | --- | --------- | ------------- | --- | -------- | --- | ----------- | ------ | ---- | -------- | --- | --- |
| When |             |     |           | b j , Theorem | 2.1 | provides | an  | upper bound | of dim | Q(x) |          |     |     |
j=1
Remark 2.2. In [34, §§ 6–8], we allow more general denominators of f , and we have various improvements
i
and alternative bounds. For the rest of this section, we will discuss upper bounds on the irrationality measure of
η andusethebound(2.2)asashowcase. WehopeitwillbecleartothereaderhowtheproofideaofTheorem2.6
can be used to refine all our qualitative holonomy bounds in [34, §§ 6–8] to include an irrationality measure. By
the same token, simpler proofs of the bounds needed for the application to Theorem 1.1 can be more directly
obtained with the Perelli–Zannier dynamic box principle technique that we explain in [34, Appendix B].
2.2 Irrationality measures. We recall the definition of irrationality measure.
Definition 2.3. Letv beaplaceofQ. Theirrationalityexponent/measureofη ∈Q ∖Q,denotedbyµ(η),is
v
|     |     |     |     |     |     |     | (cid:12) | (cid:12)  |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | --------- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | (cid:12) | p(cid:12) | 1   |     |     |     |     |
the supremum of the set of numbers κ such that 0<(cid:12) η− (cid:12) < is satisfied by infinitely many (p,q)∈Z×Z .
|     |     |     |     |     |     |     |          | q qκ     |     |     |     |     | >0  |
| --- | --- | --- | --- | --- | --- | --- | -------- | -------- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | (cid:12) | (cid:12) |     |     |     |     |     |
v
In other words, for κ > µ(η), the above inequality only has finitely many solutions (p,q) as above; thus there
(cid:12) (cid:12)
|     |     |     |     |     |     |     |     |     |     |     |     | (cid:12) p(cid:12) | C   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------------ | --- |
exists a constant C = C(η,κ) ∈ R such that for all (p,q) ∈ Z×Z , we have (cid:12) η− (cid:12) > . When η is
|     |     |     |     |     | >0  |     |     |     |     | >0  |     |     | qκ  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:12) q (cid:12)
v
algebraic of degree d ≥ 2, Liouville’s theorem [54, ch. 1 § 1.6] gives κ = d with an effective constant C, and in
this case there is a distinction to be made between Definition 2.3 (which, by Roth’s theorem, reads µ(η) = 2
whenever 2 ≤ [Q(η) : Q] < ∞), and exponents κ for which an explicit C(η,κ) can be provided. The infimum of
thelatterκ,thoughthisnotamathematicaldefinition,iscommonlydenotedµ (η),anditisthenotionfeatured
eff
in all our theorems in this paper (see Theorem 2.7). We denote by µ (η) the straightforward generalization
eff,K,v
∖K.
over a number field K and place v ∈M for v-adic K-rational approximations to an η ∈K
|     |     |     |     |     | K   |     |     |     |     |     |     | v   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 2.1 extends to a quantitative refinement that includes an explicit upper bound on the irrationality
R∖Q
measure µ(η) for an Apéry limit η ∈ as considered in subsection 2.1; for concreteness we formulate our
next proposition for the case of the Archimedean place of Q. Let V(φ,⃗b,η) denote the R(x)-span of power series
φ∗g
g ∈R x of form g(x)=B(x)−ηA(x) such that is meromorphic on D and A(x),B(x) satisfy (2.3).
|     | (cid:74) (cid:75) |     |     |     |     |     |     |     |     |     |     | (cid:80)r |     |
| --- | ----------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- |
Proposition 2.4. Fix φ:(D,0)→(C,0) and a denominator type⃗b with |φ′(0)|>e j=1 bj. Let
|     |     |     |     | m=dim | V(φ,⃗b,η)≥dim |     |     | V(φ,⃗b)=γ·m, |     | γ ∈Q∩(0,1]. |     |     |     |
| --- | --- | --- | --- | ----- | ------------- | --- | --- | ------------ | --- | ----------- | --- | --- | --- |
|     |     |     |     |       | R(x)          |     |     | Q(x)         |     |             |     |     |     |
V(φ,⃗b,η)
Take ρ ∈ (0,1] so that there exists a basis {g = B −ηA } of where φ∗A and φ∗B both individually
|     |     |     |     |     |     | i   | i   | i   |     |     |     | i   | i   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
converge on |z| < ρ. Consider b as in Theorem 2.1 such that A ,B satisfy (2.1). Assume that all g are
i i i
| holonomic. |     | Then |     |     |     |     |     |     |     |     |     |     |     |
| ---------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:82)(cid:82)
|       |     |     |     |     |                                               | log|φ(z)−φ(w)|µ |     |      | (z)µ | (w)  |     |     |     |
| ----- | --- | --- | --- | --- | --------------------------------------------- | --------------- | --- | ---- | ---- | ---- | --- | --- | --- |
|       |     |     |     |     |                                               | T2              |     | Haar |      | Haar |     |     |     |
| (2.4) |     |     |     | m≤  |                                               |                 |     |      |      |      |     | ,   |     |
|       |     |     |     |     | log|φ′(0)|−τ(b)−(1−γ)(2µ(η)−1−(1−γ)µ(η)−2)log |                 |     |      |      |      |     | 1   |     |
ρ
| conditionally |     | on  | the positive |     | denominator. |     |     |     |     |     |     |     |     |
| ------------- | --- | --- | ------------ | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

If we set µ(η)→∞ in (2.4), we recover (2.2). In particular, every qualitative irrationality proof by the holonomy
bounds method of Theorem 2.1 automatically refines via (2.4) to an explicit measure of irrationality. It must be
theextracoefficient2ofµ(η)−1
said, however, thatinthisformoftheresult, in(2.4)meansthat, whentheusual
Apéry limit works, Proposition 2.4 does not recover the most basic standard bound on the irrationality measure.
It remains an open problem to give an ε-improvement over the usual irrationality measure in every single case.
Remark 2.5. Consider the general denominator type as in [34, Thm 6.0.2 and 7.0.1], i.e., A i ,B i are of the
form
|     |     |     | ∞   |     |     | xn  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:88)
|     |     | a   | + a |                |     |                |     | , a ∈Z, |     |
| --- | --- | --- | --- | -------------- | --- | -------------- | --- | ------- | --- |
|     |     | i,0 |     | i,nnei[1,...,b |     | ·n]···[1,...,b |     | ·n] i,n |     |
|     |     |     |     |                |     | i,1            |     | i,r     |     |
n=1
|     |     | )∈Nm. |     | τ♯(e) |     |     |     |     |     |
| --- | --- | ----- | --- | ----- | --- | --- | --- | --- | --- |
where e=(e 1 ,...,e m Define as in [34, §6]. Then we have the following bound on µ(η):
(cid:82)(cid:82)
|       |     |                                                     |     |     | log|φ(z)−φ(w)|µ |     |      | (z)µ (w) |     |
| ----- | --- | --------------------------------------------------- | --- | --- | --------------- | --- | ---- | -------- | --- |
| (2.5) |     | m≤                                                  |     | T2  |                 |     | Haar | Haar     | .   |
|       |     | log|φ′(0)|−τ(b)−τ♯(e)−(1−γ)(2µ(η)−1−(1−γ)µ(η)−2)log |     |     |                 |     |      |          | 1   |
ρ
Proposition 2.4 is a special case, with K = Q and S = {v} a singleton, of Theorem 2.6 below. For our
more general setup, we consider a number field K together with a finite subset S ⊂ M of its places, whereby
K
K-rationalapproximations(sometimesrestrictedtobefromasubfieldofK)aretobemadesimultaneouslyinall
placesfromS. Weorganizethetargetsoftheapproximationintoa“soft” collectionη =(η ) oflocalelements
u u∈S
η ∈K ,whichintheorydonothavetoberelated,butinpracticealwayshavesomesortofstructuralconnection,
u u
although not always by a rule as simple as to take the u-embedding of an underlying element η ∈K. One central
example of this, which in a Kummer equivariant form occurs within the proofs of Propositions 3.3 and 3.4, is
similar to the equivariant setup [18, page 75] of Bombieri, van der Poorten, and Vaaler: the approximants β are
to be drawn from a subfield F ⊂ K, with K/F being Galois and the set S ⊂ M being Gal(K/F)-stable, and
K
the assignment u⇝η transforms according to a given projective representation π :Gal(K/F)→PGL (F).
u 2
Following the framework of André [2, § VIII] but now combined with axiomatics of Apéry limits, we consider
a collection (φ ) of analytic functions on an unspecified open neighborhood of D , with φ (z) = z for all
|     | v v∈MK |     |     |     |     |     |     |     | v v |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
but finitely many v; and a collection (ρ ) of radii ρ ∈ (0,1]. These data are to be used for imposing and
|     |     |     |     | u   | u∈S | u   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
controlling convergence properties of the formal functions in the Apéry limits method. Though one may consider
more general linear independence settings, the focus here on single Apéry limits, but used in a power system
| {1,H,...,Hk}, |     |     |     |     |     | ηj  | :=(ηj) |     |     |
| ------------- | --- | --- | --- | --- | --- | --- | ------ | --- | --- |
compels us to consider only the powers u∈S of the original Apéry limit, along with the
u
implied K-rational approximations βj. We define V({φ },{ρ },⃗b,η,ν) to be the formal1 K(η,x)-linear span of
|     |     |     |     |     |     | v         | u   |     |     |
| --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- |
|     |     |     |     |     |     | (cid:80)ν | ηjA |     |     |
all formal power series g ∈K(η) x of the form g(x)= j (x) such that:
j=0
(cid:74) (cid:75)
φ∗g φ∗A
1. For all u∈S, ∈M(D u ) is meromorphic on D u , and every individual j is convergent on |z| u <ρ u .
u u
| 2. For all | v ∈M   | ∖S, every       | individual |     | φ∗A       | is meromorphic |     | on D .                          |     |
| ---------- | ------ | --------------- | ---------- | --- | --------- | -------------- | --- | ------------------------------- | --- |
|            |        | K               |            |     | v j       |                |     | v                               |     |
|            |        |                 |            |     |           |                |     | (cid:80)∞ xnO K,S′              |     |
| 3. There   | exists | a finite subset | S′ ⊂M      |     | for which | A ,...,A       |     | ∈                               | .   |
|            |        |                 |            | K   |           | 0              | ν   | n=0 [1,...,b1·n]···[1,...,br·n] |     |
Theorem 2.6. Given (φ ) ,η = (η ) ,(ρ ) ∈ (0,1]S as above, consider r,µ ∈ N and, for
|     |     |     | v v∈MK |     | u   | u∈S u u∈S |     |     |     |
| --- | --- | --- | ------ | --- | --- | --------- | --- | --- | --- |
ν =0,1,...,µ, a vector⃗b ∈[0,∞)r, and a list of holonomic (over K(x)) elements
ν
|     |     |          |      |       |      | },⃗b ,η,ν)∖V({φ |     | },⃗b         |     |
| --- | --- | -------- | ---- | ----- | ---- | --------------- | --- | ------------ | --- |
|     |     | g ,...,g |      | ∈V({φ | },{ρ |                 |     | },{ρ ,η,ν−1) |     |
|     |     | ν,1      | ν,mν |       | v    | u ν             |     | v u ν        |     |
satisfyingconditions(1)–(3)above. Assumethetotality{g } ofthesem=m +...+m holonomic
|     |     |     |     |     |     | ν,i | 0≤ν≤µ,1≤i≤mν |     | 0 µ |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- |
functions to be K(η,x)-linearly independent, and order them in some arbitrary way. Consider for the chosen
ordering a denominators capping m×r-matrix b obeying the constraint spelled out in Theorem 2.1, and having
its k-th row vector dominate entrywise the⃗b-vector⃗b of the k-th function g .
|       |     |     |     |     |     | ν   |     | ν,i |                     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | ------------------- |
| 1This |     |     |     |     |     |     |     |     | (cid:80)ν jAj(x)∈Ku |
we take to mean to consider in every realization u∈S the Ku(x)-linear span of the power series j=0 ηu x .
simultaneously(cid:74) i(cid:75)n
A K(η,x)-linear dependence is defined to be a K(η,x)-linear form which evaluates to a Ku(x)-linear dependence
allplacesu∈S.
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

Consider a vector of exponents κ=(κ ) ∈RS subjected to the inequalities:
u u∈S >0
(cid:80) (cid:82)(cid:82) (cid:80)
log|φ (z)−φ (w)|µ + sup log|φ (z)|
m>
v∈MK,v|∞ T2
v
v v Haar v∈MK,v∤∞ z∈Tv v v
,
(cid:80) log|φ′(0)| −τ(b)− (cid:80) logρ−1+ ((cid:80) u∈S κu−(cid:80)µ ν=0 νmν/m)2
(2.6) v∈MK v u∈S u (cid:80) u∈S log κ ρ 2 u − u 1
logρ−1(cid:80) κ2
v
κ ≤
u v∈S logρ−
v
1
, ∀u∈S.
u (cid:80)
κ −
(cid:80)µ
νm /m
v∈S v ν=0 ν
Then there exists a constant C ∈R such that the following Diophantine property is in place:
>0
(2.7) For all β ∈K with height h(β)>C, there exists a place v ∈S where |η −β| ≥H(β)−κv.
v v
Remark 2.7. By Northcott’s theorem [23, Theorem 1.6.8], (2.7) is another way to say that all but finitely
many β ∈K have some v =v(β) where |η
v
−β|
v
≥H(β)−κv. As in Theorem 1.1, the point of writing it this way
is that C in our proof can readily be made explicit in terms of meromorphic presentations φ∗g =Ru /Vu and
u ν,i ν,i ν,i
φ∗A = Sv /Wv with Vv (0) = Wv (0) = 1 along with the data (cid:0) |η | ,κ ,ρ (cid:1) , b, sup log|Ru |,
v ν,i,j ν,i,j ν,i,j ν,i ν,i,j u u u u u∈S Tv ν,i
sup log|Vu|, sup log|Su |, and sup log|Wu | for all u ∈ S and v ∈ M (extending ρ := 1 to
v ∈ T M v ∖ ν S ,i ), in a Tv li ( n ρv e ) ar dep ν e , n i, d j ence on th T o v s ( e ρv f ) our sup ν r ,i e ,j ma uniformly in terms of t K he Chudnovsky v –Osgood
K
functionalbadapproximabilityconstantforthesystem{A }, asdiscussedin[34, §3.2]andboundedexplicitly
ν,i,j
by Chudnovsky’s [34, Theorem 3.2.10] in the case of a differentially closed system.
(cid:80)
Remark 2.8. Comparing to (2.2), the extra term subtracted off in the denominator of (2.6) is α −
u∈S u
(cid:0)(cid:80) κ −E (cid:1)2 / (cid:0)(cid:80) κ2/α (cid:1) ,whereα :=logρ−1,γ :=m /m with (cid:80)µ γ =1,E := (cid:80)µ νγ ∈[0,µ].
u∈S u u∈S u u u u ν ν ν=0 ν ν=0 ν
(cid:80)
The positivity of this term for the case κ > E follows by the Cauchy–Schwarz inequality. In the
u∈S u
proportionality regime κ := α T, the second condition in (2.6) is automatically fulfilled, and the subtracted
u u
term reduces to 2/(ET)−(E/T)2/( (cid:80) α ). This with T →∞ is how Theorem 2.6 subsumes Theorem 2.1.
u u
2.3 Proof of Theorem 2.6. We use the framework of Bost’s slopes method [25, §§4.1, 4.2]. Without loss
of generality upon permuting the columns of b, the indices u in the condition spelled out in Theorem 2.1 satisfy
i
u ≤u ≤...≤u . In our ordering, let us denote by g the i-th function {g }, and by ν(i) the index for which
1 2 r i ν,j
g ∈V({φ },{ρ },⃗b,η,ν(i))∖V({φ },{ρ },⃗b,η,ν(i)−1).
i v u v u
We present the argument in its qualitative form: assume for contradiction that the constant C does not
exist. This means there is some ε > 0 and an infinite sequence of β ∈ K with H(β) → ∞ along which
|η
u
−β|
u
<H(β)−κu+ε, simultaneously for all u∈S. (We shall let ε→0 at the end of the proof.) Consider the
following O -module of rank m(D+1):
K
(cid:77) r u (cid:77)h+1 1
E := y ·O [1/x] ,
D [1,...,u b D]···[1,...,u b D] i K ≤D
h+1 h+1 r r
h=0i=uh+1
where the orthogonal direct sum is in the category of Hermitian vector bundles over SpecO : for v ∤ ∞, the
K
vectorsy ,y x−1,...,y x−D areequippedwiththenorm∥y xk∥ :=max(|β| ,1)ν(i)(max log|φ | )k. Forv |∞,
i i i i v v Tv v v
the Hermitian metric is defined (as in [34, §§ 7.3.1, 7.3.3]) for s∈O [1/x] by ∥y s∥ :=max(|β| ,1)ν(i)∥s∥ ,
K ≤D i v v BC
where ∥·∥ signifies the Bost–Charles metric [26, §§ 8.2-8.3]. We use E to denote E with this Hermitian
BC D D
metric. Approximately speaking, we will choose an optimizing D in linear proportion with h(β) = logH(β).
This allows us to focus on D →∞ asymptotic estimates as we will let h(β)→∞ running along our sequence of
counterexamples β ∈K. It will be apparent from the local estimates that the argument is actually effective.
By the arithmetic Hilbert–Samuel theorem and a theorem of Bost and Charles [26, Theorem 5.4.1 and
Proposition 5.4.2], we have
   
m (cid:88) (cid:90)(cid:90) (cid:88) (cid:88) r
d(cid:100)egE D = 2  log|φ v (z)−φ v (w)|µ Haar + suplog|φ v | v+ u2 h b hD2
v|∞ T2 v v∤∞ Tv h=1
(cid:32) µ (cid:33)
(cid:88)
− νγ h(β)mD+o(D2+Dh(β)).
ν
ν=0
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

Write g (x) = (cid:80)µ ηjA (x). We evaluate E on y := (cid:80)µ βjA (x), and thus for h(β) ≫ 1 we obtain
i j=0 i,j D i j=0 i,j
an injective homomorphism ψ : E (cid:44)→ x−DK x . We filter x−DK x as x−DK x ⊇ x1−DK x ⊇ ... ⊇
D D
xn−DK x ⊇ ..., and we metricize the graded(cid:74)qu(cid:75)otients xn−DK x(cid:74)/x(cid:75)n+1−DK x(cid:74) b(cid:75)y ∥xn−D∥ (cid:74)=(cid:75) 1 for all
v
v ∈ M (cid:74) . (cid:75) We define E(n) := ψ−1(cid:0) xn−DK x (cid:1) . For each n ∈ N, t (cid:74) he (cid:75) evaluation (cid:74) m (cid:75) ap ψ induces an injective
K D D D
(cid:74) (cid:75) (cid:16) (cid:17)
homomorphism ψ(n) : E(n)/E(n+1) (cid:44)→ xn−DK x /xn+1−DK x . Therefore, rank E(n)/E(n+1) ∈ {0,1}. Let
D D D D D
(cid:110) (cid:16) (cid:17) (cid:111) (cid:74) (cid:75) (cid:74) (cid:75)
V := n∈N : rank E(n)/E(n+1) =1 . Wehave#V =rankE =m(D+1). BytheChudnovsky–Osgood
D D D D D
functional bad approximability theorem [34, Theorem 3.2.13], we have V ⊂{0,1,...,(m+δ)D} once δ >0 and
D
D ≫ 1.
δ
Bost’s slopes inequality in our setting gives d(cid:100)egE
D
≤ (cid:80)
n∈VD
(cid:80)
v∈MK
h
v
(ψ
D
(n)). We provide an upper bound
on each local evaluation height h (ψ(n)) as follows. For the ease of notation, we will adopt the convention that
v D
02 =0 and set ρ :=1, κ :=0, and η :=β for v ∈/ S. Write h (x):=f (x)−g (x)= (cid:80)µ (βj−ηj)A (x).
log1−1 v v v i i i j=0 i,j
Let L denote the line bundle O([0]) on P1 .
OK
Lemma 2.9. For v |∞, we have (here we can replace ε by 0 if v ∈/ S) the local evaluation height upper bound:
(cid:90)(cid:90)
h (ψ(n))≤−nlog|φ′(0)| +D log|φ (z)−φ (w)|µ +(−(κ −ε)h(β)+nlog(1/ρ ))++o(n).
v D v v v v Haar v v
T2
v
Proof. Forsimplicityofnotation,wedropvfromthesubscriptandset|β| :=max(|β|,1). Aneasyreduction,
+
see [34, Lemma 7.4.1], lets us to assume that all φ∗g ∈O(D), as well as all φ∗A ∈O(D ), are holomorphic on
i i,j ρ
their respective closed discs, rather than merely meromorphic on the open discs.
Given {P }m ⊂ K[1/x] with ∥y P ∥ ≤ 1, set s := (cid:80)m P f = c xn−D +..., which is a section of the
i i=1 ≤D i i i=1 i i n
line bundle L⊗D on the formal neighborhood of 0 in P1 ; we write s := (cid:80)m P g and s := (cid:80)m P h . Let
K 1 i=1 i i 2 i=1 i i
(h (φ(z)) denote the O(zn+1) truncation of the z-power series h (φ(z)). Note that xD ·s is a formal function
i ≤n i
on P1 and φ∗(xD ·s) = c φ′(0)nzn +.... The function F(z) := φ∗(xD ·s )+ (cid:80)m φ∗(xDP )·(h (φ(z)) is
K n 1 i=1 i i ≤n
holomorphiconDandhasthesamelowestordertermasφ∗(xD·s). Thereforelog|z−nF(z)|issubharmonic,and
(cid:90)
log|c |+nlog|φ′(0)|≤ log|F(z)|µ
n Haar
T
(cid:90)
≤ log sup {|φ∗(xDP )·φ∗g |,|φ∗(xDP )·(h (φ(z)) |}µ +O(1)
i i i i ≤n Haar
T 1≤i≤m
(cid:90)
≤ log sup {|φ∗(xDP )|·|β|ν(i)}µ +(−κh(β)+nlog(1/ρ))++O(1)
i + Haar
T 1≤i≤m
(cid:90) (cid:90)
=(−κh(β)+nlog(1/ρ))+− log∥φ∗x−D∥ µ + log sup ∥φ∗P ∥ ·|β|ν(i)µ +O(1)
φ∗L⊗D Haar i φ∗L⊗D + Haar
T T 1≤i≤m
(cid:90)(cid:90) (cid:90)
=(−κh(β)+nlog(1/ρ))++D log|φ (z)−φ (w)|µ + log sup ∥φ∗P ∥ ·|β|ν(i)µ +O(1).
v v Haar i φ∗L⊗D + Haar
T2 T 1≤i≤m
For the third inequality, note that on T,
|φ∗g |·|β|−ν(i) =O(1), |(h (φ(z)) |·|β|−ν(i) =O (cid:0) |β−η| max |b | (cid:1) =O(H(β)−κ+ερ−n),
i + i ≤n + i,j,l
0≤l≤n,1≤i≤m,0≤j≤µ
where b is the zl-coefficient of φ∗A . At the fourth and the fifth lines, by a mild abuse of notation upon
i,j,l i,j
embedding by the given v : K (cid:44)→ C, we use L to denote the line bundle L equipped with the Bost–Charles
C
Hermitian metric as in [34, § 7.3.1] (i.e., we ignore all other places, only focus on v :K (cid:44)→C). The final equality
is a computation due to Bost and Charles performed in [34, (7.3.5), (7.4.3)].
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

(cid:90)
It remains to bound log sup ∥φ∗P ∥ ·|β|ν(i)µ under the condition logsup ∥y P ∥≤0:
i φ∗L⊗D + Haar 1≤i≤m i i
T 1≤i≤m
(cid:90) (cid:90)
log sup ∥φ∗P ∥ ·|β|ν(i)µ ≤log sup ∥φ∗P ∥ ·|β|ν(i)µ
i φ∗L⊗D + Haar i φ∗L⊗D + Haar
T 1≤i≤m T1≤i≤m
(cid:90) m m (cid:90)
≤log (cid:88) ∥φ∗P ∥ ·|β|ν(i)µ =log (cid:88) ∥φ∗P ∥ ·|β|ν(i)µ
i φ∗L⊗D + Haar i φ∗L⊗D + Haar
Ti=1 i=1 T
≤log sup ∥y P ∥+logm+o(n)≤o(n).
i i
1≤i≤m
The estimate for v ∤ ∞ is similar, with the subharmonicity of log|z−nF(z)| being replaced by the maximum
principle for z−nF(z). Summing the local estimates we derive for the n-th global evaluation height:
r
(cid:88) h (ψ(n))= (cid:88) b max{n,u D}−n (cid:88) log|φ′(0)| +D (cid:88) suplog|φ |
v D h h v v v v
v∈Mfin h=1 v∈Mfin v∈Mfin
Tv
K K K
+ (cid:88) (n log(1/ρ )−(κ −ε)h(β))++o(n).
u u
u∈S
Weplugourestimatesofd(cid:100)egE
D
andh
v
(ψ
D
(n))intotheslopesinequalityd(cid:100)egE
D
≤ (cid:80)
n∈VD
(cid:80)
v∈MK
h
v
(ψ
D
(n)). The
optimal choice of D for a given h(β) is found by minimizing
(cid:32) µ (cid:33) (cid:90) m
(cid:88) (cid:88)
(2.8) νγ mh(β)/D+ max{0,t logρ−1−(κ −ε)h(β)/D}dt.
ν u u
ν=0 u∈S 0
Set q := h(β)/D, χ := (κu−ε)q for ρ < 1, and χ := 0 otherwise. Later we will pick q so that χ ≤ m for all
u logρ−
u
1 u u u
u∈S. Under this condition χ ≤m, a direct computation transforms (2.8) into
u
(cid:32) (cid:88) µ (cid:33) (cid:88) (cid:18) m2−χ2 (cid:19)
νγ mq+ u logρ−1−(κ −ε)(m−χ )q
ν 2 u u u
ν=0 u∈S
= (cid:32) (cid:88) (κ u −ε)2 (cid:33) q2 − (cid:32) (cid:88) (κ −ε)− (cid:88) µ νγ (cid:33) mq+ (cid:32) (cid:88) logρ−1 (cid:33) m2 ,
logρ−1 2 u ν u 2
u∈S u u∈S ν=0 u∈S
(cid:80)
(κ −ε)−
(cid:80)µ
νγ
Thisisaquadraticforminq,withminimumtakenatq := u∈S u ν=0 ν m.Notethatthecondition
(cid:80) (κv−ε)2
u∈S logρ−
u
1
χ <m does indeed follow from (2.6) for ε sufficiently small.
u
Now we let h(β)→∞ and take D :=⌊qh(β)⌋. The leading (order D2) terms in the slopes inequality give
 
m 2 2  (cid:88) log|φ′ v (0)| v −τ(b)− (cid:88) logρ− u 1+ (cid:0)(cid:80) u∈S (κ (cid:80) u −ε) (κ − u− (cid:80) ε) µ ν 2 =0 νγ ν (cid:1)2 
v∈MK u∈S u∈S logρ−
u
1
 
m (cid:88) (cid:90)(cid:90) (cid:88)
≤ 2  log|φ v (z)−φ v (w)|µ Haar + sup log|φ v | v,
v|∞ T2 v v∤∞ z∈Tv
which with ε→0 converges to the thesis of the theorem.
3 A dihedral method. We begin by recalling the classical hypergeometric method [54, ch. 1, § 3], by
whichThueoriginallyprovedhisineffectivefinitenesstheoremontheintegersolutions(X,Y)∈Z2 oftheequation
aXr−bYr =c for r ≥3 and a,b,c∈Z∖{0}. The hypergeometric equation with three parameters α,β,γ is the
second-order linear ODE
d2F dF
x(x−1) +((α+β+1)x−γ) +αβF =0,
dx2 dx
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

with one solution, regular at the singular point x=0, being given by the power series
|     |       |     | (cid:20) | (cid:21) | ∞        |                                   |                  |     |     |     |     | xk  |     |
| --- | ----- | --- | -------- | -------- | -------- | --------------------------------- | ---------------- | --- | --- | --- | --- | --- | --- |
|     |       |     | α        | β        | (cid:88) | α(α+1)···(α+k−1)·β(β+1)···(β+k−1) |                  |     |     |     |     |     |     |
|     | F(x)= |     | F        | ;x       | :=       |                                   |                  |     |     |     |     | .   |     |
|     |       |     | 2 1      | γ        |          |                                   | γ(γ+1)···(γ+k−1) |     |     |     |     | k!  |     |
k=0
A well-known fact going back to Gauss and Jacobi [48, page 160] is that the Hermite–Padé approximants to
|     |     |     |     |     |     |     | (cid:104) | (cid:105) |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | --------- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     |     | α 1;x     |           |     |     |     |     |     |
the hypergeometric functions of the special form 2 F 1 are all explicitly given in terms of hypergeometric
γ
|     |     |     |     |     |     |     |     |     |     |     |     | (cid:2)1 1;x (cid:3) |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------------------- | --- |
polynomials themselves. This applies in particular to the logarithm function log(1−x)=−x· F as well
|                 |     |           |        |     |           |             |     |       |     |     |     | 2 1 2 |     |
| --------------- | --- | --------- | ------ | --- | --------- | ----------- | --- | ----- | --- | --- | --- | ----- | --- |
|                 |     |           | (1−x)ν |     | (cid:2)−ν | 1;x (cid:3) |     |       |     |     |     |       |     |
| as the binomial |     | functions |        | =   | 2 F 1     | , and       | we  | have: |     |     |     |       |     |
1
|     |     | (cid:20) −ν−n | −m  | (cid:21) |     | (cid:20) | ν−m | −n  | (cid:21) |     |     |     |     |
| --- | --- | ------------- | --- | -------- | --- | -------- | --- | --- | -------- | --- | --- | --- | --- |
−(1−x)ν
|       | 2 F 1  |                   |         | ;x              |     | · 2 F 1 |          | ;x     |                   |         |                   |     |     |
| ----- | ------ | ----------------- | ------- | --------------- | --- | ------- | -------- | ------ | ----------------- | ------- | ----------------- | --- | --- |
|       |        | −m−n              |         |                 |     |         | −m−n     |        |                   |         |                   |     |     |
| (3.1) |        | (cid:0)           | (cid:1) |                 |     |         |          |        | (cid:0)           | (cid:1) |                   |     |     |
|       |        |                   | n+ν     | (cid:20) −ν+m+1 |     | n+1     | (cid:21) |        |                   | n+ν     |                   |     |     |
|       | =(−1)m | m+n+1             |         |                 |     |         | xm+n+1   | =(−1)m | m+n+1             |         | xm+n+1+O(xm+n+2). |     |     |
|       |        | (cid:0)m+n(cid:1) |         | 2 F 1           |     |         | ;x       |        | (cid:0)m+n(cid:1) |         |                   |     |     |
m+n+2
|     |     |     | m   |     |     |     |     |     |     | m   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In a famous paper [4] in 1964 preceding his first general lower bounds on linear forms in logarithms of algebraic
numbers, Baker followed the method of Thue and Siegel [57] to establish the explicit Diophantine inequality
| √   |     |     |     |     |     |     |     |     |     |     |     | √   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
10−6q−2.955
|32 − p/q| > by considering the sequence of rational approximations to 32 obtained from the
specializations m = n, ν = 1/3, and x := 3/128 in (3.1). A crucial point of the numerology is that the linear
√
|     |     |     |     | (cid:112) |     | (5/8)32 |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
forms thus specialized in 1 and 3 1−3/128 = have exponentially small denominators, for instance of
(cid:0)2n(cid:1)
the form 27n3⌊n/2⌋. More in line with the Apéry limits method and our holonomy bounds, the generating
n
function of those linear forms is a G-function in the sense of Siegel [69, § VII, page 43], obeying a certain third-
|     |     |     |     |     |     |     | (cid:110) | (cid:0) (cid:112) |     | (cid:1)−2 | (cid:111) |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | ----------------- | --- | --------- | --------- | --- | --- |
orderlinearhomogeneousODEonthedomainP1∖ 0,∞, (1± 1−3/128)/2 ,overconvergentatthefirst
(cid:112) 1−3/128)/2)−2
singularity ((1+ ≈1.012, and, as a result, holomorphic all the way up to the next singularity
(cid:112)
((1− 1−3/128)/2)−2 ≈ 28784.766. Chudnovsky’s improvements in [38] came from a close study of which
(cid:0)2n(cid:1)
primes dividing actually appear in the denominator, and therefore to compute the exact asymptotics of the
n
true denominator. In more recent times, Bennett has refined the hypergeometric method, improving [11] Baker’s
√
example to the clean bound |32−p/q| > q−2.5/4, and establishing in collaboration with de Weger the striking
theorem [12, 13] that for every r ≥3 and a,b∈Z the original Thue equation aXr−bYr =1 has not more than
one solution in positive integers (X,Y) ∈ N2 (in particular, by bridging the gap to the wholly complementary
| range of | applicability | of  | the theory | of  | linear | forms in | logarithms). |     |     |     |     |     |     |
| -------- | ------------- | --- | ---------- | --- | ------ | -------- | ------------ | --- | --- | --- | --- | --- | --- |
3.1 Multivalence. The behavior of the generating functions of the m = n diagonal specializations of
the Hermite–Padé forms (3.1)—namely, that they are holonomic and overconvergent at the smallest non-zero
singularity—exemplifies the mechanism of overconvergence for Apéry limits described in subsection 2.1. Follow-
ing [34], we seek to continue the traditional hypergeometric method by considering the analytic continuations
of these functions beyond their convergence discs. Ideally, we can find conformally large, possibly multivalent
analytic mappings φ : (D,0) → (C,0), and then apply our holonomy bounds. To obtain better multivalence
properties, it turns out to be advantageous to ignore the arithmetic denominator savings in [38], and instead
take the generating function of (3.1) after first clearing through the binomial coefficient. For ν ∈Q—as it turns
√
|     |     |     |     |     |     |     |     |     |     | P1  | ∖(cid:8) | 1−x)/x)2,∞ | (cid:9) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | ---------- | ------- |
out—we obtain an algebraic (dihedral) generating function on the domain y ∈ ((1±
(y =0 is no longer a singularity!). We have the clean hypergeometric polynomial generating function identity
|     |     |     | ∞        | (cid:20) |     | (cid:21)(cid:18) |     | (cid:19) |         |     |     |     |     |
| --- | --- | --- | -------- | -------- | --- | ---------------- | --- | -------- | ------- | --- | --- | --- | --- |
|     |     |     | (cid:88) | −ν−n     |     | −m               | m+n |          | (1−xy)ν |     |     |     |     |
|     |     |     |          | F        |     | ;x               |     | ymzn     | =       |     | .   |     |     |
2 1
|     |     |     |     |     | −m−n |     | m   |     | 1−y−z+xyz |     |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --------- | --- | --- | --- | --- |
m,n=0
On the m=n diagonal, this gives, by a standard Cauchy integral (over a “vanishing cycle” [44, 41]):
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

Proposition 3.1. For ν ∈Q rational of denominator r, the functions
∞ n (cid:26) (cid:18) (cid:19) (cid:27)
(cid:88)(cid:88) (n−ν)(n−1−ν)···(k+1−ν) n+k
A (x,y):= (−x)n−k yn
ν (n−k)! k
n=0k=0
∞ (cid:20) (cid:21)(cid:18) (cid:19)
(cid:88) −ν−n −n 2n
(3.2) = F ;x yn ∈Z y,xy/r2 ,
2 1 −2n n (cid:74) (cid:75)
n=0
∞ (cid:20) (cid:21)(cid:18) (cid:19)
(cid:88) ν−n −n 2n
B (x,y):=A (x,y)= F ;x yn ∈Z y,xy/r2
ν −ν 2 1 −2n n (cid:74) (cid:75)
n=0
are algebraic functions of y over Q(x), with Galois group the spherical triangle group of signature (2,2,r), that
is D , if r is odd, and D , if r is even. They form a C-basis of y =0 formal solutions to the second-order linear
r r/2 √
ODE of “associated Legendre kind” on y ∈P1∖(cid:8) ((1± 1−x)/x)2,∞ (cid:9) :
d2f df
(3.3) (1−4y+2xy+x2y2) +3(x2y+x−2) +x2(1−ν2)f =0.
dy2 dy
Another C-basis of solutions to (3.3) are the basic dihedral functions
(cid:16) (cid:17) (cid:16) (cid:17)
cos ν arccosx2 √ y+x−2 sin ν arccosx2 √ y+x−2
2 1−x 2 1−x
(3.4) and .
(cid:112) (cid:112)
1−4y+2xy+x2y2 1−4y+2xy+x2y2
For|x|≤1,theparticularlinearcombinationB (x,y)−(1−x)νA (x,y)spanstheone-dimensionalC-vectorspace
ν ν √
of solutions of (3.3) that are regular (“overconverge”) at the singularity y = ((1− 1−x)/x)2. The functions
A (x,y),B (x,y) of (3.2) have the property that, at every finite place v ∈ Mfin when x ∈ Q is
ν ν Q(x,(cid:81) p1/(p−1))
p|r−1
algebraic, they map the closed v-adic disc |y| ≤max(1,|x| )−1|r (cid:81) p1/(p−1)| to the closed unit disc |Y| ≤1.
v v p|r v v
√
The local monodromies of (3.3) are Z/2Z at the finite singularities y = ((1 ± 1−x)/x)2, and Z/rZ
at y = ∞. We take up David and Gregory Chudnovskys’ arithmetic algebraization method [37] for cases of
Grothendieck’s p-curvature conjecture (as extended by André [2, §§ 1.2–1.4] and Bost [25] when the monodromy
group is a priori virtually solvable). The exponential map to a commutative algebraic group gives rise [55] to
certain entire meromorphic resolutions φ (generally in several variables) of growth order ≤2. One then exploits
these resolutions to prove algebraicity (under the running hypotheses) in a manner similar to that of section 2.
In our situation, we have an a priori algebraic function H = B−ηA with holonomic rank 2, but one of a high
√
algebraicity degree ∈{r,2r}, with an algebraic Apéry limit of the form η = ra (if we specialize x:=1−a with
a∈Q); and we can take the entire map φ∈O(C) to be holomorphic in just one single variable, and with growth
order 1 (for A and B simultaneously), or 1/2 (for the overconvergent combination H := B −ηA). This pair
of maps is universal for the general (“spherical triangle type (2,2,∞)”) ODE on P1 ∖{α,β,∞} having order 2
local monodromies around the two finite singularities α and β. The latter map—crucially for our application,
of growth order strictly < 1—has never apparently been considered in this circle of problems before. In these
arrangements, even though both our functions as well as our Apéry limits are a priori algebraic, we continue to
get striking conclusions when we apply the Diophantine extensions in section 2 of the holonomy bounds to the
case of the system {1,H,H2,...,Hk}, for an optimal choice of the power k < r. We can write down explicit
entire holomorphic maps φ that apply to every local system of ramification type (2,2,•) on P1∖{α,β,∞}, as
follows:
Lemma 3.2. Let α ̸= β, and let f ∈ C x be a holomorphic function germ which analytically continues as a
meromorphic function along all paths in P1(cid:74)∖(cid:75){α,β,∞}, with monodromy of order 2 around both α and β.
(cid:18) (cid:18) (cid:19)(cid:19) (cid:18) (cid:19)
α+β z (cid:112) z
1. ψ∗ f ismeromorphiconC, whereψ (z)= · 1−cosh √ + αβ·sinh √ =z+....
α,β α,β 2 αβ αβ
2. Suppose moreover that f extends analytically at z = α along some path γ from 0 to α. Then, for some
√ √
1 β+ α
choice of u with u:= log√ √ and tanh2(u)=α/β, the pullback φ∗ f is meromorphic on C, where
2 β− α α,β
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

|     |       |     |     |          |     |  (cid:16)(cid:112) |                |     | (cid:17)2 |     |     |
| --- | ----- | --- | --- | -------- | --- | ------------------- | -------------- | --- | ---------- | --- | --- |
|     |       |     |     |          |     | sinh                | u(u−ztanh(u)/α |     |            |     |     |
|     |       |     |     | (z)=α1− |     |                     |                |     | =z+...    |     |     |
|     | (3.5) |     |     | φ        |     |                     |                |     |            |     |     |
|     |       |     |     | α,β      |     |                    | sinh2(u)       |     |           |     |     |
The entire holomorphic maps ψ and φ have growth orders 1 and 1/2, respectively.
|     |     |     |     | α,β |     | α,β |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:112)
If |α| < |β|, and the path γ lies within the disc of radius |α|, then one can take u = tanh−1( α/β)
to be given by the corresponding convergent power series. Lemma 3.2 can be verified by an elementary but
unenlightening calculation, so instead we give some hints as to where these formulas come from. For the first
claim, we can pull back via a quadratic map ramifying over α and β, and thus reduce to the case P1∖{1,∞}
withmonodromyZanduniversalcoveringmapψ(cid:101)(z)=1−e−z. Forthesecondclaim, thereisauniquequadratic
maph:P1 →P1 withh(z)=z+O(z2)thatramifiesover{β,∞}, soh−1(∞)={∞}andtheorder2singularity
at β is resolved; explicitly, h(z)=z−z2/(4β). Let h−1(α)={α ,β(cid:101)}. The overconvergence along γ pulls back to
(cid:101)
ofh∗f
an overconvergence alonga path γ (cid:101) from0 to α (cid:101) (which distinguishes α (cid:101) from β(cid:101)). Moreover, themonodromy
isonceagainoftype(2,2,•). Onecannowsuccessivelyiteratethesequadraticmaps, andthelimitconverges—in
| some | neighborhood | of  | z =0—to | φ   | (where | the choice | of γ | determines | u). |     |     |
| ---- | ------------ | --- | ------- | --- | ------ | ---------- | ---- | ---------- | --- | --- | --- |
α,β
3.2 An effective irrationality type for high order roots. Whereas the x = −1/n specialization
| √   |     |     |     |     |     |     |     |     | (cid:112) |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- |
to r1−x in (3.1) directly constructs a sequence of rational approximations to r 1+1/n which converge fast
enough to supply an effective irrationality measure µ → √ 2 in the limit n ≫ r 1, historically it was not easy to
obtain any nontrivial effective irrationality measure for r2 for large r. This had to wait until 1971 with the first
√
of Baker’s Sharpening series of papers [5]. The asymptotic bound µ (r2) ≪ logr in [6] is, up to the absolute
eff
constant, still the state-of-art today. But Theorem 2.6 with the dihedral algebraic construction work together to
|     |     |     |     |     |     | √   | (cid:112) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |
directly supply a sub-Liouville effective bound µ (r2)≪ r(logr)3. This irrationality measure is essentially of
eff
(cid:112)
Siegel’sstrength,butitiseffective,andappliesjustaswelltoanybinomialalgebraicnumber r a/b. Inaway,our
√
argument effectivizes Mahler’s explicit Hermite–Padé treatment [53] of Siegel’s [56] ineffective exponent 2 r for
(cid:112)
the particularcase of binomialnumbers r a/b with0<a<b. Thue, Siegel, andMahler worked with the explicit
type I Hermite–Padé form directly for the extended binomial system {1,(1−x)1/r,...,(1−x)k/r} and, with
an optimal choice of k < r, specialized x := 1−aqr/bpr ≈ 0 for a hypothetical exceptionally good “anchoring”
|     |     |     |     |     |     | 0   | 0   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:112)
approximationp /q ≈ r a/b. ByBaker’stheorem,sucha“Thueghostlever” p /q isknowntonot exist,andthis
|     |     | 0 0 |     |     |     |     |     |     | 0 0 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
istheultimatesourceoftheineffectivityinthewholeThueparadigm. Incontrast,weworkwiththe“dual” system
{1,H,...,Hk}whereH isthedihedralalgebraicgeneratingfunctionoftheHermite–Padéformsof{1,(1−x)1/r},
specializeddirectlyattherequisitepointx=1−a/b∈(0,1)∩Q. Thegrowthpropertiesoftheentiremultivalent
maps of Lemma 3.2 (2) are restricted to a suitable choice of radius, and input into Proposition 2.4. The ensuing
holonomyboundenablesustomakeachoiceofk =m−1closelysimilartoSiegel’s(and,byextension,Mahler’s)
optimizing choice, but now the Diophantine bound is effective as we have used the multivalence of φ , in place
α,β
of the ghost Thue lever √0 p /q 0 , for increasing the overconvergence as far as possible.
Concretely in our r2 example, consider H(y) := B (−1,y)−21/rA (−1,y) ∈ Q y +21/rQ y from
|     |     |     |     |     |     |     | 1/r |     | 1√/r     |                   |          |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----------------- | -------- |
|     |     |     |     |     |     |     |     |     | (cid:74) | (cid:75) (cid:74) | (cid:75) |
Proposition 3.1, √ where the corresponding ODE has singularities at α=3−2 2 (the overconvergent singularity)
and β = 3+2 2. With K = Q, we have b = 0, and the p-adic convergence radii have R = 1, for p ∤ r, and
p
| (cid:81) R−1 |     | (cid:81) p1/(p−1). |     |       | (cid:80) |          |       | (cid:80) | logp             |        |        |
| ------------ | --- | ------------------ | --- | ----- | -------- | -------- | ----- | -------- | ---------------- | ------ | ------ |
|              | =   | r                  |     | Hence |          | logR p = | −logr | −        | ≥ −logr −loglogr | −O(1). | At the |
| p|r          | p   | p|r                |     |       | p∈Mfin   |          |       | p|r      | p−1              |        |        |
Q
Archimedean place, we select the map φ ∞ (z)=φ(z):=φ α,β (Rz) where φ α,β is given by (3.5). Conditionally on
k < r and the positive denominator, and making use both of the explicit formula (3.5) and its low asymptotic
| growth | order | of 1/2, | our holonomy |     | bound | reads |     |     |     |     |     |
| ------ | ----- | ------- | ------------ | --- | ----- | ----- | --- | --- | --- | --- | --- |
√
R
| (3.6) |     |     |     | k+1≪ |                   |     |     |         | √ .       |     |     |
| ----- | --- | --- | --- | ---- | ----------------- | --- | --- | ------- | --------- | --- | --- |
|       |     |     |     |      | logR−log(rlogr)−c |     |     | −(c k/µ | (r2))logR |     |     |
|       |     |     |     |      |                   |     | 0   | 0       | eff       |     |     |
|       |     |     |     |      | √                 |     |     |         |           | √   |     |
(r2)≪ (cid:112) r(logr)3.
The choices R:=c 1 rlogr and k :=c 2 rlogr give an effective measure of irrationality µ eff √
ThiscomputationextendsdirectlytotheK-relativeirrationalitymeasuresofarbitraryroots rafromelements
a ∈ K. But to get to Theorem 1.1 by Bombieri’s elementary geometry of numbers reduction in section 4,
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

we need a bound that has Waldschmidt’s feature of remaining asymptotically sub-Liouville in the uniformity
range r ≫ 1 + h(a), as in Bombieri’s [17, Theorem 1]. The best such bounds [61, 46, 36] have the form
−d4hmax(1,log(r/h)),
|loga−rlogb| u ≫ pv with d = [K : Q], h = 1+h(a), and a tower u | v | p v of places
with u ∈ M √ , p ∈ M . However, any effective bound of the shape ≫ −r/g(r/h) with g(t) = g (t) → ∞
|     | K(ra) |     | v   | Q   |     |     |     |     |     |     |     | √ K,v |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
t/(logt)7,
is sufficient. (The papers [17, 21, 22] on the Thue–Siegel principle reach a g(t) proportional to logt,
andt/(logt)5, respectively.) OurmethodwithapplyingthearithmeticholonomyboundstoProposition3.1leads
1 d(logt)−3,
quite straightforwardly to a bound with g(t) = t2 at least under the assumption — entirely harmless
| for the | application | to  | Theorem | 1.1 | — that | r factorizes | suitably. |     |     |     |     |     |
| ------- | ----------- | --- | ------- | --- | ------ | ------------ | --------- | --- | --- | --- | --- | --- |
The above example and computation, contained in the next proposition as the special case K = Q, l = 1,
anda=2,extendswithWaldschmidt’suniformityasfollows. Inthefollowing,weconsidera∈K inourarbitrary
number field K. We write d:=[K :Q], and we consider two alternatives on the place v ∈M .
K
√
Proposition 3.3 (Archimedean case). Let l,s∈N and r =ls. For every place u|v of K(ra),
|     |     |     |     | √   |     | (cid:0) |     |     | (cid:1) |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | --- | ------- | --- | --- | --- |
(3.7) log|ra−b| ≫ − 1+h(a1/r)+h(b) eh(a)/llsd+ d 1(logs) 2 d + 1 ,
|           |          |          |     |     | u      | d           |     |     |     |     | d + 1 |     |
| --------- | -------- | -------- | --- | --- | ------ | ----------- | --- | --- | --- | --- | ----- | --- |
| holds for | all b∈K, | provided |     | s≥c | 3 . In | particular, |     |     |     |     |       |     |
√
| (3.8) |     |     |     | µ   |         | (ra)≪ | eh(a)/lls[K | [K :Q | ] 1(logs) | 2 [ K : Q ] + 1 . |     |     |
| ----- | --- | --- | --- | --- | ------- | ----- | ----------- | ----- | --------- | ----------------- | --- | --- |
|       |     |     |     |     | eff,K,u |       | d           | :Q ]+ |           | [ K : Q ] + 1     |     |     |
Proof. Wedescribethebasicidea,whoseproperdetailisdeferredtoasubsequentpublication. Byastandard
reduction, we may replace a by a±m for some 1 ≤ m ≤ 6 so that |1 − a1/l| ≤ 1. Apply Proposition 3.1
u
a1/l
to the exponent ν := 1/s and the specialization x := 1 − of height h(a)/l + O(1). With H :=
|     |     |     | √   |     |     |     |     | √   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
B (1 − a1/l,y) − raA (1 − a1/l,y) ∈ K[a1/l] y + raK[a1/l] y , we apply Theorem 2.6 to the system
| 1/s           |     |     | 1/s |     |     |     |                   |     |                   |     |     |     |
| ------------- | --- | --- | --- | --- | --- | --- | ----------------- | --- | ----------------- | --- | --- | --- |
| {1,H,...,Hk}, |     |     |     |     |     |     | (cid:74) (cid:75) |     | (cid:74) (cid:75) |     |     |     |
changing the variable notation x o f s ection 2 to ou r p resent variable y, and working over the
number field K′ :=K(a1/l) to replace the field denoted K there. The extension K′/K has degree at most l. At
√
ea ch place w ∈M extending v, we select η :=ζ ra for the l-th root of unity ζ =ζ for which the w-place of
| √   |     | K′  |     | √   |     | w   |     |     |     |     | w   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ζ raisequaltotheu-placeof ra. Hereagain,k <sisaparametertooptimize. Withα,β ∈CthedihedralODE
singularities, we take the map φ (z):=φ (R2z) of Lemma 3.2, for w |v, and the map φ (z):=ψ (Rz), for
|     |     |     |     | w   |     | α,β |     |     |     |     |     | w α,β |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
∤v.
the other Archimedean places w This time the holonomy quotient (3.6) reads (upon a positive denominator):
R
| (3.9) |     | k+1≪ |                      |     |     |     |           |     |     |           | √         | .   |
| ----- | --- | ---- | -------------------- | --- | --- | --- | --------- | --- | --- | --------- | --------- | --- |
|       |     |      | d+1logR−log(slogs)−c |     |     |     | −h(a)/l−c |     | −(c | kl/µ      | (ra))logR |     |
|       |     |      |                      | d   |     |     | 0         |     | 4   | 4 eff,K,u |           |     |
√
The similar choices of R and k as in the r2 illustrative example now lead directly to the bound (3.8). The
uniform dependence on the height h(a) is traced back to the dependence of the constant C in Theorem 2.7.
In the nonarchimedean case we have a closely similar bound, now based on an Archimedean multivalence
in Lemma 3.2 together with the special circumstance of Teichmüller representatives: lim apn ∈ µ (K ), if
|          |          |                |     |      |     |     |     |     |     |     | n→∞ | p∞ v |
| -------- | -------- | -------------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- | ---- |
| p is the | residual | characteristic |     | of K | v . |     |     |     |     |     |     |      |
Proposition 3.4 (Nonarchimedean case). Let p = p be the residual characteristic of v and h ∈ [1,r/e] a
|     |     |     |     |     |     |     |     | (cid:112) v |     | √   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
parameter. Consider r =ls with l≡1 mod p, where s≍ r/h and l≍ rh. Then, for all a∈K with h(a)≤h,
√
| and at | every | place u|v | of  | K(ra), |     |     |     |     |     |     |     |     |
| ------ | ----- | --------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
√
2d − 1 log2(r/h).
| (3.10)          |     |         |      |     | µ eff,K,u | (ra)≪ | v,d h(r/h) | 2   | d   |     |     |     |
| --------------- | --- | ------- | ---- | --- | --------- | ----- | ---------- | --- | --- | --- | --- | --- |
| More precisely, |     | for all | b∈K, | the | condition | r ≥c  | h implies  |     |     |     |     |     |
5
|        |     |     |           | √   |     |         | √            |     |         |                   |     |     |
| ------ | --- | --- | --------- | --- | --- | ------- | ------------ | --- | ------- | ----------------- | --- | --- |
|        |     |     |           |     |     | (cid:0) |              |     | (cid:1) | 2d − 1 log2(r/h). |     |     |
| (3.11) |     |     | log|ra−b| |     | ≫   | −       | 1+h(ra)+h(b) |     | h(r/h)  | 2 d               |     |     |
|        |     |     |           |     | u   | v,d     |              |     |         |                   |     |     |
Proof. We indicate only a brief guideline. A standard reduction allows us to assume that (1−a)/p is an
:=pn
algebraicp-integer. Writeq withnaparameter,andapplyProposition3.1totheexponentν :=1/(qs)and
the specialization x:=1−aq/l, with |x| ≤|q| for all w |p, and of height qh(a)/l+O(1). As in subsection 5.2
w w
below, the multivalence input will be Archimedean with a choice of radius R, this time applied to a map
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

fromLemma3.2(1)atallArchimedeanplaces. Nowtheholonomyquotientreads(uponapositivedenominator):
R+d−1logq
| (3.12) |     | k+1≪ |     |                           |     |     |     |             |     |           | √         | .   |     |
| ------ | --- | ---- | --- | ------------------------- | --- | --- | --- | ----------- | --- | --------- | --------- | --- | --- |
|        |     |      | v,d | logR+d−1logq−log(slogs)−c |     |     |     | −qh(a)/l−(c |     | kl/µ      | (ra))logq |     |     |
|        |     |      |     |                           |     |     |     | 6           |     | 6 eff,K,u |           |     |     |
(cid:112)
Select q ≍ s ≍ r/h, so that qh(a)/l ≪ 1, and R ≍ (slogs)/q1/d ≍ s1−1/dlogs. With k := ⌊c s1−1/dlogs⌋
|     | p   |     |     |     |     |     | c6  |     |     |     |     | 7   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
the holonomy bound (3.12) amounts to (3.10). The refinement to (3.11) is once again routine from tracking the
constant C in Theorem 2.7, as we will do in proper detail in a subsequent paper.
3.3 A new proof of the transcendence of π and other logarithms. If we take the ν → 0 limit
of (3.3), we obtain an ODE whose solutions are given by A(x,y) := (cid:0) 1−4y+2xy+x2y2(cid:1)−1/2 and B(x,y) :=
|     |     | (cid:16) | (cid:16) |           |               |     | (cid:17) (cid:17) |     |     |     |     |     |     |
| --- | --- | -------- | -------- | --------- | ------------- | --- | ----------------- | --- | --- | --- | --- | --- | --- |
|     |     |          |          | (cid:112) | 1−4y+2xy+x2y2 |     |                   |     |     |     |     |     |     |
2A(x,y)log 1−x 1+xy− /2 , and such that H :=B(x,y)−log(1−x)A(x,y) is the
y-generatingseriesofthediagonalHermite–Padéapproximantsofthelogarithmfunction[34,§3.3.7]. √ Thedomain
y ∈ P1 ∖{((1± 1−x)/x),∞} and overconvergence property of H are exactly the same as in the discussion
with the algebraic dihedral functions in subsection 3.1, but now H is a transcendental function with an infinite
∼
dihedralmonodromyD ∞ =(Z/2Z)∗(Z/2Z), andcorrespondinglyB ∈Q[x] y has[1,...,n]typedenominators.
Examining the analog of the holonomy quotients (3.9) and (3.12) leads in(cid:74)th(cid:75)is context to a new proof of the
×∖{1}(cid:44)→C
transcendence of the complex and p-adic logarithms loga at all algebraic arguments a=1−x∈Q
×∖µ
or a ∈ Q p∞ (cid:44)→ C with |1−a| < 1. We illustrate this on the case of π (with x = 2). Replacing y by iz,
|     |     |     | p   |     | p   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
we apply the dihedral method to H(z):=B(z)−πA(z) on z ∈P1∖{−1/2,1/2,∞}, where:
znZ
(cid:88)
| (3.13) |     |     | A(z):=(1−4z2)−1/2 |     |     | ∈Z z | , B(z):=−2A(z)arcsin(2z)∈ |     |     |     | .   |     |     |
| ------ | --- | --- | ----------------- | --- | --- | ---- | ------------------------- | --- | --- | --- | --- | --- | --- |
[1,...,n]
(cid:74) (cid:75)
n≥0
If π were contained by some number field K of some degree d, the system {1,H,...,Hk} would fit Theorem 2.6
(cid:80)k
with type [1,...,n][1,...,n/2]···[1,...,n/k], which has τ(b) = 1/j = logk+O(1). At this point, taking
j=1
(R2z)
again the maps φ −1/2,1/2 at one (the “overconvergent”) embedding K (cid:44)→C and ψ −1/2,1/2 (Rz) at the d−1
other complex embeddings, the—qualitative, for simplicity—holonomy quotient bound similar to (3.9) becomes
|     | (cid:14)(cid:16) |     |     | (cid:80)k | (cid:17) |     |     |     |     |     |     |     | d   |
| --- | ---------------- | --- | --- | --------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
k+1≪R d+1logR− 1/j , provided a positive denominator. With the choice of radius R:=(4k)d+ 1,
|             |     | d             |     | j=1   |      |     |     |     |     |     |     |     |     |
| ----------- | --- | ------------- | --- | ----- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
| this yields | a   | contradiction |     | for k | ≫ 1. |     |     |     |     |     |     |     |     |
d
Thealternatespecializationx=−1recoversexactlytheapproximationsusedby[1,59]toproduceanexplicit
irrationality measure for log2. In contrast, the x=2 specialization considered above does not even directly give
a sequence of rational numbers converging to π, but yet still leads to the transcendence of π, and even to explicit
| (if not | impressive) |     | irrationality |     | measures | such as | µ(π)≤15.086. |     |     |     |     |     |     |
| ------- | ----------- | --- | ------------- | --- | -------- | ------- | ------------ | --- | --- | --- | --- | --- | --- |
4 Conclusion of the new proof of Theorem 1.1. In Propositions 3.3 and 3.4 we constructed a
monotonic function g = g : R → R which can be made fully explicit, depending only on K and v and
|     |     |     |     | K,v | ≥0  | >1  |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:112)
havinglim g(x)=∞,suchthat,forallr ∈Npossessingafactorl≍1+h(a),resp. afactorl≍ r(1+h(a))
|     | x→∞ |     |     |     |     |     |     |     |     |     |     |     | √   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
congruent to 1 mod p, the following lower bound in two logarithms holds uniformly for all places u|v of K(ra)
| and all | elements | a,η | ∈K: |              |     |     |                   |     |          |              |     |     |     |
| ------- | -------- | --- | --- | ------------ | --- | --- | ----------------- | --- | -------- | ------------ | --- | --- | --- |
|         |          |     |     |              |     |     | (cid:16)          |     | (cid:17) | (cid:14)     |     |     |     |
| (4.1)   |          |     |     | log|1−a1/rη| |     | ≥−  | log2+h(a1/r)+h(η) |     |          | r g(r/h(a)). |     |     |     |
u
Construct c (K,v,ε)∈R so that g (x)≥2/ε for all x≥c (K,v,ε). Then, for all exponents r that meet our
|        |                 | 8   |           | ≥1     | K,v              |            |     | 8         |                        |     |     |     |     |
| ------ | --------------- | --- | --------- | ------ | ---------------- | ---------- | --- | --------- | ---------------------- | --- | --- | --- | --- |
| ad hoc | factorizability |     | condition |        | for (4.1),       | we derive: |     |           |                        |     |     |     |     |
|        |                 |     |           |        |                  |            |     | |1−a1/rη| | ≥H(a)−ε/2(2H(η))−εr/2. |     |     |     |     |
| (4.2)  |                 | a,η | ∈K        | with r | ≥c 8 (K,v,ε)h(a) |            | =⇒  |           | u                      |     |     |     |     |
The next type of argument to conclude Theorem 1.1 is due to Bombieri [17, § 8] and is now standard. The
| simplest | form | of [17, | Lemma | 4]  | is: |     |     |     |     |     |     |     |     |
| -------- | ---- | ------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Lemma 4.1. Consider n ,...,n ∈Z and two integer parameters Q,N ∈N. There exists a positive integer r
|     |     |     |     | 1   | t   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
of the form r =Q!N/q for some q ∈{1,...,Q} and rational integers p ,...,p ∈Z satisfying
1 t
| (4.3) |     |     |     |     |     | |n −rp | |≤rQ−1/t, | i=1,...,t. |     |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | ------ | --------- | ---------- | --- | --- | --- | --- | --- |
|       |     |     |     |     |     | i i    |           |            |     |     |     |     |     |
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

Proof. Dirichlet’s approximation theorem applied to the vector (n /Q!N,...,n /Q!N) and with Q as the
|     |     |     |     |     |     |     |     | 1   | t   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Dirichletparametergivesasimultaneousrationalapproximation(p /q,...,p /q)withsomecommondenominator
1 t
| q ∈{1,...,Q} | for | which | (4.3) | holds | with r :=Q!N/q |     | ∈N. |     |     |     |     |
| ------------ | --- | ----- | ----- | ----- | -------------- | --- | --- | --- | --- | --- | --- |
Remark 4.2. Of course, one can replace Q! in this argument by the lowest common multiple [1,...,Q].
Bombieri and Cohen used a slightly more involved version [17, Lemma 4], [21, § 6] with weights, which for large
h(A) leads to the bounds with (1.4). We suppress this feature for our introductory purposes in this paper.
Consider an arbitrary γ =ζξn1···ξnt as in Theorem 1.1, where ζ ∈Γ is a root of unity and ξ ,...,ξ are
|     |     |     |     | 1   | t   |     |     | tors |     |     | 1 t |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
generators for the free part Γ/Γ . To bound the height of γ means to bound the largest absolute value of an
tors
exponent n . With the r and the p ,...,p coming from Lemma 4.1, there exists a decomposition
|     | i   |     |     |     | 1 t |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
γ =a ηr, η :=ξp1···ξpt, a :=ζξn1−rp1···ξnt−rpt, with h(a )≤c (Γ)rQ−1/t.
|     |     | 0   |     | 1   | t 0 | 1   | t   |     | 0 9 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
We arrive at a coset representative a:=Aa ∈AγΓr <AΓ with height satisfying
0
(Γ)rQ−1/t.
| (4.4)    |         |        |     |                    | |h(a)−h(A)|≤h(a |     | 0 )≤c 9    |        |     |     |     |
| -------- | ------- | ------ | --- | ------------------ | --------------- | --- | ---------- | ------ | --- | --- | --- |
| In Lemma | 4.1, we | select |     |                    |                 |     |            |        |     |     |     |
| (4.5)    |         |        |     | Q=Q(K,v,Γ,ε):=⌈(2c |                 |     | (K,v,ε))tc | (Γ)t⌉, |     |     |     |
|          |         |        |     |                    |                 |     | 8          | 9      |     |     |     |
getting by (4.4) the bound h(a) ≤ h(A)+r/(2c (K,v,ε)). Upon changing the coset representative A of AΓ,
8
for the purpose of proving Theorem 1.1 we may and do assume that h(A) ≥ L, with another and arbitrary
√
constructive function L:=L(K,v,Γ,ε) of the data which we are free to select later. Choose α := ra in a place
√
|     |     |     |     |     |     |     |     | η−1 |     | (αη)r |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
u | v of L := K(ra) to be the branch closest to the K-rational element ∈ Γ ⊂ K. Then = Aγ. To
supply the requisite exponent factorization r = ls, we will take the parameter N in Lemma 4.1 to be a prime
power N = gm, where g ∈ {2,3} is 2 unless v is nonarchimedean of residual characteristic 2, and g = 3 in the
lattercase. Define N to be the smallest power of g that exceeds 2c (K,v,ε)h(A)/(Q−1)!. Ourremarkregarding
8
h(A) > L then allows us to assume N > Q!2. This in turn ensures that r = NQ!/q does indeed possess both
requisite factorizations. The bound (4.1) is therefore in place, and (4.2) follows.
Our (or rather Bombieri’s) choices of Q and N were selected precisely to supply the condition r ≥
c (K,v,ε)h(a) for (4.2). First, (4.4) with the choice (4.5) give h(a)≤h(A)+r/(2c (K,v,ε)). Then the requisite
| 8       |                |     |         |      |                 |     |     |     | 8   |     |     |
| ------- | -------------- | --- | ------- | ---- | --------------- | --- | --- | --- | --- | --- | --- |
| bound r | ≥c (K,v,ε)h(a) |     | follows | from | the implication |     |     |     |     |     |     |
8
(4.6) r ≥(Q−1)!N ≥2c (K,v,ε)h(A) =⇒ r ≥c (K,v,ε)(h(A)+r/(2c (K,v,ε)))≥c (K,v,ε)h(a),
|        |           |          |           | 8         |            |                   | 8          |                     | 8   | 8   |     |
| ------ | --------- | -------- | --------- | --------- | ---------- | ----------------- | ---------- | ------------------- | --- | --- | --- |
| In the | direction | opposite |           | to (4.2), | as in [17, | Equation          | (8.4)], we | have                |     |     |     |
|        |           |          | <2r|1−Aγ| |           | ≤2rH(γ)−ε  | ≤2Q!NH(A)εH(Aγ)−ε |            | =2Q!NH(A)εH(αη)−εr, |     |     |     |
| (4.7)  | |1−αη|    | u        |           |           | v          |                   |            |                     |     |     |     |
underourassumption(1.1)inthetheorem-under-proof. Togethertheseconditionsboundh(αη)≤c (K,v,Γ,ε),
10
therefore h(Aγ) ≤ c 10 (K,v,Γ,ε)r ≤ c 10 (K,v,Γ,ε)Q!N. Hence ultimately h(γ) ≤ h(A) + h(Aγ) ≤ h(A) +
c (K,v,Γ,ε)Q!N ≤c (K,v,Γ,ε)(1+h(A)) due to the choice of N. We arrive at C(K,v,Γ,ε):=c (K,v,Γ,ε).
| 10  |     |     | 11  |     |     |     |     |     |     |     | 11  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
5 Irrationality measures: Examples. We finish with two illustrative examples of Theorem 2.6 and its
variants. The first is an irrationality measure for L(2,χ ), making one of the main irrationality results of [34]
−3
effective (see Theorem 2.7). The second is the irrationality of ζ (5)∈Q , which in early 2020 had been our first
|              |         |                |     |     |     |     | 2   | 2   |     |     |     |
| ------------ | ------- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| joint result | in this | collaboration. |     |     |     |     |     |     |     |     |     |
5.1 An irrationality measure for L(2,χ −3 ). WecanapplyProposition2.4(intheformTheorem2.5)to
give an explicit irrationality measure for L(2,χ ) using the explicit template φ(z)=h(ψ(z)) of [34, Def A.4.2].
−3
Theoverconvergentsingularityinthissettingcorrespondsto−1/72. Theuniquepreimagexof−1/72ofhinthe
image of ψ(z) is computed in ([34, Lemma A.4.4]); the ρ with ψ(ρ)=x and thus φ(ρ)=−1/72 is
|     |     |     |     | ρ∼0.000049668−0.000070341i, |     |     | |ρ−1|<11614. |     |     |     |     |
| --- | --- | --- | --- | --------------------------- | --- | --- | ------------ | --- | --- | --- | --- |
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

Precisely 7 of our m=14 functions are genuine (Lemma [34, 12.1.1]), and so γ =1/2. Thus (2.5) becomes
11.845
(5.1) 14< (cid:18) (cid:19) (cid:18) (cid:19) (cid:18) (cid:19)
|     |          | 5448339453535586608000000000 |     |     |     |     | 27  | 191         |     | κ−(1/4) |
| --- | -------- | ---------------------------- | --- | --- | --- | --- | --- | ----------- | --- | ------- |
|     | log 256· |                              |     |     |     |     | − + | −log(11614) |     |         |
|     |          | 8658833407565631122430056127 |     |     |     |     | 80  | 49          |     | κ2      |
As κ→∞, the RHS converges to 13.9938...<14 (cf. [34, A.5.1]), which shows that L(2,χ )∈/ Q. From (5.1),
−3
we deduce a contradiction as soon as κ is sufficiently large. Explicitly, we deduce:
(cid:12) (cid:12)
|     |     |     |     |     |     |     |     |     |     | (cid:12) p (cid:12) 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------------------- |
Theorem 5.1. Forallp/q ∈Qexceptpossiblyafiniteandcomputablelist,wehave (cid:12) L(2,χ )− (cid:12) > .
−3 q q24 781
(cid:12) (cid:12)
Thesametheorem(andproof)holdswithL(2,χ )replacedbyanyQ-linearcombinationofL(2,χ )andπ2.
−3 −3
5.2 The irrationality of ζ (5)∈Q . Let W+ be the space of continuous homomorphisms κ:Z× →C×
|     |     |     | 2   |     | 2   |     |     |     |     | p p |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
W+
with κ(−1) = 1. The p-adic zeta function ζ p (κ) is a rigid analytic function on away from the point κ = 1,
at which it has a simple pole. If κ has the form x (cid:55)→ χ(x)xk for an integer k, then ζ (κ) = L (χ,1 − k),
p p
where L (χ,k) is the Kubota–Leopoldt p-adic L-function [47]. If κ has the form x (cid:55)→ x2k for an integer k, then
p
we write ζ (1+2k):=ζ (κ). For complex s, write ζ∗(s)=(1−p−s)ζ(s) for the p-deprived zeta function, that is,
p p
the usual Riemann zeta function with the local factor at p removed. For a negative integer k, there is an equality
| (5.2) |     |     |     |     | ζ (1+2k)=ζ∗(1+2k) |     |     |     |     |     |
| ----- | --- | --- | --- | --- | ----------------- | --- | --- | --- | --- | --- |
p
which should be interpreted as meaning that both values (a priori elements of C and C respectively) are both
p
inside Q and are equal. For a positive integer k, the continuity of ζ (κ) together with (5.2) implies the equality
p
ζ∗(1+2m),
| (5.3) |     |     |     |     | ζ p (1+2k)= | lim |     |     |     |     |
| ----- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- |
m→k
where the limit is is over m ∈ Z subject to the condition that 2m ≡ 2k modp − 1 and the topology on Z
is induced from the inclusion Z ⊂ Z p . One can view (5.3) as interpolating the Kummer congruences on the
Bernoullinumbers. Thecharacterizationofζ (1+2k)relevantforusisthat,forany2k ∈Z∖{0},itistheunique
p
| p-adic number | for which | the | formal | power     | series     |          |            |      |                   |     |
| ------------- | --------- | --- | ------ | --------- | ---------- | -------- | ---------- | ---- | ----------------- | --- |
|               |           |     |        |           |            |         |           |      |                   |     |
|               |           |     |        | ζ (1 +2k) | (cid:88) ∞ | (cid:88) |            |      |                   |     |
|               |           | ∗   |        | p         |            |          | d−2k−1 qn |      |                   |     |
| (5.4)         |           | E   | :=     |           | +          |         |            | ∈Q p | +qQ q             |     |
|               |           | −   | 2k     | 2         |            |          |            |      | (cid:74) (cid:75) |     |
|               |           |     |        |           | n=1        | d|n,p∤d  |            |      |                   |     |
is the q-expansion of an overconvergent p-adic modular form of level Γ (p) and weight −2k ([40, §2.2]). The
0
specializations E∗ when k is a positive integer are just the classical p-stabilized Eisenstein series of level Γ (p);
2k 0
they have coefficients in Q by (5.2). We now prove that the 2-adic zeta value ζ 2 (5)∈Q 2 is irrational.
|     |     |     |     |     |     | (cid:12) | (cid:12)   |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | ---------- | --- | --- | --- |
|     |     |     |     |     |     | (cid:12) | p (cid:12) |     | 1   |     |
Theorem 5.2. For sufficiently large p or q, we have (cid:12) ζ (5)− (cid:12) > .
|     |     |     |     |     |     | (cid:12) 2 | q (cid:12) | max(|p | |,|q|)20 |     |
| --- | --- | --- | --- | --- | --- | ---------- | ---------- | ------ | -------- | --- |
2
Proof. Webeginwiththesamesetupas[33],whereitisprovedthatζ (3)∈/ Q. Thenewinputistoconsidera
2
non-trivialtemplateφ(z)attheArchimedeanplace. WehaveanidentificationX (2)∼ =P1 withtheHauptmodul
|     |     |     |     |     |       |     |            |     | 0   | x   |
| --- | --- | --- | --- | --- | ----- | --- | ---------- | --- | --- | --- |
|     |     |     |     |     | ∆(2τ) |     | (cid:89) ∞ |     |     |     |
(1+qn)24,
| (5.5) |     |     |     | x=x(q):= |     | =q  |     |     |     |     |
| ----- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- |
∆(τ)
n=1
wheretheordinarylocusofX (2)isgivenbythetwocomponents|x| ≤1and|x| ≥212 andthecomplementary
|     |     |     | 0   |     |     |     |     | 2   | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
annulus is the supersingular locus. We may formally invert (5.5) to obtain the expansion
=x−24x2+852x3−35744x4+···∈x+x2Z
|     |     |     | q   |     |     |     |     |     | x . |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:74) (cid:75)
| We now consider | (for | p=2) | the following |     | pair of Eisenstein |     | series (5.4): |     |     |     |
| --------------- | ---- | ---- | ------------- | --- | ------------------ | --- | ------------- | --- | --- | --- |
ζ 2 (1+2k)
|     |     |     | E∗  | ∈Q+xZ | x ,               | E∗ ∈ |     | +xQ | x .               |     |
| --- | --- | --- | --- | ----- | ----------------- | ---- | --- | --- | ----------------- | --- |
|     |     |     | 2k  |       |                   | −2k  | 2   |     |                   |     |
|     |     |     |     |       | (cid:74) (cid:75) |      |     |     | (cid:74) (cid:75) |     |
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

We have τ(E∗ (x)) = 0 in the x-coordinate and τ(E′ (x)) = 2k+1 in the x-coordinate, where E′ ∈ xQ x
|     |     | 2k  |     |     |     |     | −2k |     |     |     |     |     | −2k |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
is E∗ with the constant term omitted. Suppose for contradiction that ζ (2k+1)∈Q, so that E∗ ∈Q x .(cid:74)I(cid:75)t
|     | −2k |     |     |     |     |     |     |       |     | 2   |     |     | −2k                       |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | ------------------------- |
|     |     |     |     |     |     |     |     | E∗ E∗ |     |     |     |     | sa(cid:74)ti(cid:75)sfies |
follows that the overconvergent modular function H := for Γ 0 (2) has rational coefficients and
|     |     |     |     |     |     |     |     | 2k  | −2k |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
τ(H) = 2k+1. One finds that radii R = 1 for p ∈/ {2,∞}. For p = 2, Buzzard’s theorem [32, Thm 5.2] gives
p
analyticityofE∗ andthusofH ontheunionofthecomponentoftheordinarylocuscontaining∞andtheentire
2k
212:
supersingular locus. This region is precisely the disk |x| < R of radius R = hence this is (a lower bound
|     |     |     |     |     |     |     |     | 2   | 2   | 2   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
for) the 2-adic convergence radius of the power series H(x). The Archimedean convergence radius of the power
series H(x)is1/64. Fork =1, theusual Apéryargumentgivesthatζ 2 (3)∈/ Q, and thisisessentiallythecontent
of [33]. For k = 2, it is crucial that we exploit the analytic continuation of H(x) to a region beyond this disc.
In particular, H(x) = H(x(q)) is analytic on the larger region {|q| < 1}, which has conformal radius 64 times
the naïve disc in the coordinate x. As in [34, §A], the goal is to choose a simply connected region Ω ⊂ D(0,1)
so that x(q) restricted to Ω is not too large and yet the conformal radius of Ω is not too small. Without trying
|     |     |     |     |     |     |     |     |     |         | (cid:26) |     | (cid:12) | 2(cid:12) (cid:12) 3 (cid:27) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | -------- | --- | -------- | ----------------------------- |
|     |     |     |     |     |     |     |     |     | Ω=Ωcirc |          |     | (cid:12) |                               |
too hard to optimize Ω, we initially choose Ω to be the circle: = z ∈D(0,1), (cid:12)z+ (cid:12)≤ , and thus
|     |     |     |     |     |     |     |     |     |     |     |     | (cid:12) | 5(cid:12) 5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----------- |
(composing x(q) with the standard uniformization D(0,1)→Ωcirc sending 0 to 0) the choice
|     |     |     |     |     | (cid:18) | z (cid:19) | z   | ∞   | (cid:18) (cid:18) | z (cid:19)n(cid:19)24 |     |     |     |
| --- | --- | --- | --- | --- | -------- | ---------- | --- | --- | ----------------- | --------------------- | --- | --- | --- |
(cid:89)
|     |     |     |     | φ(z)=x |      |     | =    |     | 1+  |      | .   |     |     |
| --- | --- | --- | --- | ------ | ---- | --- | ---- | --- | --- | ---- | --- | --- | --- |
|     |     |     |     |        | 2z+3 |     | 2z+3 |     |     | 2z+3 |     |     |     |
n=1
with |φ′(0)| = 1/3. By Kontsevich and Zagier ([49], the proof of Fact 1 in section 2.3), the power series H(x)
satisfiesalinearinhomogeneousdifferentialequationoverQ(x)oftheexactminimalorder5=2k+1,sothatthe
functions 1,H(x),H′(x),H′′(x),H′′′(x) and H(iv)(x) exhibit six Q(x)-linearly independent elements of the space
| (cid:16) |     |     |     |     | ⃗ (cid:17) |     |     |     |     |     |     |     |     |
| -------- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
V φ (z)=2−12z, φ (z)=φ(z);( 5) . With R =1 for p̸=2 and R =212, and with r =1, b=(0,5,5,5,5,5)
|     | 2   |     | ∞   |     |     |     | p   |     |     | 2   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
6
|     |     | 1 (cid:88) |     |     | 35  |     |     |     |     |     |     |     |     |
| --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and τ(b)= 5(2i−1)= ·5, our holonomy bound Theorem 2.1 implies that
|     |     | 36  |     |     | 36  |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
i=2
|       |      |     | (cid:82)(cid:82) |                 |     | (cid:80) |      |     |                   |     |     |                |     |
| ----- | ---- | --- | ---------------- | --------------- | --- | -------- | ---- | --- | ----------------- | --- | --- | -------------- | --- |
|       |      |     |                  | log|φ(z)−φ(w)|+ |     |          | logR |     | 2.13322...+12log2 |     |     |                |     |
| (5.6) | 6≤m≤ |     | T2               |                 |     |          | p    | p = |                   |     |     | =4.43206...<6, |     |
(cid:80)
|     |     |     | log|φ′(0)|+ |     | logR | −τ(b) |     | −log3+12log2−175/36 |     |     |     |     |     |
| --- | --- | --- | ----------- | --- | ---- | ----- | --- | ------------------- | --- | --- | --- | --- | --- |
|     |     |     |             |     | p    | p     |     |                     |     |     |     |     |     |
which is the desired contradiction. We now turn to the irrationality measure. Of the m = 6 functions, only one
lies in Q x . Hence γ =1/6. With ρ =2−12, we get an irrationality measure for any κ satisfying (cf. (5.6))
2
|     | (cid:74) (cid:75) |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | ----------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2.13322...+12log2
| (5.7) |     |     |     | 6>  |     |     |     |     |     |     | ,   |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
−log3+12log2−175/36−12log(2)2(1−γ)κ−(1−γ)2
κ2
or κ ∼ 22.0724. This can be improved with a more involved choice of Ω. For example, consider the alternate
≃ →Ωlune
choice φ(z)=x(ψ(z)) with the lune contour [34, (A.1.1)] ψ :D(0,1)− ⊂D(0,2/3) given explicitly by:
|      |          |              | (cid:18) | (cid:19)      |            | (cid:32) |      | (cid:115) |                 |     |      | (cid:33) |        |
| ---- | -------- | ------------ | -------- | ------------- | ---------- | -------- | ---- | --------- | --------------- | --- | ---- | -------- | ------ |
|      |          | 2            |          | 2             | 2 (52+22)  |          |      |           | 2(54−6·5222+24) |     |      |          | 14     |
|      | ψ(z)=    | h            | −z,      | =             | ·          |          | 1+z− | 1−        |                 |     | z+z2 | =        | ·z+... |
|      |          | 3            |          | 5             | 3 2(52−22) |          |      |           | (52+22)2        |     |      |          | 29     |
| This | leads to | the estimate |          | κ<19.7439<20, |            | where    | the  | analogue  | of (5.7)        | is  |      |          |        |
3.92881...+12log2
|     |     |     | 6<  |     |     |     |     |     |     |     |     | .   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(log14−log29)+12log2−175/36−12log(2)2(1−γ)κ−(1−γ)2
κ2
We bound the value of the Bost–Charles integral above by the rearrangement integral [34, Prop 8.1.13] which is
| easier | to compute |     | rigorously. |     |     |     |     |     |     |     |     |     |     |
| ------ | ---------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Remark 5.3. AsfarasthequalitativeirrationalityinTheorem5.2isconcerned,theproofofζ (5)∈/ Qneither
2
requires the full force of the holonomy bounds in [34], nor even of their precursors in [35]. Indeed, the proof goes
Ωcirc)
through (with the same φ ∞ corresponding to even after replacing the Bost–Charles integral term in the
numerator by sup log|φ|, and τ(b) by τ =5. The corresponding computation for (5.6) is:
T
|       |      |     | maxlog|φ(z)|+ |     | (cid:80) logR |     | (cid:0)   | (cid:81)∞      | (1+(1/5)n)24(cid:1) |     |         |                |     |
| ----- | ---- | --- | ------------- | --- | ------------- | --- | --------- | -------------- | ------------------- | --- | ------- | -------------- | --- |
|       |      |     |               |     |               | p   | log (1/5) |                |                     |     | +12log2 |                |     |
| (5.8) | 6≤m≤ |     |               |     | p             | =   |           | n=1            |                     |     |         | =5.52667...<6. |     |
|       |      |     | log|φ′(0)|+   |     | (cid:80) logR | −τ  |           | −log3+12log2−5 |                     |     |         |                |     |
p
p
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

Weprovedsuchbounds(togetherwiththeapplicationtoζ (5))in2020(see[34,§15.7]),butweputtheargument
2
aside in order to work towards the main theorems of [34]; we apologize for the delay! Quite recently, Lai, Sprang,
and Zudilin [50] have found a completely new proof of the irrationality of ζ 2 (5), more in the spirit of Apéry’s
originalargument,byworkingwithadifferentialequationwithbetterconvergenceproperties. Thecorresponding
local system in their case appears to have a genuinely different geometric origin, coming from a moduli space of
Calabi–Yau 3-folds rather than a symmetric power of the Picard–Fuchs equation of a modular curve. Neither of
these results, however, have any direct bearing on the (ir)rationality of the classical ζ(5).2
Acknowledgments. As discussed in [34], our work on arithmetic holonomy bounds owes an obvious debt
to the mathematics of the Chudnovskys [37, 38], André [2], Bost [25], and Bost–Charles [26].
References
| K. Alladi | and M. | L. Robinson, |     |     |     |     |     |     |     |     |     |
| --------- | ------ | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
[1] Legendre polynomials and irrationality, J. Reine Angew. Math., 318
| (1980), | pp. 137–155. |     |     |     |     |     |     |     |     |     |     |
| ------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Y. André,
[2] G-Functions and Geometry, no. E13 in Aspects of Mathematics, Friedr. Vieweg Sohn,
| Braunschweig, | 1989. |     |     |     |     |     |     |     |     |     |     |
| ------------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
[3] Y. André, Galois theory, motives and transcendental numbers, in Renormalization and Galois theories,
vol. 15 of IRMA Lect. Math. Theor. Phys., Eur. Math. Soc., Zürich, 2009, pp. 165–177.
√
[4] A. Baker, Rational approximations to 32 and other algebraic numbers, Quart. J. Math. Oxford Ser. (2),
| 15 (1964), | pp. 375–383. |     |     |     |     |     |     |     |     |     |     |
| ---------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2One may wonder why one can prove the irrationality of ζ2(5) ∈ Q2 but not the irrationality of ζ(5) ∈ R. We give a heuristic
explanation why the first problem is easier. Let MT(Z) denote the Tannakian category of mixed Tate motives over Z. Associated
to MT(Z) is a Q-algebra of real (fixed by complex conjugation) motivic periods P [27]. The comparison theorem between Betti
cohomology and de Rham cohomology (over C) induces a period map P → R, and Grothendieck’s period conjecture implies that
this map is injective [3]. A consequence of this conjecture is that the Q-algebra generated by ζ(2) and the odd values ζ(2k+1)
for k ≥1 is free on these generators; equivalently, that these values are all transcendental and moreover algebraically independent.
What is perhaps surprising at first is that the p-adic analogue of this story behaves somewhat differently [14, 45]. One of the most
basicmanifestationsofthisdifferenceisthatthep-adiccomparisontheoremnaturallyplacesthep-adicanalogueof2πiasanelement
inB + whichmapstozeroinCp. Inparticular,theonlysensibledefinitionofζp(2)returnsζp(2)=0([63,Rem3.7]). Onenonetheless
d R
conjectures [64] that the Q-algebra Q(ζp(3),ζp(5),ζp(7),...) is free (on the obvious generators). Let us consider how the vanishing
ofζp(2)affectsapproachestoirrationality. ThefirststepinanyApérytypeschemeistoproduceamotiviclocalsystemwherethe
correspondingL-valuearisesasaperiod. Oneissue,whentryingtoconstructsuchlocalsystemsisthatvariousperiodsget“mixed”
together and it is hard to separate the period one is particularly interested in. (One interesting discussion of these issues from a
geometricpointofviewcanbefoundin[28].) Thepointisnowthat,p-adically,thevanishingofζp(2)makesiteasiertorealizetheodd
zetavaluesontheirown. Relevantlyforus,theconstructionin[33]directlygeneralizestoproduceanODEoverP1∖{0,−1/26,∞}
associated to ζ2(2k+1) for any k; we know of no simple analogous construction for ζ(2k+1)∈R. As another example; the ODE
forthe2-adicCatalan’sconstantin[33]hastheformLF =0overP1∖{0,−1/24,∞}where
|     |     |     |             |     |     | d2        | d   |     |     |     |     |
| --- | --- | --- | ----------- | --- | --- | --------- | --- | --- | --- | --- | --- |
|     |     |     | L=x(1+16x)2 |     |     | +(1+16x)2 |     | −4. |     |     |     |
dx2
dx
Uptoscalingthisisahypergeometricequationwhichonecansolveexplicitly,namely,with:
|       |                     |     | (cid:20)1/2 |       | (cid:21) |                     |     |     | (cid:20)1/2 |        | (cid:21) |
| ----- | ------------------- | --- | ----------- | ----- | -------- | ------------------- | --- | --- | ----------- | ------ | -------- |
|       | A(x)=(1+16x)1/2·2F1 |     |             | 1/2   |          | C(x)=(1+16x)1/2·2F1 |     |     |             | 1/2    |          |
| (5.9) |                     |     |             | ;−16x | ,        |                     |     |     |             | ;1+16x | .        |
|       |                     |     |             | 1     |          |                     |     |     |             | 1      |          |
=1+16xwithB(0)=0andB′(0)=1isofdenominator
| TheholomorphicsolutionB(x)∈Q |                                                 | x   | tothenon-homogenousequationLF |       |                           |            |        |          |     |     |     |
| ---------------------------- | ----------------------------------------------- | --- | ----------------------------- | ----- | ------------------------- | ---------- | ------ | -------- | --- | --- | --- |
| =[1,2,...,n]2.               | Anothersolu(cid:74)tio(cid:75)ntothisequationLF |     |                               |       |                           |            |        |          |     |     |     |
| typeτ                        |                                                 |     |                               |       | =1+16xisgivenexplicitlyby |            |        |          |     |     |     |
|                              |                                                 |     |                               | 1+16x |                           | (cid:20) 1 | 1 1    | (cid:21) |     |     |     |
|                              |                                                 |     | D(x)=−                        |       |                           | ·3F2       | ;1+16x | .        |     |     |     |
|                              |                                                 |     |                               |       | 4                         | 3/2        | 3/2    |          |     |     |     |
Overtherealnumbers,D(x)issingularatx=0,andwehavetheequality
|        |     |     |            |     |     | G      | π2     |     |     |     |     |
| ------ | --- | --- | ---------- | --- | --- | ------ | ------ | --- | --- | --- | --- |
| (5.10) |     |     | D(x)=B(x)− |     |     | ·A(x)− | ·C(x), |     |     |     |     |
|        |     |     |            |     |     | 2      | 16     |     |     |     |     |
where G ∈ R is now the usual Catalan’s constant. In contrast, 2-adically, we see that D(x) converges for |1+16x|2 < 24, or
for|x|2<28,andsoitiscertainlyregularatx=0. Nowthe2-adicavatarof (5.10)simplifiestotheformula
G2
| (5.11) |     |     |     | D(x)=B(x)− |     |     | ·A(x), |     |     |     |     |
| ------ | --- | --- | --- | ---------- | --- | --- | ------ | --- | --- | --- | --- |
2
in which G2 ∈ Q2 is the 2-adic Catalan constant. Thus (5.11) realizes G2 as an Apéry limit. The key point is now that (5.10) is
(2πi)2
precisely the “same” equation as (5.11) as long as we interpret the 2-adic meaning of to be zero, but Apéry’s method only
∖Q,butnotthatG∈R∖Q.
allowsonetodeducethatG2∈Q2 Thatsaid,whilethisisanargumenttoexplainwhythep-adiczeta
values of small weight should be easier to study than their Archimedean counterparts, there is also the contrasting remark that we
can’tasyetevenruleoutthepossibilitythatζp(3)=0forallsufficientlylargep,letaloneprovethatallthosevaluesareirrational.
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

A. Baker,
[5] A sharpening of the bounds for linear forms in logarithms, Acta Arith., 21 (1972), pp. 117–129.
[6] A. Baker, Recent advances in transcendence theory, Trudy Mat. Inst. Steklov., 132 (1973), pp. 67–69, 264.
[7] A. Baker, A sharpening of the bounds for linear forms in logarithms. II, Acta Arith., 24 (1973), pp. 33–36.
[8] A. Baker, Transcendental number theory, Cambridge Mathematical Library, Cambridge University Press,
Cambridge, 2022. With an introduction by David Masser, Reprint of the 1975 original.
| A. Baker | and | G. Wüstholz, |     |     |     |     |     |     |     |     |
| -------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
[9] Logarithmic forms and group varieties, J. Reine Angew. Math., 442 (1993),
pp. 19–62.
[10] A. Baker and G. Wüstholz, Logarithmic forms and Diophantine geometry, vol. 9 of New Mathematical
| Monographs, |          | Cambridge | University |     | Press, | Cambridge, | 2007. |     |     |     |
| ----------- | -------- | --------- | ---------- | --- | ------ | ---------- | ----- | --- | --- | --- |
| M. A.       | Bennett, |           |            |     |        |            |       |     |     |     |
[11] Effective measures of irrationality for certain algebraic numbers, J. Austral. Math. Soc.
| Ser. A, | 62 (1997), | pp. | 329–344. |     |     |     |     |     |     |     |
| ------- | ---------- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
[12] M. A. Bennett, Rational approximation to algebraic numbers of small height: the Diophantine equation
|axn−byn|=1,
|            |         | J. Reine | Angew. | Math., |        | 535 (2001), | pp. 1–49.       |          |              |              |
| ---------- | ------- | -------- | ------ | ------ | ------ | ----------- | --------------- | -------- | ------------ | ------------ |
| M. A.      | Bennett | and      | B. M.  | M. de  | Weger, |             |                 |          | |axn−byn|=1, |              |
| [13]       |         |          |        |        |        | On          | the Diophantine | equation |              | Math. Comp., |
| 67 (1998), | pp.     | 413–438. |        |        |        |             |                 |          |              |              |
[14] A. Besser, P. Buckingham, R. de Jeu, and X.-F. Roblot, On the p-adic Beilinson conjecture for
| number | fields, | Pure Appl. | Math. | Q., | 5 (2009), | pp. 375–434. |     |     |     |     |
| ------ | ------- | ---------- | ----- | --- | --------- | ------------ | --- | --- | --- | --- |
F. Beukers,
[15] Irrationality proofs using modular forms, 1987. Journées arithmétiques (Besançon, 1985).
[16] Y. Bilu and Y. Bugeaud, Démonstration du théorème de Baker–Feldman via les formes linéaires en deux
| logarithmes, | J.  | Théor. | Nombres | Bordeaux, |     | 12 (2000), | pp. 13–23. |     |     |     |
| ------------ | --- | ------ | ------- | --------- | --- | ---------- | ---------- | --- | --- | --- |
[17] E. Bombieri, Effective Diophantine approximation on G , Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 20
m
| (1993), | pp. 61–89. |     |     |     |     |     |     |     |     |     |
| ------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
[18] E. Bombieri, The equivariant Thue–Siegel method, in Arithmetic geometry (Cortona, 1994), vol. XXXVII
| of Sympos. | Math., | Cambridge |     | Univ. | Press, | Cambridge, | 1997, pp. | 70–86. |     |     |
| ---------- | ------ | --------- | --- | ----- | ------ | ---------- | --------- | ------ | --- | --- |
[19] E. Bombieri, Diophantine equations in low dimension, Atti Accad. Naz. Lincei Cl. Sci. Fis. Mat. Natur.
Rend. Lincei (9) Mat. Appl., (2000), pp. 11–29. Mathematics towards the third millennium (Rome, 1999).
[20] E. Bombieri, Forty years of effective results in Diophantine theory, in A panorama of number theory or the
view from Baker’s garden (Zürich, 1999), Cambridge Univ. Press, Cambridge, 2002, pp. 194–213.
[21] E. Bombieri and P. B. Cohen, Effective Diophantine approximation on G . II, Ann. Scuola Norm. Sup.
m
| Pisa Cl. | Sci. (4), | 24 (1997), |     | pp. 205–225. |     |     |     |     |     |     |
| -------- | --------- | ---------- | --- | ------------ | --- | --- | --- | --- | --- | --- |
[22] E. Bombieri and P. B. Cohen,AnelementaryapproachtoeffectiveDiophantineapproximationonG ,in
m
Number theory and algebraic geometry, vol. 303 of London Math. Soc. Lecture Note Ser., Cambridge Univ.
| Press, Cambridge, |     | 2003, | pp. | 41–62. |     |     |     |     |     |     |
| ----------------- | --- | ----- | --- | ------ | --- | --- | --- | --- | --- | --- |
[23] E. Bombieri and W. Gubler, Heights in Diophantine Geometry, no. 4 in Cambridge New Mathematical
| Monographs, |     | Cambridge | University |     | Press, | 2006. |     |     |     |     |
| ----------- | --- | --------- | ---------- | --- | ------ | ----- | --- | --- | --- | --- |
[24] E. Bombieri, A. J. Van der Poorten, and J. D. Vaaler, Effective measures of irrationality for cubic
extensions of number fields, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 23 (1996), pp. 211–248.
[25] J.-B. Bost,Algebraic leaves of algebraic foliations over number fields,Publ.Math.Inst.HautesÉtudesSci.,
| (2001), | pp. 161–221. |     |     |     |     |     |     |     |     |     |
| ------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

| J.-B. | Bost | and F. | Charles, |     |     |     |     |
| ----- | ---- | ------ | -------- | --- | --- | --- | --- |
[26] Quasi-projective and formal-analytic arithmetic surfaces, 2022.
arXiv:2206.14242v2.
[27] F. Brown, Notes on motivic periods, Commun. Number Theory Phys., 11 (2017), pp. 557–655.
[28] F. Brown and W. Zudilin, On cellular rational approximations to ζ(5), 2022. arXiv:2210.03391v2.
Y.Bugeaud,BorneseffectivespourlessolutionsdeséquationsenS-unitésetdeséquationsdeThue–Mahler,
[29]
| J. Number | Theory, | 71  | (1998), | pp. 227–244. |     |     |     |
| --------- | ------- | --- | ------- | ------------ | --- | --- | --- |
[30] Y. Bugeaud, Linear Forms in Logarithms and Applications, vol. 28 of IRMA Lectures in Mathematics and
| Theoretical | Physics, | European |          | Mathematical | Society | (EMS), Zürich, | 2018. |
| ----------- | -------- | -------- | -------- | ------------ | ------- | -------------- | ----- |
| Y. Bugeaud  | and      | M.       | Laurent, |              |         |                |       |
[31] Minoration effective de la distance p-adique entre puissances de nombres
| algébriques, | J. Number |     | Theory, | 61 (1996), | pp. 311–342. |     |     |
| ------------ | --------- | --- | ------- | ---------- | ------------ | --- | --- |
[32] K.Buzzard,Analyticcontinuationofoverconvergenteigenforms,J.Amer.Math.Soc.,16(2003),pp.29–55.
[33] F. Calegari,Irrationalityofcertainp-adicperiodsforsmallp,Int.Math.Res.Not.,(2005),pp.1235–1249.
| F. Calegari, |     | V. Dimitrov, |     | and Y. | Tang, |     |     |
| ------------ | --- | ------------ | --- | ------ | ----- | --- | --- |
[34] The linear independence of 1, ζ(2), and L(2,χ −3 ), 2024.
arXiv:2408.15403.
[35] F. Calegari, V. Dimitrov, and Y. Tang,The unbounded denominators conjecture,J.Amer.Math.Soc.,
| 38 (2025), | pp. 627–702. |     |     |     |     |     |     |
| ---------- | ------------ | --- | --- | --- | --- | --- | --- |
K.C.Chim,Lowerboundsforlinearformsintwop-adiclogarithms,J.NumberTheory,266(2025),pp.295–
[36]
349.
[37] D. V. Chudnovsky and G. V. Chudnovsky, Applications of Padé approximations to the Grothendieck
conjectureonlineardifferentialequations,inNumbertheory(NewYork,1983–84),vol.1135ofLectureNotes
| in Math., | Springer, | Berlin, | 1985, | pp. 52–100. |     |     |     |
| --------- | --------- | ------- | ----- | ----------- | --- | --- | --- |
[38] G. V. Chudnovsky, On the method of Thue–Siegel, Ann. of Math. (2), 117 (1983), pp. 325–382.
[39] P. B. Cohen,Perspectives de l’approximation diophantienne et de la transcendance,2003. Rankinmemorial
issues.
| R. Coleman | and | B.  | Mazur, |     |     |     |     |
| ---------- | --- | --- | ------ | --- | --- | --- | --- |
[40] The eigencurve, in Galois representations in arithmetic algebraic geometry
(Durham, 1996), vol. 254 of London Math. Soc. Lecture Note Ser., CUP, Cambridge, 1998, pp. 1–113.
[41] P. Deligne, Intégration sur un cycle évanescent, Invent. Math., 76 (1984), pp. 129–143.
J.-H.EvertseandK.Győry,UnitequationsinDiophantinenumbertheory,vol.146ofCambridgeStudies
[42]
| in Advanced | Mathematics, |     | Cambridge | University | Press, | Cambridge, | 2015. |
| ----------- | ------------ | --- | --------- | ---------- | ------ | ---------- | ----- |
[43] N. I. Feldman, An effective power sharpening of a theorem of Liouville, Izv. Akad. Nauk SSSR Ser. Mat.,
| 35 (1971), | pp. 973–990. |     |     |     |     |     |     |
| ---------- | ------------ | --- | --- | --- | --- | --- | --- |
H. Furstenberg,
[44] Algebraic functions over finite fields, J. Algebra, 7 (1967), pp. 271–277.
H. Furusho,
[45] p-adic multiple zeta values. I. p-adic multiple polylogarithms and the p-adic KZ equation,
| Invent. | Math., 155 | (2004), | pp. | 253–286. |     |     |     |
| ------- | ---------- | ------- | --- | -------- | --- | --- | --- |
[46] N. Gouillon, Explicit lower bounds for linear forms in two logarithms, J. Théor. Nombres Bordeaux, 18
| (2006), | pp. 125–146. |     |     |     |     |     |     |
| ------- | ------------ | --- | --- | --- | --- | --- | --- |
[47] K. Iwasawa, Lectures on p-adic L-functions, Annals of Mathematics Studies, No. 74, Princeton University
| Press, Princeton, |     | NJ; University |     | of Tokyo | Press, Tokyo, | 1972. |     |
| ----------------- | --- | -------------- | --- | -------- | ------------- | ----- | --- |
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited

| C. G. | J. Jacobi, |     |     |     |     |
| ----- | ---------- | --- | --- | --- | --- |
[48] Untersuchungen über die Differentialgleichung der hypergeometrischen Reihe, J. Reine
| Angew. | Math., 56 (1859), | pp. 149–165. |     |     |     |
| ------ | ----------------- | ------------ | --- | --- | --- |
[49] M. Kontsevich and D. Zagier, Periods, in Mathematics unlimited—2001 and beyond, Springer, Berlin,
| 2001, pp. | 771–808. |     |     |     |     |
| --------- | -------- | --- | --- | --- | --- |
[50] L. Lai, J. Sprang, and W. Zudilin, A note on the irrationality of ζ (5), 2025. arXiv:2505.05005.
2
M. Laurent,
[51] Linear forms in two logarithms and interpolation determinants, Acta Arith., 66 (1994),
pp. 181–199.
[52] M. Laurent, M. Mignotte, and Y. Nesterenko, Formes linéaires en deux logarithmes et déterminants
| d’interpolation, | J. Number | Theory, | 55 (1995), | pp. 285–321. |     |
| ---------------- | --------- | ------- | ---------- | ------------ | --- |
[53] K. Mahler, Ein Beweis des Thue–Siegelschen Satzes über die Approximation algebraischer Zahlen für
| binomische | Gleichungen, | Math. | Ann., 105 (1931), | pp. 267–276. |     |
| ---------- | ------------ | ----- | ----------------- | ------------ | --- |
[54] A. N. Parshin and I. R. Shafarevich, Number theory. IV, vol. 44 of Encyclopaedia of Mathematical
Sciences, Springer-Verlag, Berlin, 1998. Transcendental Numbers, by Naum I. Fel’dman and Yuri V.
| Nesterenko,  | Translation | by N. Koblitz. |     |     |     |
| ------------ | ----------- | -------------- | --- | --- | --- |
| J.-P. Serre, |             |                |     |     |     |
[55] Quelques propriétés des groupes algébriques commutatifs, Astérisque, 69–70 (1979), pp. 191–
202.
| C. L. Siegel, |     |     |     |     |     |
| ------------- | --- | --- | --- | --- | --- |
[56] Approximation algebraischer Zahlen, Math. Z., 10 (1921), pp. 173–213.
| C. L. Siegel, |               | axn−byn |           |                   |            |
| ------------- | ------------- | ------- | --------- | ----------------- | ---------- |
| [57]          | Die Gleichung |         | =c, Math. | Ann., 114 (1937), | pp. 57–68. |
[58] H. M. Stark, Further advances in the theory of linear forms in logarithms, in Diophantine approximation
and its applications (Proc. Conf., Washington, D.C., 1972), Academic Press, 1973, pp. 255–293.
[59] A. van der Poorten, A proof that Euler missed...Apéry’s proof of the irrationality of ζ(3), Math.
| Intelligencer, | 1 (1978/79), | pp. 195–203. | An informal | report. |     |
| -------------- | ------------ | ------------ | ----------- | ------- | --- |
C. Viola,
[60] On Dyson’s lemma, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4), 12 (1985), pp. 105–135.
[61] M. Waldschmidt, Minorations de combinaisons linéaires de logarithmes de nombres algébriques, Canad.J.
| Math., | 45 (1993), pp. | 176–224. |     |     |     |
| ------ | -------------- | -------- | --- | --- | --- |
[62] M. Waldschmidt, Diophantine approximation on linear algebraic groups: Transcendence properties of
the exponential function in several variables, vol. 326 of Grundlehren der mathematischen Wissenschaften,
| Springer-Verlag, | Berlin, | 2000. |     |     |     |
| ---------------- | ------- | ----- | --- | --- | --- |
[63] G. Yamashita, Bounds for the dimensions of p-adic multiple L-value spaces, Doc. Math., (2010), pp. 687–
723.
[64] G. Yamashita, p-adic multiple zeta values, p-adic multiple L-values, and motivic Galois groups, in Galois-
Teichmüller theory and arithmetic geometry, vol. 63 of Adv. Stud. Pure Math., Math. Soc. Japan, Tokyo,
| 2012, pp. | 629–658. |     |     |     |     |
| --------- | -------- | --- | --- | --- | --- |
K. Yu,
[65] Linear forms in p-adic logarithms. II, Compositio Math., 74 (1990), pp. 15–113.
[66] K. Yu, p-adic logarithmic forms and group varieties. I, J. Reine Angew. Math., 502 (1998), pp. 29–92.
[67] K. Yu, p-adic logarithmic forms and group varieties. II, Acta Arith., 89 (1999), pp. 337–378.
[68] K. Yu, p-adic logarithmic forms and group varieties. III, Forum Math., 19 (2007), pp. 187–280.
U. Zannier,
[69] ed., On some applications of Diophantine approximations, vol. 2 of Quaderni/Monographs,
Edizioni della Normale, Pisa, 2014. A translation of Carl Ludwig Siegel’s “Über einige Anwendungen
diophantischer Approximationen” by Clemens Fuchs, With a commentary and the article “Integral points
on curves: Siegel’s theorem after Siegel’s proof” by Fuchs and Umberto Zannier.
Copyright©2026bySIAM
Unauthorizedreproductionofthisarticleisprohibited