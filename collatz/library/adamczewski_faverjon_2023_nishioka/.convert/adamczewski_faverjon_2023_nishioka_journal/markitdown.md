Comptes Rendus
Mathématique
BorisAdamczewskiandColinFaverjon
AnewproofofNishioka’stheoreminMahler’smethod
Volume361(2023),p. 1011-1028
Publishedonline:7September2023
https://doi.org/10.5802/crmath.458
Thisarticleislicensedunderthe
CreativeCommonsAttribution4.0InternationalLicense.
http://creativecommons.org/licenses/by/4.0/
LesComptesRendus.Mathématiquesontmembresdu
CentreMersennepourl’éditionscientifiqueouverte
www.centre-mersenne.org
e-ISSN:1778-3569

ComptesRendus
Mathématique
2023,Vol.361,p.1011-1028
https://doi.org/10.5802/crmath.458
Numbertheory/Théoriedesnombres
| A new | proof | of Nishioka’s |     | theorem | in  | Mahler’s |     |
| ----- | ----- | ------------- | --- | ------- | --- | -------- | --- |
method
∗,aandColinFaverjona
BorisAdamczewski
aUnivLyon,UniversitéClaudeBernardLyon1,CNRSUMR5208,InstitutCamille
Jordan,69622VilleurbanneCedex,France
E-mails:boris.adamczewski@math.cnrs.fr,faverjon@math.univ-lyon1.fr
Abstract.Inarecentwork[3],theauthorsestablishednewresultsaboutgenerallinearMahlersystemsin
severalvariablesfromtheperspectiveoftranscendentalnumbertheory,suchasamultivariateextensionof
Nishioka’stheorem.WorkingwithfunctionsofseveralvariablesandwithdifferentMahlertransformations
leadstoanumberofcomplications,includingtheneedtoproveageneralvanishingtheoremandtousetools
fromergodicRamseytheoryandDiophantineapproximation(e.g.,avariantofthep-adicSchmidtsubspace
theorem).Thesecomplicationsmaketheproofofthemainresultsprovedin[3]ratherintricate.Inthisarticle,
wedescribeournewapproachinthespecialcaseoflinearMahlersystemsinonevariable.Thisleadstoanew,
elementary,andself-containedproofofNishioka’stheorem,aswellasoftheliftingtheoremmorerecently
obtainedbyPhilippon[23]andtheauthors[1].Thoughthegeneralstrategyremainsthesameasin[3],the
proofturnsouttobegreatlysimplified.Beyonditsowninterest,wehopethatreadingthisarticlewillfacilitate
theunderstandingoftheproofofthemainresultsobtainedin[3].
Manuscriptreceived25October2022,revised15December2022,accepted19December2022.
1. Introduction
Throughout this paper, we let q ≥2 denote a fixed integer. An M -function is a power series
q
f(z)∈Q(cid:130)z(cid:131)satisfyingalinearequationoftheform
(z)f(zqm
|     |     | p (z)f(z)+p | (z)f(zq)+···+p |     | )=0, |     |     |
| --- | --- | ----------- | -------------- | --- | ---- | --- | --- |
|     |     | 0           | 1              | m   |      |     |     |
where p (z),...,p (z) ∈ Q[z] are not all zero. In the study of M -functions, it is often more
| 0   | m   |     |     |     | q   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
convenienttoconsider,insteadoflinearMahlerequations,linearsystemsoffunctionalequations
oftheform
|     |     |     |           |      |     |     |     |
| --- | --- | --- | ----------- | ------ | --- | --- | --- |
|     |     |     | f (z)       | f (zq) |     |     |     |
|     |     |     | 1           | 1      |     |     |     |
|     |     |     | .           | .      |     |     |     |
|     |     |     |  . =A(z) | . ,   |     |     | (1) |
|     |     |     |  .        |  .   |     |     |     |
|     |     |     | f (z)       | f (zq) |     |     |     |
|     |     |     | m           | m      |     |     |     |
where A(z) ∈ GL (Q(z)) and f (z),...,f (z) ∈ Q(cid:130)z(cid:131). Then, each power series f (z) is an M -
|     | m   | 1   | m   |     |     | i   | q   |
| --- | --- | --- | --- | --- | --- | --- | --- |
C
function. We recall that an M q -function is meromorphic in the open unit disc of (see, for
∗
Correspondingauthor.
ISSN(electronic):1778-3569 https://comptes-rendus.academie-sciences.fr/mathematique/

| 1012 |     |     | BorisAdamczewskiandColinFaverjon |     |     |     |
| ---- | --- | --- | -------------------------------- | --- | --- | --- |
instance,[9,Théorème31]).Furthermore,itadmitstheunitcircleasanaturalboundary,unless
itisarationalfunction[24,Théorème4.3].Apointα∈Cissaidtoberegularwithrespectto(1)if
thematrixA(αqk )isbothwell-definedandinvertibleforallintegersk≥0.
Inthisframework,themainaimofMahler’smethodistotransferresultsabouttheabsenceof
(z)overQ(z)totheabsence
| algebraic(resp.linear)relationsbetweenthefunctions |     |     |     |     | f 1 (z),...,f | m   |
| -------------------------------------------------- | --- | --- | --- | --- | ------------- | --- |
of algebraic (resp. linear) relations over Q between their values at non-zero algebraic points
lying in the open unit disc (assuming, of course, that these values are well-defined). In 1990,
Ku. Nishioka [19] proved the following theorem, which is the analog of the Siegel–Shidlovskii
theoreminthetheoryofSiegelE-functions(see[25]).GivenafieldK,afieldextensionLofK,
|                        |          | inL,welettr.degK(a |     |          | )denotethetranscendencedegreeoverK |     |
| ---------------------- | -------- | ------------------ | --- | -------- | ---------------------------------- | --- |
| andelementsa           | 1 ,...,a | m                  |     | 1 ,...,a | m                                  |     |
| ofthefieldextensionK(a |          | ,...,a             | ).  |          |                                    |     |
1 m
Theorem1(Nishioka’stheorem). Letf (z),...,f (z)beM -functionsrelatedbyaMahlersystem
|     |     |     |     | 1   | m q |     |
| --- | --- | --- | --- | --- | --- | --- |
oftheform(1)andletα∈Q,0<|α|<1,beregularwithrespecttothissystem.Then
|     |     | tr.deg (f | (α),...,f | (α))=tr.deg | (f (z),...,f | (z)). |
| --- | --- | --------- | --------- | ----------- | ------------ | ----- |
|     |     | Q         | 1         | m           | Q(z) 1       | m     |
Nishioka’stheoremisundoubtedlyalandmarkresultinMahler’smethod,butitalsosuffers
fromsomelimitationswhichpreventitfromcoveringimportantapplications(seethediscussion
in Sections 1 and 2 of [1] and also the results in [2]). For such applications, the following
refinementofNishioka’stheorem,whichwecalledliftingtheorem(orthéorèmedepermanence
inFrench),isneeded.
Theorem2(Liftingtheorem). Let f 1 (z),...,f m (z) be M q -functions related by a Mahler system
of the form (1) and let α∈Q, 0<|α|<1, be regular with respect to this system. Then for any
| homogenouspolynomialP∈Q[X |     |     | ,...,X | ]suchthat |         |     |
| ------------------------- | --- | --- | ------ | --------- | ------- | --- |
|                           |     |     | 1      | m         |         |     |
|                           |     |     | P(f    | (α),...,f | (α))=0, |     |
|                           |     |     |        | 1         | m       |     |
thereexistsapolynomialP∈Q[z,X
|     |       |           | 1 ,...,X       | m ],homogeneousinX |              | 1 ,...,X m ,suchthat |
| --- | ----- | --------- | -------------- | ------------------ | ------------ | -------------------- |
|     | P(z,f | (z),...,f | (z))=0andP(α,X |                    | ,...,X )=P(X | ,...,X ).            |
|     |       | 1         | m              |                    | 1 m          | 1 m                  |
Again,Theorem2hasananaloginthetheoryofE-functions:theliftingtheoremprovedby
Beukers[8]usingAndré’stheoryofarithmeticGevreyseries[5,6].Aslightlyweakerversionof
Theorem2wasfirstprovedbyPhilippon[23].Theorem2wasthendeducedin[1]fromPhilippon’s
liftingtheorem.In[1,23],theliftingtheoremisderivedfromNishioka’stheorem.Thankstothe
workofAndré[7],pursuedbyNaguyandSzamuely[17],wenowhaveageneralapproachbased
on a suitable Galois theory of linear differential and difference equations that allows one to
deducetheoremsofthetypeofTheorem2fromtheoremsofthetypeofTheorem1.
The proof of Nishioka’s theorem deeply relies on tools from commutative algebra, related
to elimination theory, which were introduced and developed by Nesterenko in the framework
of transcendental number theory at the end of the 1970s (see, for instance, [18]). Recently,
Fernandes [11] observed that Nishioka’s theorem can also be derived from a general algebraic
independencecriterionduetoPhilippon[22].However,Philippon’scriterionisalsobasedonthe
sametools,sothat,intheend,bothproofsrelyonthesameargument.TheproofofNishioka’s
theoremhastheadvantagethatitcanbequantified(see,forinstance,[19]),leadingtoalgebraic
independence measures. Its main deficiency is that it can hardly be generalised to Mahler
systemsinseveralvariables.
Inthisnote,weusetheapproachrecentlyintroducedbytheauthors[3]toprovidenewand
moreelementaryproofsofbothNishioka’stheoremandtheliftingtheorem.Thisapproachtakes
itsrootsintheoriginaloneinitiatedbyMahler[16]anddevelopedmuchlaterbyKubota[13],
LoxtonandvanderPoorten[15],andNishioka[20,21].Themainimprovementcomesfromthe

