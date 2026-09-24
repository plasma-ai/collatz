Canad.J.Math.Vol.53(5),2001pp.897–922
On Some Exponential Equations of
S. S. Pillai
MichaelA.Bennett
Abstract. Inthispaper,weestablishanumberoftheoremsontheclassicDiophantineequationof
S.S.Pillai,ax−by =c,wherea,bandcaregivennonzerointegerswitha,b≥2. Inparticular,we
obtainthesharpresultthatthereareatmosttwosolutionsinpositiveintegersxandyanddeducea
varietyofexplicitconditionsunderwhichthereexistsatmostasinglesuchsolution.Theseimproveor
generalizepriorworkofLe,Leveque,Pillai,ScottandTerai.Themaintoolsusedincludelowerbounds
forlinearformsinthelogarithmsof(two)algebraicnumbersandvariouselementaryarguments.
1 Introduction
In a series of papers in the 1930’s and 1940’s, S. S. Pillai [Pi1], [Pi2], [Pi3], [Pi4]
studiedtheDiophantineequation
(1.1) ax−by =c
inpositiveintegersa,b,xandy,wherecisafixednonzerointeger.Indeed,hisfamous
conjecturethat,foreachsuchc,equation(1.1)hasatmostfinitelymanysolutionsin
integersa,b,xandyexceedingunityappearsforthefirsttimein[Pi2].Thisremains
an outstanding open problem, though the case c = 1 (Catalan’s Conjecture) was
essentially solved by Tijdeman [Ti] (see Mignotte [Mi2] for an excellent survey of
recentdevelopmentsonthisfront).
Inthispaper,wewilladdresstherathermoremodestproblemofequation(1.1)
when all three of a, b and c are fixed nonzero integers with a,b ≥ 2 (this is, in
fact, the situation considered by Pillai in [Pi1] and [Pi2]). Here, we can relax the
conditionsonx and y to includethepotential solutionsx = 1or y = 1. Already
inthiscase,fromworkofPolya[Po],itwasknownthatequation(1.1)couldpossess
atmostfinitelymanyintegralsolutions. Thisresultwassubsequentlyquantifiedby
Herschfeld[He](applyingargumentsofPillai[Pi1])whodemonstratedthatatmost
ninepairsofpositive(x,y)maysatisfy(1.1),providedc issufficientlylargerelative
to aandbandgcd(a,b) = 1. Subsequently, Pillai[Pi2]showedthatthisequation
has, again if c is sufficiently large and gcd(a,b) = 1, at most one such solution.
HisproofofthisresultreliesuponSiegel’ssharpeningofThue’stheoremonrational
approximation to algebraic numbers and is hence ineffective (in the sense that, a
priori, there is no way to quantify the term “sufficiently large”). With a modicum
of computation, we can, in fact, find a number of examples where there are two
ReceivedbytheeditorsOctober5,2000;revisedFebruary12,2001.
SupportedinpartbyNSFGrantDMS-9700837.
AMSsubjectclassification:Primary:11D61,11D45;secondary:11J86.
(cid:3)cCanadianMathematicalSociety2001.
897

| 898                                    |     |     |                                    |     | MichaelA.Bennett |
| -------------------------------------- | --- | --- | ---------------------------------- | --- | ---------------- |
| solutionsto(1.1)inpositiveintegersxand |     |     | y,correspondingtothefollowingsetof |     |                  |
equations:
|       |     | 3−2=32−23         |        | =1     |     |
| ----- | --- | ----------------- | ------ | ------ | --- |
|       |     | 23−3=25−33        |        | =5     |     |
|       |     | 24−3=28−35        |        | =13    |     |
|       |     | 23−5=27−53        |        | =3     |     |
|       |     | 13−3=133−37       |        | =10    |     |
| (1.2) |     | 91−2=912−213      |        | =89    |     |
|       |     | 6−2=62−25         |        | =4     |     |
|       |     | 15−6=152−63       |        | =9     |     |
|       |     | 280−5=2802−57     |        | =275   |     |
|       |     | 4930−30=49302−305 |        | =4900  |     |
|       |     | 64−34             | =65−38 | =1215. |     |
Thereexistnoexamplesoftriples(a,b,c)forwhichequation(1.1)hasthreepos-
itivesolutions;thisisthecontentofourfirstresult:
Ifa,bandcarenonzerointegerswitha,b≥2,thenequation(1.1)has
Theorem1.1
atmosttwosolutionsinpositiveintegersxandy.
| ThistheoremsharpensworkofLe([Le, |     |     | Theorem2]; | seealsoShorey[Sh])who |     |
| -------------------------------- | --- | --- | ---------- | --------------------- | --- |
obtainedasimilarresultunderthehypothesesmin{a,b}≥105,min{x,y}≥2and
| gcd(a,b)   | = 1(incasegcd(a,b)             | >   | 1,alikeresultisclaimedin[Le],butnoproofis |                               |     |
| ---------- | ------------------------------ | --- | ----------------------------------------- | ----------------------------- | --- |
|            | Wenotethattheconditionmin{x,y} |     |                                           | ≥                             |     |
| provided). |                                |     |                                           | 2isactuallyveryrestrictive(as |     |
isevidentfromtheexamplesin(1.2))andappearscruciallyintheargumentsof[Le].
WhileTheorem1.1isessentiallysharp,asindicatedby(1.2),onemight,inlightof
| Pillai’swork,believethatsomethingratherstrongeristrue. |     |     |     | Weformulatethisinthe |     |
| ------------------------------------------------------ | --- | --- | --- | -------------------- | --- |
following:
| Conjecture1.2                              | Ifa,bandcarepositiveintegerswitha,b≥2,thenequation(1.1) |     |     |                                |     |
| ------------------------------------------ | ------------------------------------------------------- | --- | --- | ------------------------------ | --- |
| hasatmostonesolutioninpositiveintegersxand |                                                         |     |     | y,exceptforthosetriples(a,b,c) |     |
correspondingto(1.2).
Asevidenceforthis,weprovideanumberofresults,thefirsttwoofwhichindicate
thatConjecture1.2istrueifciseither“sufficientlylarge”or“sufficientlysmall”,with
| respect | to a and b. | The first of these | is an | explicit version of | the aforementioned |
| ------- | ----------- | ------------------ | ----- | ------------------- | ------------------ |
validadditionallyforpairs(a,b)whichfailtoberelativelyprime
theoremofPillai,
(wenotethatPillai’streatmentofthislattersituationin[Pi2]isinadequate).

| OnSomeExponentialEquationsofS.S.Pillai |                                          |            |                       |     |     |     |     |     | 899 |
| -------------------------------------- | ---------------------------------------- | ---------- | --------------------- | --- | --- | --- | --- | --- | --- |
| Theorem1.3                             | Ifa,bandcarepositiveintegerswitha,b≥2and |            |                       |     |     |     |     |     |     |
|                                        |                                          | c≥b2a2loga | (or,ifaisprime,c≥ba), |     |     |     |     |     |     |
thenequation(1.1)hasatmostonesolutioninpositiveintegersxandy.
Wetakethisopportunitytoobservethattheexponentsaboveareartificesofour
proofandmaybesomewhatreduced,viamorepreciseapplicationoflowerbounds
forlinearformsinlogarithmsofalgebraicnumbers.
If,instead,wesupposethatcissuitablysmall,relativetoaandb,elaboratingan
| argumentofTerai[Te],    |            | wemayderiveacomplementaryresulttoTheorem1.3. |                           |           |                              |        |         |       | To      |
| ----------------------- | ---------- | -------------------------------------------- | ------------------------- | --------- | ---------------------------- | ------ | ------- | ----- | ------- |
| state our result        | concisely, |                                              | we require some           | notation. |                              | Let us | define, | given | a and b |
| integersexceedingunity, |            |                                              | a to bethelargestpositive |           | integraldivisorofasatisfying |        |         |       |         |
0
gcd(a ,b)=1andwrite
0
loga
|     | δ(a,b)= |     | 0 and δ∗ (a,b)=max{δ(a,b),1−δ(a,b)}. |     |     |     |     |     |     |
| --- | ------- | --- | ------------------------------------ | --- | --- | --- | --- | --- | --- |
loga
| Theorem1.4 | Ifa,bandcarepositiveintegerswitha,b≥2,thenequation(1.1)has |     |     |     |     |     |     |     |     |
| ---------- | ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
atmostonesolutioninpositiveintegersxandywith
|     |     |     | ≥6000 | c1/δ∗(a,b). |     |     |     |     |     |
| --- | --- | --- | ----- | ----------- | --- | --- | --- | --- | --- |
by
| Terai [Te, | Theorem    | 3]  | obtained a result   | of  | this shape, | under    | the      | additional | as-    |
| ---------- | ---------- | --- | ------------------- | --- | ----------- | -------- | -------- | ---------- | ------ |
| sumptions  | that (x,y) | =   | (1,1) is a solution | of  | (1.1)       | and that | gcd(a,b) | =          | 1. His |
statedconstantis1697ratherthan6000,whichreflectsboththefurtherconstraints
imposedanddiscrepanciesbetweenthelowerboundsforlinearformsintwologa-
rithmsusedin[Te]andinthepaperathand.Wenotethattheconstant6000maybe
readilyreducedbyarguingsomewhatmorecarefully.
| Incasec | = 1,Conjecture1.2isawellknowntheoremofLeveque[Lev](proved, |     |     |     |     |     |     |     |     |
| ------- | ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
=2
independently,byCassels[Ca]).Terai(Theorem4of[Te])consideredthecasec
undertherestrictive(and,asittranspires,unnecessary)conditionthat(x,y)=(1,2)
| is asolutionto | (1.1). | In  | fact, onemay | derivean | efficientprocedurefortesting |     |     |     | the |
| -------------- | ------ | --- | ------------ | -------- | ---------------------------- | --- | --- | --- | --- |
validityofthisconjectureforanyfixedc,therebygeneralizingLeveque’stheorem;for
smallvalues,wehave:
|            | Ifa,bandcareintegerswitha,b |     |     |     | ≥     |     | ≤ ≤             |     |     |
| ---------- | --------------------------- | --- | --- | --- | ----- | --- | --------------- | --- | --- |
| Theorem1.5 |                             |     |     |     | 2and1 |     | c 100,thenequa- |     |     |
tion(1.1)hasatmostonesolutioninpositiveintegersxandy,exceptfortriples(a,b,c)
satisfying
(a,b,c)∈{(3,2,1),(2,3,5),(2,3,13),(4,3,13),(16,3,13),
(2,5,3),(13,3,10),(91,2,89),(6,2,4),(15,6,9)}.
Ineachofthesecases,(1.1)haspreciselytwopositivesolutions.
Finally,ifwerestrictourattentiontoprimevaluesofa(whereweassumethatc
| ispositive),wemayverifyConjecture1.2foranumberoffixedvaluesofa. |     |     |     |     |     |     |     | Thefirst |     |
| --------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | -------- | --- |
resultofthisnaturewasobtainedbyScott[Sc]inthecasea=2(wewilldiscussthis
inmoredetailinSection2).Weprove:

