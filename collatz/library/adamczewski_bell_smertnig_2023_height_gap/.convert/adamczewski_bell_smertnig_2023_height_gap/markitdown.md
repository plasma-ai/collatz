J.Eur.Math.Soc.25,2525–2571(2023) DOI10.4171/JEMS/1244
©2022EuropeanMathematicalSociety
PublishedbyEMSPressandlicensedunderaCCBY4.0license
BorisAdamczewski·JasonBell·DanielSmertnig
A height gap theorem for coefficients of Mahler functions
ReceivedMarch31,2020
Abstract. WestudytheasymptoticgrowthofcoefficientsofMahlerpowerserieswithalgebraic
coefficients, as measured by their logarithmic Weil height. We show that there are five different
growth behaviors, all of which being reached. Thus, there are gaps in the possible growths. In
proving this height gap theorem, we find that a k-Mahler function is k-regular if and only if its
coefficientshaveheightinO.logn/.Moreover,wededucethat,overanarbitrarygroundfieldof
characteristic0,ak-Mahlerfunctionisk-automaticifandonlyifitscoefficientsbelongtoafinite
set. As a by-product of our results, we also recover a conjecture of Becker which was recently
settledbyBell,Chyzak,Coons,andDumas.
Keywords. Mahlerfunctions,k-regularsequences,automaticsequences,Weilheights
1. Introduction
The study of power series solutions to linear differential equations with coefficients
in QŒz(cid:141) provides a deep interplay between various fields of mathematics and physics,
includingcombinatoricsandnumbertheory.Forinstance,thestudyofgeneratingseries
inenumerativecombinatoricsbenefitsfromtheusefuldictionarybetweenasymptoticsof
coefficients of D-finite power series and the type of singularities of the corresponding
differential equation (see [27]). More surprisingly, prescribing some kind of arithmetic
behavior for coefficients gives rise to powerful number-theoretical consequences, as
first perceived by Siegel [44] when introducing E- and G-functions, and pursued more
recentlybyAndré[11,12]inhisstudyofarithmeticGevreyseries.
This paper deals with the arithmetic behavior of coefficients of Mahler functions,
or M-functions, which are power series of a very different kind. Unless it is rational,
BorisAdamczewski:UnivLyon,UniversitéClaudeBernardLyon1,CNRSUMR5208,
InstitutCamilleJordan,43blvd.du11novembre1918,69622VilleurbanneCedex,France;
boris.adamczewski@math.cnrs.fr
JasonBell(correspondingauthor):DepartmentofPureMathematics,UniversityofWaterloo,
Waterloo,ON,CanadaN2L3G1;jpbell@uwaterloo.ca
DanielSmertnig:InstituteforMathematicsandScientificComputing,UniversityofGraz,
NAWIGraz,Heinrichstrasse36,8010Graz,Austria;daniel.smertnig@uni-graz.at
MathematicsSubjectClassification(2020):Primary11J81;Secondary39A06,11B85,11G50

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     |     |     | 2526 |
| ----------------------------------- | --- | --- | --- | --- | --- | --- | ---- |
an M-function never satisfies a linear or even an algebraic differential equation [3].
Instead,M-functionsaresolutionstolineardifferenceequationswithcoefficientsinQŒz(cid:141)
|     |     |     | 7!zk,wherek |     | (cid:21)2isanaturalnumber.Precisely, |     |     |
| --- | --- | --- | ----------- | --- | ------------------------------------ | --- | --- |
associatedwiththeMahleroperatorz
apowerseriesf.z/2Q z isak-Mahlerfunction,orforshortisk-Mahler,ifitsatisfies
(cid:74) (cid:75)
anequationoftheform
|                   |                      | p .z/f.z/C(cid:1)(cid:1)(cid:1)Cp |        | .z/f.zkd                             | /D0 |     | (1.1) |
| ----------------- | -------------------- | --------------------------------- | ------ | ------------------------------------ | --- | --- | ----- |
|                   |                      | 0                                 |        | d                                    |     |     |       |
|                   | .z/2QŒz(cid:141)andp |                                   |        | .z/¤0.ApowerseriesisanM-functionifit |     |     |       |
| withp 0 .z/;:::;p | d                    |                                   | 0 .z/p | d                                    |     |     |       |
isak-Mahlerfunctionforsomek.ThestudyofM-functionsandtheirvalueswasinitiated
attheendofthe1920sbyMahler[31–33],whodevelopedanewdirectionintranscenden-
talnumbertheory,nowadaysknownasMahler’smethod.Infact,Mahleronlyconsidered
order one equations, but possibly inhomogeneous and also non-linear ones. The inter-
estforM-functionsofarbitraryorderreallytookonanewsignificanceatthebeginning
of the 1980s after Mendès France popularized among number theorists a result of Cob-
ham[22]statingthatautomaticpowerseriesareM-functions.Afterrecentresults[5,42],
thetranscendencetheoryofM-functionsmirrorsexactlytheoneofE-functions.Beyond
Mahler’smethodandautomatatheory,itisworthmentioningthatM-functionsnaturally
occurasgeneratingfunctionsinvariousothertopicssuchascombinatoricsofpartitions,
numeration,andanalysisofalgorithms.Inparticular,theregularpowerseriesintroduced
by Allouche and Shallit [9] form a distinguished class of M-functions. There is also a
mysteriousinterplaybetweenG-functionsandM-functionsthatdeservesmoreattention.
|     |     |     | P1  | 2   |     | P1  |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
Indeed, for some G-functions a zn Q z , the power series vp .a /zn,
|     |     |     | nD0 | n   |     | nD0 | n   |
| --- | --- | --- | --- | --- | --- | --- | --- |
(cid:74) (cid:75)
where vp .a n / is the p-adic valuation of a n , turns out to be p-Mahler. This is likely
relatedtothefactthatPicard–FuchsdifferentialequationshaveastrongFrobeniusstruc-
ture for almost all primes. In recent years, there is renewed interest in M-functions, as
evidenced by the flourishing literature on this topic. The latter includes discussions on
various perspectives such as transcendence and algebraic independence, combinatorics
andtheoreticalcomputerscience,thestudyofMahler’sequationsandassociatedGalois
theories, and computational aspects. A number of references can be found in the sur-
vey[1].Seealso[3,4,7,16]formorerecentones.
1.1. TheHeightGapTheorem
P1
Letusfirstrecallthatthecoefficientsofak-Mahlerfunction a zn 2Q z satisfy
|     |     |     |     |     | nD0 | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
(cid:74) (cid:75)
somerecurrencerelationoftheform
|     |     |     | s          | d         | s             |     |     |
| --- | --- | --- | ---------- | --------- | ------------- | --- | --- |
|     |     | X   |            | XX        |               |     |     |
|     |     | a D | (cid:0)˛ a | C         | ˇ a ;         |     |     |
|     |     | n   | j          | n(cid:0)j | i;j n(cid:0)j |     |     |
ki
|     |     | jD1 |     | iD1jD0 |     |     |     |
| --- | --- | --- | --- | ------ | --- | --- | --- |
where˛ j andˇ i;j arealgebraicnumbers,andnislargeenough(see(5.1)andLemma3.1).
ItfollowsthatthefieldextensionofQgeneratedbyallcoefficientsa isanumberfield.
n
Inwhatfollows,wewillmeasurethecoefficientsofanM-functionbytheirlogarithmic
Weilheight.

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     |     |     | 2527 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | ---- |
1.1.1. The logarithmic Weil height. For a number field, we normalize the non-trivial
absolute values as in [20]. Thus, for Q and p a prime we let jpj D 1=p; for the
p
archimedean place of Q we use the usual absolute value. For K a number field and a
| placewofK | extendingaplacevofQ,let |          |                      |     |     |     |
| --------- | ----------------------- | -------- | -------------------- | --- | --- | --- |
|           |                         | j˛j WDjN | .˛/j1=ŒKWQ(cid:141): |     |     |     |
|           |                         | w        | Kw=Qv v              |     |     |     |
ThenthesetM ofplacesonK satisfiestheproductformula.For˛ 2Qthelogarithmic
K
absoluteWeilheightisdefinedby
|     |     | h.˛/Dlog | Y max¹1;j˛j | º;  |     |     |
| --- | --- | -------- | ----------- | --- | --- | --- |
v
v2MK
where K is any number field containing ˛. The value h.˛/ in this definition does not
dependonthechoiceofsuchanumberfieldK.Fora=b2QX¹0ºwitha,b2Z,b¤0,
andgcd.a;b/D1,
h.a=b/Dlogmax¹jaj;jbjº:
FormorepropertiesofthelogarithmicWeilheight,aswellasforcomparisonwithother
notionsofheight,wereferthereaderto[45,Chapter3].
1.1.2. Landau notation. Let .a n / n(cid:21)0 be a sequence of non-negative real numbers and
.b / be a sequence of eventually positive real numbers. As usual, the notation a 2
| n n(cid:21)0 |     |     |     |     |     | n   |
| ------------ | --- | --- | --- | --- | --- | --- |
O.b /meansthatthereexistsapositivenumbercsuchthata <cb foreverysufficiently
| n   |     |     |     | n   | n   |     |
| --- | --- | --- | --- | --- | --- | --- |
largepositiveintegern,whilethenotationa 2o.b /meansthata =b tendstozeroas
|     |     |     | n   | n   | n n |     |
| --- | --- | --- | --- | --- | --- | --- |
n tends to infinity. Moreover, sticking to the usual practice in number theory, we write
| 2   | 62  |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
a n (cid:127).b n / when a n o.b n /, that is, when there exists a positive number c such that
a > cb for infinitely many positive integers n. We also write a 2 O \(cid:127).b / when
| n n     |           |              |     |     | n   | n   |
| ------- | --------- | ------------ | --- | --- | --- | --- |
| 2O.b    |           | 2(cid:127).b |     |     |     |     |
| botha n | n /anda n | n /.         |     |     |     |     |
Wearenowreadytostateourfirstmainresult.
Letf.z/DP1
| Theorem1.1(HeightGapTheorem). |     |     |     | a zn2Q | z beanM-function. |     |
| ----------------------------- | --- | --- | --- | ------ | ----------------- | --- |
nD0 n
|     |     |     |     |     | (cid:74) (cid:75) |     |
| --- | --- | --- | --- | --- | ----------------- | --- |
Thenoneofthefollowingpropertiesholds.
| /2O | \(cid:127).n/. |     |     |     |     |     |
| --- | -------------- | --- | --- | --- | --- | --- |
(1) h.a n
| /2O | \(cid:127).log2n/. |     |     |     |     |     |
| --- | ------------------ | --- | --- | --- | --- | --- |
(2) h.a
n
| (3) h.a /2O | \(cid:127).logn/. |     |     |     |     |     |
| ----------- | ----------------- | --- | --- | --- | --- | --- |
n
| (4) h.a /2O | \(cid:127).loglogn/. |     |     |     |     |     |
| ----------- | -------------------- | --- | --- | --- | --- | --- |
n
(5) h.a /2O.1/.
n
Theorem 1.1 implies that the coefficients of an M-function can only exhibit certain
|                                           |     |     | /2o.n/forcesh.a |     | /2O.log2n/,there |     |
| ----------------------------------------- | --- | --- | --------------- | --- | ---------------- | --- |
| specificgrowthbehaviors.Forinstance,ash.a |     |     | n               |     | n                |     |
cannotbesuchapowerserieswithh.a /(cid:24)log3n.Thus,therearegapsinthepossible
n
growths.LetusmakeafewcommentsonTheorem1.1.
(cid:15)
InSection2,weprovidethereaderwithexamplesforeachofthefivegrowthclasses,
therebyshowingthatallofthemoccur.

B.Adamczewski,J.Bell,DanielSmertnig 2528
(cid:15) Thereisnochanceingeneralofreplacinglowerboundsofthetype(cid:127)bystrongerones.
For instance, the 2-Mahler function P1 2nz2n belongs to class (3), but most of its
nD0
coefficientsvanish.
(cid:15) An M-function f.z/ can be uniquely specified by the finite data consisting of a k-
Mahlerequationitsatisfiesandsufficientlymanyinitialcoefficientsofthepowerseries.
Assumingtheknowledgeofsuchdata,wewillshowthatitisdecidablewhichofthe
fivegrowthclassesinTheorem1.1thefunctionf.z/fallsinto.ThisisTheorem12.1.
1.2. HeightandstructuralpropertiesofM-functions
Wealreadyalludedtothefactthatinsidetheringofk-Mahlerfunctionstwosubsetsare
usuallydistinguished,leadingtothefollowinghierarchy:
¹k-automaticfunctionsº¨¹k-regularfunctionsº¨¹k-Mahlerfunctionsº:
We refer the reader to [8] and Section 3 for precise definitions and more details about
automatic and regular power series. The following result shows that each of these two
subsets can be characterized within the k-Mahler functions by their coefficient growth,
usingtherefinedhierarchyprovidedbyTheorem1.1.
Theorem1.2. Letf.z/DP1 a zn 2Q z beak-Mahlerfunction.Thenthefollow-
nD0 n
(cid:74) (cid:75)
ingtwopropertieshold.
(a) f.z/isk-automaticifandonlyifh.a /2O.1/,thatis,ifandonlyifthesequence
n
a takesvaluesinafiniteset.
n
(b) f.z/isk-regularifandonlyifh.a /2O.logn/.
n
Case (a) of Theorem 1.2 extends to arbitrary ground fields of characteristic 0 (see
Theorem11.1).Thisgeneralizesthewell-knownfactthatk-regularsequencestakingonly
finitelymanyvaluesarek-automatic[8,Theorem16.1.5].
In fact, in proving Theorem 1.1, we will show that each of the five growth classes
corresponds to natural structural properties of the k-Mahler equation, respectively, the
coefficientseries.ThecorrespondingresultsarestatedinTheorems6.1,7.1,8.3,and9.1.
Theorem 1.2 above provides only a sample. In order to get such structural results, we
reinforcetheimportanceofmeasuringthesizeofcoefficientsbytheirheightandnotonly
bytheirmodulus.Forinstance,allthethreeMahlerfunctions
1 1 1
Y .1(cid:0)z2n /; X 2 (cid:0)nz2n ; 1 (cid:1) Y .1(cid:0)z2n /
1(cid:0)z=2
nD0 nD0 nD0
have bounded rational coefficients, so we cannot distinguish them through the growth
of their coefficients. This is a deficiency, for the first one is automatic, the second one
isregularbutnotautomatic,andthethirdoneisnotregular.However,theircoefficients
have different height growth behaviors and they can be distinguished by Theorem 1.1.
Theybelongrespectivelytoclasses(1),(3),and(5).

AheightgaptheoremforcoefficientsofMahlerfunctions 2529
Thedecidabilityofgrowthpropertiesofk-regularsequenceswithrespecttotheusual
(archimedean)absolutevaluehasrecentlybeenconsideredbyKrennandShallit[29].In
contrast to our results, many of these properties become undecidable. For instance, it is
undecidablewhetherthesequenceofcoefficientsisbounded[29,TheoremD].
Outline
This article is organized as follows. Section 2 provides the reader with a collection of
examples,showingthateachofthefivegrowthclassesintheheightgaptheoremactually
occurs.InSections3and4,wegivesomebackgroundaboutMahlerequations,automatic
and regular power series, and Mahler’s method. Sections 5 to 9 are then devoted to the
proof of Theorem 1.1. In fact, we prove the much more precise Theorems 6.1, 7.1, 8.3,
and 9.1. In Section 10, we discuss how our main results imply Becker’s conjecture. In
Section11,wecharacterizethosek-Mahlerfunctionswhichareautomaticoveranarbi-
trarygroundfieldofcharacteristic0.InthefinalSection12,wedealwiththequestionof
decidabilityinTheorem1.1.
Notation
Throughoutthepaper,weusethefollowingnotation.Weletk (cid:21)2beanaturalnumber.
Welet† denotethealphabet¹0;1;:::;k(cid:0)1ºand†(cid:3)denotethefreemonoidgenerated
k k
by† k ,withneutralelement".Givenapositiveintegern,wesethni k WDw r w r(cid:0)1 (cid:1)(cid:1)(cid:1)w 0
for the canonical base-k expansion of n (written from most to least significant digit),
which means that nDPr w ki with w 2† and w 6D0. Note that by convention
iD0 i i k r
h0i WD ". Conversely, if w WD w (cid:1)(cid:1)(cid:1)w is a finite word over the alphabet † , we set
k 0 r k
Œw(cid:141) k WDPr iD0 w r(cid:0)i ki.WeletU(cid:18)Qdenotethesetofallrootsofunity.For(cid:16) 2Qwith
(cid:16) ¤0,observethatthereexistsj >0with(cid:16)kj D(cid:16) ifandonlyif(cid:16) 2Uand(cid:16) hasorder
coprimetok.WeletU (cid:18)Udenotethesetofrootsofunitywhoseorderisnotcoprime
k
tok.
2. Witnessingexamples
Inthissection,weprovideexamplesofMahlerfunctionsf.z/DP1 a zn2Q z for
nD0 n
(cid:74) (cid:75)
each of the five growth classes occurring in the Height Gap Theorem. We recall that a
rationalpowerseriesisk-Mahlerforallk (cid:21)2.
ExamplesinO \(cid:127).n/
The upper bound h.a / 2 O.n/ holds for every Mahler function, by Theorem 1.1. To
n
giveexamplesofMahlerfunctionswhosecoefficientsequencehasgrowthinO \(cid:127).n/,
itthereforesufficestofindexampleswhosecoefficientserieshasgrowthin(cid:127).n/.

B.Adamczewski,J.Bell,DanielSmertnig 2530
(a) Thecoefficientsoftherationalfunction
1
1 X
D 2nzn
1(cid:0)2z
nD0
havelineargrowthsinceh.2n/Dnlog2.
(b) Leta,k (cid:21)2beintegersandconsiderthetranscendentalinfiniteproduct
1 1
Y 1 X
D a zn:
1(cid:0)azkn n
nD0 nD0
This power series is k-Mahler and a is at least as large as the coefficient of zn in
n
1=.1(cid:0)az/,thatis,a (cid:21)an.Henceh.a /(cid:21)nloga.
n n
(c) Thepreviousexamplehaspolesata(cid:0)1=kn foralln(cid:21)1,butitcanberefinedtoone
thatisanalyticintheopenunitdiskofC.Leta,k(cid:21)2beintegersandletusconsider
theinfiniteproduct
1 1
Y 1 X
D a zn 2Q z :
1(cid:0)a(cid:0)1zkn n
(cid:74) (cid:75)
nD0 nD0
Apartitionofnintok-powersisanexpressionnDj
1
kn1C(cid:1)(cid:1)(cid:1)Cj
r
knr withr2Z(cid:21)0 ,
0(cid:20)n
1
<(cid:1)(cid:1)(cid:1)<n
r
,andj
1
;:::;j
r
2Z(cid:21)0 .Expandingthefactorsinthedefinitionof
theinfiniteproductasgeometricseries,weseethat
a D X a (cid:0).j1 C(cid:1)(cid:1)(cid:1)Cjr/;
n
nDj1kn1C(cid:1)(cid:1)(cid:1)Cjrknr
wherethesumisoverpartitionsofnintok-powers.ThepartitionnD1C(cid:1)(cid:1)(cid:1)C1D
n(cid:1)k0givesasummanda(cid:0)n,andforallothersummandsj C(cid:1)(cid:1)(cid:1)Cj <n.Letpbe
1 r
aprimedivisorofa.Thenja j (cid:21)pn,andthereforeh.a /(cid:21)nlogp.
np n
ExamplesinO \(cid:127).log2n/
ThefollowingexampleistypicaloftheMahlerfunctionsintheclassO \(cid:127).log2n/.It
willplayaprominentroleinSection7.
(d) Letk (cid:21)2beanintegerandconsidertheinfiniteproductofcyclotomicpolynomials
1 1
Y 1 X
D a zn:
1(cid:0)zkn n
nD0 nD0
As in (c) above, we see that the integer a is equal to the number of partitions of n
n
into k-powers. The asymptotics of the coefficient sequence a were first studied by
n
Mahler[34],whoprovedthat
log2n
loga (cid:24) (cid:1)
n
2logk

AheightgaptheoremforcoefficientsofMahlerfunctions 2531
TheseresultsofMahlerhavebeenrefinedandgeneralizedbydeBruijn[21]andmost
recentlybyDumasandFlajolet[24].
(e) Multiplying the infinite product in (d) by any non-zero k-regular power series with
positive coefficients provides a transcendental k-Mahler function with the required
growthbehavior.Infact,Theorem3.8showsthatexamplesintheclassO\(cid:127).log2n/
areessentiallyallofthattype.
ExamplesinO \(cid:127).logn/
Foreveryregularsequence.a n / n(cid:21)0 ,thegeneratingseries P1 nD0 a n zn isanM-function,
andexamplesforwhichh.a /2O\(cid:127).logn/abound.Wegivesomeexamplesandrefer
n
thereaderto[8,Chapter16.5]and[9,10]formore.
(f) Therationalpowerseries
1
z X
D nzn;
.1(cid:0)z/2
nD0
falls into this class, since h.n/ D logn. More generally, if p.z/ is a non-constant
polynomial with integer coefficients, then P1 p.n/zn is a rational function with
nD0
therequiredgrowthbehavior.
(g) Let vp .n/ denote the p-adic valuation of the natural number n, where p is a prime
number.Thepowerseries
1
X
vp .nŠ/zn;
nD0
isp-regular[9,Example8].Moreover,byLegendre’sformulavp .nŠ/(cid:24)n=.p(cid:0)1/.
(h) Let` denotethenumberofpositiveintegersatmostequaltonthatcanbewritten
n
as a sum of three squares. The power series P1 ` zn is 2-regular [8, Example
nD0 n
16.5.2]. Since every integer not of the form 4a.8bC7/ can be written as a sum of
threesquares,thesequencehastherequiredgrowthbehavior.
(i) Any linear representation .u;(cid:22);v/ on the alphabet † gives rise to a k-regular
k
sequence(seeDefinition3.4).Fromourresults,wewillseethatwheneverthereexists
awordw2†(cid:3)suchthatthematrix(cid:22).w/hasaneigenvaluethatisneither0noraroot
k
ofunity,thenthesequenceassociatedwiththislinearrepresentationhastherequired
growthbehavior.
ExamplesinO \(cid:127).loglogn/
M-functionswhosecoefficientshavegrowthinO \(cid:127).loglogn/canagainbefoundby
lookingatgeneratingfunctionsofsuitablek-regularsequences.
(j) Thepowerseries
1
X
.1Cblog nc/zn
2
nD1
is2-regular[9,Example11],andclearlyhastherequiredgrowthbehavior.