|     |     |     |     | BorisAdamczewskiandColinFaverjon |     |     |     |     |     | 1013 |
| --- | --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- | ---- |
introductionoftheso-calledrelationmatriceswhoseexistenceisensuredbyHilbertNullstellen-
satz.Incontrastwith[1,23],wefirstprovetheliftingtheoremandthendeduceNishioka’sthe-
orem by using a classical argument, as in Shidlovskii’s proof of the Siegel–Shidlovskii theorem
(see[10]or[25]).Beyonditselementaryaspect,thisnewapproachhasthegreatadvantageofbe-
inggeneralisablewithintheframeworkofMahler’smethodinseveralvariables,ashasbeendone
in[3].Wehopethatreadingfirstthisarticlewillfacilitatetheunderstandingoftheproofofthe
mainresultsin[3].
2. Liftingthelinearrelations
WefirstproveTheorem2intheparticularcaseoflinearrelations.
Theorem3. Let f (z),...,f (z)beM -functionsrelatedbyaMahlersystemoftheform(1),and
|     |     | 1   | m   | q   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
letα∈Q,0<|α|<1,beregularwithrespecttothissystem.LetL∈Q[X ,...,X ]bealinearform
|     |     |     |     |     |     |     |     |     | 1 m |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
suchthat
|                         |     |       |             | L(f                | (α),...,f | (α))=0. |           |       |             |     |
| ----------------------- | --- | ----- | ----------- | ------------------ | --------- | ------- | --------- | ----- | ----------- | --- |
|                         |     |       |             |                    | 1         | m       |           |       |             |     |
| Then,thereexistsL∈Q[z,X |     |       |             | ,...,X ],linearinX |           | ,...,X  | ,suchthat |       |             |     |
|                         |     |       | 1           | m                  |           | 1       | m         |       |             |     |
|                         |     |       |             | (z))=0             |           | L(α,X   |           | )=L(X |             |     |
|                         |     | L(z,f | 1 (z),...,f | m                  | and       |         | 1 ,...,X  | m 1   | ,...,X m ). |     |
The proof of this theorem is divided into three subsections. We first establish the existence
andpropertiesofsomespecialmatriceswhichcanbeassociatedwithalinearMahlersystem.We
callthemtherelationmatrices.Then,weconstructanauxiliaryfunctionanduseittoproveakey
lemmaaboutthestructureofthelinearrelationsbetween f 1 (z),...,f m (z).Finally,weshowhow
thislemmaallowsustoliftanylinearrelationoverQbetweenf (α),...,f (α)intoalinearrelation
|     |     |     |     |     |     |     |     | 1   | m   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
overQ(z)between f (z),...,f (z).Throughoutthissection,wekeepthenotationofTheorem3.
|     |     | 1   |     | m   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2.1. Notation
Letd beapositiveintegerandR beacommutativering.Givenanindeterminatex,weletR(cid:130)x(cid:131)
denotetheringofformalpowerserieswithcoefficientsinR.IfR⊂C,weletR{x}denotethering
ofconvergentpowerserieswithcoefficientsinR,thatisthoseelementsofR(cid:130)x(cid:131)thatareanalytic
insomeneighborhoodoftheorigin.Givenad-tupleofnon-negativeintegersk=(k ,...,k ),we
|                    |        |      |        |                           |          |     |     |           |                   | 1 d |
| ------------------ | ------ | ---- | ------ | ------------------------- | -------- | --- | --- | --------- | ----------------- | --- |
|                    |        |      |        |                           |          |     |     | :=Xk1···X | kd.Thetotaldegree |     |
| set|k|:=k          | +···+k | .IfX | ,...,X | areindeterminates,wesetXk |          |     |     |           |                   |     |
|                    | 1      | d    | 1      | d                         |          |     |     |           | 1 d               |     |
| ofapolynomialinR[X |        |      | ,...,X | ]isdefinedby              |          |     |     |           |                   |     |
|                    |        |      | 1      | d                         |          |     |     |           |                   |     |
|                    |        |      |        | (cid:195)                 | (cid:33) |     |     |           |                   |     |
(cid:88)
|     |     |     | deg | a   | Xk :=max{|k|:k∈K,a |     |     | ̸=0}. |     |     |
| --- | --- | --- | --- | --- | ------------------ | --- | --- | ----- | --- | --- |
|     |     |     |     | k   |                    |     |     | k     |     |     |
k∈K
| Givenanm×n |     |         |     | :=(m )withcoefficientsinR |     |     |     | andanm×n | matrixµ=(µ |           |
| ---------- | --- | ------- | --- | ------------------------- | --- | --- | --- | -------- | ---------- | --------- |
|            |     | matrixM |     | i,j                       |     |     |     |          |            | i,j )with |
nonnegativeintegercoefficients,weset
|     |     |     |     |     |        | (cid:89) | µ    |     |     |     |
| --- | --- | --- | --- | --- | ------ | -------- | ---- | --- | --- | --- |
|     |     |     |     |     | M µ := | m        | i,j. |     |     |     |
|     |     |     |     |     |        | 1≤i≤m    | i,j  |     |     |     |
1≤j≤n
WeusethestandardLandaunotationO.Wealsousethenotation≫asfollows.Writingthat
somepropertyholdsforallintegersλ≫1meansthatthecorrespondingpropertyholdsforall
λ large enough; writing that some property holds for all integers λ ≫λ ,λ means that the
|     |     |     |     |     |     |     |     | 1   | 2 3 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
correspondingpropertyholdsforallλ thatissufficientlylargewithrespecttoλ andλ
|     |     |     |     | 1   |     |     |     |     | 2   | 3 ;writing |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- |
thatsomepropertyholdsforallintegersλ ≫λ ≫λ meansthatthecorrespondingproperty
|     |     |     |     |     | 1   | 2   | 3   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
holdsforallλ thatissufficientlylargewithrespecttoλ ,assumingthatλ isitselfsufficiently
|                     | 1   |     |     |     |     |     | 2   |     | 2   |     |
| ------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| largewithrespecttoλ |     |     | .   |     |     |     |     |     |     |     |
3

1014 BorisAdamczewskiandColinFaverjon
2.2. Relationmatrices
Toshortenthenotation,weset
f(z):=(f (z),...,f (z)) ⊤ .
1 m
Foreveryintegerk≥0,weset
A
(z):=A(z)A(zq)···A(zqk−1
),
k
sothatA (z)=I ,theidentitymatrixofsizem,A (z)=A(z),and
0 m 1
f(z)=A (z)f(zqk ), ∀k≥0. (2)
k
Let Y := (y i,j ) 1≤i,j≤m denote a matrix of indeterminates. Given a field K and a non-negative
integerδ
1
,weletK[Y]δ
1
denotethesetofpolynomialsofdegreeatmostδ
1
ineachindeterminate
y i,j .Giventwonon-negativeintegersδ 1 andδ 2 ,weletK[Y,z]δ 1,δ 2 denotethesetofpolynomials
P ∈K[Y,z]ofdegreeatmostδ ineveryindeterminate y andofdegreeatmostδ inz.The
1 i,j 2
identity theorem and the fact that α is a regular point with respect to (1) ensure that every
polynomialP∈Q(z)[Y]iswell-definedatthepoint(A (α),αqk )forallk≫1.Set
k
I :=(cid:169) P∈Q(z)[Y] : P(A (α),αqk )=0,∀k≫1 (cid:170) .
k
2.2.1. Estimatesforthedimensionofcertainvectorspaces
Let δ
1
and δ
2
be two non-negative integers. Set I(δ
1
) := I ∩Q(z)[Y]δ
1
and I(δ
1
,δ
2
) :=
Q I [Y ∩ , Q z [ ] Y δ 1 , ,δ z 2 ] , δ 1 a , n δ 2 d .N le o t t I e ⊥ th ( a δ t 1 , I δ 2 (δ ) 1 d , e δ n 2 o ) t is e a a v c e o c m to p r le su m b e s n p t a t c o e I of ( t δ h 1 e ,δ fi 2 n ) i i t n e Q di [ m Y e ,z n ] s δ i 1 o ,δ n 2 a . lQ-vectorspace
Lemma4. Thereexistsapositiveintegerc (δ ),thatdoesnotdependonδ ,suchthat
1 1 2
dim I⊥ (δ ,δ )∼c (δ )δ , asδ tendstoinfinity.
Q 1 2 1 1 2 2
Proof. Seth:=(δ +1)m2 andletν ,...,ν denoteanenumerationofthesetofallmatricesin
1 1 h
M m (Z ≥0 )whoseentriesareatmostδ 1 .AnypolynomialP∈Q(z)[Y]δ 1 hasauniquedecomposi-
tionoftheform
h
P(Y,z):=(cid:88)
p (z)Y
ν
j,
j
j=1
wherep (z)∈Q(z),1≤j≤h.Since,bydefinition,I(δ )doesnotcontainanynon-zeroelements
j 1
ofQ,itisastrictQ(z)-subspaceofQ(z)[Y]δ .Thus,thereexistanintegerd ≥1andd vectors
1
ofpolynomials(b (z),...,b )∈Q[z]h,1≤i ≤d,whicharelinearlyindependentoverQ(z)and
i,1 i,h
suchthatforallp (z),...,p (z)∈Q(z):
1 h
h h
(cid:88) p (z)Y ν j ∈I(δ )⇐⇒(cid:88) b (z)p (z)=0 ∀i,1≤i≤d. (3)
j 1 i,j j
j=1 j=1
Sincethesepolynomialsonlydependonδ (andI),thereexistsδ′ ≥0,whichonlydependson
1 1
δ (andI),suchthat
1
δ′
b i,j (z)=: (cid:88)1 b i,j,κz κ , b i,j,κ ∈Q.
κ=0
LetusconsiderP(Y,z):=(cid:80)h j=1 p j (z)Y ν j ∈Q[Y,z]δ 1,δ 2 andset
p
j
(z)=: (cid:88) p j,λz λ ,
λ∈Z

|                  |     |     |                  |     | BorisAdamczewskiandColinFaverjon |         |     |               |              | 1015  |
| ---------------- | --- | --- | ---------------- | --- | -------------------------------- | ------- | --- | ------------- | ------------ | ----- |
|                  |     |     | j,λbelongtoQandp |     |                                  | =0ifλ>δ |     | orλ<0.By(3),P | belongstoI(δ | ,δ    |
| wherethenumbersp |     |     |                  |     |                                  | j,λ     |     | 2             |              | 1 2 ) |
ifandonlyif
δ′
h (cid:88)1
|     |     |     | (cid:88) |              | =0, | ∀(γ,i),0≤γ≤δ |     | +δ′ | ,1≤i≤d. |     |
| --- | --- | --- | -------- | ------------ | --- | ------------ | --- | --- | ------- | --- |
|     |     |     | b        | i,j,κp j,γ−κ |     |              |     | 2 1 |         | (4) |
j=1κ=0
Thenumberoflinearlyindependentequationsin(4)isequaltothedimensionofI⊥
(δ ,δ ).As
1 2
δ
2 tendstoinfinity,itisequivalenttothenumberoflinearlyindependentequationsin(4)such
| thatδ′ |      | .Whenγ,δ′ |     |      |     |                                                  |     |     |     |     |
| ------ | ---- | --------- | --- | ---- | --- | ------------------------------------------------ | --- | --- | --- | --- |
|        | ≤γ≤δ |           |     | ≤γ≤δ |     | ,isfixed,thenumberoflinearlyindependentequations |     |     |     |     |
|        | 1    | 2         |     | 1    | 2   |                                                  |     |     |     |     |
in(4)doesnotdependonγ.Hencethereexistsapositiveintegerc(δ )whichdoesnotdepend
1
onδ
suchthat
2
|     |     |     | dim | I⊥  | (δ ,δ | )∼c(δ )δ | , asδ | tendstoinfinity. |     |     |
| --- | --- | --- | --- | --- | ----- | -------- | ----- | ---------------- | --- | --- |
|     |     |     |     | Q   | 1 2   | 1 2      | 2     |                  |     |     |
Notethatamoredetailedargumentcanalsobefoundin[4,SectionA.1]. □
|         |               | Foreverypairofnon-negativeintegers(δ |     |                   |        |          | ,δ  |             |     |     |
| ------- | ------------- | ------------------------------------ | --- | ----------------- | ------ | -------- | --- | ----------- | --- | --- |
| Lemma5. |               |                                      |     |                   |        |          |     | ),onehas    |     |     |
|         |               |                                      |     |                   |        |          | 1 2 |             |     |     |
|         |               |                                      |     | dim               | I⊥ (2δ | ,δ )≤2m2 | dim | I⊥ (δ ,δ ). |     |     |
|         |               |                                      |     | Q                 |        | 1 2      | Q   | 1 2         |     |     |
| Proof.  | EveryP∈Q[Y,z] |                                      |     | canbedecomposedas |        |          |     |             |     |     |
|         |               |                                      | 2δ  | 1,δ               |        |          |     |             |     |     |
2
2m2
|     |     |     |     |     | P(Y,z)= | (cid:88) | δ         |     |     |     |
| --- | --- | --- | --- | --- | ------- | -------- | --------- | --- | --- | --- |
|     |     |     |     |     |         | eℓ(Y)    | 1Pℓ(Y,z), |     |     | (5) |
ℓ=1
2m2(Y)denotethe2m2
| wherewelete |     | (Y),...,e |     |     |     | distinctmonomialsofdegreeatmost1ineach |     |     |     |     |
| ----------- | --- | --------- | --- | --- | --- | -------------------------------------- | --- | --- | --- | --- |
1
,andwherethepolynomialsPℓ(Y,z)allbelongtoQ[Y,z]δ
| y i,j |     |     |     |     |     |     |     | 1,δ .IfeachpolynomialPℓbelongs |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | ------------------------------ | --- | --- |
2
toI(δ ,δ )thenP∈I(2δ ,δ ).Hence,thedecomposition(5)definesalinearmap
|                                    | 1 2 |     |           | 1 2 |      |                     |     |        |       |     |
| ---------------------------------- | --- | --- | --------- | --- | ---- | ------------------- | --- | ------ | ----- | --- |
|                                    |     |     | (cid:179) |     |      | (cid:180)2m2        |     |        |       |     |
|                                    |     |     | Q[Y,z]δ   |     | /I(δ | ,δ (cid:55)−→Q[Y,z] |     | /I(2δ  | ,δ    |     |
|                                    |     |     |           | 1,δ |      | 1 2 )               |     | 2δ 1,δ | 1 2 ) |     |
|                                    |     |     |           |     | 2    |                     |     | 2      |       |     |
| thatissurjective.Theresultfollows. |     |     |           |     |      |                     |     |        |       | □   |
2.2.2. Nullstellensatzandrelationmatrices
Inthissection,weshowhowHilbert’sNullstellensatzallowsustoensuretheexistenceofa
matrixφ,whoseentriesareallalgebraicoverQ(z),andwhichwecallarelationmatrix.Sucha
matrix encodes the linear relations over Q(z) between the functions f (z),...,f (z) and is the
1 m
cornerstoneoftheproofofTheorem3.
Wefirstprovethefollowinglemma.
|     |     | ThesetI | isaradicalidealofQ(z)[Y]. |     |     |     |     |     |     |     |
| --- | --- | ------- | ------------------------- | --- | --- | --- | --- | --- | --- | --- |
Lemma6.
Proof. CheckingthatI isanidealofQ(z)[Y]isnotdifficult.IfP ,P ∈I,thenP +P vanishes
|     |     |     |     |     |     |     |     | 1   | 2 1 2 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
(α),αqk )forallk≫1andhenceP +P ∈I.NowletP ∈I ∈Q(z)[Y].Ontheone
| at(A | k   |         |     |     |     | 1 2 |     | 1 andP | 2       |     |
| ---- | --- | ------- | --- | --- | --- | --- | --- | ------ | ------- | --- |
|      |     | (α),αqk |     |     |     |     |     |        | (α),αqk |     |
hand,P (A )=0forallk≫1andP (Y,z)iswell-definedat(A )fork≫1.We
|     | 1   | k   |     |     |     | 2   |     |     | k   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
deducethat
|     |     |     |     | (α),αqk |     | (α),αqk |     |       |     |     |
| --- | --- | --- | --- | ------- | --- | ------- | --- | ----- | --- | --- |
|     |     |     |     | P (A    |     | )P (A   | )=0 | ∀k≫1. |     |     |
|     |     |     |     | 1 k     |     | 2 k     |     |       |     |     |
HenceP P ∈I.LetP ∈Q(z)[Y]besuchthatPr ∈I forsomer.Ifk isanon-negativeinteger
|             | 1   | 2       |               |     |     |                      |     |      |                  |     |
| ----------- | --- | ------- | ------------- | --- | --- | -------------------- | --- | ---- | ---------------- | --- |
|             |     | (α),αqk | )r =0,thenP(A |     |     | (α),αqk )=0.HenceP∈I |     | andI |                  | □   |
| suchthatP(A |     | k       |               |     |     | k                    |     |      | isaradicalideal. |     |
Throughoutthisarticle,weletA⊂(cid:83) Q((z1/d))denotethealgebraicclosureofQ(z)inthe
d≥1
fieldofPuiseuxseries.BytheNewton–PuiseuxTheorem,Aisalgebraicallyclosed.
| Lemma7. |     | Thereexistsamatrixφ(z)∈GL |     |     |     | (A)suchthat |     |     |     |     |
| ------- | --- | ------------------------- | --- | --- | --- | ----------- | --- | --- | --- | --- |
m
P(φ(z),z)=0,
forallpolynomialsP∈I.

| 1016 |     | BorisAdamczewskiandColinFaverjon |     |     |     |     |
| ---- | --- | -------------------------------- | --- | --- | --- | --- |
LetusconsidertheaffinealgebraicsetV associatedwiththeradicalidealI.Thatis,
Proof.
|     |     | V :={φ(z)∈M | (A) : P(φ(z),z)=0,∀P∈I}. |     |     |     |
| --- | --- | ----------- | ------------------------ | --- | --- | --- |
m
According to the weak form of Hilbert’s Nullstellensatz (see, for instance, [14, Theorem 1.4,
p.379]),V isnon-emptyassoonasI isaproperidealofQ(z)[Y].ButthedefinitionofI implies
thatnon-zeroconstantpolynomialsdonotbelongtoI.HenceV
isnon-empty.
Now,letusassumebycontradictionthatdetφ(z)=0forallφ(z)inV.ByHilbert’sNullstel-
lensatz(see,forinstance,[14,Theorem1.5,p.380]),thepolynomialdetY belongstotheradical
| oftheidealI.HencedetY |     | ∈I forI |     |     | (α)=0fork | ≫1.Thisprovidesa |
| --------------------- | --- | ------- | --- | --- | --------- | ---------------- |
isradical.Thus,detA
k
contradictionsinceA (α)isinvertibleforallk≥0.Wethusdeducethatthereexistsaninvertible
k
matrixφ(z)inV,aswanted. □
φ(z)∈GL (A)
Definition 8. A matrix m satisfying the property of Lemma 7 is called a relation
matrix.
ThenextlemmaplaysacentralroleintheproofofTheorem3.
|         | Letφ(z)∈GL | (A)bearelationmatrix.Then |                   |           |     |     |
| ------- | ---------- | ------------------------- | ----------------- | --------- | --- | --- |
| Lemma9. |            | m                         |                   |           |     |     |
|         |            |                           | (cid:179) (z),zqk | (cid:180) |     |     |
|         |            |                           | P φ(z)A           | =0,       |     |     |
k
| forallP∈I | andallk≥0. |       |     |     |     |     |
| --------- | ---------- | ----- | --- | --- | --- | --- |
|           | ∈ I, φ(z)  | ∈ (A) |     |     |     |     |
Proof. Let P GL m be a relation matrix, and k be a non-negative integer. Set
)∈Q(z)[Y].Foreveryℓ≫1,thepolynomialQ(Y,αqℓ
| Q(Y,z):=P(YA | (z),zqk |     |     |     |     | )iswell-defined |
| ------------ | ------- | --- | --- | --- | --- | --------------- |
k
andwehave
|     | Q(Aℓ(α),αqℓ |            | (αqℓ ),(αqℓ | )qk   | k+ℓ(α),αqk+ℓ |      |
| --- | ----------- | ---------- | ----------- | ----- | ------------ | ---- |
|     |             | )=P(Aℓ(α)A |             | )=P(A |              | )=0, |
k
| sinceAℓ(α)A | (αqℓ )=A | k+ℓ(α).HenceQ∈I |                        |     |     |     |
| ----------- | -------- | --------------- | ---------------------- | --- | --- | --- |
|             | k        |                 | and                    |     |     |     |
|             |          | P(φ(z)A         | (z),zqk )=Q(φ(z),z)=0, |     |     |     |
k
□
aswanted.
2.2.3. Analyticityandrelationmatrices
Weaddressnowthequestionoftheanalyticityofrelationmatrices.
Lemma10. Letφ(z)∈GL (A)bearelationmatrix.Thenthethreefollowingpropertiesholdsfor
m
k≫1.
Thepointαqk
(a) belongstothediscofconvergenceofeachofthefunctions f 1 (z),...,f m (z).
(b) Eachentryofφ(z)definesananalyticfunctiononsomeneighborhoodofαqk .
Thematrixφ(αqk
| (c) |     | )isinvertible. |     |     |     |     |
| --- | --- | -------------- | --- | --- | --- | --- |
|     | αqk | =0and          |     |     |     |     |
Proof. Sincelim k→∞ f 1 (z),...,f m (z)areanalyticonsomeneighborhoodof0,Prop-
erty(a)holdsfork≫1.Recallthatanalgebraicfunctionhasonlyfinitelymanysingularitiesand
finitelymanyzeros.Hence,fork≫1,αqk isneitherasingularityofoneoftheentriesofφ(z)nor
azeroofdetφ(z).WededucethatProperties(b)and(c)holdfork≫1. □
2.3. ThekeyLemma
Let
(cid:88)τ m
|     |     | L(X ,...,X | )=: | X ∈Q[X | ,...,X ] |     |
| --- | --- | ---------- | --- | ------ | -------- | --- |
|     |     | 1          | m   | j i    | 1 r      |     |
j=1

|     |     |     | BorisAdamczewskiandColinFaverjon |     |     |     |     |     | 1017 |
| --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- | ---- |
bedefinedasinTheorem3.Setτ:=(τ ,...,τ )∈Qm :=(X ⊤ ,sothatL(X)=τX.
|                               |     |     |      | 1 m | andX   |     | 1 ,...,X m | )   |     |
| ----------------------------- | --- | --- | ---- | --- | ------ | --- | ---------- | --- | --- |
| GivenamatrixofindeterminatesY |     |     | :=(y | )   | ,weset |     |            |     |     |
i,j 1≤i,j≤m
F(Y,z):=(cid:88)τ
|     |     |     |     | y f     | (z)=τY | f(z)∈Q{z}[Y], |     |     |     |
| --- | --- | --- | --- | ------- | ------ | ------------- | --- | --- | --- |
|     |     |     |     | i i,j j |        |               |     |     |     |
i,j
wherewerecallthat f(z):=(f (z),...,f (z)) ⊤ .NotethatF isalinearforminY.Evaluatingat
|     |     |     | 1   | m   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
,α),whereI
| (I m | m istheidentitymatrixofsizem,weobtainthat |     |     |     |     |     |     |     |     |
| ---- | ----------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
m
|     |     |     | ,α)=(cid:88)τ |     | (α)=L(f(α))=0. |     |     |     |     |
| --- | --- | --- | ------------- | --- | -------------- | --- | --- | --- | --- |
|     |     | F(I | m             | i   | f i            |     |     |     | (6) |
i=1
Remark11. WehaveF(Y,z)∈Q[Y,f(z)]⊂Q{z}[Y].Also,F(Y,z)canbeseenasanelementof
Q[Y](cid:130)z(cid:131),aswewillsometimesdoinwhatfollows.
2.3.1. Iteratedrelations
Foreveryk≥0,Equality(2)impliesthefollowingequalityinA[Y]:
F(Y,z)=τY
f(z)
(z)f(zqk
|     |     |     |     | =τYA |     | )   |     |     | (7) |
| --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
k
|     |     |     |     | =F(YA | (z),zqk |     |     |     |     |
| --- | --- | --- | --- | ----- | ------- | --- | --- | --- | --- |
).
k
Thepointαbeingregularwithrespectto(1),wededucefrom(6)that
(α),αqk
|     |     |     | F(A |     | )=0, | ∀k≥0. |     |     | (8) |
| --- | --- | --- | --- | --- | ---- | ----- | --- | --- | --- |
k
| 2.3.2. ThematricesΘ | (z) |     |     |     |     |     |     |     |     |
| ------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k
φ(z)
From now on, we fix a relation matrix and a non-negative integer k 0 such that the
| propertiesofLemma10holdforallk≥k |     |     |     | .Set |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
0
ξ:=αqk0.
(9)
<1suchthat0<|ξ|<r
Item(a)inLemma10ensurestheexistenceofapositiverealnumberr 1 1
and such that all the power series f (z),...,f (z) have a radius of convergence larger than r .
|     |     |     | 1   | m   |     |     |     |     | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Then,byItem(b)inthesamelemma,wecanchooser >0satisfying0<|ξ|+r <r andsuch
|     |     |     |     |     |     | 2   |     | 2 1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
thatthecoefficientsofthematrixφ(z)areanalyticonthediscD(ξ,r ).Foreveryk≥k
,weset
|               |       |                 |        |            |         |      | 2   | 0   |      |
| ------------- | ----- | --------------- | ------ | ---------- | ------- | ---- | --- | --- | ---- |
|               |       |                 |        | (α)φ(αqk0) | −1φ(z)A |      |     |     |      |
|               |       | Θ               | (z):=A |            |         |      | (z) |     | (10) |
|               |       | k               |        | k0         |         | k−k0 |     |     |      |
| sothatwehaveΘ | (ξ)=A | (α),foreveryk≥k |        |            | .       |      |     |     |      |
|               | k     | k               |        | 0          |         |      |     |     |      |
Remark12. By Lemma 10, the coefficients of Θ (z) are analytic on the disc D(ξ,r ). On the
|     |     |     |     |     | k0  |     |     | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
otherhand,onehas
(z)A(zqk−1−k0),
|                             |     | Θ (z)=Θ |                     |     |     | ∀k>k | .   |     |     |
| --------------------------- | --- | ------- | ------------------- | --- | --- | ---- | --- | --- | --- |
|                             |     | k       | k−1                 |     |     |      | 0   |     |     |
| Thisimpliesthat,foreveryk≥k |     |         | ,thecoefficientsofΘ |     |     |      |     |     |     |
(z)areanalyticonsomeneighborhood
|     |     |     | 0   |     |     | k   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
of ξ, that is on some disc D(ξ,r )⊂D(ξ,r ). In what follows, we will consider the expression
|     |     |     | k   | 2   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
F(Θ (z),zqk−k0).Formally,itisapolynomialin (zqk−k0),...,f (zqk−k0)andtheentriesofΘ
|     |     |     |     |     | f 1 |     | m   |     | (z). |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
| k   |     |     |     |     |     |     |     |     | k    |
Note that it also defines an analytic function on D(ξ,r )⊂D(ξ,r ). In addition, F(Θ (z),z) is
|                 |                          |     |     |             |                       | k   | 2   | k0      |           |
| --------------- | ------------------------ | --- | --- | ----------- | --------------------- | --- | --- | ------- | --------- |
| analyticonD(ξ,r |                          |     |     |             | (z)areanalyticonD(0,r |     |     | )⊃D(ξ,r |           |
|                 | 2 ).Indeed,thefunctionsf |     |     | 1 (z),...,f | m                     |     |     | 1       | 2 ),while |
ourchoiceofk ensuresthattheentriesofΘ (z)areanalyticonD(ξ,r ).
|     | 0   |     |     | k0  |     |     | 2   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| 1018 |     |     |     | BorisAdamczewskiandColinFaverjon |     |     |     |     |     |
| ---- | --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- |
2.3.3. Thekeylemma
Theendofthesectionisdevotedtoproofofthefollowingresult.
| Lemma13. | OnehasF(Θ |     | (z),z)=0. |     |     |     |     |     |     |
| -------- | --------- | --- | --------- | --- | --- | --- | --- | --- | --- |
k0
Inwhatfollows,wearguebycontradiction,assumingthat
|     |     |     |     |     | F(Θ | (z),z)̸=0. |     |     |     |
| --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- |
(11)
k0
We divide the proof of Lemma 13 into the four steps (AF), (UB), (NV), and (LB), following the
classical proof scheme in transcendental number theory. In Step (AF) we build an auxiliary
functionbyconsideringsomesortofPadéapproximantoftypeIforthefirstpowersofF(Y,z).In
Step(UB)wecomputesomeupperboundfortheabsolutevalueoftheevaluationofourauxiliary
functionat(A (α),αqk ),forlargek,bymeansofanalyticestimates.InStep(NV)weprovethatour
k
(α),αqk
auxiliaryfunctionisnon-vanishingat(A )forinfinitelymanyk.InStep(LB),weprovide
k
alowerboundfortheabsolutevalueoftheevaluationofourauxiliaryfunctionat(A (α),αqk ),
k
forinfinitelymanyk,byusingLiouville’sinequality.Finally,weshowthatthesteps(UB)and(LB)
leadtoacontradiction.
GivenaformalpowerseriesE:=(cid:80) λ∈Q[Y](cid:130)z(cid:131)andanintegerp>0,welet
| Step(AF). |     |     |     |     |     | eλ(Y)z |     |     |     |
| --------- | --- | --- | --- | --- | --- | ------ | --- | --- | --- |
λ≥0
p−1
|     |     |     |     |     | (cid:88) | λ∈Q[Y,z] |     |     |     |
| --- | --- | --- | --- | --- | -------- | -------- | --- | --- | --- |
|     |     |     |     | E   | :=       | eλ(Y)z   |     |     |     |
p
λ=0
denotethetruncationofEatorderpwithrespecttoz.WerecallthatI⊥
|          |            |        |     |     |                      |     |           |                                | (δ ,δ )isacomplement |
| -------- | ---------- | ------ | --- | --- | -------------------- | --- | --------- | ------------------------------ | -------------------- |
|          |            |        |     |     |                      |     |           |                                | 1 2                  |
| toI(δ ,δ | )inQ[Y,z]δ |        | .   |     |                      |     |           |                                |                      |
| 1        | 2          |        | 1,δ |     |                      |     |           |                                |                      |
|          |            |        | 2   |     |                      |     | (cid:106) | (cid:107)                      |                      |
|          | Letδ       | ≥0andδ |     | ≫δ  | betwointegers.Letp:= |     |           | δ δ                            |                      |
| Lemma14. |            | 1      |     | 2 1 |                      |     |           | 1 2 .Thenthereexistpolynomials |                      |
2m2+2
| ∈I⊥ (δ | ,δ ),0≤i≤δ |     |                                            |     |     |              |                          |     |     |
| ------ | ---------- | --- | ------------------------------------------ | --- | --- | ------------ | ------------------------ | --- | --- |
| P i    | 1 2        |     | 1 ,notallzero,suchthattheformalpowerseries |     |     |              |                          |     |     |
|        |            |     | E(Y,z):=(cid:88)1                          |     | δ   |              |                          |     |     |
|        |            |     |                                            |     |     | (Y,z)F(Y,z)j | ∈Q[Y](cid:130)z(cid:131) |     |     |
|        |            |     |                                            |     | P   | j            |                          |     |     |
j=0
(z),zqk−k0)=0forallk≥k
| satisfiesE | (Θ  |     |     |     | .   |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|            | p k |     |     |     | 0   |     |     |     |     |
Proof. Set
|                      |     | J(δ | ,δ ):={P∈Q[z,Y] |         | :   | P(A (α)φ(αqk0)                                  | −1Y,z)∈I(δ |     | ,δ )}. |
| -------------------- | --- | --- | --------------- | ------- | --- | ----------------------------------------------- | ---------- | --- | ------ |
|                      |     |     | 1 2             |         |     | k0                                              |            |     | 1 2    |
| TheQ-vectorspacesJ(δ |     |     | ,δ              | )andI(δ | ,δ  |                                                 |            |     |        |
|                      |     |     | 1 2             |         | 1   | 2 )havesamedimension.Thisfollowsdirectlyfromthe |            |     |        |
factthatthemap
|     |     |     | Q[Y,z]δ |     | −→Q[Y,z]δ |            |        |     |     |
| --- | --- | --- | ------- | --- | --------- | ---------- | ------ | --- | --- |
|     |     |     |         |     | 1,δ       | 1,δ        |        |     |     |
|     |     |     |         |     | 2         |            | 2      |     |     |
|     |     |     |         |     |           | (α)φ(αqk0) | −1Y,z) |     |     |
P(Y,z)(cid:55)−→P(A
k0
|     |     |     |     | (α)φ(αqk0) |     | −1beinginvertible.Furthermore,wehave |     |     |     |
| --- | --- | --- | --- | ---------- | --- | ------------------------------------ | --- | --- | --- |
isanisomorphism,thematrixA
k0
|     |     |     | P(Θ (z),zqk−k0)=0, |     |     | ∀P∈J(δ | ,δ  | ),∀k≥k |     |
| --- | --- | --- | ------------------ | --- | --- | ------ | --- | ------ | --- |
. (12)
|                |                  |     | k           |                                    |            |            | 1              | 2                        | 0   |
| -------------- | ---------------- | --- | ----------- | ---------------------------------- | ---------- | ---------- | -------------- | ------------------------ | --- |
| Indeed,ifP∈J(δ |                  | ,δ  |             |                                    | (α)φ(αqk0) | −1Y,z)∈I(δ | ,δ             |                          |     |
|                |                  | 1   | 2 ),thenP(A | k0                                 |            |            | 1              | 2 ),andLemma9impliesthat |     |
|                |                  |     |             | (α)φ(αqk0)                         | −1φ(z)A    | (z),zqk    | )=0,           | ∀k≥0.                    |     |
|                |                  |     | P(A k0      |                                    |            | k          |                |                          |     |
| Fork≥k         | ,replacingkbyk−k |     |             | inthepreviousequality,weobtainthat |            |            |                |                          |     |
|                | 0                |     |             | 0                                  |            |            |                |                          |     |
|                |                  |     |             | (α)φ(αqk0)                         |            | −1φ(z)A    | (z),zqk−k0)=0. |                          |     |
P(A
|     |     |     |     | k0  |     | k−k0 |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
(z),zqk−k0)=0.
By(10),wethushaveP(Θ
k

|     |     |     |     | BorisAdamczewskiandColinFaverjon |     |     |     |     |     | 1019 |
| --- | --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- | ---- |
LetpbeasinthelemmaandletusconsiderthethreeQ-linearmaps:
|     |     |     |     | (cid:40)(cid:161)I⊥ |                 | (cid:162)δ +1 |     |     |     |     |
| --- | --- | --- | --- | ------------------- | --------------- | ------------- | --- | --- | --- | --- |
|     |     |     |     |                     | (δ              | ,δ 1          |     |     |     |     |
|     |     |     |     |                     | 1               | 2 )           |     |     |     |     |
|     |     |     |     |                     | (P (Y,z),...,Pδ | (Y,z))        |     |     |     |     |
0
1
↓
|     |     |     |     | (cid:40) Q[Y] | (cid:130)z(cid:131) |     |     |     |     |     |
| --- | --- | --- | --- | ------------- | ------------------- | --- | --- | --- | --- | --- |
2δ
1
|     |     |     |     | E(Y,z):=(cid:80)δ |     | (Y,z)F(Y,z)j |     |     |     |     |
| --- | --- | --- | --- | ----------------- | --- | ------------ | --- | --- | --- | --- |
1 P j
j=0
↓
(cid:40)
Q[Y,z]
2δ 1,p−1
E (Y,z)
p
↓
|     |     |     |     | (cid:40) Q[Y,z] |              | /J(2δ | ,p−1) |     |     |     |
| --- | --- | --- | --- | --------------- | ------------ | ----- | ----- | --- | --- | --- |
|     |     |     |     |                 | 2δ 1,p−1     |       | 1     |     |     |     |
|     |     |     |     |                 | (Y,z)modJ(2δ |       | ,p−1) |     |     |     |
|     |     |     |     | E p             |              |       | 1     |     |     |     |
Note that these maps are well-defined. By Lemma 4, the dimension of the Q-vector space
| I⊥ (δ ,δ |                   |     | c1(δ | 1)δ                  | ,assumingthatδ |                          |                             |     |     |      |
| -------- | ----------------- | --- | ---- | -------------------- | -------------- | ------------------------ | --------------------------- | --- | --- | ---- |
|          | )isatleastequalto |     |      |                      |                |                          | islargeenough.Itfollowsthat |     |     |      |
| 1 2      |                   |     |      | 2 2                  |                |                          | 2                           |     |     |      |
|          |                   |     |      | (cid:179)(cid:161)I⊥ |                | (cid:162)δ +1(cid:180) c | (δ )                        |     |     |      |
|          |                   |     | dim  |                      | (δ ,δ )        | 1 ≥                      | 1 1 (δ +1)δ                 | .   |     | (13) |
|          |                   |     |      | Q                    | 1 2            |                          | 1                           | 2   |     |      |
2
Foreverypairofnon-negativeintegers(u,v),set
|     |     |     |     | J(u,v):=Q[Y,z] |     |     | /J(u,v). |     |     |     |
| --- | --- | --- | --- | -------------- | --- | --- | -------- | --- | --- | --- |
u,v
| SinceJ(δ | ,δ )andI(δ |     | ,δ )havesamedimension,Lemma5impliesthat |     |     |     |     |     |     |     |
| -------- | ---------- | --- | --------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
|          | 1 2        |     | 1 2                                     |     |     |     |     |     |     |     |
,p−1)≤2m2
|         |                                       |     | dim | J(2δ |     | dim | J(δ ,p−1). |     |     |     |
| ------- | ------------------------------------- | --- | --- | ---- | --- | --- | ---------- | --- | --- | --- |
|         |                                       |     |     | Q    | 1   |     | Q 1        |     |     |     |
| Now,ifδ | issufficientlylarge,Lemma4ensuresthat |     |     |      |     |     |            |     |     |     |
2
|     |     |     |     | dim | J(δ | ,p−1)≤2c | (δ )p. |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | ------ | --- | --- | --- |
|     |     |     |     |     | Q 1 |          | 1 1    |     |     |     |
Ontheotherhand,thechoiceofpensuresthat
(δ
|     |     |     |     | 2m2(cid:161) | (δ        | (cid:162)< c 1 1 | ) (δ +1)δ |     |     |     |
| --- | --- | --- | --- | ------------ | --------- | ---------------- | --------- | --- | --- | --- |
|     |     |     |     |              | 2c 1 1 )p |                  | 1         | 2   |     |     |
2
and(13)impliesthat
|     |     | (cid:179)(cid:161)I⊥ |     | (cid:162)δ | +1(cid:180) | (cid:179) |          |       | (cid:180) |     |
| --- | --- | -------------------- | --- | ---------- | ----------- | --------- | -------- | ----- | --------- | --- |
|     |     |                      | (δ  | ,δ         | 1 >dim      | Q[Y,z]    | /J(2δ    | ,p−1) |           |     |
|     | dim | Q                    | 1   | 2 )        |             | Q         | 2δ 1,p−1 | 1     | .         |     |
HencetheQ-linearmapdefinedby
|     |     | (P (Y,z),...,Pδ |     |     | (Y,z))(cid:55)−→E | (Y,z) | modJ(2δ | ,p−1) |     |     |
| --- | --- | --------------- | --- | --- | ----------------- | ----- | ------- | ----- | --- | --- |
|     |     | 0               |     | 1   |                   | p     |         | 1     |     |     |
I ⊥ (δ ,δ
h a s a n o n -t r i v ia lke r ne l . We de d u c e th e e x i st en c e o f p o l y n om ials P 0 ,. . . , P δ in 1 2 ) ,n o t a l l
− 1
z e r o ,s u c h t h a t E ∈ J ( 2 δ ,p − 1 ) . By ( 12 ) , w e o b ta i n t h a t E (Θ (z ) ,z q k k 0 ) = 0 fo ra ll k ≥ k . T h i s
|     | p   |     | 1   |     |     |     | p k |     |     | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
□
endstheproof.
∈Q[Y](cid:130)z(cid:131)beaformalpowerseriessatisfyingthepropertiesofLemma14andletv
| LetE |     |     |     |     |     |     |     |     |     | 0 be |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
thesmallestindexsuchthatthepolynomialP isnon-zero.Thentheformalpowerseries
v0
|     |     |     | E(Y,z):= |     | (cid:88) (Y,z)F(Y,z)j−v0∈Q[Y](cid:130)z(cid:131) |     |     |     |     |     |
| --- | --- | --- | -------- | --- | ------------------------------------------------ | --- | --- | --- | --- | --- |
P j
j≥v0
istheauxiliaryfunctionthatwewerelookingfor.Notethatwehave
|     |     |     |     | E(Y,z)F(Y,z)v0=E(Y,z). |     |     |     |     |     | (14) |
| --- | --- | --- | --- | ---------------------- | --- | --- | --- | --- | --- | ---- |

1020 BorisAdamczewskiandColinFaverjon
Warning. The function E(Θ (z),zqk−k0) can be thought of as a simultaneous Padé approx-
k
imant of type I for the first δ th powers of F(Θ (z),zqk−k0). However, we have to be care-
1 k
ful: F(Θ (z),zqk−k0) it is not necessarily a power series in z. It is a linear combination of
k
f (zqk−k0),...,f (zqk−k0) whose coefficients are only known to be algebraic over Q(z). We only
1 m
knowthatF(Θ (z),zqk−k0)isanalyticinsomeneighborhoodofthepointξ.
k
Step(UB). Theaimofthisstepistoprovethatthereexistsarealnumberc >0suchthat
2
|E(A (α),αqk )|≤e −c2qkδ 1 δ 2, ∀k≫δ ≫δ . (15)
k 2 1
AccordingtoRemark12,thefunctionsE(Θ (z),zqk−k0),F(Θ (z),z)v0,andE(Θ (z),zqk−k0)are
k k0 k
allanalyticonthediscD(ξ,r ).Hencetheyrespectivelyhavepowerseriesexpansionsoftheform
k
+∞
E(Θ
k
(z),zqk−k0)=: (cid:88) eλ,k (z−ξ) λ , eλ,k ∈C, (16)
λ=0
+∞
F(Θ
k0
(z),z)v0=: (cid:88) aλ(z−ξ) λ , aλ ∈C, (17)
λ=0
+∞
E(Θ k (z),zqk−k0)=: (cid:88)ϵ λ,k (z−ξ) λ , ϵ λ,k ∈C. (18)
λ=0
We need the following result whose proof is postponed after the end of the argument for
provingourmainupperbound(15).
Lemma15. LetpbedefinedasinLemma14.Thereexistsarealnumberγ>0thatdoesnotdepend
ontheintegersδ ,δ ,λ,andk,andsuchthat
1 2
|ϵ
λ,k
|≤e −γqkp, ∀k≫δ
2
≫δ
1
,λ.
Using(7),wegetthat
F(Θ
(z),zqk−k0)=F(Θ
(z),z), ∀k≥k .
k k0 0
By(14),wethushave
E(Θ (z),zqk−k0)F(Θ (z),z)v0=E(Θ (z),zqk−k0), (19)
k k0 k
for all k ≥ k and all z ∈ D(ξ,r ). We use now our assumption that F(Θ (z),z) is non-zero
0 k k0
(see(11)).Therethusexistsatleastonenon-zerocoefficientaλin(17).Letusconsidertheleast
integerλ
0
suchthataλ
0
̸=0.Identifyingthecoefficientsof(z−ξ) λ 0inthepowerseriesexpansion
ofbothsidesof(19)withthehelpof(16),(17),and(18),weobtainthat
e 0,k aλ 0 =ϵ λ 0,k , ∀k≥k 0 . (20)
SinceΘ
k
(ξ)=A
k
(α)(see(10))andaλ
0
dependsonlyonδ
1
butnotonk,weinferfromLemma15,
Equality(20),andthedefinitionofp (seeLemma14),theexistenceofarealnumberc >0that
2
doesnotdependonδ ,δ ,andk,suchthat
1 2
(cid:175) (cid:175)E(A (α),αqk ) (cid:175) (cid:175)= (cid:175) (cid:175)E(Θ (ξ),ξqk−k0) (cid:175) (cid:175)
(cid:175) k (cid:175) (cid:175) k (cid:175)
=|e |
0,k
=|ϵ
λ 0,k
|/|aλ
0
|
≤e −c2qkδ 1 δ 2, ∀k≫δ ≫δ .
2 1
Thisprovestheupperbound(15),aswanted.
Now,itremainstoproveLemma15.

|                 |     | BorisAdamczewskiandColinFaverjon |     |                |     |     |     | 1021 |
| --------------- | --- | -------------------------------- | --- | -------------- | --- | --- | --- | ---- |
| ProofofLemma15. | Set |                                  |     |                |     |     |     |      |
|                 |     | G(Y,z):=E(Y,z)−E                 |     | (Y,z)∈Q{z}[Y], |     |     |     |      |
p
wherepisdefinedasinLemma14.ByLemma14,wehave
|          |     | (z),zqk−k0)=E(Θ |     | (z),zqk−k0), |     |      |              |      |
| -------- | --- | --------------- | --- | ------------ | --- | ---- | ------------ | ---- |
|          | G(Θ |                 |     |              |     | ∀k≥k | .            | (21) |
|          |     | k               |     | k            |     |      | 0            |      |
| ν ,...,ν |     |                 |     | m×m          |     |      | coefficients |      |
Let 1 s denote an enumeration of all the matrices with in the set
{0,1,...,2δ }.Thereexistsauniquedecompositionoftheform
1
∞
(cid:88) s (cid:88)
|     |     | G(Y,z)=: |     | gλ,i | z λ Y | ν i, |     |     |
| --- | --- | -------- | --- | ---- | ----- | ---- | --- | --- |
i=1λ=p
∈Q.Foreveryi,1≤i≤s,wedefinetheformalpowerseries
wheregλ,i
∞
|     |     |     | (cid:88) | λ∈Q(cid:130)z(cid:131). |     |     |     |     |
| --- | --- | --- | -------- | ----------------------- | --- | --- | --- | --- |
|     |     | G   | (z):=    | gλ,i z                  |     |     |     |     |
i
λ=p
BydefinitionofF(Y,z),theseseriesbelongtoQ[z,f(z)].Inparticular,theyareanalyticonsome
| discD(0,r)withr >r |     |     |     |     |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- | --- | --- |
1 (wherer 1 isdefinedatthebeginningofSection2.3.2).FromtheCauchy–
Hadamardinequality,thereexistsapositiverealnumberγ (δ ,δ )suchthat
|     |     |           |       |          | 1     | 1 2 |     |      |
| --- | --- | --------- | ----- | -------- | ----- | --- | --- | ---- |
|     |     | |gλ,i |≤γ | (δ ,δ | −λ       | ∀λ≥0. |     |     |      |
|     |     |           | 1 1   | 2 )r 1 , |       |     |     | (22) |
(zqk−k0)canthusbewrittenas
| Foreveryk≥k ,G |     |     |     |     |     |     |     |     |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
0 i
∞
|     |     | (zqk−k0)=: |     | (cid:88) |        | λ   |     |      |
| --- | --- | ---------- | --- | -------- | ------ | --- | --- | ---- |
|     |     | G i        |     |          | gλ,i,k | z , |     | (23) |
λ=qk−k0p
withgλ,i,k ∈Q.Furthermore,thispowerseriesisabsolutelyconvergentonthediscD(0,r ).Since
1
≤1,wededucefrom(22)that
r 1
−λqk0−k
|     |     | |gλ,i,k |≤γ | (δ ,δ )r |     | ≤γ (δ | ,δ )r | −λ , | (24) |
| --- | --- | ----------- | -------- | --- | ----- | ----- | ---- | ---- |
|     |     |             | 1 1 2    | 1   | 1     | 1 2   | 1    |      |
(zqk−k0),1≤i≤s,k≥k
forallλ≥0,i∈{1,...,s},andk≥k .Ontheotherhand,everyfunctionG ,
|     |     | 0   |     |     |     |     | i   | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
isanalyticonthediscD(ξ,r
k ).Thus,wecanwrite
∞
|     |     | (zqk−k0)=: |     | (cid:88) | (z−ξ) | λ   |     |      |
| --- | --- | ---------- | --- | -------- | ----- | --- | --- | ---- |
|     |     | G          |     | hλ,i,k   |       | ,   |     | (25) |
i
λ=0
wherehλ,i,k ∈C.SincebyassumptionD(ξ,r )⊂D(0,r ),thetwopowerseriesexpansions(23)
|     |     |     |     | k   | 1   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
and(25)matchonD(ξ,r
).Usingtheequality
k
|     |     |     |     | γ (cid:195) | (cid:33) |     |     |     |
| --- | --- | --- | --- | ----------- | -------- | --- | --- | --- |
γ
|     |     | γ=((z−ξ)+ξ) | γ=  | (cid:88) | ξγ−λ | (z−ξ) | λ   |      |
| --- | --- | ----------- | --- | -------- | ---- | ----- | --- | ---- |
|     |     | z           |     |          |      |       |     | (26) |
λ
λ=0
| andidentifying,foreveryλ≥0,thecoefficientsof(z−ξ) |     |     |     |     | λ   |     |     |     |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
in(23)and(25),wededucethat
|     |     |     |     | (cid:195) (cid:33) |     |     |     |     |
| --- | --- | --- | --- | ------------------ | --- | --- | --- | --- |
(cid:88) γ
|     |     | hλ,i,k | =   |     | gγ,i,k ξγ−λ | .   |     | (27) |
| --- | --- | ------ | --- | --- | ----------- | --- | --- | ---- |
λ
γ≥qk−k0p
γ≥λ
Forγ≥λ,onehas
|     |     |     | (cid:195) γ (cid:33) | γ!  |     |     |     |     |
| --- | --- | --- | -------------------- | --- | --- | --- | --- | --- |
≤γλ
|                             |     |     | =          |     | .                           |     |            | (28) |
| --------------------------- | --- | --- | ---------- | --- | --------------------------- | --- | ---------- | ---- |
|                             |     |     | λ (γ−λ)!λ! |     |                             |     |            |      |
| Givenλ≥0,wehavethatλ<qk−k0p |     |     |            |     | islargeenough,andsince|ξ|<r |     |            |      |
|                             |     |     | assoonask  |     |                             |     | 1 ,weinfer |      |
from(24),(27)and(28)theexistenceofarealnumberγ >0thatdoesnotdependonδ ,δ ,λ,
|     |     |     |     |     | 2   |     |     | 1 2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
andk,suchthat
|     |     |             | −γ 2qkp, |      |     |        |     |      |
| --- | --- | ----------- | -------- | ---- | --- | ------ | --- | ---- |
|     |     | |hλ,i,k |≤e |          | ∀k≫δ |     | ,δ ,λ. |     | (29) |
|     |     |             |          |      |     | 1 2    |     |      |

| 1022 |     |     |     | BorisAdamczewskiandColinFaverjon |     |     |     |     |     |     |     |
| ---- | --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
Now,weproceedtoboundtheabsolutevalueofthecoefficientsofthepowerseriesexpansion
ν
inz−ξofΘ (z) i,1≤i≤s.GivenapowerseriesQ(z)∈Q{z}andk≥0,wewrite
k
∞
|     |     |     |     | Q(zqk−k0)=: |     | (cid:88) | (z−ξ) | λ   |     |     |     |
| --- | --- | --- | --- | ----------- | --- | -------- | ----- | --- | --- | --- | --- |
|     |     |     |     |             |     |          | qλ,k  | .   |     |     |     |
λ=0
ξqk−k0
For all k large enough, belongs to the domain of analyticity of Q(z). Using again (26)
and(28)weobtainthat,foreveryλ≥0,|qλ,k |=O(1)asktendstoinfinity,wheretheunderlying
constant in the O notation depends both on Q(z) and λ. Fix some λ ≥ 0. Let v ≥ 0 be an
integersuchthattheentriesofzvA(z)havenopolesat0.TheentriesofzvA(z)areconvergent
powerseriesat0,andthepointsξqk−k0
|     |     |     |     |     | belongtotheirdomainofanalyticityfork |     |     |     |     | largeenough. |     |
| --- | --- | --- | --- | --- | ------------------------------------ | --- | --- | --- | --- | ------------ | --- |
Then,thecoefficientsof(z−ξ) λ inthepowerseriesexpansioninz−ξofeachoftheentriesof
zvqk−k0A(zqk−k0)belongtoO(1)asktendstoinfinity.Using(26),wewrite
|     |         |     |           |    |          |                  |          |  −1    |     |     |     |
| --- | ------- | --- | --------- | --- | -------- | ---------------- | -------- | ------- | --- | --- | --- |
|     |         |     |           |     | vq k−k0  | (cid:195) vqk−k0 | (cid:33) |         |     |     |     |
|     | −vqk−k0 |     | =ξ−vqk−k0 |     | (cid:88) |                  | ξ−λ      | λ       |     |     |     |
|     | z       |     |           | 1+ |          |                  |          | (z−ξ)  |     |     |     |
λ
λ=1
=ξ−vqk−k0
|     |     |     |           | ∞ (cid:195) |     | λ        |          | (cid:195) vqk−k0 | (cid:33) (cid:33) |     |     |
| --- | --- | --- | --------- | ----------- | --- | -------- | -------- | ---------------- | ----------------- | --- | --- |
|     |     |     | +(cid:88) | ξ−vqk−k0    |     | (cid:88) | (cid:88) | (cid:89) t       |                   |     |     |
|     |     |     |           |             |     |          |          |                  | ξ−λ i (z−ξ)       | λ   |     |
λ
|     |     |     |     | λ=1 |     | t=1λ | +···+λ =λi=1 | i   |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | ------------ | --- | --- | --- | --- |
|     |     |     |     |     |     | 1    | t            |     |     |     |     |
∞
|     |     |     | (cid:88) |       | λ   |     |     |     |     |     |     |
| --- | --- | --- | -------- | ----- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | =: rλ,k  | (z−ξ) | .   |     |     |     |     |     |     |
λ=0
Using(28),wededucetheexistenceofarealnumberγ >0whichdoesnotdependonkandsuch
3
| |rλ,k |=O(e |     | γ 3qk |     |     |     |     |     |     |     | coefficient |     |
| ----------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- |
that ) as k tends to infinity. It follows that the absolute value of the
A(zqk−k0),belongsto
of(z−ξ) λ ,inthepowerseriesexpansioninz−ξofeachoftheentriesof
O(e γ 3qk )asktendstoinfinity,wheretheunderlyingconstantintheOnotationdependsonλbut
notonδ ,δ ,andk.
1 2
ByRemark12,themonomialΘ ν isanalyticonD(ξ,r )foreveryi,1≤i ≤s,andevery
|     |     |     |     | k   | (z) i |     |     | k   |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
k≥k .Thus,wecanwrite
0
+∞
|     |     |     |     | Θ   | ν     | =: (cid:88)θ | (z−ξ) | λ   |     |     |      |
| --- | --- | --- | --- | --- | ----- | ------------ | ----- | --- | --- | --- | ---- |
|     |     |     |     |     | (z) i |              | λ,i,k | ,   |     |     | (30) |
k
λ=0
whereθ ∈C.Usingtherecurrencerelation
λ,i,k
(z)A(zqk−k0),
|     |     |     |     | Θ   | (z)=Θ |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | k+1   | k   |     |     |     |     |     |
we obtain the existence of a real number γ (λ)>0 that does not depend on i, δ , δ , and k,
|     |     |     |     |     |     | 4   |     |     |     | 1 2 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
suchthattheabsolutevalueofthecoefficientof(z−ξ) λ ineachoftheentriesofΘ
k (z)isatmost
γ 4(λ)qk
e .Since|ν |≤2m2δ foreachi,thereexistsarealnumberγ (λ)>0thatdoesnotdepend
|     |     | i   | 1   |     |     |     |     |     | 5   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
oni,δ ,δ
1 2 ,andk,suchthat
|     |     |     | |θ    | |<e γ | 5(λ)δ 1qk | ,   | ∀i,1≤i≤s,∀k≥k |     | .   |     | (31) |
| --- | --- | --- | ----- | ----- | --------- | --- | ------------- | --- | --- | --- | ---- |
|     |     |     | λ,i,k |       |           |     |               |     | 0   |     |      |
From(18),(21),(25),and(30),wededucethat
|     |     | s        | (cid:195)+∞ |       | (cid:33)(cid:195)+∞ |           |       | (cid:33) +∞ |             |     |      |
| --- | --- | -------- | ----------- | ----- | ------------------- | --------- | ----- | ----------- | ----------- | --- | ---- |
|     |     | (cid:88) | (cid:88)    |       | λ                   | (cid:88)θ |       | λ (cid:88)ϵ | λ           |     |      |
|     |     |          | hλ,i,k      | (z−ξ) |                     | λ,i,k     | (z−ξ) | =           | λ,k (z−ξ) . |     | (32) |
|     |     | i=1      | λ=0         |       |                     | λ=0       |       | λ=0         |             |     |      |
Finally,identifyingthecoefficentsof(z−ξ) λ inbothsidesof(32),wehave
|     |     |     |     |     |           | s λ      |         |     |     |     |     |
| --- | --- | --- | --- | --- | --------- | -------- | ------- | --- | --- | --- | --- |
|     |     |     |     | ϵ   | =(cid:88) | (cid:88) | θ       |     |     |     |     |
|     |     |     |     |     | λ,k       | hγ,i,k   | λ−γ,i,k | .   |     |     |     |
i=1γ=0

|                          |     |       |     | BorisAdamczewskiandColinFaverjon                         |                     |     |      |     |     |     | 1023 |
| ------------------------ | --- | ----- | --- | -------------------------------------------------------- | ------------------- | --- | ---- | --- | --- | --- | ---- |
| Notethatp≫δ              |     | whenδ | ≫δ  |                                                          |                     |     |      |     |     |     |      |
|                          |     | 1     | 2   | 1 .Inequalities(29)and(31)implytheexistenceofarealnumber |                     |     |      |     |     |     |      |
| γ >0thatdoesnotdependonδ |     |       |     | ,δ                                                       | ,λ,andk,andsuchthat |     |      |     |     |     |      |
| 6                        |     |       |     | 1                                                        | 2                   |     |      |     |     |     |      |
|                          |     |       |     | |ϵ |≤e                                                   | −γ 6qkp,            |     | ∀k≫δ | ≫δ  | ,λ. |     |      |
λ,k
|             |     |                    |     |     |     |     |     | 2   | 1   |     |     |
| ----------- | --- | ------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Settingγ:=γ |     | ,thisendstheproof. |     |     |     |     |     |     |     |     | □   |
6
| Step(NV). |     | Letusfirstrecallthatby(8)wehave |     |     |         |      |       |     |     |     |     |
| --------- | --- | ------------------------------- | --- | --- | ------- | ---- | ----- | --- | --- | --- | --- |
|           |     |                                 |     |     | (α),αqk | )=0, | ∀k≥0. |     |     |     |     |
|           |     |                                 |     | F(A | k       |      |       |     |     |     |     |
Byconstructionofourauxiliaryfunction,wededucethat
|     |     |     |     | E(A | (α),αqk | )=P | (α),αqk |     |     |     |     |
| --- | --- | --- | --- | --- | ------- | --- | ------- | --- | --- | --- | --- |
|     |     |     |     |     | k       |     | v0 (A k |     | ).  |     |     |
Furthermore,sincethisconstructionensuresthatP ∉I,thereexistsaninfinitesetofpositive
v0
| integersE | suchthat |     |     |     |     |     |     |     |     |     |     |
| --------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(α),αqk
|                                            |     |     |     | P   | (A  | )̸=0, |            | ∀k∈E. |     |     |     |
| ------------------------------------------ | --- | --- | --- | --- | --- | ----- | ---------- | ----- | --- | --- | --- |
|                                            |     |     |     | v0  | k   |       |            |       |     |     |     |
| Withoutanylossofgenerality,weassumethatk≥k |     |     |     |     |     |       | forallk∈E. |       |     |     |     |
0
Givenanalgebraicnumberβ,weleth(β)denotetheabsolutelogarithmicWeilheight
Step(LB).
ofβ(see[26,Chapter3]foradefinition).Inordertoproveourlowerbound,weonlyneedthe
followingbasicpropertiesoftheWeilheight.TheuseofthelogarithmicWeilheightsimplifies
somecomputationsbutanyotherstandardnotionofheightwouldalsodothejob.Giventwo
algebraicnumbersβandγ,onehas(see[26,Property3.3]):
h(β+γ)≤h(β)+h(γ)+log2
|     |     |     |     | h(βγ)≤h(β)+h(γ) |     |     |     |     |     |     | (33) |
| --- | --- | --- | --- | --------------- | --- | --- | --- | --- | --- | --- | ---- |
h(βn)=|n|h(β),
β̸=0,n∈Z.
LetP:=(cid:80) Xk∈Q[X ],andβ ,...,β ∈Q,wededucefrom[26,Lemma3.7]that
|     | k∈K | a k          | 1 ,...,X    | n   |           | 1             | n   |      |          |          |      |
| --- | --- | ------------ | ----------- | --- | --------- | ------------- | --- | ---- | -------- | -------- | ---- |
|     |     |              |             | n   |           |               | n   |      |          |          |      |
|     |     | h(P(β ,...,β | ))≤(cid:88) |     | log(1+deg | (P))+(cid:88) |     |      | P)h(β )+ | (cid:88) |      |
|     |     |              |             |     |           |               |     | (deg |          | h(a ).   | (34) |
|     |     | 1            | n           |     |           | Xi            |     | Xi   | i        | k        |      |
|     |     |              |             | i=1 |           |               | i=1 |      |          | k∈K      |      |
Givenanumberfieldk,wehavethefundamentalLiouvilleinequality(see[26,p.82]):
|     |     |     |     | log|β|≥−[k:Q]h(β), |     |     | ∀β̸=0∈k. |     |     |     |     |
| --- | --- | --- | --- | ------------------ | --- | --- | -------- | --- | --- | --- | --- |
(35)
Wearegoingtouse(35)tofindalowerboundfor|E(A (α),αqk )|.Asimplecomputationby
k
|              |     |                                 |     |     |     |     |     | (α)isatmostγqk |     | forsomeγ>0that |     |
| ------------ | --- | ------------------------------- | --- | --- | --- | --- | --- | -------------- | --- | -------------- | --- |
| inductiononk |     | showsthattheheightofeachentryof |     |     |     |     | A   | k              |     |                |     |
doesnotdependonk(see[4,SectionA.2]formoredetails).ThepolynomialP (Y,z)hasdegree
v0
| atmostδ |     |                     |     |     | anddegreeatmostδ |     |     |      | z.Furthermore,itscoefficients |     |     |
| ------- | --- | ------------------- | --- | --- | ---------------- | --- | --- | ---- | ----------------------------- | --- | --- |
|         | 1   | ineachindeterminate |     |     | y i,j            |     |     | 2 in |                               |     |     |
are algebraic numbers which only depend on the parameters δ and δ . Using (33) and (34),
|     |     |     |     |     |     |     |     |         | 1   | 2    |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | ---- | --- |
|     |     |     |     |     |     |     |     | (α),αqk |     | cqkδ |     |
we obtain that the height of the algebraic number P v0 (A k ) is at most 2 for some
constantcthatdoesnotdependonδ ,δ ,andk,assumingthatk≫δ ≥δ .Sincethesealgebraic
|     |     |     |     |     | 1 2 |     |     |     | 2   | 1   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
numbersbelongtoafixednumberfield,Liouville’sinequalityensurestheexistenceofc >0that
3
| doesnotdependonδ |     |     | ,δ                    |     |     |     |     |     |     |     |     |
| ---------------- | --- | --- | --------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
|                  |     |     | 1 2 ,andk,andsuchthat |     |     |     |     |     |     |     |     |
|E(A (α),αqk )|=|P (A (α),αqk )|≥e −c3qkδ 2, ∀k∈E, k≫δ ≥δ . (36)
|     |     | k   |     | v0  | k   |     |     |     |     | 2 1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Wearenowreadytoendtheproofofourkeylemma.
| ProofofLemma13. |     |        | ByInequalities(15)and(36),weobtainthat |         |      |        |      |       |     |      |     |
| --------------- | --- | ------ | -------------------------------------- | ------- | ---- | ------ | ---- | ----- | --- | ---- | --- |
|                 |     | −c3qkδ |                                        | (α),αqk |      | −c2qkδ | δ    |       |     |      |     |
|                 |     | e      | 2≤|E(A                                 |         | )|≤e |        | 1 2, | ∀k∈E, | k≫δ | ≫δ . |     |
|                 |     |        |                                        | k       |      |        |      |       |     | 2 1  |     |
Wededucethat
|     |     |     |     |     |     | c ≥c | δ . |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | 3    | 2 1 |     |     |     |     |

| 1024 |     | BorisAdamczewskiandColinFaverjon |     |     |     |
| ---- | --- | -------------------------------- | --- | --- | --- |
arepositivenumberswhichdonotdependonδ
| Sincec 2  | andc 3         |     |     | 1 ,thisprovidesacontradiction, |     |
| --------- | -------------- | --- | --- | ------------------------------ | --- |
| assoonasδ | islargeenough. |     |     |                                | □   |
1
2.4. EndoftheproofofTheorem3
Theentriesofφ(z)beingalgebraicoverQ(z),theygenerateafiniteextensionofQ(z).Letk⊂A
denotethisextensionandletγ≥1bethedegreeofk.WerecallthatAisthealgebraicclosure
of Q(z) in the field of Puiseux series. Choosing a primitive element ϕ(z) in k, we obtain a
decompositionoftheform
γ−1
|     |     | φ(z)=: | (cid:88)φ (z)ϕ(z)j, |     |     |
| --- | --- | ------ | ------------------- | --- | --- |
(37)
j
j=0
wherethematricesφ (z),0≤j≤γ−1,havecoefficientsinQ(z).Letd(z)∈Q[z]denoteacommon
j
denominatoroftheentriesofthematricesφ (z).Withoutanylossofgenerality,wecanassume
j
hasbeenchosenlargeenoughsothatϕ(z)isanalyticatξ=αqk0
| thatin(9)theintegerk |     |     |     |     | and |
| -------------------- | --- | --- | --- | --- | --- |
0
d(αqk0)̸=0.Letq(z)denotetheleastcommonmultipleofthedenominatorsoftheentriesofthe
−1(z).SinceαisassumedtoberegularwithrespecttotheMahlersystem(1),wehave
matrix A
k
| thatq(α) | ̸=0 0. |     |     |     |     |
| -------- | ------ | --- | --- | --- | --- |
zqk0
By Lemma 13, we know that F(Θ (z),z) = 0, and substituting for z, we obtain that
k0
F(Θ (zqk0),zqk0)=0.ThefunctionF(Y,z)beinglinearinY,wededucethat
k0
|     |     | (cid:195) |     | (cid:33) |     |
| --- | --- | --------- | --- | -------- | --- |
d(zqk0)q(z)
|     |     |     | Θ (zqk0),zqk0 | =0. |     |
| --- | --- | --- | ------------- | --- | --- |
F
|          |          | d(αqk0)q(α)     | k0                       |          |     |
| -------- | -------- | --------------- | ------------------------ | -------- | --- |
| WritingΘ | (zqk0)=Θ | (zqk0)A (z) −1A | (z)andusing(7),wegetthat |          |     |
|          | k0 k0    | k0 k0           |                          |          |     |
|          |          | (cid:195)       |                          | (cid:33) |     |
d(zqk0)q(z)
|     |     |     | Θ (zqk0)A | −1,z =0. |      |
| --- | --- | --- | --------- | -------- | ---- |
|     |     | F   | k0 k0 (z) |          | (38) |
d(αqk0)q(α)
| Now,letusconsiderthelinearforminX |     |     | ,...,X definedby: |     |     |
| --------------------------------- | --- | --- | ----------------- | --- | --- |
1 n
|     |     | (cid:195) d(zqk0)q(z) |           | (cid:33)  |     |
| --- | --- | --------------------- | --------- | --------- | --- |
|     |     | Q(z,X):=τ             | Θ (zqk0)A | (z) −1 X. |     |
|     |     |                       | k0        | k0        |     |
d(αqk0)q(α)
inQ(z,X)belongstoQ[z,ϕ(zqk0)].Sinceϕ(zqk0)isanalyticat
| Thus,thecoefficientofeach |     | X   |     |     |     |
| ------------------------- | --- | --- | --- | --- | --- |
i
α,thecoefficientsofQ(z,X)areanalyticatα.Moreover,sinceΘ (αqk0)=Θ (ξ)= (α),we
|     |     |     |     | k0 k0 A k0 |     |
| --- | --- | --- | --- | ---------- | --- |
deducethat
Q(α,X)=τX =L(X).
Finally,itfollowsfrom(38)that
Q(z,f(z))=0.
(α),...,f (α)
Thereisonlyonepointlefttoaddress:wehaveliftedthelinearrelationbetween f
1 m
intoalinearrelationbetweenf (z),...,f (z),butthisrelationisoverQ[z,ϕ(zqk0)].Sincethefield
|     |     | 1 m |     |     |     |
| --- | --- | --- | --- | --- | --- |
Q(z,f(z))isaregularextensionofQ(z)(see[1,Lemme3.2]),wehavethatQ(z)(f(z))andAare
linearlydisjointoverQ(z)(see[14,ChapterVIII]).Letδdenotethedegreeofϕ(zqk0)overQ(z),so
thatthefunctionsϕ(zqk0)j,0≤j≤δ−1,arelinearlyindependentoverQ(z).SinceQ(z)(f(z))and
A are linearly disjoint over Q(z), these functions remain linearly independent over Q(z)(f(z)).
Thus,splittingthelinearformQas
δ−1
(cid:88)
|     |     | Q=: | Q (z,X)ϕ(zqk0)j, |     |     |
| --- | --- | --- | ---------------- | --- | --- |
j
j=0

BorisAdamczewskiandColinFaverjon 1025
(z,X)∈Q[z,X]arelinearforms,wededucethat
whereQ j
|     |     | Q (z,f(z))=0, | ∀j,0≤j≤δ−1. |     |
| --- | --- | ------------- | ----------- | --- |
j
Finally,setting
δ−1
|     |          | (cid:88) | (z,X)ϕ(αqk0)j |          |
| --- | -------- | -------- | ------------- | -------- |
|     | L(z,X):= | Q        |               | ∈Q[z,X], |
j
j=0
weobtainthatL(z,f(z))=0andL(α,X)=L(X),aswanted.ThisendstheproofofTheorem3. □
3. Fromlineartoalgebraicrelations
In this section, we deduce Theorem 2 from Theorem 3. The key observation is that, given
M q -functions f 1 (z),...,f m (z) related by a Mahler system, the monomials of a given degree in
f (z),...,f (z)arealsorelatedbyaMahlersystemwithnoadditionalsingularities.
1 m
=
Let us first recall some notation. Let A (a i,j ) and B be matrices with entries in a given
commutativering,withdimension,respectively,(m,n)and(p,q).TheKroneckerproductof A
andBisthematrixA⊗B,ofsize(mp,nq)withblockdecomposition
|     |     |        |  ···   |        |
| --- | --- | ------ | ------- | ------- |
|     |     |        | a 1,1 B | a 1,n B |
|     |     |        | . ...   | .       |
|     |     | A⊗B:= | .       | .  .   |
|     |     |        |  .     | .      |
|     |     |        | a B ··· | a B     |
m,1 m,n
Ifd≥1isaninteger,wealsoset
⊗d:=A⊗···⊗A.
A
(cid:124) (cid:123)(cid:122) (cid:125)
dtimes
WewilluseonlybasicfactsabouttheKroneckerproductthatcanbefoundin[12]andarealso
reprovedin[4,SectionA.3].
andλ ,...,λ
ProofofTheorem2. Letd denotethetotaldegreeofP 1 t beanenumerationofthe
set{λ∈(Z ≥0 )m :|λ|=d}.Then,wehave
t
|     |     | P=: | (cid:88) λ |     |
| --- | --- | --- | ---------- | --- |
p j X j,
j=1
⊤ ⊗d
wherep ∈QandX :=(X ,...,X ).Setf(z):=(f (z),...,f (z)) .Theentriesofthevectorf(z)
| j   | 1   | m   | 1   | m   |
| --- | --- | --- | --- | --- |
arepreciselythemonomialsofdegreed in f (z),...,f (z),withsomeofthemappearingseveral
1 m
⊗2).Using[12,Lemma4.2.10]and
| times(forexample,theproductf |     | (z)f (z)appearstwiceinf(z) |     |     |
| ---------------------------- | --- | -------------------------- | --- | --- |
|                              |     | 1 2                        |     |     |
astraightforwardinductionond,weobtainthat
|     |     | ⊗d=A(z) | ⊗df(zq) | ⊗d. |
| --- | --- | ------- | ------- | --- |
f(z) (39)
Since α is a regular point with respect to the system (1) the matrix A(z) is well-defined and
αqk ⊗d
invertible at for all integers k ≥0. The entries of the matrix A(z) being products of the
entriesofA(z),thematrixA(z) ⊗d iswell-definedatαqk forallintegersk≥0.Furthermore,since
detA(αqk )̸=0wehavedetA(αqk ⊗d̸=0(see[12,Corollary4.2.11]),forallintegersk≥0.Henceα
)
isaregularpointwithrespecttothesystem(39).
| j,1≤j ≤t,letI |     | ⊂{1,...,md}denotethesetofintegersi |     |     |
| ------------- | --- | ---------------------------------- | --- | --- |
Foreach forwhichtheithentryof
j
X ⊗d isX λ j.Foreach j,wepickanintegeri inI .LetY ,...,Y beafamilyofindeterminates
|     |     |     | j j | 1 md |
| --- | --- | --- | --- | ---- |
andletusconsiderthelinearformLdefinedby
):=(cid:88) t
|     |     | L(Y ,...,Y |     | p Y . |
| --- | --- | ---------- | --- | ----- |
|     |     | 1          | md  | j ij  |
j=1

| 1026 |     |     |     | BorisAdamczewskiandColinFaverjon |     |                    |     |     |      |     |     |
| ---- | --- | --- | --- | -------------------------------- | --- | ------------------ | --- | --- | ---- | --- | --- |
|      |     |     |     |                                  |     | ⊗d.Byconstructiong |     |     | (z)= | λ   | ∈I  |
Wealsoletg 1 ,...,g denotetheentriesof f(z) i f(z) j wheni j .
md
Thus,
t
|     |     | (α),...,g |     | (α))=(cid:88) |     | (α)=P(f  |     | (α),...,f | (α))=0. |     |     |
| --- | --- | --------- | --- | ------------- | --- | -------- | --- | --------- | ------- | --- | --- |
|     |     | L(g 1     |     | md            |     | p j g ij |     | 1         | m       |     |     |
j=1
ByTheorem3,thereexistsL∈Q[z,Y ,...,Y ]linearinY ,...,Y ,suchthat
|     |       |             |     | 1      | md  |       | 1        | md    |          |       |     |
| --- | ----- | ----------- | --- | ------ | --- | ----- | -------- | ----- | -------- | ----- | --- |
|     |       |             |     | (z))=0 |     | L(α,Y |          | )=L(Y |          |       |     |
|     | L(z,g | 1 (z),...,g | md  |        | and |       | 1 ,...,Y | md    | 1 ,...,Y | md ). |     |
(cid:80)md
| WriteL=: | l (z)Y | ,wherel |     | (z),...,l | (z)∈Q[z].Wededucethat |           |          |     |     |     |     |
| -------- | ------ | ------- | --- | --------- | --------------------- | --------- | -------- | --- | --- | --- | --- |
|          | i=1 i  | i       | 0   |           | md                    |           |          |     |     |     |     |
|          |        |         |     | (cid:40)  | ifi=i                 |           | j,1≤j≤t, |     |     |     |     |
|          |        |         |     | p         | j                     | j forsome |          |     |     |     |     |
l (α)=
i
|     |     |     |     | 0   | otherwise. |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
Now,set
|     |     |     |       |        |     | t           | (cid:195) | (cid:33) |     |     |     |
| --- | --- | --- | ----- | ------ | --- | ----------- | --------- | -------- | --- | --- | --- |
|     |     |     |       |        |     | ):=(cid:88) | (cid:88)  | λ        |     |     |     |
|     |     |     | P(z,X | ,...,X |     |             | l (z)     | X        | j.  |     |     |
|     |     |     |       | 1      | m   |             | i         |          |     |     |     |
|     |     |     |       |        |     | j=1         | i∈I       |          |     |     |     |
j
Ontheonehand,wehave
|     |     |     |     |     |     |     | (cid:195) | (cid:33) |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | -------- | --- | --- | --- |
t
|     |     |     |       |           | (z))=(cid:88) |     | (cid:88) |      | λ   |     |     |
| --- | --- | --- | ----- | --------- | ------------- | --- | -------- | ---- | --- | --- | --- |
|     |     |     | P(z,f | (z),...,f |               |     | l (z)    | f(z) | j   |     |     |
|     |     |     | 1     |           | m             |     | i        |      |     |     |     |
j=1 i∈I
j
md
=(cid:88)
|     |     |     |     |     |     | l   | i (z)g i (z) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- | --- | --- |
i=1
|     |     |     |     |     |     | =L(z,g | (z),...,g | (z))=0, |     |     |     |
| --- | --- | --- | --- | --- | --- | ------ | --------- | ------- | --- | --- | --- |
|     |     |     |     |     |     |        | 1         | md      |     |     |     |
while,ontheotherhand,wehave
|     |     |     |                 | t (cid:195) |          | (cid:33) | t           |     |        |     |     |
| --- | --- | --- | --------------- | ----------- | -------- | -------- | ----------- | --- | ------ | --- | --- |
|     |     |     | P(α,X)=(cid:88) |             | (cid:88) |          | λ =(cid:88) | λ   |        |     |     |
|     |     |     |                 |             | l (α)    | X        | j p         | X j | =P(X). |     |     |
|     |     |     |                 |             | i        |          |             | j   |        |     |     |
|     |     |     |                 | j=1         | i∈I      |          | j=1         |     |        |     |     |
j
□
Thisendstheproof.
4. DeducingNishioka’stheoremfromtheliftingtheorem
Inthissection,weshowhowtodeduceNishioka’stheoremfromtheliftingtheorem.
| ProofofTheorem1. |     | Wefirstnotethattheinequality |     |           |             |     |      |              |      |     |     |
| ---------------- | --- | ---------------------------- | --- | --------- | ----------- | --- | ---- | ------------ | ---- | --- | --- |
|                  |     | tr.deg                       | (f  | (α),...,f | (α))≤tr.deg |     |      | (f (z),...,f | (z)) |     |     |
|                  |     |                              | Q   | 1         | m           |     | Q(z) | 1            | m    |     |     |
alwaysholds.Henceweonlyhavetoprovethat
|     | tα:=tr.deg |     |     | (α),...,f | (α))≥tr.deg |     |      |           | (z))=:t |     |      |
| --- | ---------- | --- | --- | --------- | ----------- | --- | ---- | --------- | ------- | --- | ---- |
|     |            |     | (f  |           |             |     | (f   | (z),...,f |         | .   | (40) |
|     |            |     | Q   | 1         | m           |     | Q(z) | 1         | m       | z   |      |
Letd≥0beaninteger.Weletϕ α(d)denotethedimensionoftheQ-vectorspacespannedbythe
monomialsofdegreeatmostdin f (α),...,f (α).Wealsoletϕ (d)denotethedimensionofthe
|     |     |     |     | 1   |     | m   |     | z   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Q(z)-vectorspacespannedbythemonomialsofdegreeatmostdinf (z),...,f (z).Notethatthe
|     |     |     |     |     |     |     |     |     | 1   | m   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(z)arerelatedbytheMahlersystemofsizem+1:
| functions1,f | 1 (z),...,f | m   |     |          |       |      |       |         |     |     |      |
| ------------ | ----------- | --- | --- | -------- | ----- | ---- | ----- | ------- | --- | --- | ---- |
|              |             |     |     |         |     |      |     |        |     |     |      |
|              |             |     |     | 1        |       | 1    |       | 1       |     |     |      |
|              |             |     |     |  f ( z) |      |      |  f   | ( zq)  |     |     |      |
|              |             |     |     |  1      |     |      |   1 |        |     |     |      |
|              |             |     |     |  .      |  =  |      |     | .      | .   |     | (41) |
|              |             |     |     |  .      |     | A(z) |     | .      |     |     |      |
|              |             |     |     |  .      |     |      |     | .      |     |     |      |
|              |             |     |     | f (z)    |       |      | f     | (zq)    |     |     |      |
|              |             |     |     | m        |       |      | m     |         |     |     |      |
Furthermore,thepointαremainsregularwithrespecttothisnewsystem.ApplyingTheorem2
to(41),weobtainthat
|     |     |     |     | ϕ α(d)≥ϕ |     | (d), | ∀d≥0. |     |     |     | (42) |
| --- | --- | --- | --- | -------- | --- | ---- | ----- | --- | --- | --- | ---- |
z

BorisAdamczewskiandColinFaverjon 1027
ByaresultofHilbert,ϕ α(d)andϕ
z
(d)arepolynomialsindofdegreerespectivelyequaltotαand
t whend≫1(see,forinstance,thediscussionaroundtheHilbert–Serretheoremin[27,p.232]).
z
Thus,thereexisttwopositiverealnumbersβandγsuchthat
ϕ α(d)≤βdtα and ϕ
z
(d)≥γdtz, ∀d≫1.
Using(42),wededuce(40)aswanted. □
Remark 16. In the proof of Theorem 1, we do not need the full strength of Hilbert’s result.
Suitable estimates for ϕ α(d) and ϕ
z
(d) can be easily achieved by elementary means (see [4,
SectionA.4]).
Remark 17. At the end of our proof of Theorem 2, we used the fact that the field extension
Q(z,f (z),...,f (z))isaregularextensionofQ(z).Westressthatthisargumentisnotneededto
1 m
deduceNishioka’stheorem.Indeed,withoutusingit,westillobtainthateveryQ-linearrelation
between f (α),...,f (α)canbeliftedintoalinearrelationoverthealgebraicclosureAofQ(z)
1 m
between f (z),...,f (z).Thenwecouldreproducethepreviousargument,justreplacingQ(z)by
1 m
A.Wewouldderivethemainresultsince
tr.deg
Q(z)
(f
1
(z),...,f
m
(z))=tr.degA(f
1
(z),...,f
m
(z)),
AbeingbydefinitionalgebraicoverQ(z).
References
[1] B.Adamczewski,C.Faverjon,“MéthodedeMahler:relationslinéaires,transcendanceetapplicationsauxnombres
automatiques”,Proc.Lond.Math.Soc.115(2017),no.1,p.55-90.
[2] ———,“MéthodedeMahler,transcendanceetrelationslinéaires:aspectseffectifs”,J.Théor.NombresBordeaux30
(2018),no.2,p.557-573.
[3] ———,“Mahler’smethodinseveralvariablesandfiniteautomata”,https://arxiv.org/abs/2012.08283,2020.
[4] ———,“AnewproofofNishioka’stheoreminMahler’smethod”,https://arxiv.org/abs/2210.14528,2022.
[5] Y.André,“SériesGevreydetypearithmétiqueI.Théorèmesdepuretéetdedualité”,Ann.Math.151(2000),no.2,
p.705-740.
[6] ———,“SériesGevreydetypearithmétiqueII.Transcendancesanstranscendance”,Ann.Math.151(2000),no.2,
p.741-756.
[7] ———,“Solutionalgebrasofdifferentialequationsandquasi-homogeneousvarieties:anewdifferentialGalois
correspondence”,Ann.Sci.Éc.Norm.Supér.47(2014),no.2,p.449-467.
[8] F.Beukers,“ArefinedversionoftheSiegel–Shidlovskiitheorem”,Ann.Math.163(2006),no.1,p.369-379.
[9] P.Dumas,“Récurrencesmahlériennes,suitesautomatiques,étudesasymptotiques”,PhDThesis,UniversitéBor-
deauxI,Talence,1993,https://theses.hal.science/tel-00614660.
[10] N.I.Fel’dman,Y.V.Nesterenko,Transcendentalnumbers.NumbertheoryIV,EncyclopaediaofMathematicalSci-
ences,vol.44,Springer,1998.
[11] G.Fernandes,“MéthodedeMahlerencaractéristiquenonnulle:unanalogueduthéorèmedeKu.Nishioka”,Ann.
Inst.Fourier68(2018),no.6,p.2553-2580.
[12] R.A.Horn,C.R.Johnson,Topicsinmatrixanalysis,CambridgeUniversityPress,1994.
[13] K.K.Kubota,“Onthealgebraicindependenceofholomorphicsolutionsofcertainfunctionalequationsandtheir
values”,Math.Ann.227(1977),p.9-50.
[14] S.Lang,Algebra,3rdreviseded,GraduateTextsinMathematics,vol.211,Springer,2002.
[15] J.H.Loxton,A.J.vanderPoorten,“Arithmeticpropertiesofthesolutionsofaclassoffunctionalequations”,J.Reine
Angew.Math.330(1982),p.159-172.
[16] K. Mahler, “Arithmetische Eigenschaften einer Klasse transzendental-transzendenter Funktionen”, Math. Z. 32
(1930),p.545-585.
[17] L.Nagy,T.Szamuely,“AgeneraltheoryofAndré’ssolutionalgebras”,Ann.Inst.Fourier70(2020),no.5,p.2003-2129.
[18] Y.V.Nesterenko,“Estimateoftheordersofthezeroesoffunctionsofacertainclass,andtheirapplicationinthe
theoryoftranscendentalnumbers”,Izv.Akad.NaukSSSR,Ser.Mat.41(1977),p.253-284.
[19] K.Nishioka,“NewapproachinMahler’smethod”,J.ReineAngew.Math.407(1990),p.202-219.
[20] ———,“AlgebraicindependencebyMahler’smethodandS-unitequations”,Compos.Math.92(1994),no.1,p.87-
110.

1028 BorisAdamczewskiandColinFaverjon
[21] ———,“AlgebraicindependenceofMahlerfunctionsandtheirvalues”,TôhokuMath.J.48(1996),no.1,p.51-70.
[22] P.Philippon,“Critèrespourl’indépendancealgébrique”,Publ.Math.,Inst.HautesÉtud.Sci.64(1986),p.5-52.
[23] ———,“GroupesdeGaloisetnombresautomatiques”,J.Lond.Math.Soc.92(2015),no.3,p.596-614.
[24] B. Randé, “Équations fonctionnelles de Mahler et applications aux suites p-régulières”, PhD Thesis, Université
BordeauxI,Talence,1992,https://theses.hal.science/tel-01183330.
[25] A.B.Shidlovskij,Transcendentalnumbers,DeGruyterStudiesinMathematics,vol.12,WalterdeGruyter,1989.
[26] M.Waldschmidt,Diophantineapproximationonlinearalgebraicgroups.Transcendencepropertiesoftheexponential
functioninseveralvariables,GrundlehrenderMathematischenWissenschaften,vol.326,Springer,2000.
[27] O.Zariski,P.Samuel,CommutativealgebraII,GraduateTextsinMathematics,vol.29,Springer,1976.