900 MichaelA.Bennett
Theorem1.6 If a,b ≥ 2 and c are positive integers, with a prime and b ≡ ±1
(moda),then(1.1)hasatmostonepositivesolution(x,y)unless
(a,b,c)∈{(3,2,1),(2,3,5),(2,3,13)}.
Ineachofthesecases,therearepreciselytwosuchsolutions.
An (almost) immediate corollary of this, which proves Conjecture 1.2 for a =
2n+1prime(i.e.,fortheFermatprimes;apresumablyfiniteset),isthefollowing:
Corollary1.7 Ifa ∈ {3,5,17,257,65537}andb ≥ 2, then(1.1)hasatmostone
positivesolution(x,y)unless(a,b,c) = (3,2,1),inwhichcasetherearetwosolutions
(x,y)=(1,1)and(x,y)=(2,3).
It appearsto be difficultto proveConjecture 1.2 foran infinite familyof values
of a or, for that matter, for even a single fixed b. We note that Conjecture 1.2, in
the special case where(1.1) possesses a minimal solution (x,y) = (1,1), has been
considered from a rather different viewpoint by Mignotte and Petho˝ [MP], moti-
vatedbycomputationsofFielderandAlford[FA]. Additionally, resultsofMordell
[Mo] and Pinte´r [Pin] on elliptic Diophantine equations may be recast as cases of
Conjecture1.2,wherewespecifyvaluesofpositivesolutions(x ,y )and(x ,y )as
1 1 2 2
(x ,y ,x ,y )=(1,1,2,3)and(2,1,3,2),respectively.Further,(1.1)isasimpleex-
1 1 2 2
ampleofanS-unitequation.Thoughgeneralboundsforthenumberofsolutionsto
suchequationshavereachedanadmirablestateofrefinement(seee.g. Beukersand
Schlickewei[BS])orShoreyandTijdeman[ShTi]),wefeelthereisstillsomemeritin
carefulexaminationofarestrictedsituation.
2 Elementary Results
BeforeweproceedwiththeproofsofourTheorems,wewillmentionarelatedresult
duetoScott[Sc]. Byapplyingelementarypropertiesofintegersinquadraticfields,
Scottprovedthefollowing(animmediateconsequenceofTheorems3and4of[Sc]):
Proposition2.1 Ifb>1andcarepositiveintegersandaisapositiverationalprime,
then equation(1.1) hasatmostonesolution inpositive integersx and y unlesseither
(a,b,c) = (3,2,1),(2,3,5),(2,3,13)or (2,5,3), or a > 2, gcd(a,b) = 1 and the
smallestt ∈ Nsuchthatbt ≡ 1(moda)satisfiest ≡ 1(mod2). Inthesesituations,
thegivenequationhasatmosttwosuchsolutions. Ifequation(1.1),withtheabovehy-
potheses,hasdistinctpositivesolutions(x ,y )and(x ,y ),theny −y ≡1(mod2),
1 1 2 2 2 1
unless(a,b,c)=(3,2,1),(2,3,5),(2,3,13),(2,5,3)or(13,3,10).
This result establishes Conjecture 1.2 in the case a = 2 and includes the pairs
(a,b) = (3,2)and(2,3)asspecialcases(Conjecture1.2forthesepairswasanold
questionofPillai[Pi2],resolvedviathetheoryoflinearformsinlogarithmsofalge-
braicnumbersbyStroekerandTijdeman[StTi];seealsoChein[Ch]andHerschfeld
[He]). FromProposition2.1,wecan,intheproofofTheorem1.1,restrictattention

| OnSomeExponentialEquationsofS.S.Pillai |                                                           |     |     |     |     |     |       | 901     |
| -------------------------------------- | --------------------------------------------------------- | --- | --- | --- | --- | --- | ----- | ------- |
|                                        | tothoseathatpossessatleasttwodistinctprimefactors(sothata |     |     |     |     |     | ≥ 6). | ForThe- |
≥
|     | orems1.3,1.4and1.5,wewillalsosupposethata |     |     |     |     | 6,anassumptionwewillnot |     |     |
| --- | ----------------------------------------- | --- | --- | --- | --- | ----------------------- | --- | --- |
justifyuntilSection7(theproofofTheorem1.6willnotrelyuponanypriorresults).
Inallcases,wewillhenceforthassume,withoutlossofgenerality,thataandbarenot
perfectpowersandthatcispositive.
| 3   | Proof of Theorem |     | 1.1 |     |     |     |     |     |
| --- | ---------------- | --- | --- | --- | --- | --- | --- | --- |
Inthissection,wewillprovethatequation(1.1)hasatmosttwopositivesolutions
(x,y),provideda,bandcarepositiveintegerswitha,b≥2.
Letussupposethat,in
|     | fact,therearethreesuchsolutions(x,y |     |     |     | )inpositiveintegers,where |     |     |     |
| --- | ----------------------------------- | --- | --- | --- | ------------------------- | --- | --- | --- |
i i
|     |                          |         | <x       | <x          |            | < <         | .          |          |
| --- | ------------------------ | ------- | -------- | ----------- | ---------- | ----------- | ---------- | -------- |
|     |                          |         | x 1      | 2           | 3 and y 1  | y 2         | y 3        |          |
|     | Webeginbynotingthat,fori |         |          | =1,2,wehave |            |             |            |          |
|     | (3.1)                    |         |          | y           | x −x y >0. |             |            |          |
|     |                          |         |          | i+1         | i i+1 i    |             |            |          |
|     |                          |         |          |             | −          |             |            | ≥        |
|     | To see this,             | observe | that the | function    | Ax Bx      | is monotone | increasing | for x 1, |
providedA>B>1,andso
xi + 1
|     |     |     | axi+1 | −byi | x >c=axi+1 | −byi+1 | .   |     |
| --- | --- | --- | ----- | ---- | ---------- | ------ | --- | --- |
i
>
|     | Itfollowsthat | y i+1 x | i y i x i+1 | ,asdesired. | Inequality(3.1),thoughextremelysimple, |     |     |     |
| --- | ------------- | ------- | ----------- | ----------- | -------------------------------------- | --- | --- | --- |
willprovetobeofcrucialimportanceinestablishinga“gapprinciple”forthesolu-
|     | tions(x,y | ); i.e.,aresultwhichguaranteesthatthesesolutionsdonotlietooclose |     |     |     |     |     |     |
| --- | --------- | ---------------------------------------------------------------- | --- | --- | --- | --- | --- | --- |
|     | i         | i                                                                |     |     |     |     |     |     |
together.Inthecontextofequation(1.1),thisinequalityoccursfirstinworkofTerai
[Te].
Wefirstsupposethatgcd(a,b)>1.
|     |     |             |     |     | Therethusexistsaprime |     | pdividingaandb, |     |
| --- | --- | ----------- | --- | --- | --------------------- | --- | --------------- | --- |
|     |     | a=α≥1andord |     |     | b=β ≥1.Since          |     |                 |     |
saywithord
|     |                 | p   |           | p            |               |          |     |     |
| --- | --------------- | --- | --------- | ------------ | ------------- | -------- | --- | --- |
|     |                 |     | axi(axi+1 | −xi          | −1)=byi(byi+1 | −yi −1), |     |     |
|     | itfollowsthatαx | =βy |           | =1,2,whereby |               |          |     |     |
|     |                 | i   | i fori    |              |               |          |     |     |
β
x 1 x 2
|     |     |     |     |     | = =   | ,   |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- |
|     |     |     |     |     | y y α |     |     |     |
1 2
|     | contradicting(3.1). |     | Wewillthereforeassume,fortheremainderofthissection,that |     |     |     |     |     |
| --- | ------------------- | --- | ------------------------------------------------------- | --- | --- | --- | --- | --- |
gcd(a,b)=1.
Letuswrite
|     |     |     |     | Λ =x | loga−y | logb, |     |     |
| --- | --- | --- | --- | ---- | ------ | ----- | --- | --- |
|     |     |     |     | i    | i i    |       |     |     |
whereby
|     |     |     |     |     | Λ c |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
e i −1=
byi
|     | andso |     |     |     | (cid:1) | (cid:2) |     |     |
| --- | ----- | --- | --- | --- | ------- | ------- | --- | --- |
c
|     |     |     |     | log|Λ|<log |     | .   |     |     |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- |
i
byi

| 902                                       |     |     |     |     | MichaelA.Bennett      |           |
| ----------------------------------------- | --- | --- | --- | --- | --------------------- | --------- |
| Wewillusethisinequalitytoshow,atleastfori |     |     |     |     | ≥ 2,that|Λ|is“small”. | Fromthis, |
i
> >
| wewill(eventually)deriveacontradiction. |     |     |     | Arguingcrudely,sincex |     | x x ,we |
| --------------------------------------- | --- | --- | --- | --------------------- | --- | ------- |
3 2 1
have
|     |     | ax3 ≥ax1+2 | >a2c |     | ax2 ≥ax1+1 >ac, |     |
| --- | --- | ---------- | ---- | --- | --------------- | --- |
and
whence
ai−1
|     |     | axi     | axi |        |            |     |
| --- | --- | ------- | --- | ------ | ---------- | --- |
|     |     | =       | <   |        | for2≤i ≤3. |     |
|     |     |         | −c  | ai−1−1 |            |     |
|     |     | byi axi |     |        |            |     |
Itfollowsthat
ai−1
<axi <
|     |     |     | byi |     | byi |     |
| --- | --- | --- | --- | --- | --- | --- |
ai−1−1
andso
|       |     |            | (cid:3) | (cid:4)     | (cid:5)(cid:6) |     |
| ----- | --- | ---------- | ------- | ----------- | -------------- | --- |
|       |     |            |         |             | ai−1c c        |     |
|       |     | log|Λ|<log |         |             | ,              |     |
| (3.2) |     | i          | min     |             |                |     |
|       |     |            |         | (ai−1−1)axi | byi            |     |
for2≤i ≤3.Letusalsonotethat
|                                           |     | Λ −y    | Λ =(x | −x    | )loga≥loga,   |     |
| ----------------------------------------- | --- | ------- | ----- | ----- | ------------- | --- |
|                                           | y   |         |       | y     | y             |     |
|                                           |     | i+1 i i | i+1   | i i+1 | i+1 i         |     |
| wheretheinequalityfollowsfrom(3.1).SinceΛ |     |         |       |       | >0,wethushave |     |
i+1
|     |     |     | x     | y     | 1   |     |
| --- | --- | --- | ----- | ----- | --- | --- |
|     |     |     | i+1 > | i+1 > | .   |     |
(3.3)
|     |     |     | logb | loga | Λ   |     |
| --- | --- | --- | ---- | ---- | --- | --- |
i
ThefollowingistheCorollarytoTheorem2ofMignotte[Mi];here,h(α)denotes
theabsolutelogarithmicWeilheightofα,defined,foranalgebraicintegerα,by
(cid:7)
1
|     |     | h(α)= |     | log | max{1,|σ(α)|}, |     |
| --- | --- | ----- | --- | --- | -------------- | --- |
[Q(α):Q]
σ
whereσrunsovertheembeddingsofQ(α)intoC.
| Lemma3.1 | Considerthelinearform        |     |          |     |                                     |     |
| -------- | ---------------------------- | --- | -------- | --- | ----------------------------------- | --- |
|          |                              |     | Λ=b logα | −b  | logα                                |     |
|          |                              |     | 2        | 2   | 1 2                                 |     |
| whereb   | andb arepositiveintegersandα |     |          | ,α  | arenonzero,multiplicativelyindepen- |     |
| 1        | 2                            |     |          | 1 2 |                                     |     |
dentalgebraicnumbers.Set
|             |     | D=[Q(α                               | ,α  | ):Q]/[R(α | ,α ):R] |     |
| ----------- | --- | ------------------------------------ | --- | --------- | ------- | --- |
|             |     |                                      | 1 2 |           | 1 2     |     |
| andletρ,λ,a |     | bepositiverealnumberswithρ≥4,λ=logρ, |     |           |         |     |
1 anda 2
|     | a ≥max{1,ρ|logα|−log|α|+2Dh(α)} |     |     |     | (1≤i ≤2) |     |
| --- | ------------------------------- | --- | --- | --- | -------- | --- |
|     | i                               |     | i   | i   | i        |     |
and
|     |     |     | a a ≥max{20,4λ2}. |     |     |     |
| --- | --- | --- | ----------------- | --- | --- | --- |
|     |     |     | 1 2               |     |     |     |

OnSomeExponentialEquationsofS.S.Pillai 903
Furthersupposehisarealnumberwith
(cid:4) (cid:3) (cid:3) (cid:6) (cid:6) (cid:5)
b b
h≥max 3.5,1.5λ,D log 1 + 2 +logλ+1.377 +0.023 ,
a a
2 1
χ=h/λandυ =4χ+4+1/χ.Wemayconclude,then,that
log|Λ|≥−(C +0.06)(λ+h)2a a ,
0 1 2
where
  (cid:13) 
(cid:3) (cid:6) (cid:3) (cid:6) √ 2
C =
1
2+
1 1
+
1
+
4λ 1
+
1
+
32 2(
√
1+χ)3/2
.
0 λ3  2χ(χ+1) 3 9 3υ a a 3υ2 a a 
1 2 1 2
Weapplythislemmato|Λ |where,inthenotationofLemma3.1,wehave
3
D=1, α =b, α =a, b = y , b =x
1 2 1 3 2 3
and,sinceweassumeb≥2anda≥6,maytake
a =(ρ+1)logb, a =(ρ+1)loga.
1 2
Choosingρ=4.74,itfollowsthata a ≥max{20,4λ2}.Let
1 2
(cid:4) (cid:3) (cid:6) (cid:5)
x
h=max 9.365,log 3 +0.788 .
logb
Thatthisisavalidchoiceforhfollowsfromtheinequality
x y
3 > 3 .
logb loga
Wewilltreatthetwopossiblechoicesforhinturn.Supposefirstthat
(cid:3) (cid:6)
x
h=log 3 +0.788
logb
wherebywehave
x
(3.4) 3 >5308.
logb
If b = 2, from Proposition 2.1, we may assume that a ≥ 15, while, for b ≥ 3,
wemay supposethat a ≥ 6. Itfollowsthat 1 + 1 and 1 are both maximal for
(a,b)=(15,2)andhence,inLemma3.1,weh a a 1 veC a2 <0.6 a1 1 a 5 2 .Applyingthislemma,
0
weconcludethat
(cid:3) (cid:3) (cid:6) (cid:6)
x 2
log|Λ |>−22.24 log 3 +2.345 logalogb.
3
logb