B.Adamczewski,J.Bell,DanielSmertnig 2532
(k) Let s n denote the sum of digits in the base-k expansion of n. Then clearly .s n / n(cid:21)0
is k-regular, and so the power series P1 s zn is k-Mahler. Since s 2O.logn/,
nD0 n n
weseethath.s /2O.loglogn/.Moreover,fore (cid:21)0andnDke(cid:0)1wehaves D
n n
.k(cid:0)1/e (cid:24).k(cid:0)1/log n.Hences hastherequiredgrowthbehavior.
k n
ExamplesinO.1/
By Theorem 1.2, this class of M-functions corresponds exactly to generating series of
automaticsequences.Wereferthereadertothemonograph[8]fornumerousexamples,
includingthegeneratingseriesoftheThue–Morsesequence,theRudin–Shapirosequence,
the Baum–Sweet sequence, and the paperfolding sequence, to name a few.
3. Preliminaries
Throughoutthissection,weletK beafield.WewilllaterrestrictourselvestoK DQ.
Werecallk-Mahler,k-automatic,k-regular,andk-Beckerpowerseriesandtheirrelation
toeachother.
3.1. Mahlerfunctions,equations,andsystems
Let us recall that a power series f.z/ 2 K z is a k-Mahler function if it satisfies an
(cid:74) (cid:75)
equationoftheform(1.1),thatis,ifthereexistanon-negativeintegerd andpolynomials
p .z/;:::;p .z/2KŒz(cid:141),notallzero,suchthat
0 d
p .z/f.z/Cp .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp .z/f.zkd /D0:
0 1 d
It can be shown that every Mahler function satisfies such a functional equation with
p .z/p .z/ ¤ 0 and p .z/;:::;p .z/ coprime [2, Lemma 4.1]. As we will only be
0 d 0 d
interested in the asymptotic behavior of the coefficients, the following lemma allows a
furthersimplificationoftheMahlerequation.
Lemma3.1. Supposef.z/DP1 a zn 2K z satisfiesaMahlerequation
nD0 n
(cid:74) (cid:75)
p .z/f.z/Dp .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp .z/f.zkd / (3.1)
0 1 d
withp .z/p .z/¤0andp .z/;:::;p .z/coprime.Thenthereexistsn (cid:21)0suchthat
0 d 0 d 0
a n0 ¤0andf 0 .z/WDP1 nD0 a nCn0 znsatisfiesak-Mahlerequation
q 0 .z/f 0 .z/Dq 1 .z/f 0 .zk/C(cid:1)(cid:1)(cid:1)Cq dC1 .z/f 0 .zkdC1 /
withpolynomialsq 0 .z/;:::;q dC1 .z/satisfyingthefollowingconditions.
(i) q .0/D1.
0
(ii) If(cid:21)2KX¹0º,thenp .(cid:21)/D0impliesq .(cid:21)/D0.
0 0
(iii) If(cid:16)2KX¹0ºwithp .(cid:16)/D0and(cid:16)kD(cid:16),thenq .(cid:16)/¤0forsomei2¹1;:::;dC1º.
0 i
Moreover,iff.z/hasatleasttwonon-zerocoefficients,thenf .z/isnon-constant.
0

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     | 2533 |
| ------------------------------------------------- | --- | --- | ---- |
Proof. By[2,Lemma6.1];thefinalstatementrequiresaninspectionoftheproof.
We also need the following fact, a more general version of which is, for instance,
provedin[2,Proposition8.1].
Lemma 3.2. If f.z/ 2 K z is k-Mahler and e is a positive integer, then f.z/ is also
| ke-Mahler. | (cid:74) (cid:75) |     |     |
| ---------- | ----------------- | --- | --- |
Apowerseriesf.z/2K
3.1.1. LinearMahlersystems. z isk-Mahlerifandonlyifit
satisfiesalineark-Mahlersystem.Thatis,thereexistf (cid:74) (cid:75)WDf.z/;:::;f .z/2K
|     |     | 1 . z/ d | z   |
| --- | --- | -------- | --- |
(cid:74) (cid:75)
| andA.z/2GL | .K.z//suchthat |     |     |
| ---------- | -------------- | --- | --- |
d
|     | 0 f .z/ 1 | 0 f .zk/ 1 |     |
| --- | --------- | ---------- | --- |
1 1
|     | B : : C DA.z/B | : : C : |       |
| --- | -------------- | ------- | ----- |
|     | @ : A          | @ : A   | (3.2) |
.zk/
f d .z/ f d
Indeed, given f.z/ satisfying a k-Mahler equation f.z/ D r .z/f.zk/ C (cid:1)(cid:1)(cid:1) C
1
| .z/f.zkd/withr | .z/2K.z/andr | .z/¤0,thevector |     |
| -------------- | ------------ | --------------- | --- |
| r              | .z/;:::;r    |                 |     |
| d              | 1 d          | d               |     |
(cid:0) f.z/;:::;f.zkd(cid:0)1 / (cid:1)T
satisfies an equation of the form (3.2) with A.z/ a companion matrix. Conversely, iter-
ating an equation of the form (3.2), and using the invertibility of A.z/, it follows
.zkj/
that each f is contained in the finite-dimensional K.z/-vector space spanned
i
.zkj/, (cid:21)
by f 1 .z/;:::;f d .z/. Hence the power series f 1 j 0, are linearly dependent
overKŒz(cid:141).
3.1.2. Analytic properties. Let us assume that K D Q. If f.z/ 2 Q z is a k-Mahler
(cid:74) (cid:75)
function, then there exists a number field K with f.z/ 2 K z . This is so because all
(cid:74) (cid:75)
sufficientlyhighcoefficientsoff.z/aredeterminedrecursivelybylowerones(see[23,
Chapitre3.2.2]or[6]).LetvbeaplaceofKandj(cid:1)j beanabsolutevalueassociatedwithv.
v
withrespecttotheabsolutevaluej(cid:1)j
| WeletK denotethecompletionofK |     | .Wealsolet |     |
| ----------------------------- | --- | ---------- | --- |
| v                             |     | v          |     |
C denotethecompletionofthealgebraicclosureofK andK thealgebraicclosureofK
| v   |     | v   |     |
| --- | --- | --- | --- |
inC .RecallthatC isbothalgebraicallyclosedandcomplete.Thepowerseriesf.z/is
| v   | v   |     |     |
| --- | --- | --- | --- |
analyticinaneighborhoodof0inC (see,forinstance,[23,Chapitre3.3]).TheMahler
v
equationthenimpliesthatf.z/ismeromorphicintheopenunitdiskBj(cid:1)j .0;1/inC .
v v
3.2. Automaticandregularpowerseries
We recall the notion of k-automatic and k-regular sequences. For more background see
AlloucheandShallit[8]orBerstelandReutenauer[19,Chapter5].
A sequence .a n / n(cid:21)0 is k-automatic if there exists a finite automaton that, given as
inputthebase-k representationofn,reachesanoutputstatelabeledbya .Equivalently,
n
thesequence.a / n(cid:21)0 isk-automaticifandonlyifitsk-kernelisafiniteset.
n

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     | 2534 |
| ----------------------------------- | --- | --- | --- | --- | ---- |
Definition3.3. LetaWD.a / beasequencewithvaluesinasetS.Thek-kernelofa
n n(cid:21)0
is
|     | ¹.a | We 2Z(cid:21)0     | 0(cid:20)r (cid:20)ke(cid:0)1º: |     |     |
| --- | --- | ------------------ | ------------------------------- | --- | --- |
|     |     | kenCr / n(cid:21)0 | ;                               |     |     |
LetusnowrestricttosequencestakingvaluesinthefieldK.Thenasequence.a n / n(cid:21)0
is said to be k-regular if its k-kernel is contained in a finite-dimensional vector sub-
spaceoftheK-vectorspaceofallK-valuedsequences.Obviouslyk-automaticsequences
are k-regular. A k-regular sequence is k-automatic if and only if it takes only finitely
manyvalues[8,Theorem 16.1.5].Thereareseveral othercharacterizationsofk-regular
sequences[8,Theorems16.1.3and16.2.3].Werecallonecharacterizationthatisrelevant
forourpurpose.
Definition 3.4. A linear representation on the alphabet † is a triple .u;(cid:22);v/ where
k
u2K1(cid:2)d,v 2Kd(cid:2)1,and(cid:22)W†(cid:3) !Kd(cid:2)d 2Z(cid:21)0
|     |     | isamonoidhomomorphism(d |     |     | ).The |
| --- | --- | ----------------------- | --- | --- | ----- |
k
linear representation is minimal if the dimension d is minimal amongst all d0 (cid:21) 0 and
| d0-dimensional |                        | .u0;(cid:22)0;v0/ |                         | Du0(cid:22)0.w/v0 |         |
| -------------- | ---------------------- | ----------------- | ----------------------- | ----------------- | ------- |
|                | linear representations |                   | such that u(cid:22).w/v |                   | for all |
w 2†(cid:3).Equivalently,u(cid:22).†(cid:3)/spansK1(cid:2)d and(cid:22).†(cid:3)/vspansKd(cid:2)1.
| k   |     | k   | k   |     |     |
| --- | --- | --- | --- | --- | --- |
Theorem3.5. Let.a / beasequencetakingvaluesinK.Thefollowingstatements
n n(cid:21)0
areequivalent.
| (a) Thesequence.a | /   | isk-regular. |     |     |     |
| ----------------- | --- | ------------ | --- | --- | --- |
n n(cid:21)0
(b) Thereexistsa(minimal)linearrepresentation.u;(cid:22);v/onthealphabet† suchthat
k
| Du(cid:22).w/vforallwordsw |     | 2†(cid:3). |     |     |     |
| -------------------------- | --- | ---------- | --- | --- | --- |
a
| Œw(cid:141)k |     | k   |     |     |     |
| ------------ | --- | --- | --- | --- | --- |
Proof. Theresultisprovedin[8,Theorem16.2.3].
P1
A power series f.z/ D a zn 2 K z is said to be k-automatic, respectively
nD0 n
(cid:74) (cid:75)
k-regular,ifthesequence.a / n(cid:21)0 isk-automatic,respectivelyk-regular.
n
3.3. Beckerpowerseries
The connection between k-regular sequences in the sense of Allouche and Shallit and
coefficientsofk-MahlerpowerserieswasstudiedbyBecker,whoprovedthatk-regular
powerseriesarek-Mahler[14,Theorem1].Healsoshowedthattheconverseisfalsein
general:ak-Mahlerpowerseriesneednotbek-regular[14,Proposition1].However,he
didobtainapartialconverse.Thismotivatesthenextdefinition.
Definition 3.6. A power series f.z/ 2 K z is a k-Becker function (or, in short, is
(cid:74) (cid:75)
k-Becker) if there exist a positive integer d a nd polynomials p .z/;:::;p .z/ 2 KŒz(cid:141)
1 d
suchthat
|     | f.z/Dp | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp | .z/f.zkd | /:  |     |
| --- | ------ | -------------------------------- | -------- | --- | --- |
|     |        | 1                                | d        |     |     |
P1
Theorem 3.7 ([14, Theorem 2]). If f.z/ D a zn 2 Q z is a k-Becker power
nD0 n
(cid:74) (cid:75)
series,thenitisk-regular.

