|     | A CONDITION |     | OF  | BOSHERNITZAN |     |     | AND | UNIFORM |
| --- | ----------- | --- | --- | ------------ | --- | --- | --- | ------- |
4002 raM 11  ]SD.htam[  1v0913040/htam:viXra CONVERGENCE IN THE MULTIPLICATIVE ERGODIC
THEOREM
DAVIDDAMANIK1,DANIELLENZ2
1DepartmentofMathematics253–37,CaliforniaInstituteofTechnology,Pasadena,
| CA  | 91125,U.S.A., | E-Mail: | damanik@its.caltech.edu |     |     |     |     |     |
| --- | ------------- | ------- | ----------------------- | --- | --- | --- | --- | --- |
2
Fakulta¨t fu¨r Mathematik, TU Chemnitz, D-09107 Chemnitz, Germany, E-Mail:
dlenz@mathematik.tu-chemnitz.de
| 2000 | AMS Subject | Classification: |     | 37A30, | 47B39 |     |     |     |
| ---- | ----------- | --------------- | --- | ------ | ----- | --- | --- | --- |
Key Words: Multiplicative ergodic theorem, uniform cocycles, Cantor spectrum
|     | Abstract.                            | This                           | paper is             | concerned    | with       | uniform                | convergence      | in the multi-      |
| --- | ------------------------------------ | ------------------------------ | -------------------- | ------------ | ---------- | ---------------------- | ---------------- | ------------------ |
|     | plicative                            | ergodic                        | theorem              | on aperiodic | subshifts. |                        | If such a        | subshift satisfies |
|     | a certain                            | condition,                     | originallyintroduced |              |            | by Boshernitzan,       | every            | locallycon-        |
|     | stantSL(2,R)-valuedcocycleisuniform. |                                |                      |              |            | Asaconsequence,        | thecorresponding |                    |
|     | Schro¨dinger                         | operatorsexhibitCantorspectrum |                      |              |            | ofLebesguemeasurezero. |                  |                    |
AninvestigationofBoshernitzan’sconditionthenshowsthattheseresults
|     | cover allearlier |                | results of | this type | and, | moreover, | provide various | new ones.         |
| --- | ---------------- | -------------- | ---------- | --------- | ---- | --------- | --------------- | ----------------- |
|     | In particular,   | Boshernitzan’s |            | condition | is   | shown     | to hold for     | almost all circle |
mapsandalmostallArnoux-Rauzysubshifts.
|     |     |     |     | 1. Introduction |     |     |     |     |
| --- | --- | --- | --- | --------------- | --- | --- | --- | --- |
This paper is concerned with uniform convergence in the multiplicative ergodic
theorem.
Moreprecisely,let(Ω,T)beatopologicaldynamicalsystemThus,Ωisacompact
metric space and T : Ω −→ Ω is a homeomorphism. Assume furthermore that
(Ω,T) is uniquely ergodic, that is, there exists a unique T-invariant probability
| measure | µ on | Ω.  |     |     |     |     |     |     |
| ------- | ---- | --- | --- | --- | --- | --- | --- | --- |
Asusualthedynamicalsystem(Ω,T)iscalledminimalifeveryorbit{Tnω :n∈
| Z}  |             |          |        |           | Tnω |     |           |              |
| --- | ----------- | -------- | ------ | --------- | --- | --- | --------- | ------------ |
|     | is dense in | Ω. It is | called | aperiodic | if  | 6=ω | for all ω | ∈Ω and n6=0. |
LetSL(2,R)bethegroupofrealvalued2×2-matriceswithdeterminantequalto
one equipped with the topology induced by the standardmetric on 2×2 matrices.
|     | To a continuous | function | A:Ω−→SL(2,R) |     |     | we  | associate | the cocycle |
| --- | --------------- | -------- | ------------ | --- | --- | --- | --------- | ----------- |
A(·,·):Z×Ω−→SL(2,R)
defined by
|     |     |          |     | A(Tn−1ω)···A(ω) |     |     | : n>0    |     |
| --- | --- | -------- | --- | --------------- | --- | --- | -------- | --- |
|     |     | A(n,ω)≡ |     |                 |     |     | Id : n=0 |     |

|     |     |     | A−1(Tnω)···A−1(T−1ω) |     |     |     | : n<0. |     |
| --- | --- | --- | -------------------- | --- | --- | --- | ------ | --- |

D.D.wassupportedinpartbyNSFgrantDMS–0227289.
1

2 D.DAMANIK,D.LENZ
By the multiplicative ergodic theorem, there exists a Λ(A)∈R with
1
(1) Λ(A)= lim logkA(n,ω)k
n→∞n
for µ-almosteveryω ∈Ω. Now,it is well knownthat unique ergodicity of(Ω,T) is
equivalent to uniform convergence in the Birkhoff additive ergodic theorem when
applied to continuous functions. Therefore, it is natural to investigate uniform
convergence in (1). This motivates the following definition.
Definition 1.1. [39, 90]. Let (Ω,T) be uniquely ergodic. The continuous function
A : Ω −→ SL(2,R) is called uniform if the limit Λ(A) = lim 1 logkA(n,ω)k
n→∞ n
exists for all ω ∈Ω and the convergence is uniform on Ω.
Remark 1. For minimal topological dynamical systems, uniform existence of the
limitinthedefinitionimpliesuniformconvergence. ThiswasprovenbyFurstenberg
and Weiss [40]. In fact, their result is even more general and applies to arbitrary
real-valued continuous cocycles.
Various aspects of uniformity of cocycles have been considered in the past:
A first topic has been to provide examples of non-uniform cocycles. In fact, in
[90] Walters asks the question whether every uniquely ergodic dynamical system
with non-atomic measure µ admits a non-uniform cocycle. He presents a class of
examples admitting non-uniform cocycles based on results of Veech [86]. He also
givesanotherclassofexamples,namelysuitableirrationalrotations,forwhichnon-
uniformity was shown by Herman [45]. In general, however, Walters’ question is
still open.
A different line of study has been pursued by Furman in [39]. He characterizes
uniformity of A on a given uniquely ergodic minimal (Ω,T) by a suitable hyper-
bolicity condition. The results of Furman can essentially be extended to uniquely
ergodicsystems(and,infact,astrengtheningofsomesortcanbeobtainedformin-
imal uniquely ergodic systems), as shown by Lenz in [65]. They also give that the
correspondingresultsof[46]provideexamplesofnon-uniformcocyclesasdiscussed
in [65].
Finally, somewhat complementary to Walters’ original question, it is possible
to study conditions on subshifts over finite alphabets which imply uniformity of
locally constant cocycles. This topic and variants of it have been discussed at
various places [23, 47, 62, 63, 64, 65]. It is the main focus of the present article.
It is not only of intrinsic interest but also relevant in the study of spectral theory
of certain Schr¨odinger operators, as recently shown by Lenz [63] (see below for
details).
To elaborate on this and state our main results, we recall some further notions.
(Ω,T) is called a subshift over A if A is finite with discrete topology and Ω
is a closed T-invariant subset of AZ, where AZ carries the product topology and
T :AZ −→AZ is given by (Ts)(n):=s(n+1). A function F on Ω is called locally
constant if there exists an N ∈N with
(2) F(ω)=F(ρ) whenever (ω(−N),...,ω(N))=(ρ(−N),...,ρ(N)).
We will freely use notions from combinatorics on words (see, e.g., [67, 68]). In
particular,the elements of A are calledletters and the elements of the free monoid

UNIFORM MULTIPLICATIVE ERGODIC THEOREM 3
A∗ overAarecalledwords. Thelength|w| ofawordw isthe numberofitsletters.
The number of occurrences of a word w in a word x is denoted by # (x).
w
Each subshift (Ω,T) over A gives rise to the associated set of words
(3) W(Ω):={ω(k)···ω(k+n−1):k ∈Z,n∈N,ω ∈Ω}.
For w ∈W, we define
V :={ω ∈Ω:ω(1)···ω(|w|)=w}.
w
Finally, if ν is a T-invariantprobability measure on (Ω,T) and n∈N, we set
(4) η (n):=min{ν(V ):w∈W,|w|=n}.
ν w
If (Ω,T) is uniquely ergodic with invariant probability measure µ , we set η(n):=
η (n).
µ
Definition 1.2. Let (Ω,T) be a subshift over A. Then, (Ω,T) is said to satisfy
condition (B) if there exists an ergodic probability measure ν on Ω with
limsupnη (n)>0.
ν
n→∞
Thus, (Ω,T) satisfies (B) if and only if there exists an ergodic probability measure
ν on Ω, a constant C >0 and a sequence (l ) in N with l →∞ for n →∞ such
n n
that |w|ν(V )≥C whenever w∈W(Ω) with |w|=l for some n∈N.
w n
This condition was introduced by Boshernitzan in [11] (also see [12] for related
material). For minimal interval exchange transformations, it was shown to imply
unique ergodicity by Veech in [89]. Finally, in [14], Boshernitzan showed that it
implies unique ergodicity for arbitrary minimal subshifts.
Our main result is:
Theorem 1. Let (Ω,T) be a minimal subshift which satisfies (B). Let A : Ω −→
SL(2,R) be locally constant. Then, A is uniform.
As discussed below, this result covers all earlier results of this form as given in
[23, 47, 64, 65]. Moreover, as we will show below, it also applies to various new
examples, including many circle maps and Arnoux-Rauzy subshifts. This point is
worthemphasizing, as most circle maps and Arnoux-Rauzy subshifts seem to have
been rather out of reach of earlier methods.
The proof of the main result is based on two steps. In the first step, we give
various equivalent characterizations of condition (B). This is made precise in The-
orem 5. This result may be of independent interest. In our context it shows that
(B) implies uniform convergence on “many scales.” In the second step, we use the
so-called Avalanche Principle introduced by Goldstein and Schlag in [41] and ex-
tendedbyBourgainandJitomirskayain[15]toconcludeuniformconvergencefrom
uniform convergence on “many scales.”
As a by-product of our proof, we obtain a simple combinatorial argument for
unique ergodicity for subshifts satisfying (B). Unlike the proof given in [14], we do
not need any apriori estimates on the number of invariant measures.
Asmentionedalready,ourresultsareparticularlyrelevantinthestudyofcertain
Schr¨odinger operators. This is discussed next:
To each bounded V : Z −→ R, we can associate the Schr¨odinger operator H :
V
ℓ2(Z)−→ℓ2(Z) acting by
(H u)(n)≡u(n+1)+u(n−1)+V(n)u(n).
V

| 4   |          |      |              | D.DAMANIK,D.LENZ |          |     |     |     |
| --- | -------- | ---- | ------------ | ---------------- | -------- | --- | --- | --- |
| The | spectrum | of H | V is denoted | by               | σ(H V ). |     |     |     |
Now, let (Ω,T) be a subshift over A and assume without loss of generality
that A ⊂ R. Then, (Ω,T) gives rise to the family (H ) of selfadjoint opera-
ω ω∈Ω
tors. These operators arise in the study of aperiodically ordered solids, so-called
quasicrystals. They exhibit interesting spectral features such as Cantor spectrum
of Lebesgue measure zero, purely singularly continuous spectrum and anomalous
transport. They have attracted a lot of attention in recent years (see, e.g., the
surveys [21, 85] and discussion below for details). Recently, Lenz has shown that
uniformityofcertainlocallyconstantcocyclesis intimately relatedto Cantorspec-
trumofLebesguemeasurezerofortheseoperators[63]. Thiscanbecombinedwith
| our main | result | to give | the | following | theorem | (see below | for details). |     |
| -------- | ------ | ------- | --- | --------- | ------- | ---------- | ------------- | --- |
Theorem 2. Let (Ω,T) be a minimal subshift which satisfies (B). If (Ω,T) is
aperiodic, then there exists a Cantor set Σ ⊂ R of Lebesgue measure zero with
| σ(H | )=Σ | for every | ω ∈Ω. |     |     |     |     |     |
| --- | --- | --------- | ----- | --- | --- | --- | --- | --- |
ω
This result covers all earlier results on Cantor spectrum of measure zero [1, 7,
8, 16, 24, 25, 63, 66, 73, 83, 84] as discussed below. More importantly, it gives
variousnew ones. Inparticular,itcoversalmostallcirclemapsandArnoux-Rauzy
subshifts.
Togiveaflavorofthesenewexamples,wementionthefollowingtheorem. Define
| for α,θ,β | ∈(0,1) | arbitrary, |     | the function |          |         |           |     |
| --------- | ------ | ---------- | --- | ------------ | -------- | ------- | --------- | --- |
|           | V      | :Z−→{0,1}, |     | by           | V (n):=χ |         | (nα+θ mod | 1), |
|           | α,β,θ  |            |     |              | α,β,θ    | [1−β,1) |           |     |
where χ denotes the characteristic function of the set M. These functions are
M
| called  | circle | maps.       |     |                |       |     |                     |     |
| ------- | ------ | ----------- | --- | -------------- | ----- | --- | ------------------- | --- |
| Theorem | 3.     | Let α∈(0,1) |     | be irrational. | Then, | we  | have the following: |     |
(a)For almost every β ∈(0,1), the spectrum σ(H ) is a Cantor set of Lebesgue
Vα,β,θ
| measure | zero | for every | θ ∈(0,1). |     |     |     |     |     |
| ------- | ---- | --------- | --------- | --- | --- | --- | --- | --- |
(b) If α has bounded continued fraction expansion, then σ(H ) is a Cantor set
Vα,β,θ
| of Lebesgue |     | measure | zero for | every | β ∈(0,1) | and every | θ ∈(0,1). |     |
| ----------- | --- | ------- | -------- | ----- | -------- | --------- | --------- | --- |
Remark 2. This result is particularly relevant as all earlier results on Cantor
spectrum for circle maps [1, 8, 24, 83, 84] only cover a set of parameters (α,β) of
| Lebesgue | measure | zero | in (0,1)×(0,1) |     | (cf. Appendix |     | A). |     |
| -------- | ------- | ---- | -------------- | --- | ------------- | --- | --- | --- |
Finally, we mention the following by-product of our investigation. Details (and
| precise | definitions) |     | will be discussed |     | in Section | 8.  |     |     |
| ------- | ------------ | --- | ----------------- | --- | ---------- | --- | --- | --- |
Theorem 4. Let (Ω,T) be a minimal subshift which satisfies (B) and (H ) the
ω ω∈Ω
associated family of operators. Then the Lyapunov exponent γ : R −→ [0,∞) is
continuous.
Thepaperisorganizedasfollows: InSection2westudycondition(B)andshow
its equivalence to various other conditions. As a by-product this shows unique
ergodicity of subshifts satisfying (B). Moreover, it is used in Section 3 to give a
proof of our main result. Stability of the results under certain operations on the
subshiftisdiscussedinSection4. InSection5wediscussexamplesforwhich(B)is
knowntohold. Newexamples,vizcertaincirclemapsandArnoux-Rauzysubshifts,
are given in Sections 6 and 7. Finally, the application to Schr¨odinger operators is
| discussed | in  | Section | 8.  |     |     |     |     |     |
| --------- | --- | ------- | --- | --- | --- | --- | --- | --- |

UNIFORM MULTIPLICATIVE ERGODIC THEOREM 5
2. Boshernitzan’s Condition (B)
In this section, we givevarious equivalentcharacterizationsof(B). This is made
preciseinTheorem5. Then,weprovideanewproofofuniqueergodicityforsystems
satisfying (B) in Theorem6. Theorem5 in some sense generalizesthe main results
of [62] and its proof heavily uses and extends ideas from there.
Tostateourresult,weneedsomepreparation. Westartbyintroducingavariant
of Boshernitzan’s condition (B). Namely, if (Ω,T) is a subshift, we define for w ∈
W(Ω) the set U by
w
U :={ω ∈Ω:∃n∈{0,1,...,|w|−1} such that ω(−n+1)...ω(−n+|w|)=w}.
w
If ω belongs to U , we say that w occurs in ω around one.
w
Definition 2.1. Let (Ω,T) be a subshift over A. Then, (Ω,T) is said to satisfy
condition (B’) if there exists an ergodic probability measure ν on Ω, a constant
C′ > 0, and a sequence (l′) in N with l′ → ∞ for n → ∞ such that ν(U ) ≥ C′
n n w
whenever w ∈W(Ω) with |w|=l′ for some n∈N.
n
Next, we discuss a consequence of Kingman’s ergodic theorem. Recall that
F :W(Ω)−→R is called subadditive if it satisfies F(xy)≤F(x)+F(y) whenever
x,y,xy ∈W(Ω), where (Ω,T) is an arbitrary subshift.
Proposition 2.2. Let (Ω,T) be a uniquely ergodic subshift with invariant proba-
bility measure µ. Let F : W(Ω) −→ R be subadditive, then there exists a number
Λ(F)∈R∪{−∞} with
Λ(F)= lim n−1F(ω(1)···ω(n))
n→∞
for µ-almost every ω in Ω.
Proof. For n∈N, we define the continuous function f :Ω−→R, by
n
f (ω):=F(ω(1)...ω(n)).
n
As F is subadditive, (f ) is a subadditive cocycle. Thus Kingman’s subadditive
n
theorem applies. This proves the statement. (cid:3)
Theorem 5. Let (Ω,T) be a minimal subshift over A. Then the following condi-
tions are equivalent:
(i) (Ω,T) satisfies (B).
(ii) (Ω,T) satisfies (B’).
(iii) (Ω,T)isuniquelyergodicandthereexistsasequence(l′)in Nwithl′ →∞
n n
for n → ∞ such that lim |w |−1F(w ) = Λ(F) for every subadditive
n→∞ n n
F and every sequence (w ) in W(Ω) with |w |=l′ for every n∈N.
n n n
The remainder of this section is devoted to a proof of this theorem. The proof
will be split into several parts.
Lemma 2.3. Let (Ω,T) be a minimal subshift. Then, (Ω,T) satisfies (B) if and
only if it satisfies (B’).
Proof. If (Ω,T) is periodic, validity of (B) and (B’) is immediate. Thus, we can
restrict our attention to aperiodic (Ω,T).
Apparently, ν(U ) ≤ |w|ν(V ) for all w ∈ W(Ω) and all ergodic probability
w w
measures ν on Ω. Thus, (B’) implies (B) (with the same ν, l , and C).
n

| 6   |     |     |     | D.DAMANIK,D.LENZ |     |     |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | --- | --- |
Conversely, assume that (Ω,T) satisfies (B). We will show that it satisfies (B’)
with l′ = [2l /3]+1, n ∈ N, and C′ = C/9. Here, for arbitrary a ∈ R, we set
| n            | n   |        |     |     |     |     |     |     |
| ------------ | --- | ------ | --- | --- | --- | --- | --- | --- |
| [a]:=sup{n∈Z |     | :n≤a}. |     |     |     |     |     |     |
Consider v ∈ W(Ω) with |v| = l′ for some n ∈ N. Choose w ∈ W(Ω) with
n
| |w|=l | such | that v is | a prefix | of w. | There are | two cases: |     |     |
| ----- | ---- | --------- | -------- | ----- | --------- | ---------- | --- | --- |
n
=xkx
| Case1.   | Thereexistsaprimitivex∈W(Ω)andaprefixxofxsuchthatw |     |     |     |     |     |     |     |
| -------- | -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
| for some | k ≥6.                                              |     |     |     |     |     |     |     |
e e
As (Ω,T) is minimal and aperiodic, the word x does not occur with arbitrarily
| high powers. | Thus, | we  | can find | y ∈W(Ω) | such | that |     |     |
| ------------ | ----- | --- | -------- | ------- | ---- | ---- | --- | --- |
:=xk−1y
|     |     |     |     | w   | ∈W(Ω) |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- |
satisfies |w| = l but xk is not a prefix of w. Now, as x is primitive, it does not
|     |     | n   |     | e   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
appearnon-triviallyinxk−1. Therefore,differentcopiesofw havedistance atleast
| (k−2)|x|.eThis |     |     |     |     | e   |     |     |     |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
gives
e
|             |       |                   |           |          | (k−2)|x|   |           |         | 1    |
| ----------- | ----- | ----------------- | --------- | -------- | ---------- | --------- | ------- | ---- |
|             |       | ν(U )≥(k−2)|x|ν(V |           |          | )≥         | |w|ν(V    | )≥      | C.   |
|             |       | w                 |           |          | w (k+2)|x| |           | w       | 2    |
|             |       | e                 |           |          | e          | (andeeven | e xk−1) |      |
| Moreover,by |       | const ruction,    | v         | is a sub | word of w  |           | o f     | with |
|             |       |                   |           |          | |v| 1      |           |         |      |
|             |       |                   |           |          | ≥ .e       |           |         |      |
|             |       |                   |           |          | |w| 2      |           |         |      |
| Putting     | these | estimates         | together, | we       | infer      |           |         |      |
e
|        |                                  |     |        | 1   | 1 1  |      | C   |      |
| ------ | -------------------------------- | --- | ------ | --- | ---- | ---- | --- | ---- |
|        |                                  |     | ν(U )≥ | ν(U | )≥ · | ·C = | .   |      |
|        |                                  |     | v      |     | w    |      |     |      |
|        |                                  |     |        | 2   | 2 2  |      | 4   |      |
| Case2. | TheredoesnotexistaprimietivexinW |     |        |     |      |      |     | =xkx |
andaprefixxofxwithw
| for some | k ≥6. |     |     |     |     |     |       |     |
| -------- | ----- | --- | --- | --- | --- | --- | ----- | --- |
|          |       |     |     |     |     |     | 1|w|. | e e |
Inthiscase,differentcopiesofw havedistanceatleast Therefore,wehave
6
1
|     |     |     |     | ν(U | )≥ |w|ν(V | )   |     |     |
| --- | --- | --- | --- | --- | --------- | --- | --- | --- |
|     |     |     |     | w   |           | w   |     |     |
6
and this gives
|     |     |     | 2   |     | 2 1          |     | 1     |     |
| --- | --- | --- | --- | --- | ------------ | --- | ----- | --- |
|     |     | ν(U | )≥  | ν(U | )≥ · ·|w|ν(V |     | )≥ C. |     |
|     |     |     | v   | w   |              | w   |       |     |
|     |     |     | 3   |     | 3 6          |     | 9     |     |
In both cases the desired estimates hold and the proof of the lemma is finished.
(cid:3)
We next give our proof of unique ergodicity for systems satisfying (B’). The
proof proceeds in two steps. In the first step, we use (B’) to show existence of
the frequencies along certain sequences. In the second step, we show existence of
the frequencies along all sequences. Let us emphasize that it is exactly this two-
stepprocedurewhichis underlyingthe proofofourmainresultonlocallyconstant
| matrices. | However,in |           | that case    | the | details are more | involved. |     |     |
| --------- | ---------- | --------- | ------------ | --- | ---------------- | --------- | --- | --- |
| We need   | the        | following | proposition. |     |                  |           |     |     |
Proposition 2.4. Let (Ω,T) be a subshift with ergodic probability measure ν. Let
| f :Ω−→R | be  | a bounded | measurable |     | function. Then, |     |     |     |
| ------- | --- | --------- | ---------- | --- | --------------- | --- | --- | --- |
n
1
|     |     |     | lim |     | f(Tkω)=ν(f) |     |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | --- | --- |
n,m≥0,n+m→∞n+m
k=X−m
| for ν-almost | every | ω ∈Ω. |     |     |     |     |     |     |
| ------------ | ----- | ----- | --- | --- | --- | --- | --- | --- |

|              |               | UNIFORM |             | MULTIPLICATIVE |           |          | ERGODIC | THEOREM |             | 7   |
| ------------ | ------------- | ------- | ----------- | -------------- | --------- | -------- | ------- | ------- | ----------- | --- |
| Proof.       | By Birkhoff’s |         | ergodic     | theorem,       |           | we have  | both    |         |             |     |
|              |               | 1 n−1   |             |                |           |          | 1       | 0       |             |     |
|              |               |         | f(Tkω)=ν(f) |                |           |          |         |         | f(Tkω)=ν(f) |     |
|              | lim           |         |             |                |           | and      | lim     |         |             |     |
|              | n→∞n          |         |             |                |           | m→∞m     |         |         |             |     |
|              |               | Xk=0    |             |                |           |          |         | k=X−m   |             |     |
| for ν-almost |               | every   | ω ∈Ω.       | Now,           | for every | sequence |         | (a )    | with        |     |
k k∈Z
|            |        |     |      | n    |     |      | 0     |         |     |     |
| ---------- | ------ | --- | ---- | ---- | --- | ---- | ----- | ------- | --- | --- |
|            |        |     |      | 1    |     |      | 1     |         |     |     |
|            |        |     | lim  |      | a = | lim  |       | a =a,   |     |     |
|            |        |     |      |      | k   |      |       | k       |     |     |
|            |        |     | n→∞n |      |     | m→∞m |       |         |     |     |
|            |        |     |      | kX=0 |     |      | k=X−m |         |     |     |
| one easily | infers |     |      |      |     |      |       |         |     |     |
|            |        |     |      |      |     | 1    | n     |         |     |     |
|            |        |     |      | lim  |     |      |       | a k =a. |     |     |
n,m≥0,n+m→∞n+m
k=X−m
(cid:3)
| The statement |     | follows | immediately. |     |     |     |     |     |     |     |
| ------------- | --- | ------- | ------------ | --- | --- | --- | --- | --- | --- | --- |
Theorem6. Ifthesubshift(Ω,T)satisfies(B’),itisuniquelyergodicandminimal.
Proof. Itsufficestoshowthatthefrequencieslim #w(x) existforeveryw ∈W.
|     |     |     |     |     |     |     | |x|→∞ | |x| |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
Then,thesystemisuniquelyergodicbystandardreasoning. Moreover,inthiscase,
| the system | is     | minimal   | as  | well as | all frequencies |        | are | positive | by (B’).      |     |
| ---------- | ------ | --------- | --- | ------- | --------------- | ------ | --- | -------- | ------------- | --- |
| Thus,      | let an | arbitrary |     | w ∈W(Ω) | be              | given. | We  | proceed  | in two steps. |     |
Step 1. For all ε > 0, there exists an n = n (ε) with #w(x) −ν(V ) ≤ ε
|          |        |      |     |     |     |     | 0   | 0   | |x|      | w        |
| -------- | ------ | ---- | --- | --- | --- | --- | --- | --- | -------- | -------- |
|          |        |      |     |     |     |     |     |     | (cid:12) | (cid:12) |
| whenever | |x|=l′ | with | n≥n | .   |     |     |     |     | (cid:12) | (cid:12) |
|          |        | n    |     | 0   |     |     |     |     | (cid:12) | (cid:12) |
#w(x)
Step 2. For ε > 0, there exists an N 0 = N 0 (ε) with −ν(V w ) ≤ ε
|x|
|          |       |     |     |     |     |     |     |     | (cid:12) | (cid:12) |
| -------- | ----- | --- | --- | --- | --- | --- | --- | --- | -------- | -------- |
| whenever | |x|≥N | 0 . |     |     |     |     |     |     | (cid:12) | (cid:12) |
|          |       |     |     |     |     |     |     |     | (cid:12) | (cid:12) |
Here, Step 2 follows easily from Step 1 by partitioning long words x into pieces
| of length | l′ with | sufficiently |     | large | n∈N. |     |     |     |     |     |
| --------- | ------- | ------------ | --- | ----- | ---- | --- | --- | --- | --- | --- |
n
Thus,weareleftwiththetaskofprovingStep1. Todoso,assumethecontrary.
|     |     |     |     |     |     | (l′ |     |     | l′  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Then, there exist δ > 0, (x n ) in W and ) in N with |x n | = , k(n)−→∞
|     |     |     |     |     |     | k(n) |     |     | k(n) |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | ---- | --- |
and
|     |     |     |     | #   | (x  | )    |      |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ---- | --- | --- | --- |
| (5) |     |     |     |     | w n | −ν(V | ) ≥δ |     |     |     |
w
|           |      |          |     | (cid:12) | |x n | |     | (cid:12) |     |     |     |
| --------- | ---- | -------- | --- | -------- | ------ | --- | -------- | --- | --- | --- |
|           |      |          |     | (cid:12) |        |     | (cid:12) |     |     |     |
|           |      |          |     | (cid:12) |        |     | (cid:12) |     |     |     |
| for every | n∈N. | Consider |     | (cid:12) |        |     | (cid:12) |     |     |     |
∞ ∞
|     |     |     |     |     | E := |     | U xk . |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | ------ | --- | --- | --- |
n\=1k[=n
| By (B’), | we have |     |       |     |          |     |        |     |     |     |
| -------- | ------- | --- | ----- | --- | -------- | --- | ------ | --- | --- | --- |
|          |         |     | ν(E)= |     | lim ν(∪∞ |     | U )≥C′ | >0. |     |     |
|          |         |     |       |     |          | k=n | xk     |     |     |     |
n→∞
| Thus, by | Proposition |     | 2.4, | we can | find | an ω | in E with |     |     |     |
| -------- | ----------- | --- | ---- | ------ | ---- | ---- | --------- | --- | --- | --- |
# (ω(−m)...ω(n))
w
| (6) |     |     | lim |     |     |     |     | =ν(V | ).  |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
|     |     |     |     |     |     | n+m |     |      | w   |     |
n,m≥0,n+m→∞
As ω belongs to E, there are infinitely many x occurring around one in ω. Now,
n
if we calculate the occurrences of w along this sequence of x n , we stay away from
ν(V )byatleastδ accordingto(5). Ontheotherhand,by(6),wecomearbitrarily
w
close to ν(V ) when calculating the frequency of w along any sequence of words
w
occurring in ω around one. This contradiction proves Step 1 and therefore finishes
| the proof | of the | theorem |     | by the | discussion | above. |     |     |     | (cid:3) |
| --------- | ------ | ------- | --- | ------ | ---------- | ------ | --- | --- | --- | ------- |

| 8   |     |     |     | D.DAMANIK,D.LENZ |     |     |     |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | --- | --- | --- |
Ournexttaskisto relate(B’)andconvergenceinsubadditiveergodictheorems.
| We need | two auxiliary |     | results. |     |     |     |     |     |     |
| ------- | ------------- | --- | -------- | --- | --- | --- | --- | --- | --- |
Proposition 2.5. Let (Ω,T) be a uniquely ergodic subshift and F : W(Ω) −→ R
| be subadditive. |     | Then, | limsup | |x|−1F(x)≤Λ(F). |     |     |     |     |     |
| --------------- | --- | ----- | ------ | --------------- | --- | --- | --- | --- | --- |
|x|→∞
Proof. Define f asinthe proofofProposition2.2. Then, the statementisa direct
n
(cid:3)
| consequence | of  | Corollary | 2 in | [39]. |     |     |     |     |     |
| ----------- | --- | --------- | ---- | ----- | --- | --- | --- | --- | --- |
Proposition 2.6. Let (Ω,T) be a uniquely ergodic subshift with invariant proba-
bility measure µ. Let w ∈W(Ω) be arbitrary and denote by χ the characteristic
Uw
| function | of U | . Then, |     |     |     |     |     |     |     |
| -------- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- |
w
n−1
1
|     |     |     | lim |     | χ (Tkω)=µ(U |     | )   |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
|     |     |     |     |     | Uw          |     | w   |     |     |
n→∞n
Xk=0
| uniformly | in ω | ∈Ω. |     |     |     |     |     |     |     |
| --------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. AsU isbothclosedandopen,thecharacteristicfunctionχ iscontinuous.
|           | w          |         |             |         |             |     |                | Uw          |         |
| --------- | ---------- | ------- | ----------- | ------- | ----------- | --- | -------------- | ----------- | ------- |
| Thus, the | statement  | follows | from        | unique  | ergodicity. |     |                |             | (cid:3) |
| Now,      | our result | on      | subadditive | ergodic | theorems    |     | and (B’) reads | as follows. |         |
Lemma 2.7. Let (Ω,T) be a uniquely ergodic and minimal subshift. Let (w ) be
n
a sequence in W(Ω) with |w |−→∞, n → ∞. Then, the following assertions are
n
equivalent:
| (i)  | lim   | |w |−1F(w | )=Λ(F) |          | for every | subadditive | F :W(Ω)−→R. |     |     |
| ---- | ----- | --------- | ------ | -------- | --------- | ----------- | ----------- | --- | --- |
|      | n→∞   | n         | n      |          |           |             |             |     |     |
|      |       |           | C′     |          | )≥C′      |             |             |     |     |
| (ii) | There | exists a  | >0     | with µ(U | wn        | for         | every n∈N.  |     |     |
Proof. The proof can be thought of as an adaptation and extension of the proofs
| of Lemma | 3.1 and | Lemma | 3.2 | in [62] | to our | setting. |     |     |     |
| -------- | ------- | ----- | --- | ------- | ------ | -------- | --- | --- | --- |
(i) =⇒ (ii). Assume the contrary. Then, the sequence (µ(U )) is not bounded
wn
awayfromzero. By passing to a subsequence, we may then assume without loss of
| generality | that |     |     |     |     |     |     |     |     |
| ---------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
∞
1
| (7) |     |     |     |     | µ(U )< | .   |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
|     |     |     |     |     | wn     | 2   |     |     |     |
nX=1
As (Ω,T) is minimal, we have µ(U wn )>0 for every n∈N. Moreover,by assump-
tion, we have
| (8) |     |     |     | |w |−→∞,n−→∞. |     |     |     |     |     |
| --- | --- | --- | --- | ------------- | --- | --- | --- | --- | --- |
n
For w,x ∈W(Ω), we say that w occurs in x around j ∈ {1,...,|x|} if there exists
| l∈N with | l ≤j   | <l+|w|−1   |                | and x(l)...x(l+|w|−1)=w. |              |          |             |     |     |
| -------- | ------ | ---------- | -------------- | ------------------------ | ------------ | -------- | ----------- | --- | --- |
| Now,     | define | for n∈N,   | the            | function                 | F n :W(Ω)−→R |          | by          |     |     |
|          | F      | n (x):=#{j | ∈{1,...,|x|}:w |                          |              | n occurs | in x around | j}. |     |
Here, #M denotes the cardinality of M. Thus F (x) measures the amount of
n
“space” covered in x by copies of w n . Obviously, −F n is subadditive for every
n∈N.

|                |     | UNIFORM | MULTIPLICATIVE |     | ERGODIC | THEOREM |     | 9   |
| -------------- | --- | ------- | -------------- | --- | ------- | ------- | --- | --- |
| The definition |     | of F n  | shows          |     |         |         |     |     |
m−|wn|−1
|     |     | F   | (ω(1)...ω(m))= |     |     | χ (Tkω) |     |     |
| --- | --- | --- | -------------- | --- | --- | ------- | --- | --- |
|     |     | n   |                |     |     | Uwn     |     |     |
kX=0
| for arbitrary | ω ∈Ω | and | m∈N. Thus, | by     | Proposition | 2.6, we | have |     |
| ------------- | ---- | --- | ---------- | ------ | ----------- | ------- | ---- | --- |
|               |      |     | lim        | |x|−1F | (x)=µ(U     | )       |      |     |
|               |      |     |            |        | n           | wn      |      |     |
|x|→∞
n∈N.
| for arbitrary | but | fixed |     |     |     |     |     |     |
| ------------- | --- | ----- | --- | --- | --- | --- | --- | --- |
Invokingthisequalityand(7)and(8),wecanchooseinductivelyforeveryk ∈N
| a number | n(k)∈N | with |     |     |     |     |     |     |
| -------- | ------ | ---- | --- | --- | --- | --- | --- | --- |
|          |        |      | |w  |     | |   |     |     |     |
n(k+1)
|     |     |     |     |     | >|w | |    |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- |
|     |     |     |     | 2   |     | n(k) |     |     |
and
k
|          |        |     |              | F n(j) | (x)    | 1    |     |     |
| -------- | ------ | --- | ------------ | ------ | ------ | ---- | --- | --- |
|          |        |     |              |        |        | < ,  |     |     |
|          |        |     | Xj=1         | |x|    |        | 2    |     |     |
| whenever | |x|≥|w |     | |. It is not | hard   | to see | that |     |     |
n(k+1)
∞
|     |     |     | F(x):= |     | F   | (x) |     |     |
| --- | --- | --- | ------ | --- | --- | --- | --- | --- |
n(2j)
Xj=1
is finite for every x ∈ W(Ω) and −F : W(Ω) −→ R, x 7→ −F(x), is subadditive.
| Therefore, | by our | assumption | (i)     | the limit |     |        |     |     |
| ---------- | ------ | ---------- | ------- | --------- | --- | ------ | --- | --- |
|            |        |            |         |           |     | F(w )  |     |     |
|            |        |            | −Λ(−F)= |           | lim | n      |     |     |
|            |        |            |         |           | n→∞ | |w n | |     |     |
∈N,
| exists. On | the other | hand, | for every | k   | we    | have  |     |     |
| ---------- | --------- | ----- | --------- | --- | ----- | ----- | --- | --- |
|            |           |       | F(w       | ) F | (w    | )     |     |     |
|            |           |       | n(2k)     |     | n(2k) | n(2k) |     |     |
|            |           |       |           | ≥   |       | =1    |     |     |
|            |           |       | |w        | |   | |w    | |     |     |     |
|            |           |       | n(2k)     |     | n(2k) |       |     |     |
as well as
|             |               |            | k             |         |           |              | 2k           |      |
| ----------- | ------------- | ---------- | ------------- | ------- | --------- | ------------ | ------------ | ---- |
| F(w n(2k+1) | )             | 1          |               |         |           | 1            |              | 1    |
|             | =             |            | F             | (w      |           | )≤           | F (w         | )< . |
|             |               |            | n(2j)         | n(2k+1) |           |              | n(j) n(2k+1) |      |
| |w n(2k+1)  | |             | |w n(2k+1) | | Xj=1        |         |           | |w n(2k+1) | | Xj=1         | 2    |
| This is a   | contradiction |            | and the proof | of      | this part | of the lemma | is finished. |      |
:W(Ω)−→R
(ii) =⇒ (i). Let F be subadditive. By Proposition 2.5, we have
F(x)
| (9) |     |     | limsup |     | ≤Λ(F). |     |     |     |
| --- | --- | --- | ------ | --- | ------ | --- | --- | --- |
|x|
|x|→∞
| Thus, it | remains | to show |             |     |     |        |     |     |
| -------- | ------- | ------- | ----------- | --- | --- | ------ | --- | --- |
|          |         |         |             |     | F(w | )      |     |     |
|          |         |         | Λ(F)≤liminf |     |     | n .    |     |     |
|          |         |         |             | n→∞ |     | |w n | |     |     |
Assume the contrary. Then, Λ(F)>−∞andthere exists asubsequence (w ) of
n(k)
| (w n ) and | δ >0 | with |     |        |         |     |     |     |
| ---------- | ---- | ---- | --- | ------ | ------- | --- | --- | --- |
|            |      |      | F(w | n(k) ) |         |     |     |     |
| (10)       |      |      |     |        | ≤Λ(F)−δ |     |     |     |
|            |      |      | |w  | |      |         |     |     |     |
n(k)
#∗(x)
for every k ∈N. For w,x∈ W(Ω), we define to be the maximal number of
w
| disjoint copies | of  | w in x. |     |     |     |     |     |     |
| --------------- | --- | ------- | --- | --- | --- | --- | --- | --- |

| 10    |          |             | D.DAMANIK,D.LENZ |     |     |     |     |     |     |
| ----- | -------- | ----------- | ---------------- | --- | --- | --- | --- | --- | --- |
| It is | not hard | to see that |                  |     |     |     |     |     |     |
m−|w|−1
1
|     |     | |w|·#∗(ω(1)...ω(m))≥ |     |     |     | χ   | (Tkω) |     |     |
| --- | --- | -------------------- | --- | --- | --- | --- | ----- | --- | --- |
|     |     |                      | w   |     |     |     | Uw    |     |     |
2
Xk=0
| for all ω | ∈Ω and | m∈N. | By Proposition |       | 2.6, | this implies |     |     |     |
| --------- | ------ | ---- | -------------- | ----- | ---- | ------------ | --- | --- | --- |
|           |        |      |                | #∗(x) |      | 1            |     |     |     |
w
|           |      |      | liminf         |     | |w|≥  | µ(U w ). |     |     |     |
| --------- | ---- | ---- | -------------- | --- | ----- | -------- | --- | --- | --- |
|           |      |      | |x|→∞          | |x| |       | 2        |     |     |     |
| Combining | this | with | our assumption |     | (ii), | we infer |     |     |     |
|           |      |      |                | #∗  | (x)   | C′       |     |     |     |
wn(k)
| (11) |     |     | liminf |     | |w  | |≥     |     |     |     |
| ---- | --- | --- | ------ | --- | --- | ------ | --- | --- | --- |
|      |     |     |        | |x| |     | n(k) 2 |     |     |     |
|x|→∞
| for every | k ∈N. | By (9), | we can | choose | L such | that |     |     |     |
| --------- | ----- | ------- | ------ | ------ | ------ | ---- | --- | --- | --- |
0
C′
F(x)
| (12) |     |     |     | ≤Λ(F)+ |     | δ,  |     |     |     |
| ---- | --- | --- | --- | ------ | --- | --- | --- | --- | --- |
|      |     |     |     | |x|    |     | 16  |     |     |     |
whenever |x| ≥ L . Fix k ∈ N with |w | ≥ L . Using (11), we can now find
|     |     | 0   |     |     | n(k) | 0   |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
an L ∈ R such that every x ∈ W(Ω) with |x| ≥ L can be written as x =
| 1          |                 |          |            |     |     |     | 1   |     |     |
| ---------- | --------------- | -------- | ---------- | --- | --- | --- | --- | --- | --- |
| x 1 w n(k) | x 2 w n(k) ...x | l w n(k) | x l+1 with |     |     |     |     |     |     |
C′
|      |     |     | l−2 |     |      | |x| |     |     |     |
| ---- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
| (13) |     |     |     | ≥   |      | .   |     |     |     |
|      |     |     |     | 2   | 8 |w | |   |     |     |     |
n(k)
Now, considering only every other copy of w in x, we can write x as x =
n(k)
y w y ...y w y , with |y |≥|w |≥L , j =1,...,r+1, and by (13)
| 1 n(k) | 2 r | n(k) r+1 |     | j   | n(k) | 0    |     |     |     |
| ------ | --- | -------- | --- | --- | ---- | ---- | --- | --- | --- |
|        |     |          |     | l−2 | C′   | |x|  |     |     |     |
|        |     |          | r ≥ |     | ≥    | .    |     |     |     |
|        |     |          |     | 2   | 8    | |w | |     |     |     |
n(k)
| Using (12), | (10) and | this | estimate, | we  | can now | calculate |     |     |     |
| ----------- | -------- | ---- | --------- | --- | ------- | --------- | --- | --- | --- |
r+1
|     | F(x) |     | F(y    | )|y     | | F(w  | )r|w      | |    |     |     |
| --- | ---- | --- | ------ | ------- | ------ | --------- | ---- | --- | --- |
|     |      | ≤   |        | j j     | +      | n(k)      | n(k) |     |     |
|     | |x|  |     | |y     | j | |x| | |w     | |         | |x|  |     |     |
|     |      |     | Xj=1   |         |        | n(k)      |      |     |     |
|     |      |     | r+1    |         | C′ |y  | |         | r|w  | |   |     |
|     |      |     |        |         |        | j         | n(k) |     |     |
|     |      | ≤   | (Λ(F)+ |         | δ)     | +(Λ(F)−δ) |      |     |     |
|     |      |     |        |         | 16 |x| |           | |x|  |     |     |
Xj=1
|     |     |     |       | C′  | C′   | |x| |w     | |   |     |     |
| --- | --- | --- | ----- | --- | ---- | ---------- | --- | --- | --- |
|     |     | ≤   | Λ(F)+ | δ−  |      | n(k)       | δ   |     |     |
|     |     |     |       | 16  | 8 |w | n(k) | |x| |     |     |     |
C′
|     |     | ≤   | Λ(F)− | δ.  |     |     |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
16
As this holds for arbitrary x ∈ W(Ω) with |x| ≥ L , we arrive at the obvious
1
C′
| contradiction | Λ(F)≤Λ(F)− |     |     | δ. This | finishes | the proof. |     |     | (cid:3) |
| ------------- | ---------- | --- | --- | ------- | -------- | ---------- | --- | --- | ------- |
16
| Proof of | Theorem | 5.    |     |          |          |           |            |             |     |
| -------- | ------- | ----- | --- | -------- | -------- | --------- | ---------- | ----------- | --- |
|          |         | Given | the | previous | results, | the proof | is simple: | The equiva- |     |
lenceof(i)and(ii)isshowninLemma2.3. Theimplication(ii)=⇒(iii)followsfrom
Theorem 6 combined with Lemma 2.7. The implication (iii) =⇒ (ii) is immediate
(cid:3)
| from Lemma | 2.7. | This finishes | the | proof | of Theorem | 5.  |     |     |     |
| ---------- | ---- | ------------- | --- | ----- | ---------- | --- | --- | --- | --- |

|     |     | UNIFORM       |     | MULTIPLICATIVE |         | ERGODIC  |     | THEOREM  |     | 11  |
| --- | --- | ------------- | --- | -------------- | ------- | -------- | --- | -------- | --- | --- |
|     |     | 3. Uniformity |     | of             | Locally | Constant |     | Cocycles |     |     |
In this section we provide a proof of our main result, Theorem 1. As mentioned
already, the cornerstones of the proof are Theorem 5 and the so-called Avalanche
| Principle, | introduced |     | in [41] | and later | extended |     | in [15]. |     |     |     |
| ---------- | ---------- | --- | ------- | --------- | -------- | --- | -------- | --- | --- | --- |
We use the Avalanche Principle in the following form given in Lemma 5 of [15].
| Lemma | 3.1. | There | exist | constants | λ >0 | and | κ>0 | such that |     |     |
| ----- | ---- | ----- | ----- | --------- | ---- | --- | --- | --------- | --- | --- |
0
|     |     |     |     | N−1 |     | N−1 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
κ·N
|     | (cid:12) logkA | ...A | k+  | logkA | k−  |      | logkA | A k(cid:12) ≤   | ,   |     |
| --- | -------------- | ---- | --- | ----- | --- | ---- | ----- | --------------- | --- | --- |
|     |                | N    | 1   |       | j   |      |       | j+1 j           |     |     |
|     | (cid:12)       |      |     |       |     |      |       | (cid:12) exp(λ) |     |     |
|     | (cid:12)       |      |     | Xj=2  |     | Xj=1 |       | (cid:12)        |     |     |
|     | (cid:12)       |      |     |       |     |      |       | (cid:12)        |     |     |
|     | (cid:12)       |      |     |       |     |      |       | (cid:12)        |     |     |
whenever (cid:12)N =3P with P ∈N and A ,...,A are elements o (cid:12)f SL(2,R) such that
|     |          |         |     |           | 1           | N     |     |                       |     |     |
| --- | -------- | ------- | --- | --------- | ----------- | ----- | --- | --------------------- | --- | --- |
|     | • logkA  | k≥λ≥λ   |     | for every | j =1,...,N; |       |     |                       |     |     |
|     |          | j       |     | 0         |             |       |     |                       |     |     |
|     | • |logkA | k+logkA |     | k−logkA   |             | A k|< | 1λ  | for every j =1,...,N. |     |     |
|     |          | j       |     | j+1       | j           | j+1   |     |                       |     |     |
2
Remark 3. Actually, Lemma 5 in [15] is more generalin that more general N are
allowed.
Before we can give the proof of Theorem 1, we need one more auxiliary result.
Proposition 3.2. Let (Ω,T) be an arbitrary subshift and A : Ω −→ SL(2,R) a
| locally | constant | function. |     | Then, |     |     |     |     |     |     |
| ------- | -------- | --------- | --- | ----- | --- | --- | --- | --- | --- | --- |
1
0= lim sup |logkA(n,ω)k−logkA(n,ρ)k|:ω(1)...ω(n)=ρ(1)...ρ(n) .
|     | n→∞ | (cid:26)n |     |     |     |     |     |     |     | (cid:27) |
| --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | -------- |
Proof. As A is locally constant, there exists an N ∈ N such that A(ω) = A(ρ),
| whenever | ω(−N)...ω(N)=ρ(−N)... |     |     |     | ρ(N). |     | Thus, |     |     |     |
| -------- | --------------------- | --- | --- | --- | ----- | --- | ----- | --- | --- | --- |
A(n−2N,TNω)=A(n−2N,TNρ),
whenever n≥2N and ω(1)...ω(n)=ρ(1)...ρ(n). Moreover, for arbitrary matri-
SL(2,R),
| ces X,Y,Z | in  |     | we  | have |     |     |     |     |     |     |
| --------- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
logkYk−logkXk−logkZk≤logkXYZk≤logkXk+logkYk+logkZk,
where we used the triangle inequality as well as kMk = kM−1k for M ∈ SL(2,R).
| Finally, | we have |     |     |     |     |     |     |     |     |     |
| -------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
A(n,σ)=A(N,Tn−Nσ)A(n−2N,TNσ)A(N,σ).
(cid:3)
| Putting | these | three | equations | together, | we  | arrive | at  | the desired conclusion. |     |     |
| ------- | ----- | ----- | --------- | --------- | --- | ------ | --- | ----------------------- | --- | --- |
Remark 4. Letuspointoutthatthe previouspropositionis the onlypointinour
considerations where local constancy of A enters. In particular, our main result
| holds | for all | A for which |     | the conclusion | of  | the | proposition | holds. |     |     |
| ----- | ------- | ----------- | --- | -------------- | --- | --- | ----------- | ------ | --- | --- |
Proof of Theorem 1. Let (Ω,T) be a subshift satisfying (B) and let A : Ω −→
| SL(2,R) | be locally |     | constant. | We have | to  | show | that A | is uniform. |     |     |
| ------- | ---------- | --- | --------- | ------- | --- | ---- | ------ | ----------- | --- | --- |
Case 1. Λ(A) = 0: As A takes values in SL(2,R), we have kA(n,ω)k ≥ 1 and
the estimate
1
|     |     |     |     | 0≤liminf |     | logkA(n,ω)k |     |     |     |     |
| --- | --- | --- | --- | -------- | --- | ----------- | --- | --- | --- | --- |
|     |     |     |     | n→∞      | n   |             |     |     |     |     |
holds uniformly in ω ∈Ω. On the other hand, by Corollary 2 of [39], we have
1
|     |     |     |     | limsup | logkA(n,ω)k≤Λ(A) |     |     |     |     |     |
| --- | --- | --- | --- | ------ | ---------------- | --- | --- | --- | --- | --- |
n
n→∞

| 12        |            |            | D.DAMANIK,D.LENZ |         |            |     |               |
| --------- | ---------- | ---------- | ---------------- | ------- | ---------- | --- | ------------- |
| uniformly | in ω ∈Ω.   | This shows | the              | desired | uniformity |     | in this case. |
| Case      | 2. Λ(A)>0: | Define     | F :W(Ω)−→R       |         | by         |     |               |
F(x):=sup{logkA(n,ω)k:ω(1)...ω(n)=x}.
Apparently, F is subadditive. As discussed above, there exists then Λ(F) with
F(ω(1)...ω(n))
|     |     | Λ(F)= |     | lim |     |     |     |
| --- | --- | ----- | --- | --- | --- | --- | --- |
|     |     |       |     | n→∞ |     | n   |     |
forµ-almosteveryω ∈Ω. Ontheotherhand,bythemultiplicativeergodictheorem,
| there also | exists Λ(A) | with |     |     |     |     |     |
| ---------- | ----------- | ---- | --- | --- | --- | --- | --- |
logkA(n,ω)k
|     |     |     | Λ(A)= | lim |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- |
n
n→∞
for µ-almost every ω ∈ Ω. By Proposition 3.2, we infer that Λ(A) = Λ(F). Sum-
| marizing, | we have       |      |              |      |             |     |     |
| --------- | ------------- | ---- | ------------ | ---- | ----------- | --- | --- |
| (14)      |               |      | Λ(A)=Λ(F)>0. |      |             |     |     |
| Combining | this equation | with | Theorem      |      | 5, we infer |     |     |
|           |               |      |              | F(w  | )           |     |     |
|           |               |      | lim          |      | n =Λ(A),    |     |     |
|           |               |      | n→∞          | |w n | |           |     |     |
whenever(w )isasequencewith|w |=l′. Also,combining(14)withProposition
|     | n   |     |     | n   | n   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
2.5, we infer
|           |          | 1          |                    |      |       | F(x) |       |
| --------- | -------- | ---------- | ------------------ | ---- | ----- | ---- | ----- |
|           |          | limsup     | logkA(n,ω)k≤limsup |      |       |      | ≤Λ(A) |
|           |          | n          |                    |      |       | |x|  |       |
|           |          | n→∞        |                    |      | |x|→∞ |      |       |
| uniformly | in ω ∈Ω. | It remains | to                 | show |       |      |       |
1
|     |     | Λ(A)≤liminf |     |     | logkA(n,ω)k |     |     |
| --- | --- | ----------- | --- | --- | ----------- | --- | --- |
n
n→∞
| uniformly | in ω ∈Ω. | To do | so, let | ε>0 | with ε≤1/12 |     | be given. |
| --------- | -------- | ----- | ------- | --- | ----------- | --- | --------- |
∈N
The preceding considerations and Proposition 3.2 give existence of n 0 such
that with
l′
|     |     |     |     | l := | n0, |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- |
2
| the following | holds:                   |     |     |     |       |             |      |
| ------------- | ------------------------ | --- | --- | --- | ----- | ----------- | ---- |
| (I)           | logkA(n,ω)k≤Λ(A)(1+ε)n   |     |     | for | all ω | ∈Ω whenever | n≥l. |
| (II)          | logkA(2l,ω)k≥Λ(A)(1−ε)2l |     |     | for | all ω | ∈Ω.         |      |
| (III)         | Λ(A)(1−3ε)l≥λ            | .   |     |     |       |             |      |
0
2κ
| (IV) | <εΛ(A). |     |     |     |     |     |     |
| ---- | ------- | --- | --- | --- | --- | --- | --- |
lexp(λ0)
Here, λ and κ are the constants from Lemma 3.1. Using (II), subadditivity and
0
| (I), we | can calculate |     |     |              |     |     |     |
| ------- | ------------- | --- | --- | ------------ | --- | --- | --- |
|         | Λ(A)(1−ε)2l   |     | ≤   | logkA(2l,ω)k |     |     |     |
≤ logkA(l,ω)k+logkA(l,Tlω)k
≤ logkA(l,ω)k+Λ(A)(1+ε)l.
| This implies | Λ(A)(1−3ε)l≤logkA(l,ω)k |                            |     |     | and | therefore | by (III), |
| ------------ | ----------------------- | -------------------------- | --- | --- | --- | --------- | --------- |
| (15)         |                         | λ ≤Λ(A)(1−3ε)l≤logkA(l,ω)k |     |     |     |           |           |
0

|           |     | UNIFORM         |     | MULTIPLICATIVE |     | ERGODIC | THEOREM |         |     | 13  |
| --------- | --- | --------------- | --- | -------------- | --- | ------- | ------- | ------- | --- | --- |
| for every | ω   | ∈Ω. Moreover,by |     | subadditivity, |     | (I) and | (II),   | we have |     |     |
logkA(l,ω)k+logkA(l,Tlω)k−logkA(2l,ω)k
|               |     |       | (cid:12) (cid:12)logkA(l,ω)k+logkA(l,Tlω)k−logkA(2l,ω)k |                |     |         |     | (cid:12) |     |     |
| ------------- | --- | ----- | ------------------------------------------------------- | -------------- | --- | ------- | --- | -------- | --- | --- |
|               |     | =     |                                                         |                |     |         |     | (cid:12) |     |     |
|               |     | ≤     | Λ(A)2l(1+ε)−logkA(2l,ω)k                                |                |     |         |     |          |     |     |
|               |     | ≤     | Λ(A)2l(1+ε)−Λ(A)2l(1−ε)                                 |                |     |         |     |          |     |     |
|               |     | =     | Λ(A)4lε                                                 |                |     |         |     |          |     |     |
| for arbitrary |     | ω ∈Ω. | Using                                                   | the assumption |     | ε≤1/12, | we  | infer    |     |     |
1
| (16) | logkA(l,ω)k+logkA(l,Tlω)k−logkA(l,ω)k |     |     |     |     |     | ≤   | Λ(A)(1−3ε)l. |     |     |
| ---- | ------------------------------------- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- |
2
|     | (cid:12) |     |     |     |     |     | (cid:12) |     |     |     |
| --- | -------- | --- | --- | --- | --- | --- | -------- | --- | --- | --- |
Equation(cid:12)s (15) and (16) and (III) show that the Avala(cid:12)nche Principle, Lemma 3.1,
with
λ=Λ(A)(1−3ε)l
can be applied to the matrices A ,...,A , where N = 3P with P ∈ N arbitrary
|     |     |     |     | 1   |     | N   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
and
|     |     |     | A   | =A(l,T(j−1)lω), |     | j =1,...,N |     |     |     |     |
| --- | --- | --- | --- | --------------- | --- | ---------- | --- | --- | --- | --- |
j
| with | ω ∈Ω | arbitrary. | This | gives |     |     |     |     |     |     |
| ---- | ---- | ---------- | ---- | ----- | --- | --- | --- | --- | --- | --- |
|      |      |            |      | N−1   |     | N−1 |     |     |     |     |
κN
|      | (cid:12) logkA | ...A | k+  | logkA | k−  | logkA |     | A k(cid:12) ≤   | .   |     |
| ---- | -------------- | ---- | --- | ----- | --- | ----- | --- | --------------- | --- | --- |
|      |                | N    | 1   |       | j   |       | j+1 | j               |     |     |
|      | (cid:12)       |      |     |       |     |       |     | (cid:12) exp(λ) |     |     |
|      | (cid:12)       |      |     | Xj=2  |     | Xj=1  |     | (cid:12)        |     |     |
|      | (cid:12)       |      |     |       |     |       |     | (cid:12)        |     |     |
|      | (cid:12)       |      |     |       |     |       |     | (cid:12)        |     |     |
| This | yield(cid:12)s |      |     |       |     |       |     | (cid:12)        |     |     |
|      |                |      | N−1 |       |     | N−1   |     |                 |     |     |
κ·N
| logkA |     | ...A k | ≥   | logkA | A     | k− logkA | k−  |     |     |     |
| ----- | --- | ------ | --- | ----- | ----- | -------- | --- | --- | --- | --- |
|       | N   | 1      |     |       | j+1 j |          | j   |     |     |     |
exp(λ)
|     |     |     | Xj=1 |     |     | Xj=2 |     |     |     |     |
| --- | --- | --- | ---- | --- | --- | ---- | --- | --- | --- | --- |
κ·N
|     |     |     | ≥ (N | −1)Λ(A)(1−ε)2l−(N |     |     | −2)Λ(A)(1+ε)l− |     |     |     |
| --- | --- | --- | ---- | ----------------- | --- | --- | -------------- | --- | --- | --- |
exp(λ)
κ·N
|     |     |     | = Λ(A)Nl(1−3ε)+Λ(A)4εl− |     |     |     |     |     |     |     |
| --- | --- | --- | ----------------------- | --- | --- | --- | --- | --- | --- | --- |
exp(λ)
κ·N
|     |     |     | ≥ Λ(A)Nl(1−3ε)− |     |     |     | .   |     |     |     |
| --- | --- | --- | --------------- | --- | --- | --- | --- | --- | --- | --- |
exp(λ)
Here, we used (I) and (II) in the second step and positivity of Λ(A)4εl in the last
| step. | Dividing | by by | n:=Nl, | and | invoking | (IV), | we obtain |     |     |     |
| ----- | -------- | ----- | ------ | --- | -------- | ----- | --------- | --- | --- | --- |
1
| (17) |     |     | Λ(A)(1−4ε)≤ |     |     | logkA(n,ω)k |     |     |     |     |
| ---- | --- | --- | ----------- | --- | --- | ----------- | --- | --- | --- | --- |
n
| for all | ω ∈Ω   | and all   | n=3P       | ·l with | P ∈N. |     |     |     |     |     |
| ------- | ------ | --------- | ---------- | ------- | ----- | --- | --- | --- | --- | --- |
| We      | finish | the proof | by showing |         | that  |     |     |     |     |     |
1
| (18) |     |     | Λ(A)(1−44ε)≤ |     |     | logkA(n,ω)k |     |     |     |     |
| ---- | --- | --- | ------------ | --- | --- | ----------- | --- | --- | --- | --- |
n
for all n≥l and all ω ∈Ω. As ε was arbitrary, this gives the desired statement.
∈N∪{0}
| To  | show | (18), choose | ω   | ∈Ω and | and n≥l.   | Let | P   | be such | that |     |
| --- | ---- | ------------ | --- | ------ | ---------- | --- | --- | ------- | ---- | --- |
|     |      |              |     | 3P ·l  | ≤n<3P+1·l. |     |     |         |      |     |

14 D.DAMANIK,D.LENZ
Then, by (17) and subadditivity we have
1
Λ(A)(1−4ε) ≤ logkA(3P+2l,ω)k
3P+2l
1 1
≤ logkA(n,ω)k+ logkA(3P+2l−n,Tnω)k
3P+2l 3P+2l
1 n n
≤ logkA(n,ω)k· +Λ(A)(1+ε)(1− ),
n 3P+2l 3P+2l
where we could use (I) in the last estimate as, by assumption on n, 3P+2l−n ≥
3P+12l>l. Now, a direct calculation gives
3P+2l 1
Λ(A) 1+ε−5ε ≤ logkA(n,ω)k.
(cid:18) n (cid:19) n
As 3P+2l/n ≤ 9 by the very choice of P, the desired equation (18) follows easily.
This finishes the proof of our main theorem. (cid:3)
4. Stability of Uniform Convergence Under Substitutions
In the last section, we studied sufficient conditions on (Ω,T) to ensure property
(P): Every locally constant A:Ω−→SL(2,R) is uniform.
In this section, we consider “perturbations” (Ω(S),T) of (Ω,T) by substitutions S
and study how validity of (P) for (Ω,T) is related to validity of (P) for (Ω(S),T).
We start with the necessary notation. Let A and B be finite sets. A map
S : A −→ B∗ is called a substitution. Obviously, S can be extended to A∗ in the
obvious way. Moreover, for a two-sided infinite word (ω(n)) n∈Z over A, we can
define S(ω) by
S(ω):=···S(ω(−2))S(ω(−1))|S(ω(0))S(ω(1))S(ω(2))··· ,
where|denotesthepositionofzero. If(Ω,T)isasubshiftoverAandS :A−→B∗
is a substitution, we define Ω(S) by
Ω(S):={TkS(ω):ω ∈Ω,k ∈Z}.
Then,(Ω(S),T)isasubshiftoverB. Itisnothardtoseethat(Ω(S),T)isminimal
(uniquely ergodic) if Ω is minimal (uniquely ergodic).
Theorem7. Let(Ω,T)beaminimal uniquelyergodic subshift over Athatsatisfies
(P). Let S be a substitution over A. Then, (Ω(S),T) satisfies (P) as well.
Proof. Let B :Ω(S)−→SL(2,R) be locally constant. Define
A:Ω−→SL(2,R) by A(ω):=B(|S(ω(0))|,S(ω)).
Then, A is locally constant as well and
A(n,ω)=B(|S(ω(0)...ω(n−1))|,S(ω)).
In particular, we have
logkB(|S(ω(0)...ω(n))|,S(ω))k n+1 logkA(n,ω)k
(19) = · .
|S(ω(0)...ω(n))| |S(ω(0)...ω(n))| n+1
By
|S(ω(0)...ω(n))|= |S(a)|# (ω(0)...ω(n))
a
aX∈A

|            |            | UNIFORM |           | MULTIPLICATIVE | ERGODIC   |     | THEOREM |     | 15  |
| ---------- | ---------- | ------- | --------- | -------------- | --------- | --- | ------- | --- | --- |
| and unique | ergodicity |         | of (Ω,T), | the            | quotients |     |         |     |     |
n+1
|S(ω(0)...ω(n))|
converge uniformly in ω ∈ Ω towards a number ρ. From (19) and validity of (P)
| for (Ω,T) | we infer | that |     |     |     |     |     |     |     |
| --------- | -------- | ---- | --- | --- | --- | --- | --- | --- | --- |
logkB(|S(ω(0)...ω(n))|,S(ω))k
|     |     | lim |     |                  |     |     | =ρ·Λ(A) |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | ------- | --- | --- |
|     |     | n→∞ |     | |S(ω(0)...ω(n))| |     |     |         |     |     |
uniformly on Ω. As every σ ∈ Ω(S) has the form σ = TkS(ω) with |k| ≤
max{|S(a)|:a∈A}, uniform convergence of 1 logkB(n,σ)k follows. (cid:3)
n
In certaincases,aconverseofthis theoremholds. To be more precise,let (Ω,T)
be a subshift over A and S a substitution on A. Then, S is called recognizable
| (with respect |     | to (Ω,T)) | if there | exists | a locally | constant | map |     |     |
| ------------- | --- | --------- | -------- | ------ | --------- | -------- | --- | --- | --- |
S :Ω(S)−→Ω×Z
with S(TkS(ω)) = (ω,k), wheneever 0 ≤ k ≤ |S(ω(0))|. Recognizability is known
for various classes of substitutions that generate aperiodic subshifts, including all
e
primitive substitutions [72] and all substitutions of constant length that are one-
| to-one [3] | (cf. | the discussion |     | in [38]). |     |     |     |     |     |
| ---------- | ---- | -------------- | --- | --------- | --- | --- | --- | --- | --- |
Theorem 8. Let (Ω,T) be a uniquely ergodic minimal subshift over A. Let S be
a recognizable substitution over A. If (Ω(S),T) satisfies (P), then (Ω,T) satisfies
(P) as well.
| Proof. Let | B :Ω−→SL(2,R) |     |     | be locally | constant. | For     | σ ∈Ω(S) | define |     |
| ---------- | ------------- | --- | --- | ---------- | --------- | ------- | ------- | ------ | --- |
|            |               |     |     |            | B(ω) :    | σ =S(ω) |         |        |     |
A(σ)≡
|     |     |     |     | (cid:26) | id : | otherwise. |     |     |     |
| --- | --- | --- | --- | -------- | ---- | ---------- | --- | --- | --- |
Notethatσ =S(ω)ifandonlyifthesecondcomponentofS(σ)is0. AsS islocally
| constant,   | this | shows      | that A | is locally | constant        | as well. |       |      |     |
| ----------- | ---- | ---------- | ------ | ---------- | --------------- | -------- | ----- | ---- | --- |
|             |      |            |        |            |                 |          | e     | e    |     |
| Moreover,by |      | definition | of     | A and      | recognizability | of       | S, we | have |     |
A(|S(ω(0)...ω(n−1))|,S(ω))=B(n,ω).
(cid:3)
Now, the proof can be finished similarly to the proof of the previous theorem.
There is aninstance ofthe previous theoremthat deservesspecial attention, viz
subshifts derived by return words. Return words and the derived subshifts have
been discussed by various authors since they were first introduced by Durand in
| [32]. We | recall | the necessary |     | details | next. |     |     |     |     |
| -------- | ------ | ------------- | --- | ------- | ----- | --- | --- | --- | --- |
Let (Ω,T) be a minimal subshift and w ∈ W(Ω) arbitrary. Then, x ∈ W(Ω) is
calledareturnwordofw ifxw satisfiesthefollowingthreeproperties: itbelongsto
W(Ω),itstartswithwanditcontainsexactlytwocopiesofw. Wethenintroducea
newalphabetA consistingofthe returnwordsofw. Obviously,thereis anatural
w
map
|     |     |     |     | S   | :A −→A∗ |     |     |     |     |
| --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- |
w w
whichmaps the returnwordx ofw (which is a letter ofA ) to the wordx overA.
w
Partitioning every word ω ∈ Ω according to occurrences of w, we obtain a unique
| two-sided | infinite | word | ω w over | A w  | with   |     |     |     |     |
| --------- | -------- | ---- | -------- | ---- | ------ | --- | --- | --- | --- |
|           |          |      |          | T−kS | (ω )=ω |     |     |     |     |
|           |          |      |          |      | w w    |     |     |     |     |

| 16       |         |      |                      | D.DAMANIK,D.LENZ |     |         |     |        |     |     |
| -------- | ------- | ---- | -------------------- | ---------------- | --- | ------- | --- | ------ | --- | --- |
| for k ≤0 | maximal | with | ω(k)...ω(k+|w|−1)=w. |                  |     |         | We  | define |     |     |
|          |         |      |                      | Ω :={ω           |     | :ω ∈Ω}. |     |        |     |     |
|          |         |      |                      | w                | w   |         |     |        |     |     |
Then, (Ω ,T) is a subshift, called the subshift derived from (Ω,T) with respect to
w
w. It is not hard to see that (Ω w ,T) is minimal. Moreover, (Ω w ,T) is uniquely
ergodic if (Ω,T) is uniquely ergodic. Clearly, S is recognizable and (Ω,T) =
w
(Ω (S ),T) since the whole construction only depends on the (local) information
w w
of occurrences of w. Thus, we obtain the following corollary from the previous
theorem.
Corollary 1. Let (Ω,T) be a minimal uniquely ergodic subshift that satisfies (P).
| Let w ∈W(Ω) |     | be arbitrary. |     | Then, | (Ω w ,T) | satisfies | (P) | as well. |     |     |
| ----------- | --- | ------------- | --- | ----- | -------- | --------- | --- | -------- | --- | --- |
The aim of this paper is to study (P). Given that (B) is a sufficient condition
for (P), it is then naturalto ask for stability properties of (B) as well. It turns out
| that (B) | shares | the stability |     | features | of (P). |     |     |     |     |     |
| -------- | ------ | ------------- | --- | -------- | ------- | --- | --- | --- | --- | --- |
Theorem 9. Let (Ω,T) be a minimal uniquely ergodic subshift over A. Let S be a
| substitution | on  | A and     | (Ω(S),T) | the            | corresponding |     | subshift. |     |     |     |
| ------------ | --- | --------- | -------- | -------------- | ------------- | --- | --------- | --- | --- | --- |
| (a) If (Ω,T) |     | satisfies | (B), so  | does (Ω(S),T). |               |     |           |     |     |     |
(b) If (Ω(S),T)satisfies (B) and S is recognizable, then (Ω,T)satisfies (B) as well.
| Before | we  | can give | a proof, | we note | the | following | simple | observation. |     |     |
| ------ | --- | -------- | -------- | ------- | --- | --------- | ------ | ------------ | --- | --- |
Proposition 4.1. Let (Ω,T) be a minimal uniquely ergodic subshift satisfying (B)
| with length | scales |        | and constant |     | >0. | Then, |     |     |     |     |
| ----------- | ------ | ------ | ------------ | --- | --- | ----- | --- | --- | --- | --- |
|             |        | (l n ) |              |     | C   |       |     |     |     |     |
C
|          |         |           |     | |w|µ(V |        | )≥    | ,    |     |           |     |
| -------- | ------- | --------- | --- | ------ | ------ | ----- | ---- | --- | --------- | --- |
|          |         |           |     |        | w      | N     |      |     |           |     |
| whenever | w ∈W(Ω) | satisfies |     | l n /N | ≤|w|≤l | n for | some | n∈N | and N ∈N. |     |
Proof. Every w ∈W(Ω) with l /N ≤|w|≤l is a prefix of a v ∈W with |v|=l .
|               |     |           |          | n            |       | n   |       |      |     | n       |
| ------------- | --- | --------- | -------- | ------------ | ----- | --- | ----- | ---- | --- | ------- |
| Then, V       | ⊂V  | holds     | and (B)  | implies      |       |     |       |      |     |         |
|               | v   | w         |          |              |       |     |       |      |     |         |
|               |     |           |          | |v|          |       | |v| |       | C    |     |         |
|               |     |           | |w|µ(V w | )≥           | µ(V w | )≥  | µ(V v | )≥ . |     |         |
|               |     |           |          | N            |       | N   |       | N    |     |         |
| This finishes |     | the proof | of the   | proposition. |       |     |       |      |     | (cid:3) |
Proof of Theorem 9. Define M := {|S(a)| : a ∈ A} and denote the unique T-
| invariant | probability |     | measure | on Ω | (resp., | Ω(S)) | by µ | (resp., | µ ). |     |
| --------- | ----------- | --- | ------- | ---- | ------- | ----- | ---- | ------- | ---- | --- |
S
(a)We assumethat (Ω,T)satisfies(B) withlengthscales(l ) andconstantC >0.
n
Let w ∈ W(Ω(S)) with |w| = l n for some n ∈ N be given. Then, there exists a
| word v | ∈W(Ω) | such | that w | is a subword |     | of S(v) | and | satisfies | the estimate |     |
| ------ | ----- | ---- | ------ | ------------ | --- | ------- | --- | --------- | ------------ | --- |
|w|
| (20) |     |     |     |     | ≤|v|≤|w|. |     |     |     |     |     |
| ---- | --- | --- | --- | --- | --------- | --- | --- | --- | --- | --- |
M
| Choose | ω ∈Ω | arbitrary. | Obviously,         |     |     |                |     |     |     |     |
| ------ | ---- | ---------- | ------------------ | --- | --- | -------------- | --- | --- | --- | --- |
|        |      | #          | (S(ω(1)...ω(k)))≥# |     |     | (ω(1)...ω(k)). |     |     |     |     |
|        |      |            | w                  |     |     | v              |     |     |     |     |
Thus, counting occurrences of w ∈ S(ω) and occurrences of v in ω, we obtain by
unique ergodicity
|      |      |       | #        | (S(ω)(1)...S(ω)(n)) |      |     |      |     | # (ω(1)...ω(k)) |     |
| ---- | ---- | ----- | -------- | ------------------- | ---- | --- | ---- | --- | --------------- | --- |
| |w|µ | (V ) | = |w| | lim      | w                   |      |     | ≥|w| | lim | v               |     |
| S    | w    |       |          |                     |      |     |      |     |                 |     |
|      |      |       | n→∞      |                     | n    |     |      | k→∞ | kM              |     |
|      |      | |w|   |          | 1                   |      | 1   |      |     |                 |     |
|      |      | =     | µ(V v )≥ | |v|µ(V              | v )≥ |     | C,   |     |                 |     |
|      |      | M     |          | M                   |      | M2  |      |     |                 |     |

UNIFORM MULTIPLICATIVE ERGODIC THEOREM 17
where we used (20) in the second-to-last step and Proposition 4.1 combined with
(20)inthelaststep. Thisshows(B)for(Ω(S),T)alongthesamelengthscales(l )
n
with new constant C/M2.
(b) We assume that (Ω(S),T) satisfies (B) with constant C > 0 and length scales
(l ). By recognizability, there exists a map S : Ω(S) −→ Ω×Z and an N ∈ N
n
with S(TkS(ω))=(ω,k), whenever 0≤k ≤|S(ω(0))|, and S(ω)=S(ρ), whenever
e
ω(−N)...ω(N)=ρ(−N)...ρ(N). Let n be chosen such that
e 0 e e
l
n
≥N,
(cid:20)3M(cid:21)
for all n≥n .
0
Choose an arbitrary v ∈W(Ω) with |v|= ln for some n≥n .
3M 0
Let x,y ∈ W(Ω) be given with |x| = |y| =(cid:2) |v|(cid:3)and xvy ∈ W(Ω). By recogniz-
ability and our choice of the lengths of x,y and v, occurrences of S(xvy) in S(ω)
correspond to occurrences of v in ω for any ω ∈Ω. Thus, we obtain
# (ω(1)...ω(n))≥# (S(ω(1)...ω(n)))
v S(xvy)
for every n ∈ N and ω ∈ Ω. Therefore, a short calculation invoking unique ergod-
icity gives
# (ω(1)...ω(n)) # (S(ω(1)···ω(n)))
v S(xvy)
|v|µ(V ) = |v| lim ≥|v| lim
v
n→∞ n n→∞ n
|v| |S(ω(1)···ω(n))| # (S(ω(1)···ω(n)))
S(xvy)
≥ lim |S(xvy)|
|S(xvy)| n→∞ n |S(ω(1)···ω(n))|
1
≥ |S(xvy)|µ (V ),
3M
S S(xvy)
where we used the trivial bound |S(x)|/|x| ≥ 1 in the second-to-last step. By
construction, we have
l
n
≤|xvy|≤|S(xvy)|≤l .
n
2M
Thus, we can apply Proposition 4.1, and the assumption (B) on Ω(S), to our
estimate on |v|µ(V ) to obtain |v|µ(V ) ≥ C . As v ∈ W with |v| = ln was
v v 6M2 3M
arbitrary,weinfer(B)withthenewlengthscales[l
n
/3]forn≥n
0
andnew(cid:2)con(cid:3)stant
C/(6M2). (cid:3)
5. Examples Known to Satisfy (B)
InthissectionwediscusstheclassesofsubshiftsforwhichtheBoshernitzancon-
dition is either known or a simple consequence of known results. In our discussion
of the occurrence of zero-measure Cantor spectrum for Schr¨odinger operators in
Section 8, this will be relevant since all the models for which this spectral prop-
ertywas previouslyknownwillbe shownto satisfy (B). Hence we presenta unified
approachto all these results.
5.1. Examples Satisfying (PW): Linearly Recurrent Subshifts and Sub-
shifts Generated by Primitive Substitutions. Asubshift (Ω,T)overAsatis-
fies the condition (PW) (for positive weights) if there exists a constant C >0 such
that
# (x)
v
liminf |v|≥C for every v ∈W(Ω).
|x|→∞ |x|

| 18  |     |     |     | D.DAMANIK,D.LENZ |     |     |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | --- | --- |
This condition was introduced by Lenz in [62]. There, it was shown that the class
of subshifts satisfying (PW) is exactly the class of subshifts for which a uniform
subadditiveergodictheoremholds. Moreover,(PW)impliesminimalityandunique
ergodicity.
| The         | following | is obvious: |          |       |           |       |                   |      |
| ----------- | --------- | ----------- | -------- | ----- | --------- | ----- | ----------------- | ---- |
| Proposition | 5.1.      | If the      | subshift | (Ω,T) | satisfies | (PW), | then it satisfies | (B). |
The condition (PW) holds in many cases of interest. For example, it is easily
seen to be satisfied for all linearly recurrent subshifts. Here, a subshift (Ω,T) is
called linearly recurrent (or linearly repetitive) if there exists a constant K such
| that if v,w∈W(Ω) |     | with | |w|≥K|v|, |     | then v | is a subword | of w. |     |
| ---------------- | --- | ---- | --------- | --- | ------ | ------------ | ----- | --- |
We note:
Proposition5.2. Ifthesubshift(Ω,T)islinearlyrecurrent,thenitsatisfies(PW).
| The | class of linearly |     | recurrent | subshifts | was | studied, | for example, | in [33, 34]. |
| --- | ----------------- | --- | --------- | --------- | --- | -------- | ------------ | ------------ |
A popular way to generate linearly recurrent subshifts is via primitive substitu-
tions. A substitution S : A → A∗ is called primitive if there exists k ∈ N such
that for every a,b∈ A, Sk(a) contains b. Such a substitution generates a subshift
(Ω,T)asfollows. Itis easyto seethattherearem∈N anda∈AsuchthatSm(a)
Sm
begins with a. If we iterate on the symbol a, we obtain a one-sided infinite
limit, u, called a substitution sequence. Ω then consists of all two-sided sequences
forwhichallsubwordsarealsosubwordsofu. Onecanverifythatthisconstruction
is in fact independent of the choice of u,and hence Ω is uniquely determined by S.
| Prominent | examples  | are       | given  | by     |       |               |          |     |
| --------- | --------- | --------- | ------ | ------ | ----- | ------------- | -------- | --- |
|           | a7→ab,    |           | b7→a   |        |       | Fibonacci     |          |     |
|           | a7→ab,    |           | b7→ba  |        |       | Thue-Morse    |          |     |
|           | a7→ab,    |           | b7→aa  |        |       | Period        | Doubling |     |
|           | a7→ab,    |           | b7→ac, | c7→db, | d7→dc | Rudin-Shapiro |          |     |
| The       | following | was shown | in     | [34]:  |       |               |          |     |
Proposition 5.3. If the subshift (Ω,T) is generated by a primitive substitution,
| then it | is linearly | recurrent. |     |     |     |     |     |     |
| ------- | ----------- | ---------- | --- | --- | --- | --- | --- | --- |
It may happen that a non-primitive substitution generates a linearly recurrent
subshift. An example is given by a 7→ aaba, b 7→ b. In fact, the class of linearly
recurrent subshifts generated by substitutions was characterized in [25]. In partic-
ular,it turns out that a subshift generatedby a substitution is linearly recurrentif
| and only | if it is | minimal. |     |     |     |     |     |     |
| -------- | -------- | -------- | --- | --- | --- | --- | --- | --- |
5.2. Sturmian and Quasi-Sturmian Subshifts. Consider a minimal subshift
| (Ω,T) over   | A. Recall                | that | the      | associated | set | of words     | is given by |     |
| ------------ | ------------------------ | ---- | -------- | ---------- | --- | ------------ | ----------- | --- |
|              | W(Ω):={ω(k)···ω(k+n−1):k |      |          |            |     | ∈Z,n∈N,ω     | ∈Ω}.        |     |
| The (factor) | complexity               |      | function | p:N→N      | is  | then defined | by          |     |
| (21)         |                          |      |          | p(n)=#W    |     | (Ω),         |             |     |
n
| where W | (Ω)=W(Ω)∩An |     | and | # denotes | cardinality. |     |     |     |
| ------- | ----------- | --- | --- | --------- | ------------ | --- | --- | --- |
n
It is a fundamental result of Hedlund and Morsethat periodicity canbe charac-
| terized | in terms | of the | complexity | function | [44]: |     |     |     |
| ------- | -------- | ------ | ---------- | -------- | ----- | --- | --- | --- |

|     |     | UNIFORM | MULTIPLICATIVE |     |     | ERGODIC | THEOREM |     | 19  |
| --- | --- | ------- | -------------- | --- | --- | ------- | ------- | --- | --- |
Theorem 10 (Hedlund-Morse). (Ω,T) is aperiodic if and only if p(n)≥n+1 for
every n∈N.
Aperiodic subshifts of minimal complexity, p(n) = n+1 for every n ∈ N, exist
and they are called Sturmian. If the complexity function satisfies p(n) = n+k
N,
for n ≥ n 0 , k,n 0 ∈ the subshift is called quasi-Sturmian. It is known that
quasi-Sturmiansubshifts are exactly those subshifts that are a morphic image of a
| Sturmian | subshift; | compare |     | [18, 19, | 74]. |     |     |     |     |
| -------- | --------- | ------- | --- | -------- | ---- | --- | --- | --- | --- |
There are a large number of equivalent characterizations of Sturmian subshifts;
compare[9]. We aremainlyinterestedintheir geometricdescriptionintermsofan
irrational rotation. Let α ∈ (0,1) be irrational and consider the rotation by α on
the circle,
|     |     |     | R α :[0,1)→[0,1), |     |     | R α θ | ={θ+α}, |     |     |
| --- | --- | --- | ----------------- | --- | --- | ----- | ------- | --- | --- |
where {x} denotes the fractional part of x, {x} = x mod 1. The coding of the
rotation R according to a partition of the circle into two half-open intervals of
α
| length α | and 1−α, | respectively, |     | is  | given | by the | sequences |     |     |
| -------- | -------- | ------------- | --- | --- | ----- | ------ | --------- | --- | --- |
(Rnθ).
v (α,θ)=χ
|           |            |              |     | n                   |     | [0,α) | α         |     |     |
| --------- | ---------- | ------------ | --- | ------------------- | --- | ----- | --------- | --- | --- |
| We obtain | a subshift |              |     |                     |     |       |           |     |     |
|           | Ω          | α ={v(α,θ):θ |     | ∈[0,1)}             |     |       |           |     |     |
|           |            | ={v(α,θ):θ   |     | ∈[0,1)}∪{v˜(k)(α):k |     |       | ∈Z}⊂{0,1} | Z   |     |
which can be shown to be Sturmian. Here, v˜(k)(α) = χ (Rn+k0). Conversely,
|     |     |     |     |     |     | n   | (0,α] | α   |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- |
every Sturmian subshift is essentially of this form, that is, if Ω is minimal and has
complexity function p(n) = n+1, then up to a one-to-one morphism, Ω = Ω for
α
| some irrational |     | α∈(0,1). |     |     |     |     |     |     |     |
| --------------- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
Byuniformdistribution,thefrequenciesoffactorsofΩaregivenbytheLebesgue
measure of certain subsets of the torus. Explicitly, if we write I = [0,α) and
0
∈{0,1}n
I 1 =[α,1), then the word w =w 1 ...w n occurs in v(α,θ) at site k+1 if
| and only | if  |     |     |     |     |     |     |     |     |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n
|     |     | {kα+θ}∈I(w |     |     | ,...,w | ):= | R−j(I | ).  |     |
| --- | --- | ---------- | --- | --- | ------ | --- | ----- | --- | --- |
|     |     |            |     |     | 1      | n   | α     | wj  |     |
j\=1
This shows that the frequency of w is θ-independent and equal to the Lebesgue
measure of I(w 1 ,...,w n ). It is not hard to see that I(w 1 ,...,w n ) is an interval
| whose boundary |     | points | are elements |                 | of the | set |      |     |     |
| -------------- | --- | ------ | ------------ | --------------- | ------ | --- | ---- | --- | --- |
|                |     |        | P            | (α):={{−jα}:0≤j |        |     | ≤n}. |     |     |
n
The n+1 points ofP (α) partitionthe torusinto n+1 subintervalsand hence the
n
length h (α) of the smallest of these intervals bounds the frequency of a factor of
n
| length n | from below. | It  | is therefore |     | of interest | to  | study limsupnh | n (α). |     |
| -------- | ----------- | --- | ------------ | --- | ----------- | --- | -------------- | ------ | --- |
To this end we recall the notion of a continued fraction expansion; compare
∈N
[56, 79]. For every irrationalα∈(0,1), there are uniquely determined a k such
that
1
| (22) |     | α=[a | ,a  | ,a ,...]:= |     |     |     | .   |     |
| ---- | --- | ---- | --- | ---------- | --- | --- | --- | --- | --- |
|      |     |      | 1   | 2 3        |     |     |     |     |     |
1
a +
1
1
|     |     |     |     |     |     | a   | +   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
|     |     |     |     |     |     |     | a 3 +··· |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------- | --- | --- |

| 20  |     |     | D.DAMANIK,D.LENZ |     |     |     |     |     |     |
| --- | --- | --- | ---------------- | --- | --- | --- | --- | --- | --- |
pk
| The associated | rational |     | approximants |     | are | defined | by  |     |     |
| -------------- | -------- | --- | ------------ | --- | --- | ------- | --- | --- | --- |
qk
|       |                  | p   | =0, p    | =1,          | p   | =a p  | +p ,             |        |     |
| ----- | ---------------- | --- | -------- | ------------ | --- | ----- | ---------------- | ------ | --- |
|       |                  | 0   |          | 1            | k   | k k−1 | k−2              |        |     |
|       |                  | q   | =1, q    | =a           | , q | =a q  | +q .             |        |     |
|       |                  | 0   |          | 1 1          | k   | k k−1 | k−2              |        |     |
| These | rational numbers |     | are best | approximants |     | to α  | in the following | sense, |     |
| (23)  |                  |     | min      | |qα−p|=|q    |     | α−p   | |,               |        |     |
|       |                  |     |          |              |     | k     | k                |        |     |
p,q∈N
0<q<qk+1
| and the        | quality of | the approximationcan |      |        | be    | estimated | according | to  |     |
| -------------- | ---------- | -------------------- | ---- | ------ | ----- | --------- | --------- | --- | --- |
|                |            |                      | 1    |        |       |           | 1         |     |     |
| (24)           |            |                      |      | <|q    | k α−p | k |<      | .         |     |     |
|                |            |                      | q +q |        |       |           | q         |     |     |
|                |            |                      | k    | k+1    |       |           | k+1       |     |     |
| By definition, |            | we have              |      |        |       |           |           |     |     |
|                |            |                      | h    | n (α)= | min   | {qα}.     |           |     |     |
0<|q|≤n
Notice that for 0 < q ≤ n, we have min{{qα},{−qα}} = kqαk, where we denote
| kxk=min | p∈Z|x−p|. |     |     |     |     |     |     |     |     |
| ------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
In particular,
| (25) |     |     | h   | (α)= | min | kqαk. |     |     |     |
| ---- | --- | --- | --- | ---- | --- | ----- | --- | --- | --- |
n
0<q≤n
As noted by Hartman [43], this shows that h (α) can be expressed in terms of the
n
continued fraction approximants. Indeed, if we combine (23) and (25), we obtain:
| Lemma | 5.4 (Hartman). |         | If q           | ≤n<q     | ,   | then   |     |     |     |
| ----- | -------------- | ------- | -------------- | -------- | --- | ------ | --- | --- | --- |
|       |                |         | k              |          | k+1 |        |     |     |     |
|       |                |         |                | h (α)=|q |     | α−p |. |     |     |     |
|       |                |         |                | n        | k   | k      |     |     |     |
| This  | allows us      | to show | the following: |          |     |        |     |     |     |
Theorem 11. Every Sturmian subshift obeys the Boshernitzan condition (B).
| Proof. | We only need | to  | show that |     |       |     |     |     |     |
| ------ | ------------ | --- | --------- | --- | ----- | --- | --- | --- | --- |
| (26)   |              |     | limsupnh  |     | (α)≥C | >0. |     |     |     |
n
n→∞
We shall verify this on the subsequence n =q −1. Hartman’s lemma together
|           |       |      |     |     | k   | k+1 |     |     |     |
| --------- | ----- | ---- | --- | --- | --- | --- | --- | --- | --- |
| with (24) | shows | that |     |     |     |     |     |     |     |
1−q−1
|     |      |        |       |     |     | q      | −1      |       |     |
| --- | ---- | ------ | ----- | --- | --- | ------ | ------- | ----- | --- |
|     | n h  | (α)=(q | −1)|q | α−p | |≥  | k+1    | =       | k+1 . |     |
|     | k nk |        | k+1   | k   | k   |        |         | − 1   |     |
|     |      |        |       |     |     | q k +q | k+1 1+q | k q   |     |
k + 1
| Thus (26) | holds    | (with C        | =1/3, | say). |          |       |      |     | (cid:3) |
| --------- | -------- | -------------- | ----- | ----- | -------- | ----- | ---- | --- | ------- |
| Corollary | 2. Every | quasi-Sturmian |       |       | subshift | obeys | (B). |     |         |
(cid:3)
Proof. ThisfollowsfromTheorem11alongwiththestabilityresult,Theorem9.

|     |     | UNIFORM |     | MULTIPLICATIVE |     | ERGODIC | THEOREM |     | 21  |
| --- | --- | ------- | --- | -------------- | --- | ------- | ------- | --- | --- |
5.3. Interval Exchange Transformations. Subshifts generated by interval ex-
change transformations (IET’s) are natural generalizations of Sturmian subshifts.
They were studied, for example, in [13, 35, 36, 37, 53, 54, 55, 69, 77, 87, 88, 89].
IET’s are defined as follows. Given a probability vector λ = (λ ,...,λ ) with
|     |     |     |     |     |     |     |     | 1   | m   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
λ > 0 for 1 ≤ i ≤ m, we let µ = 0, µ = i λ , and I = [µ ,µ ). Let
| i   |     |     |     | 0   |     | i j=1 | j   | i i−1 | i   |
| --- | --- | --- | --- | --- | --- | ----- | --- | ----- | --- |
τ be a permutation of A = {1,...,m}, thatPis, τ ∈ S , the symmetric group.
|     |     |     | m   |     |     |     | m   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Then λτ = (λ ,...,λ ) is also a probability vector and we can form the
|     |     | τ−1(1) | τ−1(m) |     |     |     |     |     |     |
| --- | --- | ------ | ------ | --- | --- | --- | --- | --- | --- |
corresponding µτ and Iτ. Denote the unit interval [0,1) by I. The (λ,τ) interval
|          |                | i   | i   |              |     |     |     |     |     |
| -------- | -------------- | --- | --- | ------------ | --- | --- | --- | --- | --- |
| exchange | transformation |     | is  | then defined |     | by  |     |     |     |
+µτ
|              | T :I | →I,       | T(x)=x−µ |             |     | for x∈I         | , 1≤i≤m. |     |     |
| ------------ | ---- | --------- | -------- | ----------- | --- | --------------- | -------- | --- | --- |
|              |      |           |          |             | i−1 | τ(i)−1          | i        |     |     |
| It exchanges | the  | intervals | I        | i according | to  | the permutation | τ.       |     |     |
The transformation T is invertible and its inverse is given by the (λτ,τ−1) in-
| terval | exchange | transformation. |     |     |     |     |     |     |     |
| ------ | -------- | --------------- | --- | --- | --- | --- | --- | --- | --- |
Tn(x)∈I
The symbolic coding of x∈I is ω n (x)=i if i . This induces a subshift
| over the | alphabet | A   | : Ω | ={ω(x):x∈I}. |     |     |     |     |     |
| -------- | -------- | --- | --- | ------------ | --- | --- | --- | --- | --- |
|          |          | m   | λ,τ |              |     |     |     |     |     |
Sturmian subshifts correspond to the case of two intervals as a first return map
| construction | shows. |     |     |     |     |     |     |     |     |
| ------------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Keane [53] proved that if the orbits of the discontinuities µ of T are all infinite
i
andpairwisedistinct, then T is minimal. Inthis case,the coding is one-to-oneand
the subshift is minimal and aperiodic. This holds in particular if τ is irreducible
and λ is irrational. Here, τ is called irreducible if τ({1,...,k}) 6= ({1,...,k}) for
| every k | <m and | λ is | called | irrational | if  | the λ are rationally |     | independent. |     |
| ------- | ------ | ---- | ------ | ---------- | --- | -------------------- | --- | ------------ | --- |
i
Regarding property (B), Boshernitzan has proved two results. First, in [12] the
| following | is shown: |     |     |     |     |     |     |     |     |
| --------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 12 (Boshernitzan). For every irreducible τ ∈ S and for Lebesgue al-
m
| most every | λ,  | the subshift |     | satisfies |     | (B). |     |     |     |
| ---------- | --- | ------------ | --- | --------- | --- | ---- | --- | --- | --- |
|            |     |              | Ω   | λ,τ       |     |      |     |     |     |
In fact, Boshernitzan shows that for every irreducible τ ∈S and for Lebesgue
m
almost every λ, the subshift Ω satisfies a stronger condition where the sequence
λ,τ
of n’s for which η(n) is large cannot be too sparse. This condition is easily seen to
| imply | (B), and | hence | the theorem |     | above. |     |     |     |     |
| ----- | -------- | ----- | ----------- | --- | ------ | --- | --- | --- | --- |
Note that when combined with Keane’s minimality result, Theorem 12 implies
that almost every subshift arising from an interval exchange transformation is
uniquely ergodic. The latter statement confirms a conjecture of Keane [53] and
had earlier been provenby different methods by Masur [69] and Veech [88]. Keane
had in fact conjectured that all minimal interval exchange transformations would
give rise to a uniquely ergodic system. This was disproved by Keynes and Newton
[55] using five intervals, and then by Keane [54] using four intervals (the smallest
possiblenumber). Theconjecturewasthereforemodifiedin[54]andthenultimately
| proven | by Masur | and | Veech. |     |     |     |     |     |     |
| ------ | -------- | --- | ------ | --- | --- | --- | --- | --- | --- |
In a different paper, [13], Boshernitzan singles out an explicit class of subshifts
arisingfromintervalexchangetransformationsthatsatisfy(B).Thetransformation
T issaidtobe of(rational)rankk ifthe µ i spanak-dimensionalspaceoverQ(the
| field of | rational | numbers).       |     |     |     |                      |     |           |      |
| -------- | -------- | --------------- | --- | --- | --- | -------------------- | --- | --------- | ---- |
|          |          |                 |     | If  | has | rank 2, the subshift |     | satisfies | (B). |
| Theorem  | 13       | (Boshernitzan). |     | T   |     |                      | Ω   | λ,τ       |      |

| 22  |     |     | D.DAMANIK,D.LENZ |           |      |     |     |     |
| --- | --- | --- | ---------------- | --------- | ---- | --- | --- | --- |
|     |     |     |                  | 6. Circle | Maps |     |     |     |
Let α ∈ (0,1) be irrational and β ∈ (0,1) arbitrary. The coding of the rotation
R α according to a partition into two half-open intervals of length β and 1−β,
| respectively, | is given | by  | the sequences |     |     |     |     |     |
| ------------- | -------- | --- | ------------- | --- | --- | --- | --- | --- |
(Rnθ).
|           |            |     | v n (α,β,θ)=χ |     | [0,β)         | α   |     |     |
| --------- | ---------- | --- | ------------- | --- | ------------- | --- | --- | --- |
| We obtain | a subshift |     |               |     |               |     |     |     |
| (27)      |            | Ω   | ={v(α,β,θ):θ  |     | ∈[0,1)}⊂{0,1} |     | Z . |     |
α,β
Subshifts generated this way are usually called circle map subshifts or subshifts
generated by the coding of a rotation. These natural generalizations of Sturmian
| subshifts | were studied, |     | for example, | in  | [1, 2, 10, | 28, 29, | 30, 48, | 52, 80]. |
| --------- | ------------- | --- | ------------ | --- | ---------- | ------- | ------- | -------- |
To the best of our knowledge, the Boshernitzan condition for this class of sub-
shifts has not been studied explicitly. It is, however,intimately related to classical
results on inhomogeneous diophantine approximationproblems. In this section we
make this connection explicit and study the condition (B) for circle map subshifts.
To describe the relation of frequencies of finite words occurring in a subshift to
the length of intervals on the circle, let us write, in analogy to the Sturmian case,
I = [0,β) and I = [β,1). The word w = w ...w ∈ {0,1}n occurs in v(α,β,θ)
| 0           |        | 1    |     |     | 1   | n   |     |     |
| ----------- | ------ | ---- | --- | --- | --- | --- | --- | --- |
| at site k+1 | if and | only | if  |     |     |     |     |     |
n
|     |     | Rk(θ)∈I(w |     |        |       | R−j(I |       |     |
| --- | --- | --------- | --- | ------ | ----- | ----- | ----- | --- |
|     |     |           |     | ,...,w | n ):= |       | wj ). |     |
|     |     |           | α   | 1      |       | α     |       |     |
j\=1
Thus the frequency of w is θ-independent and equal to the Lebesgue measure of
I(w 1 ,...,w n ). Moreover, I(w 1 ,...,w n ) is an interval whose boundary points are
| elements | of the set |                      |     |     |     |             |     |     |
| -------- | ---------- | -------------------- | --- | --- | --- | ----------- | --- | --- |
|          | P          | (α,β):={{−jα+kβ}:1≤j |     |     |     | ≤n, 0≤k≤1}. |     |     |
n
This shows in particular that Ω is quasi-Sturmian when β ∈ Z+αZ as in this
α,β
case P (α,β) splits the unit interval into n+k subintervals for large n. On the
n
other hand, when β 6∈ Z+αZ, P n (α,β) contains 2n elements and the complexity
| of Ω is | p(n)=2n | for | n large | enough. |     |     |     |     |
| ------- | ------- | --- | ------- | ------- | --- | --- | --- | --- |
α,β
Again,thepointsofP n (α,β)partitionthetorusinto2n(resp.,n+k)subintervals
andhencethelengthh (α,β)ofthesmallestoftheseintervalsboundsthefrequency
n
| of a factor | of length                    | n   | from below. | Explicitly, | we  | have    |                |     |
| ----------- | ---------------------------- | --- | ----------- | ----------- | --- | ------- | -------------- | --- |
| h           | n (α,β)=min{kqα+rβk:0≤|q|≤n, |     |             |             |     | 0≤r ≤1, | (q,r)6=(0,0)}. |     |
| Let us      | also define                  |     |             |             |     |         |                |     |
h˜
n (α,β)=min{kqα+βk:0≤|q|≤n}.
| Then h | (α,β)≤h˜ | (α,β) | and therefore |     |     |     |     |     |
| ------ | -------- | ----- | ------------- | --- | --- | --- | --- | --- |
| n      |          | n     |               |     |     |     |     |     |
limsupnh˜
| (28) |     |     | (α,β)=0⇒limsupnh |     |     | (α,β)=0. |     |     |
| ---- | --- | --- | ---------------- | --- | --- | -------- | --- | --- |
|      |     |     | n                |     |     | n        |     |     |
|      |     | n→∞ |                  |     | n→∞ |          |     |     |
SincewesawinTheorem11abovethatthepointsofP (α)arenicelyspacedfor
n
manyvaluesofn,the Boshernitzanconditioncanonlyfailforacirclemapsubshift
Ω if the orbit of the α-rotation comes too close to β. In other words, to prove
α,β
such a negative result for a circle map subshift, it should be sufficient to study
| h˜ (α,β), | followed | by an | application | of  | (28). |     |     |     |
| --------- | -------- | ----- | ----------- | --- | ----- | --- | --- | --- |
n

|     |     | UNIFORM |     | MULTIPLICATIVE |     | ERGODIC | THEOREM |     | 23  |
| --- | --- | ------- | --- | -------------- | --- | ------- | ------- | --- | --- |
Motivated by Hardy and Littlewood [42], Morimoto [70, 71] carried out an in-
depth analysis of the asymptotic behavior of the numbers h˜ (α,β). Morimoto’s
n
results and related ones were summarized in [57]. While it is possible to deduce
consequencesregardingtheBoshernitzanconditionfromthesepapers,wechooseto
give direct and elementary proofs of our positive results below and make reference
| to a specific | theorem |     | of Morimoto |     | only for | a complementary |     | negative result. |     |
| ------------- | ------- | --- | ----------- | --- | -------- | --------------- | --- | ---------------- | --- |
Our first result shows that the Boshernitzancondition holds in almostall cases.
Theorem 14. Let α∈(0,1) be irrational. Then the subshift Ω satisfies (B) for
α,β
| Lebesgue | almost | every | β ∈(0,1). |     |     |     |     |     |     |
| -------- | ------ | ----- | --------- | --- | --- | --- | --- | --- | --- |
Proof. Denote the set of β’s for which the Boshernitzan condition fails by N(α),
|     |     | N(α)={β |     | ∈(0,1):Ω |     | does | not satisfy | (B)}. |     |
| --- | --- | ------- | --- | -------- | --- | ---- | ----------- | ----- | --- |
α,β
| By (26) | and Theorem |     | 11, there | exists | a sequence |     | n →∞ | such that |     |
| ------- | ----------- | --- | --------- | ------ | ---------- | --- | ---- | --------- | --- |
k
|     |     |     |     | liminfn | k h nk | (α)=C | >0. |     |     |
| --- | --- | --- | --- | ------- | ------ | ----- | --- | --- | --- |
k→∞
ε
Let ε>0 with ε<C be given and denote the -neighborhood of the set {{qα}:
2n
0<|q|≤n}byU(ε,n). Clearly,everyβ ∈N(α)belongstoU(ε,n )fork ≥k (β).
|     |     |     |     |     |     |     |     | k   | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Therefore,
∞
| (29) |     | N(α)⊆liminfU(ε,n |     |     |     | )=  | U(ε,n | ).  |     |
| ---- | --- | ---------------- | --- | --- | --- | --- | ----- | --- | --- |
|      |     |                  |     |     |     | k   |       | k   |     |
k→∞
m[=1k\≥m
The sets
|     |     |     |     | S   | =   | U(ε,n | )   |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- |
|     |     |     |     | m   |     |       | k   |     |     |
k\≥m
obeyS ⊆S and|S |≤εforeverym; |·|denotingLebesguemeasure. Hence,
| m   | m+1 |     | m   |              |     |          |     |     |     |
| --- | --- | --- | --- | ------------ | --- | -------- | --- | --- | --- |
|     |     |     |     | liminfU(ε,n  |     | k ) ≤ε.  |     |     |     |
|     |     |     |     | (cid:12) k→∞ |     | (cid:12) |     |     |     |
|     |     |     |     | (cid:12)     |     | (cid:12) |     |     |     |
|     |     |     |     | (cid:12)     |     | (cid:12) |     |     |     |
It follows that N(α) has zero L (cid:12)ebesgue measur (cid:12)e. (cid:3)
The next result concerns a subclass of α’s for which the Boshernitzan condition
| holds for | all β’s. |     |     |     |     |     |     |     |     |
| --------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 15. Let α ∈ (0,1) be irrational with bounded continued fraction coeffi-
| cients, that | is,   | a ≤C. | Then, | Ω        | satisfies | (B) | for every | β ∈(0,1). |     |
| ------------ | ----- | ----- | ----- | -------- | --------- | --- | --------- | --------- | --- |
|              |       | n     |       | α,β      |           |     |           |           |     |
| Proof. By    | Lemma | 5.4   | and   | (24), we | have      |     |           |           |     |
1
|     |     |     |     | h   | (α)> |     | ,   |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
n
q k +q k+1
| where k | is chosen | such | that | q ≤n<q |     | . Thus, | for every | n, we have |     |
| ------- | --------- | ---- | ---- | ------ | --- | ------- | --------- | ---------- | --- |
|         |           |      |      | k      | k+1 |         |           |            |     |
|         |           |      |      | n      |     | q       |           | 1          |     |
k
| (30) |     | nh  | n (α)> |      | ≥   |         | ≥   | .   |     |
| ---- | --- | --- | ------ | ---- | --- | ------- | --- | --- | --- |
|      |     |     |        | q +q |     | (a +2)q |     | C+2 |     |
|      |     |     |        | k    | k+1 | k+1     | k   |     |     |
Now assume there exists β ∈ (0,1) such that Ω does not satisfy (B). Let
α,β
ε=(7C+14)−1.
|     |     | Aslimsup |     | n→∞ nε(n)=0,wehavenε(n)<ǫforeverysufficiently |     |     |     |     |     |
| --- | --- | -------- | --- | --------------------------------------------- | --- | --- | --- | --- | --- |
large n. Thus, for each such n we can find a word of length n with frequency less
than ε/n. Now, each such word corresponds to an interval with length less than
ε/n with boundary points in P n (α,β). Moreover, invoking (30) and the fact that
ǫ<1/(C+2), we infer that the length of the intervalhas the form |m α−β−k |
n n

| 24  |     |     |     | D.DAMANIK,D.LENZ |     |     |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | --- | --- |
with |m n | ≤ n. To summarize, we see that for every n large enough there exist
| k ,m with | |m  | |≤n such | that |     |     |     |     |     |
| --------- | --- | -------- | ---- | --- | --- | --- | --- | --- |
| n n       | n   |          |      |     |     |     |     |     |
ε
|     |     |     |     | |m α−β−k |     | |≤ . |     |     |
| --- | --- | --- | --- | -------- | --- | ---- | --- | --- |
|     |     |     |     | n        | n   | n    |     |     |
Clearly, the mapping n 7→ m n can take on each value only finitely many times.
Therefore, there exists a sequence n →∞ such that m 6=m . This implies
|     |     |     |     |     | j   |     | nj nj+1 |     |
| --- | --- | --- | --- | --- | --- | --- | ------- | --- |
m nj+1 −m nj α− k nj+1 −k nj ≤ m nj+1 α−β−k nj+1 + m nj α−β−k nj
(cid:12)(cid:0) (cid:1) (cid:0) (cid:1)(cid:12) (cid:12) ε ε (cid:12) (cid:12) (cid:12)
| (cid:12) |     |     |     |     | (cid:12)≤(cid:12) | +   | (cid:12) (cid:12) | (cid:12) |
| -------- | --- | --- | --- | --- | ----------------- | --- | ----------------- | -------- |
|          |     |     |     |     | n +1              | n   |                   |          |
|          |     |     |     |     | j                 | j   |                   |          |
2ε
≤ .
n
j
Since 0 < m nj+1 −m nj ≤ 2(n j +1) ≤ 3n j =: n˜ j , we obtain n˜ j h n˜j (α) ≤ 6ε <
| (C+2)−1,(cid:12)which |          | contrad(cid:12)icts |          | (30). |     |     |     | (cid:3) |
| --------------------- | -------- | ------------------- | -------- | ----- | --- | --- | --- | ------- |
|                       | (cid:12) |                     | (cid:12) |       |     |     |     |         |
This raises the question whether Ω α,β satisfies (B) for every β also in the case
whereαhasunbounded coefficientsa . Itis aconsequenceofaresultofMorimoto
n
| [71] that | this is not | the | case. |     |     |     |     |     |
| --------- | ----------- | --- | ----- | --- | --- | --- | --- | --- |
Theorem 16 (Morimoto). Let α ∈ (0,1) be irrational with unbounded continued
| fraction | coefficients. | Then, | there | exists |     | such | that |     |
| -------- | ------------- | ----- | ----- | ------ | --- | ---- | ---- | --- |
β ∈(0,1)
|     |     |     |     | limsupnh˜ | (α,β)=0. |     |     |     |
| --- | --- | --- | --- | --------- | -------- | --- | --- | --- |
n
n→∞
Corollary 3. Let α ∈ (0,1) be irrational with unbounded continued fraction coef-
| ficients. | Then, there | exists | β   | ∈(0,1) | such that | Ω   | does not satisfy (B). |     |
| --------- | ----------- | ------ | --- | ------ | --------- | --- | --------------------- | --- |
α,β
(cid:3)
| Proof. This | is an | immediate |     | consequence | of Theorem |     | 16 and (28). |     |
| ----------- | ----- | --------- | --- | ----------- | ---------- | --- | ------------ | --- |
We close this section with a brief discussion of the case where the circle
is partitioned into a finite number of half-open intervals. To be specific, let
0 < β < ··· < β < 1 and associate the intervals of the induced partition
| 1               |            | p−1     |         |              |                |     |     |     |
| --------------- | ---------- | ------- | ------- | ------------ | -------------- | --- | --- | --- |
| with p symbols: |            | Let β p | =β 0    | =0 and       |                |     |     |     |
|                 |            |         | v (θ)=k | ⇔Rn(θ)∈[β    |                | ,β  | ).  |     |
|                 |            |         | n       |              | α              | k   | k+1 |     |
| We obtain       | a subshift | over    | the     | alphabet     | {0,1,...,p−1}, |     |     |     |
|                 |            |         |         | Ω β ={v(θ):θ | ∈[0,1)}.       |     |     |     |
Again, the word w =w ...w ∈{0,1}n occurs in v(θ) at site k+1 if and only if
1 n
n
|     |     | Rkθ | ∈I(w | ,...,w | ):= | R−j(I | )    |     |
| --- | --- | --- | ---- | ------ | --- | ----- | ---- | --- |
|     |     |     | α    | 1      | n   |       | α wj |     |
j\=1
andthe connectedcomponentsofthe setsI(w ,...,w )areboundedbythe points
|      |     |        |     |      |        | 1      | n   |     |
| ---- | --- | ------ | --- | ---- | ------ | ------ | --- | --- |
| (31) |     | {−jα+β |     | :1≤j | ≤n,0≤k | ≤p−1}. |     |     |
k
nh˜
Recall that limsup n→∞ n (α,β) is an important quantity in the case of a par-
tition of the circle into two intervals. In fact, we showed that this quantity being
positive is a necessary condition for (B) to hold. When there are three or more in-
tervals,however,we willneed to require a muchstrongercondition asthe β i ’s may
now “take turns” in being well approximated by the α-orbit. Indeed, we shall now

UNIFORM MULTIPLICATIVE ERGODIC THEOREM 25
be interested in studying liminf nh˜ (α,γ) (for certain values of γ, associated
n→∞ n
with the β ’s). More precisely, define the following quantity:
i
M(α,γ)=liminf|n|·knα−γk.
|n|→∞
Let
P(α)={γ :M(α,γ)>0}.
Then, we have the following result:
Theorem 17. Let α ∈ (0,1) be irrational. Suppose that 0 = β < β < ··· <
0 1
β <β =1 are such that
p−1 p
β −β ∈P(α) for 0≤k6=l ≤p−1.
k l
Then the subshift (Ω ,T) satisfies the Boshernitzan condition (B).
β
Remarks. 1. This gives a finite number of conditions whose combination is a
sufficient condition for (B) to hold.
2. The set P(α) is non-empty for every irrational α. In fact, for every irrational α
there exists a suitable γ such that M(α,γ)>1/32; compare [79, Theorem IV.9.3].
3. We discuss in Appendix B how M(α,γ) can be computed with the help of the
so-called negative continued fraction expansion of α and the α-expansion of γ.
Proof. By (31), all frequencies of words of length n are bounded from below by
hˆ (α,β)=min{kqα+β −β k:0≤|q|≤n, 0≤k,l≤p−1, (q,k−l)6=(0,0)}.
n k l
As in our considerations above, we choose a sequence n →∞ such that
k
liminfn h (α)=C >0.
k→∞
k nk
By assumption, we have
D =min{M(α,β −β ):0≤k 6=l≤p−1}>0.
k l
Notice that with these choices of C and D, frequencies of words of length n are
k
bounded from below by
C−o(1) D−o(1)
hˆ (α,β)≥min , .
nk
(cid:26) n n (cid:27)
k k
Putting everything together, we obtain
limsupn·η(n)≥liminfn ·η(n )≥min{C,D}>0,
k k
n→∞ k→∞
and hence (B) is satisfied. (cid:3)
7. Arnoux-Rauzy Subshifts and Episturmian Subshifts
Inthis sectionweconsideranothernaturalgeneralizationofSturmiansubshifts,
namely,Arnoux-Rauzysubshiftsand,moregenerally,episturmiansubshifts. These
subshifts were studied, for example, in [4, 27, 31, 50, 51, 78, 91]. They share with
Sturmian subshifts the fact that, for each n, there is a unique subword of length n
thathasmultipleextensionstotheright. Ourmainresultswillshowthat,similarly
to the circle map case, the Boshernitzan condition is almost always satisfied, but
not always.
Letusconsideraminimalsubshift(Ω,T)overthealphabetA ={1,2,...,m},
m
where m ≥ 2. Recall that the set of subwords of length n occurring in elements

| 26  |     |     | D.DAMANIK,D.LENZ |     |     |     |     |
| --- | --- | --- | ---------------- | --- | --- | --- | --- |
of Ω is denoted by W n (Ω) (cf. (3)) and that the complexity function p is defined
by p(n) = ♯W (Ω) (cf. (21)). A word w ∈ W(Ω) is called right-special (resp.,
n
left-special) if there are distinct symbols a,b ∈ A such that wa,wb ∈ W(Ω)
m
(resp., aw,bw ∈W(Ω)). A word that is both right-specialand left-special is called
bispecial.
For later use, let us recall the Rauzy graphs that are associatedwith W(Ω). For
eachn,weconsiderthedirectedgraphR =(V ,A ),wherethevertexsetisgiven
|     |     |     |     |     | n n n |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- |
by V =W (Ω), and A contains the arc from aw to wb, a,b∈A , |w|=n−1, if
| n   | n   |     | n   |     |     |     | m   |
| --- | --- | --- | --- | --- | --- | --- | --- |
and only if awb ∈ W (Ω). That is, |V | = p(n) and |A | = p(n+1). Moreover,
|     |     | n+1 |     | n   |     | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
a word is right-special (resp., left-special) if and only if its out-degree (resp., in-
| degree) is | ≥2. |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- |
NotethatthecomplexityfunctionofaSturmiansubshiftobeysp(n+1)−p(n)=1
for every n and hence for every length, there is a unique right-special factor and
a unique left-special factor, each having exactly two extensions. This property is
| clearly characteristic |     | for | a Sturmian | subshift. |     |     |     |
| ---------------------- | --- | --- | ---------- | --------- | --- | --- | --- |
Arnoux-Rauzy subshifts and episturmian subshifts relax this restriction on the
possible extensions somewhat, and they are defined as follows: Ω is called an
Arnoux-Rauzysubshift ifforeveryn,thereisauniqueright-specialwordr ∈W(Ω)
n
and a unique left-special wordl n ∈W(Ω), both having exactly m extensions. This
| implies in | particular | that | p(1)=m | and hence |     |     |     |
| ---------- | ---------- | ---- | ------ | --------- | --- | --- | --- |
p(n)=(m−1)n+1.
| Arnoux-Rauzy |     | subshifts | over A | are exactly | the Sturmian | subshifts. |     |
| ------------ | --- | --------- | ------ | ----------- | ------------ | ---------- | --- |
2
Ontheotherhand,Ωiscalledepisturmian ifW(Ω)isclosedunderreversal(i.e.,
wR
for every w = w 1 ...w n ∈ W(Ω), we have = w n ...w 1 ∈ W(Ω)) and for every
| n, there | is exactly | one | right-special | word | r ∈W(Ω). |     |     |
| -------- | ---------- | --- | ------------- | ---- | -------- | --- | --- |
n
It is easy to see that every Arnoux-Rauzy subshift is episturmian. On the other
hand,everyepisturmiansubshiftturnsouttobeamorphicimageofsomeArnoux-
Rauzy subshift. We shall explain this connection below. Since we are interested in
studying the Boshernitzan condition, this fact is important and allows us to limit
| our attention | to  | the Arnoux-Rauzy |     | case. |     |     |     |
| ------------- | --- | ---------------- | --- | ----- | --- | --- | --- |
Risley and Zamboni[78] found two useful descriptions ofa givenArnoux-Rauzy
subshift, namely, in terms of the recursive structure of the bispecial words and in
| terms of | an S-adic | system. |     |     |     |     |     |
| -------- | --------- | ------- | --- | --- | --- | --- | --- |
Letǫbetheemptywordandlet{ǫ=w ,w ,...}bethesetofallbispecialwords
|     |     |     |     |     | 1 2 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
in W(Ω), ordered so that 0 = |w | < |w | < ···. Let I = {i } be the sequence of
|     |     |     |     | 1 2 |     | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
elements i of A so that w i is left-special. The sequence I is called the index
|     | n   | m   | n n |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
sequence associated with Ω. Risley and Zamboni prove that, for every n, w n+1 is
the palindromic closure (w i )+ of w i , that is, the shortestpalindrome that has
|     |     |     | n n | n n |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
w i as a prefix. Conversely, given any sequence I, one can associate a subshift
n n
Ω as follows: Start with w = ǫ and define w n inductively by w n+1 = (w n i n )+.
1
The sequence of words{w } has a unique one-sidedinfinite limit w ∈AN, called
|     |     |     | n   |     |     |     | ∞ m |
| --- | --- | --- | --- | --- | --- | --- | --- |
the characteristic sequence, which then gives rise to the subshift (Ω(I),T) in the
standardway;Ω(I)consistsofalltwo-sidedinfinitesequenceswhosesubwordsoccur
| in w. Risley | and | Zamboni | prove | the following | characterization. |     |     |
| ------------ | --- | ------- | ----- | ------------- | ----------------- | --- | --- |
Proposition 7.1 (Risley-Zamboni). For every Arnoux-Rauzy subshift (Ω,T) over
A m , every a ∈ A m occurs in the index sequence {i n } infinitely many times and
N
Ω = Ω(I). Conversely, for every sequence {i } ∈ A such that every a ∈ A
|     |     |     |     |     | n   | m   | m   |
| --- | --- | --- | --- | --- | --- | --- | --- |

|     |     | UNIFORM |     | MULTIPLICATIVE |     | ERGODIC | THEOREM |     | 27  |
| --- | --- | ------- | --- | -------------- | --- | ------- | ------- | --- | --- |
occurs in {i n } infinitely many times, (Ω(I),T) is an Arnoux-Rauzy subshift and
| {i } is | its index | sequence. |     |     |     |     |     |     |     |
| ------- | --------- | --------- | --- | --- | --- | --- | --- | --- | --- |
n
The S-adic description of an Arnoux-Rauzy subshift, that is, involving iterated
| morphisms | chosen | from | a finite | set, | found | in [78] | reads as follows. |     |     |
| --------- | ------ | ---- | -------- | ---- | ----- | ------- | ----------------- | --- | --- |
Proposition 7.2 (Risley-Zamboni). Let (Ω,T) be an Arnoux-Rauzy subshift over
A and {i } the associated index sequence. For each a∈A , define the morphism
| m   | n   |     |     |     |     |     | m   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
τ a by
|          |       |     | τ (a)=a | and            | τ (b)=ab | for      | b∈A \{a}.   |     |     |
| -------- | ----- | --- | ------- | -------------- | -------- | -------- | ----------- | --- | --- |
|          |       |     | a       |                | a        |          | m           |     |     |
| Then for | every | a∈A | , the   | characteristic |          | sequence | is given by |     |     |
m
|     |     |     |     | lim | τ i1 ◦···◦τ | im (a). |     |     |     |
| --- | --- | --- | --- | --- | ----------- | ------- | --- | --- | --- |
m→∞
We can now state our positive result regarding the Boshernitzan condition for
| Arnoux-Rauzy |     | subshifts. |     |     |     |     |     |     |     |
| ------------ | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
Theorem 18. Let (Ω,T) be an Arnoux-Rauzy subshift over A and {i } the as-
m n
sociated index sequence. Suppose there is N ∈N such that for a sequence k →∞,
j
each of the words i kj ...i kj+N−1 contains all symbols from A m . Then the Bosher-
| nitzan condition |     | (B) | holds. |     |     |     |     |     |     |
| ---------------- | --- | --- | ------ | --- | --- | --- | --- | --- | --- |
This result is similar to Theorem 14 in the sense that if we put any probability
measure ν on A assigning positive weight to each symbol, then almost all se-
m
quences{i } withrespectto the productmeasureνN correspondto Arnoux-Rauzy
n
| subshifts | that | satisfy | the assumption |     | of  | Theorem | 18. |     |     |
| --------- | ---- | ------- | -------------- | --- | --- | ------- | --- | --- | --- |
Before proving this theorem, we state our negative result, which is an analog of
| Corollary | 3.  |     |     |     |     |     |     |     |     |
| --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 19. For every m ≥ 3, there exists an Arnoux-Rauzy subshift over A
m
| that does | not satisfy |     | the Boshernitzan |     | condition | (B). |     |     |     |
| --------- | ----------- | --- | ---------------- | --- | --------- | ---- | --- | --- | --- |
Remark 5. The assumption m ≥3 is of course necessary since the case m= 1 is
trivial and the case m = 2 corresponds to the Sturmian case, where the Bosher-
| nitzan condition |              | always | holds;    | compare  |          | Theorem     | 11.        |     |     |
| ---------------- | ------------ | ------ | --------- | -------- | -------- | ----------- | ---------- | --- | --- |
| The              | Arnoux-Rauzy |        | subshifts | are      | uniquely | ergodic     | and we set |     |     |
|                  |              |        |           | d(w)≡µ(V |          | ), w ∈W(Ω), |            |     |     |
w
| where, | as usual, | the | unique | invariant | probability |     | measure is denoted | by µ. |     |
| ------ | --------- | --- | ------ | --------- | ----------- | --- | ------------------ | ----- | --- |
Proof of Theorem 18. This proof employs the description of the subshift in terms
| of the bispecial |     | words; | compare | Proposition |     | 7.1. |     |     |     |
| ---------------- | --- | ------ | ------- | ----------- | --- | ---- | --- | --- | --- |
Observethat there is some k suchthat |w |≤2|w | for everyk ≥k . Essen-
|            |      |      |            | 0             |     | k           | k−1        | 0   |     |
| ---------- | ---- | ---- | ---------- | ------------- | --- | ----------- | ---------- | --- | --- |
| tially, we | need | that | i 1 ,...,i | k0−1 contains |     | all symbols | from A m . |     |     |
Nowconsideravalueofk ≥k suchthati ...i containsallsymbolsfrom
|        |       |      |     | 0   |     | k   | k+N−1 |     |     |
| ------ | ----- | ---- | --- | --- | --- | --- | ----- | --- | --- |
| A . We | claim | that |     |     |     |     |       |     |     |
m
|)≥2−N.
| (32)   |             |     |              | |w  | |·η(|w |     |     |     |     |
| ------ | ----------- | --- | ------------ | --- | ------ | --- | --- | --- | --- |
|        |             |     |              |     | k      | k   |     |     |     |
| By the | assumption, |     | this implies |     |        |     |     |     |     |
limsupn·η(n)≥2−N
n→∞
| and hence | the | Boshernitzan |     | condition | (B). |     |     |     |     |
| --------- | --- | ------------ | --- | --------- | ---- | --- | --- | --- | --- |

28 D.DAMANIK,D.LENZ
The Rauzy graph R has one vertex (namely, w ) with in-degree and out-
|wk| k
degreem,whileallotherverticeshavein-degreeandout-degree1. Thus,the graph
splitsupintomloopsthatallcontainw andarepairwisedisjointotherwise. These
k
loops can be indexed in an obvious way by the elements of the alphabet A .
m
Since w = (w i )+, w begins and ends with w and, moreover, w
k+1 k k k+1 k k+1
contains all words that correspond to the loop in R indexed by i . Iterating
|wk| k
this argument, we see that w contains the words from all loops and hence all
k+N
words from W (Ω). This implies
|wk|
1 1
min d(w)≥d(w )≥ ≥
w∈W|wk|(Ω) k+N |w k+N | 2N|w k |
and hence (32), finishing the proof. (cid:3)
Proof of Theorem 19. This proof employs the description of the subshift in terms
of an S-adic structure; compare Proposition7.2.
We shall construct an index sequence {i } over three symbols (i.e., over the
n
alphabet A ) such that the corresponding Arnoux-Rauzy subshift does not satisfy
3
the Boshernitzan condition (B). It is easy to verify that the same idea can be used
to construct such a subshift over A for any m≥3.
m
The index sequence will have the form
(33) i i i ...=1a12a23a31a42a53a61a7...
1 2 3
with a rapidly increasing sequence of integers, {a }.
n
By the special form of the Rauzy graph, the words w a label all the frequencies
k
of words in W (Ω) since words corresponding to arcs on a given loop in R
|wk|+1 |wk|
must have the same frequency. Put differently,
(34) η(|w |+1)= min d (w a).
k
a∈A3
w∞ k
Here, we make the dependence of the frequency on w explicit.
∞
Moreover,it is sufficient to control η(n) for these special values of n since every
subworduthatisnotbispecialhasauniqueextensiontoeithertheleftortheright,
and this extension must have the same frequency. This shows
(35) η(|w |+1)≥η(n) for |w |+1≤n≤|w |.
k k k+1
Now write µ =τ ◦···◦τ . Proposition7.2 saysthat the characteristic
k,m ik ik+m−1
sequence is given by the limit
w = lim µ (a) for every a∈A .
1,m 3
m→∞
We also define
w(k) = lim µ (a)=(µ )−1(w).
k,m 1,k−1
m→∞
By [50], w(k) is the derived sequence labeling the return words of w in w . In
k ∞
particular, w(k) labels the occurrences of w a, a∈A , in w. Moreover,
k 3
d (a) d (a)
(36) d (w a)= w(k) ≤ w(k) .
w∞ k
d (b)|µ (b)| min |µ (b)|
b∈A3 w(k) 1,k−1 b∈A3 1,k−1
P
Combining (34) and (36), we obtain
|w |+1
k
(37) (|w |+1)·η(|w |+1)≤ · min d (a).
k k min b∈A3 |µ 1,k−1 (b)| a∈A3 w(k)

|     | UNIFORM |     | MULTIPLICATIVE |     | ERGODIC | THEOREM |     | 29  |
| --- | ------- | --- | -------------- | --- | ------- | ------- | --- | --- |
(b)|)−1
Notice that (|w k | + 1)(min b∈A3 |µ 1,k−1 only depends on i 1 ,...,i k−1 and
min d (a) only depends on i ,i ,.... Thus, if we choose a rapidly in-
| a∈A3     | w(k)        |            | k      | k+1     |     |     |     |     |
| -------- | ----------- | ---------- | ------ | ------- | --- | --- | --- | --- |
| creasing | sequence {a | } in (33), | we can | arrange | for |     |     |     |
n
| (38) |     | lim | (|w |+1)·η(|w |     | |+1)=0. |     |     |     |
| ---- | --- | --- | ------------- | --- | ------- | --- | --- | --- |
|      |     |     | k             |     | k       |     |     |     |
k→∞
| This together | with (35) | implies |     |           |     |     |     |     |
| ------------- | --------- | ------- | --- | --------- | --- | --- | --- | --- |
|               |           |         | lim | n·η(n)=0, |     |     |     |     |
n→∞
| proving | the theorem. |     |     |     |     |     |     |     |
| ------- | ------------ | --- | --- | --- | --- | --- | --- | --- |
Let us briefly comment on (38). Choose a monotonically decreasing sequence
e → 0. Assign any value ≥ 1 to a . Then, a should be chosen large enough so
| k        |               |        | 1   |     | 2   |     |     |     |
| -------- | ------------- | ------ | --- | --- | --- | --- | --- | --- |
| that for | 1≤k ≤a , (37) | yields |     |     |     |     |     |     |
1
| (39) |     | (|w | |+1)·η(|w |     | |+1)≤e | .   |     |     |
| ---- | --- | --- | --------- | --- | ------ | --- | --- | --- |
|      |     |     | k         | k   |        | k   |     |     |
w(k),
Here we use that between consecutive 3’s in there must be at least a 2 2’s.
Next, we choose a so large that (39) holds for a +1≤k ≤a . Here we use that
|     | 3   |     |     |     | 1   |     | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
between consecutive 1’s in w(k), there must be at least a 3’s. We can continue in
3
thisfashion,therebygeneratingasequence{a n }suchthat(39)holdsforallk. This
shows in particular that (|w |+1)·η(|w |+1) can go to zero arbitrarily fast. (cid:3)
|     |     |     | k   | k   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
One may wonder what sequences are generatedby the procedures described be-
fore Propositions 7.1 and 7.2 if one starts with an index sequence that does not
necessarily satisfy the assumption above, namely, that all symbols occur infinitely
often. It was shown by Droubay, Justin and Pirillo [31, 50] that one obtains epis-
turmian subshifts and, conversely, every episturmian subshift can be generated in
this way.
Proposition 7.3 (Droubay,Justin,Pirillo). For every episturmian subshift (Ω,T)
over A , there exists an index sequence {i } such that Ω = Ω(I). Conversely,
| m   |     |     |     |     | n   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
}∈AN,
for every sequence {i n (Ω(I),T) is an episturmian subshift and {i n } is its
m
| index sequence. | For every | a∈A | , the | characteristic |     | sequence | is given by |     |
| --------------- | --------- | --- | ----- | -------------- | --- | -------- | ----------- | --- |
m
|     |     |     | lim τ i1 | ◦···◦τ | im (a). |     |     |     |
| --- | --- | --- | -------- | ------ | ------- | --- | --- | --- |
m→∞
We can now quickly deduce results concerning (B) (and hence (P)) for epistur-
miansubshifts. If(Ω,T)isanepisturmiansubshiftoverA m ,denotebyA⊆A m the
setofallsymbolsthatoccurinitsindexsequenceinfinitelymanytimes. Fixk such
thati ,i ,...onlycontainssymbolsfromA. Thusthistailsequencecorresponds
k k+1
to an Arnoux-Rauzy subshift over |A| symbols and the given episturmian subshift
is a morphic image (under µ ) of it. (Note that |A| ≥ 2 since (Ω,T) is aperi-
1,k−1
odic.) If the associated Arnoux-Rauzy subshift satisfies (B) (if, e.g., Theorem 18
applies), then (Ω,T) satisfies (B) by Theorem 9. On the other hand, since every
Arnoux-Rauzysubshift is episturmian, Theorem19 shows that not all episturmian
subshiftssatisfy(B).Inthis context,itisinterestingtonotethatJustinandPirillo
| showed that | all episturmian |     | subshifts | are uniquely |     | ergodic   | [50]. |     |
| ----------- | --------------- | --- | --------- | ------------ | --- | --------- | ----- | --- |
|             | 8. Application  |     | to        | Schro¨dinger |     | Operators |       |     |
In this section we discuss applications of our previous study to spectral theory
of Schr¨odinger operators. This is based on methods introduced in [63] by Lenz.

| 30  |     |     |     | D.DAMANIK,D.LENZ |     |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | --- |
Let (Ω,T) be a minimal uniquely ergodic subshift over the finite set A and
assume A ⊂ R. As discussed in the introduction, (Ω,T) gives rise to the family
| (H )  | of selfadjoint | operators                        |     | H   | :ℓ2(Z)−→ℓ2(Z) | acting | by  |
| ----- | -------------- | -------------------------------- | --- | --- | ------------- | ------ | --- |
| ω ω∈Ω |                |                                  |     | ω   |               |        |     |
|       |                | (H u)(n)≡u(n+1)+u(n−1)+ω(n)u(n). |     |     |               |        |     |
V
| As (Ω,T) | is minimal, | there | exists | a set | Σ≡Σ((Ω,T))⊂R |      | with |
| -------- | ----------- | ----- | ------ | ----- | ------------ | ---- | ---- |
|          |             |       | σ(H    | ω )=Σ | for all      | ω ∈Ω |      |
(see,e.g., [8]). We will assumefurthermorethat (Ω,T)is aperiodic. Suchsubshifts
haveattractedalotofattentioninrecentyearsforbothphysicalandmathematical
reasons:
These subshifts can serve as models for a special class of solids discovered in
1984 by Shechtman et al. [81]. These solids, later called quasicrystals, have very
special mechanical, electrical, and diffraction properties [49, 82]. In the quantum
mechanical description of electrical (i.e., conductance) properties of these solids,
one is led to the operators (H ) above. These operators in turn have a tendency
ω
| to display | intriguing | mathematical |     | features. | These | features | include: |
| ---------- | ---------- | ------------ | --- | --------- | ----- | -------- | -------- |
(Z) Cantor spectrum of Lebesgue measure zero, that is, Σ is a Cantor set of
|     | Lebesgue | measure | zero. |     |     |     |     |
| --- | -------- | ------- | ----- | --- | --- | --- | --- |
(SC) Purely singular continuous spectrum, that is, absence of both point spec-
|      | trum and  | absolutely | continuous |     | spectrum. |     |     |
| ---- | --------- | ---------- | ---------- | --- | --------- | --- | --- |
| (AT) | Anomalous | transport. |            |     |           |     |     |
Bynow,absenceofabsolutelycontinuousspectrumiscompletelyestablishedfor
all relevant subshifts due to results of Last and Simon [61] in combination with
earlierresultsofKotani[59]. Theotherspectralfeatureshavebeeninvestigatedfor
large, but special, classes of examples. Here, our focus is on (Z). As for the other
| properties, | we refer | the | reader | to the | survey articles | [21, | 83]. |
| ----------- | -------- | --- | ------ | ------ | --------------- | ---- | ---- |
The property (Z) has been investigated for several models: For the period-
doubling substitution and the Thue-Morse substitution, it was shown to hold by
Bellissard et al. in [7] (cf. earlier work of Bellissard [6] as well). A more general
result for primitive substitutions has then been obtained by Bovier and Ghez [16].
Recently, proofs of (Z) for all primitive substitutions were obtained by Liu et
al. [66] and, independently, by Lenz [63]. For special examples of on-primitive
substitutions, (Z) has recently been investigated by de Oliveira and Lima [73].
| Their results | were | extended | by  | Damanik | and Lenz | [25]. |     |
| ------------- | ---- | -------- | --- | ------- | -------- | ----- | --- |
For Sturmian operators, (Z) has been proven by Su¨t˝o in the golden mean case
(=Fibonaccisubstitution)[83,84]. ThegeneralcasewasthentreatedbyBellissard
et al. [8]. A different approach to (Z) in the Sturmian case has been developed in
[26] by Damanik and Lenz. A suitably modified version of this approach can also
be usedto study (Z) fora certainclass ofsubstitutions asshownbyDamanik [22].
Forquasi-Sturmianoperators,(Z)wasshownin[24]. Lateradifferentproofwas
given in [64].
All approaches to (Z) are based on a fundamental result of Kotani [59]. To
| discuss | this result, | we need | some | preparation. |     |     |     |
| ------- | ------------ | ------- | ---- | ------------ | --- | --- | --- |
Spectral properties of the operators (H ) are intimately linked to behavior of
ω
| solutions | of the difference |                              | equation |     |     |     |     |
| --------- | ----------------- | ---------------------------- | -------- | --- | --- | --- | --- |
| (40)      |                   | u(n+1)+u(n−1)+(ω(n)−E)u(n)=0 |          |     |     |     |     |

|     | UNIFORM | MULTIPLICATIVE |     | ERGODIC | THEOREM | 31  |
| --- | ------- | -------------- | --- | ------- | ------- | --- |
for E ∈ R. To study this behavior, we define, for E ∈ R, the locally constant
| function | ME :Ω−→SL(2,R) |     | by  |           |     |     |
| -------- | -------------- | --- | --- | --------- | --- | --- |
|          |                |     |     | E−ω(1) −1 |     |     |
ME(ω)≡
| (41) |     |     |          |     | .        |     |
| ---- | --- | --- | -------- | --- | -------- | --- |
|      |     |     | (cid:18) | 1 0 | (cid:19) |     |
Then,itiseasytoseethatasequenceuisasolutionofthedifferenceequation(40)
| if and only | if       |        |          |               |          |     |
| ----------- | -------- | ------ | -------- | ------------- | -------- | --- |
|             |          | u(n+1) |          | u(1)          |          |     |
| (42)        |          |        | =ME(n,ω) |               | , n∈Z.   |     |
|             | (cid:18) | u(n)   | (cid:19) | (cid:18) u(0) | (cid:19) |     |
Therateofexponentialgrowthofsolutionsof (40)isthenmeasuredbytheso-called
Lyapunovexponentγ(E)≡Λ(ME). The fundamentalresultofKotani,mentioned
| above, says | that (due | to aperiodicity) |     |     |     |     |
| ----------- | --------- | ---------------- | --- | --- | --- | --- |
∈R:γ(E)=0}|=0,
| (43) |     | |{E |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- |
where |·| denotes Lebesgue measure on R. By general principles, it is clear that
{E ∈R:γ(E)=0}⊂Σ [17]. The overallstrategy to prove (Z) is then to show
∈R:γ(E)=0}.
| (44) |     |     | Σ={E |     |     |     |
| ---- | --- | --- | ---- | --- | --- | --- |
Given (44), Σ can not contain an interval by (43). Moreover, Σ is a closed set, as
the spectrum of an operator always is. Finally, Σ does not contain isolated points,
again by general principles on random operators [17]. Hence, Σ is a Cantor set of
| measure | zero if (44) | holds. |     |     |     |     |
| ------- | ------------ | ------ | --- | --- | --- | --- |
The standard approach to (44) used to rely on trace maps. Trace maps are a
powerful tool in the study of spectral properties. In particular, they can be used
not only to study (Z), but also to investigate (SC) and (AT). However, trace
maps do not seem to be available as soon as the dynamical systems get more
complicated. Thisdifficultyisavoidedinanewapproachto(Z)introducedin[63].
There, validity of (44) is related to certain ergodic properties of the underlying
dynamical system. More precisely, the abstract cornerstone of this new approach
| is the following | result. |     |     |     |     |     |
| ---------------- | ------- | --- | --- | --- | --- | --- |
Theorem 20. [63] Let (Ω,T) be a minimal uniquely ergodic subshift over A⊂R.
ME
Then, Σ= {E ∈R : γ(E)= 0} if and only if is uniform for every E ∈R. In
| this case, | the map γ | :R−→[0,∞) | is continuous. |     |     |     |
| ---------- | --------- | --------- | -------------- | --- | --- | --- |
Given this theorem, it becomes possible to show (44) by studying uniformity of
| thefunctionsME. | Infact,asshownin[63],uniformityofME |     |     |     |     |     |
| --------------- | ----------------------------------- | --- | --- | --- | --- | --- |
holdsforallsystems
satisfying (PW) and, in particular, for all linearly repetitive systems (see [62] as
well). In [63], this was used to prove (Z) for all primitive substitutions. Later
(Z) has been established for various further systems by showing linear repetitivity
[1, 25, 73].
Proof of Theorem 2. Given Theorem 20 and Kotanis result (43), the assertion fol-
lows easily from our main result: By (B) and Theorem 1, the function ME is
uniform for every E ∈ R. By Theorem 20, this implies Σ = {E : γ(E) = 0}.
By (43), this gives that Σ is a Cantor set of Lebesgue measure zero, as discussed
| above. |     |     |     |     |     | (cid:3) |
| ------ | --- | --- | --- | --- | --- | ------- |
Proof of Theorem 3. The result follows from Theorem 2 and the results regarding
(cid:3)
| the validity | of (B) for | circle map | subshifts | of Section | 6.  |     |
| ------------ | ---------- | ---------- | --------- | ---------- | --- | --- |

| 32  |     | D.DAMANIK,D.LENZ |     |     |     |
| --- | --- | ---------------- | --- | --- | --- |
Proof of Theorem 4. The assertion is immediate from Theorem 20 and our main
| result, Theorem | 1.  |     |     |     | (cid:3) |
| --------------- | --- | --- | --- | --- | ------- |
As becomes clear from the discussion in Section 5, Theorem 2 generalizes all
earlier results on (Z). Moreover, it gives various new ones. One of these new
results on (Z) is Theorem 3. Similarly, combining Theorem 2 and the results of
Subsection 5.3, we obtain another new result on (Z) for subshifts associated with
interval exchange transformations. To the best of our knowledge this is the first
result on (Z) for operators associated to interval exchange transformations (not
| counting | those which | are Sturmian | or linearly repetitive). |     |     |
| -------- | ----------- | ------------ | ------------------------ | --- | --- |
Theorem 21. Let τ ∈ S be irreducible. Then, for Lebesgue almost every λ,
m
| Σ=Σ(Ω | ) is a Cantor | set of | Lebesgue measure | zero. |     |
| ----- | ------------- | ------ | ---------------- | ----- | --- |
λ,τ
Proof. As discussed in Subsection 5.3, if τ ∈ S is irreducible, Ω is minimal,
m λ,τ
aperiodic, and satisfies (B) for almost every λ. This, combined with Theorem 2,
(cid:3)
| yields the | assertion. |     |     |     |     |
| ---------- | ---------- | --- | --- | --- | --- |
Finally, we also mention the following result for Arnoux-Rauzy subshifts, which
| follows | from Theorem | 2 and the | discussion in Section | 7   |     |
| ------- | ------------ | --------- | --------------------- | --- | --- |
Theorem 22. Let (Ω,T)be an aperiodic Arnoux-Rauzysubshift over A and {i }
m n
the associated index sequence. Suppose there is N ∈ N such that for a sequence
k j →∞, each of the words i kj ...i kj+N−1 contains all symbols from A m . Then, Σ
| is a Cantor | set of measure | zero. |     |     |     |
| ----------- | -------------- | ----- | --- | --- | --- |
Acknowledgments. We thank Barry Simon for stimulating discussions. A substan-
tialpartofthis workwasdonewhile oneofthe authors(D.L.) wasvisitingCaltech
in September 2003. He would like to thank Barry Simon and the Department of
| Mathematics | for the | warm hospitality. |     |     |     |
| ----------- | ------- | ----------------- | --- | --- | --- |
Appendix A. Almost Every Circle Map Subshift Has Infinite Index
In this section, we show that the previous results on zero-measure Cantor spec-
trum for Schr¨odinger operators associated with circle map subshifts only cover a
zero-measureset in parameter space. This should be seen in connection with The-
orem 3, where this spectral result is established for almost all parameter values.
Recall that for every (α,β)∈(0,1)×(0,1), we may define a subshift Ω as in
α,β
(27).
Proofsofzero-measurespectrumfortheassociatedoperatorsbasedontracemap
dynamics were given in [8, 24, 83, 84]. They cover the case of arbitrary irrational
α∈(0,1) and β’s in (0,1) of the form β =mα+n. This is clearly a zero-measure
set in (0,1)×(0,1).
The paper [1] applies the results of [63] and shows zero-measure spectrum for
a class of circle map subshifts that is characterized by means of a generalized
continuedfractionalgorithm. Essentially,[1]characterizesthepairs(α,β)forwhich
the associated subshifts are linearly recurrent. We want to show that these, too,
| form a | set of measure | zero. |     |     |     |
| ------ | -------------- | ----- | --- | --- | --- |
To this end, we note that everyaperiodiclinearly recurrentsubshift Ω has finite
index in the sense that there is N <∞ such that its set of finite subwords, W(Ω),
| contains | no word of | the form wN. | (This is immediate | from the definition.) |     |
| -------- | ---------- | ------------ | ------------------ | --------------------- | --- |

|     |     |     | UNIFORM | MULTIPLICATIVE |     |     | ERGODIC | THEOREM |     | 33  |
| --- | --- | --- | ------- | -------------- | --- | --- | ------- | ------- | --- | --- |
We say that a subshift Ω has infinite index if for every n≥1, there is a word w
| such | that | wn ∈W(Ω) |     | and prove | the | following: |     |     |     |     |
| ---- | ---- | -------- | --- | --------- | --- | ---------- | --- | --- | --- | --- |
Proposition A.1. For almost every (α,β) ∈ (0,1)×(0,1), the subshift Ω has
α,β
infinite index.
Remarks. (a) This implies that for almost every (α,β)∈(0,1)×(0,1), Ω is not
α,β
linearly recurrent.
| (b) | Our proof | is  | an extension |     | of arguments |     | from [28, | 52]. |     |     |
| --- | --------- | --- | ------------ | --- | ------------ | --- | --------- | ---- | --- | --- |
Proof. It suffices to show that for each fixed β ∈(0,1), Ω has infinite index for
α,β
| almost | every          | α∈(0,1). |      |      |     |     |     |     |     |     |
| ------ | -------------- | -------- | ---- | ---- | --- | --- | --- | --- | --- | --- |
|        | For a sequence |          | l →∞ | with |     |     |     |     |     |     |
k
∞
| (45) |     |     |     |     |     | l−1 | =∞  |     |     |     |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k
Xk=1
| (e.g., | l =k), | we       | define | the sets | G     | (k)⊆[0,1) | by          |     |        |       |
| ------ | ------ | -------- | ------ | -------- | ----- | --------- | ----------- | --- | ------ | ----- |
|        | k      |          |        |          | α,β   |           |             |     |        |       |
| G      | (k)={θ | ∈[0,1):V |        | (mq      | +j)=V | (j),      | −2l +1≤m≤2l |     | −1,1≤j | ≤q }, |
|        | α,β    |          |        | θ        | k     | θ         | k           |     | k      | k     |
where
|     |     |     |     |     | V (n)=χ |       | (Rnθ). |     |     |     |
| --- | --- | --- | --- | --- | ------- | ----- | ------ | --- | --- | --- |
|     |     |     |     |     | θ       | [0,β) | α      |     |     |     |
It is clearly sufficient to show that for each β ∈ (0,1) fixed (and | · | denoting
| Lebesgue |     | measure), |          |     |     |          |            |       |     |     |
| -------- | --- | --------- | -------- | --- | --- | -------- | ---------- | ----- | --- | --- |
|          |     |           | limsupG  |     | (k) | >0       | for almost | every | α.  |     |
|          |     |           | (cid:12) |     | α,β | (cid:12) |            |       |     |     |
k→∞
|       |          |     | (cid:12)              |     |     | (cid:12)          |                  |     |      |     |
| ----- | -------- | --- | --------------------- | --- | --- | ----------------- | ---------------- | --- | ---- | --- |
|       |          |     | (cid:12)              |     |     | (cid:12)          |                  |     |      |     |
| Since | |limsupG |     | (k(cid:12))|≥limsup|G |     |     | α(cid:12),β (k)|, | this will follow |     | from |     |
α,β
| (46) |     |     | limsup|G |     | (k)|>0 |     | for almost | every | α.  |     |
| ---- | --- | --- | -------- | --- | ------ | --- | ---------- | ----- | --- | --- |
α,β
k→∞
Define
|     | G(1)(k)= |     | θ :                               |     | min |     | kmα+θk>|q |     | α−p | ,  |     |
| --- | -------- | --- | --------------------------------- | --- | --- | --- | --------- | --- | -------- | --- |
|     | α,β      |     |                                   |     |     |     |           |     | k k      |     |
|     |          |     | (cid:26) (−2lk+2)qk+1≤m≤(2lk−1)qk |     |     |     |           |     | (cid:27) |     |
G(2)(k)=
|     |     |     | θ :      |     | min |     | kmα+θ−βk>|q |     | k α−p k | | .   |
| --- | --- | --- | -------- | --- | --- | --- | ----------- | --- | --------- | --- |
|     | α,β |     | (cid:26) |     |     |     |             |     | (cid:27)  |     |
(−2lk+2)qk+1≤m≤(2lk−1)qk
| It   | follows   | from (23) | that   |                  |                     |     |     |     |     |     |
| ---- | --------- | --------- | ------ | ---------------- | ------------------- | --- | --- | --- | --- | --- |
|      |           |           | k((m±q | )α+θ)−(mα+θ)k=|q |                     |     |     | α−p | |.  |     |
|      |           |           |        | k                |                     |     |     | k   | k   |     |
| This | in turn   | implies   |        |                  |                     |     |     |     |     |     |
| (47) |           |           |        | G                | (k)⊆G(1)(k)∩G(2)(k) |     |     |     |     |     |
|      |           |           |        | α,β              |                     | α,β | α,β |     |     |     |
| On   | the other | hand,     | we     | have             |                     |     |     |     |     |     |
(2lk−1)qk
|     |     | G(1)(k)c | =   |     |     | {θ:kmα+θk≤|q |     | α−p | |}, |     |
| --- | --- | -------- | --- | --- | --- | ------------ | --- | --- | --- | --- |
|     |     | α,β      |     |     |     |              |     | k   | k   |     |
m=(−2l[ k+2)qk+1
(2lk−1)qk
G(2)(k)c
|     |     |     | =   |     |     | {θ:kmα+θ−βk≤|q |     |     | α−p |}, |     |
| --- | --- | --- | --- | --- | --- | -------------- | --- | --- | ------- | --- |
|     |     | α,β |     |     |     |                |     |     | k k     |     |
m=(−2l[
k+2)qk+1

34 D.DAMANIK,D.LENZ
which, by (24), gives for i=1,2,
q 8l
(48) |G(i) (k)c|≤2q (4l −3)|q α−p |≤(8l −6) k ≤ k .
α,β k k k k k q a
k+1 k+1
Combining (47) and (48), we get
16l
k
limsup|G (k)|≥1−liminf .
α,β
k→∞ k→∞ a k+1
By our assumption (45), we have that liminf 16lk is less than 1/2, say,
k→∞ ak+1
for almost every α [56, Theorem 30]. This shows (46) and hence concludes the
proof. (cid:3)
Appendix B. Some Remarks on Inhomogeneous Diophantine
Approximation
Let α ∈ (0,1) be irrational and let γ ∈ [0,1). The two-sided inhomogeneous
approximation constant M(α,γ) is given by
M(α,γ)=liminf|n|·knα−γk,
|n|→∞
where k·k denotes the distance from the closest integer. The number M(α,γ)
turnedouttobeimportantinourstudyoftheBoshernitzanconditionforcirclemap
subshifts corresponding to partitions of the unit circle into at least three intervals;
compare Section 6. In this appendix we sketch a way to compute M(α,γ) which
was proposed by Pinner. For background information, we refer the reader to the
excellent texts by Khinchin [56] and Rockett and Szu¨sz [79]. We shall present
results from [75]. Related work can be found in Cusick et al. [20] and Komatsu
[58].
The negative continued fraction expansion of α is given by
1
α= =:[0;a ,a ,a ,...]−,
1 2 3
1
a −
1
1
a −
2
a −···
3
where the integers a ≥2 are generated as follows:
i
1 1 1
α :={α}, a := , α := − .
0 n+1 n+1
(cid:24)α (cid:25) (cid:24)α (cid:25) α
n n n
The corresponding convergents p /q =[0;a ,a ,...,a ]− are given by
n n 1 2 n
p =−1, p =0, p =a p −p ,
−1 0 n+1 n+1 n n−1
q =0, q =1, q =a q −q .
−1 0 n+1 n+1 n n−1
There is a simple way to switch back and forth between regular and negative con-
tinued fraction expansion; see [75].
Write
α :=[0;a ,a ,...,a ]−, α :=[0;a ,a ,...]−.
i i i−1 1 i i+1 i+2
Then
D :=q α−p =α ···α , q =(α ···α )−1.
i i i 0 i i 1 i

|     |             | UNIFORM |        | MULTIPLICATIVE |           | ERGODIC     | THEOREM |                      |     | 35  |
| --- | ----------- | ------- | ------ | -------------- | --------- | ----------- | ------- | -------------------- | --- | --- |
| The | α-expansion | of      | γ is   | now obtained   |           | as follows: | Let     |                      |     |     |
|     |             |         |        |                | γ         |             |         | γ                    |     |     |
|     |             | γ       | :={γ}, | b              | :=        | n , γ       | :=      | n ,                  |     |     |
|     |             | 0       |        | n+1            |           | n+1         |         |                      |     |     |
|     |             |         |        |                | (cid:22)α | n (cid:23)  |         | (cid:26)α n (cid:27) |     |     |
so that
∞
|     |     |     |     | {γ}= |     | b D | .   |     |     |     |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
i i−1
Xi=1
| Finally, | with t | :=2b | −a    | +2, let  |      |        |     |     |     |     |
| -------- | ------ | ---- | ----- | -------- | ---- | ------ | --- | --- | --- | --- |
|          |        | k    | k k   |          |      |        |     |     |     |     |
|          |        |      |       | k        |      |        | ∞   |     |     |     |
|          |        |      |       | t q      |      |        | t   | D   |     |     |
|          |        |      | d− := | j j−1    | , d+ | :=     | j   | j−1 |     |     |
|          |        |      | k     |          |      | k      |     |     |     |     |
|          |        |      |       | Xj=1 q k |      | j=Xk+1 | D   | k−1 |     |     |
and
|         |     | s (k):=   |        | 1(1−α | +d−)(1−α |     | +d+)q | D ,       |     |     |
| ------- | --- | --------- | ------ | ----- | -------- | --- | ----- | --------- | --- | --- |
|         |     | 1         |        | 4 k   | k        | k   | k     | k k−1     |     |     |
|         |     | s (k):=   |        | 1(1+α | +d−)(1+α |     | +d+)q | D ,       |     |     |
|         |     | 2         |        | 4 k   | k        | k   | k     | k k−1     |     |     |
|         |     |           |        | 1|1−α | −d−||1−α |     | −d+|q |           |     |     |
|         |     | s 3 (k):= |        | k     |          | k   |       | k D k−1 , |     |     |
|         |     |           |        | 4     | k        |     | k     |           |     |     |
|         |     | s (k):=   |        | 1(1+α | −d−)(1+α |     | +d+)q | D .       |     |     |
|         |     | 4         |        | 4 k   | k        | k   | k     | k k−1     |     |     |
| We have | the | following | result | [75]: |          |     |       |           |     |     |
Theorem 23 (Pinner). Suppose that γ 6∈ Zα+Z and that its α-expansion has
|     | at  | most finitely |     | many times. | Then |     |     |     |     |     |
| --- | --- | ------------- | --- | ----------- | ---- | --- | --- | --- | --- | --- |
b i =a i −1
|     |     | M(α,γ)=liminfmin{s |     |     |     | (k),s (k),s | (k),s | (k)}. |     |     |
| --- | --- | ------------------ | --- | --- | --- | ----------- | ----- | ----- | --- | --- |
|     |     |                    |     |     | 1   | 2           | 3     | 4     |     |     |
k→∞
References
[1] B.AdamczewskiandD.Damanik,Linearlyrecurrentcirclemapsubshiftsandanapplication
| toSchro¨dingeroperators,Ann. |     |     |     | Henri | Poincar´e | 3(2002), |     |     |     |     |
| ---------------------------- | --- | --- | --- | ----- | --------- | -------- | --- | --- | --- | --- |
1019–1047
P.AlessandriandV.Berth´e,Threedistancetheoremsandcombinatoricsonwords,Enseign.
[2]
Math.44(1998),
103–132
[3] C.Apparacio,Reconnaissabilit´edessubstitutionsdelongeurconstante,StagedeMaitrisede
l’ENSLyon(1999)
2n+1, Bull.
| [4] P.Arnoux | andG. | Rauzy,            | Repr´esentation |     | g´eom´etrique |     | de suites | de complexit´e |     |     |
| ------------ | ----- | ----------------- | --------------- | --- | ------------- | --- | --------- | -------------- | --- | --- |
| Soc.         | Math. | France 119(1991), |                 |     |               |     |           |                |     |     |
199–215
|                                   |           |          |        | Directions |          | in Mathematical |     | Quasicrystals, |             |     |
| --------------------------------- | --------- | -------- | ------ | ---------- | -------- | --------------- | --- | -------------- | ----------- | --- |
| [5] M.                            | Baake and | R. Moody | (eds), |            |          |                 |     |                | CRM Monogr. |     |
| Ser.,13,Amer.Math.Soc,Providence, |           |          |        |            | RI(2000) |                 |     |                |             |     |
[6] J. Bellissard, Spectral properties of Schro¨dinger operators with a Thue-Morse potential, in:
Number theory and physics, Eds. J.-M. Luck, P. Moussa, M. Waldschmidt, Proceedings in
| Physics,47,Springer,Berlin(1989), |     |     |     |     | 140–150 |     |     |     |     |     |
| --------------------------------- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- |
[7] J. Bellissard,A. Bovier and J.-M.Ghez, Spectral properties of a tight bindingHamiltonian
| withperioddoublingpotential, |     |     |     | Commun. | Math. | Phys.135(1991), |     | 379–399 |     |     |
| ---------------------------- | --- | --- | --- | ------- | ----- | --------------- | --- | ------- | --- | --- |
[8] J.Bellissard,B.Iochum,E.ScoppolaandD.Testard,Spectralpropertiesofone-dimensional
| quasi-crystals,Commun. |     |     | Math. | Phys.125(1989), |     | 527–543 |     |     |     |     |
| ---------------------- | --- | --- | ----- | --------------- | --- | ------- | --- | --- | --- | --- |
[9] J. Berstel, Recent results in Sturmian words, in Developments in Language Theory, Eds.
| J.DassowandA.Salomaa,WorldScientific, |     |     |     |     |     | Singapore(1996), |     | 13–24 |     |     |
| ------------------------------------- | --- | --- | --- | --- | --- | ---------------- | --- | ----- | --- | --- |
[10] J.Berstel and L. Vuillon,Codingrotations on intervals, Theoret. Comput. Sci. 281(2002),
99–107
[11] M.Boshernitzan,Auniqueergodicityofminimalsymbolicflowswithlinearblockgrowth,J.
| Analyse | Math.44(1984/85), |     |     | 77–96 |     |     |     |     |     |     |
| ------- | ----------------- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
[12] M. Boshernitzan, A condition for minimal interval exchange maps to be uniquely ergodic,
| Duke | Math. | J.52(1985), | 723–752 |     |     |     |     |     |     |     |
| ---- | ----- | ----------- | ------- | --- | --- | --- | --- | --- | --- | --- |
[13] M.Boshernitzan,Ranktwointervalexchangetransformations,Ergod. Th. &Dynam.Sys.8
| (1988), | 379–394 |     |     |     |     |     |     |     |     |     |
| ------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| 36  |     |     |     | D.DAMANIK,D.LENZ |     |     |     |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | --- | --- | --- |
[14] M.Boshernitzan,Aconditionforuniqueergodicityofminimalsymbolicflows,Ergod. Th. &
| Dynam. Sys.12(1992), |     |     | 425–428 |     |     |     |     |     |     |
| -------------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
[15] J. Bourgain and S. Jitomirskaya, Continuity of the Lyapunov exponent for quasiperiodic
| operatorswithanalyticpotential, |     |     |     | J. Statist. | Phys.108(2002), |     | 1203–121 |     |     |
| ------------------------------- | --- | --- | --- | ----------- | --------------- | --- | -------- | --- | --- |
[16] A.BovierandJ.-M.Ghez,Spectralpropertiesofone-dimensionalSchro¨dingeroperatorswith
potentials generated by substitutions, Commun. Math. Phys. 158 (1993), 45–66; Erratum:
| Commun. | Math. | Phys.166,(1994), |     | 431–432 |     |     |     |     |     |
| ------- | ----- | ---------------- | --- | ------- | --- | --- | --- | --- | --- |
[17] R.CarmonaandJ.Lacroix,Spectral Theoryof Random Schr¨odingerOperators,Birkh¨auser,
Boston(1990)
[18] J. Cassaigne, Sequences with grouped factors, in Developments in Language Theory III,
| AristotleUniversityofThessaloniki(1998), |     |     |     |     | 211–222 |     |     |     |     |
| ---------------------------------------- | --- | --- | --- | --- | ------- | --- | --- | --- | --- |
[19] E. M. Coven, Sequences with minimal block growth, II, Math. Systems Theory 8 (1975),
376–382
[20] T.W. Cusick,A.M.Rockett andP.Szu¨sz, Oninhomogeneous Diophantine approximation,
| J. Number | Theory | 48(1994), |     | 259–283 |     |     |     |     |     |
| --------- | ------ | --------- | --- | ------- | --- | --- | --- | --- | --- |
[21] D.Damanik,Gordon-typeargumentsinthespectraltheoryofone-dimensionalquasicrystals,
in: DirectionsinMathematicalQuasicrystals,Eds.M.Baake,R.V.Moody,CRMMonograph
Series13,AMS,Providence,
|     |     |     | RI(2000), | 277–305 |     |     |     |     |     |
| --- | --- | --- | --------- | ------- | --- | --- | --- | --- | --- |
[22] D.Damanik,SubstitutionHamiltonianswithboundedtracemaporbits,J.Math.Anal.Appl.
| 249(2000), | 393–411 |     |     |     |     |     |     |     |     |
| ---------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
[23] D. Damanik and D. Lenz, Uniform spectral properties of one-dimensional quasicrystals,
Phys.50(1999),
| II.TheLyapunovexponent, |     |     | Lett. | Math. |     | 245–257 |     |     |     |
| ----------------------- | --- | --- | ----- | ----- | --- | ------- | --- | --- | --- |
[24] D. Damanik and D. Lenz, Uniform spectral properties of one-dimensional quasicrystals,
Math.90(2003),
| IV.Quasi-Sturmianpotentials, |     |     |     | J. Anal. |     | 115–139 |     |     |     |
| ---------------------------- | --- | --- | --- | -------- | --- | ------- | --- | --- | --- |
[25] D.DamanikandD.Lenz,Substitutiondynamicalsystems: Characterizationoflinearrepet-
itivityandapplications,Preprint(2003)
[26] D.DamanikandD.Lenz,Half-lineeigenfunctionsestimatesandsingularcontinuousspectrum
| ofzeroLebesguemeasure,toappearinForum |     |     |     |     | Math. |     |     |     |     |
| ------------------------------------- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
[27] D. Damanik and L. Q. Zamboni, Combinatorial properties of Arnoux-Rauzy subshifts and
| applicationstoSchro¨dinger |     |     | operators,toappearinRev. |     |     | Math. | Phys. |     |     |
| -------------------------- | --- | --- | ------------------------ | --- | --- | ----- | ----- | --- | --- |
[28] F. Delyon and D. Petritis, Absence of localization in a class of Schro¨dinger operators with
Phys.103(1986),
| quasiperiodicpotential, |     |     | Commun. | Math. |     |     | 441–444 |     |     |
| ----------------------- | --- | --- | ------- | ----- | --- | --- | ------- | --- | --- |
derotations,ActaArith.85(1998),
| [29] G.Didier,Combinatoiredescodages |     |     |     |     |     |     |     | 157–177 |     |
| ------------------------------------ | --- | --- | --- | --- | --- | --- | --- | ------- | --- |
71(1998),275–306
[30] G.Didier,Codagesderotationsetfractionscontinues,J.NumberTheory
[31] X.Droubay,J.JustinandG.Pirillo,Epi-SturmianwordsandsomeconstructionsofdeLuca
Sci.255(2001),
| andRauzy,Theoret. |     | Comput. |     |     | 539–553 |     |     |     |     |
| ----------------- | --- | ------- | --- | --- | ------- | --- | --- | --- | --- |
[32] F.Durand, A characterization of substitutive sequences usingreturnwords, Discrete Math.
179(1998),
89–101
[33] F.Durand,Linearlyrecurrentsubshiftshaveafinitenumberofnon-periodicsubshiftfactors,
|            |          |     | 20   |                    |          |     |        |              | 23   |
| ---------- | -------- | --- | ---- | ------------------ | -------- | --- | ------ | ------------ | ---- |
| Ergod. Th. | & Dynam. |     | Sys. | (2000), 1061–1078; | Erratum: |     | Ergod. | Th. & Dynam. | Sys. |
(2003), 663–669
[34] F. Durand, F. Host and C. Skau, Substitution dynamical systems, Bratteli diagrams and
Sys.19(1999),
| dimensiongroups,Ergod. |     |     | Th.& | Dynam. |     | 953–993 |     |     |     |
| ---------------------- | --- | --- | ---- | ------ | --- | ------- | --- | --- | --- |
[35] S.Ferenczi, C.Holton andL.Q.Zamboni, Structure ofthree-interval exchange transforma-
(Grenoble)51(2001),
| tions.I.Anarithmeticstudy, |     |     |     | Ann. Inst. Fourier |     |     |     | 861–901 |     |
| -------------------------- | --- | --- | --- | ------------------ | --- | --- | --- | ------- | --- |
[36] S.Ferenczi, C.Holton andL.Q.Zamboni, Structure ofthree-interval exchange transforma-
Math.89(2003),
tions.II.Acombinatorialdescriptionofthetrajectories,J. Anal. 239–276
[37] S.Ferenczi, C.Holton andL.Q.Zamboni, Structure ofthree-interval exchange transforma-
| tions.III.Ergodicandspectralproperties,toappearinJ. |     |     |     |     |     | Anal. | Math. |     |     |
| --------------------------------------------------- | --- | --- | --- | --- | --- | ----- | ----- | --- | --- |
[38] P. Fogg, Substitutions in Dynamics, Arithmetics and Combinatorics, Edited by V. Berth´e,
S.Ferenczi,C.Mauduit,andA.Siegel,LectureNotesinMathematics1794,Springer-Verlag,
Berlin(2002)
[39] A.Furman,Onthemultiplicativeergodictheoremforuniquelyergodicergodicsystems,Ann.
Statist.33(1997),
| Inst. Henri | Poincar´e | Probab. |     |     | 797–815 |     |     |     |     |
| ----------- | --------- | ------- | --- | --- | ------- | --- | --- | --- | --- |
[40] H.FurstenbergandB.Weiss,privatecommunication
[41] M.GoldsteinandW.Schlag, H¨oldercontinuity oftheintegrated densityofstates forquasi-
periodicSchro¨dingerequationsandaveragesofshiftsofsubharmonicfunctions,Ann.ofMath.
154(2001),
155–203

|     |     | UNIFORM | MULTIPLICATIVE |     | ERGODIC THEOREM |     | 37  |
| --- | --- | ------- | -------------- | --- | --------------- | --- | --- |
[42] G.H.HardyandJ.E.Littlewood,Someproblemsofdiophantineapproximation,ActaMath.
| 37(1914), | 155–191 |     |     |     |     |     |     |
| --------- | ------- | --- | --- | --- | --- | --- | --- |
[43] S. Hartman, U¨ber die Absta¨nde von Punkten nξ auf der Kreisperipherie, Ann. Soc. Polon.
| Math.25(1952), |     | 110–114 |     |     |     |     |     |
| -------------- | --- | ------- | --- | --- | --- | --- | --- |
[44] G.A.HedlundandM.Morse,Symbolicdynamics,Amer. J. Math.60(1938), 815–866
[45] M.-R.Herman,Constructiond’undiff´eomorphismeminimald’entropienonnulle,Ergod.Th.
| & Dynam. | Sys.1(1981), |     | 65–76 |     |     |     |     |
| -------- | ------------ | --- | ----- | --- | --- | --- | --- |
[46] M.-R.Herman,Unem´ethodepourminorerlesexposants deLyapunovetquelques exemples
montrantthecaract`erelocald’unth´eor`emed’ArnoldetdeMosersurletorededimension2,
| Comment. | Math. | Helv 58(1983), | 4453–502 |     |     |     |     |
| -------- | ----- | -------------- | -------- | --- | --- | --- | --- |
[47] A. Hof, Some remarks on aperiodic Schro¨dinger operators, J. Stat. Phys. 72 (1993), 1353–
1374
[48] A. Hof, O. Knill and B. Simon, Singular continuous spectrum for palindromic Schro¨dinger
| operators,Commun. |     | Math. | Phys.174(1995), | 149–159 |     |     |     |
| ----------------- | --- | ----- | --------------- | ------- | --- | --- | --- |
[49] C.Janot,Quasicrystals, APrimer,MonographsonthePhysicsandChemistryofMaterials,
OxfordUniversityPress,Oxford(1992)
[50] J. Justin and G. Pirillo,Episturmianwords and episturmianmorphisms, Theoret. Comput.
| Sci.276(2002), |     | 281–313 |     |     |     |     |     |
| -------------- | --- | ------- | --- | --- | --- | --- | --- |
[51] J.Justinand L.Vuillon,Returnwords inSturmianand episturmianwords, Theor. Inform.
| Appl.34(2000), |     | 343–356 |     |     |     |     |     |
| -------------- | --- | ------- | --- | --- | --- | --- | --- |
[52] M.Kaminaga, Absence of point spectrum for aclass of discrete Schro¨dinger operators with
| quasiperiodicpotential, |                  |     | Forum Math.8(1996),   |     | 63–69        |       |     |
| ----------------------- | ---------------- | --- | --------------------- | --- | ------------ | ----- | --- |
| [53] M.Keane,           | Intervalexchange |     | transformations,Math. |     | Z.141(1975), | 25–31 |     |
[54] M.Keane,Non-ergodicintervalexchangetransformations,IsraelJ.Math.26(1977),188–196
[55] H. B. Keynes and D. Newton, A minimal, non-uniquely ergodic interval exchange transfor-
| mation,Math.                 |     | Z.148(1976), | 101–105                                   |     |     |     |     |
| ---------------------------- | --- | ------------ | ----------------------------------------- | --- | --- | --- | --- |
| [56] A.Ya.Khinchin,Continued |     |              | Fractions,DoverPublications,Mineola(1997) |     |     |     |     |
[57] J.F.Koksma,DiophantischeApproximationen,ErgebnissederMathematikundihrerGrenz-
| gebiete | 4(1937), | 407–571 |     |     |     |     |     |
| ------- | -------- | ------- | --- | --- | --- | --- | --- |
[58] T. Komatsu, On inhomogeneous Diophantine approximation and the Nishioka-Shiokawa-
Tamuraalgorithm,ActaArith.86(1998),
305–324
[59] S. Kotani, Jacobi matrices with random potentials taking finitely many values, Rev. Math.
Phys.1(1989),
129–133
[60] J. C.Lagarias andP. A. B.Pleasants, Repetitive Delone sets and quasicrystals, Ergod. Th.
Sys.23(2003),
| & Dynam. |     |     | 831–867 |     |     |     |     |
| -------- | --- | --- | ------- | --- | --- | --- | --- |
[61] Y.LastandB.Simon,Eigenfunctions,transfermatrices,andabsolutelycontinuousspectrum
Math.135(1999),
| forone-dimensionalSchro¨dinger |     |     | operators,Invent. |     |     | 329–367 |     |
| ------------------------------ | --- | --- | ----------------- | --- | --- | ------- | --- |
[62] D.Lenz,Uniformergodictheoremsonsubshiftsoverafinitealphabet,Ergod.Th.&Dynam.
Sys.22(2002),
245–255
[63] D. Lenz, Singular continuous spectrum of Lebesgue measure zero for one-dimensional qua-
Phys.227(2002),
| sicrystals,Commun. |     | Math. |     | 119–130 |     |     |     |
| ------------------ | --- | ----- | --- | ------- | --- | --- | --- |
[64] D. Lenz, Ergodic theory and discrete one-dimensional random Schro¨dinger operators: Uni-
Math.327(2003),
| formexistence |     | oftheLyapunovexponent, |     | Contemp. |     | 223–238 |     |
| ------------- | --- | ---------------------- | --- | -------- | --- | ------- | --- |
[65] D.Lenz, Existence of non-uniformcocycles on uniquelyergodic systems, toappear inAnn.
| Inst. Henri | Poincar´e | Probab. | Statist. |     |     |     |     |
| ----------- | --------- | ------- | -------- | --- | --- | --- | --- |
[66] Q.-H. Liu, B. Tan, Z.-X. Wen and J. Wu, Measure zero spectrum of a class of Schro¨dinger
Phys.106(2002),
| operators,J. |     | Statist. |     | 681–691 |     |     |     |
| ------------ | --- | -------- | --- | ------- | --- | --- | --- |
[67] M.Lothaire,Combinatorics on Words,CambridgeUniversityPress,Cambridge(1997)
[68] M. Lothaire, Algebraic Combinatorics on Words, Cambridge University Press, Cambridge
(2002)
115
[69] H. Masur, Interval exchange transformations and measured foliations, Ann. of Math.
| (1982), | 168–200 |     |     |     |     |     |     |
| ------- | ------- | --- | --- | --- | --- | --- | --- |
4
[70] S. Morimoto, On a problem proposed by Hardy and Littlewood, Proc. Imp. Acad. Jap.
| (1928), | 347–349 |     |     |     |     |     |     |
| ------- | ------- | --- | --- | --- | --- | --- | --- |
U¨ber
[71] S. Morimoto, die Gr¨oßenordnung des absoluten Betrages einer linearen inhomogenen
| Form,V.U¨berdasHardy-LittlewoodscheProblem,Tohoku |     |     |     |     |       | J.38(1933), |     |
| ------------------------------------------------- | --- | --- | --- | --- | ----- | ----------- | --- |
|                                                   |     |     |     |     | Math. | 7–33        |     |
[72] B.Moss´e,Puissancesdemotsetreconnaissabilit´edespointsfixesd’unesubstitution,Theoret.
Sci.99(1992),
| Comput. |     |     | 327–334 |     |     |     |     |
| ------- | --- | --- | ------- | --- | --- | --- | --- |

| 38  |     | D.DAMANIK,D.LENZ |     |     |     |
| --- | --- | ---------------- | --- | --- | --- |
[73] C.R.deOliveiraandM.Lima,UniformCantorsingularcontinuousspectrumfornonprimitive
| Schro¨dingeroperators,J. |     | Statist. Phys.112(2003), |     | 357–374 |     |
| ------------------------ | --- | ------------------------ | --- | ------- | --- |
[74] M.E.Paul,Minimalsymbolicflowshavingminimalblockgrowth,Math. Systems Theory 8
(1975), 309–315
[75] C.G.Pinner,MoreoninhomogeneousDiophantineapproximation,J.Th´eor. NombresBor-
| deaux 13(2001), | 539–557 |     |     |     |     |
| --------------- | ------- | --- | --- | --- | --- |
[76] M.Queff´elec, Substitution Dynamical Systems - Spectral Analysis, Lecture Notes inMathe-
matics,Vol.1284,Springer,Berlin,Heidelberg,NewYork(1987)
[77] G.Rauzy,E´changesd’intervallesettransformationsinduites,ActaArith.34(1979),315–328
[78] R.RisleyandL.Q.Zamboni,AgeneralizationofSturmiansequences: combinatorialstructure
| andtranscendence, | ActaArith.95(2000), |     | 167–184 |     |     |
| ----------------- | ------------------- | --- | ------- | --- | --- |
[79] A.RockettandP.Szu¨sz,Continued Fractions,WorldScientific, RiverEdge,NJ(1992)
[80] G.Rote,Sequences withsubwordcomplexity2n,J. Number Theory 46(1994), 196–213
[81] D.Shechtman, I.Blech,D.GratiasandJ.V.Cahn,Metallicphasewithlong-rangeorienta-
| tionalorderandnotranslationalsymmetry,Phys. |     |     |     | Rev. Lett.53(1984), | 1951–1953 |
| ------------------------------------------- | --- | --- | --- | ------------------- | --------- |
[82] M.Senechal, Quasicrystals and Geometry,CambridgeUniversityPress,Cambridge(1995)
[83] A.Su¨to˝, ThespectrumofaquasiperiodicSchro¨dingeroperator,Commun. Math. Phys.111
(1987), 409–415
[84] A. Su¨to˝, Singular continuous spectrum on a Cantor set of zero Lebesgue measure, J. Stat.
| Phys.56(1989), | 525–531 |     |     |     |     |
| -------------- | ------- | --- | --- | --- | --- |
[85] A. Su¨to˝, Schro¨dinger difference equation with deterministic ergodic potentials, in Beyond
| Quasicrystals | (Les Houches, | 1994), 481–549, | Springer,Berlin,1995 |     |     |
| ------------- | ------------- | --------------- | -------------------- | --- | --- |
[86] W. A. Veech, Strict ergodicity in zero-dimensional dynamical systems and the Kronecker-
| Weyltheoremmodulo2,Trans. |     | Amer. | Math. Soc.140(1969), |     | 1–33 |
| ------------------------- | --- | ----- | -------------------- | --- | ---- |
[87] W.A.Veech, Intervalexchange transformations,J. Analyse Math.33(1978), 222–272
[88] W. A. Veech, Gauss measures for transformations on the space of interval exchange maps,
| Ann. of Math.115(1982), |     | 201–242 |     |     |     |
| ----------------------- | --- | ------- | --- | --- | --- |
[89] W.A.Veech,Boshernitzan’scriterionforuniqueergodicityofanintervalexchangetransfor-
| mation,Ergod. | Th. & | Dynam. Sys.7(1987), | no.1,149–153; |     |     |
| ------------- | ----- | ------------------- | ------------- | --- | --- |
[90] P.Walters, Uniqueergodicity and random matrixproducts, Lyapunov Exponents (Bremen,
| 1984), 37–55,LectureNotes |     | inMath.,1186,Springer,Berlin(1986) |     |     |     |
| ------------------------- | --- | ---------------------------------- | --- | --- | --- |
[91] N.WoznyandL.Q.Zamboni,FrequenciesoffactorsinArnoux-Rauzysequences,ActaArith.
| 96(2001), | 261–278 |     |     |     |     |
| --------- | ------- | --- | --- | --- | --- |