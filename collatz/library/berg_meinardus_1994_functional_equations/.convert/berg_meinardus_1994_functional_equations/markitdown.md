| Results in     | Mathematics |     |             |     |           | 0378-6218/94/020001-12$1.50+0.20/0 |                    |         |       |
| -------------- | ----------- | --- | ----------- | --- | --------- | ---------------------------------- | ------------------ | ------- | ----- |
| Vol. 25 (1994) |             |     |             |     |           |                                    | (c) 1994Birkhauser | Verlag, | Basel |
|                |             |     | FUNCTIONAL  |     | EQUATIONS |                                    |                    |         |       |
|                | CONNECTED   |     | WITH        |     | THE       | COLLATZ                            | PROBLEM            |         |       |
|                |             |     | Lothar Berg | and | Gunter    |                                    | Meinardus          |         |       |
| Abstract.      |             |     |             |     |           | 3n+1problem,                       |                    |         |       |
In this paper, some aspects ofthe famous due to L. Collatz, are stu
died. Introducing generatingfunctions for the iterated mappings, wederive certain linear recursion
formulae and investigate their properties. Forthe stillunproved conjecture ofL. Collatz we state
two equivalent analytic versions, concerning the rational character ofsome generatingfunctions,
| and the set   | ofsolutions     | of  | a linear functional |     | equation, | respectively. |     |     |     |
| ------------- | --------------- | --- | ------------------- | --- | --------- | ------------- | --- | --- | --- |
| Math. Subject | Classification: |     | llB37,39B32         |     |           |               |     |     |     |
Keywords: 3n + 1problem, Collatz Conjecture, generating functions
1 Preliminaries
| The mapping | T : N-t | N,  | defined, for | n E | N,by |     |     |     |     |
| ----------- | ------- | --- | ------------ | --- | ---- | --- | --- | --- | --- |
In
|     |     |     |     |     | for | n == 0 | mod 2 |     |     |
| --- | --- | --- | --- | --- | --- | ------ | ----- | --- | --- |
T(n) =
2 +
|     |     |     | { 3 | n 1 | for | n == 1 | mod 2 |     |     |
| --- | --- | --- | --- | --- | --- | ------ | ----- | --- | --- |
was introduced by L. Collatz and named after him, for the history d. J. C. Lagarias [7].
+
Since,for odd n, the expression3n 1isalways even, wewillconsider a modified mapping
t, which is under all aspects equivalent to the Collatz mapping T. Most investigations are
a bit easier to work out on t than on T, however. In addition, we continue t to the set of
| integers | Z, i.e. the | mapping | t :Z | Z isdefined, |     | for nEZ, | by  |     |     |
| -------- | ----------- | ------- | ---- | ------------ | --- | -------- | --- | --- | --- |
-t
In
|     |     |     |        |     | for | n == | 0 mod 2 |     |     |
| --- | --- | --- | ------ | --- | --- | ---- | ------- | --- | --- |
|     |     |     | ~(3n   |     |     |      |         |     | (1) |
|     |     |     | t(n) = | +   | 1)  |      |         |     |     |
|     |     |     | {      |     | for | n == | 1 mod 2 |     |     |
or by
1
|              |        |         | t(n) =4     | {4n+ | (-It(2n     |       | +     |     | (2) |
| ------------ | ------ | ------- | ----------- | ---- | ----------- | ----- | ----- | --- | --- |
|              |        |         |             |      | 1-          |       | I)}   |     |     |
| The iterates | ofthis | mapping | are defined |      | recursively | by    |       |     |     |
|              |        |         | to(n)=      | n,   | tm(n)=      | t(tm_ |       |     |     |
|              |        |         |             |      |             |       | 1(n)) |     | (3) |
for m :::: 1. Already as a student about 1930,L. Collatz [3] has stated the
Conjecture 1. For every numbern E N there exists a numberm(n) with the property
(4)

2
Bergand Meinardus
+
This conjecture, usually called the 3n 1 Conjecture, has now been verified up to
| =   | 1013 |     |     |     |     |     |     |
| --- | ---- | --- | --- | --- | --- | --- | --- |
n 5.6 x , d. G.Leavens and M. Vermeulen [8], but a general proof of it is still
open. However, there exists a series of papers dealing with the Collatz problem and its
generalizations, where the problem is attacked by combinatorical, number theoretical, and
also by stochastical methods in connection with Diophantine equations and ergodic theory,
d. e.g, R. Terras [11],R. E. Crandall [4] and K. R. Matthews [9]. In the following we use
analytical methods by consideringgeneratingfunctions and functional equations. The basic
ideas and equivalent versions ofthe main results with T instead of t are already contained
| in the preprint | G.  | Meinardus | [10]. |     |     |     |     |
| --------------- | --- | --------- | ----- | --- | --- | --- | --- |
The mapping t possesses the only fixed points 0 and -1 in Z. Furthermore, there exist
| the three | cycles |     |     |     |     |     |     |
| --------- | ------ | --- | --- | --- | --- | --- | --- |
1,2,1,
-5,-7,-10,-5,
-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34,-17
of period 2,3 and 11,respectively. Ageneralization of Conjecture 1is that the iterates (3)
ofthe positiveintegers alwaysenterinto thefirst cycle,and ofthe negativeintegers into -1
or into one ofthe last two cycles,d. C. Bohm and G. Sontacchi [2].
| 2 Elementary |     | properties |     |     |     |     |     |
| ------------ | --- | ---------- | --- | --- | --- | --- | --- |
The mapping t isa linearfunction ofthe discrete variable nEZ,depending on the residue
classof n modulo 2. Hence, the iterates t with m ~ 1have the analogous property on the
m
explicitrepresentationfort
| residueclassofn | modulo2m |             | • In orderto | find an |     | m, weintroduce |     |
| --------------- | -------- | ----------- | ------------ | ------- | --- | -------------- | --- |
| the functions   | xm(n)    | with values | 0and 1by     |         |     |                |     |
(5)
| They have | the property |     |      |            |     |     |     |
| --------- | ------------ | --- | ---- | ---------- | --- | --- | --- |
|           |              |     | xAn+ | 2m = xj(n) |     |     |     |
)
| <   |     |     |     | J.  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
for j m. Then, according to R. Terras [10] and C. Lagarias [7],wehave the
| Lemma | 1. The iterates | tmpossess | the representation |     |     |     |     |
| ----- | --------------- | --------- | ------------------ | --- | --- | --- | --- |
1
|     |     |       | = (amvn+bmv) |     | == 2m   |     |     |
| --- | --- | ----- | ------------ | --- | ------- | --- | --- |
|     |     | tm(n) | 2            | for | n v mod |     | (6) |
m
| and 0 5 | v < n with | the coefficients |     |     |     |     |     |
| ------- | ---------- | ---------------- | --- | --- | --- | --- | --- |
mL-l
|     | a   | =                    | b   | = x;(v)2; | ·3:ri+dv)+···+:rm-1(v) |     |     |
| --- | --- | -------------------- | --- | --------- | ---------------------- | --- | --- |
|     | mv  | 3:ro(v)+···+:rm-dv), | mv  |           |                        |     | (7) |
;=0
| and the | initial values |     |     |          |     |     |     |
| ------- | -------------- | --- | --- | -------- | --- | --- | --- |
|         |                |     | =   | =        |     |     |     |
|         |                |     | amO | 1, bmo 0 | .   |     |     |
=
The first coefficients in (7)areamv 3"for exactly (':) valuesu,
| Asimple | consequenceof |     | (6) is |     |     |     |     |
| ------- | ------------- | --- | ------ | --- | --- | --- | --- |