| 904 |     |     |     |     |     |     | MichaelA.Bennett |     |
| --- | --- | --- | --- | --- | --- | --- | ---------------- | --- |
Combiningthiswith(3.2),wefind,sincea≥6,that
|         |                                  |          |            |     | (cid:3)        | (cid:3) | (cid:6)  | (cid:6) |
| ------- | -------------------------------- | -------- | ---------- | --- | -------------- | ------- | -------- | ------- |
|         |                                  |          | log(36/35) |     |                |         |          | 2       |
|         | x                                | logc     |            |     |                | x       |          |         |
|         | 3 <                              |          | +          |     | +22.24         | log     | 3 +2.345 | .       |
|         | logb                             | logalogb | logalogb   |     |                | logb    |          |         |
|         | ,y                               |          |            |     |                |         | < ax1    |         |
| Since(x | 1 1 )isasolutiontoequation(1.1), |          |            |     | itfollowsthatc |         | andso,   | incon-  |
junctionwithlogalogb≥log2log15,wehave
|     |     |      |             |     | (cid:3) (cid:3) | (cid:6) | (cid:6) |     |
| --- | --- | ---- | ----------- | --- | --------------- | ------- | ------- | --- |
|     |     | −x   |             |     |                 |         | 2       |     |
|     |     | x 3  | 1           |     | x               | 3       |         |     |
|     |     |      | <0.01+22.24 |     | log             | +2.345  | .       |     |
|     |     | logb |             |     | logb            |         |         |     |
From(1.1),weobtain
|       |     | axi+1 −xi | ≡1(modbyi) |     | byi+1 | −yi ≡1(modaxi) |     |     |
| ----- | --- | --------- | ---------- | --- | ----- | -------------- | --- | --- |
| (3.5) |     |           |            | and |       |                |     |     |
and,consequently,
|                |     |       | ax3         | −x2 >by2 | >by1ax1 | .       |         |     |
| -------------- | --- | ----- | ----------- | -------- | ------- | ------- | ------- | --- |
|                |     | −x >x |             |          |         |         |         |     |
| Itfollowsthatx |     |       | andso       |          |         |         |         |     |
|                |     | 3 1   | 1           |          |         |         |         |     |
|                |     |       |             | (cid:3)  | (cid:3) | (cid:6) | (cid:6) |     |
|                |     | x     |             |          | x       |         | 2       |     |
|                |     | 3     | <0.02+44.48 |          | 3       | +2.345  | ,       |     |
log
|     |     | logb |     |     | logb |     |     |     |
| --- | --- | ---- | --- | --- | ---- | --- | --- | --- |
contradicting(3.4).
Wethereforehavethath=9.365,whereby
x
| (3.6) |     |     |     | 3   | <5309. |     |     |     |
| ----- | --- | --- | --- | --- | ------ | --- | --- | --- |
logb
Since(3.2)and(3.3)yield
|     |     |      |       | by2 | ax2 −ax1 |          |     |     |
| --- | --- | ---- | ----- | --- | -------- | -------- | --- | --- |
|     |     | x 3  | > 1 > | >   |          | >ax2 −x1 | −1, |     |
|     |     | logb | Λ     | c   | c        |          |     |     |
2
| wherethelasttwoinequalitiesfollowfromax2 |     |     |     |     | −ax1 | <by2 <ax2 | andax1 | >c,wemay |
| ---------------------------------------- | --- | --- | --- | --- | ---- | --------- | ------ | -------- |
thusconcludethat
−x1
|        |                               |     |     | ax2 | ≤5309.                              |     |     |     |
| ------ | ----------------------------- | --- | --- | --- | ----------------------------------- | --- | --- | --- |
|        | ≥ 6and(viaProposition2.1)ω(a) |     |     |     | ≥                                   |     |     |     |
| Sincea |                               |     |     |     | 2(i.e.,apossessesatleasttwodistinct |     |     |     |
primefactors),wearelefttoconsider
|     |     |     | x −x | =1  | 6≤a≤5308 |     |     |     |
| --- | --- | --- | ---- | --- | -------- | --- | --- | --- |
|     |     |     | 2    | 1   |          |     |     |     |
|     |     |     | −x   | =2  | 6≤a≤72   |     |     |     |
|     |     |     | x 2  | 1   |          |     |     |     |
(3.7)
|     |     |     | x −x | =3  | 6≤a≤15 |     |     |     |
| --- | --- | --- | ---- | --- | ------ | --- | --- | --- |
|     |     |     | 2    | 1   |        |     |     |     |
|     |     |     | x −x | =4  | a=6.   |     |     |     |
|     |     |     | 2    | 1   |        |     |     |     |
Todealwiththeremainingcases,wefirstnotethat,from(3.2),wehave
|       |     |     | (cid:19)      | (cid:19)    |     |     |     |     |
| ----- | --- | --- | ------------- | ----------- | --- | --- | --- | --- |
|       |     |     | (cid:19)      | (cid:19)    |     |     |     |     |
|       |     |     | (cid:19) logb | x i(cid:19) | c   |     |     |     |
| (3.8) |     |     | (cid:19)      | − (cid:19)  | <   | .   |     |     |
byiloga
|     |     |     | loga | y i | y i |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- |

| OnSomeExponentialEquationsofS.S.Pillai |              |     |         |              |     |        |                   |     | 905 |
| -------------------------------------- | ------------ | --- | ------- | ------------ | --- | ------ | ----------------- | --- | --- |
| We may thus                            | concludethat |     | xi is a | convergentin | the | simple | continuedfraction |     | ex- |
yi
logb,provided
pansionto
loga
|     |     |     |     | c   | 1   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
<
2
|     |     |     | y i byiloga |     | 2y  |     |     |     |     |
| --- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- |
i
i.e.,if
byiloga
>2.
cy
i
Inparticular,since(3.5)yields
|     |     |     | byi+1 | −yi >axi | >byi , |     |     |     |     |
| --- | --- | --- | ----- | -------- | ------ | --- | --- | --- | --- |
wehave
|                                                           |                                   |     | −y2+y1 |       | b1 y3+1       |         |          |       |     |
| --------------------------------------------------------- | --------------------------------- | --- | ------ | ----- | ------------- | ------- | -------- | ----- | --- |
|                                                           | by3loga                           |     | by3    |       | 2             | 2 +y1   |          |       |     |
|                                                           |                                   | >   |        | loga≥ |               | loga>2, |          |       |     |
|                                                           | cy                                | 3   | y 3    |       | y 3           |         |          |       |     |
|                                                           |                                   |     |        | ≥     |               |         | ≥        |       | ≥   |
| wherethelastinequalityfollowsfrom                         |                                   |     |        | y     | 2y +1(whereby |         | y 7)andb |       | 2.  |
|                                                           |                                   |     |        | i+1   | i             |         | 3        |       |     |
| x3                                                        |                                   |     |        |       |               |         |          | logb. |     |
| Thus isaconvergentinthesimplecontinuedfractionexpansionto |                                   |     |        |       |               |         |          | Onthe |     |
| y3                                                        |                                   |     |        |       |               |         |          | loga  |     |
| otherh and,if                                             | p /q isther-thsuchconvergent,then |     |        |       |               |         |          |       |     |
r r
|        |                                |     | (cid:19)     | (cid:19)     |               |        |                   |     |     |
| ------ | ------------------------------ | --- | ------------ | ------------ | ------------- | ------ | ----------------- | --- | --- |
|        |                                |     | (cid:19)     | (cid:19)     |               |        |                   |     |     |
|        |                                |     | (cid:19)logb | p r(cid:19)> | 1             |        |                   |     |     |
|        |                                |     | (cid:19) −   | (cid:19)     |               |        |                   |     |     |
|        |                                |     | loga         | q (a         | +2)q2         |        |                   |     |     |
|        |                                |     |              | r            | r+1           | r      |                   |     |     |
| wherea | isthe(r+1)-stpartialquotientto |     |              |              | logb (seee.g. | [Kh]). | Itfollows,then,if |     |     |
| r+1    |                                |     |              |              | loga          |        |                   |     |     |
x3 = pr,that
y3 qr
|            |     |                                                | by3loga | b1  | y3+1 +y1 |         |     |     |     |
| ---------- | --- | ---------------------------------------------- | ------- | --- | -------- | ------- | --- | --- | --- |
|            |     | >                                              |         | −2> | 2 2      | loga−2. |     |     |     |
| (3.9)      | a   |                                                |         |     |          |         |     |     |     |
|            |     | r+1                                            | cy      |     | y        |         |     |     |     |
|            |     |                                                | 3       |     | 3        |         |     |     |     |
| Foreach1≤x | −x  | ≤4andeachaintherangesgivenin(3.7)wecompute,for |         |     |          |         |     |     |     |
2 1
| eachbdividingax2 | −x1 | −1,theinitialtermsintheinfinitesimplecontinuedfraction |     |     |     |     |     |     |     |
| ---------------- | --- | ------------------------------------------------------ | --- | --- | --- | --- | --- | --- | --- |
logb.
| expansionto | Tocarryoutthiscalculation, |     |     |     | weutilizeMapleVandfind,inall |     |     |     |     |
| ----------- | -------------------------- | --- | --- | --- | ---------------------------- | --- | --- | --- | --- |
loga
| casesexcept(a,b)        | =   | (3257,148),(4551,25)and(5261,526),thatthedenominator |           |     |             |     |               |      |     |
| ----------------------- | --- | ---------------------------------------------------- | --------- | --- | ----------- | --- | ------------- | ---- | --- |
| ofthe 19-thconvergentto |     | logb                                                 | satisfies | q   | ≥ 5309loga. |     | Since 3257and | 5261 | are |
|                         |     | loga                                                 |           | 19  |             |     |               |      |     |
primeand25=52,thesecasesareexcludedbyhypothesis.Itfollowsfrom
|     |     |     |     | y 3 | x 3 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
<
|               |                                 |     | loga | logb |     |     |              |      |     |
| ------------- | ------------------------------- | --- | ---- | ---- | --- | --- | ------------ | ---- | --- |
| and(3.6)thaty | <5309logaandsowenecessarilyhave |     |      |      |     | x3  | = pr with1≤r | ≤18. |     |
|               | 3                               |     |      |      |     | y3  | qr           |      |     |