AheightgaptheoremforcoefficientsofMahlerfunctions 2535
Inviewoftheseresults,onemayalsoaskforaprecisecharacterizationofk-regular
powerseriesintermsofk-Beckerpowerseries.ThisgivesrisetoaconjectureofBecker,
recently settled in [16], and discussed in Section 10. For Mahler functions, there exists
thefollowingusefuldecompositionduetoDumas.
Theorem3.8([23,Théorème31,p.153]). Letf.z/2K z bek-Mahlersatisfyingan
(cid:74) (cid:75)
equation
|                   | p .z/f.z/Cp          | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp | .z/f.zkd /D0 |
| ----------------- | -------------------- | -------------------------------- | ------------ |
|                   | 0                    | 1                                | d            |
|                   | .z/2KŒz(cid:141)andp | .0/D1.Then                       |              |
| withp 0 .z/;:::;p | d                    | 0                                |              |
g.z/
|     |     | f.z/D | ;     |
| --- | --- | ----- | ----- |
|     |     | Q1    | .zki/ |
p
iD0 0
| whereg.z/2K | z isak-Beckerpowerseries. |     |     |
| ----------- | ------------------------- | --- | --- |
(cid:74) (cid:75)
3.4. TheMahlerdenominator
As is already hinted at by Becker’s result, the polynomial p .z/ in a Mahler equation
0
(1.1)willplayaprominentroleinourarguments.Thispromptsthefollowingdefinition.
| Definition3.9. | Letf.z/2K | z beak-Mahlerpowerseries,andlet |     |
| -------------- | --------- | ------------------------------- | --- |
(cid:74) (cid:75)
1
° ±
|     | D p.z/2KŒz(cid:141)Wp.z/f.z/2 |     | X KŒz(cid:141)f.zki |
| --- | ----------------------------- | --- | ------------------- |
I / :
iD1
Thek-Mahlerdenominator off.z/istheuniquegeneratord.z/2KŒz(cid:141)oftheidealI,
withthelowestnon-zerocoefficientofd.z/being1.
SinceKŒz(cid:141)isaprincipalidealdomain,thereindeedexistssuchagenerator.Observe
that f.z/ is k-Becker if and only if d.z/ (cid:17) 1. It is tempting to hope that the k-Mahler
denominatorisequaltothepolynomialp .z/intheminimalk-Mahlerequation,thatis,
0
theequation
|     | p .z/f.z/Cp | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp | .z/f.zkd /D0 |
| --- | ----------- | -------------------------------- | ------------ |
|     | 0           | 1                                | d            |
with p .z/p .z/ ¤ 0, minimal d, and coprime p .z/;:::;p .z/. While this is often
| 0   | d   |     | 0 d |
| --- | --- | --- | --- |
thecase,ingeneralthisisnotso.SeeExample3.10foracounterexample.Bydefinition
d.z/ divides p 0 .z/. It is tempting to hope that, to determine the types of roots of d.z/,
it suffices to consider those of p .z/. Unfortunately, this hope is also thwarted by the
0
followingexample.
| Example3.10. | Theequation |     |     |
| ------------ | ----------- | --- | --- |
.z(cid:0)1=2/f.z/(cid:0).z(cid:0)1=8/.z3(cid:0)1=2/f.z3/D0
hasonlyonenon-zerosolution(uptoascalar)andisminimalwithrespecttothissolution.
However,thissolutionisk-regularbecause
f.z/D.z(cid:0)1=8/.z2C1=2zC1=4/.z9(cid:0)1=2/f.z9/:
Theexpectedpoleat1=2disappearsafteroneiterationoftheequation.

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     | 2536 |
| ----------------------------------- | --- | --- | --- | --- | ---- |
WewillseewithTheorems6.1and7.1thatlocatingtherootsofthek-Mahlerdenom-
inator provides a characterization of those k-Mahler functions with h.a / 2 O.log2n/
n
|     | 2   |     |     | 2   |     |
| --- | --- | --- | --- | --- | --- |
and with h.a n / O.logn/. However, given a Mahler function with h.a n / O.logn/,
its Mahler denominator is irrelevant in determining whether h.a / 2 O.loglogn/ or
n
/2O.1/.Forinstance,allthethree2-regularfunctions
h.a
n
|     |     | 1 1              |            |           |     |
| --- | --- | ---------------- | ---------- | --------- | --- |
|     |     |                  | (cid:18) 1 | (cid:19)2 |     |
|     |     | Y .1(cid:0)z2n X | zn;        |           |     |
|     |     | /; b             | n          | ;         |     |
1(cid:0)z
|     | nD0 | nD0 |     |     |     |
| --- | --- | --- | --- | --- | --- |
D1),have
whereweletb n denotethenumberof0’sinthebinaryexpansionofn(withb 0
atrivialMahlerdenominator(i.e.,d.z/D1).However,theircoefficientshaveheightin
| \(cid:127).loglogn/,andO |     | \(cid:127).logn/,respectively. |     |     |     |
| ------------------------ | --- | ------------------------------ | --- | --- | --- |
O.1/,O
4. BackgroundaboutMahler’smethod
Letusconsideralineark-Mahlersystem
|     |     | 0 1          | 0 1    |     |       |
| --- | --- | ------------ | ------ | --- | ----- |
|     |     | f .z/        | f .zk/ |     |       |
|     |     | 1            | 1      |     |       |
|     |     | :            | :      |     |       |
|     |     | B : C DA.z/B | : C ;  |     | (4.1) |
|     |     | @ : A        | @ : A  |     |       |
|     |     | f .z/        | f .zk/ |     |       |
|     |     | d            | d      |     |       |
whereA.z/isamatrixinGL .Q.z//andf .z/;:::;f .z/2Q z .Thereexistsanum-
|     |     | d 1 | d          |                   |     |
| --- | --- | --- | ---------- | ----------------- | --- |
|     |     |     | andA.z/2GL | (cid:74) (cid:75) |     |
berfieldK suchthatthef i .z/’sbelongtoK z d .K .z//.Letvbeaplace
ofKandj(cid:1)j beanabsolutevalueassociated (cid:74) wi (cid:75) thv.Asbefore,weletK denotethecom-
|     | v   |     |     | v   |     |
| --- | --- | --- | --- | --- | --- |
withrespecttotheabsolutevaluej(cid:1)j
| pletionofK               |     |                              | .WealsoletC | denotethecompletion |     |
| ------------------------ | --- | ---------------------------- | ----------- | ------------------- | --- |
|                          |     |                              | v           | v                   |     |
| ofthealgebraicclosureofK |     | ,andK thealgebraicclosureofK |             | inC .               |     |
|                          |     | v                            |             | v                   |     |
Definition 4.1. A point ˛ 2 C is called singular with respect to (4.1) if there exists a
v
non-negativeintegernsuchthat˛kn
isapoleofoneofthecoefficientsofthematrixA.z/
orofthematrixA(cid:0)1.z/.Wesaythat˛ isregular otherwise,thatis,˛ isregularifboth
A.˛kn/andA(cid:0)1.˛kn/arewell-definedforeverynon-negativeintegern.
We recall that the power series f .z/;:::;f .z/ are meromorphic in the open unit
|     |     | 1   | d   |     |     |
| --- | --- | --- | --- | --- | --- |
disc of C v and analytic in some neighborhood of the origin. Moreover, if ˛ is a regular
point such that j˛j < 1, then the functions f .z/;:::;f .z/ are well-defined at ˛. We
|     | v   |     | 1 d |     |     |
| --- | --- | --- | --- | --- | --- |
also recall that given a field K, and elements a 1 ;:::;a m in some field extension of K,
thenotationtr:deg .a ;:::;a /standsforthetranscendencedegreeoverK ofthefield
|              | K 1    | m   |     |     |     |
| ------------ | ------ | --- | --- | --- | --- |
| extensionK.a | ;:::;a | /.  |     |     |     |
1 m
2
Theorem 4.2. Let f 1 .z/;:::;f .z/ K z be related by a Mahler system of the
d
form (4.1). Let ˛ 2 K with 0 < j˛j < 1 be (cid:74) a (cid:75) regular point with respect to this system.
v
Then
.˛//Dtr:deg
|     | tr:deg .f | 1 .˛/;:::;f d | .f 1 .z/;:::;f | d .z//: |     |
| --- | --------- | ------------- | -------------- | ------- | --- |
|     | K         |               | K.z/           |         |     |

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     |     |     |     |     | 2537 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ---- |
In the case where j(cid:1)j is the usual absolute value on C, this classical result is due to
v
Nishioka [37]. The proof of Nishioka is based on some techniques from commutative
algebraintroducedintheframeworkofalgebraicindependencebyNesterenkointhelate
seventies.Recently,Fernandes[26]observedthatTheorem4.2canalsobededucedfrom
a general algebraic independence criterion due to Philippon [40,41]. This allows her to
extendNishioka’stheoremtotheframeworkoffunctionfieldsofpositivecharacteristic.
Using the fact that the criteria obtained by Philippon also apply to any absolute value
associated with a place of a number field (see for instance [40, Theorem 2.11]), we can
argueexactlyasin[26,proofofTheorem1.3]toproveTheorem4.2.
Theorem 4.3. Let f .z/;:::;f .z/ 2 K z be related by a Mahler system of the
|     |     | 1   |     | d   |                   |     |     |     |
| --- | --- | --- | --- | --- | ----------------- | --- | --- | --- |
|     |     | 2   |     | j˛j | (cid:74) (cid:75) |     |     |     |
form (4.1). Let ˛ K with 0 < < 1 b e a regular point for this system. Then for
v
allhomogeneouspolynomialsP.X ;:::;X /2KŒX ;:::;X (cid:141)suchthat
|     |     |     |     | 1   | d 1 | d   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
.˛//D0;
|     |     |     | P.f | 1 .˛/;:::;f | d   |     |     |     |
| --- | --- | --- | --- | ----------- | --- | --- | --- | --- |
there exists Q.z;X ;:::;X / 2 KŒz;X ;:::;X (cid:141), homogeneous in X ;:::;X , such
|     |     | 1   | d   |     | 1 d |     | 1   | d   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
that
|     |     |     | Q.z;f | .z/;:::;f | .z//D0 |     |     |     |
| --- | --- | --- | ----- | --------- | ------ | --- | --- | --- |
|     |     |     |       | 1         | d      |     |     |     |
and
/DP.X
|     |     |     | Q.˛;X | 1 ;:::;X | d 1 ;:::;X | d /: |     |     |
| --- | --- | --- | ----- | -------- | ---------- | ---- | --- | --- |
Inthecasewherej(cid:1)j
| Proof. |     |     | istheusualabsolutevalueonC,thisresultisduetoAdam- |     |     |     |     |     |
| ------ | --- | --- | ------------------------------------------------- | --- | --- | --- | --- | --- |
v
czewskiandFaverjon[5,Theorem1.4].Itisobtainedasaconsequenceofthemainresult
of Philippon [42], which itself is based on Nishioka’s theorem. The strategy to deduce
this result from Nishioka’s theorem is detailed in [5, Proposition 3.1]. The arguments
are based on basic facts from commutative algebra that also apply to our more general
framework.Themaintwoingredientsthatwehavetobecarefulaboutarethefollowing
ones.
(i) A result by Krull saying that if p is a homogeneous ideal in KŒz;X ;:::;X (cid:141) that
0 d
2K,theidealev
| isabsolutelyprime,thenforallbutfinitelymany˛ |     |     |     |     |     |     | .p/isaprime |     |
| -------------------------------------------- | --- | --- | --- | --- | --- | --- | ----------- | --- |
˛
|       | KŒX | ;:::;X | (cid:141). |     | WKŒz(cid:141)!K |            |            |        |
| ----- | --- | ------ | ---------- | --- | --------------- | ---------- | ---------- | ------ |
| ideal | of  | 0      | d Here,    | we  | let ev ˛        | denote the | evaluation | map at |
z D˛.See[30].
(ii) ThefactthatthefieldextensionLWDK.z/.f .z/;:::;f .z//isregular,whichmeans
|     |     |     |     |     | 1   | d   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
thatanelementofLisalgebraicoverK.z/ifandonlyifitbelongstoK.z/.
Wecanuse(i)inourframework,forKrullprovedhisresultforanybasefieldK.To
provethat(ii)alsoholdstrueinourframework,weneedtoknowthatak-Mahlerfunction
in K z is either rational or transcendental over K.z/. There are several proofs for this
(cid:74) (cid:75)
result.Forinstance,[38,Theorem5.1.7]providesaproofinthecasewhereKisanyfield
of characteristic 0. Then we can argue exactly as in [5, proof of Lemma 3.2] to deduce
| thatthefieldextensionK.z/.f |     |     | 1   | .z/;:::;f | .z//isregular. |     |     |     |
| --------------------------- | --- | --- | --- | --------- | -------------- | --- | --- | --- |
d
AsacorollaryofTheorem4.3,wededucethefollowingresult.

B.Adamczewski,J.Bell,DanielSmertnig 2538
Corollary 4.4. Let f .z/;:::;f .z/ 2 K z be related by a Mahler system of the
|     | 1   | d   |     |     |
| --- | --- | --- | --- | --- |
(cid:74) (cid:75)
form(4.1).Assumethatf .z/;:::;f .z/arelinearlyindependentoverK.z/.Thenthere
|     | 1   | d   |     |     |
| --- | --- | --- | --- | --- |
existsarealnumberr,0<r<1,suchthatforevery˛2Kwith0<j˛j
<r,thenumbers
v
| f .˛/;:::;f .˛/arewell-definedandlinearlyindependentoverK. |     |     |     |     |
| ---------------------------------------------------------- | --- | --- | --- | --- |
| 1 d                                                        |     |     |     |     |
Proof. We first observe that if r is small enough, then ˛ is a regular point with respect
to(4.1)andthenumbersf .˛/;:::;f .˛/arethuswell-defined.Thentheresultfollows
|     | 1   | d   |     |     |
| --- | --- | --- | --- | --- |
directlyfromTheorem4.3.
5. Genericupperbound
Toprove(1)ofTheorem1.1,givingageneralupperboundonh.a n /foraMahlerfunction
f.z/DP1 a zn 2Q z ,weuseaclassicalrecursionforthesequence.a / that
nD0 n n n(cid:21)0
(cid:74) (cid:75)
isdeducedfromtheMahlerequation.Sincethisissomewhatlengthyandtheproofofthe
upperboundforh.a /incase(2)ofTheorem1.1,whereweassumeh.a /2o.n/,works
n n
similarly,weestablishboththeseboundsatthesametime.
Weneedthefollowinglemma.Forarchimedeanabsolutevalues,amoregeneralresult
forfinitelygeneratedsemigroupsofmatricescanbefoundin[15].
Lemma 5.1. Let d be a positive integer. Let j(cid:1)j be an absolute value on Q, and let k(cid:1)k
|     | d(cid:2)d |     |     | d(cid:2)d |
| --- | --------- | --- | --- | --------- |
be an operator norm on Q with respect to j(cid:1)j. Let A 2 Q be a matrix such that
j(cid:21)j(cid:20)1foreveryeigenvalue(cid:21)ofA.Then
´ O.nd(cid:0)1/
|     |     |     | if j(cid:1)jisarchimedean, |     |
| --- | --- | --- | -------------------------- | --- |
kAnk2
|     |     | O.1/ | if j(cid:1)jisnon-archimedean. |     |
| --- | --- | ---- | ------------------------------ | --- |
ItsufficestoshowtheclaimforaJordanblock(cid:21)(cid:1)I CN 2Q s(cid:2)s (cid:20)d,
Proof. wheres
wherej(cid:21)j(cid:20)1,andwhereN isthes(cid:2)smatrixwithonesonthesuperdiagonalandzeroes
everywhereelse.ThenNi isthematrixthathasonesontheithsuperdiagonalandzeroes
| everywhereelse,withNi | D0fori                 | (cid:21)s.Thus    |                     |                |
| --------------------- | ---------------------- | ----------------- | ------------------- | -------------- |
|                       |                        | s(cid:0)1(cid:18) | (cid:19)            |                |
|                       |                        | X                 | n                   |                |
|                       | .(cid:21)(cid:1)I CN/n | D                 | (cid:21)n(cid:0)iNi | forn(cid:21)s. |
i
iD0
Now
|     |                    |                | (cid:18) | ˇ(cid:18) (cid:19)ˇ(cid:19) |
| --- | ------------------ | -------------- | -------- | --------------------------- |
|     |                    |                |          | ˇ n ˇ                       |
|     | k.(cid:21)(cid:1)I | CN/nk(cid:20)C | max 1;   | ˇ ˇ                         |
s(cid:0)1
|     |     |     |     | ˇ ˇ |
| --- | --- | --- | --- | --- |
forsomeconstantC,andtheclaimfollows.
|                       | Letf.z/DP1 |         | zn 2Q                             |     |
| --------------------- | ---------- | ------- | --------------------------------- | --- |
| Proposition5.2.       |            | nD0 a n | z beak-Mahlerfunction.Thenthefol- |     |
| lowingpropertieshold. |            |         | (cid:74) (cid:75)                 |     |
/2O.n/.
(1) h.a n
(2) Supposeinadditionthatallrootsofthek-Mahlerdenominatoroff.z/arecontained
| in¹0º[U.Thenh.a | /2O.log2n/. |     |     |     |
| --------------- | ----------- | --- | --- | --- |
n

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     |     |     |     |     |     |     | 2539 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
Proof. Wemayassumef.z/¤0.Theseriesf.z/satisfiesak-Mahlerequation
|     |     |     | .z/f.z/Dp |     | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp |     |     | .z/f.zkd |     |     |
| --- | --- | --- | --------- | --- | -------------------------------- | --- | --- | -------- | --- | --- |
|     |     |     | p         |     |                                  |     |     |          | /   |     |
|     |     |     | 0         |     | 1                                |     |     | d        |     |     |
with p .z/ D d.z/ the k-Mahler denominator and d (cid:21) 1. Extend the sequence a
|             | 0   |         |            |     |       |         |                |       |            | n     |
| ----------- | --- | ------- | ---------- | --- | ----- | ------- | -------------- | ----- | ---------- | ----- |
|             |     |         |            |     | D     |         | 2 QXZ(cid:21)0 |       | D max¹degp | W     |
| to rational |     | indices | by setting |     | a r 0 | for all | r              | . Let | s          | i .z/ |
i 2 0;:::;dº. Let p .z/ D zm.1C˛ z C(cid:1)(cid:1)(cid:1)C˛ zs(cid:0)m/ with ˛ ;:::;˛ 2 Q,
|          |                 |     | 0   |        |     | 1         |       | s(cid:0)m                | 1   | s(cid:0)m |
| -------- | --------------- | --- | --- | ------ | --- | --------- | ----- | ------------------------ | --- | --------- |
|          | 2¹1;:::;dº,letp |     |     | .z/DPs |     |           | zj    | 2Q.Comparingcoefficients |     |           |
| and,fori |                 |     |     | i      |     | jD0 ˇ i;j | withˇ | i;j                      |     |           |
intheMahlerequation,wehave
|     |     |           |     | s(cid:0)m |                   | d   | s   |               |     |     |
| --- | --- | --------- | --- | --------- | ----------------- | --- | --- | ------------- | --- | --- |
|     |     |           |     | X         |                   | XX  |     |               |     |     |
|     |     | a         | C   | ˛         | a                 | D   | ˇ   | a forn2Z.     |     |     |
|     |     | n(cid:0)m |     | j         | n(cid:0)m(cid:0)j |     |     | i;j n(cid:0)j |     |     |
ki
|     |     |     |     | jD1 |     | iD1jD0 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
Shiftingtheindicesbym,weobtain
|     |     |     | s(cid:0)m |          |           | d s |     |             |     |       |
| --- | --- | --- | --------- | -------- | --------- | --- | --- | ----------- | --- | ----- |
|     |     |     | X         |          |           | XX  |     |             |     |       |
|     |     | a   | D         | (cid:0)˛ | a C       |     | ˇ a | forn2Z.     |     | (5.1) |
|     |     |     | n         | j        | n(cid:0)j |     | i;j | nCm(cid:0)j |     |       |
ki
|     |     |     | jD1 |     |     | iD1jD0 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
Ifn>m,thenn>.nCm/=2(cid:21).nCm(cid:0)j/=ki (cid:21)1andj (cid:21)0.Thus,(5.1)allows
fori
therecursivecomputationofa forn>mfroma ;:::;a .Wenowwritethisasamatrix
|     |     |     |     | n   |     |     | 0   | m   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2¹0;:::;dº,let
equation.Fori
|     |     |     |     |     |     | 0   |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a
n=ki
a
|     |     |     |     |     |         | B .n(cid:0) | 1/=kiC |     |     |       |
| --- | --- | --- | --- | --- | ------- | ----------- | ------ | --- | --- | ----- |
|     |     |     |     |     | a .n/WD | B           |        | C : |     | (5.2) |
|     |     |     |     |     | i       | B           | : :    | C   |     |       |
|     |     |     |     |     |         | @           | :      | A   |     |       |
a .n(cid:0)s/=ki
.sC1/(cid:2).sC1/
2Q
| LetA,B |     | 1 ,:::,B | d   |       |     | begivenby |     |                  |           |     |
| ------ | --- | -------- | --- | ----- | --- | --------- | --- | ---------------- | --------- | --- |
|        |     |          | 0ˇ  |       |     | 1         |     |                  |           |     |
|        |     |          | i;0 | ˇ i;1 | ::: | ˇ i;s     |     |                  |           |     |
|        |     |          | 0   | 0     | ::: | 0         |     | (cid:18)(cid:0)˛ | (cid:19)  |     |
|        |     |          | B   |       |     | C         |     |                  | 0         |     |
|        |     | B DB     | :   | :     |     | : C       | and | AD               | ;         |     |
|        |     | i        | B : | :     | ::: | : C       |     | I                | 0         |     |
|        |     |          | @ : | :     |     | : A       |     | s(cid:2)s        | s(cid:2)1 |     |
|        |     |          | 0   | 0     | ::: | 0         |     |                  |           |     |
1(cid:2)s
where˛D.˛ ;:::;˛ ;0;:::;0/2Q ,I isthes(cid:2)s identitymatrix,and0
|     |     | 1   | s(cid:0)m |     |     |     | s(cid:2)s |     |     | s(cid:2)1 |
| --- | --- | --- | --------- | --- | --- | --- | --------- | --- | --- | --------- |
isthes(cid:2)1matrixofzeroes.ThecharacteristicpolynomialofAiszsC1C˛ C(cid:1)(cid:1)(cid:1)C
zs
1
| ˛         | zmC1 | DzmCsC1p |     | .1=z/2QŒz(cid:141). |     |     |     |     |     |     |
| --------- | ---- | -------- | --- | ------------------- | --- | --- | --- | --- | --- | --- |
| s(cid:0)m |      |          | 0   |                     |     |     |     |     |     |     |
Now
d
X
|     |     | a   | .n/DAa | .n(cid:0)1/C |     | B   | a .nCm/ | forn>m: |     |     |
| --- | --- | --- | ------ | ------------ | --- | --- | ------- | ------- | --- | --- |
|     |     |     | 0      | 0            |     |     | i i     |         |     |     |
iD1
Fixn >m.Recursivelysubstitutingfora .n(cid:0)j/,forn(cid:21)n weget
|     | 0   |                    |     |     |       | 0                    |     | 0                    |     |     |
| --- | --- | ------------------ | --- | --- | ----- | -------------------- | --- | -------------------- | --- | --- |
|     |     |                    |     |     |       | n(cid:0) n0 (cid:0)1 | d   |                      |     |     |
|     |     |                    |     |     |       | X                    | X   |                      |     |     |
|     |     | a .n/DAn(cid:0)n0a |     |     | .n /C |                      |     | AjB a .nCm(cid:0)j/: |     |     |
|     |     | 0                  |     |     | 0 0   |                      |     | i i                  |     |     |
|     |     |                    |     |     |       | jD0                  | iD1 |                      |     |     |

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     |     |     |     | 2540 |
| ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | ---- |
Therecursionformulafor.a / impliesthatthereisanumberfieldK containing
n n(cid:21)0
all˛ ,ˇ anda forn(cid:21)0.ForeachplacevofK,letj(cid:1)j bethecorrespondingabsolute
| i i;j                | n                                            |     |     |     | v   |     |     |     |
| -------------------- | -------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
| valueandletk(cid:1)k | betheinducedmaximumnorm.Wealsowritek(cid:1)k |     |     |     |     |     |     |     |
fortheoperatornorm
|     | v   |     |     |     |     |     | v   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
onK.sC1/(cid:2).sC1/.Let" .n/Dnifvisarchimedean,and" .n/D1ifvisnon-archimedean.
|     | v   |     |     |     | v   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Then
ka .n/k (cid:20)" .dn/(cid:1)max¹kAn(cid:0)n0k (cid:1)ka .n /k ; kAjk (cid:1)kB k (cid:1)ka .nCm(cid:0)j/k º;
| 0   | v v |     | v   | 0 0 | v v | i v | i   | v   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
(5.3)
wherei 2¹1;:::;dºandj 2¹0;:::;n(cid:0)n (cid:0)1º.LetS bethefinitesetconsistingofall
0
placesvthatarearchimedeanorforwhichkAk >1,orja j >1forsomen2¹0;:::;n º,
|     |     |     |     | v   | n   | v   |     | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
orkB k >1forsomei 2¹1;:::;dº.Notethat,forv 62S,alsokAnk (cid:20)kAkn (cid:20)1for
| i v |     |     |     |     |     |     | v   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
v
alln(cid:21)1.Ifv 62S,then,byinduction,theboundin(5.3)impliesja j (cid:20)ka .n/k (cid:20)1
|     |     |     |     |     |     |     | n v | 0 v |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
foralln(cid:21)n
|     | 0 .Therefore |     |     |     |     |     |     |     |
| --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
Y
|     |     | h.a | /Dlog | max¹1;ja | j º: |     |     |     |
| --- | --- | --- | ----- | -------- | ---- | --- | --- | --- |
|     |     |     | n     |          | n v  |     |     |     |
v2S
Toshowtheclaims,itsufficestoobtainsuitableboundsonja j forv 2S.Wefirstprove
|     |     |     |     |     |     | n v |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
theboundin(1).
Letv 2S.Weshowja j (cid:20)cnforsomec 2R(cid:21)1 andalln(cid:21)1.Firstenlargen >m
|     |     | n v |     |     |     |     |     | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
2R(cid:21)1 sothatdnc1Cm=2 (cid:20)cn=6forallc 2R(cid:21)c0 andn(cid:21)n 2R(cid:21)c0
| andpickc |     |     |     |     |     |     | .Letc |     |
| -------- | --- | --- | --- | --- | --- | --- | ----- | --- |
|          | 0   |     |     |     |     |     | 0     |     |
besufficientlylargesothatja j (cid:20)cforalln2¹1;:::;n ºandsothatkB k (cid:20)cforall
|     |     | n v |     |     | 0   |     | i   | v   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
i 2¹1;:::;dº.Enlargingc further,alsosupposekAk (cid:20)c1=3,sothatkAnk (cid:20)cn=3.
|     |     |     |     |     | v   |     |     | v   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Weproceedbyinductiononn.For1(cid:20)n(cid:20)n
0 theclaimistruebychoiceofc.For
n>n ,theinequality(5.3)gives
0
ka .n/k (cid:20)" .dn/(cid:1)c.n(cid:0)n0/=3(cid:1)max¹ka /k kB k (cid:1)ka .nCm(cid:0)j/k º;
| 0   |     |     |     | 0 .n | 0 ; i |     | i   |     |
| --- | --- | --- | --- | ---- | ----- | --- | --- | --- |
|     | v v |     |     |      | v     | v   |     | v   |
wherei 2¹1;:::;dºandj 2¹0;:::;n(cid:0)n (cid:0)1º.Byinductionhypothesis,wecanuse
0
(5.2)toestimateka .nCm(cid:0)j/k (cid:20)c.nCm/=k (cid:20)c.nCm/=2,andtherefore
|     | i                                                       |     | v   |                   |     |                         |     |             |
| --- | ------------------------------------------------------- | --- | --- | ----------------- | --- | ----------------------- | --- | ----------- |
|     | (cid:20)dn(cid:1)c.n(cid:0)n0/=3(cid:1)c(cid:1)c.nCm/=2 |     |     | Ddnc1Cm=2(cid:1)c |     | (cid:0)n0=3(cid:1)c5n=6 |     |             |
| ka  | .n/k                                                    |     |     |                   |     |                         |     | (cid:20)cn: |
| 0   | v                                                       |     |     |                   |     |                         |     |             |
Thusja j (cid:20)cn,asclaimed.
n v
To show (2), we now assume in addition that all roots of p .z/ are contained in
0
¹0º[U.Letv 2S.Weshowthatthereexistsc2R(cid:21)1 suchthatja j (cid:20)nclognforallsuf-
n v
ficientlylargen.Tothisend,firstnotethatwemaychoosec 2R(cid:21)1 andenlargen >m
|     |     |     |     |     |     | 0   |     | 0   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
sothatdc3nsC1 (cid:20)nclog.n/ foralln(cid:21)n (cid:21)c 2R(cid:21)c0
|     |     |     |     | 0 andc | 0 .Nowletc |     | besufficiently |     |
| --- | --- | --- | --- | ------ | ---------- | --- | -------------- | --- |
large so that ja j (cid:20)c for all n2¹1;:::;n º and kB k (cid:20)c for all i 2¹1;:::;dº. By
|     | n v |     |     | 0   | i v |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
.z/,alltheeigenvaluesofAarecontainedin¹0º[U.
ourassumptionontherootsofp
0
Thus kAnk 2 O.ns/ by Lemma 5.1, and we can also assume kAnk (cid:20) cns for n (cid:21) 1,
|     | v   |     |     |     |     |     | v   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
enlargingc ifnecessary.
(cid:21)2>1Cm=n
| Sincek |     | 0 ,enlargingc          |     | further,wemayalsoassume |        |     |     |     |
| ------ | --- | ---------------------- | --- | ----------------------- | ------ | --- | --- | --- |
|        |     | c.logk(cid:0)log.1Cm=n |     |                         | //>sC1 |     |     |     |
0

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     |     |     | 2541 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | ---- |
(cid:20)nc.logk(cid:0)log.1Cm=n0//(cid:0).sC1/.Thendc2 (cid:20)nc.logk(cid:0)log.1Cm=n//(cid:0).sC1/forall
andevendc2
0
n(cid:21)n .
0
Weshowka .n/k (cid:20)nclognforalln(cid:21)n byinduction.Letn(cid:21)n .Thebound(5.3)
|     | 0 v |     | 0   |     | 0   |     |
| --- | --- | --- | --- | --- | --- | --- |
gives
ka .n/k (cid:20)" .dn/cns (cid:1)max¹ka /k kB k (cid:1)ka .nCm(cid:0)j/k º;
|     |       |     | .n ;  |     |     |     |
| --- | ----- | --- | ----- | --- | --- | --- |
|     | 0 v v |     | 0 0 v | i v | i   | v   |
wherei 2¹1;:::;dºandj 2¹0;:::;n(cid:0)n (cid:0)1º.Byinductionhypothesis,wecanuse
0
(5.2)toestimate
(cid:19)clog.nC m/³
|     |                   |             | ² (cid:18) nCm |     |     |     |
| --- | ----------------- | ----------- | -------------- | --- | --- | --- |
|     | ka .nCm(cid:0)j/k | (cid:20)max |                |     | k   |     |
|     | i                 |             | c;             |     | :   |     |
|     |                   | v           |                | k   |     |     |
Withthelatterboundofthemaximum,
|     |     |             | (cid:19)clog.nC | m/  |     |      |
| --- | --- | ----------- | --------------- | --- | --- | ---- |
|     |     | (cid:18) nC | m               |     |     | nC m |
ka .n/k (cid:20)dcnsC1(cid:1)c(cid:1) k (cid:20)dc2nsC1Cclog. /
k
|          | 0 v                                           | k                    |                 |                 |     |     |
| -------- | --------------------------------------------- | -------------------- | --------------- | --------------- | --- | --- |
|          | (cid:20)dc2nsC1CclognCclog.1Cm=n/(cid:0)clogk |                      |                 | (cid:20)nclognI |     |     |
| incaseka | .nCm(cid:0)j/k (cid:20)c wehave               |                      |                 |                 |     |     |
| i        | v                                             |                      |                 |                 |     |     |
|          | ka                                            | .n/k (cid:20)dc3nsC1 | (cid:20)nclogn: |                 |     |     |
0
v
We have thus established the general growth bound for the coefficients of a Mahler
function:theheightofthenthcoefficientisatmostlinearinn.
6. Firstgap:characterizationoftotallyanalyticMahlerfunctions
P1
In this section, we characterize k-Mahler functions f.z/ D a zn 2 Q z with
|         |        |     |     |     | nD0 n |                   |
| ------- | ------ | --- | --- | --- | ----- | ----------------- |
| /2o.n/. | f.z/2Q |     |     |     |       | (cid:74) (cid:75) |
h.a Let z be an M-function. There exists a number field K such
n
that f.z/2K z , and for ev (cid:74) er (cid:75) y place of K, we may consider f.z/ as a power series
v
|     | (cid:74) (cid:75) |     |     |     |     |     |
| --- | ----------------- | --- | --- | --- | --- | --- |
over the algebraic closure C of the completion K . Then f.z/ has a positive radius of
|     | v   |     | v   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
convergence, and it is meromorphic in the open unit disk of C v . Moreover, for all but
finitely many places of K, the radius of convergence of f.z/ is equal to 1. Hence, an
M-functionisgloballyanalytic.Wesaythatf.z/istotallyanalyticif,foreveryplacev
| ofK,f.z/isanalyticintheopenunitdiskofC |     |     | .   |     |     |     |
| -------------------------------------- | --- | --- | --- | --- | --- | --- |
v
P1
Theorem 6.1. Let f.z/ D a zn 2 Q z be a k-Mahler function. The following
nD0 n
|     |     |     | (cid:74) (cid:75) |     |     |     |
| --- | --- | --- | ----------------- | --- | --- | --- |
statementsareequivalent.
(a) h.a /2o.n/.
n
(b) Everynon-zerorootofthek-Mahlerdenominatoroff.z/belongstoU.i.e.,isaroot
ofunity/.
(c) Thepowerseriesf.z/istotallyanalytic.
(d) h.a /2O.log2n/.
n

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     |     |     |     |     | 2542 |
| ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
The crucial step here lies in showing that all roots of the k-Mahler denominator are
contained in ¹0º[U. This relies on the deep results on Mahler’s method by Nishioka,
Philippon, Fernandes, as well as by Adamczewski and Faverjon that were recalled in
Section4.Butfirstweneedthefollowingeasylemma.
Letf.z/DP1
| Lemma6.2. |     |     | a   | zn 2Q | z beapowerseriesthatisnotapolynomial. |     |     |     |     |
| --------- | --- | --- | --- | ----- | ------------------------------------- | --- | --- | --- | --- |
nD0 n
| /2o.n/,thenf.z/hasradiusofco |     |     |     |     | (cid:74) (cid:75)                  |     |     |     |     |
| ---------------------------- | --- | --- | --- | --- | ---------------------------------- | --- | --- | --- | --- |
| Ifh.a n                      |     |     |     |     | nv ergence1foreveryabsolutevalueof |     |     |     | Q.  |
Fixanabsolutevaluej(cid:1)jonQ,andlet
Proof.
(cid:17)(cid:0)1
|     |     |           | (cid:16) | p   |      |                  |     |     |     |
| --- | --- | --------- | -------- | --- | ---- | ---------------- | --- | --- | --- |
|     |     | (cid:26)D | limsup   | n   | ja j | 2R(cid:21)0 [¹1º |     |     |     |
n
n!1
betheradiusofconvergenceoff.z/.
|     | D   |     |     |     |     |     | (cid:26)0 | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- |
We show (cid:26) 1 by contradiction. Suppose first (cid:26) > 1. Choose R with 1 <
>0
(cid:26)0<(cid:26).Sincelimsup p n ja jD1=(cid:26)<1=(cid:26)0,wehaveja j(cid:20).1=(cid:26)0/nforallsufficiently
|     |     | n!1 | n   |     |     | n   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
largen.Sincef isnotapolynomial,thereexistinfinitelymanysuchnwitha ¤0,and
n
fortheseja(cid:0)1j(cid:21).(cid:26)0/n.Onehash.a /Dh.a(cid:0)1/asaconsequenceoftheproductformula.
n
| n   |     |     |     |     | n   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Itfollowsthath.a /Dh.a(cid:0)1/(cid:21)logja(cid:0)1j(cid:21)nlog(cid:26)0,incontradictiontoourassumption.
|     | n   | n   |     | n   |           |     |          |     |     |
| --- | --- | --- | --- | --- | --------- | --- | -------- | --- | --- |
|     |     |     |     |     | (cid:26)0 |     | (cid:21) |     |     |
Suppose now (cid:26) < 1, and choose (cid:26) < < 1. Then, for all n 0, there exists an
0
n (cid:21) n such that ja j (cid:21) .1=(cid:26)0/n. Hence h.a / (cid:21) logja j (cid:21) nlog.1=(cid:26)0/ again yields a
| 0   |     | n   |     |     | n   | n   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
contradiction.
WealsorequirethenotionofCartieroperatorsinthenextproof.
Definition6.3. Foreveryr 2† ,wedefineaCartieroperator(cid:129) WQ z !Q z by
|     |     |     | k         |      |            |       | r   |                   |                   |
| --- | --- | --- | --------- | ---- | ---------- | ----- | --- | ----------------- | ----------------- |
|     |     |     |           |      |            |       |     | (cid:74) (cid:75) | (cid:74) (cid:75) |
|     |     |     | 1         |      | 1          |       |     |                   |                   |
|     |     |     | (cid:16)X |      | (cid:17) X |       |     |                   |                   |
|     |     |     | (cid:129) | a zn | D          | a zn: |     |                   |                   |
|     |     |     | r         | n    |            | knCr  |     |                   |                   |
|     |     |     | nD0       |      | nD0        |       |     |                   |                   |
Notethatifp.z/2QŒz(cid:141),thendeg.(cid:129) .p.z///(cid:20).degp/=k.Moreover,ifj (cid:21)1,then
r
ashortcomputationyields
|     |     | (cid:0) p.z/f.zkj |     | (cid:1)D(cid:129) | .p.z//(cid:1)f.zkj(cid:0)1 |     |     |     |     |
| --- | --- | ----------------- | --- | ----------------- | -------------------------- | --- | --- | --- | --- |
|     |     | (cid:129) r       |     | /                 | r                          |     | /:  |     |     |
Proposition 6.4. Let f.z/ 2 Q z be k-Mahler and let d.z/ 2 QŒz(cid:141) be its k-Mahler
denominator.If(cid:21)2Qisarootof (cid:74) (cid:75) .z/,andj(cid:1)jisanabsolutevalueonQwith0<j(cid:21)j<1,
d
thentheradiusofconvergenceoff.z/withrespecttothisabsolutevalueisstrictlyless
than1.
Proof. Letusfirstconsideraminimalhomogeneousequationassociatedwithf.z/:
|     |     | .z/f.z/Cp | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp |     |     | .z/f.zkd | /D0: |     |       |
| --- | --- | --------- | -------------------------------- | --- | --- | -------- | ---- | --- | ----- |
|     | p 0 |           | 1                                |     |     | d        |      |     | (6.1) |
.z/¤0,thatd
| Byminimal,wemeanthatp |     |     | .z/p |     |     | isminimal,andthatp |     | .z/;:::;p | .z/ |
| --------------------- | --- | --- | ---- | --- | --- | ------------------ | --- | --------- | --- |
|                       |     |     | 0 d  |     |     |                    |     | 0         | d   |
2QŒz(cid:141)arerelativelyprime.Iff.z/D0,thenwecantaked D0andp .z/D1.Thus
0
alsod.z/D1andtheclaimistriviallytrue.Wemayassumef.z/¤0,sothatd (cid:21)1.

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     |     |     |     |     |     | 2543 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
AsinSection4,wecanassumethatthereexistsanumberfieldK containing(cid:21)and
all coefficients of f.z/ as well as the coefficients of the polynomials p .z/;:::;p .z/.
|     |     |     |     |     |     |     |     | 0   | d   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Further,j(cid:1)jonK
|     |     |     | arisesfromaplacevofK,andC |     |     |     | isthealgebraicclosureofthecom- |     |     |
| --- | --- | --- | ------------------------- | --- | --- | --- | ------------------------------ | --- | --- |
v
| pletionK |     | ,withK | denotingthealgebraicclosureofK |     |     |     | insideC | .   |     |
| -------- | --- | ------ | ------------------------------ | --- | --- | --- | ------- | --- | --- |
|          | v   |        |                                |     |     |     |         | v   |     |
Weclaimthatf.z/;:::;f.zkd(cid:0)1/arelinearlyindependentoverK.z/.Bywayofcon-
tradiction,supposethatthisisnotthecase.Thenthereexistq .z/;:::;q .z/2KŒz(cid:141),
|     |     |     |     |     |     |     |     | 0 d(cid:0)1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- |
notallzero,suchthat
.z/f.zkd(cid:0)1
|     |     |     | q   | .z/f.z/C(cid:1)(cid:1)(cid:1)Cq |     |           |     | /D0: |     |
| --- | --- | --- | --- | ------------------------------- | --- | --------- | --- | ---- | --- |
|     |     |     |     | 0                               |     | d(cid:0)1 |     |      |     |
Since the coefficients of q .z/;:::;q .z/ are all algebraic over Q, we can assume
|     |     |     |     | 0   | d   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
.z/2QŒz(cid:141).Lett 2¹0;:::;d (cid:0)1ºbeminimalwithq .z/¤0,sayq .z/D
| q 0 .z/;:::;q |     |     |     |     |     |     |     | t   | t   |
| ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
d
PM b zj withb ,b ¤0.LetmDP1 k(cid:23)m withm 2† bethebase-kexpan-
| jDm                             | j   |     | m M |     |                                       | (cid:23)D0 | (cid:23) | (cid:23) k                       |     |
| ------------------------------- | --- | --- | --- | --- | ------------------------------------- | ---------- | -------- | -------------------------------- | --- |
|                                 |     |     |     |     | beingzero).Setting(cid:129)D(cid:129) |            |          | ı(cid:1)(cid:1)(cid:1)ı(cid:129) |     |
| sionofm(withallbutfinitelymanym |     |     |     |     |                                       |            |          |                                  | ,we |
|                                 |     |     |     |     | (cid:23)                              |            |          | mt                               | m0  |
see(cid:129).q .z//¤0.Then
t
|     |     |     |               | .z//f.z/C(cid:1)(cid:1)(cid:1)C(cid:129).q |     | .z//f.zkd(cid:0)1(cid:0)t |     | /D0 |     |
| --- | --- | --- | ------------- | ------------------------------------------ | --- | ------------------------- | --- | --- | --- |
|     |     |     | (cid:129).q t |                                            |     | d(cid:0)1                 |     |     |     |
is a k-Mahler equation for f.z/, contradicting the minimality of d. Therefore
f.z/;:::;f.zkd(cid:0)1/mustbelinearlyindependentoverK.z/,asclaimed.
Now
|     |     |     |     | 0   | 1   | 0f.zk/1 |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- |
f.z/
|     |     |     |     |                | :          |     | :      |     |     |
| --- | --- | --- | --- | -------------- | ---------- | --- | ------ | --- | --- |
|     |     |     |     | B              | : C DA.z/B |     | :      | C   |     |
|     |     |     |     | @              | : A        | @   | :      | A   |     |
|     |     |     |     | f.zkd(cid:0)1/ |            |     | f.zkd/ |     |     |
with
|     |       |     | 0(cid:0)p1.z/ | (cid:0)p2.z/ | (cid:1)(cid:1)(cid:1) | (cid:0)pd(cid:0)1.z/ | (cid:0)pd.z/1 |                 |     |
| --- | ----- | --- | ------------- | ------------ | --------------------- | -------------------- | ------------- | --------------- | --- |
|     |       |     | p0.z/         | p0.z/        |                       | p0.z/                | p0.z/         |                 |     |
|     |       |     | B             |              | (cid:1)(cid:1)(cid:1) |                      |               | C               |     |
|     |       |     | B 1           | 0            |                       | 0                    |               | 0 C             |     |
|     |       |     | B             |              |                       |                      |               | C               |     |
|     |       |     |               |              | :::                   | :                    |               | :               |     |
|     | A.z/D |     | B             |              |                       | :                    |               | : C 2GL .K.z//: |     |
|     |       |     | B 0           | 1            |                       | :                    |               | : C d           |     |
|     |       |     | B             |              |                       |                      |               | C               |     |
|     |       |     | B : :         | :::          | :::                   |                      |               | : : C           |     |
|     |       |     | :             |              |                       | 0                    |               | :               |     |
|     |       |     | @             |              |                       |                      |               | A               |     |
(cid:1)(cid:1)(cid:1)
|     |     |     | 0   |     | 0   | 1   |     | 0   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ByCorollary4.4,weseethat
|     |     |     |     | f.(cid:21)kn /;f.(cid:21)knC1 |     | /;:::;f.(cid:21)knCd(cid:0)1 |     |     |     |
| --- | --- | --- | --- | ----------------------------- | --- | ---------------------------- | --- | --- | --- |
/
arelinearlyindependentoverK,aslongasnislargeenough,sayn(cid:21)n .
0
Now,iterating(6.1),weobtainanequationoftheform
|     |     | .z/f.z/Cr |     | .z/f.zkn0/C(cid:1)(cid:1)(cid:1)Cr |     |     | .z/f.zkn0Cd(cid:0)1 | /D0; |       |
| --- | --- | --------- | --- | ---------------------------------- | --- | --- | ------------------- | ---- | ----- |
|     |     | r         |     |                                    |     |     |                     |      | (6.2) |
|     |     | 0         |     | 1                                  |     |     | d                   |      |       |
.z/2KŒz(cid:141)arerelatively
| whereweassumewithoutanylossofgeneralitythatr |     |     |     |     |     |     | .z/;:::;r |     |     |
| -------------------------------------------- | --- | --- | --- | --- | --- | --- | --------- | --- | --- |
|                                              |     |     |     |     |     |     | 0         | d   |     |
prime. We claim that f.z/ has a pole at (cid:21). Let us assume by contradiction that f.z/ is
well-definedat(cid:21).Sinced.(cid:21)/D0,itfollowsthatr .(cid:21)/D0andweget
0
.(cid:21)/f.(cid:21)kn0Cd(cid:0)1
|     |     |     | r .(cid:21)/f.(cid:21)kn0/C(cid:1)(cid:1)(cid:1)Cr |     |     |     |     | /D0: |     |
| --- | --- | --- | -------------------------------------------------- | --- | --- | --- | --- | ---- | --- |
|     |     |     | 1                                                  |     |     | d   |     |      |     |

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     |     |     |     |     | 2544 |
| ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
f.(cid:21)kn0/;:::;f.(cid:21)kn0Cd(cid:0)1
Since / are linearly independent over K, all the r .z/ should
i
vanishat(cid:21),contradictingthefactthattheyarerelativelyprime.Hence,f.z/hasapole
at(cid:21)anditsradiusofconvergenceisthereforelessthan1.
WenowhavetheingredientstocharacterizeMahlerfunctionswithh.a /2o.n/.
n
| Proofof | Theorem6.1. | Letf.z/DP1         |     |     | a zn 2Q | z bek-Mahler.                   |     |     |     |
| ------- | ----------- | ------------------ | --- | --- | ------- | ------------------------------- | --- | --- | --- |
|         |             |                    |     | nD0 | n       |                                 |     |     |     |
| (a))(c) |             | /2o.n/.ByLemma6.2t |     |     |         | (cid:74) (cid:75)               |     |     |     |
|         | Supposeh.a  |                    |     |     |         | he seriesf.z/hasradiusofconver- |     |     |     |
n
genceatleast1withrespecttoeveryabsolutevaluej(cid:1)jonQ.
(c))(b) Supposenowf.z/hasradiusofconvergenceatleast1withrespecttoevery
absolutevaluej(cid:1)jonQ.Letd.z/2QŒz(cid:141)bethek-Mahlerdenominatoroff.z/.Suppose
thereexists(cid:21)2QX¹0ºwithd.(cid:21)/D0suchthat(cid:21)isnotarootofunity.ByKronecker’s
|     |     |     |     | j(cid:1)j |     | j(cid:21)j |     |     |     |
| --- | --- | --- | --- | --------- | --- | ---------- | --- | --- | --- |
Theorem there exists an absolute value on Q for which < 1. By Proposition 6.4,
the series f.z/ has radius of convergence strictly less than 1 for this absolute value, a
contradiction.
| (b))(d) |     |     |     |     |     |     | 2   |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Suppose all roots of the k-Mahler denominator d.z/ QŒz(cid:141) of f.z/ are
| containedin¹0º[U.Thenh.a |     |     | /2O.log2n/byProposition5.2(2). |     |     |     |     |     |     |
| ------------------------ | --- | --- | ------------------------------ | --- | --- | --- | --- | --- | --- |
n
| (d))(a) |     | /2O.log2n/impliesh.a |     |     |     | /2o.n/. |     |     |     |
| ------- | --- | -------------------- | --- | --- | --- | ------- | --- | --- | --- |
Clearlyh.a
|     |     | n   |     |     |     | n   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
7. Secondgap:characterizationofregularMahlerfunctions
| Inthissection,wecharacterizeMahlerfunctionsf.z/DP1 |     |     |     |     |     |     | zn2Q |           |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | ---- | --------- | --- |
|                                                    |     |     |     |     |     | nD0 | a n  | z withh.a | n / |
2o.log2n/.Thefollowingresultalsoprovescase(b)ofTheorem1.2. (cid:74) (cid:75)
P1
Theorem 7.1. Let f.z/ D a zn 2 Q z be a k-Mahler function. The following
|     |     |     | nD0 | n   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:74) (cid:75)
statementsareequivalent.
(a) h.a /2o.log2n/.
n
(b) Everynon-zerorootofthek-Mahlerdenominatoroff.z/belongstoU .
k
(c) Thepowerseriesf.z/isk-regular.
/2O.logn/.
(d) h.a
n
/2o.log2n/,theneveryroot(cid:16)ofthek-Mahlerdenom-
| Wealreadyknowthatifh.a |     |     | n   |     |     |     |     |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
inator d.z/ of f.z/ isin ¹0º[U. Thebrunt ofthe workin thissection liesin showing
| (cid:16)2¹0º[U | ,thatis,if(cid:16)¤0,then(cid:16)kj |     |     | ¤(cid:16)forallj |     |     |     |     |     |
| -------------- | ----------------------------------- | --- | --- | ---------------- | --- | --- | --- | --- | --- |
>0.Thisrequiresacarefulanalysis
k
oftheasymptoticsoff.z/atsuchahypotheticalrootofd.z/toestablishacontradiction.
Westartwithsomeestimates.
|           | Letf.z/DP1 |     |       | 2R  |                                       |     |     |     |     |
| --------- | ---------- | --- | ----- | --- | ------------------------------------- | --- | --- | --- | --- |
| Lemma7.2. |            |     | a     | zn  | z beapowerserieswithnon-negativecoef- |     |     |     |     |
|           |            |     | nD0 n |     |                                       |     |     |     |     |
ficients. Suppose there exists 2 R with (cid:74) (cid:75) (cid:20) nclogn for all sufficiently large n. Let
|        |        |                      | c   | >0  | a n            |     |     |     |     |
| ------ | ------ | -------------------- | --- | --- | -------------- | --- | --- | --- | --- |
| c0;"2R | withc0 | >2c.Thenthereexistst |     |     | 2Œ0;1/suchthat |     |     |     |     |
|        | >0     |                      |     |     | 0              |     |     |     |     |
1
|     | X   |     |       |         | 2Œt | ;1/andm(cid:21)c | 0 =.1(cid:0)t/: |     |     |
| --- | --- | --- | ----- | ------- | --- | ---------------- | --------------- | --- | --- |
|     |     | a   | tn <" | forallt |     |                  |                 |     |     |
|     |     | n   |       |         |     | 0                |                 |     |     |
nDdmlog2me

AheightgaptheoremforcoefficientsofMahlerfunctions 2545
Proof. Byassumption,forlargen,
tn (cid:20)exp.clog2nCnlogt/:
|     |     | a n |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
)andn(cid:21)mlog2m,
Wewillshowthat,forsufficientlylargem(ensuredbychoiceoft
0
|     |     | clog2nCnlogt |     | (cid:20) 1nlogt: |     |     |     | (7.1) |
| --- | --- | ------------ | --- | ---------------- | --- | --- | --- | ----- |
2
Wefirstshowhowtoconcludetheproofusing(7.1).Wehavea tn (cid:20)tn=2and
n
p
1
|     |     | tdmlog2me=2 | .1C | t/tdmlog2me=2 |     |     | 2tdmlog2me=2 |         |
| --- | --- | ----------- | --- | ------------- | --- | --- | ------------ | ------- |
| X   | tn  | (cid:20) p  | D   |               |     |     |              | (cid:1) |
|     | a n |             |     |               |     | <   |              |         |
|     |     | 1(cid:0)    | t   | 1(cid:0)t     |     |     | 1(cid:0)t    |         |
nDdmlog2me
Weneedtoboundtherightsidebyaconstant.Usingm(cid:21)c0=.1(cid:0)t/andt 2Œ0;1/,we
have
| (cid:18) | 2tdmlog2me=2(cid:19) |               |              |        | (cid:18)  | (cid:19)               |     |       |
| -------- | -------------------- | ------------- | ------------ | ------ | --------- | ---------------------- | --- | ----- |
|          |                      |               |              | c0logt | c0        |                        |     |       |
| log      |                      | (cid:20)log2C |              | log2   |           | (cid:0)log.1(cid:0)t/: |     | (7.2) |
|          | 1(cid:0)t            |               | 2.1(cid:0)t/ |        | 1(cid:0)t |                        |     |       |
Recalllim logt=.1(cid:0)t/D(cid:0)1andlog2.c0=.1(cid:0)t//(cid:24)log2.1(cid:0)t/fort !1(cid:0).Hence
t!1
!1(cid:0).Choosingt
therightsideof(7.2)tendsto(cid:0)1ast 2Œ0;1/sufficientlycloseto1,
0
weget
1
X
|     |     | tn (cid:20)" |      | 2Œt ;1/andm(cid:21)c |     | 0 =.1(cid:0)t/. |     |     |
| --- | --- | ------------ | ---- | -------------------- | --- | --------------- | --- | --- |
|     |     | a n          | fort | 0                    |     |                 |     |     |
nDdmlog2me
Itremainstoshowtheboundin(7.1).Thelatterisequivalenttoclog2nC1nlogt(cid:20)0.
2
Sincelogt (cid:20)t (cid:0)1(cid:20)(cid:0)c0=m,itsufficestoshow
c0
|     |     | clog2n(cid:0)n | (cid:20)0 | forn(cid:21)mlog2m: |     |     |     |     |
| --- | --- | -------------- | --------- | ------------------- | --- | --- | --- | --- |
(7.3)
2m
WefirstshowthisfornDmlog2m.Now
c0
|     | clog2.mlog2m/(cid:0)m.log2m/ |     |     | (cid:24).c(cid:0)c |     | 0 =2/log2m |     |     |
| --- | ---------------------------- | --- | --- | ------------------ | --- | ---------- | --- | --- |
2m
as a function in m for m!1, and c(cid:0)c0=2 is negative by choice of c0. Thus, for suf-
ficientlylargem,wehaveclog2.mlog2m/(cid:0)m.log2m/ c0 (cid:20)0.Wecanensurealarge
2m
enoughmbychoosingt 2Œ0;1/sufficientlycloseto1.
0
|     |     |     |     | c0 .Theng0.n/D |     | 2clogn,andhence |     |     |
| --- | --- | --- | --- | -------------- | --- | --------------- | --- | --- |
Now,setg.n/WDclog2nandh.n/WDn
|     |             |                     |     | 2m  |     | n        |         |     |
| --- | ----------- | ------------------- | --- | --- | --- | -------- | ------- | --- |
|     |             | 2clogmC2clog.log2m/ |     |     |     | 2c       |         |     |
|     | 0 .mlog2m/D |                     |     |     |     | (cid:24) | (cid:1) |     |
g
|     |     |     | mlog2m |     |     | mlogm |     |     |
| --- | --- | --- | ------ | --- | --- | ----- | --- | --- |
Thus,choosingmsufficientlylarge,wemayalsoensure
c0
|     |     | 0 .mlog2m/(cid:20)h |     | 0 .mlog2m/D |     | (cid:1) |     |     |
| --- | --- | ------------------- | --- | ----------- | --- | ------- | --- | --- |
g
2m
Sinceg.n/isconcaveforn(cid:21)exp.1/,thisensuresg.n/(cid:20)h.n/forn(cid:21)mlog2m.This
proves(7.1)andendstheproofofthelemma.

B.Adamczewski,J.Bell,DanielSmertnig 2546
Lemma7.3. Letf.z/DP1 a zn 2R z beapowerserieswithnon-negativecoef-
nD0 n
ficients.Leta2R(cid:21)0 andb;c 2R >0 .Assu (cid:74) me (cid:75) thatthereexistasequence.t j / j(cid:21)0 !1in
Œ0;1/andm
0
2Z(cid:21)0 suchthat
f.t /(cid:21).1(cid:0)t /aexp.clog2m/tmb forallj (cid:21)0andm(cid:21)m .
j j j 0
Thenthereexistc0 2R andinfinitelymanyn(cid:21)1witha >exp.c0log2n/.
>0 n
Proof. Withoutanylossofgeneralitywecanassumethatthereexistsaconstantc0 >2c
suchthata (cid:20)exp.c0log2n/forallsufficientlylargen.Indeed,otherwisetheresultholds
n
trivially.Bythepreviouslemma,forallsufficientlylargej andm(cid:21)3c0=.1(cid:0)t /,wehave
j
1
X
a tn (cid:20)1:
nj
nDdmlog2me
Letm Dd3c0=.1(cid:0)t /eand
j j
A Dlog (cid:0) .1(cid:0)t /aexp.clog2m /t mjb(cid:1)Dalog.1(cid:0)t /Cclog2m Cm blogt :
j j j j j j j j
Then,forsufficientlylargej,
bmjlog2mj c
X
a tn (cid:21)exp.A /(cid:0)1:
nj j
nD0
Since
(cid:18) 3c0 (cid:19) 3c0
C1 blogt (cid:20)m blogt (cid:20) blogt ;
1(cid:0)t j j j 1(cid:0)t j
j j
and ..logt j /=.1(cid:0)t j // j(cid:21)0 ! (cid:0)1, we find .m j blogt j / j(cid:21)0 ! (cid:0)3c0b. Since we have
log2.1=.1(cid:0)t //Dlog2.1(cid:0)t /andthereforelog2m (cid:24)log2.1(cid:0)t /,weseethatA (cid:24)
j j j j j
clog2m .Choosingj sufficientlylarge,wemayassume
j
c
A (cid:21) log2m :
j j
2
Therefore,againrestrictingtolargeenoughj forthelastinequality,
bmj
X
log2mj c (cid:18)
c
(cid:19)
a tn (cid:21)expA (cid:0)1(cid:21)exp log2m :
nj j
4
j
nD0
Bythepigeonholeprinciple,thereexists0(cid:20)n (cid:20)m log2m suchthat
j j j
(cid:18) (cid:19)
c
a (cid:21)exp log2m =.1Cm log2m /:
nj
4
j j j
Thus
c c
loga (cid:21) log2m (cid:0)log.m log2m C1/(cid:24) log2m :
nj
4
j j j
4
j

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     |     |     |     |     |     |     | 2547 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
Wemayassumeloga (cid:21) c log2m .Tofinish,sincen (cid:20)m log2m ,wehave
|     |     |     | nj  | j   |     |     | j j | j   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
8
|     |     |     | log2n | (cid:20)log2.m | log2m | /(cid:24)log2m |     | :   |     |     |
| --- | --- | --- | ----- | -------------- | ----- | -------------- | --- | --- | --- | --- |
|     |     |     |       | j              | j     | j              | j   |     |     |     |
Wemaytakelog2n (cid:20)2log2m (cid:21) c log2n (cid:21) c log2m
|     |     |     |     | ,sothatloga |     |     | .Sinceloga |     |      |     |
| --- | --- | --- | --- | ----------- | --- | --- | ---------- | --- | ---- | --- |
|     |     | j   |     | j           | nj  | 16  | j          |     | nj 8 | j   |
and .m / ! 1, also .n / ! 1. Thus there are in fact infinitely many distinct
|     | j j(cid:21)0 |     | j   | j(cid:21)0 |     |     |     |     |     |     |
| --- | ------------ | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
suchn .
j
Lemma7.4. Let(cid:16) 2Cwith(cid:16)k D(cid:16).Letp.z/2CŒz(cid:141)withp.0/D1andp.(cid:16)/¤0.Then
|              | 2R  |     |                  |     | 2Œ0;1/withp.(cid:16)tkn/¤0foralln(cid:21)0, |     |     |     |     |     |
| ------------ | --- | --- | ---------------- | --- | ------------------------------------------- | --- | --- | --- | --- | --- |
| thereexistsc |     |     | suchthat,forallt |     |                                             |     |     |     |     |     |
>0
1
|     |     |     |     | ˇ (cid:16)Y     | (cid:17)(cid:0)1ˇ |     |     |     |     |     |
| --- | --- | --- | --- | --------------- | ----------------- | --- | --- | --- | --- | --- |
|     |     |     |     | ˇ p.(cid:16)tkn | ˇ>j1(cid:0)tjc:   |     |     |     |     |     |
|     |     |     |     | ˇ               | / ˇ               |     |     |     |     |     |
nD0
Proof.
Theproofisthesameastheoneofthelowerboundin[2,Lemma9.5andPropo-
sition9.2].Let˛ ;:::;˛ denotetherootsofp.z/(withmultiplicity).Then
|     |     | 1   | s               |     |                                           |     |             |     |     |     |
| --- | --- | --- | --------------- | --- | ----------------------------------------- | --- | ----------- | --- | --- | --- |
|     |     |     | p.z/D.1(cid:0)˛ |     | (cid:0)1z/(cid:1)(cid:1)(cid:1).1(cid:0)˛ |     | (cid:0)1z/: |     |     |     |
|     |     |     |                 |     | 1                                         |     | s           |     |     |     |
Itsufficestoshowtheclaimfor1(cid:0)˛(cid:0)1z.Supposet 2Œ0;1(cid:141)issuchthat(cid:16)tkn ¤˛
for
|     |     |     |     |     | 1   |     |     |     |     | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
alln(cid:21)0.Thentheinfiniteproduct Q1 .1(cid:0)˛(cid:0)1tkn/(cid:0)1converges,and
|     |     |                               |     |          | nD0              | 1        |               |              |     |     |
| --- | --- | ----------------------------- | --- | -------- | ---------------- | -------- | ------------- | ------------ | --- | --- |
|     | ˇ 1 |                               |     | ˇ 1      |                  |          | 1             |              |     |     |
|     | ˇ Y |                               | 1   | ˇ Y      | 1                |          | Y             |              |     |     |
|     |     |                               |     | (cid:21) |                  | (cid:21) | exp.(cid:0)j˛ | (cid:0)1jtkn | /:  |     |
|     | ˇ   | 1(cid:0)˛(cid:0)1(cid:16)tknˇ |     | ˇ        | 1Cj˛(cid:0)1jtkn |          |               | 1            |     |     |
ˇ
|     | nD0 |     | 1   | nD0 | 1   |     | nD0 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Then,by[2,Lemma9.4],
|     | 1   |              |     | (cid:18) |                        |          | 1 tn(cid:19) |     | (cid:0) 1 |     |
| --- | --- | ------------ | --- | -------- | ---------------------- | -------- | ------------ | --- | --------- | --- |
|     | Y   | (cid:0)1jtkn |     |          | (cid:0)1j.1(cid:0)1=k/ | (cid:0)1 | X            |     | j˛ 1 jk   |     |
exp.(cid:0)j˛ /(cid:21)exp (cid:0)j˛ D.1(cid:0)t/ k (cid:0) 1 :
|     |     | 1   |     |     | 1   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n
|     | nD0 |     |     |     |     |     | nD1 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
LetB.(cid:21);r/(cid:18)C,respectivelyB.(cid:21);r/(cid:18)C,denotetheopen,respectivelyclosed,disc
| ofradiusr | 2R(cid:21)0 | withcenter(cid:21)2C. |     |     |     |     |     |     |     |     |
| --------- | ----------- | --------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Lemma 7.5 (Special case of [2, Lemma 10.2]). Let d 2 Z , let (cid:16) 2 CX¹0º be such
>0
that(cid:16)k D(cid:16),andletAWB.0;1/!Cd(cid:2)d
beacontinuous,matrix-valuedfunction.Assume
| thatw.z/2C |     | z d satisfiestheequation |     |     |     |     |     |     |     |     |
| ---------- | --- | ------------------------ | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:74) (cid:75)
|     |     |     | w.(cid:21)/DA.(cid:21)/w.(cid:21)k/ |     | forall(cid:21)2B.0;1/. |     |     |     |     |     |
| --- | --- | --- | ----------------------------------- | --- | ---------------------- | --- | --- | --- | --- | --- |
Assumealsothatthefollowingpropertieshold.
(i) Thecoordinatesofw.z/areanalyticinB.0;1/.
(ii) ThematrixA.(cid:16)/isnotnilpotent.
Theset¹w.(cid:21)/W(cid:21)2B.0;1/ºisnotcontainedinapropervectorsubspaceof Cd.
(iii)
|                 |     | 2R  |                |                       |              | !1inŒ0;1/suchthat |            |     |     |     |
| --------------- | --- | --- | -------------- | --------------------- | ------------ | ----------------- | ---------- | --- | --- | --- |
| Thenthereexistc |     |     | andasequence.t |                       | / j(cid:21)0 |                   |            |     |     |     |
|                 |     |     | >0             |                       | j            |                   |            |     |     |     |
|                 |     |     | kw.t           | (cid:16)/k>j1(cid:0)t | jc           | forallj           | (cid:21)0: |     |     |     |
|                 |     |     |                | j                     | j            |                   |            |     |     |     |

B.Adamczewski,J.Bell,DanielSmertnig 2548
Proof. This is [2, Lemma 10.2] in the special case (cid:18) D 0. We do not assume w.z/ to
becontinuousinB.0;1/,butthisassumptionisneverusedintheproofandistherefore
superfluous.
Lemma7.6. Letb 2Z and a,a0 2Rwitha0 >a >0.Thenthereexistst 2Œ0;1/
>0 0
suchthat
.1(cid:0)t1=b/a >.1(cid:0)t/a0 forallt 2Œt ;1/.
0
Proof. Fort 2Œ0;1/wehave
b(cid:0)1
X
1(cid:0)t D.1(cid:0)t1=b/ ti=b (cid:20)b.1(cid:0)t1=b/:
iD0
Moreover,.1(cid:0)t/a0(cid:0)a <1=ba fort sufficientlycloseto1.Then
.1(cid:0)t1=b/a (cid:21)
.1(cid:0)t/a0
>.1(cid:0)t/a0 :
.1(cid:0)t/a0(cid:0)aba
Armedwiththeseestimates,wecanfinallyproveafurtherrestrictionontherootsof
thek-Mahlerdenominator.Thisisthekeystepinthecurrentsection.Theargumentsare
inmanyaspectsverysimilartothoseusedbyAdamczewskiandBell[2,§11].
Proposition7.7. Letf.z/DP1 a zn2C z beak-Mahlerseriesthatisanalyticin
nD0 n
B.0;1/.Let(cid:16) 2Uwith(cid:16)kj0 D(cid:16) forsomej
0
(cid:74)(cid:21)(cid:75) 1,andletl Dkj0.Supposethereexists
anl-Mahlerequation
p .z/f.z/Dp .z/f.zl/C(cid:1)(cid:1)(cid:1)Cp .z/f.zld /;
0 1 d
withp .z/;:::;p .z/2CŒz(cid:141)coprime,withp .z/p .z/¤0,andsuchthatp .(cid:16)/D0.
0 d 0 d 0
Thenthereexista;b;c 2R >0 ,m 0 ,n 0 2Z(cid:21)0 ,andasequence.t j / j(cid:21)0 !1inŒ0;1/
suchthat
1
ˇX ˇ
ˇ ˇ a nCn0 .(cid:16)t j /nˇ ˇ (cid:21).1(cid:0)t j /aexp.blog2m/t j mc forallj (cid:21)0andm(cid:21)m 0 .
nD0
Proof. ApplyingLemma3.1,thereexistn 0 (cid:21)0andq 0 .z/;:::;q dC1 .z/2CŒz(cid:141)suchthat
a ¤0and
n0
1
X
f 0 .z/D a nCn0 zn
nD0
satisfies
q 0 .z/f 0 .z/Dq 1 .z/f 0 .zl/C(cid:1)(cid:1)(cid:1)Cq dC1 f 0 .zldC1 /;
withq .0/D1,q .(cid:16)/D0,andq .(cid:16)/¤0forsomei 2¹1;:::;d C1º.
0 0 i
Let(cid:23)
i
2Z(cid:21)0 betheorderofvanishingofq
i
.z/at(cid:16).Define
² (cid:23) C.i (cid:0)1/(cid:23) ³
r WDmin i 0 Wi 21;:::;d C1 2Q(cid:21)0 :
i

AheightgaptheoremforcoefficientsofMahlerfunctions 2549
Since(cid:23) >0and(cid:23) D0forsomei 2¹1;:::;d C1º,wehaver <(cid:23) .Defining
0 i 0
g.z/WDf .(cid:16)z/ Y 1 q 0 .(cid:16)zln/
0 .1(cid:0)zln/r
nD0
weobtain
g.z/D d X C1 r .z/g.zli / with r .z/Dq .(cid:16)z/ 1 i Y (cid:0)1 q 0 .(cid:16)zln/ 2C.z/:
i i i .1(cid:0)z/r .1(cid:0)zln/r
iD1 nD1
Intheexpressionforr
.z/,thedenominatorhasrootsatevery!2Cforwhich!li(cid:0)1D1.
i
If! ¤1,thenr <(cid:23) guaranteesthatr .z/doesnotactuallyhaveapoleat!.For! D1,
0 i
thisisensuredbyir (cid:20)(cid:23) C.i (cid:0)1/(cid:23) .Thus,allr .z/areinfactpolynomials.Moreover,
i 0 i
bychoiceofr,thereexistsani 2¹1;:::;d C1ºsuchthatr .1/¤0.
0 i0
Claim. Thereexista2R >0 andasequence.t j / j(cid:21)0 !1inŒ0;1/with
jg.t /j(cid:21).1(cid:0)t /a:
j j
Proof of Claim. First we deal with the degenerate case in which g.z/ is constant. Then
g.z/Dg.0/andfromthedefinitionofgweseeg.0/¤0sincef .0/¤0andq .0/D1.
0 0
Choosing a D1, any sequence .t j / j(cid:21)0 !1 in Œ0;1/ satisfies jg.t j /j>1(cid:0)t j for suffi-
cientlylargej.Fromnowonwemayassumethatg.z/isnotconstant.
We are going to apply Lemma 7.5. Denote by k(cid:1)k the maximum norm with respect
toj(cid:1)j.Letw.z/D.g.z/;g.zl/;:::;g.zld//T and
0 1
r 1 .z/ r 2 .z/ ::: r d(cid:0)1 .z/ r d .z/ r dC1 .z/
B 1 0 ::: 0 0 0 C
B C
B 0 1 ::: 0 0 0 C
B C
A.z/DB B : : : 0 ::: : : : : : : : : : C C 2C.z/.dC1/(cid:2).dC1/:
B C
B : : C
B : : C
: : ::: 1 0 0
@ A
0 0 ::: 0 1 0
Thenw.z/DA.z/w.zl/.ThecoordinatesofA.z/arepolynomialsandhenceofcourse
continuous.WeverifytheconditionsofLemma7.5.
(i)Thecoordinatesofw.z/areanalyticinB.0;1/sinceg.z/isanalyticinB.0;1/.
(ii)ThecharacteristicpolynomialofA.z/is
ydC1(cid:0)r
1
.z/yd (cid:0)(cid:1)(cid:1)(cid:1)(cid:0)r
dC1
.z/2C.z/Œy(cid:141):
Sincer .1/¤0,thematrixA.1/isnotnilpotent.
i0
(iii)SupposethatS D¹w.(cid:21)/W(cid:21)2B.0;1/ºiscontainedinapropersubspaceofCd.
Thenthereexist˛ ;:::;˛ 2C,notallzero,suchthat˛ g.(cid:21)/C(cid:1)(cid:1)(cid:1)C˛ g.(cid:21)ld/D0for
0 d 0 d
all(cid:21)2B.0;1/.Sinceg.z/isanalyticinB.0;1/thisforces˛ g.z/C(cid:1)(cid:1)(cid:1)C˛ g.zld/D0.
0 d
But then g.z/ is constant by [2, Lemma 7.9], a contradiction. Hence the set S is not
containedinapropersubspaceofCd.

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     |     |     |     |     |     | 2550 |
| ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
ApplyingLemma7.5,thereexista2R andasequence.t / !1inŒ0;1/such
|     |     |     |     |     | >0  |     |     | j j(cid:21)0 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- |
that
|     |     |     | kw.t | /k>.1(cid:0)t | /a  |         | (cid:21)0: |     |     |     |
| --- | --- | --- | ---- | ------------- | --- | ------- | ---------- | --- | --- | --- |
|     |     |     |      | j             | j   | forallj |            |     |     |     |
Restrictingtoasubsequenceandmakingasubstitution,wemayassumethatthereexists
i 2Œ0;d(cid:141)andb Dli suchthatjg.t /j>.1(cid:0)t1=b/a forj (cid:21)0.ApplyingLemma7.6and
|     |     |     |     | j   |     | j   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
replacingabyaslightlylargerconstant,wemayactuallytakejg.t /j>.1(cid:0)t /a
|              |     |     |     |     |     |     |     | j   | j   | forall  |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
| j (cid:21)0. |     |     |     |     |     |     |     |     |     | (Claim) |
BytheresultofMahler(seeExample(d)inSection2),thereexistsaconstantc2R
>0
(cid:21)0,
suchthat,forsomem
0
|     |     |     | 1            |            | 1        |                |     |     |     |     |
| --- | --- | --- | ------------ | ---------- | -------- | -------------- | --- | --- | --- | --- |
|     |     |     | Y            |            | X        |                |     |     |     |     |
|     |     |     | .1(cid:0)tln | / (cid:0)1 | (cid:21) | exp.clog2n/tn: |     |     |     |     |
|     |     |     |              | j          |          |                |     | j   |     |     |
|     |     |     | nD0          |            | nDm0     |                |     |     |     |     |
Thus
1
Y
|     |     |     | .1(cid:0)tln | / (cid:0)1 (cid:21)exp.clog2m/tm |     |     | forallm(cid:21)m | .   |     |     |
| --- | --- | --- | ------------ | -------------------------------- | --- | --- | ---------------- | --- | --- | --- |
|     |     |     | j            |                                  |     | j   |                  | 0   |     |     |
nD0
The lower bound for g.z/ together with the fact that f 0 .z/ is analytic in B.0;1/
impliesq .(cid:16)tln /¤0foralln(cid:21)0.ByLemma7.4,thereexistsa0 2R suchthat
|       | 0 j       |                                      |              |                 |       |       |              | >0  |     |     |
| ----- | --------- | ------------------------------------ | ------------ | --------------- | ----- | ----- | ------------ | --- | --- | --- |
|       |           | 1                                    |              | ln              |       |       |              |     |     |     |
|       |           | ˇ                                    | .1 (cid:0) t | / (cid:23)0ˇ    |       |       |              |     |     |     |
|       |           | ˇ Y                                  |              | j ˇ >.1(cid:0)t |       | /a0   |              |     |     |     |
|       |           | ˇ                                    |              | ˇ               | j     | forj  | largeenough. |     |     |     |
|       |           | ˇ                                    | q .(cid:16)  | t ln / ˇ        |       |       |              |     |     |     |
|       |           | nD0                                  | 0            | j               |       |       |              |     |     |     |
|       | D(cid:23) | (cid:0)r >0,weconclude,form(cid:21)m |              |                 |       |       |              |     |     |     |
| Withb |           |                                      |              |                 |       | ,that |              |     |     |     |
|       | 0         |                                      |              |                 |       | 0     |              |     |     |     |
|       |           |                                      | ˇ            | 1 1(cid:0)      | n rˇ  |       |              |     |     |     |
|       |           |                                      |              | Y .             | t l / |       |              |     |     |     |
jf (cid:16)/jDjg.t /j(cid:1) ˇ j ˇ >.1(cid:0)t /aCa0 exp.cblog2m/t mb:
|     | 0 .t j |     | j ˇ |             | ˇ         |     | j   |     |     |     |
| --- | ------ | --- | --- | ----------- | --------- | --- | --- | --- | --- | --- |
|     |        |     | ˇ   | q .(cid:16) | t l n / ˇ |     |     |     | j   |     |
|     |        |     |     | nD0 0       | j         |     |     |     |     |     |
Letf.z/DP1
| Proposition7.8. |     |     |     | a   | zn2Q | z bek-Mahlerandsupposethath.a |     |     |     | /2  |
| --------------- | --- | --- | --- | --- | ---- | ----------------------------- | --- | --- | --- | --- |
|                 |     |     |     | nD0 | n    |                               |     |     |     | n   |
o.log2n/.Thentherootsofthek-Mahlerdenom (cid:74) (cid:75) atoroff.z/arecontainedin¹0º[U
|     |     |     |     |     |     | in  |     |     |     | k . |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2QX¹0ºissuch
Proof. Letd.z/bethek-Mahlerdenominatoroff.z/.Supposethat(cid:16)
thatd.(cid:16)/D0.Then(cid:16) 2UbyTheorem6.1.Wehavetoshow(cid:16)kj ¤(cid:16) forallj (cid:21)1.
Supposetothecontrarythat(cid:16)kj0
|     |     |     |     | D(cid:16)forsomej |     |     | (cid:21)1.Letl | Dkj0.Thenf.z/isalso |     |     |
| --- | --- | --- | --- | ----------------- | --- | --- | -------------- | ------------------- | --- | --- |
0
|                         |     |     |     |             | .z/2QŒz(cid:141)becoprime,withp |     |     |     | .z/¤0,   |     |
| ----------------------- | --- | --- | --- | ----------- | ------------------------------- | --- | --- | --- | -------- | --- |
| l-MahlerbyLemma3.2.Letp |     |     |     | 0 .z/;:::;p | d                               |     |     |     | 0 .z/p d |     |
suchthat
|     |     |     | .z/f.z/Dp | .z/f.zl/C(cid:1)(cid:1)(cid:1)Cp |     |     | .z/f.zld |     |     |     |
| --- | --- | --- | --------- | -------------------------------- | --- | --- | -------- | --- | --- | --- |
|     |     | p   | 0         | 1                                |     |     |          | /:  |     |     |
d
Sincethisisalsoak-Mahlerequationforf.z/,thek-Mahlerdenominatord.z/divides
p .z/,hencep .(cid:16)/D0.FixanyembeddingQ,!C,andtherebyanarchimedeanabso-
| 0   |     | 0   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
lute value on Q. We apply Proposition 7.7 to conclude that there exist a;b;c R ,
>0
| m ;n | 2Z(cid:21)0 | ,andasequence.t |     | /            | !1inŒ0;1/suchthat |     |     |     |     |     |
| ---- | ----------- | --------------- | --- | ------------ | ----------------- | --- | --- | --- | --- | --- |
| 0    | 0           |                 |     | j j(cid:21)0 |                   |     |     |     |     |     |
jf /j(cid:21).1(cid:0)t /aexp.blog2m/tmc (cid:21)0andm(cid:21)m
|     |     | .(cid:16)t |     |     |     | forallj |     |     | ,   |     |
| --- | --- | ---------- | --- | --- | --- | ------- | --- | --- | --- | --- |
|     | 0   | j          | j   |     |     | j       |     |     | 0   |     |

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     |     |     |     |     | 2551 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ---- |
wheref .z/DP1 a zn.Since P1 ja jtn (cid:21)jf .(cid:16)t/jfort 2Œ0;1/,thecon-
|     | 0   | nD0 | nCn0 | nD0 | nCn0 | 0   |     |     |
| --- | --- | --- | ---- | --- | ---- | --- | --- | --- |
P1
ditionsof Lemma 7.3are satisfiedfor ja jzn. Thusthere exist c0 2R such
|     |     |     |     |     | nD0 nCn0 |     |     | >0  |
| --- | --- | --- | --- | --- | -------- | --- | --- | --- |
thatja j(cid:21)exp.c0log2n/infinitelyoften.Thush.a /62o.log2n/;acontradiction.
|     | n   |     |     |     | n   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
Once we know that all roots of the k-Mahler denominator of f.z/ are contained in
¹0º[U it is not hard to show that f.z/ is k-regular. This was shown by Dumas [23,
k
Théorème30];seealso[16,Proposition2].Werecalltheproof.
|                   |                 |                                          | consistsofallrootsofunity(cid:16)forwhich(cid:16)kj |     |     |     | ¤(cid:16)forallj | (cid:21)1. |
| ----------------- | --------------- | ---------------------------------------- | --------------------------------------------------- | --- | --- | --- | ---------------- | ---------- |
|                   | KeepinmindthatU |                                          | k                                                   |     |     |     |                  |            |
| Inparticular,162U |                 | .By[2,Proposition7.8],theinfiniteproduct |                                                     |     |     |     |                  |            |
k
1
|     |     |     |     | Y .1(cid:0)(cid:16) | (cid:0)1zkn (cid:0)1 |     |     |     |
| --- | --- | --- | --- | ------------------- | -------------------- | --- | --- | --- |
/
nD0
2U
| isk-regularfor(cid:16) |     |     | k . |     |     |     |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Proposition7.9. Letf.z/DP1 a zn2Q z beak-Mahlerseriesandsupposethat
|     |                                   |     | nD0 | n   |                   |     |     |     |
| --- | --------------------------------- | --- | --- | --- | ----------------- | --- | --- | --- |
|     |                                   |     |     |     | (cid:74) (cid:75) |     |     |     |
| h.a | /2o.log2n/.Thenf.z/isak-regularpo |     |     |     | w erseries.       |     |     |     |
n
Proof. Since every polynomial is k-regular, and sums of k-regular sequences are k-
|                                     |     |     |     | P1  |                   |     | (cid:21)0.ByLemma3.1 |     |
| ----------------------------------- | --- | --- | --- | --- | ----------------- | --- | -------------------- | --- |
| regular,itsufficestoshowtheclaimfor |     |     |     |     | a nCn0 znforsomen |     |                      |     |
|                                     |     |     |     |     | nD0               |     | 0                    |     |
wemaythereforeassumed.0/D1forthek-Mahlerdenominatord.z/off.z/.ByPropo-
sition7.8,allrootsofd.z/arecontainedinU .ByTheorem3.8wecanwrite
k
g.z/
f.z/D
|     |     |     |     |     | Q1 d.zkn/ |     |     |     |
| --- | --- | --- | --- | --- | --------- | --- | --- | --- |
nD0
withak-Beckerseriesg.z/.ByTheorem3.7,theseriesg.z/isk-regular.Because
1
|     |     |     |     | Y .1(cid:0)(cid:16) | (cid:0)1zkn (cid:0)1 |     |     |     |
| --- | --- | --- | --- | ------------------- | -------------------- | --- | --- | --- |
/
nD0
2
is k-regular for (cid:16) U k , and products of k-regular series are k-regular, also f.z/ is
k-regular.
AlloucheandShallit[9,Theorem2.10]showja j2O.nc/foraC-valuedk-regular
n
sequence.Asimilarargumentboundstheheightofthecoefficients.
|            |     | Iff.z/DP1 |     | 2Q  |                       |     | /2O.logn/. |     |
| ---------- | --- | --------- | --- | --- | --------------------- | --- | ---------- | --- |
| Lemma7.10. |     |           | a   | zn  | z isk-regular,thenh.a |     |            |     |
|            |     |           | nD0 | n   |                       |     | n          |     |
(cid:74) (cid:75)
2†(cid:3)
Proof. Forn2Z(cid:21)0 ,werecallthathni isthecanonicalbase-kexpansionofn.By
k k
2Z(cid:21)0
Theorem3.5thereexistsalinearrepresentation.u;(cid:22);v/(ofsomedimensiond )
suchthata Du(cid:22).hni /vforalln2Z(cid:21)0 .Moreover,usingbasicpropertiesoftheloga-
|     | n   |     | k   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
rithmicWeilheight(see[45,Chapter3]),wededucethat
(cid:3)
|     |     |     | h.u(cid:22).w/v/2O.jwj/ |     | forw | 2† . |     |     |
| --- | --- | --- | ----------------------- | --- | ---- | ---- | --- | --- |
k
| Notingthatjhni |     | j2O.logn/,weobtainh.a |     |     | /2O.logn/. |     |     |     |
| -------------- | --- | --------------------- | --- | --- | ---------- | --- | --- | --- |
|                |     | k                     |     |     | n          |     |     |     |
Atthispoint,wearereadytoproveTheorem7.1.

B.Adamczewski,J.Bell,DanielSmertnig 2552
| ProofofTheorem7.1. | Letf.z/DP1 | zn      | 2Q                     |
| ------------------ | ---------- | ------- | ---------------------- |
|                    |            | nD0 a n | z beak-Mahlerfunction. |
(cid:74) (cid:75)
(a))(b) Suppose h.a / 2 o.log2n/. By Propo sit ion 7.8 all roots of the k-Mahler
n
denominatoroff.z/arecontainedin¹0º[U
k .
(b))(c) Suppose that all roots of the k-Mahler denominator are contained in
¹0º[U
.Thenf.z/isk-regularbyProposition7.9.
k
| (c))(d) Supposef.z/isk-regular.Thenh.a |     |     | /2O.logn/byLemma7.10. |
| -------------------------------------- | --- | --- | --------------------- |
n
| (d))(a) Clearlyh.a | /2O.logn/impliesh.a |     | /2o.log2n/. |
| ------------------ | ------------------- | --- | ----------- |
|                    | n                   |     | n           |
8. Thirdgap:word-convolutionproductsofautomaticsequences
Inthissection,wecharacterizeMahlerfunctionsf.z/DP1
a zn2Q z withh.a /
nD0 n n
2o.logn/.Theargumentsaresimilartotheonesusedin[15,18].Asbefo (cid:74) (cid:75)
re, weactually
proveamoreextensivecharacterizationinvolvingastructuralproperty.
Beforestatingthemainresultofthissection,wefirstrecallthedefinitionoftheword-
convolutionproductfollowing[18].
Definition8.1. Giventwosequencesofcomplexnumbers.a.n// and.b.n// ,their
n(cid:21)0 n(cid:21)0
| word-convolutionproductisthesequencea? |     |     | bdefinedby |
| -------------------------------------- | --- | --- | ---------- |
w
s
X
|     | a? b.n/D | a.Œi (cid:1)(cid:1)(cid:1)i | (cid:141) /b.Œi (cid:1)(cid:1)(cid:1)i (cid:141) /; |
| --- | -------- | --------------------------- | --------------------------------------------------- |
|     | w        | 1 j                         | k jC1 s k                                           |
jD0
| wherehni Di | (cid:1)(cid:1)(cid:1)i 2†(cid:3). |     |     |
| ----------- | --------------------------------- | --- | --- |
| k 1         | s                                 |     |     |
k
Wealsoneedthenotionoftamesemigroupofmatrices.
Definition8.2. Letd beapositiveinteger.Asemigroup(cid:19) (cid:18)Kd(cid:2)d ofmatricesistame
| ifalleigenvaluesofallmatricesA2(cid:19) |     | arecontainedin¹0º[U. |     |
| --------------------------------------- | --- | -------------------- | --- |
Wearenowreadytostatethemainresultofthissection.Wealreadyknowthatak-
Mahlerfunctionwithh.a /2O.logn/isk-regular.Thesequence.a / ofcoefficients
n n n(cid:21)0
thereforehasaminimallinearrepresentation.u;(cid:22);v/byTheorem3.5.
|     | D P1 | zn 2 |     |
| --- | ---- | ---- | --- |
Theorem 8.3. Let f.z/ a Q z be a k-Mahler function. The following
|                          | nD0 | n                 |     |
| ------------------------ | --- | ----------------- | --- |
| statementsareequivalent. |     | (cid:74) (cid:75) |     |
/2o.logn/.
(a) h.a n
(b) For every minimal linear representation .u;(cid:22);v/ of .a n / n(cid:21)0 , the matrix semigroup
(cid:22).†(cid:3)/istame.
k
(c) The sequence .a / is a Q-linear combination of word-convolution products of
n n(cid:21)0
k-automaticsequences.
(d) h.a /2O.loglogn/.
n
Ourfirstgoalistousetheadditionalrestrictionh.a /2o.logn/toobtainarestriction
n
on the possible eigenvalues of the matrices (cid:22).w/. The following lemma is similar to
[15,Lemma2.3].

| AheightgaptheoremforcoefficientsofMahlerfunctions |       |                |                                                     |     |     |     |     |     | 2553 |
| ------------------------------------------------- | ----- | -------------- | --------------------------------------------------- | --- | --- | --- | --- | --- | ---- |
|                                                   | Let.a |                | beak-regularsequenceinQ,withaminimallinearrepresen- |     |     |     |     |     |      |
| Lemma8.4.                                         |       | n / n(cid:21)0 |                                                     |     |     |     |     |     |      |
tation.u;(cid:22);v/.Supposeh.a /2o.logn/.Thenthefinitelygeneratedmatrixsemigroup
n
(cid:22).†(cid:3)/istame.
k
Du(cid:22).w/vforallw2†(cid:3).
Proof. Bydefinitionofthelinearrepresentation,wehavea
|     |     |     |     |     |     |     | Œw(cid:141)k |     | k   |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- |
Since Œw(cid:141) 2 O.kjwj/ for all w 2 †(cid:3), our assumption on the sequence translates into
k
k
h.u(cid:22).w/v/2o.jwj/.
D
Write d for the dimension of .u;(cid:22);v/. If d 0, the claim is trivially true. Let
d > 0. Suppose there exist a word w 2 †(cid:3) and (cid:21) 2 QX¹0º not a root of unity such
k
d(cid:2)1
that (cid:21) is an eigenvalue of (cid:22).w/. Then ther e exists a non-zero vector v 2 Q with
0
| D(cid:21)v |     |     |     |     |     |     |     |     | 2†(cid:3) |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --------- |
(cid:22).w/v 0 0 .Byminimalityofthelinearrepresentation,thereexistw 1 ;:::;w d
|     |     |     |     |     |     | d(cid:2)1 |     |     | k   |
| --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- |
suchth at(cid:22).w /v;:::;(cid:22).w /v formabasisofQ .Let˛ ;:::;˛ 2 Qbesu chtha t
|     | 1                          |     | d   |     |     |     | 1   | d              |                  |
| --- | -------------------------- | --- | --- | --- | --- | --- | --- | -------------- | ---------------- |
| D   | /vC(cid:1)(cid:1)(cid:1)C˛ |     |     |     |     |     |     | ¹u(cid:22).w0/ | W w0 2 †(cid:3)º |
v 0 ˛ 1 (cid:22).w 1 (cid:22).w /v. Again by minimality, the set
|           |                         |     | d d |           |                        |     |     |     | k   |
| --------- | ----------------------- | --- | --- | --------- | ---------------------- | --- | --- | --- | --- |
| 1(cid:2)d | .Thereforethereexistsw0 |     |     | 2†(cid:3) | suchthatu(cid:22).w0/v |     |     |     |     |
| spansQ    |                         |     |     |           |                        |     |     | ¤0. |     |
|           |                         |     |     |           | k                      |     | 0   |     |     |
Now
d
X
|     | ˛ u(cid:22).w | 0   | wnw /v Du(cid:22).w |     | 0 /(cid:22).wn/v | D(cid:21)nu(cid:22).w |     | 0 /v ¤0: |     |
| --- | ------------- | --- | ------------------- | --- | ---------------- | --------------------- | --- | -------- | --- |
|     | i             |     | i                   |     |                  | 0                     |     | 0        |     |
iD1
Since (cid:21) is not a root of unity, there exists an absolute value j(cid:1)j on Q with j(cid:21)j > 1. We
|     |     |     | 2¹1;::: | dºwith |     |     |     |     |     |
| --- | --- | --- | ------- | ------ | --- | --- | --- | --- | --- |
concludethatthereexistsani
ju(cid:22).w0/v
j
|     |     | j˛  | u(cid:22).w 0 wnw | /vj(cid:21)j(cid:21)jn(cid:1) |     |     | 0   |     |     |
| --- | --- | --- | ----------------- | ----------------------------- | --- | --- | --- | --- | --- |
|     |     |     | i                 | i                             |     |     |     |     |     |
d
forinfinitelymanyn(cid:21)0.Hencethereexistsc0 2R suchthat,forthesen(cid:21)0,
>0
|     |     | h.u(cid:22).w | 0 wnw /v/(cid:21)logju(cid:22).w |     |     | 0 wnw | /vj(cid:21)nc | 0 : |     |
| --- | --- | ------------- | -------------------------------- | --- | --- | ----- | ------------- | --- | --- |
|     |     |               | i                                |     |     |       | i             |     |     |
Thisisacontradiction.
Tamesemigroupsaffordaparticularblockdiagonaldecomposition.
d(cid:2)d
Lemma 8.5. Let (cid:19) (cid:18) Q be a finitely generated tame semigroup. Then there exist
di (cid:2)di
d ;:::;d 2Z(cid:21)0 withd Dd C(cid:1)(cid:1)(cid:1)Cd ,finitesemigroups(cid:19) 2Q fori2¹1;:::;rº,
| 1 r |     |     | 1   | r   |     |     | i   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2GL
| andamatrixT |     | .Q/suchthat |     |     |     |     |     |     |     |
| ----------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- |
d
|     |     |     | 0        | d1 (cid:2)d2 | d1 (cid:2)d3 |     | d1  | (cid:2)dr 1 |     |
| --- | --- | --- | -------- | ------------ | ------------ | --- | --- | ----------- | --- |
|     |     |     | (cid:19) | Q            | Q            | ::: | Q   |             |     |
1
|     |                   |           | B                  |          | d2 (cid:2)d3 |     | d2       | (cid:2)drC |     |
| --- | ----------------- | --------- | ------------------ | -------- | ------------ | --- | -------- | ---------- | --- |
|     |                   |           | B0                 | (cid:19) | Q            | ::: | Q        | C          |     |
|     |                   |           | B                  | 2        |              |     |          | C          |     |
|     | (cid:0)1(cid:19)T |           |                    |          |              |     | d3       | (cid:2)drC |     |
|     | T                 | (cid:18)B | 0                  | 0        | (cid:19)     | ::: | Q        | :          |     |
|     |                   |           | B                  |          | 3            |     |          | C          |     |
|     |                   |           | B :                | :        | :            |     |          | : C        |     |
|     |                   |           | B :                | :        | :            | ::: |          | : C        |     |
|     |                   |           | :                  | :        | :            |     |          | :          |     |
|     |                   |           | @                  |          |              |     |          | A          |     |
|     |                   |           | 0                  | 0        | 0            | ::: | (cid:19) | r          |     |
|     |                   | d(cid:2)d | (cid:22).†(cid:3)/ |          |              |     |          |            |     |
Proof. If (cid:19) spans Q , then is finite [18, Lemma 4] and we are done. Other-
k
wise,weiterate[18,Lemma5]togetablock-upper-triangulardecompositionwithfinite
semigroupdiagonals.
Theargumentsinthefollowingproofaresimilarto[15,Theorem2.6].

B.Adamczewski,J.Bell,DanielSmertnig 2554
ProofofTheorem8.3. Letf.z/DP1 a zn 2Q z bek-Mahler.
nD0 n
(a))(b) Suppose h.a n / 2 o.logn/. Then .a n / (cid:74) n(cid:21) (cid:75) 0 is k-regular by Theorem 7.1.
Lemma8.4impliesthat(cid:22).†(cid:3)/istame.
k
(b))(d) Let .u;(cid:22);v/ be a minimal linear representation of the k-regular sequence
.a n / n(cid:21)0 . Suppose (cid:22).†(cid:3) k / is tame. We have to show h.a n / 2 O.loglogn/. For this, it
sufficestoshowh.u(cid:22).w/v/2O.logjwj/fornon-emptywordsw 2†(cid:3).Wecanapply
k
Lemma8.5.Thus,thereexistsafinitesemigroup(cid:19) ofblock-diagonalmatricessuchthat,
after a change of basis, for every w 2 †(cid:3) the matrix (cid:22).w/ is of the form DCN with
k
D2(cid:19) andN strictlyuppertriangular.Wemayassumethat(cid:19) containstheidentitymatrix.
Since† isfinite,thereexistsafinitesetN ofstrictlyuppertriangularmatricessuchthat
k
(cid:22).† /(cid:18)(cid:19) CN.
k
LetwDa (cid:1)(cid:1)(cid:1)a 2†(cid:3) witha ;:::;a 2† ,andlet(cid:22).a /DD CN withD 2(cid:19)
1 l k 1 l k i i i i
andN 2N.ForJ (cid:18)¹1;:::;lºwithJ D¹j <(cid:1)(cid:1)(cid:1)<j ºdefine
i 1 r
b J DuD 1 (cid:1)(cid:1)(cid:1)D j1 (cid:0)1 N j1 D j1 C1 (cid:1)(cid:1)(cid:1)D j2 (cid:0)1 N j2 D j2 C1 (cid:1)(cid:1)(cid:1)D jr (cid:0)1 N jr D jr C1 (cid:1)(cid:1)(cid:1)D l v:
Then
X
u(cid:22).w/v Du(cid:22).a (cid:1)(cid:1)(cid:1)a /v Du.D CN /(cid:1)(cid:1)(cid:1).D CN /v D b :
1 l 1 1 l l J
J(cid:18)¹1;:::;lº
Anyproductthatincludesd ormoreoftheN ’sis0,andhenceb D0whenever#J (cid:21)d.
i J
Thus,theprevioussumreducesto
X
u(cid:22).w/v D b :
J
J(cid:18)¹1;:::;lº
#J<d
This sum has at most (cid:0) l (cid:1)C(cid:1)(cid:1)(cid:1)C(cid:0)l(cid:1) (cid:20) Cld(cid:0)1 non-zero terms for some constant
d(cid:0)1 0
C 2 R >1 . As (cid:19) is a semigroup, each product D ji C1 (cid:1)(cid:1)(cid:1)D jiC1 (cid:0)1 is again contained in
thefiniteset(cid:19).Hence
# ® b WJ (cid:18)¹1;:::;lº¯(cid:20)d#(cid:19)d#Nd(cid:0)1 <1:
J
Let K be the number field generated by the finitely many coordinates of u, v, and
(cid:22).a/ for a 2 † . Then b 2 K for each J (cid:18) ¹1;:::;lº. Since there are only finitely
k J
manyoftheseelements,foreveryplacevofK thereexistsaconstantc
v
2R
>0
suchthat
jb j (cid:20)c forallJ (cid:18)¹1;:::;lº,andwecantakec D1forallbutfinitelymanyplaces.
J v v v
Form2Z(cid:21)0 ,let
²
m ifvisarchimedean,
" .m/D
v 1 ifvisnon-archimedean.
Note Q " .m/(cid:20)mŒKWQ(cid:141).Withthisdefinitionju(cid:22).w/vj (cid:20)" .Cld(cid:0)1/c and
v2MK v v v v
h.u(cid:22).w/v/Dlog Y max¹1;ju(cid:22).w/vj º(cid:20)log Y max¹1;" .Cld(cid:0)1/c º
v v v
v2MK v2MK
(cid:20)log (cid:0) .Cld(cid:0)1/ŒKWQ(cid:141)(cid:1)Clog (cid:16) Y max¹1;c º (cid:17) 2O.logl/:
v
v2MK
Sincel Djwjthisprovestheclaim.

AheightgaptheoremforcoefficientsofMahlerfunctions 2555
| (d))(a) Clearlyh.a | /2O.loglogn/impliesh.a |     | /2o.logn/. |
| ------------------ | ---------------------- | --- | ---------- |
|                    | n                      |     | n          |
Finally,theequivalence(b),(c)ispreciselytheequivalenceprovedbyBell,Coons,
13(i),(ii)]
and Hare [18, Theorem (which does not require the sequences to be
Z-valued).
9. Fourthgap:characterizationofautomaticMahlerfunctions
Inthissection,wecharacterizeMahlerfunctionsf.z/DP1 zn2Q
a z withh.a /
nD0 n n
2o.loglogn/,extending[17,Theorem1.1]. (cid:74) (cid:75)
P1
Theorem 9.1. Let f.z/ D a zn 2 Q z be a k-Mahler function. The following
|     | nD0 n |     |     |
| --- | ----- | --- | --- |
(cid:74) (cid:75)
statementsareequivalent.
(a) h.a /2o.loglogn/.
n
(b) Foreveryminimallinearrepresentationof.a / ,thematrixsemigroup(cid:22).†(cid:3) /is
n n(cid:21)0 k
finite.
(c) Thepowerseriesf.z/isk-automatic.
| (d) h.a /2O.1/.Equivalently,theset¹a |     | Wn(cid:21)0ºisfinite. |     |
| ------------------------------------ | --- | --------------------- | --- |
| n                                    |     | n                     |     |
Thefollowinglemmacloselyfollows[17,Lemma2.1]
Lemma9.2. Let.a / n(cid:21)0 beak-regularsequenceinQwithaminimallinearrepresen-
n
/2o.loglogn/,thenthesemigroup(cid:22).†(cid:3)/isfinite.
| tation.u;(cid:22);v/.If h.a | n   |     |     |
| --------------------------- | --- | --- | --- |
k
| Du(cid:22).w/vforallw |     | 2†(cid:3).Byourassumption |     |
| --------------------- | --- | ------------------------- | --- |
Proof. Againa
Œw(cid:141)k k
h.u(cid:22).w/v/2o.logjwj/:
Now suppose to the contrary that (cid:22).†(cid:3)/ is infinite. A theorem of McNaughton and
k
Zalcstein[36]givesapositiveanswertothestrongBurnsideproblemforsemigroupsof
matricesoverafield.Since(cid:22).†(cid:3)/isafinitelygeneratedsemigroupofmatrices,butnot
|     | k   | †(cid:3) |     |
| --- | --- | -------- | --- |
finite, this theorem implies that there exists w 2 such that (cid:22).wm/ ¤ (cid:22).wn/ for all
k
m;n2Z(cid:21)0 withm¤n.Fixsuchawordw.
SetAWD(cid:22).w/.ByLemma8.4everyeigenvalueofAiseither0orarootofunity.Our
choiceofwensuresthatthereexistsatleastonenon-zeroeigenvalue(cid:16) withanon-trivial
Jordanblock.LetB2Q d(cid:2)d beaninvertiblematrixsuchthatB(cid:0)1ABisinJordannormal
form.Withoutrestrictionwemayassume
|     | 0(cid:16)         | 1 0              | ::: 01      |
| --- | ----------------- | ---------------- | ----------- |
|     | B0                | (cid:16) (cid:3) | ::: 0C      |
|     | B                 | (cid:3)          | C           |
|     | B (cid:0)1AB D B0 | 0                | ::: 0 C:    |
|     | B                 |                  | C           |
|     | B                 | : : :            | ::: : C     |
|     |                   | : : : : : :      | : :         |
|     | @                 |                  | A           |
|     |                   | 0 0 :::          | ::: (cid:3) |
The.1;2/entryofB(cid:0)1AnB isn(cid:16)n(cid:0)1.Henceh.eTB(cid:0)1AnBe /Dh.n(cid:16)n(cid:0)1/(cid:21)logn.
|     |     | 1   | 2   |
| --- | --- | --- | --- |

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     |     |     |     | 2556 |
| ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | ---- |
Using the minimality of the linear representation, we can write eTB(cid:0)1 D
1
Pd (cid:21) u(cid:22).w /andBe DPd (cid:28) (cid:22).w0/v withsuitable(cid:21) ;(cid:28) 2Qandw ;w0 2†(cid:3).
| iD1 i | i   | 2   | iD1 i | i   |     | i i | i   | i k |
| ----- | --- | --- | ----- | --- | --- | --- | --- | --- |
Itfollowsthat
|     |     | (cid:16)X | d                 |             |        | (cid:17)      |     |     |
| --- | --- | --------- | ----------------- | ----------- | ------ | ------------- | --- | --- |
|     |     |           |                   |             | 0      | (cid:21)logn: |     |     |
|     |     | h         | (cid:21) (cid:28) | u(cid:22).w | wnw /v |               |     |     |
|     |     |           | i j               | i           | j      |               |     |     |
i;jD1
|                    |     | 2¹1;:::;dºandc |     | 2R  |          |     |     |     |
| ------------------ | --- | -------------- | --- | --- | -------- | --- | --- | --- |
| Hencethereexisti;j |     |                |     |     | suchthat |     |     |     |
>0
|     | h.u(cid:22).w | wnw | 0 /v/>clogn |     | forinfinitelymanyn. |     |     |     |
| --- | ------------- | --- | ----------- | --- | ------------------- | --- | --- | --- |
|     |               | i   | j           |     |                     |     |     |     |
wnw0/v/2o.logn/.
| Thiscontradictsh.u(cid:22).w |     | i   |     |     |     |     |     |     |
| ---------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
j
Letf.z/DP1
| ProofofTheorem9.1. |        |                     |     | a     | zn 2Q          | z beak-Mahlerfunction.         |     |     |
| ------------------ | ------ | ------------------- | --- | ----- | -------------- | ------------------------------ | --- | --- |
|                    |        |                     |     | nD0 n |                |                                |     |     |
| (a))(b)            |        | /2o.loglogn/.Then.a |     |       |                | (cid:74) (cid:75)              |     |     |
|                    | Leth.a | n                   |     |       | n / n(cid:21)0 | is k-regularbyTheorem7.1,witha |     |     |
minimallinearrepresentation.u;(cid:22);v/.ByLemma9.2thesemigroup(cid:22).†(cid:3)/isfinite.
k
(b))(c)
Let .u;(cid:22);v/ be a minimal linear representation of the regular sequence
.a / . Suppose (cid:22).†(cid:3) / is finite. Then .a / takes only finitely many values, and
| n n(cid:21)0 |     |     |     |     | n n(cid:21)0 |     |     |     |
| ------------ | --- | --- | --- | --- | ------------ | --- | --- | --- |
k
k-regular sequences taking finitely many values are automatic ([8, Theorem 16.1.5] or
[19,Proposition5.3.3]).
(c))(d) Let .a / be k-automatic. Then the sequence only takes finitely many
n n(cid:21)0
valuesbydefinition.
(d))(a) Clearly,if¹a Wn(cid:21)0ºisfinite,thenh.a /2o.loglogn/.
|     |     | n   |     |     |     | n   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
10. CommentsonBecker’sconjecture
Everyk-regularpowerseriesisk-Mahler,andasapartialconverseBeckershowedthat
ak-Beckerpowerseriesisk-regular.Healsoconjecturedafulldescriptionofk-regular
powerseriesintermsofk-Beckerpowerseries.Thisconjecturewasrecentlyprovenby
Bell, Chyzak, Coons, and Dumas [16]. The proof in [16] is stated for K D C, but the
sameargumentsapplyequallywelltoarbitraryfieldsofcharacteristic0.
beafieldofcharacteristic0.Iff.z/2K
| Theorem10.1([16,Theorem1]). |     |     | LetK |     |     |     |     | z is |
| --------------------------- | --- | --- | ---- | --- | --- | --- | --- | ---- |
(cid:74) (cid:75)
k-regular,thenthereexistq.z/2KŒz(cid:141)withq.0/D1suchthat1=q.z/isk-regulara n da
suchf.z/=z(cid:13)q.z/isak-BeckerLaurentseries.
non-negativeinteger(cid:13)
Byak-BeckerLaurentseries,weofcoursemeanaLaurentseriessatisfyingafunc-
tional equation as in Definition 3.6. We stress that it is not always possible to obtain a
k-Becker power series of the form f.z/r.z/ with r.z/ a rational function [16, Theo-
rem14].
TheproofofBell,Chyzak,Coons,andDumasbreaksdownintotwosteps:
(I) Firsttheyshowthatak-regularf.z/2K z satisfiesak-Mahlerequation
(cid:74) (cid:75)
|     |     | .z/f.z/Cp | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp |     |     | .z/f.zkd /D0; |     |     |
| --- | --- | --------- | -------------------------------- | --- | --- | ------------- | --- | --- |
p
|     |     | 0   | 1   |     |     | d   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     | 2557 |
| ------------------------------------------------- | --- | --- | --- | ---- |
whereallrootsofp .z/belongto¹0º[U .Equivalently,thek-denominatord.z/
|                             | 0   | k   |     |     |
| --------------------------- | --- | --- | --- | --- |
| off.z/hasallitsrootsin¹0º[U |     | .   |     |     |
k
(II) Theyshowthatanysuchserieshastherequireddecomposition.
We now give alternative arguments for both of these steps using our results. In par-
ticular, for K DQ, step I is immediate from Theorem 7.1 and our argument for step II
is somewhat shorter. We also recover [16, Proposition 2 and Corollary 3] (Corollary 3
followsasintheproofofProposition7.9).
10.1. Step(I)
DQ,Theorem7.1immediatelyestablishesStep(I).Wenowshowhowtoextend
ForK
therelevantpartofTheorem7.1toarbitraryfieldsofcharacteristic0.
| beafieldofcharacteristic0andletf.z/DP1 |     |     | 2K   |                |
| -------------------------------------- | --- | --- | ---- | -------------- |
| LetK                                   |     |     | a zn | z bek-regular. |
nD0 n
Letd.z/denotetheMahlerdenominatoroff.z/overK.Wealsoknowthatthek-kernel (cid:74) (cid:75)
off.z/generatesafinite-dimensionalK-vectorspace.Inparticular,thereissomefixed
|     | 2¹0;1;:::;kM | (cid:0)1º,wehave |     |     |
| --- | ------------ | ---------------- | --- | --- |
M >0suchthatforeveryj
ke(cid:0)1
|     | D X   | X         | forn(cid:21)0. |     |
| --- | ----- | --------- | -------------- | --- |
| a   |       | c a kenCi |                |     |
|     | kMnCj | j;i;e     |                |     |
iD0
e<M
For some s (cid:21) 0, the power series f.z/;f.zk/;:::;f.zks/ satisfy a Mahler system of
theform(3.2)withsomeinvertiblematrixA.z/withentriesinK.z/.LetRbeafinitely
generatedZ-algebrathatcontains:
| (1) a ;:::;a kM(cid:0)1 ; |     |     |     |     |
| ------------------------- | --- | --- | --- | --- |
0
(2) therootsofd.z/andthereciprocalsofnon-zerorootsofd.z/;
| (3) thestructureconstantsc | .   |     |     |     |
| -------------------------- | --- | --- | --- | --- |
i;j;e
(4) thenon-zerocoefficientsandtheirinversesofeachpolynomialappearingineitherthe
numeratorordenominatorofanentryofA.z/.
Thenbyconstruction,f.z/2R z .IfpisaprimeidealofRandg.z/2R z ,thenwe
|     | (cid:74) (cid:75) |     |     | (cid:74) (cid:75) |
| --- | ----------------- | --- | --- | ----------------- |
letgjp .z/denotethepowerseriesinR=p z obtainedbyreducingthecoefficientsofg.z/
modulop.Thenbyconstruction,fjp .z/isaregularpowerseriesin.R (cid:74) (cid:75) =p / z
|     |     |     | p   | p . |
| --- | --- | --- | --- | --- |
(cid:74) (cid:75)
Lemma10.2. Let(cid:21)2Rbeanon-zerorootofd.z/.Then(cid:21)isarootofunity.
Proof. Supposethat(cid:21)isnotarootofunity.Then,sincethecoefficientsofA.z/haveonly
finitelymany poles,there is some n suchthat (cid:21)kn isa regularpointwith respectto this
Mahlersystem.Wenowtakeak-Mahlerequation
L
| .z/f.z/D | X .z/f.zki |                      | .z/2KŒz(cid:141); |        |
| -------- | ---------- | -------------------- | ----------------- | ------ |
| q        | q          | /; q .z/;q .z/;:::;q |                   | (10.1) |
| 0        | i          | 0 1                  | L                 |        |
iD1

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     |     |     | 2558 |
| ----------------------------------- | --- | --- | --- | --- | --- | --- | ---- |
withq .z/¤0andLminimal.Iterating(10.1)wefindanequation
0
LCn(cid:0)1
|     |     | .z/f.z/D | X   | .z/f.zki |     |     |        |
| --- | --- | -------- | --- | -------- | --- | --- | ------ |
|     |     | r 0      |     | r i      | /;  |     | (10.2) |
iDn
2
where we may assume that the polynomials r 0 .z/;r n .z/;:::;r LCnC1 .z/ KŒz(cid:141) are
coprime. The Mahler denominator d.z/ divides r .z/ and so r .(cid:21)/ D 0. By coprimal-
|     |     |     |     | 0   | 0   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
.(cid:21)/¤0.Nowweadjoin
| ityofthecoefficients,inparticularthereissomei |           |             |             | suchthatr |     |     |     |
| --------------------------------------------- | --------- | ----------- | ----------- | --------- | --- | --- | --- |
|                                               |           |             |             | 0         | i0  |     |     |
| thecoefficientsofr                            | 0 .z/andr | n .z/;:::;r | nCL(cid:0)1 | .z/toR.   |     |     |     |
ByNoethernormalization,thereisapositiveintegerN andx ;:::;x 2Rsuchthat
1 d
x 1 ;:::;x d arealgebraicallyindependentoverQandsuchthatRŒ1=N(cid:141)isafiniteintegral
extensionofZŒ1=N(cid:141)Œx ;:::;x (cid:141).Let(cid:19) denotethesetofprimeidealspofRŒ1=N(cid:141)with
|              |                    | 1 d    |           |            |          |        |          |
| ------------ | ------------------ | ------ | --------- | ---------- | -------- | ------ | -------- |
|              | p\ZŒ1=N(cid:141)Œx |        |           | D (cid:0)b | (cid:0)b |        |          |
| the property | that               | ;:::;x | (cid:141) | .x ;:::;x  |          | / with | b ;:::;b |
|              |                    | 1      | d         | 1 1        | d        | d      | 1 d      |
integers.Byintegrality,thereisatleastonesuchprimeforeachd-tuple.b ;:::;b /of
|     |     |     |     |     |     |     | 1 d |
| --- | --- | --- | --- | --- | --- | --- | --- |
integers.Moreover,R=pisafiniteextensionofZŒ1=N(cid:141),generatedbyatmost(cid:20)elements
forsome(cid:20)thatisindependentofp(indeed,wemaytake(cid:20)tobethecardinalityoftheset
of generators of RŒ1=N(cid:141) as a ZŒ1=N(cid:141)Œx ;:::;x (cid:141)-module). Hence R =p is a number
|     |     |     | 1   | d   |     | p   | p   |
| --- | --- | --- | --- | --- | --- | --- | --- |
foreachp2(cid:19).
fieldofdegreeatmost(cid:20)
Moreover, the intersection of the prime ideals in (cid:19) is .0/. For p 2 (cid:19), we let (cid:21) D
p
(cid:21)Cp2R=p.Thenwereduce(10.2)modulopandpluginz D(cid:21) toobtain
p
LCn(cid:0)1
X
|     |     | 0D  | r   | .(cid:21) /fjp .(cid:21)k i /; |     |     | (10.3) |
| --- | --- | --- | --- | ------------------------------ | --- | --- | ------ |
|     |     |     | ijp | p p                            |     |     |        |
iDn
where the left side follows from the fact that d.z/ divides r .z/. It is straightfor-
0
(cid:21)kn
ward to see that 2 .R=p/ is a regular point of the reduced Mahler system for
|     | p   | p   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
.zkL(cid:0)1/forpinaZariskidensesubsetT
| fjp .z/;fjp           | .zk/;:::;fjp |               |     |                              | of(cid:19).Moreover,thereis |     |     |
| --------------------- | ------------ | ------------- | --- | ---------------------------- | --------------------------- | --- | --- |
| aZariskidensesubsetT0 |              |               |     | /¤0forp2T0.Weremarkthatthere |                             |     |     |
|                       |              | ofT suchthatr | i0  | jp .(cid:21) p               |                             |     |     |
isaZariskidensesubsetT00suchthat(cid:21) isnotarootofunity.Toseethis,observethatif
p
p2T0
issuchthat(cid:21) p isarootofunity,thenQ.(cid:21) p /isanextensionofdegreeatmost(cid:20)
andhencethereissomefixedM DM.(cid:20)/suchthat(cid:21)M D1.SinceT0 isZariskidense,
p
thisgivesthat(cid:21)isarootofunity,whichisacontradiction.
|     | 2 T00, | 2   | WD  |     |     |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- |
Now for p we have (cid:21) p K p .R=p/ p . Then there is some place v on the
numberfieldK suchthatj(cid:21) j <1.Equation(10.3)combinedwithTheorem4.3yields
|     | p   | p v |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
LCn(cid:0)1
X
|     |     | 0D  | r   | .z/fjp .zki /: |     |     |     |
| --- | --- | --- | --- | -------------- | --- | --- | --- |
ijp
iDn
ByZariskidensityofT00,also0DPLCn(cid:0)1r
|     |     |     |     | .z/f.zki/2R | z \K | z ,incontradiction |     |
| --- | --- | --- | --- | ----------- | ---- | ------------------ | --- |
|     |     |     | iDn | i           |      |                    |     |
(cid:74) (cid:75) (cid:74) (cid:75)
totheminimalityofL.Theresultfollows.
Bylookingattheasymptoticbehaviorontheunitcirclewemayonceagainstrengthen
thepreviouslemma.

AheightgaptheoremforcoefficientsofMahlerfunctions 2559
Lemma10.3. Let(cid:21)2Rbeanon-zerorootof d.z/.Then(cid:21)2U .
k
Proof. Let (cid:21) be a non-zero root of d.z/. By the previous lemma (cid:21) 2 U. Therefore it
sufficestoshow(cid:21)kj ¤(cid:21)forallj (cid:21)1.
Supposetothecontrarythat(cid:21)kj D(cid:21)forsomej (cid:21)1.SinceRisfinitelygenerated,it
embedsintoC.Letj(cid:1)jdenotetheinducedabsolutevalueonR.Wemaynowconcludeasin
theproofofProposition7.8:fromProposition7.7weobtainlogja j(cid:21)clog2ninfinitely
n
often.However,usingthelinearrepresentationofak-regularsequence,weeasilyobtain
logja j2O.logn/asinLemma7.10(or[9,Theorem2.10]),acontradiction.
n
We thus have the following theorem, extending a part of Theorem 7.1 to fields of
characteristic0andalsogeneralizing[16,Proposition2].
Theorem10.4. LetKbeafieldofcharacteristic0,letf.z/2K z bek-Mahler,andlet
(cid:74) (cid:75)
d.z/betheMahlerdenominatoroff.z/.Thenf.z/isk-regularifandonlyifeverynon-
zero root of d.z/ (in the algebraic closure K) is a root of unity with order not coprime
tok.
Proof. If f.z/ is k-regular, the claim follows from the previous lemma. The converse
directionfollowsexactlyasintheproofofProposition7.9.
10.2. Step(II)
Wenowprovideasomewhatshorterargumentforthesecondstepof[16].Firstrecallthe
followingeasylemma.
Lemma10.5. LetK beafieldandletf.z/2K z beak-Mahlerpowerseriessolution
(cid:74) (cid:75)
totheequation
p .z/f.z/Cp .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp .z/f.zkd /D0: (10.4)
0 1 d
Ifthereexistsapolynomialq.z/suchthatp .z/q.z/dividesq.zkj/forallj,1(cid:20)j (cid:20)d,
0
thenf.z/=q.z/2K..z//isak-BeckerLaurentseries.
Proof. Setg.z/WDf.z/=q.z/.Then(10.4)gives
p .z/q.z/g.z/Cp .z/q.zk/g.zk/C(cid:1)(cid:1)(cid:1)Cp .z/q.zkd /g.zkd /D0:
0 1 d
Thus,g.z/D(cid:0)Pd r .z/g.zki/,wherer .z/Dp .z/q.zki/=.p .z/q.z//2KŒz(cid:141).
iD1 i i i 0
ProofofBecker’sconjecture(Theorem10.1). Since f.z/ is k-regular, we know, by the
firststep,thatf.z/satisfiesanequationoftheform
p .z/f.z/Cp .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp .z/f.zkd /D0;
0 1 d
where all roots of p .z/ belong to ¹0º[U . Thus, every non-zero root is a primitive
0 k
`-root of unity for some ` not coprime to k. For such a natural number `, there exist a
positiveintegerr andanon-negativeintegerssuchthatgcd.`;kj/Dr forallj >s.Let

B.Adamczewski,J.Bell,DanielSmertnig 2560
s be minimal with this property. Let A denote the set of non-zero roots of p .z/, and,
0
for(cid:24) 2A,seta.(cid:24)/WD`.(cid:24)/=r.(cid:24)/.Let(cid:30) .z/denotethenthcyclotomicpolynomial.Then
n
| .zks/ |     | .zksCj/ | (cid:21) | (cid:0)(cid:24)/(cid:30) .zks/ |
| ----- | --- | ------- | -------- | ------------------------------ |
(cid:30) `.(cid:24)/ .z/(cid:30) a.(cid:24)/ divides (cid:30) a.(cid:24)/ for all j 1. In particular, .z a.(cid:24)/
| .zksCj/forallj,1(cid:20)j |     | (cid:20)m.Setting |     |     |
| ------------------------- | --- | ----------------- | --- | --- |
divides(cid:30) a.(cid:24)/
|     |     | q.z/WD Y | .zks |     |
| --- | --- | -------- | ---- | --- |
(cid:30) a.(cid:24)/ /;
(cid:24)2A
andapplyingLemma10.5,wefindthatf.z/=z(cid:13)q.z/isak-BeckerLaurentseries,where
(cid:13) isthevaluationofp .z/.Moreover,1=q.z/isak-Beckerpowerseriesfor
0
q.zk/
|     |     | q.z/ (cid:0)1 D | (cid:1)q.zk/ (cid:0)1 |     |
| --- | --- | --------------- | --------------------- | --- |
q.z/
andbyconstructionq.z/dividesq.zk/.Inparticular,1=q.z/isk-regular.
11. AutomaticMahlerpowerseriesoverarbitraryfields
We first show how to extend our characterization of k-automatic Mahler functions to
arbitrarygroundfieldsofcharacteristic0.
Theorem11.1. LetK beafieldofcharacteristic0andletf.z/DP1 a zn 2K z
nD0 n
¹a Wn(cid:21)0º(cid:74) (cid:75)
be a k-Mahler power series. Then .a / n(cid:21)0 is k-automatic if and only if i s
|     |     | n   |     | n   |
| --- | --- | --- | --- | --- |
finite.
InordertoproveTheorem11.1,weuseastandardspecializationargument.
Lemma11.2. LetK beafieldofcharacteristic0containingQ,andletu ;:::;u 2K.
1 d
Thenthereexistsaringhomomorphism'WQŒu (cid:141)!QleavingQinvariant.
;:::;u
1 d
Proof. ThisisaneasyconsequenceoftheweakNullstellensatz.Aproofcanbefoundin
[25,Lemma6.3.3].
Proofof Theorem11.1. Letf.z/DP1 a zn2K z beak-Mahlerpowerserieswith
|     |     | nD0 n |     |     |
| --- | --- | ----- | --- | --- |
(cid:74) (cid:75)
finitesetofcoefficients.ReplacingK byitsalgebrai cc losure,wemayassumeQ(cid:18)K.
.z/2KŒz(cid:141)besuchthat
Letp 0 .z/;:::;p d
|     | .z/f.z/Cp | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp | .z/f.zkd /D0: |     |
| --- | --------- | -------------------------------- | ------------- | --- |
|     | p 0       | 1                                | d             |     |
Let C be the finite set consisting of all coefficients of f.z/ and p .z/;:::;p .z/.
0 d
We apply Lemma 11.2 with the set ¹u ;:::;u º consisting of all c 2 C, all c (cid:0)d
|     |     | 1   | d   |     |
| --- | --- | --- | --- | --- |
2
with c;d C, as well as the inverses of all these elements that are non-zero. Thus
'.c/¤0forc ¤0and'.c/¤'.d/forc ¤d.Theresultinghomomorphismextendsto
| 'WQŒu      | !Q                         |          |     |     |
| ---------- | -------------------------- | -------- | --- | --- |
| 1 ;:::;u m | (cid:141) z                | z ,and   |     |     |
|            | (cid:74) (cid:75) (cid:74) | (cid:75) |     |     |
/.z/(cid:1)'.f/.z/C'.p /.z/(cid:1)'.f/.zk/C(cid:1)(cid:1)(cid:1)C'.p /.z/(cid:1)'.f/.zkd /D0
'.p
| 0   |     | 1   | d   |     |
| --- | --- | --- | --- | --- |
is a k-Mahler equation for '.f/.z/. Thus Theorem 9.1 implies that the sequence
.'.a // isk-automatic.Since'WC !Qisinjective,thesameistruefor.a / .
| n n(cid:21)0 |     |     |     | n n(cid:21)0 |
| ------------ | --- | --- | --- | ------------ |

AheightgaptheoremforcoefficientsofMahlerfunctions 2561
11.1. Thecaseofabasefieldofpositivecharacteristic
Theorem 11.1 strongly depends on the characteristic of the field being 0. If K is a field
of characteristic p > 0, we still have a similar result for p-Mahler power series (see
Proposition11.3),butifkiscoprimetopthisisnolongertrue.Indeed,theseries
1
Y
|     |     | .1(cid:0)zki | / (cid:0)1 2K z |
| --- | --- | ------------ | --------------- |
(cid:74) (cid:75)
iD0
isnotk-automaticby[14,Proposition1],despitebeingk-Mahlerwithcoefficientstaking
onlyfinitelymanyvalues(becausetheybelongtotheprimefield).
LetKbeafieldofcharacteristicpandletf.z/DP1
Proposition11.3. a zn2K z
nD0 n
be a k-Mahler power series where is a power of p. Then the sequence (cid:74) is (cid:75)
k .a n / n(cid:21)0
| k-automaticifandonlyif¹a |     | Wn(cid:21)0ºisfinite. |     |
| ------------------------ | --- | --------------------- | --- |
n
Proof. Letf.z/DP1 a zn 2K z bepm-Mahlerforsomepositiveintegerm.Let
|                | nD0                    | n                 |     |
| -------------- | ---------------------- | ----------------- | --- |
| usassumethat¹a | Wn(cid:21)0ºisfinite.L | (cid:74) (cid:75) |     |
e tusconsideranon-trivialequation
n
|     | p .z/f.z/Cp | .z/f.zpm | /C(cid:1)(cid:1)(cid:1)Cp .z/f.zpmd /D0: |
| --- | ----------- | -------- | ---------------------------------------- |
|     | 0           | 1        | d                                        |
We let R denote the finitely generated F -algebra generated by the coefficients a , the
p n
inversesofallnon-zerodifferencesa (cid:0)a ,andthecoefficientsofthepolynomialsp .z/,
|     |     | i j | i   |
| --- | --- | --- | --- |
aswellastheinversesoftheirnon-zerocoefficients.
D
Let M be some maximal ideal of R. Then R=M F q with q a power of p, say
.z/WDP1
| q Dp`.LetfjM |     | .a modM/zn | denotethereductionoff.z/moduloM. |
| ------------ | --- | ---------- | -------------------------------- |
nD0 n
Then fjM .z/ is pm-Mahler and hence it is also pm`-Mahler by Lemma 3.2. Thus, we
deducethatfjM .z/isalgebraicoverF .z/.ByChristol’stheorem(see[8,Chapter12]),
q
the sequence .a modM/ n(cid:21)0 is p-automatic. But by definition of R, if a 6D a then
n i j
| modM6Da |                          |     | isalsop-automatic,andhencepm- |
| ------- | ------------------------ | --- | ----------------------------- |
| a i     | j modM.Thusthesequence.a |     | n / n(cid:21)0                |
automatic.
12. Decidability
Ak-Mahlerfunctioncanbeuniquelyspecifiedbythefinitedataconsistingofak-Mahler
equationitsatisfiesandsufficientlymanyinitialcoefficientsofthepowerseries.Therefore
itisreasonabletoaskwhether,foragivenk-Mahlerfunction,itcanbedecidedwhichof
thefivecasesofTheorem1.1itfallsinto.However,weneithertrytodescribeanefficient
algorithmtoperformthistask,nordoweprovideanupperboundforthecomplexityof
thealgorithmthatcouldbeextractedfromwhatfollows.
Letf.z/DP1
| Theorem12.1. |     | a zn 2Q | z beak-Mahlerfunction(specifiedbya |
| ------------ | --- | ------- | ---------------------------------- |
nD0 n
(cid:74) (cid:75)
k-Mahlerequationandsufficientlymanyinitialcoefficients).Thenitisdecidablewhich
| ofthefivegrowthclassesinTheorem1.1thefunctionf |     |     | fallsinto. |
| ---------------------------------------------- | --- | --- | ---------- |

| B.Adamczewski,J.Bell,DanielSmertnig |      |      |     |     |     | 2562 |
| ----------------------------------- | ---- | ---- | --- | --- | --- | ---- |
|                                     | D P1 | zn 2 |     |     |     |      |
Let f.z/ nD0 a n Q z be k-Mahler. As Theorems 6.1 and 7.1 show, the
(cid:74) (cid:75)
minimaldenominatord.z/2QŒz(cid:141) o ff.z/playsacrucialroleindeterminingthegrowth
classthatf.z/fallsinto:thegrowthdependsonwhetherd.z/hasrootsoutside¹0º[U,
respectivelyoutside¹0º[U .Thisraisesthequestionwhetherthereisaneffectiveway
k
ofdecidingwhichofthethreecasesoccurs.Alongsimilarlines,iff.z/isk-regular,the
questionariseswhetheritisdecidableintowhichofthethreecases(k-regular,Q-linear
combination of word-convolution products of k-automatic sequences, and k-automatic)
the coefficients of f.z/ fall. In this section, we establish that all these properties are
decidable.
Suppose f.z/ is specified by a k-Mahler equation and sufficiently many initial
coefficients to determine the solution uniquely. Then we can compute any finite num-
ber of initial coefficients by recursion. By work of Adamczewski and Faverjon [6] it
is possible to find a minimal (homogeneous) k-Mahler equation, that is, polynomials
| p .z/;p .z/;:::;p    | .z/2KŒz(cid:141),whereK |                                  | isanumberfield, |          |      |        |
| -------------------- | ----------------------- | -------------------------------- | --------------- | -------- | ---- | ------ |
| 0 1                  | d                       |                                  |                 |          |      |        |
|                      | .z/f.z/Cp               | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp |                 | .z/f.zkd | /D0; |        |
|                      | p 0                     | 1                                |                 | d        |      | (12.1) |
| whered isminimalandp |                         | .z/;:::;p                        | .z/arecoprime.  |          |      |        |
|                      |                         | 0 d                              |                 |          |      |        |
Bydefinitiond.z/dividesp 0 .z/.Itistemptingtohopethat,todeterminethetypesof
rootsofd.z/,itsufficestoconsiderthoseofp .z/.Unfortunately,thishopeisthwarted
0
byExample3.10.Wecanhoweverstilldeterminethetypesofrootsofd.z/.
Proposition12.2. Thereexistsanalgorithmtodeterminewhetherthek-Mahlerdenom-
inatord.z/ofak-Mahlerfunctionf.z/hasarootoutside¹0º[U.
Moreover,ifallrootsofd.z/arecontainedin¹0º[U,thenwecanfindanexplicit
k-Mahlerequation
|     | .z/f.z/Dq | .z/f.zkn0/C(cid:1)(cid:1)(cid:1)Cq |     | .z/f.zkn0Cd(cid:0)1 |     |     |
| --- | --------- | ---------------------------------- | --- | ------------------- | --- | --- |
|     | q         |                                    |     |                     | /   |     |
|     | 0         | 1                                  |     | d                   |     |     |
withn (cid:21)1,withq .z/;:::;q .z/2QŒz(cid:141)andallrootsofq .z/containedin¹0º[U.
| 0   | 0   | d   |     |     | 0   |     |
| --- | --- | --- | --- | --- | --- | --- |
Proof. Letusconsidertheminimalequation(12.1).By[6],thisequationcanbeexplicitly
determined(thisisavariationof[6,Algorithme1.3]).Wemayassumethatthenumber
fieldK containsallcoefficientsandrootsofp 0 .z/;:::;p d .z/.Set
|     |     | WD¹(cid:21)Wp |             | .(cid:21)/D0º |     |     |
| --- | --- | ------------- | ----------- | ------------- | --- | --- |
|     |     | (cid:19)      | .(cid:21)/p |               |     |     |
0 d
and
|     | (cid:26)D | ® min¹j(cid:21)j | Wp          | .(cid:21)/D0º¯ |     |     |
| --- | --------- | ---------------- | ----------- | -------------- | --- | --- |
|     |           | min              | .(cid:21)/p |                | :   |     |
|     |           | v2MK             | v 0         | d              |     |     |
j(cid:21)kn0j
Now, let n be the minimal positive integer such that <(cid:26) for all (cid:21) in (cid:19) and all
| 0   |     |     |     |     | v   |     |
| --- | --- | --- | --- | --- | --- | --- |
placesvsuchthatj(cid:21)j
|     | <1(thereareonlyafinitenumberofsuchplaces).Theintegern |     |     |     |     | 0   |
| --- | ----------------------------------------------------- | --- | --- | --- | --- | --- |
v
can be explicitly determined. By repeated substitution, we can explicitly determine an
equation
|     | .z/f.z/Dq | .z/f.zkn0/C(cid:1)(cid:1)(cid:1)Cq |     | .z/f.zkn0Cd(cid:0)1 |     |        |
| --- | --------- | ---------------------------------- | --- | ------------------- | --- | ------ |
|     | q 0       | 1                                  |     | d                   | /   | (12.2) |

AheightgaptheoremforcoefficientsofMahlerfunctions 2563
for f.z/. Suppose first that q .z/ does not have a non-zero root (cid:21) that is not a root of
0
| unity.Thenneitherdoesd.z/,becaused.z/dividesq |     |     |     |     | .z/. |     |
| --------------------------------------------- | --- | --- | --- | --- | ---- | --- |
0
Supposenowq 0 .z/hasanon-zeroroot(cid:21)thatisnotarootofunity.ByKronecker’s
theorem,thereexistsaplacevsuchthat0<j(cid:21)j <1.Arguingexactlyasintheproofof
v
Proposition6.4,weseethat(cid:21)isapoleoff.z/.Thusf.z/hasaradiusofconvergence
strictly less than 1 with respect to j(cid:1)j . By Theorem 6.1 also d.z/ must have a non-zero
v
rootthatisnotarootofunity.
Assumingd.z/doesnothavearootoutsideof¹0º[U,wenowwanttodetermineif
ithasarootinUXU
.
k
2Z ,let(cid:16)2CX¹0ºbesuchthat(cid:16)kD(cid:16),andletA.z/2Q.z/d(cid:2)d.
| Lemma12.3.       | Letd | >0                |                      |     |     |     |
| ---------------- | ---- | ----------------- | -------------------- | --- | --- | --- |
| Assumethatw.z/2C |      | z d               | satisfiestheequation |     |     |     |
|                  |      | (cid:74) (cid:75) |                      |     |     |     |
w.z/DA.z/w.zk/:
Assumealsothatthefollowingpropertieshold.
(i) ThecoordinatesofA.z/havenopolesat(cid:16) andnopolesinB.0;1/.
Thecoordinatesofw.z/arecontinuousinB.0;1/.
(ii)
2R
| Thenthereexistsc |     |     | suchthat |     |     |     |
| ---------------- | --- | --- | -------- | --- | --- | --- |
>0
kw.t(cid:16)/k<j1(cid:0)tj(cid:0)c
|     |     |     |     |     | forallt | 2.0;1/: |
| --- | --- | --- | --- | --- | ------- | ------- |
Proof. SincethemapŒ0;1(cid:141)!Cd(cid:2)d,t 7!A.t(cid:16)/,iscontinuous,thereexistsc (cid:21)1such
0
thatkA.t(cid:16)/k(cid:20)c forallt 2Œ0;1(cid:141).Let"2.0;1/andc Dmax¹kw.t(cid:16)/kWt 2Œ0;"(cid:141)º.
|     | 0   |     |     |     | 1   |     |
| --- | --- | --- | --- | --- | --- | --- |
2Œ0;1/,andletn2Z(cid:21)0 beminimalsuchthattkn (cid:20)".Wecanobtainanupper
Lett
bound on n as follows. The inequality tkn (cid:20) " is equivalent to knlogt (cid:20) log", which
kn.(cid:0)logt/(cid:21)(cid:0)log". nClog .(cid:0)logt/(cid:21)
| is equivalent | to  |     |     | In turn, | this is equivalent | to  |
| ------------- | --- | --- | --- | -------- | ------------------ | --- |
k
log .(cid:0)log"/.So
k
|     |     | nDdlog |     | .(cid:0)log"/(cid:0)log | .(cid:0)logt/e: |     |
| --- | --- | ------ | --- | ----------------------- | --------------- | --- |
|     |     |        |     | k                       | k               |     |
Thus
|     | n(cid:20)c | (cid:0)log | .(cid:0)logt/ |       | D1Clog | .(cid:0)log"/. |
| --- | ---------- | ---------- | ------------- | ----- | ------ | -------------- |
|     |            | 2          | k             | withc | 2      | k              |
Now
|                |     |                                                                          |                          |             | 1           | 1                         |
| -------------- | --- | ------------------------------------------------------------------------ | ------------------------ | ----------- | ----------- | ------------------------- |
|                |     | kn (cid:20)kc2k                                                          | (cid:0)logk.(cid:0)logt/ | (cid:20)kc2 |             | (cid:20)kc2 ;             |
|                |     |                                                                          |                          |             | (cid:0)logt | 1(cid:0)t                 |
| whereweuselogt |     | (cid:20)t (cid:0)1forthelastinequality.Wehave                            |                          |             |             |                           |
|                |     | w.t(cid:16)/DA.t(cid:16)/A.tk(cid:16)/(cid:1)(cid:1)(cid:1)A.tkn(cid:0)1 |                          |             |             | (cid:16)/w.tkn (cid:16)/; |
andthuskw.t(cid:16)/k(cid:20)cnc
.Now
|     |     | 0 1     |          |                                |     |                |
| --- | --- | ------- | -------- | ------------------------------ | --- | -------------- |
|     |     | c nc Dc | knlogkc0 | (cid:20)c kc2logkc0.1(cid:0)t/ |     | (cid:0)logkc0: |
|     |     | 0 1     | 1        | 1                              |     |                |
Theconstantmaybeabsorbedbyreplacingtheexponentbyabiggerone.

B.Adamczewski,J.Bell,DanielSmertnig 2564
Proposition12.4. Letf.z/2Q z bek-Mahlerwithk-Mahlerdenominatord.z/.Sup-
pose all roots of d.z/ are conta (cid:74) in (cid:75) ed in ¹0º[U. There exists an algorithm to decide
whetherd.z/hasarootinUXU .
k
Moreover,ifallrootsof d.z/arecontainedin¹0º[U ,thenwecanfindanexplicit
k
k-Mahlerequation
s .z/f.z/Ds .z/f.zk/C(cid:1)(cid:1)(cid:1)Cs .z/f.zkd /
0 1 d
withs .z/;:::;s .z/2QŒz(cid:141)andallrootsofs .z/containedin¹0º[U .
0 d 0 k
Proof. Letd.z/f.z/Dp .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp .z/f.zkd/withp .z/;:::;p .z/2QŒz(cid:141).
1 d 1 d
Usingtheconditionond.z/togetherwiththefactthatf.z/convergesinaneighborhood
of 0, this equation implies that f.z/ is analytic in Bj(cid:1)j.0;1/ for every absolute value j(cid:1)j
onQ.
Nowletq .z/f.z/Dq .z/f.zk/C(cid:1)(cid:1)(cid:1)Cq .z/f.zkd/withq .z/;:::;q .z/2QŒz(cid:141)
0 1 d 0 d
andq .z/q .z/¤0beanexplicitk-Mahlerequationforf.z/.Sinced.z/dividesq .z/,
0 d 0
we only have to check if any of the finitely many roots of q .z/ in UXU are roots
0 k
ofd.z/.
Suppose(cid:16) issucharootofq .z/.Thenthereexistsan(explicitlydeterminable)inte-
0
ger j
0
(cid:21) 1 such that (cid:16)kj0 D (cid:16). Let ` D kj0. Again using [6] we can find an `-Mahler
equationforf.z/,say
r .z/f.z/Dr .z/f.z`/C(cid:1)(cid:1)(cid:1)Cr .z/f.z`e / (12.3)
0 1 e
withr .z/;:::;r .z/2QŒz(cid:141)coprimeandr .z/r .z/¤0.Ifr .(cid:16)/¤0,thend.(cid:16)/¤0.
0 e 0 e 0
Suppose now r .(cid:16)/D0. We will show d.(cid:16)/D0. Fix any embedding Q,!C, and
0
thereby an archimedean absolute value j(cid:1)j on Q. Proposition 7.7 implies that there exist
a;b;c 2R >0 ,m 0 ;n 0 2Z(cid:21)0 ,andasequence.t j / j(cid:21)0 !1inŒ0;1/suchthat
1
ˇX ˇ
ˇ ˇ a nCn0 .(cid:16)t j /nˇ ˇ (cid:21).1(cid:0)t j /aexp.blog2m/t j mc forallj (cid:21)0andm(cid:21)m 0 .
nD0
Definef 0 .z/DP1 nD0 a nCn0 znandm j Dd1=.1(cid:0)t j /e.Then
logjf .(cid:16)t /j(cid:21)alog.1(cid:0)t /Cblog2d1=.1(cid:0)t /eCd1=.1(cid:0)t /eclogt :
0 j j j j j
As in the proof of Lemma 7.3 we see that the right side is asymptotically equivalent to
blog2.1(cid:0)t /. Now, if we had d.(cid:16)/ ¤ 0, then Lemma 12.3 would give logjf .(cid:16)t /j (cid:20)
j 0 j
(cid:0)clog.1(cid:0)t /forsomec 2R ,acontradiction.
j >0
To explicitly find an equation with s .z/ as desired, note that for each (cid:16) 2UXU
0 k
that is a root of q .z/, we have found some k-Mahler equation, (12.3), for f.z/ with
0
r .(cid:16)/ ¤ 0. Taking the greatest common divisor of q .z/ and all these r .z/ as (cid:16) varies
0 0 0
overtheroots,weobtainthedesiredequation.
We have now shown that it is possible to decide algorithmically which of cases (1)
and(2)ofTheorem1.1agivenMahlerfunctionf.z/DP1 a zn 2Q z fallsinto.
nD0 n
(cid:74) (cid:75)
Suppose now that f.z/ is k-regular. In this case, we wish to also decide whether f.z/
belongstoclass(3),(4),or(5)ofTheorem1.1.

| AheightgaptheoremforcoefficientsofMahlerfunctions |     |     |     |     |     |     |     |     |     | 2565 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
12.1. Fromk-Mahlerequationstolinearrepresentations
We have represented an arbitrary k-Mahler function f.z/ by a k-Mahler equation and
sufficiently many initial coefficients. If f.z/ is k-regular, it is more natural to represent
thesequenceofcoefficientsbyalinearrepresentation.Weshowthatsuchalinearrepre-
sentationiscomputablefromak-Mahlerequationsatisfiedbyf.z/.Recallthat(cid:129) with
r
2†
r denotestheCartieroperators(Definition6.3).
k
|            |     |     |                  | .z/2Q |         | .z/DP1 |     | zn.Supposethat,for |     |     |
| ---------- | --- | --- | ---------------- | ----- | ------- | ------ | --- | ------------------ | --- | --- |
| Lemma12.5. |     |     | Letf 1 .z/;:::;f | d     | z withf | i      |     | nD0 a i;n          |     |     |
everyr 2† andevery1(cid:20)i (cid:20)d,ther (cid:74) ea (cid:75) reexplicitlyknowncoefficients(cid:21) ;:::;(cid:21)
|     |     | k   |     |     |     |     |     |     | r;1 | r;d |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
inQsuchthat
|     |     |     | (cid:129) .f | .z//D(cid:21) | f .z/C(cid:1)(cid:1)(cid:1)C(cid:21) |     |       | f .z/: |     |     |
| --- | --- | --- | ------------ | ------------- | ------------------------------------ | --- | ----- | ------ | --- | --- |
|     |     |     | r            | i             | r;1;i 1                              |     | r;d;i | d      |     |     |
Thenwegetanexplicitlinearrepresentationforthek-regularsequence.a / n(cid:21)0 .
1;n
d(cid:2)d
| Proof. | Let(cid:22)W†(cid:3) |     | !Q  | bedefinedby |     |     |     |     |     |     |
| ------ | -------------------- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- |
k
|     |     |                | 0 (cid:21) | ::: (cid:21) | 1     |         |          |            |        |     |
| --- | --- | -------------- | ---------- | ------------ | ----- | ------- | -------- | ---------- | ------ | --- |
|     |     |                | r;1;1      |              | r;1;d |         |          |            |        |     |
|     |     | (cid:22).r/WDB | : :        | :::          | : : C |         | a.n/WD.a |            |        |     |
|     |     |                | :          |              | :     | andlet  |          | 1;n ;:::;a | d;n /: |     |
|     |     |                | @          |              | A     |         |          |            |        |     |
|     |     |                | (cid:21)   | ::: (cid:21) |       |         |          |            |        |     |
|     |     |                | r;d;1      | r;d;d        |       |         |          |            |        |     |
|     |     |                | D P1       |              |       | a.knCr/ |          | D          |        | 2   |
Since (cid:129) .f .z// a i;knCr zn, we obtain a.n/(cid:22).r/ for r † .
|     |     | r i | nD0 |     |     |     |     |     |     | k   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
d(cid:2)1
Finally, let e D .1;0;:::;0/T 2 Q . Then a D a.Œw(cid:141) /e D a.0/(cid:22).w/e for
|     |     | 1   |     |     |     | 1;Œw(cid:141)k |     | k 1 |     | 1   |
| --- | --- | --- | --- | --- | --- | -------------- | --- | --- | --- | --- |
2†(cid:3).
allwordsw
k
|            |     |     |                  | .z/2QŒz(cid:141)witheDmax¹degp |     |     |     |                |     | .z/º.If |
| ---------- | --- | --- | ---------------- | ------------------------------ | --- | --- | --- | -------------- | --- | ------- |
| Lemma12.6. |     |     | Letp 1 .z/;:::;p | d                              |     |     |     | 1 .z/;:::;degp |     | d       |
f.z/DP1
|     |     |     | a zn 2Q | z satisfiesthek-Beckerequation |     |     |     |     |     |     |
| --- | --- | --- | ------- | ------------------------------ | --- | --- | --- | --- | --- | --- |
|     |     | nD0 | n       |                                |     |     |     |     |     |     |
(cid:74) (cid:75)
|     |     |     | f.z/Dp | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp |     |     | .z/f.zkd | /;  |     |     |
| --- | --- | --- | ------ | -------------------------------- | --- | --- | -------- | --- | --- | --- |
|     |     |     |        | 1                                |     |     | d        |     |     |     |
then a linear representation for the k-regular sequence .a / is computable from a
|      |           |     |      |     |     |     | n   | n(cid:21)0 |     | 0   |
| ---- | --------- | --- | ---- | --- | --- | --- | --- | ---------- | --- | --- |
| andp | .z/;:::;p |     | .z/. |     |     |     |     |            |     |     |
|      | 1         |     | d    |     |     |     |     |            |     |     |
Proof. FollowingBecker[14,Theorem2],weseethattheQ-vectorspaceV spannedby
| ¹zif.zkj/ |     | W   | (cid:20) (cid:20) | (cid:20) (cid:20) dº |     |     |     |     |     |     |
| --------- | --- | --- | ----------------- | -------------------- | --- | --- | --- | --- | --- | --- |
0 i e; 0 j is closed under all Cartier operators. Explicitly, if
| r   | 2† ,0(cid:20)i |     | (cid:20)e,andj | (cid:21)1,then |     |     |     |     |     |     |
| --- | -------------- | --- | -------------- | -------------- | --- | --- | --- | --- | --- | --- |
k
.zi/f.zkj(cid:0)1
|     |     |     | (cid:129) | .zif.zkj | //D(cid:129) |     | /2V; |     |     |     |
| --- | --- | --- | --------- | -------- | ------------ | --- | ---- | --- | --- | --- |
|     |     |     |           | r        | r            |     |      |     |     |     |
since (cid:129) .zi/ D z.i(cid:0)r/=k if i (cid:17) r mod k and (cid:129) .zi/ D 0 otherwise. If j D 0, then
|               |      | r                 |           |                   |     | r        |     |     |     |     |
| ------------- | ---- | ----------------- | --------- | ----------------- | --- | -------- | --- | --- | --- | --- |
|               | .zip | .z///(cid:20)2e=k |           | (cid:20)e,andthus |     |          |     |     |     |     |
| deg.(cid:129) | r    | j                 |           |                   |     |          |     |     |     |     |
|               |      |                   | (cid:16)X | d                 |     | (cid:17) | d   |     |     |     |
.zif.z//D(cid:129) zip .z/f.zkj D X .zip .z//f.zkj(cid:0)1 /2V:
|     | (cid:129) | r   | r   | j   |     | /   | (cid:129) r | j   |     |     |
| --- | --------- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- |
|     |           |     |     | jD1 |     | jD1 |             |     |     |     |
Since(cid:129) .zip .z//canbeexplicitlycomputed,wemayapplyLemma12.5tofindalinear
|     |     | r j |     |          |     |      |     |     |     |     |
| --- | --- | --- | --- | -------- | --- | ---- | --- | --- | --- | --- |
|     |     |     |     | 0if.0kj/ | 2   | ¹0;a | º,  |     |     |     |
representation of .a n / n(cid:21)0 . Since 0 the resulting linear representation
| onlydependsonp |     |     | .z/;:::;p | .z/anda | .   |     |     |     |     |     |
| -------------- | --- | --- | --------- | ------- | --- | --- | --- | --- | --- | --- |
|                |     |     | 1         | d       | 0   |     |     |     |     |     |

| B.Adamczewski,J.Bell,DanielSmertnig |     |     |     |     |     |     |     | 2566 |
| ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | ---- |
It is rather non-trivial that the convolution product of k-regular sequences is again
k-regular. The standard way to show this uses the module-theoretic characterization of
k-regularity;see[8,Theorem16.4.1]or[19,Proposition5.2.7].Toseethatalinearrepre-
sentationoftheconvolutionproductiscomputablefromlinearrepresentations,weneed
torevisitthisproof.
Remark12.7. Usingthegrowth-basedcharacterizationofk-regularsequencesinTheo-
rem6.1,itiseasytoshowthattheconvolutionproductofk-regularsequencesisk-regular.
However,sincethischaracterizationalreadymakesuseofthisfactthatconvolutionprod-
uctsofk-regularsequencesarek-regular(inProposition7.9),thisdoesnotactuallygive
anew,independentproof.
Lemma12.8. Let.a.n// n(cid:21)0 and.b.n// n(cid:21)0 betwok-regularsequencesinQ,eachbeing
givenbyalinearrepresentation.Thenalinearrepresentationoftheconvolutionproduct
| .a?b.n// |     | iscomputable. |     |     |     |     |     |     |
| -------- | --- | ------------- | --- | --- | --- | --- | --- | --- |
n(cid:21)0
Letusrecallthatbydefinitiona?b.n/DPn
a.i/b.n(cid:0)i/.
iD0
Proofof Lemma12.8. For r 2 † , let .(cid:129) .a/.n// be the sequence defined by
|     |     |     |     | k   | r n(cid:21)0 |     |     |     |
| --- | --- | --- | --- | --- | ------------ | --- | --- | --- |
.a/.n/WDa.knCr/.ThekeystepintheproofofAlloucheandShallit[8,Theorem
(cid:129) r
| 16.4.1]isthereduction(withr |     |     |     | 2† ) |     |     |     |     |
| --------------------------- | --- | --- | --- | ---- | --- | --- | --- | --- |
k
|     |     | X   |     |     | X   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:129) .a?b/.n/D (cid:129) .a/?(cid:129) .b/.n/C (cid:129) .a/?(cid:129) .b/.n(cid:0)1/:
| r   |     |                     | s   | r(cid:0)s |                      | s   | kCr(cid:0)s |        |
| --- | --- | ------------------- | --- | --------- | -------------------- | --- | ----------- | ------ |
|     |     | 0(cid:20)s(cid:20)r |     |           | r<s(cid:20)k(cid:0)1 |     |             | (12.4) |
Wewilladaptthisprooftothecasewhereaandbaregivenbylinearrepresentations.
Withoutrestrictionwecanassumethatthelinearrepresentationsofaandbbothhavethe
(cid:21)0.Afterachangeofbasis,wemaytakethelinearrepresentationof
samedimensiond
a to be .a.0/;(cid:20);e /, where a.0/ D .a .0/;:::;a .0// with a .0/ D a.0/, where e D
|     |     | 1   |     | 1   | d   | 1   |     | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
d(cid:2)d
.1;0;:::;0/T, and where (cid:20)W†(cid:3) !Q is a monoid homomorphism. Define a.n/WD
k
a.0/(cid:20).hni /,wherehni 2†(cid:3)isthecanonicalbase-kexpansionofn.Then,inparticular,
|     | k            |     | k k        |     |           |                 |      |     |
| --- | ------------ | --- | ---------- | --- | --------- | --------------- | ---- | --- |
|     | .knCr/;:::;a |     | .knCr//D.a |     |           |                 |      | 2†  |
|     | .a           |     |            |     | .n/;:::;a | .n//(cid:20).r/ | forr | .   |
|     | 1            |     | d          |     | 1         | d               |      | k   |
Forbwehavealinearrepresentation.b.0/;(cid:21);e /withanalogousdefinitions.
1
We construct a linear representation for a?b of dimension 2d2. For this, we index
coordinatesby.i;j/inlexicographicorder,andthesecondby.i0;j0/,
thefirstsetofd2
|     | (cid:20) | (cid:20) |     |     |     |     |     |     |
| --- | -------- | -------- | --- | --- | --- | --- | --- | --- |
where 1 i;j d. That is, the coordinates are indexed by .1;1/, .1;2/;:::;.d;d/,
.10;10/, .10;20/;:::;.d0;d0/. We use subscripts to indicate the corresponding entry of a
istheentryintheithrowandjthcolumnof(cid:20).r/.For1(cid:20)i;j (cid:20)d
matrix,e.g.,(cid:20).r/
i;j
andr,s 2† ,weget
k
|     |     |                          |     | d         |                    | d             |          |     |
| --- | --- | ------------------------ | --- | --------- | ------------------ | ------------- | -------- | --- |
|     |     |                          |     | (cid:16)X | (cid:17) (cid:16)X |               | (cid:17) |     |
|     |     | (cid:129) .a /?(cid:129) | .b  | /D        | a (cid:20).r/ ?    | b (cid:21).s/ |          |     |
|     |     | r i                      | s j |           | ` `;i              | m             | m;j      |     |
|     |     |                          |     | `D1       |                    | mD1           |          |     |
d
X
|     |     |     |     | D   | (cid:20).r/ (cid:21).s/ | .a ?b | /:  |     |
| --- | --- | --- | --- | --- | ----------------------- | ----- | --- | --- |
|     |     |     |     |     | `;i m;j                 | `     | m   |     |
`;mD1

AheightgaptheoremforcoefficientsofMahlerfunctions 2567
Using(12.4),weobtain
d
X X
(cid:129) .a ?b /.n/D (cid:20).s/ (cid:21).r (cid:0)s/ .a ?b /.n/
r i j `;i m;j ` m
0(cid:20)s(cid:20)r`;mD1
d
X X
C (cid:20).s/ (cid:21).kCr (cid:0)s/ .a ?b /.n(cid:0)1/
`;i m;j ` m
r<s(cid:20)k(cid:0)1`;mD1
d
X (cid:16) X (cid:17)
D (cid:20).s/ (cid:21).r (cid:0)s/ .a ?b /.n/
`;i m;j ` m
`;mD1 0(cid:20)s(cid:20)r
d
X (cid:16) X (cid:17)
C (cid:20).s/ (cid:21).kCr (cid:0)s/ .a ?b /.n(cid:0)1/:
`;i m;j ` m
`;mD1 r<s(cid:20)k(cid:0)1
Further,notethatifr (cid:21)1,thena i ?b j .knCr (cid:0)1/D(cid:129) r(cid:0)1 .a i ?b j /.n/.Forr D0we
have a i ?b j .kn(cid:0)1/ D a i ?b j .k.n(cid:0)1/C.k (cid:0)1// D (cid:129) k(cid:0)1 .a i ?b j /.n(cid:0)1/. In this
case,in(12.4),thesecondsumvanishes,andweagainobtaina ?b .kn(cid:0)1/asalinear
i j
combinationofthea ?b .n(cid:0)1/,namely,
` m
d
X(cid:16) X (cid:17)
(cid:129) k(cid:0)1 .a i ?b j /.n(cid:0)1/D (cid:20).s/ `;i (cid:21).k(cid:0)1(cid:0)s/ m;j .a ` ?b m /.n(cid:0)1/:
`;m 0(cid:20)s(cid:20)k(cid:0)1
For two d (cid:2)d matrices A, B, the Kronecker product A˝B is the d2(cid:2)d2 matrix
definedby.A˝B/ DA B .Forr2† withr¤0,wedefinethe2d2(cid:2)2d2
.i;j/;.`;m/ i;` j;m k
matrix(cid:22).r/bytheblockstructure
(cid:18) P (cid:20).s/˝(cid:21).r (cid:0)s/ P (cid:20).s/˝(cid:21).r (cid:0)1(cid:0)s/ (cid:19)
(cid:22).r/WD P 0(cid:20)s(cid:20)r (cid:20).s/˝(cid:21).kCr (cid:0)s/ P 0(cid:20)s(cid:20)r (cid:20).s/˝(cid:21).kCr (cid:0)1(cid:0)s/ :
r<s(cid:20)k(cid:0)1 r<s(cid:20)k(cid:0)1
Similarly
!
(cid:20).0/˝(cid:21).0/ 0
(cid:22).0/WD :
Pk(cid:0)1(cid:20).s/˝(cid:21).k(cid:0)s/ Pk(cid:0)1(cid:20).s/˝(cid:21).k(cid:0)1(cid:0)s/
sD1 sD0
Defineforeachn(cid:21)0the2d2rowvectorv.n/byv.n/ .`;m/ Da ` ?b m .n/andv.n/ .`0;m0/
Da ?b .n(cid:0)1/.Then
` m
v.knCr/Dv.n/(cid:22).r/:
Nowv .n/Da ?b .n/Da?b.n/.Thus,thetriple.v.0/;(cid:22);e /,wheree is
.1;1/ 1 1 .1;1/ .1;1/
the 2d2 column vector with 1 in the coordinate .1;1/ and zeroes everywhere else, is a
linearrepresentationfora?b.
Proposition 12.9. Let f.z/ D P1 a zn 2 Q z be k-regular, given by a k-Mahler
nD0 n
equation,theminimaln (cid:21)0witha ¤0,andt (cid:74) he (cid:75) valuea .Thenalinearrepresenta-
0 n0 n0
tionforthek-regularsequence.a n / n(cid:21)0 iscomputable.

B.Adamczewski,J.Bell,DanielSmertnig 2568
Proof. From a linear representation of .a / it is easy to find one for .a / . We
|     |     | n n(cid:21)n0 |     | n n(cid:21)0 |
| --- | --- | ------------- | --- | ------------ |
maythereforewithoutrestrictionassumen D0.(Anexplicitk-Mahlerequationforthis
0
powerseriescanbefoundusing[2,Lemma6.1].)
UsingPropositions12.2and12.4,wecanfurtherfindak-Mahlerequation
|     | .z/f.z/Dp | .z/f.zk/C(cid:1)(cid:1)(cid:1)Cp | f.zkd |     |
| --- | --------- | -------------------------------- | ----- | --- |
|     | p         |                                  |       | /;  |
|     | 0         | 1                                | d     |     |
withp .z/;::: p .z/2QŒz(cid:141),withp .z/andp .z/coprime,andwiththepropertythat
| 0   | d   | 0 d |     |     |
| --- | --- | --- | --- | --- |
.0/D1.
| allrootsofp | .z/arecontainedinU | .Inparticular,wemayassumep |     |     |
| ----------- | ------------------ | -------------------------- | --- | --- |
|             | 0                  | k                          |     | 0   |
NowTheorem3.8givesadecomposition
1
|     |     | (cid:16)Y        | (cid:17)(cid:0)1 |     |
| --- | --- | ---------------- | ---------------- | --- |
|     |     | f.z/Dg.z/ p .zki | / ;              |     |
0
iD0
whereg.z/isk-Becker,andak-Beckerequationforg.z/canbecomputed.Lemma12.6
yields a linear representation for the coefficient sequence of g.z/. Factoring p .z/ into
0
linearfactorsoftheform1(cid:0)z(cid:16)(cid:0)1 with(cid:16) 2U ,werecallthat Q1 .1(cid:0)zki(cid:16)(cid:0)1/(cid:0)1 is
k iD0
k-regular.Indeed,by[2,Proposition7.8],thisinfiniteproductfactorsasapolynomialand
ak-Beckerfunction(bothcomputable).UsingLemma12.8wefindalinearrepresentation
Q1
for .1(cid:0)zki(cid:16)(cid:0)1/(cid:0)1. Finally, Lemma 12.8 allows us to find a linear representation
iD0
forf.z/itself.
12.2. Tameandfinitesemigroups
Fromalinearrepresentation,aminimallinearrepresentationiscomputable,andwemay
nowassumethatthek-regularsequence.a / n(cid:21)0 isgivenbysuchaminimallinearrepre-
n
sentation.u;(cid:22);v/.Todecidewhichofcases(3)–(5)ofTheorem1.1thesequencebelongs
to,itnowsufficestodecidewhetherornotthefinitelygeneratedmatrixsemigroup(cid:22).†(cid:3)/
k
isfinite,respectively,tame.
Forthis,wefirstneedthefollowingtwolemmas.
d(cid:2)d
Lemma12.10. LetA ;:::;A 2Q .Itispossibletodecidewhetherornotthematri-
|     | 1   | t   |     |     |
| --- | --- | --- | --- | --- |
cesA ;:::;A haveapropernon-zerocommoninvariantsubspace,andifso,tocompute
| 1   | t   |     |     |     |
| --- | --- | --- | --- | --- |
one.
Proof. ThiscanbedoneusingexteriorpowersandGröbnerbases;seeArapuraandPeter-
son[13].Amodel-theoreticapproachisgivenbyPastuszak[39].Bothpapersdiscussthe
historyofthisproblem.
Lemma 12.11. Let K be a number field and d (cid:21) 0. For every r (cid:21) 0, there exists a
computablenDn.r;K/withthefollowingproperty:if(cid:19) (cid:18)Kd(cid:2)d
isafinitesemigroup
| generatedbyr | matrices,then#(cid:19) | (cid:20)n. |     |     |
| ------------ | ---------------------- | ---------- | --- | --- |
Proof.
By a result of Mandel and Simon [35, Theorem 1.2] there exists such a bound
n.r;K;g/,whichhoweveralsodependsonthemaximalsizeg ofasubgroupof(cid:19).Over

AheightgaptheoremforcoefficientsofMahlerfunctions 2569
a number field, Schur [43] proved that there exists an explicit bound on the size of a
finitesubgroupofGL .K/,sowecanboundgindependentlyof(cid:19).(Seealsothe(largely
d
expository)article[28]forthisandlaterresults.)
Proposition12.12. Let(cid:19) (cid:18)Q
d(cid:2)d
beafinitelygeneratedmatrixsemigroup,givenbya
finitesetofgenerators.Itisdecidablewhetherornot(cid:19) is
(1) finite,
(2) tame.
Proof. LetA ;:::;A bethegivensetofgeneratorsfor(cid:19),andletK bethenumberfield
1 l
generated by all the coefficients of the matrices A . Then (cid:19) (cid:18) Kd(cid:2)d and it suffices to
i
considertheproblemoverthefieldK.
(1)WiththeboundfromLemma12.11,onecandecidewhetherornot(cid:19) isfinite.
(2)ThisproblemcanbereducedtothefinitenessproblemusingLemma8.5.Indeed,
byiteratedapplicationofLemma12.10,wemaydecomposeKd(cid:2)1DV ˚(cid:1)(cid:1)(cid:1)˚V with
1 s
eachV an(cid:19)-invariantsubspacethatcontainsnoproper,non-zero(cid:19)-invariantsubspace.
i
Then Lemma 8.5 implies that (cid:19) is tame if and only if (cid:19)j is finite for each 1(cid:20)i (cid:20)s.
Vi
Thiscanbedecidedusing(1).
Acknowledgments. PartoftheresearchwasconductedwhileSmertnigwasvisitingUniversityof
Waterloo;hewouldliketoextendhisthanksfortheirhospitality.
Funding. ThisprojecthasreceivedfundingfromtheEuropeanResearchCouncil(ERC)underthe
EuropeanUnion’sHorizon2020researchandinnovationprogramundertheGrantAgreementNo
648132.SmertnigwassupportedbytheAustrianScienceFund(FWF)projectJ4079-N32.
References
[1] Adamczewski, B.: Mahler’s method. Doc. Math. (Extra Volume Mahler Selecta), 95–122
(2019) Zbl1451.11002
[2] Adamczewski, B., Bell, J. P.: A problem about Mahler functions. Ann. Scuola Norm. Sup.
PisaCl.Sci.(5)17,1301–1355(2017) Zbl1432.11086 MR3752528
[3] Adamczewski,B.,Dreyfus,T.,Hardouin,C.:Hypertranscendenceandlineardifferenceequa-
tions.J.Amer.Math.Soc.34,475–503(2021) Zbl1479.39004 MR4280865
[4] Adamczewski,B.,Dreyfus,T.,Hardouin,C.,Wibmer,M.:Algebraicindependenceandlinear
differenceequations.J.Eur.Math.Soc.,toappear;arXiv:2010.09266
[5] Adamczewski, B., Faverjon, C.: Méthode de Mahler: relations linéaires, transcendance et
applicationsauxnombresautomatiques.Proc.LondonMath.Soc.(3)115,55–90(2017)
Zbl1440.11132 MR3669933
[6] Adamczewski, B., Faverjon, C.: Méthode de Mahler, transcendance et relations linéaires:
aspectseffectifs.J.Théor.NombresBordeaux30,557–573(2018) Zbl1441.11179
MR3891327
[7] Adamczewski,B.,Faverjon,C.:Mahler’smethodinseveralvariablesandfiniteautomata.
arXiv:2012.08283(2020)
[8] Allouche,J.-P.,Shallit,J.:AutomaticSequences:Theory,Applications,Generalizations.Cam-
bridgeUniv.Press,Cambridge(2003) Zbl1086.11015 MR1997038

B.Adamczewski,J.Bell,DanielSmertnig 2570
[9] Allouche,J.-P.,Shallit,J.:Theringofk-regularsequences.Theoret.ComputerSci.98,163–
| 197(1992) | Zbl0774.68072 | MR1166363 |     |     |     |     |
| --------- | ------------- | --------- | --- | --- | --- | --- |
[10] Allouche,J.-P.,Shallit,J.:Theringofk-regularsequences.II.Theoret.ComputerSci.307,
| 3–29(2003) | Zbl1058.68066 | MR2014728 |     |     |     |     |
| ---------- | ------------- | --------- | --- | --- | --- | --- |
[11] André,Y.:SériesGevreydetypearithmétique.I.Théorèmesdepuretéetdedualité.Ann.of
| Math.(2)151,705–740(2000) |     |     | Zbl1037.11049 |     |     |     |
| ------------------------- | --- | --- | ------------- | --- | --- | --- |
[12] André,Y.:SériesGevreydetypearithmétique.II.Transcendancesanstranscendance.Ann.of
| Math.(2)151,741–756(2000) |     |     | Zbl1037.11050 |     | MR1765708 |     |
| ------------------------- | --- | --- | ------------- | --- | --------- | --- |
[13] Arapura,D.,Peterson,C.:Thecommoninvariantsubspaceproblem:anapproachviaGröbner
bases.LinearAlgebraAppl.384,1–7(2004) Zbl1067.15002 MR2055339
[14] Becker,P.-G.:k-regularpowerseriesandMahler-typefunctionalequations.J.NumberTheory
| 49,269–286(1994) | Zbl0821.11013 |     | MR1307967 |     |     |     |
| ---------------- | ------------- | --- | --------- | --- | --- | --- |
[15] Bell,J.P.:Agapresultforthenormsofsemigroupsofmatrices.LinearAlgebraAppl.402,
| 101–110(2005) | Zbl1074.15033 |     | MR2141076 |     |     |     |
| ------------- | ------------- | --- | --------- | --- | --- | --- |
[16] Bell,J.P.,Chyzak,F.,Coons,M.,Dumas,P.:Becker’sconjectureonMahlerfunctions.Trans.
| Amer.Math.Soc.372,3405–3423(2019) |     |     |     | Zbl1475.30006 |     | MR3988615 |
| --------------------------------- | --- | --- | --- | ------------- | --- | --------- |
[17] Bell,J.P.,Coons,M.,Hare,K.G.:Theminimalgrowthofak-regularsequence.Bull.Austral.
| Math.Soc.90,195–203(2014) |     |     | Zbl1348.11023 |     |     |     |
| ------------------------- | --- | --- | ------------- | --- | --- | --- |
[18] Bell,J.P.,Coons,M.,Hare,K.G.:Growthdegreeclassificationforfinitelygeneratedsemi-
groupsofintegermatrices.SemigroupForum92,23–44(2016) Zbl1356.20034
MR3448399
[19] Berstel,J.,Reutenauer,C.:NoncommutativeRationalSerieswithApplications.Encyclopedia
Math.Appl.137,CambridgeUniv.Press,Cambridge(2011) Zbl1250.68007 MR2760561
[20] Bombieri, E., Gubler, W.: Heights in Diophantine Geometry. New Math. Monogr. 4, Cam-
| bridgeUniv.Press,Cambridge(2006) |     |     | Zbl1115.11034 |     |     |     |
| -------------------------------- | --- | --- | ------------- | --- | --- | --- |
[21] deBruijn,N.G.:OnMahler’spartitionproblem.Nederl.Akad.Wetensch.Proc.51,659–669
| =Indag.Math.10,210–220(1948) |     |     | Zbl0030.34502 |     | MR25502 |     |
| ---------------------------- | --- | --- | ------------- | --- | ------- | --- |
[22] Cobham,A.:OntheHartmanis–Stearnsproblemforaclassoftagmachines.In:Conference
Recordof1968NinthAnnualSymposiumonSwitchingandAutomataTheory,Schenectady,
NY,51–60(1968)
[23] Dumas, P.: Récurrences mahlériennes, suites automatiques, études asymptotiques. INRIA,
| Rocquencourt(1993) |     | MR1346304 |     |     |     |     |
| ------------------ | --- | --------- | --- | --- | --- | --- |
[24] Dumas, P., Flajolet, P.: Asymptotique des récurrences mahlériennes: le cas cyclotomique.
| J.Théor.NombresBordeaux8,1–30(1996) |     |     |     | Zbl0869.11080 |     | MR1399944 |
| ----------------------------------- | --- | --- | --- | ------------- | --- | --------- |
Evertse,J.-H.,Gyo˝ry,K.:UnitEquationsinDiophantineNumberTheory.CambridgeStud.
[25]
Adv.Math.146,CambridgeUniv.Press,Cambridge(2015) Zbl1339.11001 MR3524535
[26] Fernandes,G.:MéthodedeMahlerencaractéristiquenonnulle:unanalogueduthéorèmede
Ku.Nishioka.Ann.Inst.Fourier(Grenoble)68,2553–2580(2018) Zbl1436.11087
MR3897974
[27] Flajolet, P., Sedgewick, R.: Analytic Combinatorics. Cambridge Univ. Press, Cambridge
| (2009) Zbl1165.05001 |     | MR2483235 |     |     |     |     |
| -------------------- | --- | --------- | --- | --- | --- | --- |
[28] Guralnick, R. M., Lorenz, M.: Orders of finite groups of matrices. In: Groups, Rings and
Algebras,Contemp.Math.420,Amer.Math.Soc.,Providence,RI,141–161(2006)
| Zbl1203.20042 | MR2279238 |     |     |     |     |     |
| ------------- | --------- | --- | --- | --- | --- | --- |
[29] Krenn, D., Shallit, J.: Decidability and k-regular sequences. Theoret. Computer Sci. 907,
| 34–44(2022) | Zbl07477123 | MR4383214 |     |     |     |     |
| ----------- | ----------- | --------- | --- | --- | --- | --- |
[30] Krull,W.:ParameterspezialisierunginPolynomringen.II.DasGrundpolynom.Arch.Math.
| (Basel)1,129–137(1948) |     | Zbl0034.16801 |     | MR32587 |     |     |
| ---------------------- | --- | ------------- | --- | ------- | --- | --- |
[31] Mahler,K.:ArithmetischeEigenschaftenderLösungeneinerKlassevonFunktionalgleichun-
| gen.Math.Ann.101,342–366(1929) |     |     | Zbl55.0115.01 |     |     |     |
| ------------------------------ | --- | --- | ------------- | --- | --- | --- |

AheightgaptheoremforcoefficientsofMahlerfunctions 2571
[32] Mahler,K.:ArithmetischeEigenschafteneinerKlassetranszendental-transzendenterFunktio-
| nen.Math.Z.32,545–585(1930) |     | Zbl56.0186.01 |     | MR1545184 |
| --------------------------- | --- | ------------- | --- | --------- |
[33] Mahler,K.:ÜberdasVerschwindenvonPotenzreihenmehrererVeränderlicheninspeziellen
Punktfolgen.Math.Ann.103,573–587(1930) Zbl56.0185.03 MR1512638
[34] Mahler,K.:Onaspecialfunctionalequation.J.LondonMath.Soc.15,115–123(1940)
| Zbl66.0563.02 | MR2921 |     |     |     |
| ------------- | ------ | --- | --- | --- |
[35] Mandel,A.,Simon,I.:Onfinitesemigroupsofmatrices.Theoret.ComputerSci.5,101–111
| (1977/78) | Zbl0368.20049 | MR473070 |     |     |
| --------- | ------------- | -------- | --- | --- |
[36] McNaughton,R.,Zalcstein,Y.:TheBurnsideproblemforsemigroups.J.Algebra34,292–299
| (1975) Zbl0302.20054 | MR374301 |     |     |     |
| -------------------- | -------- | --- | --- | --- |
[37] Nishioka,K.:NewapproachinMahler’smethod.J.ReineAngew.Math.407,202–219(1990)
| Zbl0694.10035 | MR1048535 |     |     |     |
| ------------- | --------- | --- | --- | --- |
[38] Nishioka,K.:MahlerFunctionsandTranscendence.LectureNotesinMath.1631,Springer,
| Berlin(1996) | Zbl0876.11034 | MR1439966 |     |     |
| ------------ | ------------- | --------- | --- | --- |
[39] Pastuszak, G.: The common invariant subspace problem and Tarski’s theorem. Electron. J.
| LinearAlgebra32,343–356(2017) |     |     | Zbl1375.15017 | MR3722552 |
| ----------------------------- | --- | --- | ------------- | --------- |
[40] Philippon,P.:Critèrespourl’indépendancealgébrique.Inst.HautesÉtudesSci.Publ.Math.
| 64,5–52(1986) | Zbl0615.10044 | MR876159 |     |     |
| ------------- | ------------- | -------- | --- | --- |
[41] Philippon,P.:Critèrespourl’indépendancealgébriquedanslesanneauxdiophantiens.C.R.
Acad.Sci.ParisSér.IMath.315,511–515(1992) Zbl0781.13011 MR1181282
[42] Philippon,P.:GroupesdeGaloisetnombresautomatiques.J.LondonMath.Soc.(2)92,596–
| 614(2015) | Zbl1391.11087 | MR3431652 |     |     |
| --------- | ------------- | --------- | --- | --- |
[43] Schur, I.: Über eine Klasse von endlichen Gruppen linearer Substitutionen. Sitzungsber.
| Königl.Preuss.Akad.Wiss.Berlin1905,77–91 |     |     |     | JFM36.0194.02 |
| ---------------------------------------- | --- | --- | --- | ------------- |
[44] Siegel, C. L.: Über einige Anwendungen diophantischer Approximationen. Abh. Preuss.
| Akad.Wiss.Phys.-Math.Kl.1929,no.1,70pp. |     |     |     | JFM56.0180.05 |
| --------------------------------------- | --- | --- | --- | ------------- |
[45] Waldschmidt, M.: Diophantine Approximation on Linear Algebraic Groups. Grundlehren
| Math.Wiss.326,Springer,Berlin(2000) |     |     | Zbl0944.11024 | MR1756786 |
| ----------------------------------- | --- | --- | ------------- | --------- |