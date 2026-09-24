| 3x+1 | INVERSE | ORBIT | GENERATING |            | FUNCTIONS | ALMOST | ALWAYS | HAVE |
| ---- | ------- | ----- | ---------- | ---------- | --------- | ------ | ------ | ---- |
|      |         |       | NATURAL    | BOUNDARIES |           |        |        |      |
JASONP.BELLANDJEFFREYC.LAGARIAS
4102 guA 82  ]VC.htam[  1v4886.8041:viXra
ABSTRACT. The3x+k functionT k (n)sendsnto(3n+k)/2resp. n/2,accordingasnisodd,
resp. even,wherek ≡ ±1(mod6). ThemapT (·)sendsintegersto integers,andform ≥ 1let
k
n→mmeanthatmisintheforwardorbitofnunderiterationofT (·).Weconsiderthegenerating
k
zn,
functions f k,m (z) = which are holomorphicin the unit disk. We give sufficient
n>0,n→m
conditionson(k,m)forthefunctionsf (z)havetheunitcircle{|z| = 1}asanaturalboundary
k,m
P
toanalyticcontinuation. Forthe3x+1functiontheseconditionsholdforallm ≥ 1toshowthat
f1,m (z)hastheunitcircleasanaturalboundaryexceptpossiblyform=1,2,4and8. The3x+1
Conjecture is equivalentto the assertion that f1,m (z) is a rationalfunctionof z for the remaining
valuesm=1,2,4,8.
|                   |     |         | 1.       | INTRODUCTION |                |     |     |       |
| ----------------- | --- | ------- | -------- | ------------ | -------------- | --- | --- | ----- |
| The3x+1functionis |     | givenby |          |              |                |     |     |       |
|                   |     |         |          |              | 3n+1 ifnisodd, |     |     |       |
|                   |     |         | T(n) = T | (n) :=       | 2              |     |     | (1.1) |
1
|     |     |     |     |     | n ifniseven. |     |     |     |
| --- | --- | --- | --- | --- | ------------ | --- | --- | --- |
( 2
The 3x + 1 problem (or Collatz problem) concerns the behavior of this map under iteration, re-
stricted to the domain of positive integers N+. This domain is invariant under iteration, and it
N+
contains the periodic orbit {1,2} of T, which is the only periodic orbit known on at present.
The3x+1Conjecture(orCollatzConjecture)assertsthateverypositiveintegerunderiterationen-
tersthisperiodicorbit. The3x+1conjectureappears tobeintractableat present,seeforexample
| [13, 19]and | forrecent         | viewpoints[15]and |       | [8]. |            |     |     |       |
| ----------- | ----------------- | ----------------- | ----- | ---- | ---------- | --- | --- | ----- |
| The3x−1     | functionisgivenby |                   |       |      |            |     |     |       |
|             |                   |                   |       | 3n−1 | ifnis odd; |     |     |       |
|             |                   |                   | T (n) | :=   | 2          |     |     | (1.2) |
−1
|     |     |     |     | n   | ifnis even. |     |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | --- | --- |
(
2
It satisfies T (n) = −T (−n). There is an analogous 3x − 1 problem concerning its behavior
|     | −1  | 1   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
underiterationonthepositiveintegersN+,whichhasrecentlybeenstudiedbyBergandOpfer[5].
| Thisfunctionhas | threeknownperiodicorbitsonN+, |          |     |                                      | whichare |     |     |     |
| --------------- | ----------------------------- | -------- | --- | ------------------------------------ | -------- | --- | --- | --- |
|                 | {1},                          | {5,7,10} | and | {17,25,37,55,82,41,61,91,136,68,34}. |          |     |     |     |
The 3x− 1 Conjecture asserts that every integer m ≥ 1 under iteration by T eventually enters
−1
oneofthesethreeperiodicorbits. This conjecturealso appears intractableat present.
Date:August22,2014,v4.3.
2010MathematicsSubjectClassification. Primary30B40;Secondary11B83,11K31,26A18,30B10,37A45.
TheresearchofthesecondauthorwaspartiallysupportedbyNSFGrantsDMS-1101373andDMS-1401224.
1

More generally one may consider iteration of the 3x + k function, where k ≡ ±1 (mod6),
givenby
|     |     |     |     |          | 3n+k ifnisodd; |     |     |       |
| --- | --- | --- | --- | -------- | -------------- | --- | --- | ----- |
|     |     |     |     | T (n) := | 2              |     |     | (1.3) |
|     |     |     |     | k        | n ifniseven.   |     |     |       |
(
2
The 3x + k functions were studied in [14], in connection with rational cycles for the 3x + 1
function. Those periodic orbits of the 3x ± k function restricted to the domain of all integers n
having (n,k) = 1 are known to correspond to thoserational cycles for the3x+1 problem whose
| memberseach | havedenominatork,when |     |     | writtenin | lowestterms. |     |     |     |
| ----------- | --------------------- | --- | --- | --------- | ------------ | --- | --- | --- |
|             |                       |     |     |           | Z Z,         |     |     |     |
We let T◦j(m) denote the j-th iterate of a map T : → and denote the forward orbit of m
by
T◦j(m)forsomej
|     |     | O+(m) |     | := {n : n | =   | ≥ 0}. |     |     |
| --- | --- | ----- | --- | --------- | --- | ----- | --- | --- |
|     |     |       | k   |           | k   |       |     |     |
In terms of forward orbits the 3x+1 Conjecture asserts that 1 ∈ O+(m) for each integer m ≥ 1.
| Additionallywedefinethebackward |     |     |     | orbit(orinverseorbit)ofmby |     |     |     |     |
| ------------------------------- | --- | --- | --- | -------------------------- | --- | --- | --- | --- |
T◦j(n)
|     |     | O−(m) | :=  | {n : | := m, forsome | j ≥ 0}. |     |     |
| --- | --- | ----- | --- | ---- | ------------- | ------- | --- | --- |
|     |     | k     |     | k    |               |         |     |     |
ThesetO−(m) comprisestheforward orbitofmunderthe(multivalued)inversemap
K
|     |         |     |         |     | {2n} ifn  | ≡ 0,1(mod3); |     |       |
| --- | ------- | --- | ------- | --- | --------- | ------------ | --- | ----- |
|     | T◦−1(n) |     | T◦−1(n) |     |           |              |     |       |
|     |         |     | =       | :=  |           |              |     | (1.4) |
|     |         |     | 1       |     | 2n−1} ifn |              |     |       |
|     |         |     |         |     | ( {2n,    | ≡ 2(mod3).   |     |       |
3
The 3x+1 Conjecture formulated in terms of backwards orbits asserts that O−(1) = N+, where
1
N+ denotesthesetofpositiveintegers.
Themain objectsofstudyofthispaperare thebackward orbitgeneratingfunctions
zn,
|     |     |     |     | f (z) | :=  |     |     | (1.5) |
| --- | --- | --- | --- | ----- | --- | --- | --- | ----- |
k,m
− X(m)∩N+
n∈O k
with k ≡ ±1(mod6) and m ∈ Z. The functions f (z) are analytic functions of z in the open
k,m
C
unit disk {z ∈ : |z| < 1}, and we consider the problem of when these generating functions are
analyticallycontinuabletolargerdomainsinthecomplexplane.
Ourmainresult,Theorem1.1below,formulatesconditionscharacterizingforthe3x+kproblem
whenthegeneratingfunctionofafiniteunionofbackwardsorbitsisarationalfunctionofz. There
is a known dichotomy for analytic continuation of a class of functions including the type above:
they either have the unit circle as a natural boundary to analytic continuation or else are rational
Z
functions (thePo´lya-Carlson theorem). Using this dichotomywe deduce that for each k ∈ with
1andforalmostallm 1thefunctionsf (z)havetheunitcircle{|z| 1}asanatural
| (k,6) =    |                       |     | ≥   |     | k,m |     | =   |     |
| ---------- | --------------------- | --- | --- | --- | --- | --- | --- | --- |
| boundaryto | analyticcontinuation. |     |     |     |     |     |     |     |
The functions f (z) encode data on the orbit intersected with the positive integers. However
k,m
withtheproperchoicetwo suchfunctionsonecan covertheorbiton thenegativeintegersas well.
To see this, we first note that the 3x+k function and the3x−k functionare conjugateunderthe
| involutionJ | : Z → ZwithJ(x) |     | =   | −x, i.e. |          |     |     |     |
| ----------- | --------------- | --- | --- | -------- | -------- | --- | --- | --- |
|             |                 |     |     | T ◦J     | = J ◦T , |     |     |     |
|             |                 |     |     | k        | −k       |     |     |     |
an operation which exchanges positive and negative integers. Consequently the behavior of the
functionT restricted tothenegativeintegersexactlymatchesthatofT restricted tothepositive
|     | k   |     |     |     |     | −k  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

integers, with the latter encoded by the generating function above. Thus the two generating func-
tions f (z) and f (z) between them givefull information1for the inverse orbit O−1(m) on
| k,m −k,−m |     |     |     |     |     |     |     |
| --------- | --- | --- | --- | --- | --- | --- | --- |
k
Z.
For the special case k = ±1 corresponding to the 3x + 1 function and the 3x − 1 function
|     |     | N+  |     | N−  | −N+ |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
respectively, the positive integers and negative integers = are each bi-invariant sets
forT ;i.e.,theyareclosedunderforwardandbackwarditeration. TheconjugacyfunctionJ above
k
shows that the 3x − 1 function on N+ has iterates matching those of the 3x + 1 function on the
negativeintegers. In this special case we need only consider m ≥ 1, using f (z) and f (z).
|                         |     |         |            |     |     | 1,m −1,m |     |
| ----------------------- | --- | ------- | ---------- | --- | --- | -------- | --- |
| Thegeneratingfunctionsf | (z) | = f (z) | ≡ 0 forall | m ≤ | −1. |          |     |
|                         | 1,m | −1,m    |            |     |     |          |     |
1.1. Mainresults. Theresultsofthispaperconcern propertiesofgeneratingfunctionsfortheset
| unionofafinitenumberofbackward |     | orbitsofthe3x+k |     | map. |     |     |     |
| ------------------------------ | --- | --------------- | --- | ---- | --- | --- | --- |
WefirstobservethatthebackwardorbitsofageneralfunctionT : X → X haveatrichotomyof
possible behaviors: Two distinct such orbits O−(m ) and O−(m ) either are disjoint or have one
|     |     |     | 1   |     | 2   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | T   |     | T   |     |     |
ofthemproperlycontained intheother. Thesethreeoutcomescorrespond tooneof:
O−(m
| (i) m ∈ ); |     |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- |
1 T 2
O−(m
| (ii) m ∈ ); |     |     |     |     |     |     |     |
| ----------- | --- | --- | --- | --- | --- | --- | --- |
2 T 1
(iii) neither(i)nor(ii)holds.
It follows from this trichotomy that for any map T on a countable set X, the set union S of any
finitecollectionofbackward orbitscanalwaysbepartitionedintoasetofdisjointbackwardorbits
ofsingleelements,whoseset unionequalsthatofthewholecollection.
Our main result characterizes when a finite union of backwards orbits has generating function
thatis arationalfunction.
Theorem 1.1. Consider the map for an integer ±1(mod6). The following two
|                        | 3x + | k T k                                   |     |     | k ≡ |       |        |
| ---------------------- | ---- | --------------------------------------- | --- | --- | --- | ----- | ------ |
|                        | ℓ    | O−(m )ofafinitesetofbackwardorbits{O−(m |     |     |     |       |        |
| conditionsonasetunionS | =    |                                         |     |     |     | );1 ≤ | i ≤ ℓ} |
|                        | i=1  | k i                                     |     |     |     | k i   |        |
ofT areequivalent.
k
S
N+,which
| (1) ThegeneratingfunctionofS |     | restrictedto |     |     | is  |     |     |
| ---------------------------- | --- | ------------ | --- | --- | --- | --- | --- |
zn,
g(z) :=
n∈S∩N+
X
| isa rationalfunctionof | z.  |     |     |     |     |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- |
(2) There is a set X of residueclasses (mod|k|) and a positiveinteger k such that the ratio-
0
nalfunction
za
|     | h(z) | =   | zn = |     | ,   |     |     |
| --- | ---- | --- | ---- | --- | --- | --- | --- |
1−z|k|
n>0
|     |     | n(moXd |     | 1≤Xa≤|k| a∈X |     |     |     |
| --- | --- | ------ | --- | ------------ | --- | --- | --- |
|k|)∈X
has power series coefficients agreeing with for all , so that is a
|     |     |     | g(z) |     | n ≥ k | g(z) − h(z) |     |
| --- | --- | --- | ---- | --- | ----- | ----------- | --- |
0
polynomialofdegree atmostk −1. Thatis,thesetofalln ≥ k belongingtoS contains
|     |     | 0   |     |     | 0   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
exactlythosen ≥ k thatbelong totheunionof thearithmeticprogressions(mod|k|)
0
in X.
If the equivalent conditions (1), (2) hold, then the set X of residue classes in (2) is closed under
theactionofthemapsr 7→ 2r andr 7→ 3r actingon residueclasses(mod|k|).
1ForfunctionsT thatweconsidernoorbitcontainsm=0exceptforthesinglepointorbit{0}.
k

We prove Theorem 1.1 in Section 3. The proof uses the Skolem-Mahler-Lech Theorem, whose
statement we recall in Section 2, together with the trichotomy above. The logical status of this
result is interesting: At present we do not know of a single case of a value k and a set union S
whereeitherofconditions(1)or(2)holdunconditionally. Howeverifthe3x+1conjectureistrue
then for k = 1 there exist infinitely many examples of finite unions of backward orbits S where
conditions(1)–(2)hold. See Section 6fordiscussionofthecaseofgeneral k ≡ ±1 (mod6).
We deduce from Theorem 1.1 several consequences about backward orbit generating functions
havingnatural boundaries,giveninTheorems 1.2-1.4 below.
Firstweconsidernaturalboundariesforthe3x+1 function.
Theorem 1.2. Consider the 3x + 1 map T on the positive integers N+. For the inverse orbit
1
generatingfunctionsf (z) = zn with startingvaluem ≥ 1thefollowinghold.
1,m n∈O−(m)
1
(1) For each m ≥ 1 except possibly m = 1,2,4 and 8 the generating function f (z) has the
P 1,m
unitcircle{|z| = 1} asa naturalboundaryto analyticcontinuation.
(2) If the 3x+1 Conjecture is true, then for m = 1,2,4 and 8 the generating function f (z)
1,m
analytically continues to a rational function of z. If the 3x + 1 Conjecture is false, then each of
thesefourfunctionshastheunitcircle{|z| = 1}as a naturalboundaryto analyticcontinuation.
Secondlyweconsidernaturalboundariesfor the3x−1 function.
Theorem 1.3. Considerthe3x−1 mapT on thepositiveintegersN+. Foreverystartingvalue
−1
m ≥ 1 thebackward orbitgeneratingfunction
f (z) = zn
−1,m
n∈OX− −
1
(m)
hastheunitcircle{|z| = 1} asa naturalboundaryto analyticcontinuation.
This result proves a conjecture of Berg and Opfer [5, Conjecture 2.4], which concerns analytic
continuability of the three functions η (z) = f (z),η (z) = f (z) and η (z) = f (z).
1 −1,1 2 −1,5 3 −1,17
Theorems1.2and1.3areprovedinSection4andmakeuseofthePo´lya-Carlsontheoremgivenin
Section 2.
Finally, in Section 5 we establish an analogous result for the general case k ≡ ±1(mod6),
whichis lessspecificabout exceptionalcases.
Theorem 1.4. Consider the 3x + k map T with k ≡ ±1(mod6) on the positive integers N+.
k
Thenforallbutfinitelymanystartingvaluesm ≥ 1thebackwardorbitgeneratingfunctionf (z)
k,m
hastheunitcircle{|z| = 1} asa naturalboundaryto analyticcontinuation.
EstablishingTheorem 1.4 involvestwo additional difficulties. First, the orbits of T for general
k
k aremorecomplicatedthanthosefork = ±1;theycanhaveseveralcollectionsofresidueclasses
(mod |k|)thatareforward-and-backwardinvariantsetsforthegeneral3x+k-functionasgivenin
Lemma 5.1. (There is only one such class for k = ±1.) Second, some orbits may simultaneously
contain infinitely many positive integers and infinitely negative integers. This latter fact necessi-
tated our definition of orbit generating functions in (1.5) to require intersecting the orbit with the
set ofpositiveintegers.
1.2. Complexityofbackwardsorbitsinthe3x+1problem. The3x+1Conjectureassertsthat
the backward orbit O−(1) has a simple form. However the simplicity of form of this statement
1
seems to be an illusion that hides the difficulty of the problem. The results above show that most

backwardorbitsO−(m)forvariablemhaveconsiderablecomplexity;thatis,theycannothavethe
1
regularstructurerequired forthebackward orbitgeneratingfunctionto bearationalfunction.
Indeed, the backward orbits of the 3x + k maps for different k appear to have an extremely
complicatedstructure. Thecomplexityofbackwardorbitswasnotedalreadyforthe3x−1problem
byBergandOpfer[5,Figure1]. Theypresentednumericaldataofmembershipinthethreedisjoint
backward orbits O− (1),O− (5),O− (17) in blocks of consecutive integers. Each of these three
−1 −1 −1
orbits appears experimentally to contain a positive density of integers, and the members of the
different backward orbits appear to interlace in a complicated way on these blocks of integers. It
would be interesting to formulate and study statistics which measure the amount of intertwining
complexitybetween twodisjointbackward orbitsofafixed functionT .
k
1.3. Effective Computability Issues. Thecomputationalproblemofdecidingwhether, givenin-
put data (k,m), the function f (z) has {|z| = 1} as a natural boundary is not known to be
k,m
effectively computable. There does exist a computational algorithm2 which, given k as input, if it
halts, will list a finite exceptional set E ⊂ Z and a proof that for all integers m not in E , the
k k
generatingfunctionf (z) hastheunitcircleasanaturalboundarytoanalyticcontinuation. This
k,m
algorithmisdescribed at theend ofSection 5. Standard conjectures analogousto the3x+1 Con-
jecturewouldimplythat thisalgorithmwillalways halt. At presentit remainsan openproblemto
prove(ordisprove)thatthisalgorithmalwayshalts.
Therearetwo obstaclestoprovingeffectivecomputabilityforindividualinputs(k,m).
(1) There is no effective algorithm known which when given m ,m will determine whether
1 2
thebackward orbitsofm and m underT are disjoint.
1 2 k
(2) It is not known whether each bi-invariant component of the 3x + k map contains a finite
cycle, althoughconjecturallythisis alwaysthecase([14, Sect. 3.1]).
Each oftheseobstaclesappears tobean intractableproblematpresent.
1.4. Contents of paper. In Section 2 we recall several well known results on the structure of
power series with integer coefficients being rational functions or having a natural boundary to
analytic continuation. In Section 3 we prove Theorem 1.1; in Section 4 we prove Theorems 1.2
and 1.3, and inSection 5 weproveTheorem1.4.
InSection 6 wecomplementTheorem1.2 byshowingthatstandard conjecturesontheiteration
ofthe3x+kmapsimplythattherewillexistinfinitelymanycaseswhereaafinitesumofbackward
orbitgenerating functionsis arationalfunction.
Intheconcludingsectionwedescribeotherknownresultsfordifferentanalyticgeneratingfunc-
tionsassociatedto3x+k mappingswhich are(ormay sometimesbe)rationalfunctions.
2. PRELIMINARY FACTS
Theproofs ofthepaper useseveralwell-knownresultsinanalyticfunctiontheory.
2.1. FabryGapTheorem. Thefollowingbasicresultonnaturalboundariesofanalyticfunctions
givenby lacunary expansioncan beappliedto veryspecial cases ofbackwards orbitsabove.
2ByanalgorithmwemeanaprocedurewhichcanbeprogrammedonaTuringmachine.Suchaprocedure,however,
isnotcertifiedtohaltonallinputs.

|     |     |     |     | ∞   | znj |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 2.1. (Fabry Gap Theorem) Let f(z) = a be a power series a positive finite
j=0 j
radiusofconvergence R, andhavegapsbetween itsexponentsn inthesensethat
j
P
n
j
lim = +∞.
j→∞ j
Then the disk B (0) = {|z| < R} is a maximal domain of holomorphy for f(z), i.e. the circle
R
| |z| = R is | anaturalboundarytoanalyticcontinuation. |     |     |     |     |     |     |
| ---------- | --------------------------------------- | --- | --- | --- | --- | --- | --- |
Theoriginalresult ofFabry [12]in1896provedthistheoremundertheweaker assumptionthat
the exponents are lacunary in the sense that there is a constant such that for
|     |     |     |     |     | C > 1 | n /n | > C |
| --- | --- | --- | --- | --- | ----- | ---- | --- |
|     |     |     |     |     |       | k+1  | k   |
all sufficientlylarge k. ThestrongerresultstatedaboveisduetoFaber [11]in1906,seeRemmert
[18,p. 256]. Therearenowmuchstrongergaptheoremresultsknown,showingthatiftheaverage
gapsizetendsto infinitythenthereisa naturalboundary,see[18,p. 256].
Theorem2.1hasanimmediateapplicationtothe3x+kproblembasedontheobservationthatfor
| any | (mod6). | the backwards | orbit of any |             | is O−1(m) | {2km |           |
| --- | ------- | ------------- | ------------ | ----------- | --------- | ---- | --------- |
| k ≡ | ±1      |               |              | m ≡ 0(mod3) |           | =    | : k ≥ 0}. |
k
It followsthatforany positivem ≡ 0(mod3) thegeneratingfunctionofitsinverseorbit
∞
zm2n
|     |     |     | f (z) = | zn = |     |     |     |
| --- | --- | --- | ------- | ---- | --- | --- | --- |
k,m
−(m) n=0
n∈XO X
k
satisfiesthehypothesesoftheFabry gaptheorem,so has{|z| = 1} as anatural boundary.
Forthe3x+1functionT ithasbeenconjecturedthatform 6≡ 0(mod 3)theexpectednumber
1
of inverseiterates below is asymptotically bounded below by for a positiveconstant, see
|     |     | x   |     |     | c(m)x |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- |
[?,ConjectureA].Ifsuchaconjectureweretrue,thentheexistinggap-typetheoremsdonotapply
toinfertheexistenceofanaturalboundarytoanalyticcontinuation. Themainresultsofthispaper
| are provedwithoutappeal |     | to  | theFabry Gap Theorem. |     |     |     |     |
| ----------------------- | --- | --- | --------------------- | --- | --- | --- | --- |
2.2. Po´lya-CarlsonTheorem. Thefollowingdichotomytheoremwas conjectured by Po´lya[16]
| in1915,and | provedbyCarlson |     | [6]in 1921. |     |     |     |     |
| ---------- | --------------- | --- | ----------- | --- | --- | --- | --- |
∞
Theorem2.2. (Po´lya-CarlsonTheorem)Letf(z) = a zn haveintegercoefficientsandhave
|                     |     |        |                                     | n=0 | n   |     |     |
| ------------------- | --- | ------ | ----------------------------------- | --- | --- | --- | --- |
| radiusofconvergence |     | R = 1. | Then exactlyoneofthefollowingholds. |     |     |     |     |
P
(i) The power series f(z) has the circle {|z| = 1} as a naturalboundaryto analyticcontinu-
ation;
(ii) The power series f(z) can be analytically continued to a rational function of the form
p(z) Z[z]
|     | fora | polynomialp(z) | ∈ with | m,npositiveintegers. |     |     |     |
| --- | ---- | -------------- | ------ | -------------------- | --- | --- | --- |
(1−zm)n
This results has since been strengthened and extended in various ways, see Remmert [18, p.
| 265]andBell, | Coons | andRowland | [1]. |     |     |     |     |
| ------------ | ----- | ---------- | ---- | --- | --- | --- | --- |
2.3. Skolem-Mahler-Lech theorem. The Skolem-Mahler-Lech theorem has many different in-
carnations, forwhich seevan derPoorten [17] and Everestet al [9, Chap. 2]. It can beformulated
intermsofzerosofrecurrencesequencesorzerosofTaylorseriescoefficientsofrationalfunctions;
formorerecent algebraicgeometricversions,see[2]. Wewillusethefollowingversion.
Theorem 2.3. (Skolem-Mahler-Lech theorem) Let R(z) ∈ C(z) be a rational function. Suppose
thatR(z) isholomorphicatz = 0 andlet itsTaylorseries expansionaroundz = 0 be
∞
zn.
|     |     |     | R(z) = | c   |     |     |     |
| --- | --- | --- | ------ | --- | --- | --- | --- |
n
n=0
X

Then the set of indices of vanishing Taylor coefficients Z(R;z = 0) := {n : c = 0} can
n
be partitioned into a finite (possibly empty) set of complete half-infinite arithmetic progressions
P(a;d)+ := {n : n ≡ a (modd)with n > 0}, for some modulus d, up to the inclusion or exclu-
| sionofa | finiteset. |     |     |     |     |     |     |     |     |     |
| ------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Proof. Thisresultisaconsequenceoftworesultsgivenin[9]. Thefirstisaresultshowingthatthe
TaylorcoefficientsofarationalfunctionR(z)satisfyalinearrecurrencewithconstantcoefficients,
with a converse stating that any Taylor expansion having this property is the Taylor expansion of
a rational function ([9, Theorem 1.5]). The second result is the recurrence sequence form of the
Skolem-Mahler-Lech theorem ([9, Theorem 2.1]). For a detailed proof of the latter result, see
| [17]. |     |     |     |     |     |     |     |     |     | (cid:3) |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- |
Rather remarkably, the known proofs of the Skolem-Mahler-Lech theorem use p-adic methods
forsomesuitablychosenprimep,despitethistheoremstatementbeingan assertionoverthecom-
plexnumbers.
At present there is no general algorithm known to effectively determine the set of zero coeffi-
cients of a rational function. There does exist an effectively computable algorithm to determine a
set of arithmetic progressions satisfying the conclusion of the theorem, and in particular, there is
aneffectivelycomputablealgorithmtodeterminewhethertheexceptionalsetZ(R;z = 0)isfinite
orinfinite. Evertse,ShlickeweiandSchmidt[10]establishaneffectiveupperboundonthenumber
of exceptionalzeros in the case where Z(R;z = 0) is finite; they do not, however,obtain a bound
on thesizeofsuchzeros.
|     |     | 3.       |     | ORBITS |     |      |      |         | SML PROPERTY |     |
| --- | --- | -------- | --- | ------ | --- | ---- | ---- | ------- | ------------ | --- |
|     |     | BACKWARD |     |        | OF  | 3x+k | MAPS | AND THE |              |     |
It is convenient to restate the conclusion of the Skolem-Mahler-Lech theorem as asserting a
| general | property | ofsequences. |     |     |     |     |     |     |     |     |
| ------- | -------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
Definition3.1. We say that a sequence {c : n ≥ 0} ofcomplex numbers has the SML propertyif
n
theset{n 0}can bepartitionedintoafinitesetofhalf-infinitearithmeticprogressions
≥ 0 : c n =
|     |     |     | P+(a;d) |     | := {n | : n ≡ | a(modd)with |     | n > 0} | (3.1) |
| --- | --- | --- | ------- | --- | ----- | ----- | ----------- | --- | ------ | ----- |
plusafiniteset(possiblyempty).
WenowproveTheorem1.1.
Proofof Theorem 1.1. We set O := ℓ O−(m ) ∩ N+. By the remark just before Theorem
i
|     |     |     |     |     |     | i=1 k |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
1.1,wemay assumewithoutlossofg(cid:16)enerality thatth(cid:17)eO− arepairwisedisjointsets.
|     |     |     |     |     | S   |     |     | k   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Suppose first that property (2) holds. Then letting the members of X be the least nonnegative
| residuesin                  | thecongruence |          | classes(mod|k|)wemaywrite |      |             |            |                   |        |       |     |
| --------------------------- | ------------- | -------- | ------------------------- | ---- | ----------- | ---------- | ----------------- | ------ | ----- | --- |
|                             |               |          |                           |      |             | k0−1       |                   |        | zk0+j |     |
|                             |               |          | g(z)                      | :=   | zn          | =          | a zi +            |        | ,     |     |
|                             |               |          |                           |      |             |            | i                 | 1−z|k| |       |     |
|                             |               |          |                           |      | n∈O         | j=0        |                   | j∈X    |       |     |
|                             |               |          |                           |      | X           | X          |                   | X      |       |     |
| whichcertifies              |               | thatg(z) | isarational               |      | function,so |            | property(1)holds. |        |       |     |
| Nowsupposeproperty(1)holds. |               |          |                           |      | Thenby      | hypothesis |                   |        |       |     |
|                             |               |          |                           |      |             | ℓ          |                   | ∞      |       |     |
|                             |               |          |                           | g(z) | =           | f          | (z) =             | c      | zn    |     |
|                             |               |          |                           |      |             | k,mj       |                   | n      |       |     |
|                             |               |          |                           |      |             | j=1        |                   | j=1    |       |     |
|                             |               |          |                           |      |             | X          |                   | X      |       |     |

isarational function,sotheSkolem-Mahler-Lechtheorem appliestoshowthat
N+ rO
|     |     |     | S := {m : | c = | 0} := |     |     |
| --- | --- | --- | --------- | --- | ----- | --- | --- |
m
hastheSMLproperty,i.e. itsmembersareeventuallyperiodicmodulosomefinitemodulusd ≥ 1,
i.e
|     |     | n ∈ S | ⇒ n+d | ∈ S | forall | n ≥ n (d). | (3.2) |
| --- | --- | ----- | ----- | --- | ------ | ---------- | ----- |
0
That is,S coincides withtheset unionofafinitesetofcompletearithmeticprogressions
|     |     | P(a | ;d) := {n | ≥ 1 | : n ≡ a(modd)}, |     |     |
| --- | --- | --- | --------- | --- | --------------- | --- | --- |
i
uptotheinclusionorexclusionofafinitesetofexceptionalvalues. Wecallamodulusdadmissible
ifithas theeventualperiodicityproperty (3.2). Here S isadmissibleifand onlyifitscomplement
| Sc N+ | rS                |     |     |     |     |     |     |
| ----- | ----------------- | --- | --- | --- | --- | --- | --- |
| :=    | = O isadmissible. |     |     |     |     |     |     |
We first consider the minimal admissible for which such a property holds. Now we have a
d
| partitionofall | residueclasses(modd)givenbyX |      |          |            | ∪Y with |             |     |
| -------------- | ---------------------------- | ---- | -------- | ---------- | ------- | ----------- | --- |
|                |                              |      |          | P(i;d)∩Sc  |         | isfinite}   |     |
|                |                              | X := | {i(modd) | :          |         |             |     |
|                |                              | Y := | {i(modd) | : P(i;d)∩S |         | is finite}. |     |
In particular, if a coset j(modd) contains infinitely many elements of O then this coset must
| belongto X. |                             |     |     |      |     |     |     |
| ----------- | --------------------------- | --- | --- | ---- | --- | --- | --- |
| Claim1. The | minimaladmissiblemodulusdis |     |     | odd. |     |     |     |
Proof. Suppose to the contrary that d = 2d′ were even. By minimality there must exist a residue
whilei+d′(modd)
| class i(modd) | suchthat | i(modd) | ∈ X |     |     | inY. |     |
| ------------- | -------- | ------- | --- | --- | --- | ---- | --- |
We assert that the residue class 2i (modd) ∈ X. Pick a modulus m such that there are infin-
j
itely many inverse iterates of m in the class i(modd). Now for n ∈ X with n ∈ O−(m ) then
i
k
2n ∈ O−(m ). This gives infinitely many elements of X in the residue class 2i (modd), whence
| k   | i   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
thisentireresidueclassisinX. WeconcludethatallsufficientlylargemembersofP(2i;d)belong
toX.
However
|     |     |           |     | (2(i+d′n)) |     | i+d′n, |     |
| --- | --- | --------- | --- | ---------- | --- | ------ | --- |
|     |     | T (2i+dn) | =   | T          |     | =      |     |
|     |     | k         |     | k          |     |        |     |
hence half of the elements P(2i;d), those with n odd, arise as preimages under T of the residue
k
classP(i+d′;d). SinceallsufficientlylargeelementsofX arethepreimageunderT ofsomeother
k
element of X, we conclude that infinitely many elements of X fall into the class i+ d′ (modd),
whencethisclassalsobelongstoX. Butthiscontradictsthehypothesisthatthisclassbelongedto
| Y, and Claim1 | follows.                    |     |     |                  |     |     | (cid:3) |
| ------------- | --------------------------- | --- | --- | ---------------- | --- | --- | ------- |
| Claim2. The   | minimaladmissiblemodulusdis |     |     | notdivisibleby3. |     |     |         |
Proof. Suppose to the contrary that d = 3d′ were divisible by 3. Then there must exist a residue
class i (modd) ∈ X, with at least one of i + d′(modd) and i + 2d′(modd) in Y. By Claim 1
d is odd, so by replacing i by i + d if necessary we may assume that i is odd. The residue class
i(modd) contains all sufficiently large elements of form n = i+ 2dn′ in X, and since these are
| oddnumbers,withat | mostℓ | exceptions |     |     |     |     |     |
| ----------------- | ----- | ---------- | --- | --- | --- | --- | --- |
3i+k
|     |     |     | T (n) = |     | +3dn′ | ∈ X. |     |
| --- | --- | --- | ------- | --- | ----- | ---- | --- |
k
2

|     |     |     |     |     | 3i+k |     |     |     | 3i+k |     |     |
| --- | --- | --- | --- | --- | ---- | --- | --- | --- | ---- | --- | --- |
This exhibitsinfinitely many numbers (modd) in X, so it followsthat (modd) belongs
|     |     |     |     |     | 2   |     |     |     |     | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
toX. Howeveronehas
3i+k
|     |     | T   | (i+2d′ | +2dn′) | =   | +d(3n′ | +1) | ⊂   | P((3i+k)/2;d) |     |     |
| --- | --- | --- | ------ | ------ | --- | ------ | --- | --- | ------------- | --- | --- |
k
2
and also
3i+k
|     |     | T (i+d′ | +(d+2dn′)) |     | =   |     | +d(3n′ | +1) | ⊂ P((3i+k)/2;d). |     |     |
| --- | --- | ------- | ---------- | --- | --- | --- | ------ | --- | ---------------- | --- | --- |
k
2
Thus each residue class i + d′(modd) and i + 2d′(modd) contains infinitely many elements of
X, so both these residue classes must belong to X. This contradicts the fact that one of these
(cid:3)
| classes | isinY | andClaim     | 2follows. |                            |     |     |     |     |     |     |     |
| ------- | ----- | ------------ | --------- | -------------------------- | --- | --- | --- | --- | --- | --- | --- |
| Claim3. |       | The modulusd | =         | |k|is anadmissiblemodulus. |     |     |     |     |     |     |     |
Proof. Since we now know the minimum admissible modulus d has (d,6) = 1, by splitting into
smallerresidueclasses as necessary wemay obtainanadmissiblemodulusd′ suchthat |k|divides
d′, and (d′,6) = 1. We now redefine d ≥ 1 to be the minimal admissible modulus having the
| propertythat |     | |k|dividesd. |     | Theclaimassertsthat |     |     | d = |k|. |     |     |     |     |
| ------------ | --- | ------------ | --- | ------------------- | --- | --- | -------- | --- | --- | --- | --- |
Since (d,6) = 1, both 2 and 3 are invertible (modd). By applying forward iteration, since
|     | O−(m |     |     | O−(m |     |     |     |     |     |     |     |
| --- | ---- | --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
n ∈ ) implies T (n) ∈ ) with at most one exception, and since each residue class
|     | k   | j   | k   | k   | j   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(mod d)containsinfinitelymanyevenintegersandinfinitelymanyoddintegers,weconcludethat
i
|     |     |     |     | i (modd) | ∈   | X ⇒ | (modd) | ∈   | X.  |     |     |
| --- | --- | --- | --- | -------- | --- | --- | ------ | --- | --- | --- | --- |
2
Sinceeach congruenceclass(modd)containsinfinitelymanyoddnumbers,wealso have
3i+k
|     |     |     |     | i(modd) | ∈ X | ⇒   | (modd) |     | ∈ X. |     |     |
| --- | --- | --- | --- | ------- | --- | --- | ------ | --- | ---- | --- | --- |
2
By applying a single step of backward iteration of T , and observing each residue class (modd)
k
| has | infinitelymanyintegersineach |     |     |         | residueclass(mod6)weobtain |     |           |     |     |     |     |
| --- | ---------------------------- | --- | --- | ------- | -------------------------- | --- | --------- | --- | --- | --- | --- |
|     |                              |     |     | i(modd) | ∈                          | X ⇒ | 2i (modd) | ∈   | X.  |     |     |
2i−k
|     |     |     |     | i(modd) | ∈ X | ⇒   | (modd) |     | ∈ X. |     |     |
| --- | --- | --- | --- | ------- | --- | --- | ------ | --- | ---- | --- | --- |
3
These results show that the set of residue classes (modd) in X is closed under the action of the
|     |     |     |     |     |     | 3r+k |     |     |     | )−1(r) | r   |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | ------ | --- |
transfomations S (r) = 2r and S (r) = as well as under their inverses (S = and
|     |        | 1     |     | 2   |     | 2   |     |     |     | 1      | 2    |
| --- | ------ | ----- | --- | --- | --- | --- | --- | --- | --- | ------ | ---- |
|     | )−1(r) | 2r−k. |     |     |     |     |     |     |     | )−1(r) | r−k. |
(S = Now set S (r) := S ◦ S (r) = 3r + k, with inverse map (S =
| 2             |     | 3                |     | 3   | 1     | 2            |     |       |     | 3   | 3   |
| ------------- | --- | ---------------- | --- | --- | ----- | ------------ | --- | ----- | --- | --- | --- |
| Onecalculates |     | thecommutatormap |     |     |       |              |     |       |     |     |     |
|               |     |                  |     |     |       | )−1(S )−1(r) |     |       |     |     |     |
|               |     |                  |     | S   | S (S  |              | =   | r +k. |     |     |     |
|               |     |                  |     |     | 1 3 1 | 3            |     |       |     |     |     |
and
|              |     |                                    |     | S   | S (S  | )−1(S )−1(r) | =   | r −k, |     |     |     |
| ------------ | --- | ---------------------------------- | --- | --- | ----- | ------------ | --- | ----- | --- | --- | --- |
|              |     |                                    |     |     | 3 1 3 | 1            |     |       |     |     |     |
| Wededucethat |     | forallsufficientlylargemembersofX, |     |     |       |              |     |       |     |     |     |
|              |     |                                    |     |     | n ∈   | X ⇒ n+|k|    | ∈   | X.    |     |     |     |
(cid:3)
Thisfact showsthatwemay choosethemodulusd = |k|,provingClaim 3.

Claim3nowestablishesthatthesetofresidueclassesinbothX ( mod |k|)isinvariantunderthe
action of the maps x 7→ 2x and x 7→ 3x+k ≡ 3x (mod|k|). It follows that the complementary
set Y of residues is also invariant under these maps, which are invertible since (k,6) = 1. This
shows that property (2) holds, and also gives the extra invariance condition on the residue classes
(cid:3)
on X.
|     | 4.  | NATURAL | BOUNDARIES |     | FOR | BACKWARD | ORBITS |     | OF 3x±1 | FUNCTIONS |
| --- | --- | ------- | ---------- | --- | --- | -------- | ------ | --- | ------- | --------- |
WeuseTheorem1.1toshowtheexistenceofnaturalboundariesforthegeneratingfunctionsof
mostbackward orbitsforthe3x±1 functions,as statedinTheorems 1.2and 1.3.
Proofof Theorem 1.2. (1) By the Po´lya-Carlson Theorem, for O (m) the associated generating
−
function f (z) will have {|z| = 1} as a natural boundary if and only if f (z) is not a rational
|     | 1,m |     |     |     |     |     |     |     |     | 1,m |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
function. By Theorem 1.1, the orbit generating function f (z) will be a rational function if and
1,m
O−(m)
only if the backward orbit is eventually periodic modulo 1, i.e. it contains all sufficiently
1
large integers n. To show a given backward orbit O−(m) for m ≥ 1 has generating function
1
f (z) that is not a rational function, it suffices to show there is another backward orbit O (m′)
1,m 1
| disjointfromit |     | forsomem′ |     | ≥ 1. |     |     |     |     |     |     |
| -------------- | --- | --------- | --- | ---- | --- | --- | --- | --- | --- | --- |
orbitO−(m′)
Ifthe3x+1 Conjectureisfalse, then thereexistsa backward ofpositiveintegers
1
O−(1),
disjoint from and these orbits are infinite. It follows that f (z) is not a rational function
|     |     | 1   |     |     |     |     |     |     | 1,m |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ofz forallm ≥ 1,sincethebackwardorbitO−1(m)mustbedisjointfromatleastoneoftheorbits
O−(1) orO−(m).
1
| Ifthe3x+1 |     | Conjectureistrue, |     |     | thenform | = 1,2,4,8wehave |     |     |     |     |
| --------- | --- | ----------------- | --- | --- | -------- | --------------- | --- | --- | --- | --- |
∞
z
|     |     |     | f   | (z) = | ( zn)−p | (z) | =   | −p  | (z), |     |
| --- | --- | --- | --- | ----- | ------- | --- | --- | --- | ---- | --- |
|     |     |     | 1,m |       |         | m   |     |     | m    |     |
1−z
n=1
X
in which z2,z z2 z4, and all these are rational functions. All
|     | p m | (z) = | 0,z,z + |     | + + |     |     | f 1,m | (z) |     |
| --- | --- | ----- | ------- | --- | --- | --- | --- | ----- | --- | --- |
other m ∈ N− then belong to one of m ∈ O−(5) or m ∈ O−(16). These two backward orbits
|     |     |     |     |     |     | 1   |     | 1   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
are infinite and are disjoint, which certifies that the elements O−(m) for such m are eventually
1
periodic modulo 1, whence the contrapositive of Theorem 1.1 implies f (z) is not a rational
1,m
(cid:3)
function.
|     |     |     |     |     |     |     |     | O−  |     | O− O− |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
Proofof Theorem 1.3. For the 3x−1 function, it is known that (1), (5) and (17) are
|     |     |     |     |     |     |     |     |     | −1  | −1 −1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
O−
infinite disjoint sets. It follows that for any m ≥ 1 the elements in the backward orbit (m)
−1
cannot be eventually periodic modulo 1. The contrapositive of Theorem 1.1 for k = −1 implies
that f (z) is not a rational function. By the Po´lya-Carlson theorem it then must have the unit
−1,m
(cid:3)
| circle{|z| | =   | 1} as anaturalboundary |            |     | toanalyticcontinuation. |          |        |     |      |           |
| ---------- | --- | ---------------------- | ---------- | --- | ----------------------- | -------- | ------ | --- | ---- | --------- |
|            | 5.  | NATURAL                | BOUNDARIES |     |                         | BACKWARD | ORBITS |     | 3x+k |           |
|            |     |                        |            |     | FOR                     |          |        |     | OF   | FUNCTIONS |
Wefirstdiscusscomplicationsintheiterationofgeneral3x+k mapscomparedwiththe3x±1
| maps,and | thenproveTheorem |     |     | 1.4. |     |     |     |     |     |     |
| -------- | ---------------- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
Thebehaviorofgeneral3x+kmapsunderiterationexhibitthreefeaturesnotoccurringfor3x±1
isthatthedomainZsplitsintovariousbi-invariantsets
maps. Thefirstoftheseadditionalfeatures
| forT | , as follows. |     |     |     |     |     |     |     |     |     |
| ---- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k

Lemma 5.1. For k ≡ ±1 (mod6), partition the congruence classes (mod|k|) into bi-invariant
sets under the action of the group generated by multiplication by 2 and 3 on (Z/kZ)∗. Then for
| 1 ≤ a ≤ | |k|eachof | thesets |     |     |     |     |     |     |     |     |
| ------- | --------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
P(2i3ja;|k|)
X :=
a,k
i,j≥1
[
| isforward | invariantandbackward |     |     | invariantunderT |     | .   |     |     |     |     |
| --------- | -------------------- | --- | --- | --------------- | --- | --- | --- | --- | --- | --- |
k
Proof. Using the two transformations acting on the finite group Z/kZ given by
|     | (|k|,6) |     | = 1 |     |     |     |     |     |     |     |
| --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
S (r) = 2r and S (r) = 3r+k are invertible and so form a group. The proof of Claim 3 of
| 1   |     | 2   |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
Theorem 1.2 shows that this group is generated by S (r) and S (r) = 3r. The projections on
|     |     |     |     |     |     | 1   | 3   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Z/kZ
of the sets X are minimal sets closed under the action of these generators. The forward
a,k
(cid:3)
and backward invarianceofthesesetsimmediatelyfollowsfrom thisfact.
Thesecondadditionalfeatureofgeneral3x+k mapsisthatforpositivedivisorsdofk,eachof
thesets
|     |     |     |     | S   | :=  | P(a;|k|) |     |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- |
d,k
a:(a,|k|)=d
[
is bi-invariant set for , and is a disjoint unions of classes . Furthermore the map of
|                  |     |      | T k |     |         |     | X a,k |     |     | M d |
| ---------------- | --- | ---- | --- | --- | ------- | --- | ----- | --- | --- | --- |
| multiplicationby |     | dhas |     |     |         |     |       |     |     |     |
|                  |     |      |     | M   | S       | = S | .     |     |     |     |
|                  |     |      |     |     | d 1,k/d | d,k |       |     |     |     |
It defines aconjugacymap between T a(cid:16)nd T re(cid:17)strictedto theseinvariantsets,i.e.
|     |     |     |     | k/d   |       | k           |       |     |     |     |
| --- | --- | --- | --- | ----- | ----- | ----------- | ----- | --- | --- | --- |
|     |     |     | M   | T (n) | = T M | (n) foralln | ∈ S   | .   |     |     |
|     |     |     | k/d | k/d   | k     | k/d         | 1,k/d |     |     |     |
Thisconjugacyalso appliesat thelevelofthesmallerbi-invariantsetsX , forif(a,k) dthen
|     |     |     |     |     |           |              |     | a,k |     | =   |
| --- | --- | --- | --- | --- | --------- | ------------ | --- | --- | --- | --- |
|     |     |     |     | M   | X         | = X          | ,   |     |     |     |
|     |     |     |     |     | d a/d,k/d | a,k          |     |     |     |     |
|     |     |     |     |     | (cid:16)  | map(cid:17)s |     |     |     |     |
The third additional feature is that 3x + k may contain backward orbits that have infi-
nite intersection with both N+ and with the negative integers N−. As an example of a backward
orbit unbounded for positive and negative integers, take any k > 0 with k ≡ 5 (mod6) and the
| backward | orbitO−(1). |     | Wehave | 2−k ∈ | O−(1),hence |     |     |     |     |     |
| -------- | ----------- | --- | ------ | ----- | ----------- | --- | --- | --- | --- | --- |
|          |             | k   |        |       | k           |     |     |     |     |     |
3
|     |     |     | {(2−k)2j,2j |     |        | {2j   | O−(1). |     |     |     |
| --- | --- | --- | ----------- | --- | ------ | ----- | ------ | --- | --- | --- |
|     |     |     |             | :   | j ≥ 1} | : j ≥ | 1} ⊂   |     |     |     |
k
There are only finitely many such exceptional o[rbits, and each of them contains an odd integer in
the“criticalinterval”[−k,−1].
Z
Proofof Theorem 1.4. We treat separately the action of T on each bi-invariant subset X of
|     |     |     |     |     |     |     | k   |     |     | a,k |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
givenbyLemma5.1. Therearefinitelymanysuchsubsets,soitsufficestoproveforeachX that
a,k
for all but finitely many m ∈ X with m ≥ 1 the generating function f (z) has {|z| = 1} as a
|     |     |     |     | a,k |     |     |     | k,m |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
natural boundary. By the Po´lya-Carlson theorem this is equivalent to the assertion that f (z) is
k,m
a rational function for only finitely manym ∈ X with m ≥ 1. (Here thecondition m ≥ 1 must
a,k
be imposed in the hypothesis of Theorem 1.4 because there always exist infinitely many negative
| mwithO−(m) |     | N−  | whencef |       | isarational | function.) |     |     |     |     |
| ---------- | --- | --- | ------- | ----- | ----------- | ---------- | --- | --- | --- | --- |
|            |     | ⊂   |         | (z) = | 0           |            |     |     |     |     |
|            | k   |     |         | k,m   |             |            |     |     |     |     |
Nowsupposethatm ∈ X ∩N+issuchthatf (z)isarationalfunction. Thenbycriterion(2)
|     |     |     | a,k |     |     | k,m |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
of Theorem 1.2, the backward orbit O−(m) (which is infinite) must contain all sufficiently large
k
positive integers in X . However a backward orbit O−(m) cannot have this property whenever
|                      |     | a,k |     |                                    |     | k   |     |     |                  |     |
| -------------------- | --- | --- | --- | ---------------------------------- | --- | --- | --- | --- | ---------------- | --- |
|                      |     |     | ∩N+ | suchthatO−(m′)isdisjointfromO−(m). |     |     |     |     |                  |     |
| thereexistsanotherm′ |     |     | ∈ X |                                    |     |     |     |     | Sinceallbackward |     |
|                      |     |     | a,k |                                    |     | k   |     | k   |                  |     |

orbitsonpositiveintegersareinfinite,thefinitelymanyelements X ∩N+ rO−(m)mustby
a,k k
trichotomy have backward orbits intersecting O−(m), and theref(cid:16)ore contain(cid:17)ing it. By replacing
k
m with such an element, we may enlarge the backward orbit, and thus in a finite number of steps
arrive at a single positive element m′ whose backward orbit O −(m) contains all of X ∩ N+.
k a,k
We nowstudy thisbackward orbit;notethat it may contain somenegativeintegers. Thereare two
cases to consider.
Case1. Thebackward orbitO−(m′) isa tree.
This tree must necessarily branch at a lowest point where both subtrees at the branch contain
infinitely many positive integers, otherwise its density on the positive integers in X would be
a,k
zero, contradicting that it covers all positiveintegers in X . That is, there can be at most a finite
a,k
number of branchings where only one of the two branch subtrees contain positiveintegers. Go to
the lowest such branching where both subtrees have positiveintegers, hence infinitely many such
integers. Let m ,m be the lowest nodes in thesetwo subtrees. Now O−(m ) and O−(m ) cover
1 2 k 1 k 2
all but finitely many elements of X ∩ N+ and each certifies that all nodes in the other have
a,k
backward orbitgenerating functionshaving{|z| = 1}as anatural boundary.
Case2. Thebackward orbitO−(m′) containsa periodicorbit.
In this case m′ itself must be in the periodic orbit, and O−(m′) consists of this periodic orbit
plusafinitenumberoftreesthatenteritunderforwarditeration. Letm ,...,m denotethelowest
1 k
node in each such tree that does not belong to the periodic orbit. If there are more than two such
trees containing a positive element, then together they certify that all positive elements m′′ in all
thesetreeshavegeneratingfunctionsf (z)having{|z| = 1}asanaturalboundary. Inthiscase
k,m′′
only the elements of the periodic orbit itself have f (z) being a rational function. If, however,
k,m′′
thereisexactlyonetreeenteringtheperiodicorbit,thenwemustgobackwardtothefirstbranching
nodeinthistreesuchthatbothsubtreescontainpositiveelements,andrepeattheargumentinCase
1. Thislattercasewilloccurforthe3x+1functionifthe3x+1Conjectureistrue,takingm′ = 1
inthat case. (cid:3)
6. EXISTENCE OF FINITE BACKWARD ORBITS COVERING ALMOST ALL POSITIVE INTEGERS
Standard conjectures for the 3x+ k problem on the integers when (k,6) = 1 (see [14]) assert
thatthefollowinghold.
(i) (FiniteCyclesConjecture)ThereareonlyfinitelymanyperiodicorbitsofT ontheintegers
k
Z.
(ii) (Divergent Trajectories Conjecture) There are no divergent trajectories of T , i.e. for no
k
integermis itsforward orbitO+(m) ofinfinitecardinality.
k
The first conjecture follows from the Finite Primitive Cycles Conjecture made in [14], taken
over all the divisors of k. The second conjecture is a generalization of the Divergent Trajectories
Conjecture given for the 3x + 1 problem in [13, Sect. 2.7]; the heuristic argument justifying it
appliesjustas wellto the3x+k problemwithgcd(k,6) = 1.
Wewillshowthesetwoconjecturestogetherimplytheexistenceofcollectionsoforbitssatisfy-
ingthehypotheses(1)–(2)ofTheorem 1.1. Wemakesomepreliminarydefinitions.
Definition 6.1. Two analytic functions f (z),f (z) will be called rationally equivalent if their
1 2
differencef (z)−f (z) is arationalfunction. Otherwisetheyare rationallyinequivalent.
1 2

Definition6.2. Twocollectionsofanalyticfunctions(f (z),f (z),...,f (z))and(g (z),...,g (z))
|     |     |     |     | 1   | 2   | n   | 1   | m   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
are called rationally equivalent if there is a one-to-one correspondence of rationally equivalent
pairs (f (z),g (z)) where if the sequences are of unequal length one is padded with zeros to be
|     | i σ(i) |     |     |     |     |     |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- |
the same length, and σ is a permutation of indices of that length. Otherwise they are rationally
inequivalent.
Theorem 6.3. Suppose that the Finite Cycles Conjecture and the Divergent Trajectories Conjec-
ture both hold for T . Then for each set X of residue classes (mod|k|) that is closed under the
k
action of the maps r 7→ 2r and r 7→ 3r acting on residue classes (mod|k|) there are infinitely
manydifferentfinitecollectionsofdisjointbackwardorbitsofform{O−(m );1 ≤ i ≤ ℓ}(withall
k i
m > 0)thatarepairwiserationallyinequivalent,suchthat:
i
| (1) | allorbitsO−(m | ) takevaluesonlyinresidueclassesinX; |     |     |     |     |     |     |
| --- | ------------- | ------------------------------------ | --- | --- | --- | --- | --- | --- |
|     | k             | i                                    |     |     |     |     |     |     |
(2) allsufficientlylargepositiveintegersincongruenceclassesinX belongtotheirsetunion:
ℓ O−(m
|     | S :=  | ).  |     |     |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- |
|     | i=1 k | i   |     |     |     |     |     |     |
In allthesecasestheassociatedgeneratingfunctiong (z) := zn is arationalfunction.
|     | S   |     |     | S   | n∈S∩N+ |     |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- |
Proof. ThetruthoftheDivergentTrajectoriesConjectureimpliesthateachintegerentersaperiodic
P
orbit under forward iteration. The truth of the Finite Cycles Conjecture predicts there are finitely
many cycles, call their generators {m : 1 ≤ i ≤ ℓ}, taking m the element of smallest absolute
|         |                                       |     | i   |       | i   |     |     |     |
| ------- | ------------------------------------- | --- | --- | ----- | --- | --- | --- | --- |
| valuein | each cycle, makingifpositiveifthereis |     |     | atie. |     |     |     |     |
We need only consider those backward orbits O−(m ) that contain infinitely many positive in-
k i
tegers, which is the same as those that contain at least one positive integer. The collection of
these finite sets of backward orbits whose members m belong to X in Lemma 5.1 will cover
|            |                     |     |            | i   |     | a,k |     |     |
| ---------- | ------------------- | --- | ---------- | --- | --- | --- | --- | --- |
| X ∩N+.They | aredisjointbackward |     | orbits,and |     |     |     |     |     |
a,k
xn,
|     |     |     | f   | (z) = |     |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- |
k,mi
|     |     |     | miX ∈Xa,k | n∈X Xa,k∩N+ |     |     |     |     |
| --- | --- | --- | --------- | ----------- | --- | --- | --- | --- |
which is a rational function. Thus we obtain a finite sum of generating functions of elements in
| each X | thatis rationalfunction. |     |     |     |     |     |     |     |
| ------ | ------------------------ | --- | --- | --- | --- | --- | --- | --- |
a,k
To get infinitely many distinct such identities we trace back their trees of inverse iterates. We
| notethat | at each steponehas | thesetpartitionidentity |        |     |        |     |     |     |
| -------- | ------------------ | ----------------------- | ------ | --- | ------ | --- | --- | --- |
|          |                    | O−(m)                   | = {m}∪ |     | O−(m′) | .   |     |     |
k
|     |     |     |    |     |     |    |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
{m′:Tk[ (m′)=m}
|     |     |     | generating |     | leftside |     |     |     |
| --- | --- | --- | ----------- | --- | --------- | --- | --- | --- |
This identity allows us to replace the function of the element by the sum of
generatingfunctionsoftherightside. Wemaythendropthegeneratingfunctionoftheoneelement
set, and we get another identity. Whenever a branching of the backward iterate trees occurs we
split the partition of X into one larger set. Some of these inverse iterate trees must infinitely
a,k
branch, otherwise there will not be enough elements in the inverse image to cover all elements of
∩N+,soweobtainaninfinitesetoffinitecollectionsofbackwardorbitsetsonX for
| X             |           |     |     |     |     |     | = X |     |
| ------------- | --------- | --- | --- | --- | --- | --- | --- | --- |
| a,k           |           |     |     |     |     |     |     | a,k |
| whichproperty | (2)holds. |     |     |     |     |     |     |     |
Intheprocessabove,eachtimeanodeissplitwegetanewcollectionoforbitswhoseassociated
collectionofgenerating functionsare rationallyinequivalenttoeach such setthat was constructed
earlier. Here we use the criterion of Theorem 1.2 to certify the two new functions are rationally
inequivalenttothefunctiontheyreplaceand to each other, and toall othergenerating functionsin
| thecurrent | partition. |     |     |     |     |     |     | (cid:3) |
| ---------- | ---------- | --- | --- | --- | --- | --- | --- | ------- |

7. CONCLUDING REMARKS
Wedescribesomerelatedproblemsfor3x+1-typeiterationswhichinvolvegeneratingfunctions
withintegercoefficients whichare (orsometimesmaybe) rationalfunctions.
Berg and Meinardus [3] (see also [4]) introduced a set of generating functions for encoding
informationabout3x+1iterates,givenbypowerserieswithintegercoefficients. Theyintroduced
foreach fixed m ≥ 1 and fork = 1 thefunction
∞
g (m) (z) := T◦m(n)zn, (7.1)
k k
n=1
X
which encodes the teration exactly m times, where the input value varies. One may call these
functionsm-thiterategeneratingfunctions. Thesefunctionsconvergeontheopenunitdisk{|z| <
1}. Berg and Meinardus [3, Theorem 2] showed that for each m ≥ 1 these functions are rational
functions of z, and determined properties of these rational functions: all of their poles fall on the
circle {|z| = 1}, comprise a subset of the 2m-th roots of unity, and are at most double poles.
Chamberland [7] extended their results to general k ≡ ±1(mod6), and to more general maps
(qx+k maps),and studiedthestructureoftheserationalfunctionsinmoredetail.
Berg andMeinardus[3]alsointroducedforfixed n ≥ 1andk = 1 theforwardorbitgenerating
functions
∞
h (w) := T◦m(n)wm. (7.2)
k,n k
m=0
X
which encode the complete sequence of forward iterates of a fixed integer n. These power series
have integer coefficients, but their radii of convergence are not known in general. For given T
k
and starting value n ≥ 1, if the forward orbit of n is eventually periodic then the power series for
h (w) will converge on {|w| < 1} and h (w) will be a rational function of w. In particular if
k,n k,m
the3x+1Conjectureistrue,thenallh (w)willberationalfunctions. Intheremainingcasethat
1,n
the forward orbit O+(n) is a divergent trajectory, Berg and Meinardus only assert that the radius
k
of the disk on which the series converges must be at least 2. One might expect that h (w) will
3 k,n
notbearational functionofw inthiscase, but justifyingthisexpectationisan open problem.
ThirdlyBerg and Meinardus[3]introducedfork = 1 thebivariategenerating functions
∞ ∞
F (z,w) := T◦m(n)znwm.
k k
m=0n=0
XX
They gavea system of functional equations which this generating function satisfies, see [3, Theo-
rem 4]. Itis notknownwhetherthisfunctionis everabivariaterationalfunction.
REFERENCES
[1] J.P.Bell,M.CoonsandE.Rowland,Therational-transcendentaldichotomyofMahlerfunctions,J.IntegerSeq.
16(2013),no.2,Article13.2.10,11pp.
[2] J.P.BellandJ.C.Lagarias,ASkolem-Mahler-LechtheoremforiteratedautomorphismsofK-algebras,Cana-
dianJ.Math.,inpress,onlinefirst,2014-02-10.
[3] L.BergandG.Meinardus,FunctionalequationsconnectedwiththeCollatzproblem,ResultsinMath.25(1994),
1–12.
[4] L. Berg and G. Meinardus, The 3n+1 Collatz problem and functional equations, Rostock Math. Kolloq. 48
(1995),11–18.

[5] L.BergandG.Opfer,AnanalyticapproachtotheCollatz3n+1problemfornegativestartvalues,Computational
MethodsandFunctionTheory,13(2013),225–236.[DOI10.1007/s40315-013-0017-z]
[6] F.Carlson,U¨berPotenzreihenmitganzzahlingenKoeffizienten,Math.Zetischrift9(1921),1–13.
[7] M.Chamberland,Averagingstructureinthe3x+1problem,preprint2013.
[8] J.H.Conway,OnUnsettleableArithmeticalProblems,Amer.Math.Monthly120(2013),No.3,192–198.
[9] G.Everest,A.vanderPoorten,I.ShparlinskiandT.Ward,RecurrenceSequences,Amer.Math.Soc.:Providence,
RI2003.
[10] J.-H.Evertse,H.P.Schlickewei,andW.M.Schmidt,Linearequationsinvariableswhichlieinamultiplicative
group.Ann.ofMath.(2)155(2002),no.3,807–836.
[11] G. Faber, U¨ber potenzreihen mit unendlich vielen verschwindendenKoeffiziienten, Sitz. Ber. Ko¨ningl. Bayer.
Akad.Wiss.Math.-Phys.Kl.36(1906581–583
[12] E. Fabry, Sur les points singuliers d’une fonction donne´e par son de´vellopementen se´rie et l’impossibilite´ du
prolongementanalytiquedanslescastre`sge´ne´raux,Ann.Sci.E´c.Norm.Sup.13,Ser.3,(1896),367–399.
[13] J.C.Lagarias,The3x+1problemanditsgeneralizations,Amer.Math.Monthly92(1985),3–23.
[14] J.C.Lagarias,Thesetofrationalcyclesofthe3x+1function,ActaArith.56(1990),no.1,33–53.
[15] J. C. Lagarias (Editor), The Ultimate Challenge: The 3x+1 Problem, American Math. Soc., Providence, RI
2010.
[16] G. Po´lya, U¨ber Potenzreihen mit ganzzahligen Koeffizienten, Math. Annalen 77 (1916), no. 4, 497–513. [In-
cludedin: CollectedPapers: Vol.1: Singularitiesofanalyticfunctions.EditedbyR.P.Boas,MITPress: Cam-
bridge,Mass.-London1974.]
[17] A. van der Poorten, Some facts that should be better known, especially about rational functions, in: Number
TheoryandApplications(Banff,AB1988),KluwerAcad.Publ.,Dordrecht1989,pp.497–528.
[18] R. Remmert, Classical Topics in Complex Function Theory, Translated by Leslie Kay. Springer-Verlag: New
York1998.
[19] G.J.Wirsching,TheDynamicalSystemGeneratedbythe3n+1Problem,LectureNotesinMathematics1681,
Springer:NewYork1998.
DEPT. OF MATHEMATICS,UNIVERSITY OF WATERLOO,WATERLOO, ON
E-mailaddress:jpbell@uwaterloo.ca
DEPT. OF MATHEMATICS,UNIVERSITY OF MICHIGAN, ANN ARBOR, MI48109-1043,USA
E-mailaddress:lagarias@umich.edu