| 906                                                           |     |     |     |     |     |     | MichaelA.Bennett |     |      |
| ------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | ---------------- | --- | ---- |
| Theonlyaandbunderconsiderationforwhichwefindapartialquotienta |     |     |     |     |     |     |                  |     | with |
k
| k≤19anda | ≥100000aregiveninthefollowingtable |     |     |     |     |     |     |     |     |
| -------- | ---------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
k
|     |     |     | a    | b   | a         | k   |     |     |     |
| --- | --- | --- | ---- | --- | --------- | --- | --- | --- | --- |
|     |     |     | 1029 | 257 | a =146318 |     |     |     |     |
4
|     |     |     | 1837 | 204 | a =1859087 |     |     |     |     |
| --- | --- | --- | ---- | --- | ---------- | --- | --- | --- | --- |
16
=149863
|        |     |     | 2105 | 526 | a         |     |     |     |     |
| ------ | --- | --- | ---- | --- | --------- | --- | --- | --- | --- |
| (3.10) |     |     |      |     | 14        |     |     |     |     |
|        |     |     | 2179 | 33  | a =169118 |     |     |     |     |
8
=251316
|     |     |     | 2194 | 731 | a 4 |     |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
=197241
|     |     |     | 3741 | 5   | a   |     |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
14
|     |     |     | 4348 | 621 | a =132488. |     |     |     |     |
| --- | --- | --- | ---- | --- | ---------- | --- | --- | --- | --- |
15
| Ontheotherhand, |     | (3.9)implies, |     | sinceb | ≥ 2(and | a ≥ | 15 if b | = 2), thata | >   |
| --------------- | --- | ------------- | --- | ------ | ------- | --- | ------- | ----------- | --- |
r+1
|                 |     | ≥38. |               |     | ≤37inallcases(sinceamuchstronger |     |     |     |     |
| --------------- | --- | ---- | ------------- | --- | -------------------------------- | --- | --- | --- | --- |
| 100000providedy |     | 3    | Itfollowsthat |     | y 3                              |     |     |     |     |
resultisaconsequenceof(3.9)forthose(a,b)listedin(3.10)).Since
y
|     |     |     |     | 3   | >ax2 −x1 −1, |     |     |     |     |
| --- | --- | --- | --- | --- | ------------ | --- | --- | --- | --- |
loga
| we have                                                      | (ax2 −x1 | −1)loga | <   | 37, whereby6 | ≤   | a ≤ 14 | and x −x | = 1       | (whence |
| ------------------------------------------------------------ | -------- | ------- | --- | ------------ | --- | ------ | -------- | --------- | ------- |
|                                                              |          |         |     |              |     |        | 2        | 1         |         |
| (a,b)∈{(6,5),(10,3),(14,13)}).Forthesethreecases,wefindthatq |          |         |     |              |     |        |          | ≥5309loga |         |
k
withk=12,9and9,respectivelyandthelargestpartialquotientunderconsideration
| =34to | log13.Togetherwith(3.9),thiscontradicts |     |     |     |     |     |     |     |     |
| ----- | --------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
isa 3
log14
|     |     |     |     | ≥2y | +1≥4y +3≥7, |     |     |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
|     |     |     | y 3 | 2   | 1           |     |     |     |     |
completingtheproofofTheorem1.1.
4 Effective Pillai
OnedeficiencyinthemaintheoremofPillai[Pi2]istheineffectivitystemmingfrom
| theapplicationofSiegel’sTheorem. |     |     |     |     | Inthissection, | wewillderiveaneffective |     |     | (in- |
| -------------------------------- | --- | --- | --- | --- | -------------- | ----------------------- | --- | --- | ---- |
forpairs(a,b)whichfailto
| deed, explicit)version, |     |     | valid, | additionally, |     |     |     | berelatively |     |
| ----------------------- | --- | --- | ------ | ------------- | --- | --- | --- | ------------ | --- |
prime.
Wewillhaveuseofthefollowingresult(seeRibenboim[Ri,(C6.5),pp.276–278]
|             |     |          |                        |     |     | Ifgcd(a,b) | =   | definem(a,b) |     |
| ----------- | --- | -------- | ---------------------- | --- | --- | ---------- | --- | ------------ | --- |
| foraproof); | to  | stateit, | werequiresomenotation. |     |     |            |     | 1,           |     |
andn(a,b)tobepositiveintegerssuchthat
|                         |     |     |            | bn(a,b) | =1+lam(a,b)          |     |     |                |     |
| ----------------------- | --- | --- | ---------- | ------- | -------------------- | --- | --- | -------------- | --- |
| withlaninteger,gcd(l,a) |     |     | = 1,m(a,b) |         | ≥ 2andn(a,b)minimal. |     |     | Thatsuchm(a,b) |     |
andn(a,b)existfollowsfrome.g.Ribenboim[Ri,(C6.5)].Wehave
| Lemma4.1 | Suppose                   |     | that a | and b | are relatively | prime | integers with    | a,b | ≥ 2. If |
| -------- | ------------------------- | --- | ------ | ----- | -------------- | ----- | ---------------- | --- | ------- |
| N,M ≥    |                           |     |        |       | ≥ m(a,b)andbN  |       | ≡ 1(modaM),thenN |     |         |
|          | 2arepositiveintegerswithM |     |        |       |                |       |                  |     | is      |
divisiblebyn(a,b)aM−m(a,b).

OnSomeExponentialEquationsofS.S.Pillai 907
In essence, this follows from the well known fact that, if x and y are non-zero,
relativelyprimeintegersandn>1,then
(cid:3) (cid:6)
xn−yn
gcd x−y, =gcd(x−y,n).
x−y
Toapplythislemma,werequireanupperboundform(a,b).
Lemma4.2 Ifa,b≥2arerelativelyprimeintegers,then
logb
m(a,b)<φ(a2) ,
log2
whereφdenotesEuler’stotientfunction.
Proof We followwork of Pillai [Pi2, see the erratum on p. 215]. Let us begin by
writing
a= p α 1p α 2···p α r ,
1 2 r
wherep ,...,p aredistinctprimesandα ∈N,andchoosingt ∈Nminimalsuch
1 r i 1
that
bt1 ≡1(moda2).
Wethushave
bt1 =1+M p β 1p β 2···p β ras1
1 1 2 r
wheres ≥ 2, M ∈ N, gcd(M ,a) = 1andβ ≤ α −1foratleastonevalueof
1 1 1 i i
1≤i ≤r.Ifr =1anda≥3,itfollowsthat
bt1p α
1
1−β1 =1+M
2
as1+1
where gcd(M ,a) = 1, and so m(a,b) ≤ s +1. By the definition oft , we have
2 1 1
t
1
≤φ(a2)andso,sinceas1 <bt1,
logb logb
m(a,b)<φ(a2) +1<φ(a2) .
loga log2
Ontheotherhand,ifa=2,thennecessarilyβ =0andso
1
logb
m(a,b)=s <φ(a2) .
1
log2
Ifr ≥ 2,thenarguingasin(C6.5)ofRibenboim[Ri,seepp.275–276],ifk ∈ Nis
minimalsuchthatβ <kα for1≤i ≤r,wehave
i i
m(a,b)≤s +k+1.
1
Suppose,withoutlossofgenerality,that(k−1)α ≤β <kα ,sothat
1 1 1
as1 <(M p β 1p β 2···p β r) −1bt1 < p −(k−1)α 1bt1 .
1 1 2 r 1

908 MichaelA.Bennett
Fromt ≤φ(a2),wehave
1
as1 < p −(k−1)α 1b φ(a2)
1
whereby
s loga+(k−1)α logp <φ(a2)logb.
1 1 1
Sinceweassumethatr ≥2,wethushavea≥6,whence
s log6+(k−1)log2<φ(a2)logb.
1
Usingthats ≥2,weconcludethat
1
logb
m(a,b)≤s +k+1<φ(a2) ,
1
log2
asdesired.
WewillfirstproveTheorem1.3inthesituationwhereδ(a,b) = 0. Inthiscase,
somethingstrongeristrue.
Lemma4.3 Ifa, bandc arepositive integerswith a,b ≥ 2 andδ(a,b) = 0, then
equation(1.1)hasatmostasinglesolutioninpositiveintegers(x,y).
Proof Toprovethis,notefirstthatδ(a,b) = 0impliesgcd(a,b) > 1. If(1.1)has
twodistinctpositivesolutions(say(x ,y )and(x ,y ),withx >x ),thenfrom
1 1 2 2 2 1
ax2 −by2 =ax1 −by1 =c >0,
if pisaprimedividinggcd(a,b),withord a=αandord b=β,wehave
p p
(4.1) x α= y β
1 1
and,by(3.1),
x α< y β.
2 2
Itfollowsthat
(4.2) ord c =x α.
p 2
Sincewehaveassumedthatδ(a,b)=0,everyprimedividingaalsodividesgcd(a,b)
andthusax2 dividesc =ax1 −by1,contradictingx
2
>x
1
.
Ifδ(a,b)>0,Theorem1.3isaconsequenceofthefollowingresult.
Proposition4.4 Ifa,bandcarepositiveintegerswitha,b≥2andδ(a,b)>0,then
equation(1.1)hasatmostasinglesolutioninpositiveintegers(x,y)with
m(a ,b)+5
x≥ 0 .
δ(a,b)