3
BergandMeinardus
| Lemma | 2. The | iterates | t possess |     | the property |     |     |     |     |
| ----- | ------ | -------- | --------- | --- | ------------ | --- | --- | --- | --- |
m
|              |      |         |      | m          | +        |      | +      |     |     |
| ------------ | ---- | ------- | ---- | ---------- | -------- | ---- | ------ | --- | --- |
|              |      |         |      | tm(2       | k v) =   | amvk | tm(v)  |     | (8) |
| Furthermore, | they | satisfy | the  | difference | equation |      |        |     |     |
|              |      |         | tm(n | - 2m       | + tm(n   | + 2m | 2tm(n) |     | (9) |
|              |      |         |      |            | )        |      | ) =    |     |     |
=
| Equation | (6) | givesfor | m   | 2, in | particular, |     |        |       |     |
| -------- | --- | -------- | --- | ----- | ----------- | --- | ------ | ----- | --- |
|          |     |          |     | ~n    |             | for | n == 0 | mod 4 |     |
|          |     |          |     | H3n   | +1)         | for | n == 1 | mod 4 |     |
t (n)-
|     |     |     | 2 - | 1H3n | + 2) | for | n == 2 | mod 4 |     |
| --- | --- | --- | --- | ---- | ---- | --- | ------ | ----- | --- |
+
|     |     |     |     | H9n | 5)  | for | n == 3 | mod 4 |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | ----- | --- |
Lemma 3. The Collatz mapping t has only one proper cycle with the period 2, namely the
cycle 1,2,1.
Proof. We have to discuss the equation t (n) = n,i.e. the four equations
2
|     |     | =4n, |     | + =4n, |     | + =4n |     | + =4n  |     |
| --- | --- | ---- | --- | ------ | --- | ----- | --- | ------ | --- |
|     |     | n    | 3n  | 1      | 3n  | 2     | and | 9n 5 , |     |
which have the solutions 0,1,2 and -1, respectively. Since 0 and -1 are fixed points, we
| have proved | the | lemma | •   |     |     |     |     |     |     |
| ----------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
[11] [6].
For more informations about cycles d. R. Terras and L. E. Garner By means
| ofthe discrete | Fourier |          | transform, | wecan | easily | generalize     |     | (2)to |     |
| -------------- | ------- | -------- | ---------- | ----- | ------ | -------------- | --- | ----- | --- |
| Lemma          | 4. The  | iterates | t have     | the   | unique | representation |     |       |     |
m
1 2m_l
|     |     |     |       | =~  | L   |        | +          |     |      |
| --- | --- | --- | ----- | --- | --- | ------ | ---------- | --- | ---- |
|     |     |     | tm(n) |     |     | (aml'n | PmI')(::,n |     | (10) |
4 1'=0
|     |     |     |        | 2'"_1 L   |     |        | 2'"_1 L |          |      |
| --- | --- | --- | ------ | --------- | --- | ------ | ------- | -------- | ---- |
|     |     |     | amI' = | amv(~I'V, |     | PmI' = |         | bmv(~I'V | (11) |
|     |     |     |        | v=o       |     |        | v=o     |          |      |
For the proof it is only necessary to replace the coefficientsin (10) by (11), and to use
| the orthogonality |     | relations |     |     |     |     |     |     |     |
| ----------------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
m_l
|     |     |     | L           |     | 2m    |            |      | d 2m |     |
| --- | --- | --- | ----------- | --- | ----- | ---------- | ---- | ---- | --- |
|     |     |     | 2 (::,(n-v) |     | = {   | r tor n =- | v mo |      |     |
|     |     |     |             |     | 0else | .          |      |      |     |
1'=0
| In what | followsweneed |             | an      | estimate | for      | the iterates. |     |     |     |
| ------- | ------------- | ----------- | ------- | -------- | -------- | ------------- | --- | --- | --- |
| Lemma   | 5. For        | all natural | numbers |          | m,an )we | have          |     |     |     |
+
|     |     |     |     | tm(n) | ::; | (n  | 1)- 1 |     | (12) |
| --- | --- | --- | --- | ----- | --- | --- | ----- | --- | ---- |
m
| Proof. | From (1) | weeasily | obtain |     |     |     |     |     |     |
| ------ | -------- | -------- | ------ | --- | --- | --- | --- | --- | --- |
3
|     |     |     |     | tm+I(n) | + 1::; | 2(tm(n) | + 1) |     |     |
| --- | --- | --- | --- | ------- | ------ | ------- | ---- | --- | --- |
and according to the initial ~alue to(n) =n, this inequality implies (12) •

4  Berg and Meinardus
3  Generating functions
It is useful to introduce the two generating functions for the modified Collatz mapping t
L00
|     | fm(z) =  | tm(n)zn  ,  |     | (13)  |
| --- | -------- | ----------- | --- | ----- |
n=O
L00
|     | gn(w) =  | tm(n)wm  |     | (14)  |
| --- | -------- | -------- | --- | ----- |
m=O
with integers m, n and complex variables z, w. In view of Lemma 5, the first series converges
Izl < 1, and the second one for  Iwl < 2/3.
for
Theorem 2.  The functions fm(z) are rational functions of the form
(15)
with the numerator
2m+'_1
L
|     | Pm(z) =  | em"z"  |     | (16)  |
| --- | -------- | ------ | --- | ----- |
,,=1
and the coefficients
for v = 1, 2, ... ,2m
|     |             | ,                 |     | (17)  |
| --- | ----------- | ----------------- | --- | ----- |
|     | for v = 2m  | +  1, ... ,2m+! - | 1   |       |
Proof. For  Izi < 1 we consider the product
| 2 m          | 2m + 1          |                   |     |     |
| ------------ | --------------- | ----------------- | --- | --- |
| L   tm(n)Zn  | +  L   (tm(n) - | 2tm(n - 2m)) zn+  |     |     |
| n=1          | n=2m+l          |                   |     |     |
| f:           |                 | 2m) + tm(n -      |     |     |
| (tm(n) -     | 2tm(n -         | 2m+!)) zn         | ,   |     |
n=2m+'+1
where we have used that tm(O) = O.  According to (9) we have
Hence, the last series vanishes, and also the term of the second series with n = 2m+!, so
that we have proved (16) with (17)  •
Analogously, we can prove, cf.  a theorem of W. B. Ford [5]:
Corollary 1. For Izi > 1 the function (15) has the expansion
L00
|     | fm(z) = - | tm( _n)z-n  |     |     |
| --- | --------- | ----------- | --- | --- |
n=1

Berg and Meinardus 5
-tm(- I) =
The leading coefficient of (16) is equal to 1, so that Pm(z) has the exact
| degree 2m+! | - 1. | Special | examples | are |     |
| ----------- | ---- | ------- | -------- | --- | --- |
fo(z) =(1~Z)2
|     | (z)- | 2 z ± z | 2 ± z3 |     |     |
| --- | ---- | ------- | ------ | --- | --- |
|     | f    | ( 1 _ z | 2 )2   |     |     |
1 -
| Bysubstitution | of  | (6)into | (13)weobtain | the | decomposition |
| -------------- | --- | ------- | ------------ | --- | ------------- |
(18)
Bysubstitution of(10)into (13)wefind the complete decomposition into partial fractions
|            |              |               |            | m_1 (om"    | om,,)    |
| ---------- | ------------ | ------------- | ---------- | ----------- | -------- |
|            |              |               | 1          |             | 13m" -   |
|            |              |               | =          | 2~          | +        |
|            |              | fm(z)         | 4m         | (1- C::'z)2 | 1- C::'z |
| About      | thefunctions |               | g" westate | the         |          |
| Conjecture | 2.           | The functions |            |             |          |
L00
m
|     |     |     |     | g,,(w) = | tm(n)w |
| --- | --- | --- | --- | -------- | ------ |
m=O
| from (14)are | rational | functions |     | of the form |     |
| ------------ | -------- | --------- | --- | ----------- | --- |
_ q,,(w)
|     |     |     |     | g" ( w ) - 1-w | (19) |
| --- | --- | --- | --- | -------------- | ---- |
2
| whereq"(w) | arepolynomials |     | with    | integer coefficients. |     |
| ---------- | -------------- | --- | ------- | --------------------- | --- |
| Special    | examples       | are | go(w) = | 0,                    |     |
=
|     |     |     | gl(W) | 1±2w |     |
| --- | --- | --- | ----- | ---- | --- |
1-w2
|     |     |     | g2(W) = | ~   |     |
| --- | --- | --- | ------- | --- | --- |
1-w2
,
|         |               |     | g3(W)    | 3 + 5w + 8w       | 2+ 4w3 +2~~t,~5 |
| ------- | ------------- | --- | -------- | ----------------- | --------------- |
|         |               |     | =        | + 2               |                 |
|         |               |     | g 4 (W ) | 4 2 1 w - ± w w   |                 |
|         |               |     |          | 2                 | , 3±w'          |
|         |               |     | =        | 5 + 8 w + 4w      | 3 + 2w          |
|         |               |     | g s( w)  |                   | 1-w2            |
| Theorem | 3. Conjecture |     | 1 and    | 2 are equivalent. |                 |
Iftk(n)
| Proof. | =   | 1for | a fixed n | E N,then |     |
| ------ | --- | ---- | --------- | -------- | --- |
+
wk 2
|     |     |     |        | kL-1 m   | w k±1    |
| --- | --- | --- | ------ | -------- | -------- |
|     |     |     | g,,(w) | = tm(n)w | + 1_ w 2 |
m=O

6
BergandMeinardus
| gm  |     |     |     |     | gm  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
i.e. is of the form (19). Conversely, if possesses the representation (19) with a
+1,then
| polynomial qn(w) | of  | degree | k   | wecan | write | it  | in the form |     |
| ---------------- | --- | ------ | --- | ----- | ----- | --- | ----------- | --- |
and the coefficients in (14) have the cycle do,dbdo. Since both coefficients d, = tm(k +i)
are positive, one of the numbers do,d t must be equal to 1according to Lemma3 •
| We also introduce |     | the | generating | function |     |     |     |     |
| ----------------- | --- | --- | ---------- | -------- | --- | --- | --- | --- |
00
|     |     |     | F(z,w) | =   | L tm(n)znwm |     | ,   | (20) |
| --- | --- | --- | ------ | --- | ----------- | --- | --- | ---- |
m,n=O
|     |     |     |     |     |     |     | Hz,w)llzl 1,Iwl | D,  |
| --- | --- | --- | --- | --- | --- | --- | --------------- | --- |
whichisa holomorphicfunction of2variables in the polydisk < < and
| can also be represented |     | as  |     |     |     |     |     |     |
| ----------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
00
|     |     |     |        | =   |          | m   |     |      |
| --- | --- | --- | ------ | --- | -------- | --- | --- | ---- |
|     |     |     | F(z,w) |     | L fm(z)w |     | ,   | (21) |
m=O
00
|     |     |     |     | =      |          |     |     | (22) |
| --- | --- | --- | --- | ------ | -------- | --- | --- | ---- |
|     |     |     |     | F(z,w) | Lgn(W)zn |     |     |      |
n=O
| 4 Functional          | equations |     |          |     |     |     |     |     |
| --------------------- | --------- | --- | -------- | --- | --- | --- | --- | --- |
| In what follows,weuse |           | the | notation |     |     |     |     |     |
(23)
| and the Heekeoperator |     | H   | 3, defined | for a | function | u(z) | by  |     |
| --------------------- | --- | --- | ---------- | ----- | -------- | ---- | --- | --- |
cr.
| G. E. Andrews | [1]. |     |     |     |     |     |     |     |
| ------------- | ---- | --- | --- | --- | --- | --- | --- | --- |
Theorem 4. The generating functions (13),(14) and (20) satisfy the linear functional
equations
(24)
+
|     |     |     |          | g2n(W) =2n | wgn(w) |           | ,   | (25) |
| --- | --- | --- | -------- | ---------- | ------ | --------- | --- | ---- |
|     |     |     | g2n-t(W) | = 2n       | - 1 +  | wg3n-t(W) | ,   | (26) |

Bergand Meinardus 7
(27)
| Proof. From  | (13)  | weobtain |     |          |            |                |
| ------------ | ----- | -------- | --- | -------- | ---------- | -------------- |
|              |       |          | E00 |          | fm(z2)+E00 |                |
|              |       | fm+l(z)  | =   | tm(t(n)) | zn =       | tm(3k- I)Z2k-l |
|              |       |          | n=O |          |            | k=l            |
| On the other | side, | wehave   |     |          |            |                |
=E00
|     |     |     |     |     | t (3k | _1)z6k-3 , |
| --- | --- | --- | --- | --- | ----- | ---------- |
m
k=l
| so that both | equations |         | imply | (24).         |      |     |
| ------------ | --------- | ------- | ----- | ------------- | ---- | --- |
| From         | tm(2n)=   | tm-1(n) |       | and therefore |      |     |
|              |           |         |       |               | +E00 | m   |
|              |           |         |       | 92n(W)        | = 2n | tm_ |
1(n)w
m=l
|                 |     |          | tm(2n-1) |     | tm_1(3n-1) |               |
| --------------- | --- | -------- | -------- | --- | ---------- | ------------- |
| it follows(25), |     | and from |          |     | =          | and therefore |
+E00
= m
|     |     |     | 92n-l(W) |     | 2n-1 | t";'_1(3n - l)w |
| --- | --- | --- | -------- | --- | ---- | --------------- |
m=l
| it follows(26), |     | where | in both | cases | wehave used | to(n) = n. |
| --------------- | --- | ----- | ------- | ----- | ----------- | ---------- |
Finally, multiplying (24) byw m and summingoverm, weobtain (27) in viewof fo(z) =
| z/(1 - Z)2 | •   |                 |     |          |     |     |
| ---------- | --- | --------------- | --- | -------- | --- | --- |
| Obviously, |     | the homogeneous |     | equation |     |     |
corresponding to (27) cannot have a nontrivial solution, which isholomorphic with respect
"#
to w in the neighbourhood ofw = 0, and for a fixed z O. Hence,weget the
Corollary 2. The equation(27) determines thefunction F(z,w) from (20) uniquely.
| Asimple | consequence |     | of(24) | is  | the formula |     |
| ------- | ----------- | --- | ------ | --- | ----------- | --- |
(28)
with m::::1.
| Now,weconsider |     |     | thefunctional |     | equation |     |
| -------------- | --- | --- | ------------- | --- | -------- | --- |
(29)

| 8   |     |     | Bergand Meinardus |     |
| --- | --- | --- | ----------------- | --- |
whichis the homogeneous equation corresponding to (27) in the case w = 1. This equation
| isequivalent | to the systemofequations |            |           |      |
| ------------ | ------------------------ | ---------- | --------- | ---- |
|              |                          | h(z)+h(-z) | =2h(Z2) , | (30) |
(31)
which wefind, ifwereplace z by -z in (29), cf. (28). Weconsider the series
=E00 n
|     |     | h(z) | hnz , | (32) |
| --- | --- | ---- | ----- | ---- |
n=O
| which shall | be convergent | for Izi < l. |     |     |
| ----------- | ------------- | ------------ | --- | --- |
Lemma 6. The function (32) is a solution of(30), ifand only iffor all n E N
(33)
The function (32) is a solution of(31), ifand only iffor all n E N
(34)
The function (32) is a solution of(29), ifand only iffor all n E N
(35)
Proof. The first statement is obvious, the second can be proved analogously as (24), and
the third followsfrom the equivalence of (35) and the system (33), (34) •
| Ifweintroduce | the function |     |     |     |
| ------------- | ------------ | --- | --- | --- |
00
|     |     | f3(z)=L.. | z n , | (36) |
| --- | --- | --------- | ----- | ---- |
'"' 2
n=O
which satisfies the functional equation f3(z) =z+f3(Z2) and has the unit circle as natural
| boundary, | then the general | solution of (30) | is          |      |
| --------- | ---------------- | ---------------- | ----------- | ---- |
|           |                  | = +E00           | n+l)        |      |
|           |                  | h(z) ho          | h2n+lf3 (Z2 | (37) |
n=O
| The solutions | of(34) | are       |         |     |
| ------------- | ------ | --------- | ------- | --- |
|               |        | hSn + = h | = h     |     |
|               |        | 3 12n+5   | 1Sn+S , |     |
and generally

| BergandMeinardus |     |     |     |     |     |     |     |     |     | 9   |
| ---------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
for 0< m < k with k 2': 1, n 2': 0 and n =F 3p + 1. This can easelybe checked, sinceevery
|          |               |        |          |            |     | form2k(2n+1)- |     |       | =    | 3p+1 |
| -------- | ------------- | ------ | -------- | ---------- | --- | ------------- | --- | ----- | ---- | ---- |
| positive | odd numbercan |        | uniquely | be written | in  | the           |     | 1,and | forn |      |
|          |               | 2k(6p+ |          | 3·2k(2p+   |     |               |     |       |      |      |
wehave the identity 3) = 1). Hence,the solutions of (31) have the form
|        | +        | + +     | +     | +       | +    | 4+ 6+   | +     | +       | +       |     |
| ------ | -------- | ------- | ----- | ------- | ---- | ------- | ----- | ------- | ------- | --- |
| h(z)   | =ho hI(z | z2)     | h3(Z3 | z8)     | h4z  | h6z     | h7(z7 | zI7     | Z26)    | 38  |
|        |          |         |       | ZS      |      |         |       | Zll     |         |     |
|        | + +      | hlOzIO+ | I2+   |         | +    | +       | + +   | +       | + +...( | )   |
| +h9(z9 | zI4)     |         | h     | hI3(zI3 | z20) | hIS(zIS | z23   | z3S zS3 | Z80)    |     |
12z
| Finally, | it can easily | be checkedthat |     |     |     |     |     |     |     |     |
| -------- | ------------- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Z
|     |     |     |     |     | ho+hI-  |     |     |     |     | (39) |
| --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | ---- |
1- z
| isa | solution of(29)for | arbitrary |     | constants | hoand | hI. |     |     |     |     |
| --- | ------------------ | --------- | --- | --------- | ----- | --- | --- | --- | --- | --- |
Conjecture 3. Besides of(39),there exist no further solutions of
Izi <1.
| which | areholomorphic | for |     |     |     |     |     |     |     |     |
| ----- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Theorem 5. Conjecture 1 and Conjecture 3 are also equivalent.
=
Proof. IfConjecture 1istrue, then wefindh hI foralln E N,and wehavethe property
n
(35).
|     | Now,weassume | the existenceofa |     | number |     | v ENwith |     |     |     |     |
| --- | ------------ | ---------------- | --- | ------ | --- | -------- | --- | --- | --- | --- |
for all mEN. Let M be the set ofall these numbers u. Weconsider the function
|     |     |     |     |        | L   | L00   | n   |     |     |     |
| --- | --- | --- | --- | ------ | --- | ----- | --- | --- | --- | --- |
|     |     |     |     | h(z) = | z"  | = hnz |     |     |     |     |
|     |     |     |     |        | "eM | n=I   |     |     |     |     |
with
h _ {
|     |     |     |     |     | 1forn | EM, |     |     |     |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
|     |     |     |     |     | 0else | .   |     |     |     |     |
n -
Obviously,these coefficientshave the property (35), sothat h(z) is a solution of (29) holo
Izi
morphic for < 1. But in viewof1¢ M, h(z) has not the form (39) •
| 5         | The polynomials | Pm(z) |        |     |     |     |     |     |     |     |
| --------- | --------------- | ----- | ------ | --- | --- | --- | --- | --- | --- | --- |
| Replacing | (15)into        | (28), | wefind |     |     |     |     |     |     |     |
(40)
| This | equation implies | that |     |     |     |     |     |     |     |     |
| ---- | ---------------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |

10 BergandMeinardus
| is an odd | polynomial, |                      | d. (17). |     |          |          |     |     |
| --------- | ----------- | -------------------- | -------- | --- | -------- | -------- | --- | --- |
| Theorem   | 6.          |                      |          |     |          |          |     |     |
|           |             | The polynomialsPm(z) |          |     | have the | property |     |     |
(Z~k)+
|     |     |     |         | = Pm-l |     | 3WmkPm-l |       | (41) |
| --- | --- | --- | ------- | ------ | --- | -------- | ----- | ---- |
|     |     |     | Pm(Zmk) |        |     |          | (Wmk) |      |
Zmk
where
27ri)
|         |        |        | =   | 27rik) | =             | ((    | k )            |      |
| ------- | ------ | ------ | --- | ------ | ------------- | ----- | -------------- | ---- |
|         |        |        | exp | (~     |               | exp   | + 2m -1 """'3" | (42) |
|         |        | Zmk    |     |        | ,Wmk          |       | Pmk            |      |
| for m ~ | 1,0::; | k < m, | and | P =    | is a solution | ofthe | congruence     |      |
Pmk
|     |     |     |     | 2m  | 1P + k | == 0 mod | 3 . | (43) |
| --- | --- | --- | --- | --- | ------ | -------- | --- | ---- |
-
| Proof. | Replacing | (15)into |     | (24), weobtain |     | after simplechanges |     |     |
| ------ | --------- | -------- | --- | -------------- | --- | ------------------- | --- | --- |
=
with Wv )..vZ2/3. For Z -+ Zmk wehave Wv -+ Wmk and )..V/Zl/3 -+ Wmk/Zmk' Moreover, we
find easily
m ={
|         |             |     | lim       | 1- Z2    |     | 3 in case?f | (43) |     |
| ------- | ----------- | --- | --------- | -------- | --- | ----------- | ---- | --- |
|         |             |     |           | 1- w~m-l |     | 0 else      | ,    |     |
| so that | the theorem |     | is proved | •        |     |             |      |     |
The condition (43) means that W~::-l = 1. The solutions = of (43) are
J1. J1.mk
| =   | 0for | k == 0 | mod | 3 , |     |     |     |     |
| --- | ---- | ------ | --- | --- | --- | --- | --- | --- |
Pmk
= 1for k == 1 mod 3and m == 0 mod 2, or k == 2 mod 3 and m == 1 mod 2
Pmk
= 2for k == 1 mod 3and m == 1 mod 2, or k == 2 mod 3 and m == 0 mod 2
Pmk
| For k = | 0wehave |     | =   | = 1,so | that (41) | turns | into |     |
| ------- | ------- | --- | --- | ------ | --------- | ----- | ---- | --- |
|         |         | ZmO | WmO |        |           |       |      |     |
Po(1)
| According | to  | =   | 1,weobtain | the | solution |     |     |     |
| --------- | --- | --- | ---------- | --- | -------- | --- | --- | --- |
(44)
| for m ~ | 0, which | also | can be | checked | by means | of (7) | and (18). |     |
| ------- | -------- | ---- | ------ | ------- | -------- | ------ | --------- | --- |
For k = 2m 1 wehave = -1 and = 2, hence = 1,so that (41) turns into
|             |     | -         | Zmk |        | Pmk |     | Wmk |     |
| ----------- | --- | --------- | --- | ------ | --- | --- | --- | --- |
| and in view | of  | (44) into | the | result |     |     |     |     |
(45)

11
BergandMeinardus
for m 2: 1,which also followsfrom (40) and (44). For k = 2m 2 and m 2: 2 wehave Zmk= i
-
|           | =        |     | =   |         |            |      |     |     |
| --------- | -------- | --- | --- | ------- | ---------- | ---- | --- | --- |
| and J-Lmk | 1, hence | Wmk | -1, | so that | (41) turns | into |     |     |
= +3i)Pm_l(-1)
|             |         |      |     | Pm(i) | (1  |     |     |     |
| ----------- | ------- | ---- | --- | ----- | --- | --- | --- | --- |
| and in view | of (45) | into |     |       |     |     |     |     |
(46)
form 2: 2. Ofcourse, Pm(-i)isthe correspondingconjugatevalue. Generally, for k = 2 m - lq
t,the
with qodd and m 2: value Zmk is a root of 1oforder 2l , and both z;'k and Wmk are
| roots of | 1of order | 2l 1 | Hence, | weobtain | by induction |     | the |     |
| -------- | --------- | ---- | ------ | -------- | ------------ | --- | --- | --- |
|          |           | -    | •      |          |              |     |     |     |
Corollary 3. For every tEN and q odd there exists a complex number rql not depending
on m with
(47)
for m 2: t.
Remarks. Let us mention that the functions (13) have also the representation
|     |     |     |     | 1   | m-4 | 1m?-;l | r,,(z) |     |
| --- | --- | --- | --- | --- | --- | ------ | ------ | --- |
(48)
|     |     | fm(z) | = (1 | _ z)2 + | 4(1 - z) | +4" | (1 + z2")2 |     |
| --- | --- | ----- | ---- | ------- | -------- | --- | ---------- | --- |
where r.,(z) isa polynomialofdegree2"+1-1 with integercoefficients,i.e. that thefunctions
(49)
have the form
(50)
In view of (39), the last term of (49) is a solution of (29), hence, (49) is also a solution of
(24) with dminstead of1m, and (50) can be proved by induction beginning with
z-1
|     |     |     |     | do(z)= | +Z)2 |     |     |     |
| --- | --- | --- | --- | ------ | ---- | --- | --- | --- |
4(1
In the decompositions
|     |     |     |     | =      |         | +      |     |     |
| --- | --- | --- | --- | ------ | ------- | ------ | --- | --- |
|     |     |     |     |        | P2m(Z)  | Plm(Z) |     |     |
|     |     |     | f   | ( )    |         |        |     |     |
|     |     |     |     | m z (1 | _ z2m)2 | 1_     | Z2m |     |
=
|     |     |     | d   | (z) | r2m(z)   | rlm(z) |     |     |
| --- | --- | --- | --- | --- | -------- | ------ | --- | --- |
|     |     |     |     |     | +        | + +    |     |     |
|     |     |     |     | m   | (1 Z2m)2 | 1      | z2m |     |
where the numerators are polynomialsofdegree 2m -1, wefind according to (18), (49) and
|     | =   | -(-I)"m("lam"with |     | xm(v) | defined | by  | (5) that |     |
| --- | --- | ----------------- | --- | ----- | ------- | --- | -------- | --- |
am+t,,,- 2am"
|     |     |        | 2m_l |        |        | 12m_l |               |      |
| --- | --- | ------ | ---- | ------ | ------ | ----- | ------------- | ---- |
|     |     |        | = L  |        | =-2    | L     |               |      |
|     |     | P2m(z) |      | am"z", | r2m(z) |       | (-ltm("lam"zv | (51) |
|     |     |        | ,,=0 |        |        | ,,=0  |               |      |

| 12               |     |             |             | BergandMeinardus |     |
| ---------------- | --- | ----------- | ----------- | ---------------- | --- |
| Another relation | is  |             |             |                  |     |
|                  |     | _ P2.m+I(z) | - 2P2m(z)(1 | +Z2m             |     |
|                  |     | ( )         |             | )                |     |
|                  |     | z -         | 2(1_ Z2m)   |                  |     |
r2m
|     | (47) |     |     |     | z2m |
| --- | ---- | --- | --- | --- | --- |
since, in view of and Pm(Zlq) = P2m(Zlq), the numerator vanishes for = 1. This
relation implies
2m)
|     | P2.m+v(z) | = P2m(z)(1 | + 3z + | ro _ Z2m |     |
| --- | --------- | ---------- | ------ | -------- | --- |
m(z)(1 ) ,
where rOm(z) = P2m(z)+2r2m(Z) are lacunary polynomials. Someexamples are
|     |     | roo(z) =    | =   |     |     |
| --- | --- | ----------- | --- | --- | --- |
|     |     | rOl(z)      | 0   |     |     |
|     |     | r02(z) = 6z | ,   |     |     |
2
|     |     | r03(z) = 6z | ,    |        |     |
| --- | --- | ----------- | ---- | ------ | --- |
|     |     | 6(9z9+      | 9z7+ | + +    |     |
|     |     | r04(z) =    | ZS   | Z4 3z) |     |
Acknowledgement. Theauthors thank the refereefor his helpful suggestions, in particu
| lar for refering | to the paper | [81. |     |     |     |
| ---------------- | ------------ | ---- | --- | --- | --- |
References
|                   | The | Theory ofPartitions. |                |                    |        |
| ----------------- | --- | -------------------- | -------------- | ------------------ | ------ |
| [1]G. E. ANDREWS, |     |                      | Addison-Wesley | Publ. Co. Reading, | Mass., |
1976.
[2]C.BClHMEand G.SONTACCHI, Ontheexistence ofcyclesofgivenlengthinintegersequences
|     | =   | =   |     |     |     |
| --- | --- | --- | --- | --- | --- |
likeXn+l x ifXn even, andXn+l 3x + 1otherwise. AttiAccad. Naz. Lincei Rend.
|          | n/2                |                 | n   |     |     |
| -------- | ------------------ | --------------- | --- | --- | --- |
| Cl. Sci. | Fis. Mat. Natur.64 | (1978) 260-264. |     |     |     |
+
[3] L. COLLATZ, About the motivation of the (3n I)-problem (Chinese). J. Qufu Norm.
| Univ., Nat. | Sci. 3 (1986) | 9-11. |     |     |     |
| ----------- | ------------- | ----- | --- | --- | --- |
+
[4]R. E. CRANDALL, On the «3x 1«problem. Math. Compo 32 (1978) 1281-1292.
(5)W.B.FORD,Studieson Divergent Series and Summability and The Asymptotic Develop
ments ofFunctions Defined byMaclaurin Series. Clesea Publ. CompoNew York, N. Y.,
| 1960,p. | 205-211. |     |     |     |     |
| ------- | -------- | --- | --- | --- | --- |
[6]L. E. GARNER, On the Collatz 3n + 1 algorithm. Proc. Amer. Math. Soc. 82 (1981)
19-22.
[7]J. C. LAGARIAS, The 3x +1problem and its generalizations. Amer. Math. Monthley 92
| (1985), 3-23. |     |     |     |     |     |
| ------------- | --- | --- | --- | --- | --- |
+1
[8]G.LEAVENS and M.VERMEULEN, 3x searchprograms. CompoMath. Appl. 24 (1992)
79-99.
[9]K. R. MATTHEWS, Some Borel measure associated with the generalized Collatz mapping.
| ColI. Math. | 63 (1992) | 191-202. |     |     |     |
| ----------- | --------- | -------- | --- | --- | --- |
[10]G. MEINARDUS, UberdasSyracuse-Problem. Preprint Nr. 67, Mannheim 1987.
[11]R. TERRAS, A stopping time problem on the positive integers. Acta Arith. 30 (1976)
211-252.
| Lothar Berg |     |     | Gunter | Meinardus |     |
| ----------- | --- | --- | ------ | --------- | --- |
Fachbereich Mathematik Fakultat fiir Mathematik und Informatik
| Universitat     | Rostock |     | Universitat | Mannheim       |             |
| --------------- | ------- | --- | ----------- | -------------- | ----------- |
| D-18051 Rostock |         |     | D-68131     | Mannheim       |             |
|                 |         |     |             | Eingegangen am | 1.Juni 1993 |