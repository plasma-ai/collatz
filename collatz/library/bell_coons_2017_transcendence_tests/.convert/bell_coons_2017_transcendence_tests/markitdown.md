5102
voN
42
]TN.htam[
1v03570.1151:viXra
TRANSCENDENCE TESTS FOR MAHLER FUNCTIONS
JASONP.BELLANDMICHAELCOONS
Abstract. Wegivetwotestsfortranscendence ofMahlerfunctions. Forour
first,weintroducethenotionoftheeigenvalueλ
F
ofaMahlerfunctionF(z),
and develop a quick test for the transcendence of F(z) over C(z), which is
determined by the value of the eigenvalue λ F. While our first test is quick
andapplicableforalargeclassoffunctions,oursecondtest,whileabitslower
thanourfirst,isuniversal;itdepends ontherankofacertainHankelmatrix
determinedbytheinitialcoefficients ofF(z). Wenotethatthesearethefirst
transcendencetestsforMahlerfunctionsofarbitrarydegree. Severalexamples
andapplicationsaregiven.
1. Introduction
A function F(z) C[z] is called a k-Mahler function providedthere are integers
∈
k >2 and d>1 such that
(1) a (z)F(z)+a (z)F(zk)+ +a (z)F(zkd )=0,
0 1 d
···
for some polynomials a (z),...,a (z) C[z]. The minimal such positive integer d
0 d
∈
is called the degree of the k-Mahler function F(z).
These functions were introduced by Mahler [18, 19, 20], who was interested in
thetranscendenceofseveralspecificMahlerfunctionsandtheirspecialvalues. The
classical example is the Fredholm number
2−2n
, the transcendence of which
n>0
follows from the transcendence of the assoPciated function A(z) = z2n that
n>0
satisfies the Mahler functional equation P
zA(z) (z+1)A(z2)+A(z4)=0.
−
The function A(z) is the canonical example of a function that has the unit circle
asa naturalboundary,andsoit istranscendental;indeed, this example isincluded
in Whittaker and Watson’s classic text, A Course of Modern Analysis [24, Sec-
tion 5501],which first appeared well-before the work of Mahler.
·
In a step towards classifying the diffeo-algebraic nature of Mahler functions,
B´ezivin [4] showed that a Mahler function, which satisfies a homogeneous linear
differential equation, is necessarily rational. Since algebraic functions satisfy such
differentialequations,hisresultshowsthatanirrationalMahlerfunctioncannotbe
algebraic. Thus in order to determine the transcendence of a Mahler function, one
need only show irrationality.
Until now, only ad hoc methods have been used to prove the transcendence of
variousMahlerfunctions. Inthisshortpaper,werectifythissituationbyproviding
two tests for transcendence of Mahler functions. Our first test is formulated by
associating a characteristic polynomial to a Mahler function. If this characteristic
Date:April17,2018.
2010 Mathematics Subject Classification. Primary11J91; Secondary39A06,30B30.
Keywords and phrases. Transcendence, Mahlerfunctions,radialasymptotics.
The research of J. P. Bell was supported by NSERC grant 31-611456 and the research of
M.CoonswassupportedbyARCgrantDE140100223.
1

| 2   |     |     |     | JASONP.BELLANDMICHAELCOONS |     |     |     |     |     |     |
| --- | --- | --- | --- | -------------------------- | --- | --- | --- | --- | --- | --- |
C),
polynomial has distinct nonzero roots (in then there is a root λ that is nat-
F
urally associated to F(z), which we call the eigenvalue of F(z). Our first test is
| stated | in  | Figure     | 1.  |      |     |               |     |           |            |     |
| ------ | --- | ---------- | --- | ---- | --- | ------------- | --- | --------- | ---------- | --- |
|        |     | Eigenvalue |     | test | for | transcendence |     | of Mahler | functions. |     |
|        | >2  |            | d>1 |      |     |               |     |           |            |     |
Let k and be integers and F(z) be a k-Mahler function converging
| inside | the | unit | disc satisfying |     |           |     |     |          |      |     |
| ------ | --- | ---- | --------------- | --- | --------- | --- | --- | -------- | ---- | --- |
|        |     |      |                 |     | (z)F(zk)+ |     |     | (z)F(zkd |      |     |
|        |     |      | a 0 (z)F(z)+a   |     | 1         |     | +a  | d        | )=0, |     |
···
C[z].
for polynomials a 0 (z),...,a d (z) Set a i :=a i (1) and form the polynomial
∈
|     |     |     | p   | (λ):=a | λd+a | λd−1+ |     | +a  | λ+a . |     |
| --- | --- | --- | --- | ------ | ---- | ----- | --- | --- | ----- | --- |
|     |     |     | F   |        | 0    | 1     |     | d−1 | d     |     |
···
If a a =0 and p (λ) has distinct roots, then the function F(z) is transcendental
|     | 0 d |     | F   |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
C(z 6
| over |     | ) provided |         |       |        |       |     |     |     |     |
| ---- | --- | ---------- | ------- | ----- | ------ | ----- | --- | --- | --- | --- |
|      |     | p(kn)=0    |         |       | Z      |       |     |     |     |     |
|      |     |            | for     | all n | or     |       |     |     |     |     |
|      | •   |            | 6       |       | ∈      |       |     |     |     |     |
|      |     | the eig    | envalue | λ =   | kn for | any n | Z.  |     |     |     |
F
|     | •     |     |      | 6    |          |                  | ∈   |     |     |     |
| --- | ----- | --- | ---- | ---- | -------- | ---------------- | --- | --- | --- | --- |
| If  | λ =kn | for | some | n Z, | the test | is inconclusive. |     |     |     |     |
F
∈
|     |     | Figure | 1.         |     |      |                   |     |     |                   |     |
| --- | --- | ------ | ---------- | --- | ---- | ----------------- | --- | --- | ----------------- | --- |
|     |     |        | Eigenvalue |     | test | for transcendence |     | of  | Mahler functions. |     |
Whileourfirsttestcanbecompletedquickly,itappliesonlytoMahlerfunctions
satisfying certain conditions, such as analyticity in the unit disc. Our second test
| is  | unconditional; |           | it is | stated | in Figure         | 2.  |     |           |            |     |
| --- | -------------- | --------- | ----- | ------ | ----------------- | --- | --- | --------- | ---------- | --- |
|     |                | Universal |       | test   | for transcendence |     |     | of Mahler | functions. |     |
Let k >2 and d>1 be integers and F(z) be a k-Mahler function satisfying
(z)F(zkd
|     |     |     | a (z)F(z)+a |     | (z)F(zk)+ |     | +a  |     | )=0, |     |
| --- | --- | --- | ----------- | --- | --------- | --- | --- | --- | ---- | --- |
|     |     |     | 0           |     | 1         |     |     | d   |      |     |
···
for polynomials a (z),...,a (z) C[z]. Set H :=max dega (z):i=0,...,d
|     |     |     | 0   |     | d   |     |     |     | i   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     |     | ∈   |     | {   |     | }   |
and
|      |     | κ:=     | H(k | 1)/(kd+1     |     | 2kd+1)      | +       | H/kd−1(k | 1) +1. |     |
| ---- | --- | ------- | --- | ------------ | --- | ----------- | ------- | -------- | ------ | --- |
|      |     |         | ⌊   | −            |     | −           | ⌋       | ⌊        | − ⌋    |     |
| Step | 1.  | Compute | the | coefficient, |     | f(i), of zi | of F(z) | for      |        |     |
+κ(kd+1
|      |     |        | i=0,1,...,κ+H |             |      |          |     | 1)/(k | 1). |     |
| ---- | --- | ------ | ------------- | ----------- | ---- | -------- | --- | ----- | --- | --- |
|      |     |        |               |             |      |          |     | −     | −   |     |
| Step | 2.  | Form   | the           |             |      |          |     |       |     |     |
|      |     |        |               | (1+κ)       | (1+H | +κ(kd+1  |     | 1)/(k | 1)) |     |
|      |     |        |               |             | ×    |          | −   |       | −   |     |
|      |     | matrix | M whose       | (i,j)-entry |      | if f(i+j |     | 2).   |     |     |
−
Step 3. Put this matrix in echelon form and verify whether it has full rank (i.e.,
|      |     | rank equal  | to           | 1+κ). |                    |                   |           |     |                   |     |
| ---- | --- | ----------- | ------------ | ----- | ------------------ | ----------------- | --------- | --- | ----------------- | --- |
| Step | 4.  | If it does, | then         | F(z)  | is transcendental; |                   | otherwise |     | it is rational.   |     |
|      |     | Figure      | 2. Universal |       | test               | for transcendence |           | of  | Mahler functions. |     |
Thispaper containsthreefurther sections. InSection2,we provethe validity of
our eigenvalue transcendence test via a result on the radial asymptotics of Mahler
functions, which itself is of independent interest. In Section 3, we focus on our

|     |     | TRANSCENDENCE |     | TESTS | FOR MAHLER |     | FUNCTIONS |     |     | 3   |
| --- | --- | ------------- | --- | ----- | ---------- | --- | --------- | --- | --- | --- |
universaltranscendencetest. Inthelastsection,welistafewexamplesandremarks
| about the | our two | tests. |     |     |     |     |     |     |     |     |
| --------- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Remark 1. Our transcendence tests should be compared with two earlier results
of Coons, [7, Theorem 2.2] and [8, Theorem 3.1], which established transcendence
| tests for | very specific |     | families | of Mahler     | functions | of  | degree | one and   | two. |     |
| --------- | ------------- | --- | -------- | ------------- | --------- | --- | ------ | --------- | ---- | --- |
|           | Eigenvalues   |     | and      | transcendence |           | of  | Mahler | functions |      |     |
2.
Suppose that F(z) is a k-Mahler function satisfying (1) that converges inside
the unit disc and for i = 0,...,d define a i := a i (1). Then the function f(x) :=
F(zkd ) = F(e−kdt), where z = e−t and t = k−x, satisfies the Poincar´e difference
equation
| +O(k−x)   |          |                |        | +O(k−x)    |     |         |         | +O(k−x) |         |         |
| --------- | -------- | -------------- | ------ | ---------- | --- | ------- | ------- | ------- | ------- | ------- |
| a         |          | f(x+d)+        | +      | a          |     | f(x+1)+ |         | a       |         | f(x)=0, |
| 0         |          |                | ···    | d−1        |     |         |         | d       |         |         |
| (cid:0)   | (cid:1)  |                |        | (cid:0)    |     | (cid:1) | (cid:0) |         | (cid:1) |         |
| which has | limiting | characteristic |        | polynomial |     |         |         |         |         |         |
| (2)       |          | p              | (λ):=a | λd+a λd−1+ |     | +a      | λ+a     | .       |         |         |
|           |          | F              |        | 0 1        |     |         | d−1     | d       |         |         |
···
If a 0 a d = 0 and λ 1 ,...,λ d are distinct, a direct application of a theorem of
6
Evgrafov [14] (see also [13] for background) gives the existence of an eigenvalue
| λ   | λ ,...,λ | such | that |     |     |     |     |     |     |     |
| --- | -------- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- |
| F   | 1        | d    |      |     |     |     |     |     |     |     |
| ∈{  |          | }    |      |     |     |     |     |     |     |     |
f(x)=C˜λx(1+o(1))
F
as x along x x (mod Z) for some C˜ = C˜(x ) = 0. Note that C˜(x) is
| →   | ∞   | ≡   | 0   |     |     |     | 0 6 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a 1-periodic real-analytic function in an interval x > σ because of the analytic
0
| dependence | of      | the solution | of   | the difference | equation |     | on the | initial | data. |     |
| ---------- | ------- | ------------ | ---- | -------------- | -------- | --- | ------ | ------- | ----- | --- |
| This       | implies | that as      | t 0+ |                |          |     |        |         |       |     |
→
Cˆ(t)
F(e−t)=
(1+o(1)),
tlog λF
k
and further
C(z)
|     |     |     | F(z)= |          |     | (1+o(1)), |     |     |     |     |
| --- | --- | --- | ----- | -------- | --- | --------- | --- | --- | --- | --- |
|     |     |     |       | (1 z)log | λF  |           |     |     |     |     |
k
−
as z 1−, where C(z) is real-analytic and satisfies C(z) = C(zk) for z (0,1).
| →   |     |     |     |     |     |     |     |     |     | ∈   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Here we have used log to denote the principal value of the base-k logarithm.
k
Inthenotationofthepreviousparagraph,wehaveprovedthefollowingtheorem.
Theorem 1. Let F(z) be a k-Mahler function satisfying (1) whose characteristic
polynomial p (λ) has distinct roots. Then thereis an eigenvalue λ with p (λ )=
|         | F       |      |     |     |     |     |     | F   |     | F F |
| ------- | ------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0, such | that as | z 1− |     |     |     |     |     |     |     |     |
→
C(z)
|     |     |     | F(z)= |       |     | (1+o(1)), |     |     |     |     |
| --- | --- | --- | ----- | ----- | --- | --------- | --- | --- | --- | --- |
|     |     |     |       | z)log | λF  |           |     |     |     |     |
|     |     |     |       | (1    | k   |           |     |     |     |     |
−
where denotes the principal value of the base-k logarithm and is a real-
| log | k   |     |     |     |     |     |     |     | C(z) |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- |
analytic nonzerooscillatory term, which on theinterval (0,1)is bounded away from
| 0 and | , and | satisfies | C(z)=C(zk). |     |     |     |     |     |     |     |
| ----- | ----- | --------- | ----------- | --- | --- | --- | --- | --- | --- | --- |
∞
Remark 2. Questions about the asymptotic behaviour of Mahler functions are
quiteclassical,andsomespecialcasesofTheorem1areknown. See,e.g.,Mahler[21],
deBruijn[9],Dumas[11],DumasandFlajolet[12],andmostrecentlyBrent,Coons,
| and Zudilin | [5]. |     |     |     |     |     |     |     |     |     |
| ----------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Our next result proves the validity of our eigenvalue transcendence test; it is a
| near-immediate |     | corollary | of Theorem | 1.  |     |     |     |     |     |     |
| -------------- | --- | --------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
Theorem2. LetF(z)beak-Mahlerfunctionconverginginsidetheunitdisc. Ifthe
eigenvalue λ exists and is not an integral power of k, then F(z) is transcendental
F
C(z).
over

4 JASONP.BELLANDMICHAELCOONS
Proof. WeuseB´ezivin’sresult(discussedintheIntroduction),sothatweonlyneed
prove the irrationality of F(z).
Tothisend, supposethatF(z)isak-Mahlerfunctionconverginginsidethe unit
disc, and that the eigenvalue λ exists and is not an integral power of k. Then
F
Theorem 1 implies that
0<liminf (1 z)βF(z)6limsup (1 z)βF(z)< ,
z→1− − z→1− − ∞
whereβ :=log λ isnotintegral. ThisimmediatelyimpliesthatF(z)isirrational,
k F
as a rational function can have only integral order zeros and poles, and cannot
exhibit strange oscillatory behaviour. (cid:3)
Theorem 1 asserts the existence of an eigenvalue associated to F(z), which we
call λ , and Theorem 2 uses the value of λ to give a transcendence result. Our
F F
next result of this section gives a way to calculate λ , so that one may apply the
F
above results to specific examples.
Proposition 1. Let F(z) be a k-Mahler function, converging inside the unit disc,
for which λ exists. Then
F
F(z)
lim =λ .
z→1− F(zk) F
Proof. This follows directly from Theorem 1. To see this, note that using the
identity
1 zk =(1 z)(1+z+ +zk−1)=(1 z)k(1+o(1)),
− − ··· −
valid as z 1−, applying Theorem 1 to F(zk) gives
→
C(zk) 1 C(z)
F(zk)= (1+o(1))= (1+o(1)).
(1 zk)log k λF klog k λF · (1 z)log k λF
− −
Thus
F(z)
F(zk) =klog k λF(1+o(1))=λ F (1+o(1)),
which is the desired result. (cid:3)
This proposition gives the following corollary.
Corollary 1. Let F(z) R[[z]] be a k-Mahler function, converging inside the unit
disc, for which λ exists ∈ . Then λ R.
F F
∈
Corollary1 should be compared to Perron’sTheorem and the Perron-Frobenius
Theoremregardingthespectralradiusofarealmatrixwithpositiveornonnegative
entries; see [15, 16, 17, 22, 23].
3. Universal test for transcendence of Mahler functions
As recalled in the Introduction, a result of B´ezivin [4] allows one to determine
transcendence of a Mahler function by proving only irrationality. So let’s suppose
that we have a rational solution to (1). What can we say then? Our first result of
this section gives bounds on the degrees of the numerator and the denominator of
a rational Mahler function.
Proposition 2. Let F(z)=P(z)/Q(z) be a rational k-Mahler function satisfying
(1) with gcd(P(z),Q(z))=1 and set H :=max dega (z):i=0,...,d . Then
i
{ }
degQ(z)6 H(k 1)/(kd+1 2kd+1) ,
⌊ − − ⌋
and
degP(z)6degQ(z)+ H/kd−1(k 1) .
⌊ − ⌋

|     |     | TRANSCENDENCE |     |     | TESTS | FOR MAHLER |     | FUNCTIONS | 5   |
| --- | --- | ------------- | --- | --- | ----- | ---------- | --- | --------- | --- |
Proof. Write F(z) = P(z)/Q(z) with gcd(P(z),Q(z)) = 1. Since F(z) is a power
| series, | Q(0)=0. | Then | we  | have |     |     |     |     |     |
| ------- | ------- | ---- | --- | ---- | --- | --- | --- | --- | --- |
6
d
|     |     |     |     |     | (z)P(zki | )/Q(zki |      |     |     |
| --- | --- | --- | --- | --- | -------- | ------- | ---- | --- | --- |
|     |     |     |     |     | a i      |         | )=0. |     |     |
Xi=0
| In particular, |     | if we | multiply | both | sides | by  |     |     |     |
| -------------- | --- | ----- | -------- | ---- | ----- | --- | --- | --- | --- |
d−1
Q(zkj
|     |     |     |     |     | R(z):= |     | ),  |     |     |
| --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
jY=0
we see that Q(zkd ) must divide a (z)P(zkd )R(z). Since gcd(P(z),Q(z)) = 1, we
d
Q(zkd
then have that ) divides a (z)R(z). Let D denote the degree of Q(z). Then
d
| considering |     | degrees,  | we have |               |     |        |     |         |     |
| ----------- | --- | --------- | ------- | ------------- | --- | ------ | --- | ------- | --- |
|             |     | kdD 6dega |         | (z)+degR(z)6H |     |        |     | +kd−1D. |     |
|             |     |           | d       |               |     | +D+kD+ |     |         |     |
···
| In other | words, | (kd  | kd−1  |       | 1)D  | 6H. Since |         |           |     |
| -------- | ------ | ---- | ----- | ----- | ---- | --------- | ------- | --------- | --- |
|          |        |      | −     | −···− |      |           |         |           |     |
|          | kd     | kd−1 |       | 1=kd  | (kd  |           | 1)>kd(k |           |     |
|          |        |      |       |       |      | 1)/(k     |         | 2)/(k 1), |     |
|          |        | −    | −···− |       | −    | −         | −       | − −       |     |
| if k >2, | we     | have |       |       |      |           |         |           |     |
|          |        |      |       |       | 6H(k | 1)/kd(k   |         |           |     |
|          |        |      |       | D     |      |           | 2).     |           |     |
|          |        |      |       |       |      | −         | −       |           |     |
6H.
| If k =2, | then                 | all | we get     | is D | In  | any case, | setting |     |     |
| -------- | -------------------- | --- | ---------- | ---- | --- | --------- | ------- | --- | --- |
|          |                      |     |            |      |     | 1)/(kd+1  | 2kd+1)  |     |     |
|          |                      |     | A(H,k,d):= |      | H(k |           |         | ,   |     |
|          |                      |     |            |      | ⌊   | −         | −       | ⌋   |     |
| we have  | D =degQ(z)6A(H,k,d). |     |            |      |     |           |         |     |     |
Similarly, we can bound the degree of P(z), but this is slightly more subtle.
Suppose that F(z) = P(z)/Q(z) has a pole at z = of order M > 0 with
| Mkd−1+H |     | <Mkd. |       |      |           |         |      | ∞   |     |
| ------- | --- | ----- | ----- | ---- | --------- | ------- | ---- | --- | --- |
|         |     |       | Since | F(z) | satisfies | (1), we | have |     |     |
d−1
|     |     |     |     | F(zkd |         |     | (z)F(zki |     |     |
| --- | --- | --- | --- | ----- | ------- | --- | -------- | --- | --- |
| (3) |     |     |     |       | )a (z)= | a   |          | ).  |     |
|     |     |     |     |       | d       | −   | i        |     |     |
Xi=0
Now, the right-hand side of (3) has a pole at z = of order at most kd−1M +H
∞ kdM.
and the left-hand side of (3) has a pole at z = of order at least Since
∞
the equality (3) must hold, we conclude that Mkd−1 +H > Mkd and so M 6
H/(kd kd−1).
|     |     | In  | other | words, |     |     |     |     |     |
| --- | --- | --- | ----- | ------ | --- | --- | --- | --- | --- |
−
|     |     |     | degP(z)6degQ(z)+H/kd−1(k |     |     |     |     | 1). | (cid:3) |
| --- | --- | --- | ------------------------ | --- | --- | --- | --- | --- | ------- |
−
While we can bound the degrees of the numerator and the denominator of a
rationalMahler function, unfortunately, deciding whether a generalpower series is
a rational function is still not effectively determinable. After all, one can imagine
that the function is very close to some rational function and one must go very far
out when looking at its coefficients to see that it is irrational. Fortunately, as we
now show, deciding whether a Mahler function is a rational function is effective.
Lemma1. LetF(z)beaMahler functionsatisfying (1). IfP(z)/Q(z)isarational
function with Q(0) = 0 and the degrees of P(z) and Q(z) are strictly less than
6
some positive integer κ, then F(z) P(z)/Q(z) is either identically zero or it has
|           |             |     | zi  |          | − i6H |     | kd+1/(k |     |     |
| --------- | ----------- | --- | --- | -------- | ----- | --- | ------- | --- | --- |
| a nonzero | coefficient |     | of  | for some |       | +κ  |         | 1). |     |
|           |             |     |     |          |       |     | ·       | −   |     |
Proof. Suppose not. Then F(z) P(z)/Q(z) = zMT(z) for some nonzero power
|     |     |     |     |     | −   |     |     | kd+1/(k |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- |
series T(z) with T(0) nonzero and some M >H +κ 1). Then we have
|     |     |     |          |     |         |      | ·       | −     |     |
| --- | --- | --- | -------- | --- | ------- | ---- | ------- | ----- | --- |
|     |     |     | d        |     |         | d    |         |       |     |
|     |     |     | (z)P(zki |     | )/Q(zki |      | (z)zMki | T(zki |     |
| (4) |     |     | a        |     |         | )=   | a       | ).    |     |
|     |     |     | i        |     |         |      | i       |       |     |
|     |     |     | Xi=0     |     |         | Xi=0 |         |       |     |

| 6   |     |     | JASONP.BELLANDMICHAELCOONS |     |     |     |     |     |     |
| --- | --- | --- | -------------------------- | --- | --- | --- | --- | --- | --- |
Notice the right-hand side of (4) has a zero of at least order M at z = 0. On
the other hand, we can write the left-hand side of (4) as a rational function with
Q(zkd
| denominator | Q(z)Q(zk) |     |     | ) and | numerator |     |     |     |     |
| ----------- | --------- | --- | --- | ----- | --------- | --- | --- | --- | --- |
···
d
|     |     |     |     | a   | (z)P(zki | )R (z), |     |     |     |
| --- | --- | --- | --- | --- | -------- | ------- | --- | --- | --- |
|     |     |     |     | i   |          | i       |     |     |     |
Xi=0
Q(zkj
whereR (z):= ). Thus the numeratorofthe left-handside of (4) when
|     | i   | j6=i |     |     |     |     |     |     |     |
| --- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
writteninlowestQtermshasdegreeatmostH+κ(kd+
|     |     |     |     |     |     |     | +k+1). | Butthiscanoccur |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | --------------- | --- |
···
onlyiftheleft-handsideof (4)isidenticallyzerosinceM >H+κ(kd+1 1)/(k 1),
|     |     |     |     |     |     |     |     | −   | − (cid:3) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- |
a contradiction.
We can now show that our universal transcendence test (see Figure 2 in the
| Introduction) | is        | valid. |                   |     |     |        |            |            |     |
| ------------- | --------- | ------ | ----------------- | --- | --- | ------ | ---------- | ---------- | --- |
| Proof of      | Universal | test   | for transcendence |     | of  | Mahler | functions. | M          |     |
|               |           |        |                   |     |     |        |            | Let be the | ma- |
trix formed in Step 2 of our universal transcendence test described in Figure 2.
Suppose that M does not have full rank. Then there is a nonzero row vector
| q:=[q 0 | ,q 1 ,...,q | κ ] such | that | q M=0. | In  | other words, |     |     |     |
| ------- | ----------- | -------- | ---- | ------ | --- | ------------ | --- | --- | --- |
·
|     |     |     | (q  | +q  | z+  | +q zκ)F(z) |     |     |     |
| --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- |
|     |     |     | κ   | κ−1 | ··· | 0          |     |     |     |
has the property that 0 is the coefficient of zi for i = κ,...,κ+H +κ(kd+1
−
1)/(k 1); that is, there is a polynomial P(z) of degree less than κ such that
−
|     |     |     | (q +q | z+  | +q  | zκ)F(z) | P(z) |     |     |
| --- | --- | --- | ----- | --- | --- | ------- | ---- | --- | --- |
|     |     |     | κ     | κ−1 |     | 0       |      |     |     |
|     |     |     |       |     | ··· |         | −    |     |     |
has a zero of order at least κ+H +κ(kd+1 1)/(k 1) at z = 0. Then P(z)
|     |     |     |     |     |     | −   | −   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
must have an order of zero at z =0 that is at least as great as the order of zero of
Q(z):=q +q z+ +q zκatz =0. ThismeansthatP(z)/Q(z)canbereduced
|     | κ κ−1 |     | 0   |     |     |     |     |     |     |
| --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
···
to be written as a ratio of polynomials of degree less than κ with the denominator
being nonzero at z = 0 and such that F(z) P(z)/Q(z) has a zero at z = 0 of
−
orderatleastH+κ(kd+1 1)/(k 1). Lemma 1givesthenthatF(z) P(z)/Q(z)
|                |      |     | −     | −       |           |     |     | −   |     |
| -------------- | ---- | --- | ----- | ------- | --------- | --- | --- | --- | --- |
| is identically | zero | and | hence | F(z) is | rational. |     |     |     |     |
Conversely,if F(z)is rational,then we write F(z)=P(z)/Q(z)with the degree
of P(z) and Q(z) less than κ and use Q(z) to provide a nonzero row vector q as
| above with | q   | M=0. |     |     |     |     |     |     | (cid:3) |
| ---------- | --- | ---- | --- | --- | --- | --- | --- | --- | ------- |
·
|     |     |     | 4. Some | examples |     | and remarks |     |     |     |
| --- | --- | --- | ------- | -------- | --- | ----------- | --- | --- | --- |
Beforegivingsomeexamplesusingbothourtests,weconsiderthecomplexityof
ouruniversaltranscendencetest. Noticethefunctionalequation(1)forF(z)allows
onetocomputethecoefficientsofF(z)uptozn
|     |     |     |     |     |     | inO(n)steps. | Rowreductionofan |     |     |
| --- | --- | --- | --- | --- | --- | ------------ | ---------------- | --- | --- |
m n matrix can certainly be done in O(mn2) steps, so in principle our universal
| ×             |     |          |         | O(κ3k2d) |     | O(H3k2d) |             |       |       |
| ------------- | --- | -------- | ------- | -------- | --- | -------- | ----------- | ----- | ----- |
| transcendence |     | test can | be done | in       |     | =        | operations, | where | κ and |
H are as defined in Figure 2. Of course, for small Mahler degrees, our eigenvalue
test (when applicable) can be very fast, and sometimes even done by inspection
(e.g., when F(z) is a degree-2 Mahler function using the quadratic formula).
To begin our examples, we note that our eigenvalue transcendence test (via
Theorem 2) implies the following general result for degree-1 Mahler functions.
Corollary 2. Let k >2 be a positive integer and r(z) C(z) be convergent inside
theunitdiscwithr(1)definedandnotequaltokn forso ∈ men Z. Thentheinfinite
∈
product
r(zkn
|     |     |     |     | F(z):= |     | )   |     |     |     |
| --- | --- | --- | --- | ------ | --- | --- | --- | --- | --- |
nY>0
C(z).
| is transcendental |     | over |     |     |     |     |     |     |     |
| ----------------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |

|     |     | TRANSCENDENCE |     | TESTS | FOR | MAHLER | FUNCTIONS |     | 7   |
| --- | --- | ------------- | --- | ----- | --- | ------ | --------- | --- | --- |
Setting r(z) = (1+z +z2)/z, Corollary 2 provides a new proof of the tran-
scendence of the generating function of the Stern sequence, which was first proved
in [6].
We proceed with some examples of degree-2 and degree-3 Mahler functions.
Example 1. The canonical examples of degree-2 Mahler functions are the pair
F(z) and G(z) defined by Dilcher and Stolarsky [10]. That is, let F(z) and G(z)
be the two 2-Mahler functions of degree 2 with coefficients in 0,1 for which
|     |     |     |     |     |     |     |     | { } |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(1+z+z2)F(z4)+z4F(z16)=0,
F(z)
−
and
(1+z+z2)G(z4)+G(z16)=0.
zG(z)
−
Using our eigenvalue transcendence test, we note that in both cases the character-
istic polynomial is p (λ) = p (λ) = λ2 3λ+1, which has roots (3 √5)/3. As
|     |     | F   |     | G   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     |     |     | −   |     |     | ±   |     |
neither ofthese rootsis a powerof2,both F(z)andG(z)aretranscendental. This
result was previous proved by us [6] and independently by Adamczewski [1].
Repeating using our universaltranscendence test for F(z) as defined in the pre-
| vious paragraph,we |     | have | k =4, | d=2,  | and    | H =4. | We get |     |     |
| ------------------ | --- | ---- | ----- | ----- | ------ | ----- | ------ | --- | --- |
|                    |     |      | κ=    | 12/33 | + 4/12 | +1=1. |        |     |     |
|                    |     |      |       | ⌊     | ⌋ ⌊    | ⌋     |        |     |     |
Mandsee
| Thus wemustcheck |     | the | rankofthe |     | 2 26matrix |     |     | whether ornotithas |     |
| ---------------- | --- | --- | --------- | --- | ---------- | --- | --- | ------------------ | --- |
×
| rank 2. Computing |     | just | first | three columns |     | we see | that     |     |     |
| ----------------- | --- | ---- | ----- | ------------- | --- | ------ | -------- | --- | --- |
|                   |     |      |       |               | 1 1 | 1      |          |     |     |
|                   |     |      |       | M=            |     | ···    | ,        |     |     |
|                   |     |      |       | (cid:20)      | 1 1 | 0      | (cid:21) |     |     |
···
and so M has full rank and thus F(z) is transcendental. Our universal transcen-
| dence test | for the | function | G(z) | is done | similarly. |     |     |     |     |
| ---------- | ------- | -------- | ---- | ------- | ---------- | --- | --- | --- | --- |
We provide two more results of degree-2 Mahler functions that are of interest
to communities in theoretical computer science and combinatorics on words. Both
examples contain 2-automatic sequences whose generating functions are 2-Mahler
functions. Inboth cases,transcendence is known, andcan be deduced fromresults
of Adamczewski and Bugeaud [2], Adamczewski and Rivoal [3], or even from more
na¨ıve approaches.
Example 2. TheRudin-Shapiro sequenceisgivenbytherecurrencesr =1,r =
|        |       |       |      |      |       |          |     | 0              | 2n  |
| ------ | ----- | ----- | ---- | ---- | ----- | -------- | --- | -------------- | --- |
| r , r  | = r , | and r | =    | r    | . The | sequence | r   | is 2-automatic | and |
| n 4n+1 | n     |       | 4n+3 | 2n+1 |       |          | n   | n>0            |     |
|        |       |       |      | −    |       |          | {   | }              |     |
as a consequence of the above relations,its generating function R(z)= r zn
n>0 n
| satisfies the | 2-Mahler | equation |     |     |     |     |     |     |     |
| ------------- | -------- | -------- | --- | --- | --- | --- | --- | --- | --- |
P
|     |     |     | R(z) | (1 z)R(z2) |     | 2zR(z4)=0. |     |     |     |
| --- | --- | --- | ---- | ---------- | --- | ---------- | --- | --- | --- |
|     |     |     | −    | −          |     | −          |     |     |     |
The function R(z) has the characteristic polynomial p (λ) = λ2 2. Since the
|     |     |     |     |     |     |     | R   | −   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
values of r are 1, we have that the root corresponding to R(z) is λ = √2,
|     | n   |     |     |     |     |     |     | R   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
±
which is not a power of 2. Transcendence of R(z) now follows from Theorem 2.
To apply our universal transcendence test, we see k = 2, d = 2, H = 1, and we
get κ=2. Thus we look atthe associated3 16 matrix and determine whether or
×
| not it has | rank | 3. Looking | at  | the first | 3 columns, |     | we have |     |     |
| ---------- | ---- | ---------- | --- | --------- | ---------- | --- | ------- | --- | --- |
|            |      |            |     | 1         | 1          | 1   |         |     |     |
···
|     |     |     | M= | 1   | 1   | 1   | ,  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
− ···
|           |           |     |       | 1                  | 1   | 1   |          |     |     |
| --------- | --------- | --- | ----- | ------------------ | --- | --- | -------- | --- | --- |
|           |           |     |       |                   | −   |     | ···     |     |     |
| which has | full rank | and | so we | have transcendence |     |     | of R(z). |     |     |

| 8   |     |     | JASONP.BELLANDMICHAELCOONS |     |     |     |     |     |
| --- | --- | --- | -------------------------- | --- | --- | --- | --- | --- |
Example 3. The Baum-Sweet sequence is given by the recurrences b = 1, b =
|      |         |      |          |          |     |         |             | 0 4n   |
| ---- | ------- | ---- | -------- | -------- | --- | ------- | ----------- | ------ |
| b =  | b , and | b    | = 0. The | sequence | b   | is also | 2-automatic | and as |
| 2n+1 | n       | 4n+2 |          |          | n   | n>0     |             |        |
|      |         |      |          |          | { } |         |             | zn     |
a consequence of the above relations, its generating function B(z) = b n
n>0
| satisfies | the 2-Mahler |     | equation |        |          |     |     | P   |
| --------- | ------------ | --- | -------- | ------ | -------- | --- | --- | --- |
|           |              |     | B(z)     | zB(z2) | B(z4)=0. |     |     |     |
|           |              |     |          | −      | −        |     |     |     |
The function B(z) has the characteristicpolynomial p (λ)=λ2 λ 1. Since the
B
|     |     |     |     |     | (1+√5)/2. |     | −   | −   |
| --- | --- | --- | --- | --- | --------- | --- | --- | --- |
values of b n are 0 or 1, we have that λ B = Theorem 2 implies that
B(z) is transcendental.
Our universal transcendence test is completed similar to the Rudin-Shapiro ex-
| ample; | we leave | it for | the interested | reader. |     |     |     |     |
| ------ | -------- | ------ | -------------- | ------- | --- | --- | --- | --- |
The following is an example concerning a Mahler function of degree 3. This
example seems to be the first transcendence result in the literature for a Mahler
| function                                  | of degree | larger    | than 2.       |              |     |          |                |             |
| ----------------------------------------- | --------- | --------- | ------------- | ------------ | --- | -------- | -------------- | ----------- |
| Example                                   | 4.        |           |               |              |     |          |                |             |
|                                           |           | Consider  | the following | example      | of  | Dumas    | [11, Example   | 64] of a 2- |
| Mahler                                    | function  | of degree | 3; that       | is, consider | the | function | H(z) beginning |             |
| H(z)=z+z2+2z3+z4+5z5+2z6+7z7+z8+9z9+5z10+ |           |           |               |              |     |          |                | ,           |
···
which satisfies
| z3H(z)+z2(2z4 |     |     | 2z2 2)H(z2) |     |     |     |     |     |
| ------------- | --- | --- | ----------- | --- | --- | --- | --- | --- |
z
|     |     | −   | − −         |     |           |         |                 |     |
| --- | --- | --- | ----------- | --- | --------- | ------- | --------------- | --- |
|     |     |     | (4z8+5z6+z4 |     | 2z2       | 1)H(z4) |                 |     |
|     |     |     | −           |     | − −       |         |                 |     |
|     |     |     |             |     | +(4z8+2z4 |         | 1 6z12)H(z8)=0. |     |
− −
The function H(z) has the characteristic polynomial p (λ) = λ3 3λ2 7λ 1,
H
|     |     |     |     |     |     |     | −   | − − |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
which has distinct roots. Moreover, we see that λ H 4.577089445,which is not a
≈
| power of | 2, and | so H(z) | is transcendental. |     |     |     |     |     |
| -------- | ------ | ------- | ------------------ | --- | --- | --- | --- | --- |
To apply our universal transcendence test here one has H = 12, k = 2, d = 3,
andso since κ=15one needs to compute a 16 253matrix. While, as before,one
×
could probably get by with many fewer columns, our eigenvalue test works much
| faster in | this case. |     |     |     |     |     |     |     |
| --------- | ---------- | --- | --- | --- | --- | --- | --- | --- |
We end our paper with the canonical example of a degree-1 Mahler function,
and a function for which our eigenvalue transcendence test is not applicable.
Example 5. The Thue-Morse sequence t(n) is given by t(n) = ( 1)s2(n),
n>0
|     |     |     |     |     | { } |     |     | −   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
where s 2 (n) is the number of ones in the binary expansion of n. The generating
| function | T(z)= |     | t(n)zn satisfies |     |     |     |     |     |
| -------- | ----- | --- | ---------------- | --- | --- | --- | --- | --- |
n>0
P
|     |     |     | T(z) | (1  | z)T(z2)=0. |     |     |     |
| --- | --- | --- | ---- | --- | ---------- | --- | --- | --- |
|     |     |     |      | − − |            |     |     |     |
Here p (z) = λ+0, so since a = 0, our eigenvalue transcendence test cannot be
| T   |     |     | 1   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
applied.
To apply our universal test, we note that d = 1, k = 2, and H = 1. So κ = 2,
| and we | compute | the | rank of the | 3 9 matrix |     |     |     |     |
| ------ | ------- | --- | ----------- | ---------- | --- | --- | --- | --- |
×
|     |     |     | 1 1 | 1 1 | 1 1 | 1   | 1 1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | − − |     | −   | −   |     |     |
|     | M= |     | 1 1 | 1 1 | 1 1 | 1   | 1 1 | .  |
|     |     |     | −   |     | − − |     | −   |     |
|     |     |     | 1 1 | 1 1 | 1 1 | 1   | 1 1 |     |
|     |     |    | −   | −   | −   |     | −   |    |
Here one need only consider columns 2 through 4 to see that M has full rank, and
| indeed | T(z) is | transcendental. |     |     |     |     |     |     |
| ------ | ------- | --------------- | --- | --- | --- | --- | --- | --- |

|     | TRANSCENDENCE |     | TESTS | FOR MAHLER | FUNCTIONS |     | 9   |
| --- | ------------- | --- | ----- | ---------- | --------- | --- | --- |
References
1. Boris Adamczewski, Non-converging continued fractions related to the Stern diatomic se-
| quence,ActaArith.142(2010), |     |     | no.1,67–78. | MR2601050(2011e:11123) |     |     |     |
| --------------------------- | --- | --- | ----------- | ---------------------- | --- | --- | --- |
2. Boris Adamczewski and Yann Bugeaud, On the complexity of algebraic numbers. I. Ex-
pansions in integer bases, Ann. of Math. (2) 165 (2007), no. 2, 547–565. MR 2299740
(2008a:11130)
3. Boris Adamczewski and Tanguy Rivoal, Irrationality measures for some automatic real
numbers, Math. Proc. Cambridge Philos. Soc. 147 (2009), no. 3, 659–678. MR 2557148
(2010i:11110)
4. Jean-Paul B´ezivin, Sur une classe d’´equations fonctionnelles non lin´eaires, Funkcial. Ekvac.
| 37(1994), | no.2,263–271. |     | MR1299865 (96a:39021) |     |     |     |     |
| --------- | ------------- | --- | --------------------- | --- | --- | --- | --- |
5. Richard P. Brent, Michael Coons, and Wadim Zudilin, Algebraic independence of mahler
| functions | via radial | asymptotics,Int.Math.Res.Not.IMRN,33pages,toappear. |     |     |     |     |     |
| --------- | ---------- | --------------------------------------------------- | --- | --- | --- | --- | --- |
6. MichaelCoons,ThetranscendenceofseriesrelatedtoStern’sdiatomicsequence,Int.J.Num-
| berTheory6(2010), |     | no.1,211–217. | MR2641723 | (2011i:11015) |     |     |     |
| ----------------- | --- | ------------- | --------- | ------------- | --- | --- | --- |
7. , Extension of some theorems of W. Schwarz, Canad. Math. Bull. 55 (2012), no. 1,
| 60–66. MR2932984 |     |     |     |     |     |     |     |
| ---------------- | --- | --- | --- | --- | --- | --- | --- |
8. , Transcendental solutions of a class of minimal functional equations, Canad. Math.
| Bull.56(2013), |     | no.2,283–291. | MR3043056 |     |     |     |     |
| -------------- | --- | ------------- | --------- | --- | --- | --- | --- |
9. N. G. de Bruijn, On Mahler’s partition problem, Nederl. Akad. Wetensch., Proc. 51 (1948),
| 659–669 | =Indagationes | Math.10,210–220(1948). |     | MR0025502 |     | (10,16d) |     |
| ------- | ------------- | ---------------------- | --- | --------- | --- | -------- | --- |
10. Karl Dilcher and Kenneth B. Stolarsky, Stern polynomials and double-limit continued frac-
| tions,ActaArith.140(2009), |     |     | no.2,119–134. | MR2558448(2010j:11020) |     |     |     |
| -------------------------- | --- | --- | ------------- | ---------------------- | --- | --- | --- |
11. Philippe Dumas, R´ecurrences mahl´eriennes, suites automatiques, ´etudes asymptotiques, In-
stitut National de Recherche en Informatique et en Automatique (INRIA), Rocquencourt,
| 1993, Th`ese,Universit´edeBordeauxI,Talence, |     |     |     | 1993. | MR1346304(96g:11021) |     |     |
| -------------------------------------------- | --- | --- | --- | ----- | -------------------- | --- | --- |
12. Philippe Dumas and Philippe Flajolet, Asymptotique des r´ecurrences mahl´eriennes: le cas
cyclotomique,J.Th´eor.NombresBordeaux8(1996), no.1,1–30. MR1399944(97f:39029)
13. M.A.Evgrafov,A new proof of Perron’s theorem,IzvestiyaAkad.NaukSSSR.Ser.Mat.17
| (1953), | 77–82. MR0058109(15,323d) |     |     |     |     |     |     |
| ------- | ------------------------- | --- | --- | --- | --- | --- | --- |
14. , The asymptotic behaviour of a solution of difference equations, Dokl. Akad. Nauk
| SSSR121(1958), |     | 26–29. | MR0106369(21#5102) |     |     |     |     |
| -------------- | --- | ------ | ------------------ | --- | --- | --- | --- |
15. G. Frobenius, U¨ber Matrizen aus positiven Elementen, S.-B. Preuss. Akad. Wiss. (Berlin)
| (1908), | 471–476. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
16. ,U¨berMatrizenauspositivenElementen,II,S.-B.Preuss.Akad.Wiss.(Berlin)(1909),
514–518.
17. , U¨ber Matrizen aus nicht negativen Elementen, S.-B. Preuss. Akad. Wiss. (Berlin)
| (1912), | 456–477. |     |     |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- | --- | --- |
18. Kurt Mahler, Arithmetische Eigenschaften der L¨osungen einer Klasse von Funktionalgle-
| ichungen,Math.Ann.101(1929), |     |     | no.1,342–366. |     |     |     |     |
| ---------------------------- | --- | --- | ------------- | --- | --- | --- | --- |
19. ,ArithmetischeEigenschafteneinerKlassetranszendental-transzendenterFunktionen,
| Math.Z.32(1930), |     | no.1,545–585. |     |     |     |     |     |
| ---------------- | --- | ------------- | --- | --- | --- | --- | --- |
20. , Uber das Verschwinden von Potenzreihen mehrerer Vera¨nderlichen in speziellen
| Punktfolgen,Math.Ann.103(1930), |     |     | no.1,573–587. |     |     |     |     |
| ------------------------------- | --- | --- | ------------- | --- | --- | --- | --- |
21. , On a special functional equation, J. London Math. Soc. 15 (1940), 115–123.
| MR0002921 | (2,133e) |     |     |     |     |     |     |
| --------- | -------- | --- | --- | --- | --- | --- | --- |
22. O.Perron,Grundlagenfu¨reineTheoriedesJacobischenKettenbruchalgorithmus,Math.Ann.
| 64(1907), | 1–76.   |                                 |     |     |          |     |     |
| --------- | ------- | ------------------------------- | --- | --- | -------- | --- | --- |
| 23. ,Zur  | Theorie | der Matrices,Math.Ann.64(1907), |     |     | 248–263. |     |     |
24. E. T. Whittaker and G. N.Watson, A course of modern analysis, CambridgeMathematical
Library,CambridgeUniversityPress,Cambridge,1996,Anintroductiontothegeneraltheory
ofinfiniteprocessesandofanalyticfunctions;withanaccountoftheprincipaltranscendental
| functions,Reprintofthefourth(1927)edition. |                     |                        |     | MR1424469(97k:01072) |           |                  |     |
| ------------------------------------------ | ------------------- | ---------------------- | --- | -------------------- | --------- | ---------------- | --- |
| DepartmentofPure                           |                     | Mathematics,University |     | of                   | Waterloo, | Waterloo, Canada |     |
| E-mail address:                            | jpbell@uwaterloo.ca |                        |     |                      |           |                  |     |
SchoolofMath.andPhys.Sciences,UniversityofNewcastle,Callaghan,Australia
| E-mail address: | Michael.Coons@newcastle.edu.au |     |     |     |     |     |     |
| --------------- | ------------------------------ | --- | --- | --- | --- | --- | --- |