| OnSomeExponentialEquationsofS.S.Pillai |     |     |     |     |     |     |     |     | 909 |
| -------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof Theconstant5ontherighthandsideoftheaboveinequalitymaylikelybe
replacedby0,withacertainamountofeffort;wewillnotundertakethishere.Since
| δ(a,b) | > 0,wehave2 |     | ≤ a | ≤ a. Letussupposethatwehavetwosolutionsto(1.1) |     |     |     |     |     |
| ------ | ----------- | --- | --- | ---------------------------------------------- | --- | --- | --- | --- | --- |
0
|                          |     |     | ,y  |          | ,y  |        |     |     |     |
| ------------------------ | --- | --- | --- | -------- | --- | ------ | --- | --- | --- |
| inpositiveintegers,say(x |     |     | 1   | 1 )and(x | 2 2 | ),with |     |     |     |
,b)+k
m(a
|     |     |     |     | x >x | =   | 0      | ,   |     |     |
| --- | --- | --- | --- | ---- | --- | ------ | --- | --- | --- |
|     |     |     |     | 2    | 1   | δ(a,b) |     |     |     |
wherek≥5.Fromtheequation
|     |     |     |         | −x1 |             |     | −y1  |     |     |
| --- | --- | --- | ------- | --- | ----------- | --- | ---- | --- | --- |
|     |     |     | ax1(ax2 |     | −1)=by1(by2 |     | −1), |     |     |
itfollowsthat
−y1
|     |     |     |     | by2 | ≡1(modax1) |     |     |     |     |
| --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- |
0
| andsoLemma4.1impliesthatax1 |     |     |     | −m(a0 | ,b)dividesy |     | −y  |     |     |
| --------------------------- | --- | --- | --- | ----- | ----------- | --- | --- | --- | --- |
.Thus
|       |     |     |     | 0                  |       |     | 2 1              |     |     |
| ----- | --- | --- | --- | ------------------ | ----- | --- | ---------------- | --- | --- |
|       |     |     |     | m( a , b ) +k−m(a0 | ,b)   |     |                  |     |     |
|       |     |     | >a  | δ 0 ,              | =(a/a |     | )m(a0 ,b)ak ≥a5. |     |     |
| (4.3) |     | y   | 2   | ( a b )            |       | 0   |                  |     |     |
0
| Ontheotherhand,c |     |     | <ax1,so |       |          |       |          |     |     |
| ---------------- | --- | --- | ------- | ----- | -------- | ----- | -------- | --- | --- |
|                  |     |     |         |       | (cid:20) |       | (cid:21) |     |     |
|                  |     |     |         |       |          | ,b)+k | log2a    |     |     |
|                  |     |     |         |       | m(a      | 0     |          |     |     |
|                  |     |     | logc<x  | loga= |          |       |          | .   |     |
|                  |     |     |         | 1     |          | loga  |          |     |     |
0
Thefirstinequalityin(4.3)thusimpliesthat
|     | y    | logb | (a/ a    | )m(a0 ,b)aklo | ga       | logb | aklogb     |            |     |
| --- | ---- | ---- | -------- | ------------- | -------- | ---- | ---------- | ---------- | --- |
|     | 2    | >    | (cid:20) | 0             | (cid:21) | 0    | ≥ (cid:20) | (cid:21) . |     |
|     | logc |      | m(a      | ,b)+k         | log2a    |      | m(a ,b)+k  | loga       |     |
|     |      |      |          | 0             |          |      | 0          |            |     |
FromLemma4.2,wehave
|     |     |     |      | φ(a2)logb |      | a2logb | a2logb |     |     |
| --- | --- | --- | ---- | --------- | ---- | ------ | ------ | --- | --- |
|     |     | m(a | ,b)< |           | 0    | < 0    | ≤      |     |     |
|     |     |     | 0    |           | log2 | log2   | log2   |     |     |
andso
ak
y 2 logb
| (4.4)                                             |            |            |      | >       | (cid:20) | (cid:21) | >73,         |                    |          |
| ------------------------------------------------- | ---------- | ---------- | ---- | ------- | -------- | -------- | ------------ | ------------------ | -------- |
|                                                   |            |            | logc |         | a2       | k        |              |                    |          |
|                                                   |            |            |      |         | +        |          | loga         |                    |          |
|                                                   |            |            |      |         | log2     | logb     |              |                    |          |
| where                                             | the second | inequality |      | follows | from     | k ≥      | 5, a ≥ 6 and | b ≥ 2. We          | will use |
| (4.3)and(4.4)todeduceabsoluteupperboundsuponaandy |            |            |      |         |          |          |              | ,inconjunctionwith |          |
2
Lemma3.1.
Letuswrite
|     |     |     |     | Λ =x | loga−y |     | logb, |     |     |
| --- | --- | --- | --- | ---- | ------ | --- | ----- | --- | --- |
|     |     |     |     | 2    | 2      | 2   |       |     |     |
where,inthenotationofLemma3.1,wehave
| D=1, | α =b, | α   | =a, b | = y | , b =x | , a =(ρ+1)logb, |     | a =(ρ+1)loga. |     |
| ---- | ----- | --- | ----- | --- | ------ | --------------- | --- | ------------- | --- |
|      | 1     | 2   |       | 1 2 | 2      | 2 1             |     | 2             |     |

| 910 |     |     |     |     |     | MichaelA.Bennett |     |
| --- | --- | --- | --- | --- | --- | ---------------- | --- |
Further,takeρ=4.1and
|     |     |       | (cid:4) | (cid:3) | (cid:6) (cid:5) |     |     |
| --- | --- | ----- | ------- | ------- | --------------- | --- | --- |
|     |     | h=max | 9,log   | x 2     | +0.9 .          |     |     |
logb
Asbefore,thesearevalidchoicesinLemma3.1.Supposefirstthat
(cid:3) (cid:6)
|     |     | h=log |     | x 2 +0.9, |     |     |     |
| --- | --- | ----- | --- | --------- | --- | --- | --- |
logb
wherebywehave
x
| (4.5) |     |     | 2   | >3294. |     |     |     |
| ----- | --- | --- | --- | ------ | --- | --- | --- |
logb
ByProposition2.1andourassumptionthata≥6,itfollowsthat
|                        |     |     | 1 1                              |     | 1   |     |         |
| ---------------------- | --- | --- | -------------------------------- | --- | --- | --- | ------- |
|                        |     |     | +                                | and |     |     |         |
|                        |     |     | a a                              |     | a a |     |         |
|                        |     |     | 1 2                              |     | 1 2 |     |         |
| arebothmaximalfor(a,b) |     | =   | (6,2)andhence,inLemma3.1,wehaveC |     |     |     | < 0.87. |
0
Applyingthislemma,weconcludethat
|     |       |         | (cid:3) | (cid:3) (cid:6) | (cid:6)        |     |     |
| --- | ----- | ------- | ------- | --------------- | -------------- | --- | --- |
|     |       |         |         | x               | 2              |     |     |
|     | log|Λ | |>−24.2 |         | 2               | +2.4 logalogb. |     |     |
|     |       | 2       | log     |                 |                |     |     |
logb
Combiningthiswith(3.2),wefind,sincea≥6,that
|       |      |           |       | (cid:3) | (cid:3) (cid:6) | (cid:6) |     |
| ----- | ---- | --------- | ----- | ------- | --------------- | ------- | --- |
|       |      | log(6c/5) |       |         |                 | 2       |     |
|       | x 2  |           |       |         | x 2             |         |     |
| (4.6) |      | <         | +24.2 | log     | +2.4            | .       |     |
|       | logb | logalogb  |       |         | logb            |         |     |
Since
|                  |            | x       | y    | 73log(c)     |              |       |           |
| ---------------- | ---------- | ------- | ---- | ------------ | ------------ | ----- | --------- |
|                  |            |         | 2 >  | 2 >          | ,            |       |           |
|                  |            | logb    | loga | logalogb     |              |       |           |
| where the latter | inequality | follows | from | (4.4), (4.6) | thus implies | (with | a ≥ 6 and |
b≥2)that
|     |     |     |     | (cid:3) (cid:3) | (cid:6) (cid:6) |     |     |
| --- | --- | --- | --- | --------------- | --------------- | --- | --- |
2
|     |     | x           |     |      | x      |     |     |
| --- | --- | ----------- | --- | ---- | ------ | --- | --- |
|     |     | 2 <0.2+24.6 |     | log  | 2 +2.4 |     |     |
|     |     | logb        |     | logb |        |     |     |
whichcontradicts(4.5).Wethereforehave
|     |     |     | y    | x        |     |     |     |
| --- | --- | --- | ---- | -------- | --- | --- | --- |
|     |     |     | 2 <  | 2 <3295. |     |     |     |
|     |     |     | loga | logb     |     |     |     |
Frominequality(4.3),itfollowsthat
a5
<3295.
loga
Sincea≥6,thiscontradictioncompletestheproofofProposition4.4.

OnSomeExponentialEquationsofS.S.Pillai 911
WewillnowproveTheorem1.3. Aspreviouslymentioned,thecasesa = 3and
a=5willbetreatedinSection7.FromProposition2.1,wethereforeassumea≥6.
If δ(a,b) = 0, then the desired conclusion is immediate from Lemma 4.3. Let us
suppose that a, b and c are positive integers with a,b ≥ 2, δ(a,b) > 0 and c ≥
b2a2loga, for which equation (1.1) possesses distinct positive solutions (x ,y ) and
1 1
(x
2
,y
2
) (withx
2
> x
1
). Sinceax1 > c, wethushavex
1
> 2a2logb. Ontheother
hand,Lemma4.2gives
m(a ,b) m(a ,b)loga a2logbloga a2logb
0 = 0 < 0 ≤
δ(a,b) loga log2loga log2
0 0
andso (cid:3) (cid:6)
m(a ,b) 1
x − 0 > 2− a2logb.
1 δ(a,b) log2
Sincea≥6,b≥2anda ≥2,thislastquantityexceeds 5loga,completingtheproof
0 loga0
ofTheorem1.3,incaseaiscomposite.
Letusnowsupposethata ≥ 7isprime, b ≥ 2andc ≥ ba. Sinceδ(a,b) > 0,
itfollowsthatgcd(a,b) = 1. Webeginbycalculatingm(a,b)morepreciselyinthis
situation. Choosentobethesmallestpositiveintegersuchthatbn ≡1(moda)and
writebn =1+ ja.Ifgcd(j,a)=1,then
(cid:3) (cid:6)
a
ban ≡1+ ja2+ j2a2(moda3).
2
Sincea>2isprime,itfollowsthatban ≡1+ ja2(moda3),whence
(cid:3) (cid:6)
ban−1
gcd ,a =1
a2
and thereforem(a,b) = 2. If, on the otherhand, gcd(j,a) > 1 (so that a divides
j), then we can write bn = 1 + lam(a,b). Since n divides φ(a) = a − 1 and, via
Proposition2.1,wemayassumethatnisodd,wehaven≤ a−1 andso
2
am(a,b) <bn ≤b a−
2
1.
Itfollowsthat
(cid:4) (cid:5)
a−1logb
(4.7) m(a,b)<max 2, .
2 loga
Now
a−1logb
≥2
2 loga
fora ≥ 7prime,unlessb = 2and7 ≤ a ≤ 17or(a,b) = (7,3). FromProposi-
tion2.1,if(a,b) (cid:12)= (7,2),sinceax1 > c ≥ ba,(4.7)impliesthatx
1
> 2m(a,b)and
thusLemma4.1yields
y 2 >ax1 −m(a,b) ≥a x1 2 +1.

912 MichaelA.Bennett
Applyingtheargumentsimmediatelyprecedingandfollowing(4.6),weobtain y2 <
loga
3295.Ifa≥47,thisimpliesthatx ≤4,contradictingx >2m(a,b)≥4.Similarly,
1 1
wehavex ≤ 9(ifa = 7),x ≤ 7(if11 ≤ a ≤ 13),x ≤ 6(if17 ≤ a ≤ 19)and
1 1 1
x
1
≤ 5(if23 ≤ a ≤ 43). Sinceax1 > c ≥ ba,wederivetheinequalitiesb ≤ 12(if
a=7),b≤4(ifa=11),b≤3(ifa=13),b=2(ifa=17or19)andacontradic-
tionforlargervaluesofa.AfterapplyingProposition2.1,wearelefttoconsideronly
thepairs(a,b) = (7,11),(11,3)and(13,3). Ineachcase,wehavem(a,b) = 2and
sotheinequalities
ax1 −m(a,b) <3295loga, ax1 >c ≥ba and x ≥2m(a,b)+1=5
1
leadtoimmediatecontradictions.Finally,ifwesupposethat(a,b)=(7,2),then
(−1)y1 ≡(−1)y2 (mod3),
whichimpliesthaty ≡ y (mod2),contradictingProposition2.1.
1 2
5 Generalizing Terai
In [Te], Terai obtains a result which implies Conjecture 1.2 in case equation (1.1)
has the solution (x,y) = (1,1) and (a,b,c) are relatively prime, positive integers
with a ≥ 2 and b ≥ 1697c. In this section, we will generalize this to include the
possibility that gcd(a,b) > 1 and eliminate any suppositions about the size of the
smallestsolution(x,y).
Supposethata,bandcarepositiveintegers,witha,b≥2,forwhichwehavetwo
positivesolutions(x ,y )and(x ,y )to(1.1),withx <x and
1 1 2 2 1 2
by2 >by1 ≥6000c1/δ∗(a,b),
where
δ∗ (a,b)=max{δ(a,b),1−δ(a,b)}.
Letusdefine,asinSection1,a andb tobethelargestpositiveintegraldivisorsof
0 0
a and b, respectively, relatively prime to b and a, respectively. From (4.2) and the
argumentsprecedingit,wehavethat(a/a
0
)x2 dividescandso
c≥a(1−δ(a,b))x2 .
Since
(5.1) ax1 >by1 >6000c1/δ∗(a,b),
itfollowsthat (cid:20) (cid:21)
1−δ(a,b)
x > x .
1 δ∗(a,b) 2
From x > x and the definition of δ∗ (a,b), we thus have δ(a,b) > 1/2 and so
2 1
δ∗(a,b)=δ(a,b).From(4.1),
(a/a )x1 =(b/b )y1
0 0

OnSomeExponentialEquationsofS.S.Pillai 913
andsoby1 >6000c,ax1 =by1 +candax2 −x1 ≡1(modby1)togetherimplythat
0
6000 6000
ax2 −x1 >by1 > ax1 = a δ(a,b)x1 .
0 6001 0 6001
Wemaythereforeconcludethat
(cid:20) (cid:21) log(6001/6000)
(5.2) x > 1+δ(a,b) x − .
2 1
loga
Sinceδ(a,b) > 1/2,aandbarenecessarilymultiplicativelyindependentandwe
mayagainapplyLemma3.1toΛ =x loga−y logb,wherewetake
2 2 2
D=1, α =b, α =a, b = y , b =x , a =(ρ+1)logb, a =(ρ+1)loga.
1 2 1 2 2 2 1 2
Choosingρ=4.7and
(cid:4) (cid:3) (cid:6) (cid:5)
x
h=max 9.45,log 2 +0.79 .
logb
weargueasinSection3(with 1 + 1 and 1 maximalfor(a,b) = (6,2),whence
C <0.65).Ourconclusionist a h 1 at,i a f 2 a1a2
0
(cid:3) (cid:6)
x
h=log 2 +0.79,
logb
whence
x
(5.3) 2 >5767,
logb
wehave (cid:3) (cid:3) (cid:6) (cid:6)
x log(6c/5) x 2
2 < +23.1 log 2 +2.4 .
logb logalogb logb
From(5.1),
c<6000 δ(a,b)a δ(a,b)x1
andso,combiningthiswith(5.2)andusingthatδ(a,b)>1/2,wefindthat
x log(6c/5) 1 x
2 − > 2 ,
logb logalogb 1+δ(a,b)logb
whereby
(cid:3) (cid:3) (cid:6) (cid:6)
x (cid:20) (cid:21) x 2
2 <23.1 1+δ(a,b) log 2 +2.4 .
logb logb
Sinceδ(a,b)≤1,thiscontradicts(5.3).Itfollowsthat
(cid:3) (cid:6)
x
log 2 +0.79<9.45,
logb

| 914 |     |     |     |     |     |     |     |     | MichaelA.Bennett |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------- | --- |
or
x
|     |     |     |     |     |     | 2 <5768. |     |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- |
logb
Ontheotherhand,(3.2)and(3.3)implythat
|     |     |     |     |     | x    | 1   | by1    |     |     |     |
| --- | --- | --- | --- | --- | ---- | --- | ------ | --- | --- | --- |
|     |     |     |     |     | 2 >  | >   | >6000, |     |     |     |
|     |     |     |     |     | logb | Λ   | c      |     |     |     |
1
whichyieldsthedesiredcontradiction.
| 6   | Small | Values | of  | c   |     |     |     |     |     |     |
| --- | ----- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Inthissection,wewillproveConjecture1.2forall1≤c≤100,includingcaseswith
gcd(a,b)>1.Ourproofwill,incontrasttothoseofLeveque[Lev]andCassels[Ca]
|     | forc | =1,relyuponlowerboundsforlinearformsinlogarithms. |     |     |     |     |     |     | Itdoesnotappear |     |
| --- | ---- | ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --------------- | --- |
tobearoutinemattertoextendtheirargumentstolargervaluesofc.
|     |     | Supposefirstthatgcd(a,b) |     |     | = 1andthatwehavetwopositivesolutions(x |     |     |     |     | ,y ) |
| --- | --- | ------------------------ | --- | --- | -------------------------------------- | --- | --- | --- | --- | ---- |
1 1
|     |       | ,y  |                  |     | <x       | <      |                                   |     |     |     |
| --- | ----- | --- | ---------------- | --- | -------- | ------ | --------------------------------- | --- | --- | --- |
|     | and(x | 2   | 2 )to(1.1),withx |     | 1 2 andy | 1      | y 2 .Onceagain,applyingLemma3.1to |     |     |     |
|     |       |     |                  |     | Λ =x     | loga−y | logb,                             |     |     |     |
|     |       |     |                  |     | 2        | 2      | 2                                 |     |     |     |
wemaychooseρ=5.11and
|     |     |     |     |     | (cid:4) |     | (cid:3) (cid:6) |     | (cid:5) |     |
| --- | --- | --- | --- | --- | ------- | --- | --------------- | --- | ------- | --- |
x
|     |     |     |     | h=max | 8.56,log |     | 2   | +0.773 | .   |     |
| --- | --- | --- | --- | ----- | -------- | --- | --- | ------ | --- | --- |
logb
|     | Ifwehave |     |     |     |     | (cid:3) | (cid:6) |     |     |     |
| --- | -------- | --- | --- | --- | --- | ------- | ------- | --- | --- | --- |
x
|     |     |     |     |     | h=log |     | 2 +0.773, |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --------- | --- | --- | --- |
logb
then
|     |     |     |     |     |     | x 2 >2409 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |
(6.1)
logb
|     |               |     | 1   | 1     | 1 aremaximalfor(a,b)=(7,2),C |     |     |     | <0.556.Applying |     |
| --- | ------------- | --- | --- | ----- | ---------------------------- | --- | --- | --- | --------------- | --- |
|     | andthus,since |     |     | + and |                              |     |     |     | 0               |     |
|     |               |     | a1  | a2    | a1a2                         |     |     |     |                 |     |
Lemma3.1,weconcludethat
|     |     |     |       |           | (cid:3) | (cid:3) | (cid:6)  | (cid:6) |           |     |
| --- | --- | --- | ----- | --------- | ------- | ------- | -------- | ------- | --------- | --- |
|     |     |     |       |           |         |         | x        | 2       |           |     |
|     |     |     | log|Λ | |>−22.997 |         |         | 2 +2.405 |         | logalogb. |     |
|     |     |     |       | 2         |         | log     |          |         |           |     |
logb
Combiningthiswith(3.2),wefind,sincea≥6,that
|     |     |     |     |           |         |     | (cid:3) (cid:3) | (cid:6)    | (cid:6) |     |
| --- | --- | --- | --- | --------- | ------- | --- | --------------- | ---------- | ------- | --- |
|     |     |     |     | log(6c/5) |         |     |                 |            | 2       |     |
|     |     |     | x   | 2 <       | +22.997 |     |                 | x 2 +2.405 | .       |     |
log
|     |         |     | logb                                | logalogb |     |         |         | logb    |         |     |
| --- | ------- | --- | ----------------------------------- | -------- | --- | ------- | ------- | ------- | ------- | --- |
|     | From1≤c |     | ≤100andlogalogb≥log7log2,wethushave |          |     |         |         |         |         |     |
|     |         |     |                                     |          |     | (cid:3) | (cid:3) | (cid:6) | (cid:6) |     |
2
|     |     |     |     | x               |     |     | x    |          |     |     |
| --- | --- | --- | --- | --------------- | --- | --- | ---- | -------- | --- | --- |
|     |     |     |     | 2 <3.715+22.997 |     |     | log  | 2 +2.405 | ,   |     |
|     |     |     |     | logb            |     |     | logb |          |     |     |

OnSomeExponentialEquationsofS.S.Pillai 915
contradicting(6.1).Itfollowsthat
(6.2)
by1
<
x
2 <2410.
c logb
For each value of 1 ≤ c ≤ 100, this provides an upper bound upon by1 and, via
ax1 =by1 +c,uponax1. TocompletetheproofofTheorem1.5forrelativelyprimea
andb,wewillargueasinSection3.Letusfirstsupposethat
by2loga
>2,
cy
2
so that x2 is a convergent in the simple continued fraction expansion to logb, say
y2 loga
x2 = pr.Infact,wemusthavex = p andy =q .Ifnot,thengcd(x ,y )=d>1
a y n 2 dso q , r writingx =dxandy = 2 dy, r 2 r 2 2
2 2
(cid:22)d−1
ax2 −by2 =(ax−by)· aixb(d−i−1)y =c.
i=0
Itfollowsthat
(cid:22)d−1
(6.3) aixb(d−i−1)y ≤c.
i=0
Ifx
1
= 1, thisisanimmediatecontradiction, since a > a−by1 = c. Similarly, if
x
1
= 2,wehavex
2
≥ 3andsoa(d−1)x > a2−by1. Wemaythusassumethatx
1
≥ 3
(so thatx ≥ 4). If d = 2 andx = 4, wehave y ≥ 6, wherebyinequality (6.3)
2 2 2
implies that a2 + b3 ≤ c ≤ 100. Since we assume that a and b are not perfect
powers, with gcd(a,b) = 1, Proposition 2.1 implies (a,b) = (7,2), contradicting
0 < a4 −by2 ≤ 100. If d = 2 and x
2
≥ 6, then y
2
≥ 4 and so a3 +b2 ≤ 100,
contradictinga≥6.Finally,ifd≥3andx ≥4,then(d−1)x≥3andsoa3 <100,
2
againcontradictinga≥6.
Wethushave
by2loga bqrloga
(6.4) a > −2= −2.
r+1
cy cq
2 r
Foreachpair(a,b)underconsideration,wecomputetheinitialtermsinthecontin-
uedfractionexpansionsto logb viaMapleVandchecktoseeifthereexistsaconver-
loga
gent p /q with p < 2410logb, p ≥ 2, q ≥ 3 and related partial quotient a
r r r r r r+1
satisfying(6.4). Thisisarelativelysubstantialcalculation,asthereareroughlyseven
millionpairs(a,b)totreat. Wefindthatthenumerators p satisfy p > 2410logb,
r 16
with precisely three exceptions corresponding to (a,b) = (98,17),(108,53) and
(165,91). In the first of these, we have p > 2410logb, while in the second and
18
third, wehave p > 2410logb. Thelargestpartial quotientweencounter,associ-
17
atedwithaconvergentforwhich p < 2410logb,isa = 15741332,corresponding
r 8

916 MichaelA.Bennett
to(a,b)=(1968,1937)(thiscontradicts(6.4),however). Infact,theonly(a,b)not
excludedbyProposition2.1forwhichwefindconvergentsandpartialquotientssat-
isfying all the desiredpropertieshave either(p ,q ) = (2,3)or are as given in the
r r
followingtable:
a b r a p q c
r r r
23 2 4 10 2 9 15,17,19,21
45 2 3 30 2 11 29,37,41,43
91 2 4 31 2 13 87,89
13 3 4 79 3 7 10,88
(6.5) 47 3 4 54 2 7 22,38,44
421 3 4 1034 2 11 94
56 5 4 228 2 5 11,31,51
130 7 4 175 2 5 93
6 11 3 21 4 3 95
3 13 3 79 7 3 14,68,74.
SinceatheoremofMordell[Mo]ensuresthattheDiophantineequation
a−b=a2−b3
haspreciselythesolutions
(a,b)∈{(−14,6),(−2,2),(0,−1),(0,0),(0,1),(1,−1),(1,0),
(1,1),(3,2),(15,6)},
wemayrestrictattentionto(a,b,c)in(6.5). Itiseasilycheckedthatamongstthese,
thereexistpositiveintegersx < p andy <q with
1 r 1 r
apr −bqr =ax1 −by1 >0
onlyfor(a,b,c)=(91,2,89)and(13,3,10).
Nextsupposethat
by2loga
(6.6) ≤2.
cy
2
Sincea ≥ 6, y ≥ 3and1 ≤ c ≤ 100,wethushave2 ≤ b ≤ 7. Moreprecisely,if
2
b = 7,itfollowsthat y
2
= 3and y
1
= 1,wherebyax1 divides48. Thisimpliesthat
c ≤ 41,contradicting(6.6). Similarly,ifb = 6, y
2
= 3, y
1
= 1,35isdivisiblebyax1
andsoc ≤29,againcontraryto(6.6).Ifb=5,y
1
=1,y
2
=3or4andax1divides24
or124,respectively. Wethushaveax1 ∈ {6,12,24}if y
2
= 3orax1 ∈ {31,62,124},
ify =4,ineachcasecontradicting(6.6).Ifb=3,thenProposition2.1impliesthat
2
wemayassumea ≥ 10,so(6.6)andc ≤ 100yield y
2
≤ 5,whenceax1 divides8(if
(y ,y ) = (1,3)),26(if(y ,y ) = (1,4)or(2,5))or80(if(y ,y ) = (1,5)). The
1 2 1 2 1 2
firstoftheseisexcludedbyProposition2.1,thesecondandthirdbyinequality(6.6).

OnSomeExponentialEquationsofS.S.Pillai 917
If b = 2, a ≥ 7 and so y
2
≤ 10. It follows that ax1 divides 2y2 −y1 − 1, where
2≤ y −y ≤9.Froma≥6and
2 1
a2 ≤ax2 ≤2y2 +100≤1124,
wherebya ≤ 33,wehavethatax1 isequaltooneof7(with y
2
− y
1
∈ {3,6,9}),15
(y − y ∈ {4,8}),17(y − y = 8),21(y − y = 6)or31(y − y = 5). The
2 1 2 1 2 1 2 1
cases ax1 = 17 and 21 immediately contradict (6.6). If ax1 = 7 then (6.6) implies
(y
1
,y
2
)=(1,4)sothat7x2 =21.Similarly,ax1 =15leadsto15x2 =45andax1 =31
implies31x2 =93.ThesecontradictionscompletetheproofofTheorem1.5forpairs
(a,b)withgcd(a,b)=1.
Finally,weturnourattentiontotriples(a,b,c)withgcd(a,b) > 1and1 ≤ c ≤
100.Iftheequationathandhastwopositivesolutions,then,from
ax1(ax2 −x1 −1)=by1(by2 −y1 −1),
iford a=αandord b=β,equations(4.1)and(4.2)arenecessarilysatisfied. For
p p
fixedc,thisyieldsboundsuponαandx ,andhenceuponx ,y andβ.Since
2 1 1
(6.7) y β ≥x α+1,
2 2
theequation
(6.8) (by1 +c) x x 2 1 −by2 =c
providesexplicitboundsuponband,viaax1 =by1 +c,upona.
Bywayofexample,wewillgiveourargumentsindetailforc =4,8and9,noting
thatweneednotconsidersquarefreevaluesofc.Ifc =4,thengcd(a,b)>1implies
gcd(a,b)=2andso,from(4.2),x =2andα=1.Equation(4.1)thusimpliesthat
2
x = y =β =1andso,from(6.7)and(6.8),
1 1
(b+4)2−b3 ≥4.
This implies that b ≤ 3. Since 2 divides b, it follows that b = 2. We thus have
2y2 =32andsoy
2
=5,correspondingto6−2=62−25 =4.
Ifc =8,wehave,ifgcd(a,b)>1,thatgcd(a,b)=2,x α=3(sothatx =3and
2 2
α=1)andx ∈{1,2}.Inthefirstcase(wherewehave y =β =1),weareledto
1 1
(b+8)3−b4 ≥8,
wherebyb≤7.Sinceord b=β =1,inthissituation,wethushaveb=2orb=6,
2
whence2y2 =992or6y2 =2736,bothcontradictions. If,instead,x
1
=2,then(4.1)
impliesthaty β =2.Incasey =1,wehave,fromy ≥2y +1,
1 1 2 1
(b+8)3/2−b3 ≥8,

| 918 |                                                     |       |             |     |                 |           |           |                  | MichaelA.Bennett |            |
| --- | --------------------------------------------------- | ----- | ----------- | --- | --------------- | --------- | --------- | ---------------- | ---------------- | ---------- |
|     | andsob≤3,contradictingβ                             |       |             |     | =2.Ify          | =2,y      | ≥5and     |                  |                  |            |
|     |                                                     |       |             |     | 1               | 2         |           |                  |                  |            |
|     |                                                     |       |             |     | (b2+8)3/2−b5    |           | ≥8,       |                  |                  |            |
|     | whence                                              | b ≤ 2 | (so that    | b = | 2). Since       | 12 is not | a square, | we               | conclude         | that equa- |
|     | tion(1.1)hasatmostonepositivesolution(x,y)providedc |       |             |     |                 |           |           | =8andgcd(a,b)>1. |                  |            |
|     |                                                     |       |             |     | = 9withgcd(a,b) |           | >         |                  |                  | = =        |
|     | Similarly,                                          | if    | weconsiderc |     |                 |           | 1,        | thennecessarilyx |                  | y          |
|     |                                                     |       |             |     |                 |           |           |                  |                  | 1 1        |
|     | α=β =1andx                                          |       | =2,sothat   |     |                 |           |           |                  |                  |            |
2
|     |                                          |                                |           |                                              | (b+9)2−b3 | ≥9.                                    |                               |     |                     |         |
| --- | ---------------------------------------- | ------------------------------ | --------- | -------------------------------------------- | --------- | -------------------------------------- | ----------------------------- | --- | ------------------- | ------- |
|     | Thisimpliesthatb                         |                                | ≤         | 6. Since3dividesb,wearethusleftwiththecasesb |           |                                        |                               |     |                     | = 3and  |
|     | b = 6.                                   | Intheformer,(6.8)yields3y2     |           |                                              | =         | 135,acontradiction,whilethelatterleads |                               |     |                     |         |
|     | =                                        | 216;i.e.,totheknownexample15−6 |           |                                              |           |                                        | = 152−63                      | =   |                     |         |
|     | to6y2                                    |                                |           |                                              |           |                                        |                               |     | 9. Arguingsimilarly |         |
|     | fortheremaining36non-squarefreevaluesofc |                                |           |                                              |           |                                        | ≤ 100,wefindnootheradditional |     |                     |         |
|     | (a,b,c)                                  |                                |           |                                              |           |                                        |                               |     | gcd(a,b)            | >       |
|     | triples                                  |                                | for which | (1.1)                                        | has two   | positive                               | solutions                     | and |                     | 1. This |
completestheproofofTheorem1.5.
| 7   | Prime Values |     | of a |     |     |     |     |     |     |     |
| --- | ------------ | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
Intheprevioussection,westudiedtheproblemofdeducingConjecture1.2forfixed
valuesofc.Essentially,weusedthefactthatTheorem1.4enablesonetoboundaand
|     | bexplicitlyintermsofc. |     |     | Ifinstead,wesupposethataisfixed(wherecispositive), |     |     |     |     |     |     |
| --- | ---------------------- | --- | --- | -------------------------------------------------- | --- | --- | --- | --- | --- | --- |
wecannotusuallyobtainsuchboundsuponc,solelyintermsofa.Inthespecialcase
|     | wherea | = 2,however,Conjecture1.2isaconsequenceofProposition2.1. |     |     |     |     |     |     |     | Wewill |
| --- | ------ | -------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ------ |
nowextendthistoincludeallprimesoftheforma=2n+1,forn∈N.Unfortunately,
thisis,inalllikelihood,justtheset
a∈{3,5,17,257,65537}
|     | (i.e., the                        | known | Fermat | primes). | From | Proposition                          | 2.1, | if a is | prime | and s is the |
| --- | --------------------------------- | ----- | ------ | -------- | ---- | ------------------------------------ | ---- | ------- | ----- | ------------ |
|     | smallestpositiveintegersuchthatbs |       |        |          | ≡    | 1(moda),thenConjecture1.2obtainspro- |      |         |       |              |
videdsiseven.Theorem1.6willthereforefollowfromshowingthatalikeconclusion
|     |                                                           | =   |                            |     |     | ≥   |                |     | ≡         |           |
| --- | --------------------------------------------------------- | --- | -------------------------- | --- | --- | --- | -------------- | --- | --------- | --------- |
|     | isvalidfors                                               |     | 1. Wesuppose,then,thata    |     |     |     | 3isprimeandb   |     | 1(moda).  | Fur-      |
|     | ther,assume,asusual,thatwehavedistinctpositivesolutions(x |     |                            |     |     |     |                |     | ,y )and(x | ,y )to    |
|     |                                                           |     |                            |     |     |     |                |     | 1 1       | 2 2       |
|     |                                                           | >   |                            |     |     | =   | jawithgcd(j,a) |     | =         |           |
|     | (1.1),withx                                               | 2   | x 1 . FromSection4,eitherb |     |     |     | 1+             |     |           | 1(whereby |
1+lam(a,b)
|     | n(a,b) = | a and | m(a,b)             | = 2) | or b = |     | for       | some positive | integerl        | with |
| --- | -------- | ----- | ------------------ | ---- | ------ | --- | --------- | ------------- | --------------- | ---- |
|     | gcd(l,a) | = 1.  | Inthefirstcase,ax1 |      | > by1  | ≥ b | > aandsox | ≥             | 2. Lemma4.1thus |      |
1
|     |                 |     | −1      | −                 |                          |          |     | >   | > am(a,b), |        |
| --- | --------------- | --- | ------- | ----------------- | ------------------------ | -------- | --- | --- | ---------- | ------ |
|     | impliesthatax1  |     | divides | y                 | y . Inthesecond,sinceax1 |          |     |     | b          | wehave |
|     |                 |     |         | 2                 | 1                        |          |     |     |            |        |
|     | x ≥m(a,b)+1andy |     |         | −y divisiblebyax1 |                          | −m(a,b). |     |     |            |        |
|     | 1               |     |         | 2 1               |                          |          |     |     |            |        |
≥2410logb,that
|     | Arguingasinprevioussections,wefind,ifx |      |          |          |          | 2       |          |         |         |     |
| --- | -------------------------------------- | ---- | -------- | -------- | -------- | ------- | -------- | ------- | ------- | --- |
|     |                                        |      |          | (cid:20) | (cid:21) |         |          |         |         |     |
|     |                                        |      |          |          |          | (cid:3) | (cid:3)  | (cid:6) | (cid:6) |     |
|     |                                        |      |          | ac/(a−1) |          |         |          |         |         | 2   |
|     |                                        | x 2  | log      |          |          |         |          | x 2     |         |     |
|     | (7.1)                                  |      | <        |          | +22.997  |         | log      | +2.405  |         | .   |
|     |                                        | logb |          | logalogb |          |         | logb     |         |         |     |
|     | Sincec <ax1,                           |      |          |          |          |         |          |         |         |     |
|     |                                        |      | (cid:20) | (cid:21) |          |         |          |         |         |     |
|     |                                        |      | ac/(a−1) |          | log(3/2) |         |          |         |         |     |
|     |                                        |      | log      |          |          |         | x        |         | x       |     |
|     | (7.2)                                  |      |          |          | <        | +       | 1 <0.19+ |         | 1 .     |     |
|     |                                        |      | logalogb |          | log3log7 |         | logb     |         | logb    |     |

| OnSomeExponentialEquationsofS.S.Pillai |               |                           |                   |       |               |     |             |         | 919       |
| -------------------------------------- | ------------- | ------------------------- | ----------------- | ----- | ------------- | --- | ----------- | ------- | --------- |
| Let us                                 | first suppose | that                      | b =               | 1+ ja | with gcd(j,a) |     | = 1 (so     | that we | may write |
| −                                      | =             | −1                        |                   |       |               | ≥   | =           |         | ≥         |
| y y                                    | tax1          | fort apositiveintegerandx |                   |       |               | 2). | Ifx 2,thenb |         | 7,with    |
| 2 1                                    |               |                           |                   |       |               | 1   | 1           |         |           |
| (7.1)and(7.2),contradictsx             |               |                           | ≥2410logbandhence |       |               |     |             |         |           |
2
|       |     | y   | x   |       |     |              |     |     |     |
| ----- | --- | --- | --- | ----- | --- | ------------ | --- | --- | --- |
| (7.3) |     | 2 < | 2   | <2410 | or  | y <2410loga. |     |     |     |
2
|         |          | loga | logb  |                                        |     |     |     |     |     |
| ------- | -------- | ---- | ----- | -------------------------------------- | --- | --- | --- | --- | --- |
| Fromb > | a,wehave | y =  | 1,1 ≤ | j ≤ a−1and,viaProposition2.1,mayassume |     |     |     |     |     |
1
| that y iseven(so |     | thatt isodd). |     | Itfollowsthatx |     | isodd, | sinceotherwise, |     | writing |
| ---------------- | --- | ------------- | --- | -------------- | --- | ------ | --------------- | --- | ------- |
| 2                |     |               |     |                |     | 2      |                 |     |         |
| =2xandy          |     | =2y,          |     |                |     |        |                 |     |         |
x
| 2              | 2             |               |                        |               |             |                            |           |          |          |
| -------------- | ------------- | ------------- | ---------------------- | ------------- | ----------- | -------------------------- | --------- | -------- | -------- |
|                |               | a2−b=a2x−b2y  |                        |               | ≥ax+by      |                            | >a2.      |          |          |
| We may         | thus restrict | attention     | to                     | those         | pairs (a,b) | for                        | which the | smallest | positive |
| integerswithas |               | ≡             |                        |               |             |                            |           |          |          |
|                |               | 1(modb)isodd. |                        | Inparticular, |             | thisenablesustosupposethat |           |          |          |
| < <            | a−1,          |               | ≡ 1(moda2−a+1)impliess |               |             |                            | ≡         |          | ≡        |
| 1 j            |               | sinceas       |                        |               |             |                            | 0(mod6),  |          | whileas  |
1(moda+1)impliess≡0(mod2).Further,consideringtheequation
| (7.4)           |       | a2−(1+                                           |         | ja)=ax2 | −(1+      | ja)y2 |           |     |            |
| --------------- | ----- | ------------------------------------------------ | ------- | ------- | --------- | ----- | --------- | --- | ---------- |
|                 |       |                                                  |         |         | (cid:12)≡ |       | (cid:12)≡ |     |            |
| modulo          | 3 and | modulo 8                                         | implies | that a  | 2(mod3),  |       | b 2(mod3) |     | and either |
| a− j ≡1(mod8)or |       | j ≡−1(mod8).Similarly,workingmoduloa4,wefindthat |         |         |           |       |           |     |            |
(1+ta)
|     |     |     | tj2a+1+tj |     | ≡0(moda2). |     |     |     |     |
| --- | --- | --- | --------- | --- | ---------- | --- | --- | --- | --- |
(7.5)
2
|                |     |           |         |       |       | <   | −               |     | ≥         |
| -------------- | --- | --------- | ------- | ----- | ----- | --- | --------------- | --- | --------- |
| In particular, | a   | divides 1 | +tj and | thus, | since | j   | a 1, it follows |     | that t 3. |
Inequality(7.3)thusyieldsta<2410loga,whence3≤a≤7121.Foreachprimea
| between3and7121,wesearch,viaMapleV,forintegers |     |     |     |     |     |     | jandt (i.e.,forquadruples |     |     |
| ---------------------------------------------- | --- | --- | --- | --- | --- | --- | ------------------------- | --- | --- |
(a,b,c,y ))whichsatisfytheaboveelementaryconstraints.Wefindnone.
2
| Wearguesimilarlyforlargervaluesofx |     |     |     |     | ,whereweagaindeduce |     |     |     |     |
| ---------------------------------- | --- | --- | --- | --- | ------------------- | --- | --- | --- | --- |
1
−1
| (7.6) |     |     | ax1 | < y | <2410loga, |     |     |     |     |
| ----- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- |
2
| sothat3≤x | ≤8and3≤a≤103.Wesearchforquadruples(a,b,c,y |     |     |     |     |     |     |     |     |
| --------- | ------------------------------------------ | --- | --- | --- | --- | --- | --- | --- | --- |
)satisfying
|      | 1      |         |           |      |                       |     |     |     | 2   |
| ---- | ------ | ------- | --------- | ---- | --------------------- | --- | --- | --- | --- |
| b=1+ | ja,y = | y +tax1 | −1,c =ax1 | −by1 | and,analogousto(7.5), |     |     |     |     |
2 1
|     |     | (tax1 −1+2y | −1) |     |     |     |     |     |     |
| --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
1
|     |     |     |     | tj2a+1+tj |     | ≡0(moda2). |     |     |     |
| --- | --- | --- | --- | --------- | --- | ---------- | --- | --- | --- |
2
| Here, jandt | areintegerswithgcd(j,a)=1,t |     |      |     | oddand |      |         |     |     |
| ----------- | --------------------------- | --- | ---- | --- | ------ | ---- | ------- | --- | --- |
|             |                             |     | x1−  | y1, |        | 24 1 | 0 lo ga |     |     |
|             |                             | 1≤  | j ≤a | y1  | 1≤t    | <    | .       |     |     |
|             |                             |     |      |     |        | a    | x − 1   |     |     |
1
| For each | of these | quadruples, | we  | obtain | congruence |     | conditions | upon | x such that |
| -------- | -------- | ----------- | --- | ------ | ---------- | --- | ---------- | ---- | ----------- |
2
| ax2 = by2                   |                                        |     |     |                                          |     |     | ∈ {3,4,5,7,11,13}. |     |     |
| --------------------------- | -------------------------------------- | --- | --- | ---------------------------------------- | --- | --- | ------------------ | --- | --- |
|                             | +c,byconsideringtheequationmodulomform |     |     |                                          |     |     |                    |     | In  |
| conjunctionwiththefactthatx |                                        |     | ≡x  | (mods)wheresisthesmallestpositiveinteger |     |     |                    |     |     |
2 1

920 MichaelA.Bennett
suchthatas ≡ 1(modb),theseconditionsleadtocontradictionsinallcasesexcept
(a,b,c,y ) = (79,243321,249718,6242). For this quadruple (a,b,c,y ), we have
2 2
by2 +c(cid:12)≡0(moda6),andhenceconcludeasdesired.
Now,letusturnourattentiontothoseb≡1(moda)oftheformb=1+lam(a,b),
forl∈Nwithgcd(l,a)=1.Asmentionedpreviously,wemaywritex =m(a,b)+k
1
and y − y =tak,wherekandt arepositiveintegersandm(a,b) < logb. Again,if
2 1 loga
x ≥2410logb,wehave(7.1)and,from(7.2),
2
(cid:20) (cid:21)
log ac/(a−1) x 1 k
(7.7) <0.19+ 1 <0.19+ + .
logalogb logb loga logb
Sincey >ak,b>am(a,b)and x2 > y2 ,wefindthat
2 logb loga
(7.8) x >m(a,b)ak.
2
Combining(7.1),(7.7)and(7.8),froma≥3,wefindthatx <2410logb,contrary
2
toourassumptions.Itfollowsthatnecessarilyy <2410loga.
2
Considernowequation(1.1),or,inourcase,
(7.9) am(a,b)+k−(1+lam(a,b))y1 =ax2 −(1+lam(a,b))y2 .
Since(3.5)impliesax2 −x1 >by1,wehave
x >(y +1)m(a,b)+k≥2m(a,b)+k,
2 1
andso,expanding(7.9)bythebinomialtheorem,wefindthat
(cid:3)(cid:3) (cid:6) (cid:3) (cid:6)(cid:6)
(cid:22)y2
y y
am(a,b)+k+ 2 − 1 lrarm(a,b) ≡0(moda2m(a,b)+k).
r r
r=1
Sincey
2
−y
1
=tak,(cid:1)if
(cid:20)
α
(cid:21)
isth
(cid:20)
el
(cid:21)
a(cid:2)rgestnonnegativeintegersuchthata α dividesr!,we
findthata β divides y2 − y1 arm(a,b),forr ≥3,where
r r
r
β ≥rm(a,b)+k−α>rm(a,b)+k− >2m(a,b)+k.
a−1
From (cid:3) (cid:6) (cid:3) (cid:6)
y y (y +y −1)
2 − 1 = 1 2 tak,
2 2 2
weconcludethat
(7.10)
1+tl≡0(modam(a,b)).
Further,b=1+lam(a,b) <ax1 =am(a,b)+k,wherebyl <akandsotheabovecongru-
enceimpliestheinequality y −y +1>am(a,b).Weconclude,therefore,that
2 1
(7.11) amax{m(a,b),k} < y <2410loga,
2

| OnSomeExponentialEquationsofS.S.Pillai |     |     |     |     |     |     |     |     | 921 |
| -------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
whence3≤a≤103,1≤k≤7and2≤m(a,b)≤7.
≤ ≤
| To eliminate            | the | remaining | possibilities, |          | we begin           | by supposing |     | that 23 | a      |
| ----------------------- | --- | --------- | -------------- | -------- | ------------------ | ------------ | --- | ------- | ------ |
| 103,whence,from(7.11),1 |     |           | ≤ k ≤          | 2,m(a,b) | = 2,andnecessarily |              |     | y = 1.  | Again, |
1
| since we                                           | may assume | that | y 2 is even, | necessarily | x 2                               | is odd.                | There | are precisely | 69  |
| -------------------------------------------------- | ---------- | ---- | ------------ | ----------- | --------------------------------- | ---------------------- | ----- | ------------- | --- |
| triples(a,t,l)fortheprimesaunderconsiderationwitht |            |      |              |             |                                   | oddandsatisfying(7.10) |       |               |     |
| and(7.11)(30withk                                  |            | =    | 1and39withk  | =           | 2). Fortheexamplescorrespondingto |                        |       |               |     |
| k=1,wededuceacontradictiontotheparityofx           |            |      |              |             |                                   |                        |       |               | =   |
byconsideringtheequationax2
2
| by2 +cmodulooneof3,4,5or7,unless(a,b,c,y |     |     |     |     | )   | =(59,83545,121834,8556)or |     |     |     |
| ---------------------------------------- | --- | --- | --- | --- | --- | ------------------------- | --- | --- | --- |
2
(83,385785,186002,10210),wherealikecontradictionisobtainedmodulo13and
|                                                 |                     |     |     | =   |                          |                        |     | ∈   |       |
| ----------------------------------------------- | ------------------- | --- | --- | --- | ------------------------ | ---------------------- | --- | --- | ----- |
| 11,respectively.                                | Fortheexampleswithk |     |     |     | 2,wehavethatthesmallests |                        |     |     | Nwith |
| as ≡ 1(modb)iseven(again,contrarytothefactthatx |                     |     |     |     |                          | isodd)forallbutthecase |     |     |       |
2
(a,b,c,y )=(23,25393,254448,5820),whichleadstoacontradictionmodulo3.
2
| (cid:20) Wemayth(cid:21)ussupposethat3≤a≤19.Itiseasytoseethatwehavey |     |     |     |     |     |     |     | =1unless |     |
| -------------------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | -------- | --- |
1
a,m(a,b),k
isintheset
{(3,2,3),(3,3,4),(5,2,3),(3,2,4),(3,3,5),(5,2,4),(3,2,5),(3,2,6),(3,2,7)}
|                                        |                |                                                  |                 |         | (cid:20)            |            | (cid:21)    |                |        |
| -------------------------------------- | -------------- | ------------------------------------------------ | --------------- | ------- | ------------------- | ---------- | ----------- | -------------- | ------ |
|                                        |                |                                                  | =               | =       | a,m(a,b),k          |            | = (3,2,5)). |                |        |
| inwhichcasewecanhave                   |                |                                                  | y 1 2(or        | y 1     | 3if                 |            |             |                | Again, |
| we use (7.10)                          | and            | (7.11)                                           | to reduce       | the set | of possible         | quadruples | to          | a manageable   |        |
| level and                              | then eliminate |                                                  | those remaining |         | with local          | arguments  | (though     | we             | could  |
| justaseasilychecktoseeif,inanycase,by2 |                |                                                  |                 |         | +cisaperfectpower). |            |             | Considerations |        |
| modulo3,                               | 4, 5, 7,       | 8, 11and13sufficetodealwithallquadruples(a,b,c,y |                 |         |                     |            |             |                | )other |
2
| than(a,b,c,y | =   | (5,74376,3749,2626)and(17,751401,668456,4914). |     |     |     |     |     |          |     |
| ------------ | --- | ---------------------------------------------- | --- | --- | --- | --- | --- | -------- | --- |
|              | 2 ) |                                                |     |     |     |     |     | Forthese |     |
weobtaincontradictionsmodulo19and16,respectively.Thiscompletestheproofof
Theorem1.6.Corollary1.7isnowimmediateuponnoting,ifa=2k+1isprimewith
k∈N,thatthedesiredresultfollowsfromProposition2.1,unlessb≡1(moda).In
thislattercase,weapplyTheorem1.6toobtainthestatedconclusion.
| 8 Concluding | Remarks |     |     |     |     |     |     |     |     |
| ------------ | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
ArgumentssimilartothoseinthispapermaybeappliedtosharpenresultsofLe[Le]
andShorey[Sh]onthesomewhatmoregeneralDiophantineequation
|     |     |     | rax−sby |     | =c, |     |     |     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
wherea,b,c,randsaregivenpositiveintegers(again,witha,b≥2).Itisalsoworth
notingthatthefinitenessofthelistofexceptionstoConjecture1.2maybeshownto
followinsomewhatnontrivialfashionfromtheabc-conjectureofMasser-Oesterle´.
References
F.BeukersandH.P.Schlickewei,Theequationx+y=1infinitelygeneratedgroups.ActaArith.
[BS]
(2)78(1996),189–199.
| [Ca] J.W.S.Cassels,Ontheequationax−by |     |     |     | =1.Amer.J.Math.75(1953),159–162. |     |     |     |     |     |
| ------------------------------------- | --- | --- | --- | -------------------------------- | --- | --- | --- | --- | --- |
[Ch] E.Z.Chein,Someremarksontheexponentialdiophantineequation.NoticesAmer.Math.Soc.
26(1979),A-426,A-427.
[FA] D.C.FielderandC.O.Alford,Observationsfromcomputerexperimentsonanintegerequation.
In:ApplicationsofFibonaccinumbers,Vol.7(Graz,1996),KluwerAcad.Publ.,Dordrecht,
1998,93–103.

922 MichaelA.Bennett
[He] A.Herschfeld,Theequation2x−3y =d.Bull.Amer.Math.Soc.42(1936),231–234.
[Kh] A.Y.Khinchin,ContinuedFractions.3rdedition,P.NoordhoffLtd.,Groningen,1963.
[Le] M.Le,Anoteonthediophantineequationaxm−byn=k.Indag.Math.(N.S.)3(1992),185–191.
[Lev] W.J.Leveque,Ontheequationax−by =1.Amer.J.Math.74(1952),325–331.
[Mi] M.Mignotte,AcorollarytoatheoremofLaurent-Mignotte-Nesterenko.ActaArith.86(1998),
101–111.
[Mi2] ,Catalan’sequationjustbefore2000.Preprint.
[MP] M.MignotteandA.Petho˝,OntheDiophantineequationxp−x=yq−y.Publ.Math.
43(1999),207–216.
[Mo] L.J.Mordell,Ontheintegersolutionsofy(y+1)=x(x+1)(x+2).PacificJ.Math.13(1963),
1347–1351.
[Pi1] S.S.Pillai,Ontheinequality0<ax−by ≤n.J.IndianMath.Soc.19(1931),1–11.
[Pi2] ,Onax−by =c.J.IndianMath.Soc.(N.S.)2(1936),119–122,and215.
[Pi3] ,OnaX−bY =by±ax.J.IndianMath.Soc.(N.S.)8(1944),10–13.
[Pi4] ,Ontheequation2x−3y =2X+3Y.Bull.CalcuttaMath.Soc.37(1945),18–20.
[Pin] A´.Pinte´r,OnadiophantineproblemofP.Erdo˝s.Arch.Math.61(1993),64–67.
[Po] G.Po´lya,ZurArithmetischeUntersuchungderPolynome.Math.Z.1(1918),143–148.
[Ri] P.Ribenboim,Catalan’sConjecture.AcademicPress,London,1994.
[Sc] R.Scott,Ontheequationspx−by =candax+by =cz.J.NumberTheory44(1993),153–165.
[Sh] T.N.Shorey,Ontheequationaxm−byn=k.Indag.Math.48(1986),353–358.
[ShTi] T.N.ShoreyandR.Tijdeman,ExponentialDiophantineEquations.Cambridge,1986.
[StTi] R.J.StroekerandR.Tijdeman,DiophantineEquations.In:ComputationalMethodsinNumber
Theory,Math.CentreTracts155,Centr.Math.Comp.Sci.,Amsterdam,1982,321–369.
[Te] N.Terai,Applicationsofalowerboundforlinearformsintwologarithmstoexponential
Diophantineequations.ActaArith.90(1999),17–35.
[Ti] R.Tijdeman,OntheequationofCatalan.ActaArith.29(1976),197–209.
DepartmentofMathematics
UniversityofIllinois
Urbana,IL 61801
USA
email: mabennet@math.uiuc.edu