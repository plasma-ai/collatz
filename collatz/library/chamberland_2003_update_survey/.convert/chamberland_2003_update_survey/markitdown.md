An Update on the 3x+1 Problem
Marc Chamberland
Department of Mathematics and Computer Science
Grinnell College, Grinnell, IA, 50112,U.S.A.
E-mail: chamberl@math.grinnell.edu
Contents
1 Introduction 2
2 Numerical Investigationsand Stopping Time 3
2.1 StoppingTime . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4
2.2 TotalStoppingTime . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7
2.3 TheCollatzGraphandPredecessorSets . . . . . . . . . . . . . . . . . . . . . . 9
3 Representations of Iterates of a 3x+1 Map 12
4 Reduction to Residue Classes and Other Sets 13
5 Cycles 15
6 Extending T to Larger Spaces 17
6.1 TheIntegersZZ . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 17
6.2 RationalNumberswithOddDenominators . . . . . . . . . . . . . . . . . . . . 18
6.3 TheRingof2-adicIntegersZZ2 . . . . . . . . . . . . . . . . . . . . . . . . . . . 18
6.4 TheGaussianIntegersandZZ2[i] . . . . . . . . . . . . . . . . . . . . . . . . . . 20
6.5 TheRealLinelR . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
6.6 TheComplexPlaneCl . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23
7 Generalizationsof 3x+1 Dynamics 23
8 Miscellaneous 25
AMS subject classi(cid:12)cation: 11B83.
Key Words. 3x+1problem,Collatzconjecture.
Running title: 3x+1survey.
1

2
1 Introduction
The 3x+1 Problem is perhaps today’s most enigmatic unsolved mathematical
problem: it can be explained to child who has learned how to divide by 2
and multiply by 3, yet there are relatively few strong results toward solving it.
Paul Erdo(cid:127)s was correct when he stated, \Mathematics is not ready for such
problems."
| Theproblemisalsoreferredtoasthe |     |     |     |     | 3n+1problemandisassociatedwith |     |     |     |
| ------------------------------- | --- | --- | --- | --- | ------------------------------ | --- | --- | --- |
the names of Collatz, Hasse, Kakutani, Ulam, Syracuse, and Thwaites. It may
| be stated | in a variety | of ways. | De(cid:12)ning |      | the Collatz | function | as  |     |
| --------- | ------------ | -------- | -------------- | ---- | ----------- | -------- | --- | --- |
|           |              |          |                | 3x+1 | x 1         | (mod     | 2)  |     |
(cid:17)
C(x)=
|     |     |     | 8   | x   |          |      |     |     |
| --- | --- | --- | --- | --- | -------- | ---- | --- | --- |
|     |     |     |     |     | x 0      | (mod | 2); |     |
|     |     |     | <   | 2   | (cid:17) |      |     |     |
the conjecture states that fo:r each m ZZ+, there is a k ZZ+ such that
|     |     |     |     |     | 2   |     | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
C(k)(m)=1,thatis,anypositiveintegerwilleventuallyiterateto1. Notethat
an odd number m iterates to 3m+1 which then iterates to (3m+1)=2. One
| may therefore | \compress"the |     | dynamics |      | by considering |     | the map |     |
| ------------- | ------------- | --- | -------- | ---- | -------------- | --- | ------- | --- |
|               |               |     |          | 3x+1 | x 1 (mod       | 2)  |         |     |
2
|             |                | T(x)=      |        |                 | (cid:17) |                 |                      |     |
| ----------- | -------------- | ---------- | ------ | --------------- | -------- | --------------- | -------------------- | --- |
|             |                |            | 8      | x               |          |                 |                      |     |
|             |                |            |        |                 | x 0 (mod | 2):             |                      |     |
|             |                |            | <      | 2               | (cid:17) |                 |                      |     |
| The map     | T is usually   | favored:in |        | the literature. |          |                 |                      |     |
| To a        | much lesser    | extent     | some   | authors         | work     | with            | the most dynamically |     |
| streamlined | 3x+1 function, |            | F :ZZ+ |                 | ZZ+      | , de(cid:12)ned | by                   |     |
|             |                |            |        | odd             | odd      |                 |                      |     |
!
3x+1
F(x)=
2m(3x+1)
wherem(x)equalsthenumberoffactorsof2containedin3x+1. Whileworking
with F allows one to work only on the odd positive integers, the variability of
| m seems | to prohibit           | any substantial |          | analysis. |        |      |                 |     |
| ------- | --------------------- | --------------- | -------- | --------- | ------ | ---- | --------------- | --- |
| This    | survey re(cid:13)ects | the             | author’s | view      | of how | work | on this problem | can |
be structured. I owe a huge debt to Je(cid:11) Lagarias and Gu(cid:127)nther Wirsching for
the important work they have done in bringing this problem forward. The
paperofLagarias[45](1985)thoroughlycataloguedearlierresults,madecopious

3
connections, and developed many new lines of attack; it has justly become the
classical reference for this problem. Wirsching’s book [87](1998) begins with
a strong survey, followed by several chapters of his own noteworthy analysis.
Lagarias has also maintained an annotated bibliography [48](1998) of work on
this problem, another valuable resource. This current survey would have been
| much more | di(cid:14)cult | to write | in the absence    | of these signi(cid:12)cant | contributions.   |     |     |
| --------- | -------------- | -------- | ----------------- | -------------------------- | ---------------- | --- | --- |
| This      | survey is not  | meant    | to be exhaustive, | but rather                 | is complementary |     | to  |
theworkofLagariasandWirsching. WhereIbelievedtherewassigni(cid:12)cantnew
workinagivenarea,Iincludedearliercontributionsforthesakeofcompleteness.
Some areas which have not seen recent development, such as the interesting
work connected to functional equations, cellular automata, and the origin of
the problem, have not been mentioned; the reader may consult Wirsching’s
book [87](1998).
| 2 Numerical |     | Investigations |     | and | Stopping | Time |     |
| ----------- | --- | -------------- | --- | --- | -------- | ---- | --- |
The structure of the positive integers forces any orbit of T to iterate to one of
the following:
| 1. the | trivial cycle | 1;2 |     |     |     |     |     |
| ------ | ------------- | --- | --- | --- | --- | --- | --- |
f g
| 2. a              | non-trivial cycle    |               |             |               |               |          |     |
| ----------------- | -------------------- | ------------- | ----------- | ------------- | ------------- | -------- | --- |
| 3. in(cid:12)nity | (the orbit           | is divergent) |             |               |               |          |     |
| The               | 3x+1 Problem         | claims        | that option | 1 occurs      | in all cases. | Oliveira | e   |
| Silva[61,         | 62](1999,2000)proved |               | that this   | holds for all | numbers n<100 |          | 250 |
(cid:2) (cid:25)
1017:
1:12 This was accomplished with two 133MHz and two 266MHz DEC
(cid:2)
Alpha computers and using 14.4 CPU years. This computation ended in April
250
| 2000. Roosendaal[65](2003) |     |     | claims to have | improved | this to n = | 195 |     |
| -------------------------- | --- | --- | -------------- | -------- | ----------- | --- | --- |
(cid:2) (cid:25)
2:19 1017. His calculations continue, with the aid of many others in this
(cid:2)
| distributed-computer |            | project. |                   |                |        |         |     |
| -------------------- | ---------- | -------- | ----------------- | -------------- | ------ | ------- | --- |
| The                  | record for | proving  | the non-existence | of non-trivial | cycles | is that | any |
such cycle must have length no less than 272,500,658. This was derived with

4
the help of numerical results like those in the last paragraph coupled with the
| theory of | continued    | fractions | {         | see a | section  | 5 for | more on cycles. |            |     |
| --------- | ------------ | --------- | --------- | ----- | -------- | ----- | --------------- | ---------- | --- |
| There     | is a natural |           | algorithm | for   | checking | that  | all numbers     | up to some | N   |
iterate to one. First, check that every positive integer up to N 1 iterates to
(cid:0)
one, then consider the iterates of N. Once the iterates go below N, you are
done. For this reason, one considers the so-called stopping time of n, that is,
| the number | of steps | needed | to  | iterate | below | n : |     |     |     |
| ---------- | -------- | ------ | --- | ------- | ----- | --- | --- | --- | --- |
k:T(k)(n)<n
|     |     |     | (cid:27)(n)=inf |     |     |     | :   |     |     |
| --- | --- | --- | --------------- | --- | --- | --- | --- | --- | --- |
|     |     |     |                 | f   |     |     | g   |     |     |
Related to this is the total stopping time, the numberof steps needed to iterate
to 1:
|     |     |     | (cid:27) (n)=inf |     | k:T(k)(n)=1 |     | :   |     |     |
| --- | --- | --- | ---------------- | --- | ----------- | --- | --- | --- | --- |
1
|               |     |        |          |           | f   |         | g              |             |     |
| ------------- | --- | ------ | -------- | --------- | --- | ------- | -------------- | ----------- | --- |
| One considers | the | height | of n,    | namely,   | the | highest | point to which | n iterates: |     |
|               |     |        |          | T(k)(n):k |     |         | ZZ+            |             |     |
|               |     |        | h(n)=sup |           |     |         | :              |             |     |
|               |     |        |          | f         |     | 2       | g              |             |     |
Note that if n is in a divergent trajectory, then (cid:27) (n) = h(n) = . These
1
1
| functions | may be | surprisingly     | large | even               | for | small       | values of | n. For example, |     |
| --------- | ------ | ---------------- | ----- | ------------------ | --- | ----------- | --------- | --------------- | --- |
|           |        | (cid:27)(27)=59; |       | (cid:27) (27)=111; |     | h(27)=9232: |           |                 |     |
1
| The orbit | of 27 | is depicted | in Figure |     | 1.  |     |     |     |     |
| --------- | ----- | ----------- | --------- | --- | --- | --- | --- | --- | --- |
functions1.
| Roosendaal[65](2003) |     |     | has computed |     | various | \records" | for | these |     |
| -------------------- | --- | --- | ------------ | --- | ------- | --------- | --- | ----- | --- |
Variousresultsaboutconsecutivenumberswith the sameheightarecatalogued
| by Wirsching[87, |     | pp.21{22](1998). |     |     |     |     |     |     |     |
| ---------------- | --- | ---------------- | --- | --- | --- | --- | --- | --- | --- |
| 2.1 Stopping     |     | Time             |     |     |     |     |     |     |     |
The natural algorithm mentioned earlier can be rephrased: the 3x+1 problem
istrueif andonlyif everypositiveintegerhasa(cid:12)nitestoppingtime. Terras[77,
| 1Roosdendaal | has | di(cid:11)erent | names | for these | functions, |     | and he applies | them to the | map |
| ------------ | --- | --------------- | ----- | --------- | ---------- | --- | -------------- | ----------- | --- |
C(x).

5
4000
3000
2000
1000
0
| 0 10 20   | 30 40          | 50 60  | 70  |
| --------- | -------------- | ------ | --- |
| Figure 1: | Orbit starting | at 27. |     |

6
78](1976,1979) has proven that the set of positive integers with (cid:12)nite stopping
time has density one. Speci(cid:12)cally, he showed that the limit
1
F(k):= lim n m:(cid:27)(n) k
m!1mjf (cid:20) (cid:20) gj
exists for each k ZZ+ and lim F(k) = 1. A shorter proof was provided
k!1
2
by Everett[31](1977). Lagarias[45](1985)proveda result regardingthe speed of
convergence:
F(k) 1 2(cid:0)(cid:17)k
(cid:21) (cid:0)
for all k ZZ+, where (cid:17) =1 H((cid:18)), H(x)= xlog(x) (1 x)log(1 x) and
2 (cid:0) (cid:0) (cid:0) (cid:0) (cid:0)
(cid:18)=(log 3)(cid:0)1. He uses this to constrain any possible divergent orbits:
2
n ZZ+ :n x;(cid:27)(n)= c x1(cid:0)(cid:17)
1
f 2 (cid:20) 1g (cid:20)
(cid:12) (cid:12)
(cid:12) (cid:12)
forsomepositiveconstantc . Thisimpliesthatanydivergenttrajectorycannot
1
diverge too slowly. Along these lines, Garcia and Tal[33](1999) have recently
proventhatthedensityofanydivergentorbitiszero. Thisresultholdsformore
general sets and more general maps.
Alongdi(cid:11)erentlines,Venturini[81](1989)showedthatforevery(cid:26)>0,theset
n ZZ+ :T(k)(n)<(cid:26)n for some k has density one. Allouche[1](1979) showed
f 2 g
that n ZZ+ :T(k)(n)<nc for some k has density one for c>3=2 log 3
f 2 g (cid:0) 2 (cid:25)
0:869. This was improved by Korec[39](1994) who obtained the same result
with c>log 3 0:7924.
4 (cid:25)
Not surprisingly, results of a probabilistic nature abound concerning these
3x+1 functions. An assumption often made is that after many iterations, the
next iterate has an equal chance of being either even or odd. Wagon[84](1985)
argues that the average stopping time for odd n (with the function C(x)) ap-
proaches a constant, speci(cid:12)cally, the number
1
c
i
[1+2i+ilog 3] 9:477955
2 2[ilog 2 3] (cid:25)
i=1
X
wherec isthe numberofsequencescontaining3=2and1=2with exactlyi3=2’s
i
such that the product of the whole sequence is less than 1, but the product

7
of any initial sequence is greater than 1. Note that this formula bypasses the
pesky \+1", perhaps justi(cid:12)ed asymptotically. This seems to be borne out in
109,
| Wagon’s numerical | testing   | of stopping       | times | for odd | numbers | up to n = |
| ----------------- | --------- | ----------------- | ----- | ------- | ------- | --------- |
| which matches     | well with | the approximation |       | given   | above.  |           |
| 2.2 Total         | Stopping  | Time              |       |         |         |           |
Results regarding the total stopping time are also plenteous. Applegate and
stopping time
| Lagarias[9](2002) | make | use of two | new | auxiliary | functions: the |     |
| ----------------- | ---- | ---------- | --- | --------- | -------------- | --- |
ratio
(cid:27) (n)
1
|     |     |     | (cid:13)(n):= | ;   |     |     |
| --- | --- | --- | ------------- | --- | --- | --- |
logn
and the ones-ratio (cid:26)(n) for convergent sequences, de(cid:12)ned as the ratio of the
number of odd terms in the (cid:12)rst (cid:27) (n) iterates divided by (cid:27) (n). It is easy
|     |     |     | 1   |     | 1   |     |
| --- | --- | --- | --- | --- | --- | --- |
to see that (cid:13)(n) 1=log2 for all n, with equality only when n=2k. Stronger
(cid:21)
| inequalities | are |     |     |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- |
1
(cid:13)(n)
|     |     |     | (cid:21) log2 | (cid:26)(n)log3 |     |     |
| --- | --- | --- | ------------- | --------------- | --- | --- |
(cid:0)
| for any convergenttrajectory, |     | while | if (cid:26)(n) | 0:61, | then for any | positive (cid:15), |
| ----------------------------- | --- | ----- | -------------- | ----- | ------------ | ------------------ |
(cid:20)
1
|     |     | (cid:13)(n) |      |                 | +(cid:15) |     |
| --- | --- | ----------- | ---- | --------------- | --------- | --- |
|     |     | (cid:20)    | log2 | (cid:26)(n)log3 |           |     |
(cid:0)
forallsu(cid:14)cientlylargen. Ifoneassumesthattheones-ratioequals1=2(whichis
equivalenttotheequalprobabilityofencounteringanevenoranoddaftermany
iterates), we have that the average value of (cid:13)(n) is 2=log(4=3) 6:95212, as
(cid:25)
hasbeenobservedbyShanks[69](1965),Crandall[26](1978),Lagarias[45](1985),
Rawsthorne[64](1985),LagariasandWeiss[47](1992),andBorovkovandPfeifer[15](2000).
Experimentalevidence supports thisobservation. Comparethiswith the upper
| bounds suggested | by the | stochastic        | models   | of Lagariasand | Weiss[47](1992): |     |
| ---------------- | ------ | ----------------- | -------- | -------------- | ---------------- | --- |
|                  |        | limsup(cid:13)(n) |          | 41:677647:     |                  |     |
|                  |        | n!1               | (cid:25) |                |                  |     |
Applegate and Lagarias[9](2002) note from records of Roosendaal[65](2003)
| what is apparently | the largest | known | value | of (cid:13): |     |     |
| ------------------ | ----------- | ----- | ----- | ------------ | --- | --- |
n=7;219;136;416;377;236;271;195

8
produces (cid:27) (n) = 1848 and (cid:13)(n) 36:7169. Applegate and Lagarias seek a
1
(cid:25)
lower bound for (cid:13) which holds in(cid:12)nitely often. Using the well-known fact that
| T(k)(2k | 1)=3k |         |              |                     |     |     |                |
| ------- | ----- | ------- | ------------ | ------------------- | --- | --- | -------------- |
|         |       | 1 (see, | for example, | Kuttler[44](1994)), |     |     | they note that |
| (cid:0) |       | (cid:0) |              |                     |     |     |                |
log2+log3
|     |     | (cid:13)(2k | 1)  |     |     | 3:729: |     |
| --- | --- | ----------- | --- | --- | --- | ------ | --- |
(log2)2
|     |     |     | (cid:0) (cid:21) |     | (cid:25) |     |     |
| --- | --- | --- | ---------------- | --- | -------- | --- | --- |
Theygoontoshowthattherearein(cid:12)nitelymanyconvergingnwhoseones-ratio
| is at least | 14=29,hence | giving | the lower | bound |     |     |     |
| ----------- | ----------- | ------ | --------- | ----- | --- | --- | --- |
29
|     |     | (cid:13)(n) |                 |        |          | 6:14316 |     |
| --- | --- | ----------- | --------------- | ------ | -------- | ------- | --- |
|     |     |             | (cid:21) 29log2 | 14log3 | (cid:25) |         |     |
(cid:0)
for in(cid:12)nitely many n. Though the proof involves an extensive computational
search on the Collatz tree to depth 60, the authors note with surprise that the
| probabilistic                                             | averageof | (cid:13)(n) | { approximately |     | 6.95212{ |     | was not attained. |
| --------------------------------------------------------- | --------- | ----------- | --------------- | --- | -------- | --- | ----------------- |
| Roosendaal[65](2003)de(cid:12)nesafunctionwhichhecallsthe |           |             |                 |     |          |     | residueof anum-   |
ber x ZZ+, denoted Res(x). Suppose x is a convergent C-trajectory with E
2
even terms and O odd terms before reaching one. Then the residue is de(cid:12)ned
as
2E
|     |     |     | Res(x):= |     | :   |     |     |
| --- | --- | --- | -------- | --- | --- | --- | --- |
x3O
Roosendall notes that Res(993) = 1:253142:::, and that this is the highest
x<232. ZZ+.
| residue attained |     | for all | He  | conjectures | that | this | holds for all x |
| ---------------- | --- | ------- | --- | ----------- | ---- | ---- | --------------- |
2
| Zarnowski[89](2001) |              |         | recasts the 3x+1 | problem  |     | as one | with Markovchains. |
| ------------------- | ------------ | ------- | ---------------- | -------- | --- | ------ | ------------------ |
| Let g be            | the slightly | altered | function         |          |     |        |                    |
|                     |              |         | 3x+1             | x 1 (mod | 2); | x>1    |                    |
|                     |              |         | 2                | (cid:17) |     |        |                    |
|                     |              | g(x)=8  | x                | x 0 (mod | 2)  |        |                    |
|                     |              |         | >>>< 2           | (cid:17) |     |        |                    |
1 x=1;
>>>:
e the column vector whos e nth entry is one and all other entries zero,and the
n
| transition | matrix | P be de(cid:12)ned | by  |              |     |     |     |
| ---------- | ------ | ------------------ | --- | ------------ | --- | --- | --- |
|            |        |                    |     | 1 if g(i)=j; |     |     |     |
|            |        |                    | P = |              |     |     |     |
ij
|     |     |     | 8   | 0 otherwise. |     |     |     |
| --- | --- | --- | --- | ------------ | --- | --- | --- |
<
Thisgivesacorrespondencebetweeng(k)(n)andeTPk,andthe3x+1Problem
|     |     |     | :   |     |     | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
is true if
|     |     |     | Pk  | =[1 0 | 0                     |     |     |
| --- | --- | --- | --- | ----- | --------------------- | --- | --- |
|     |     |     | lim |       | ];                    |     |     |
|     |     |     | k!1 |       | (cid:1)(cid:1)(cid:1) |     |     |

9
12
|     |     |     |     | 40  | 26  |     |
| --- | --- | --- | --- | --- | --- | --- |
|     | 84  | 85  | 128 |     |     |     |
|     | 42  |     | 64  | 20  | 13  | 6   |
|     | 21  |     | 32  | 10  |     | 3   |
|     |     |     | 16  | 5   |     |     |
8
4
2
1
|     |     | Figure | 2: The Collatz | graph. |     |     |
| --- | --- | ------ | -------------- | ------ | --- | --- |
|     | 1 0 |        |                |        |     |     |
where and represent constant column vectors. Zarnowski goes on to show
that the structure of a certain generalized inverse X of I P encodes the total
(cid:0)
ZZ+.
| stopping | times of        |                 |                 |       |                  |           |
| -------- | --------------- | --------------- | --------------- | ----- | ---------------- | --------- |
| For      | pictorial       | representations | of stopping     | times | for an extension | of T, see |
| Dumont   | and Reiter[29]. |                 |                 |       |                  |           |
| 2.3      | The Collatz     | Graph           | and Predecessor |       | Sets             |           |
The topic of stopping times is intricately linked with the Collatz tree orCollatz
graph, the directedgraphwhoseverticesarepredecessorsof oneviathe mapT.
| It is depicted | in Figure | 2.3. |     |     |     |     |
| -------------- | --------- | ---- | --- | --- | --- | --- |
ThestructureoftheCollatzgraphhasattractedsomeattention. Andaloro[4](2002)
studiedresultsabouttheconnectednessofsubsetsoftheCollatzgraph. Urvoy[79](2000)

10
provedthat the Collatz graphis non-regular,in the sense that it does not have
a decidablemonadic secondordertheory;this isrelated to the workof Conway
| mentioned | in Section   | 4.  |      |          |               |                  |     |
| --------- | ------------ | --- | ---- | -------- | ------------- | ---------------- | --- |
| Instead   | of analyzing | how | fast | iterates | approach one, | one may consider | the |
setof numberswhich approachagivennumbera,that is, the predecessor set of
a:
|     | P   | (a):= | b ZZ+ | :T(k)(b)=a | for some | k ZZ+ |     |
| --- | --- | ----- | ----- | ---------- | -------- | ----- | --- |
|     | T   | f     | 2     |            |          | 2 g   |     |
Since such sets are obviously in(cid:12)nitely large, one may measure those terms in
| the predecessor | set | not exceeding |       | a given | bound x, that | is, |     |
| --------------- | --- | ------------- | ----- | ------- | ------------- | --- | --- |
|                 |     | Z             | (x):= | n P     | (a):n x       | :   |     |
|                 |     |               | a     | jf 2 T  | (cid:20)      | gj  |     |
The size of Z (x) was (cid:12)rst studied by Crandall[26](1979), who provedthe exis-
a
| tence of some | c>0 | such | that |     |     |     |     |
| ------------- | --- | ---- | ---- | --- | --- | --- | --- |
(x)>xc;
|               |            | Z   | 1     | x su(cid:14)ciently | large.         |              |       |
| ------------- | ---------- | --- | ----- | ------------------- | -------------- | ------------ | ----- |
| Wirsching[87, | p.4](1998) |     | notes | that this           | result extends | to Z (x) for | all a |
a
6(cid:17)
0mod3. Usingthetree-searchmethodofCrandall,Sander[67](1990)gaveaspe-
ci(cid:12)c lower bound, c=0:25, and Applegate and Lagarias[6](1995) extended this
to c=0:643. Using functional di(cid:11)erence inequalities, Krasikov[41](1989) intro-
ducedadi(cid:11)erentapproachandobtainedc=3=7 0:42857. Wirsching[85](1993)
(cid:25)
used the same approach to obtain c = 0:48. Applegate and Lagarias[7](1995)
(x)>x0:81,
superseded these results with Z 1 for su(cid:14)ciently large x, by enhanc-
ing Krasikov’s approach with nonlinear programming. Recently, Krasikov and
| Lagarias[42](2002) |     | streamlined | this | approachto | obtain |     |     |
| ------------------ | --- | ----------- | ---- | ---------- | ------ | --- | --- |
(x)>x0:84;
|     |     | Z 1 |     | x su(cid:14)ciently | large: |     |     |
| --- | --- | --- | --- | ------------------- | ------ | --- | --- |
Wirsching[87](1998)haspushedthesetypesofresultsinadi(cid:11)erentdirection.
ZZ+
Onaseeminglydi(cid:11)erentcourse,forj;k letR j;k denotethesetof allsums
2
of the form
|     |     | 2(cid:11)0 | +2(cid:11)13+2(cid:11)232+ |     | +2(cid:11)j3j |     |     |
| --- | --- | ---------- | -------------------------- | --- | ------------- | --- | --- |
(cid:1)(cid:1)(cid:1)

11
| where j+k |          | (cid:11) >            | >(cid:11) | 0. The   | size | of R satis(cid:12)es |     |     |     |
| --------- | -------- | --------------------- | --------- | -------- | ---- | -------------------- | --- | --- | --- |
|           |          | 0                     |           | j        |      | j;k                  |     |     |     |
|           | (cid:21) | (cid:1)(cid:1)(cid:1) |           | (cid:21) |      |                      |     |     |     |
j+k+1
|     |     |     |     | R = |     | :   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
j;k
|     |     |     |     | j j 0 | j+1 | 1   |     |     |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
|     |     |     |     | @     |     | A   |     |     |     |
To maximize the size, one has R = (2j). Wirsching posed the following
|     |     |     |     | j(cid:0)1;j |     | j   |     |     |     |
| --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- |
|     |     |     |     | j           | j   |     |     |     |     |
\covering conjecture": there is a constant K > 0 such that for every j;l ZZ+
2
| we have | the implication |     |     |     |     |     |     |     |     |
| ------- | --------------- | --- | --- | --- | --- | --- | --- | --- | --- |
R K 2 3l(cid:0)1 = R covers the prime residue classes to modulus3l:
| j(cid:0)1;j     |         |              |            | j(cid:0)1;j |     |             |               |        |     |
| --------------- | ------- | ------------ | ---------- | ----------- | --- | ----------- | ------------- | ------ | --- |
| j j(cid:21)     | (cid:1) | (cid:1)      | )          |             |     |             |               |        |     |
| This conjecture |         | implies      | a stronger | version     | of  | the earlier | inequalities: |        |     |
|                 |         |              |            | Z a (ax)    |     |             |               |        |     |
|                 | liminf  |              | inf        |             | >0  | for         | any (cid:14)  | (0;1): |     |
|                 | x!1     |              |            | x(cid:14)   |     |             | 2             |        |     |
|                 |         |  a6(cid:17)0 | mod        | 3           | !   |             |               |        |     |
Wirsching argues that, intuitively, the sums of mixed powers can be seen as
| accumulated | non-linearities |                |                   | occuring | when       | iterating      | the map | T.                |        |
| ----------- | --------------- | -------------- | ----------------- | -------- | ---------- | -------------- | ------- | ----------------- | ------ |
| A large     | part            | of Wirsching’s |                   | book     | [87](1998) | concerns       | a       | (cid:12)ner study | of the |
| predecessor | sets            | using          | the functions     |          |            |                |         |                   |        |
| e (k;a)=    |                 | b              | ZZ+ :T(k+l)(b)=a; |          | k          | even iterates, | l odd   | iterates          | :      |
l
|                |         | jf 2       |     |           |     |     |     |     | gj  |
| -------------- | ------- | ---------- | --- | --------- | --- | --- | --- | --- | --- |
| De(cid:12)ning | the nth | estimating |     | series as |     |     |     |     |     |
1
|     |     |     | s n (a):= | e l (n+ | llog | (3=2) | ;a); |     |     |
| --- | --- | --- | --------- | ------- | ---- | ----- | ---- | --- | --- |
|     |     |     |           |         | b    | 2     | c    |     |     |
X l=1
| Wirsching | provesthe |     | implication |     |              |          |          |      |              |
| --------- | --------- | --- | ----------- | --- | ------------ | -------- | -------- | ---- | ------------ |
| s         | (a)       |     |             | x   | log (cid:12) |          |          |      |              |
| liminf    | n >0=     |     | Z (x)       | C   | 2            | for some | constant | C >0 | and large x: |
a
| n!1 | (cid:12)n | )   |     | (cid:21) a        |     |     |     |     |     |
| --- | --------- | --- | --- | ----------------- | --- | --- | --- | --- | --- |
|     |           |     |     | (cid:16) (cid:17) |     |     |     |     |     |
Sincee (k;a)dependsonaonlythroughitsresidueclasstomodulo3l,Wirsching
l
considersthefunctionse l (k; )whosedomainisZZ 3 ,thegroupof3-adicintegers.
(cid:1)
Since e (k;a) = 0 whenever l 1 and 3a, the set e (k; ) : l 1;k 0 is
| l   |     |     |     |          |     |     | l         |          |            |
| --- | --- | --- | --- | -------- | --- | --- | --------- | -------- | ---------- |
|     |     |     |     | (cid:21) | j   |     | f (cid:1) | (cid:21) | (cid:21) g |
ZZ(cid:3)
a family of functions on the compact topological group of invertible 3-adic
3
integers. This application of 3-adic integers to the 3x+1 Problem was (cid:12)rst
seen in Wirsching[86](1994), and similar analysis was also done by Applegate

12
andLagarias[8](1995). Thefunctionse (k; )areintegrablewith respecttoZZ(cid:3)’s
l (cid:1) 3
unique normalized Haar measure, yielding the 3-adic average
1 k+l
e(cid:22)(k):= e (k;a)da= :
l l 2 3l(cid:0)1 0 1
ZZZ(cid:3)
3 (cid:1)
l
@ A
Several results follow with this approach, including
1
liminf s (a)da>0;
n!1 2n ZZZ(cid:3)
3
n
implying that every predecessor set P (a) with a 0 mod 3 has positive
T
6(cid:17)
density.
3 Representations of Iterates of a 3 x + 1 Map
The oft-cited result in this area is due to Bo(cid:127)hm and Sontacchi[14](1978): the
3x+1 problem is equivalent to showing that each n ZZ+ may be written as
2
m(cid:0)1
1
n= 2vm 3m(cid:0)k(cid:0)12vk
3m (cid:0) !
k=0
X
where m ZZ+ and 0 v < v < v are integers. Similar results were
0 1 m
2 (cid:20) (cid:1)(cid:1)(cid:1)
obtained by Amigo(cid:19)[2, Prop.4.2](2001).
Sinai[70](2003) studies the function F on the set de(cid:12)ned as
u
= 1 + (cid:0); (cid:6)1 =6ZZ+ 1:
u f g[u [u u (cid:6)
Let k ;k ;:::;k ZZ+ and (cid:15) = 1. Then the set of x (cid:15) to which one can
1 2 m
2 (cid:6) 2 u
apply F(k1)F(k2) F(km) is an arithmetic progression
(cid:1)(cid:1)(cid:1)
(cid:27)(k1;k2;:::;km;(cid:15)) = 6 (2k1+k2+(cid:1)(cid:1)(cid:1)+km +q )+(cid:15)
m
f (cid:1) g
for some q
m
such that 1 q
m
2k1+k2+(cid:1)(cid:1)(cid:1)+km. Moreover,
(cid:20) (cid:20)
F(k1)F(k2) F(km)((cid:27)(k1;k2;:::;km;(cid:15)))= 6 (3mp+r)+(cid:14)
(cid:1)(cid:1)(cid:1) f (cid:1) g
for some r and (cid:14) satisfying 1 r 3m, (cid:14) = 1. Results in this spirit may
(cid:20) (cid:20) (cid:6)
be found in Andrei et al.[5](2000) and Kuttler[44](1994). Sinai uses this result

13
to obtain some distributional information regarding trajectories of F. Let 1
(cid:20)
m M, x and
0
(cid:20) 2u
m log(F(m)(x )) log(x )+m(2log2 log3)
0 0
! = (cid:0) (cid:0) :
M pM
(cid:16) (cid:17)
If 0 t 1, then !(t) behaves like a Wiener trajectory.
(cid:20) (cid:20)
RelatedtotheseresultsistheconnectionmadeinBlecksmithetal.[13](1998)
betweenthe3x+1problemand3-smoothrepresentationsofnumbers. Anumber
n ZZ+ has a 3-smooth representation if and only if there exist integers a
i
2 f g
and b such that
i
f g
k
n= 2ai3bi; a >a > >a 0; 0 b <b < <b :
1 2 k 1 2 k
(cid:1)(cid:1)(cid:1) (cid:21) (cid:20) (cid:1)(cid:1)(cid:1)
i=1
X
Note the similarity with the terms considered by Wirsching in the last section.
These numbers were studied at least as early as Ramanujan. A 3-smooth rep-
resentation of n is special of level k if
n=3k+3k(cid:0)12a1 + +3 2ak(cid:0)1 +2ak
(cid:1)(cid:1)(cid:1) (cid:1)
in which every power of 3 appears up to 3k. For a (cid:12)xed k, each n has at most
one such representation { see Lagarias[46](1990), who credits the proof to Don
Coppersmith. Blecksmith et al. then o(cid:11)er the reader to prove that m ZZ+
2
iterates to 1 under C if and only if there are integers e and f such that the
positive integer n = 2e 3fm has a special 3-smooth representation of level
(cid:0)
k =f 1. The choice of e and f is not unique, if it exists.
(cid:0)
4 Reduction to Residue Classes and Other Sets
Once one is convinced that the 3x+1 problem is true, a natural approach is
to (cid:12)nd subsets S ZZ+ such that proving the conjecture on S implies it is true
(cid:26)
on ZZ+. It is obvious this holds if S = x : x 3 mod 4 since numbers in
f (cid:17) g
the other residue classes decrease after one or two iterations. Puddu[63](1986)
and Cadogan[19](1984) showed that this works if S = x : x 1 mod 4 .
f (cid:17) g
The work of Bo(cid:127)hm and Sontacchi[14](1978) implies that m odd T-iterates of x

14
|     | 0   |     |     |     |     | 0   |     | 1   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
|     |     |     |     |     |     | 3   |     | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1
|     | Figure | 3: Dynamics | of  | Integers | (a) mod | 3 and | (b) | mod 4. |     |
| --- | ------ | ----------- | --- | -------- | ------- | ----- | --- | ------ | --- |
equals (3=2)m(x+1) 1, hence odds must eventually become even. Coupling
(cid:0)
this with the dynamics of integers in ZZ (see Figure 3b) implies both S = x:
4
f
x 1 mod 4 and S = x : x 2 mod 4 are su(cid:14)cient. Similarly, Figure
| (cid:17) | g   |     | f   | (cid:17) | g   |     |     |     |     |
| -------- | --- | --- | --- | -------- | --- | --- | --- | --- | --- |
3a indicates S = x : x 1 mod 3 or S = x : x 2 mod 3 su(cid:14)ce.
|     |     | f   | (cid:17) | g   |     | f   | (cid:17) | g   |     |
| --- | --- | --- | -------- | --- | --- | --- | -------- | --- | --- |
Andaloro[3](2000) has improved these to S = x:x 1 mod 16 . All of these
|     |     |     |     |     | f   | (cid:17) |     | g   |     |
| --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- |
sets have an easily computed positive density, the lowest being Andaloro’s set
S at1=16. KorecandZnam[40](1987)signi(cid:12)cantlyimprovethisbyshowingthe
su(cid:14)ciency of the set S = x : x a mod pn where p is an odd prime, a is a
|                      |     |     | f      | (cid:17) | g                          |     |     |            |     |
| -------------------- | --- | --- | ------ | -------- | -------------------------- | --- | --- | ---------- | --- |
| primitiverootmodp2,p |     |     |        | ZZ+.     | Thissethasdensityp(cid:0)n |     |     |            |     |
|                      |     |     | a,andn |          |                            |     |     | whichcanbe |     |
|                      |     |     | 6j     | 2        |                            |     |     |            |     |
made arbitrarilysmall. In a similar vein, Yang[88](1998) provedthe su(cid:14)ciency
of the set
10
|     |     |          | n:n 3+   | (4k | 1) mod  | 22k+2 |          |     |     |
| --- | --- | -------- | -------- | --- | ------- | ----- | -------- | --- | --- |
|     |     |          | (cid:17) | 3   | (cid:0) |       |          |     |     |
|     |     | (cid:26) |          |     |         |       | (cid:27) |     |     |
for any (cid:12)xed k ZZ+. Korec and Znam also claim to have a su(cid:14)cient set with
2
density zero, but details were not provided. To this end, a recent result of
Monks[57](2002) is noteworthy. The last section showed how di(cid:14)cult it is to
(cid:12)nd a usable closed form expression for T(k)(x). If the \+1" was omitted from
|                 |     |            | T(k)(x) |     | 3mx=2k, |       |     |               |     |
| --------------- | --- | ---------- | ------- | --- | ------- | ----- | --- | ------------- | --- |
| the iterations, |     | this would | yield   |     | =       | where | m   | is the number | of  |
odd terms in the (cid:12)rst k iterations of x. Monks[57](2002) has proven that there
are in(cid:12)nitely many \linear versions" of the 3x+1 problem. An example given

15
is the map
1
n if 11n
|     |     |     | 11  | j   |     |
| --- | --- | --- | --- | --- | --- |
8
|     |     |     | 136n if | 15n and NOTA |     |
| --- | --- | --- | ------- | ------------ | --- |
>>>>>>>>>>>>>>>>>>>>>>>>< 1 5
j
5
|     |     |     | n i   | f 1 7 n a n d N | O T A |
| --- | --- | --- | ----- | --------------- | ----- |
|     |     |     | 1 7   | j               |       |
|     |     |     | 4 n i | f 5 n a n d N O | T A   |
5
j
|     |     |       | 2 6 n i                     | f 2 1 n a n d N | O T A |
| --- | --- | ----- | --------------------------- | --------------- | ----- |
|     |     | R(n)= | 2 1                         | j               |       |
|     |     |       | 7 n i                       | f 1 3 n a n d N | O T A |
|     |     |       | 1 3                         | j               |       |
|     |     |       | 1n if                       | 7n and NOTA     |       |
|     |     |       | >>>>>>>>>>>>>>>>>>>>>>>>: 7 | j               |       |
3 3
|     |     |     | n i   | f 4 n a n d N O | T A |
| --- | --- | --- | ----- | --------------- | --- |
|     |     |     | 4     | j               |     |
|     |     |     | 5 n i | f 2 n a n d N O | T A |
2
j
|     |     |     | 7 n o | t h e r w is e |     |
| --- | --- | --- | ----- | -------------- | --- |
where NOTA means \none of t h e ab o v e " co n d it io ns hold. Monks shows the
3x+1problemistrueifandonlyifforeverypositiveintegerntheR-orbitof2n
contains2. TheproofusesConway’sFractranlanguage[25](1987)whichConway
used[24](1972)toprovetheexistenceofasimilarmapwhoselong-termbehavior
on the integerswasalgorithmicallyundecidable. Connecting this materialback
to su(cid:14)cient sets, one notes that the density of the set 2n : n ZZ+ is zero
f 2 g
| (albeit, | one has a much | more | complicated | map). |     |
| -------- | -------------- | ---- | ----------- | ----- | --- |
5 Cycles
Studying the structure of any possible cycles of T has receivedmuch attention.
| Letting          | (cid:10) be a cycle | of T, | and (cid:10) | , (cid:10) denote | the odd and even terms |
| ---------------- | ------------------- | ----- | ------------ | ----------------- | ---------------------- |
|                  |                     |       | odd          | even              |                        |
| in (cid:10), one | may rearrangethe    |       | equation     |                   |                        |
|                  |                     |       | x=           | T(x)              |                        |
|                  |                     |       | x2(cid:10)   | x2(cid:10)        |                        |
|                  |                     |       | X            | X                 |                        |
to obtain
|          |                                |                 | x=             | x + (cid:10) odd     | :   |
| -------- | ------------------------------ | --------------- | -------------- | -------------------- | --- |
|          |                                |                 |                | j                    | j   |
|          |                                | x2 (cid:10)even | x2 (cid:10)odd |                      |     |
|          |                                | X               | X              |                      |     |
| This was | noted by Chamberland[21](1999) |                 |                | and Monks[57](2002). |     |
Usingmodulararithmetic,Figure3indicatesthedynamicsofintegersunder
T both in ZZ and ZZ . Since no cycles may have all of its elements of the form
3 4

16
0 mod 3, 0 mod 4, or 3 mod 4, the (cid:12)gures imply that no integer cycles (except
0 ) have elements of the form form 0 mod 3. Also, the number of terms in
f g
a cycle congruent to 1 mod 4 equals the number congruent to 2 mod 4. This
| analysis | was presented |        | by Chamberland[21](1999). |     |               |     |          |        |             |
| -------- | ------------- | ------ | ------------------------- | --- | ------------- | --- | -------- | ------ | ----------- |
| An early | cycles        | result | concerns                  | a   | special class | of  | T-cycles | called | circuits. A |
circuit is a cycle which may be written as k odd elements followed by l even
elements. Davison[27](1976) showed that there is a one-to-one correspondence
| between | circuits | and | solutions | (k;l;h) | in positive | integers |     | such that |     |
| ------- | -------- | --- | --------- | ------- | ----------- | -------- | --- | --------- | --- |
|         |          |     | (2k+l     | 3k)h=2l |             |          |     |           |     |
|         |          |     |           |         |             | 1:       |     |           | (1) |
|         |          |     |           | (cid:0) |             | (cid:0)  |     |           |     |
It waslatershownusing continuedfractionsandtranscendentalnumbertheory
(seeSteiner[71](1977),Rozier[66](1990))thatequation(1)hasonlythe solution
| (1;1;1).          | This implies |     | that 1;2            | is the | only circuit.             |     |     |      |       |
| ----------------- | ------------ | --- | ------------------- | ------ | ------------------------- | --- | --- | ---- | ----- |
|                   |              |     | f                   | g      |                           |     |     |      |       |
| For generalcycles |              |     | of T, Bo(cid:127)hm | and    | Sontacchi[14](1978)showed |     |     | that | x ZZ+ |
2
| isinann-cycleofT |     | ifandonlyifthereareintegers0 |     |     |     |     | v          | v                                                | v =n |
| ---------------- | --- | ---------------------------- | --- | --- | --- | --- | ---------- | ------------------------------------------------ | ---- |
|                  |     |                              |     |     |     |     | (cid:20) 0 | (cid:20) 1 (cid:20)(cid:1)(cid:1)(cid:1)(cid:20) | m    |
such that
m(cid:0)1
1
|     |     |     | x=  |         | 3m(cid:0)k2vk |     |     |     |     |
| --- | --- | --- | --- | ------- | ------------- | --- | --- | --- | --- |
|     |     |     |     | 2n 3m   |               |     |     |     |     |
|     |     |     |     | (cid:0) | k=0           |     |     |     |     |
X
| A similar         | result     | is derived | by              | B. Seifert[68](1988). |           |              |            |     |             |
| ----------------- | ---------- | ---------- | --------------- | --------------------- | --------- | ------------ | ---------- | --- | ----------- |
| Eliahou[30](1993) |            |            | has given       | some                  | strong    | results      | concerning | any | non-trivial |
| cycle (cid:10) of | T. Letting |            | (cid:10) denote | the                   | odd terms | in (cid:10), | he showed  |     |             |
0
|     |     |     |          | 1          | (cid:10)          |          | 1   |          |     |
| --- | --- | --- | -------- | ---------- | ----------------- | -------- | --- | -------- | --- |
|     |     | log | 3+       |            | j j               | log      | 3+  |          | (2) |
|     |     |     | 2        |            |                   | 2        |     |          |     |
|     |     |     |          | M (cid:20) | (cid:10) (cid:20) |          | m   |          |     |
|     |     |     | (cid:18) | (cid:19)   | j o j             | (cid:18) |     | (cid:19) |     |
where m and M are the smallest and largest terms in (cid:10). Note that for \large"
| cycles this | implies |     |     |     |     |     |     |     |     |
| ----------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:10)
|     |     |     |     | j j      | log 2 3: |     |     |     |     |
| --- | --- | --- | --- | -------- | -------- | --- | --- | --- | --- |
|     |     |     |     | (cid:10) | (cid:25) |     |     |     |     |
|     |     |     |     | j 0 j    |          |     |     |     |     |
Eliahou uses this in conjunction with the Diophantine approximation of log 3
2
m>240
| and the numerical |     | bound    |                              | to  | show that |     |     |     |     |
| ----------------- | --- | -------- | ---------------------------- | --- | --------- | --- | --- | --- | --- |
|                   |     | (cid:10) | =301994a+17087915b+85137581c |     |           |     |     |     |     |
j j
where a;b;c are nonnegative integers, b 1 and ac = 0. Similar results were
(cid:21)
found by Chisala[22](1994) and Halbeisen and Hungerbu(cid:127)hler[35](1997). This

17
approach was pushed the farthest by Tempkin and Arteaga[75](1997). They
| tighten | the relations |          | in (2) and                        | use | a better lower | bound | on m to obtain |
| ------- | ------------- | -------- | --------------------------------- | --- | -------------- | ----- | -------------- |
|         |               | (cid:10) | =187363077a+272500658b+357638239c |     |                |       |                |
j j
| where | a;b;c | are nonnegative |     | integers, | b 1 and | ac=0. |     |
| ----- | ----- | --------------- | --- | --------- | ------- | ----- | --- |
(cid:21)
Itisnotapparenthowtheeven-odddissectionofacycleusedintheseresults
maybeextendedtoa(cid:12)nerdissectionofthetermsinacycle,say,mod4. Related
to this, Brox[17](2000) hasproventhat there are(cid:12)nitely manycycles such that
|       |                 |     |        | (cid:27) 1 <2log((cid:27) | 1 +(cid:27) | 3 )       |             |
| ----- | --------------- | --- | ------ | ------------------------- | ----------- | --------- | ----------- |
| where | (cid:27) equals | the | number | of terms                  | in a cycle  | congruent | to i mod 4. |
i
T
| 6   | Extending |     | to  | Larger | Spaces |     |     |
| --- | --------- | --- | --- | ------ | ------ | --- | --- |
A common problem-solving technique is to imbed a problem into a largerclass
of problems and use techniques appropriate to that new space. Much work has
beendonealongtheselinesforthe 3x+1problem. Thesubsequentsubsections
| detail | work | done in  | increasingly | larger | spaces. |     |     |
| ------ | ---- | -------- | ------------ | ------ | ------- | --- | --- |
| 6.1    | The  | Integers | ZZ           |        |         |     |     |
The (cid:12)rst natural extension of T is to all of ZZ. The de(cid:12)nition of T su(cid:14)ces to
cover this case. One soon (cid:12)nds three new cycles: 0 , 5; 7; 10 , and the
|     |     |     |     |     |     | f g | f(cid:0) (cid:0) (cid:0) g |
| --- | --- | --- | --- | --- | --- | --- | -------------------------- |
long cycle
|     |          | 17; 25; | 37;             | 55; 82; | 41; 61;         | 91;             | 136; 68; 34 :     |
| --- | -------- | ------- | --------------- | ------- | --------------- | --------------- | ----------------- |
|     | f(cid:0) | (cid:0) | (cid:0) (cid:0) | (cid:0) | (cid:0) (cid:0) | (cid:0) (cid:0) | (cid:0) (cid:0) g |
Thesenewcyclescouldalsobeobtained(withoutminussigns)ifoneconsidered
T0(n)
the map de(cid:12)ne = T( n), which corresponds to the \3x 1" problem.
|     |     |     | (cid:0) | (cid:0) |     |     | (cid:0) |
| --- | --- | --- | ------- | ------- | --- | --- | ------- |
It is conjectured that these cycles are all the cycles of T on ZZ. This problem
| was considered |     | by Seifert[68](1988). |     |     |     |     |     |
| -------------- | --- | --------------------- | --- | --- | --- | --- | --- |

18
| 6.2 | Rational | Numbers |     | with | Odd | Denominators |     |     |     |
| --- | -------- | ------- | --- | ---- | --- | ------------ | --- | --- | --- |
Just as the study of the \3x-1" problem of the last subsection is equivalent to
ZZ(cid:0),
the 3x+1 problem on Lagarias[46](1990) has extended the 3x+1 to the
| rationals | by considering |     | the class | of  | maps |     |     |     |     |
| --------- | -------------- | --- | --------- | --- | ---- | --- | --- | --- | --- |
3x+k
|     |     |     |      |     | x   | 1 (mod   | 2)  |     |     |
| --- | --- | --- | ---- | --- | --- | -------- | --- | --- | --- |
|     |     | T   | (x)= |     | 2   | (cid:17) |     |     |     |
|     |     |     | k    | 8   |     |          |     |     |     |
|     |     |     |      |     | x x | 0 (mod   | 2)  |     |     |
< 2
(cid:17)
positive k 1 mod 6 with:(x;k) = 1. He has shown that cycles for T
|     | (cid:17) (cid:6) |     |     |     |     |     |     |     | k   |
| --- | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- |
correspond to rational cycles x=k for the 3x+1 function T. Lagarias proves
thereareintegercyclesofT forin(cid:12)nitelymanyk(withestimatesonthenumber
k
of cycles and bounds on their lengths) and conjectures that there are integer
cycles for all k. Halbeisen and Hungerbu(cid:127)hler[35](1997) derived similar bounds
| as Eliahou[30](1993) |          | on  | cycle  | lengths  | for rational | cycles. |     |     |     |
| -------------------- | -------- | --- | ------ | -------- | ------------ | ------- | --- | --- | --- |
| 6.3                  | The Ring | of  | 2-adic | Integers |              |         |     |     |     |
ZZ
2
The next extension is to the ring ZZ 2 of 2-adic integers consisting of in(cid:12)nite
| binary | sequences | of the | form |     |     |     |     |     |     |
| ------ | --------- | ------ | ---- | --- | --- | --- | --- | --- | --- |
1
|     |     | a=a | +a  | 2+a | 22+ | =   | a 2j |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
|     |     |     | 0   | 1   | 2   |     | j    |     |     |
(cid:1)(cid:1)(cid:1)
j=0
X
where a j 0;1 for all non-negative integers j. Congruence is de(cid:12)ned by
2 f g
| a a | mod 2. |     |     |     |     |     |     |     |     |
| --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
0
(cid:17)
| Chisala[22](1994) |     | extends |     | C to | ZZ but | then restricts |     | his attention | to the |
| ----------------- | --- | ------- | --- | ---- | ------ | -------------- | --- | ------------- | ------ |
2
rationals. He derives interesting restrictions on rational cycles, for example, if
| m is the | least element |     | of a positive |     | rational | cycle, then |     |     |     |
| -------- | ------------- | --- | ------------- | --- | -------- | ----------- | --- | --- | --- |
dml og23e
|     |     |     |     | m>2 | m   | 3:  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:0)
| A more | developed | extension |          | of  | T, initiated | by Lagarias[45](1985), |          |         | de(cid:12)nes |
| ------ | --------- | --------- | -------- | --- | ------------ | ---------------------- | -------- | ------- | ------------- |
|        |           |           |          |     |              | a=2                    | if a     | 0 mod 2 |               |
|        | T :ZZ     | ZZ        | ; T(a):= |     |              |                        | (cid:17) |         |               |
|        |           | 2 ! 2     |          |     | 8            |                        |          |         |               |
|        |           |           |          |     | (3a+1)=2     |                        | if a     | 1 mod 2 |               |
|        |           |           |          |     | <            |                        | (cid:17) |         |               |
:

19
It has been shown (see Mathews and Watts[52](1984) and Mu(cid:127)ller[59](1991))
that the extended T is surjective, not injective, in(cid:12)nitely many times di(cid:11)er-
entiable, not analytic, measure-preserving with respect to the Haar measure,
and strongly mixing. Similar results concerning iterates of T may be found in
Lagarias[45](1985), Mu(cid:127)ller[59](1991),[60](1994) and Terras[77](1976). De(cid:12)ning
| the shift | map (cid:27) :ZZ | ZZ as |     |     |     |
| --------- | ---------------- | ----- | --- | --- | --- |
|           |                  | 2 2   |     |     |     |
!
|     |     |     | x(cid:0)1 | x 1 (mod | 2)  |
| --- | --- | --- | --------- | -------- | --- |
2
|     |     | (cid:27)(x)= |     | (cid:17) | ;   |
| --- | --- | ------------ | --- | -------- | --- |
8
|     |     |     | x   | x 0 (mod | 2)  |
| --- | --- | --- | --- | -------- | --- |
|     |     |     | < 2 | (cid:17) |     |
Lagarias[45](1985) proved that:T is conjugate to (cid:27) via the parity vector map
| (cid:8)(cid:0)1 :ZZ | ZZ de(cid:12)ned | by  |     |     |     |
| ------------------- | ---------------- | --- | --- | --- | --- |
|                     | 2 ! 2            |     |     |     |     |
1
|     |     | (cid:8)(cid:0)1(x)= |     | 2k (Tk(x) |     |
| --- | --- | ------------------- | --- | --------- | --- |
|     |     |                     |     | mod       | 2); |
k=0 X
that is, (cid:8) T (cid:8)(cid:0)1 = (cid:27). Bernstein[11](1994) gives an explicit formula for the
(cid:14) (cid:14)
| inverse | conjugacy        | (cid:8), namely |                       |                    |                                         |
| ------- | ---------------- | --------------- | --------------------- | ------------------ | --------------------------------------- |
|         |                  |                 |                       | 1 1                | 1                                       |
|         | (cid:8)(2d0 +2d1 | +2d2            | + )=                  | 2d0 2d1            | 2d2                                     |
|         |                  |                 | (cid:1)(cid:1)(cid:1) | (cid:0)3 (cid:0) 9 | (cid:0) 27 (cid:0)(cid:1)(cid:1)(cid:1) |
where 0 d < d < d < :::. He also shows that the 3x+1 problem is
|     | 0   | 1 2 |     |     |     |
| --- | --- | --- | --- | --- | --- |
(cid:20)
equivalent to having ZZ+ (cid:8) 1ZZ . Letting Q denote the set of rationals
|     |     | (cid:26) | 3   | odd |     |
| --- | --- | -------- | --- | --- | --- |
whosereducedformhasanodd(cid:0)den(cid:1)ominator,BernsteinandLagarias[12](1996)
proved that the 3x+1 problem has no divergent orbits if (cid:8)(cid:0)1(Q ) (Q ).
odd odd
(cid:26)
RecentdevelopmentsalongtheselineshavebeenmadebyMonksandYazinski[58](2002).
Since Hedlund[36](1969) proved that the automorphism group of (cid:27) is simply
Aut((cid:27))= id;V , whereid isthe identity mapand V(x)= 1 x, Monksand
|          | f g                     |          |     |     | (cid:0) (cid:0) |
| -------- | ----------------------- | -------- | --- | --- | --------------- |
| Yazinski | de(cid:12)ne a function | (cid:10) | as  |     |                 |
(cid:8)(cid:0)1:
|     |     |     | (cid:10)=(cid:8) | V                 |     |
| --- | --- | --- | ---------------- | ----------------- | --- |
|     |     |     |                  | (cid:14) (cid:14) |     |
Wethenhavethat(cid:10)istheuniquenontrivialautoconjugacyofthe3x+1map,i.e.
(cid:10) T =T (cid:10)and(cid:10)2 =id. Coupledwith the resultsof BernsteinandLagarias,
| (cid:14) | (cid:14) |     |     |     |     |
| -------- | -------- | --- | --- | --- | --- |
the authors show that three statements are equivalent: (cid:8)(cid:0)1(Q ) (Q ),
odd odd
(cid:26)
(cid:10)(Q ) (Q ), and no rational 2-adic integer has a divergent T-trajectory.
| odd | (cid:26) odd |     |     |     |     |
| --- | ------------ | --- | --- | --- | --- |

20
MonksandYazinskialsoextendtheresultsofEliahou[30](1993)andLagarias[45](1985)
concerning the density of \odd" points in an orbit. Let (cid:20) (x) denote the num-
n
Q
ber of ones in the (cid:12)rst n-digits of the parity vector x. If x odd eventually
2
| enters an | n-periodic |     | orbit, | then |            |     |       |     |     |
| --------- | ---------- | --- | ------ | ---- | ---------- | --- | ----- | --- | --- |
|           |            |     | ln(2)  |      | (cid:20) n | (x) | ln(2) |     |     |
lim
|     |     | ln(3+1=m) |     | (cid:20)n!1 |     | n (cid:20) | ln(3+1=M) |     |     |
| --- | --- | --------- | --- | ----------- | --- | ---------- | --------- | --- | --- |
where m;M are the least and greatest cyclic elements in the eventual cycle. If
| x Q | diverges, | then |     |     |     |     |     |     |     |
| --- | --------- | ---- | --- | --- | --- | --- | --- | --- | --- |
odd
2
|     |     |     |     | ln(2) |          | (cid:20) n (x) |     |     |     |
| --- | --- | --- | --- | ----- | -------- | -------------- | --- | --- | --- |
|     |     |     |     |       | liminf   |                | :   |     |     |
|     |     |     |     | ln(3) | (cid:20) | n              |     |     |     |
n!1
| Monks | and Yazinski |     | de(cid:12)ne | another | extension | of  | T, namely | (cid:24) :ZZ | ZZ as |
| ----- | ------------ | --- | ------------ | ------- | --------- | --- | --------- | ------------ | ----- |
|       |              |     |              |         |           |     |           | 2            | 2     |
!
|     |     |     |              |     | (cid:10)(x) x | 1 (mod   | 2)  |     |     |
| --- | --- | --- | ------------ | --- | ------------- | -------- | --- | --- | --- |
|     |     |     | (cid:24)(x)= |     |               | (cid:17) |     |     |     |
8
|     |     |     |     |     | x x | 0 (mod | 2)  |     |     |
| --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- |
|     |     |     |     | <   | 2   |        |     |     |     |
(cid:17)
and prove that the 3x+1 problem is equivalent to having the number one in
:
| the (cid:24)-orbit | of  | every    | positive. |     |     |        |     |     |     |
| ------------------ | --- | -------- | --------- | --- | --- | ------ | --- | --- | --- |
| 6.4 The            |     | Gaussian | Integers  |     | and | ZZ [i] |     |     |     |
2
| Joseph[38](1998) |     | extends | T   | further | to Z | [i], de(cid:12)ning | T~  | as  |     |
| ---------------- | --- | ------- | --- | ------- | ---- | ------------------- | --- | --- | --- |
2
|     |     |     |     |     | (cid:11)=2; | if  | (cid:11) [0] |     |     |
| --- | --- | --- | --- | --- | ----------- | --- | ------------ | --- | --- |
2
|     |     |     | 8   | (3(cid:11)+1)=2; |     | if  | (cid:11) [1] |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | ------------ | --- | --- |
T~((cid:11))=>>>>>><
2
|     |     |     |     | (3(cid:11)+i)=2; |     | if  | (cid:11) [i] |     |     |
| --- | --- | --- | --- | ---------------- | --- | --- | ------------ | --- | --- |
2
|     |     |     |      | (3(cid:11)+1+i)=2; |     | if  | (cid:11) [1+i] |     |     |
| --- | --- | --- | ---- | ------------------ | --- | --- | -------------- | --- | --- |
|     |     |     | >>>> |                    |     |     | 2              |     |     |
where [x] denotes the equiv >>: alence class of x in ZZ [i ]=2ZZ [i]. Joseph shows that
|     |     |     |     |     |     |     | 2   | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
T~ is not conjugate to T T via a ZZ -module isomorphism, but is topologically
|     |     |     | (cid:2) |     | 2   |     |     |     |     |
| --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- |
conjugatetoT T. Arguingakintoresultsofthelastsubsection,Josephshows
(cid:2)
that T~ is chaotic (in the sense of Devaney). Kucinski[43](2000) studies cycles
T~
| of Joseph’s | extension |      | restricted |     | to the | Gaussian | integers | ZZ[i]. |     |
| ----------- | --------- | ---- | ---------- | --- | ------ | -------- | -------- | ------ | --- |
| 6.5 The     |           | Real | Line       | lR  |        |          |          |        |     |
A further extension of T to the real line lR is interesting in that it allows
tools from the study of iterating continuous maps. In an unpublished paper,

21
Tempkin[76](1993) studies what is geometrically the simplest such extension:
the straight-line extension to the Collatz function C:
C(x); x ZZ
L(x) = 2
8
C( x )+(x x )(C( x ) C( x )); x ZZ
< b c (cid:0)b c d e (cid:0) b c 62
: (5n 2)x+n(10n 3); x [2n 1;2n]
= (cid:0) (cid:0) (cid:0) 2 (cid:0) :
8
(5n+4)x n(10n+7); x [2n;2n+1]
< (cid:0) 2
Tempkinprovestha:toneachinterval[n;n+1],n ZZ+,Lhasperiodicpointsof
2
every possible period. Capitalizing on the fact that iterates of piecewise linear
functionsarepiecewiselinear,healsoshowsthateveryeventuallyperiodicpoint
of L is rational, every rational is either eventually periodic or divergent, and
rationals of the form k=5 with k 0 mod 5 are divergent.
6(cid:17)
Tempkin also mentions a smooth extension to C, namely
7x+2 5x+2
E(x):= + cos((cid:25)(x+1))
4 4
but conducts no speci(cid:12)c analysis with it. Chamberland[20](1996) studies a
similar extension to T:
x (cid:25)x 3x+1 (cid:25)x
f(x) := cos2 + sin2
2 2 2 2
1 (cid:16) 2x(cid:17)+1 (cid:16) (cid:17)
= x+ cos((cid:25)x):
4 (cid:0) 4
Chamberland shows that any cycle on ZZ+ must be locally attractive. By also
showingthat the Schwarzianderivative of f is negativeon lR+, this implies the
long-termdynamics of almost all points coincides with the long-term dynamics
of the critical points. One quickly (cid:12)nds that there are two attracting cycles,
A := 1;2 ; A := 1:192531907:::;2:138656335::: :
1 2
f g f g
Chamberland conjectures that these are the only two attractive cycles of f
on lR+. This is equivalent to the 3x + 1 problem. It is also shown that a
monitonically increasing divergent orbit exists. Chamberland compacti(cid:12)es the
map via the homeomorphism (cid:27)(x) = 1=x on [(cid:22) ; ) ((cid:22) is the (cid:12)rst positive
1 1
1

22
| Figure | 4: Julia | set of | Chamberland’s |     | map extended | to  | the complex | plane |
| ------ | -------- | ------ | ------------- | --- | ------------ | --- | ----------- | ----- |
(cid:12)xed point of the map f), yielding a dynamically equivalent map h de(cid:12)ned on
[0;(cid:22) 1 ] as
4x
|     |     |       |                               |     | ; x    | (0;(cid:22) | 1 ] |     |
| --- | --- | ----- | ----------------------------- | --- | ------ | ----------- | --- | --- |
|     |     | h(x)= | 4+x(cid:0)(2+x)cos((cid:25)x) |     |        | 2           | :   |     |
|     |     |       | 8                             |     | 0; x=0 |             |     |     |
<
Lastly, Chamberland makes statements regarding any general extension of f:
:
it must have 3-cycle, a homoclinic orbit (snap-back repeller), and a monoton-
ically increasing divergent trajectory. To illustrate how chaos (cid:12)gures into this
extension,KenMonksreplacedxwithzinChamberland’smapandnumerically
| generated | the (cid:12)lled-in | Julia | set. | A portion | of the | set is indicated |     | in Figure 4. |
| --------- | ------------------- | ----- | ---- | --------- | ------ | ---------------- | --- | ------------ |
Inamorerecentpaper,DumontandReiter[28](2003)producesimilarresults
| for the real | extension |     |     |     |     |     |     |     |
| ------------ | --------- | --- | --- | --- | --- | --- | --- | --- |
1
|     |     | f(x):= | 3sin2((cid:25)x=2)x+sin2((cid:25)x=2) |     |     |     | :   |     |
| --- | --- | ------ | ------------------------------------- | --- | --- | --- | --- | --- |
2
|     |     |     | (cid:16) |     |     |     | (cid:17) |     |
| --- | --- | --- | -------- | --- | --- | --- | -------- | --- |
The authors have produced several other extensions, as well as (cid:12)gures repre-
| senting stopping |     | times; | see Dumont | and | Reiter[29](2001). |     |     |     |
| ---------------- | --- | ------ | ---------- | --- | ----------------- | --- | --- | --- |
BorovkovandPfeifer[15](2000)alsoshowthatanycontinuousextensionofT
has periodic orbits of every period by arguing that the map is turbulent: there
| exist compact | intervals |     | A and A | such | that A | A =f(A | )   | f(A ). |
| ------------- | --------- | --- | ------- | ---- | ------ | ------ | --- | ------ |
|               |           |     | 1       | 2    | 1      | 2      | 1   | 2      |
|               |           |     |         |      | [      |        | \   |        |

23
| 6.6 | The Complex | PlaneCl |     |     |
| --- | ----------- | ------- | --- | --- |
Letherman, Schleicher and Wood[50](1999) o(cid:11)er the next re(cid:12)nement of this
| approach: | they extend | T to the complex | plane with |     |
| --------- | ----------- | ---------------- | ---------- | --- |
|           | z 1         | 1                | 1 1        |     |
f(z):= + (1 cos((cid:25)z)) z+ + cos((cid:25)z) sin((cid:25)z)+h(z)sin2((cid:25)z):
|     | 2 2 (cid:0) | 2                 | (cid:25) 2 (cid:0) |          |
| --- | ----------- | ----------------- | ------------------ | -------- |
|     |             | (cid:18) (cid:19) | (cid:18)           | (cid:19) |
Note that the (cid:12)rst two terms (with z replaced by x) match Chamberland’s
extension. The clear dynamic advantage of this new function is that the set of
criticalpointsonthe reallineisexactlyZZ. TheyimproveChamberland’sresult
ZZ+,
by showing that on [n;n+1], with n there is a Cantorset of points that
2
diverge monotonically. On the complex plane, Letherman et al. use techniques
of complex dynamics to derive results about Fatou components. In particular,
they show that no integer is in a Baker domain (domain at in(cid:12)nity). One
concludes then that any integer either belongs to a super-attracting periodic
| orbit or          | a wandering | domain. |                  |     |
| ----------------- | ----------- | ------- | ---------------- | --- |
| 7 Generalizations |             | of      | 3 x + 1 Dynamics |     |
There have been many investigations of maps which have similar dynamics to
T but are not extensions of T. Here one is usually changing the function, as
| opposed | to last section | where the space | was extended. |     |
| ------- | --------------- | --------------- | ------------- | --- |
BelagaandMignotte[10](1998)consideredthe\3x+d"problem,andconjec-
ture that for anyodd d 1and not divisible by three, all integerorbits enter
(cid:21)(cid:0)
a (cid:12)nite set (hence every orbit is eventually periodic). Note that the \3x 1"
(cid:0)
problemisequivalenttothe3x+1problemonthenegativeintegers,considered
| in the previous | section. |     |     |     |
| --------------- | -------- | --- | --- | --- |
Anotherobviousgeneralizationistheclassof\qx+1"problems. Steiner[72,
73](1981) extended his cycle results and showed that for q = 5, there is only
one non-trivialcircuit (13 208 13), while q =7 hasno non-trivialcircuits.
|     |     | ! ! |     |     |
| --- | --- | --- | --- | --- |
Francoand Pomerance[32](1995) showedthat if q is a Wieferich number2, then
ZZ+
some x never iterates to one. Crandall[26](1978) conjectured that this is
2
2AnoddintegerqiscalledaWieferichnumberif2l(q)(cid:17)1modq2,wherel(q)istheorder

24
true for any odd q 5. Wirsching[87](1998) o(cid:11)ers a heuristic argument using
(cid:21)
p-adic averages that for q 5, the qx+1 problem admits either a divergent
(cid:21)
| trajectory        | or in(cid:12)nitely-many |     |          | di(cid:11)erent | periodic        | orbits. |        |     |
| ----------------- | ------------------------ | --- | -------- | --------------- | --------------- | ------- | ------ | --- |
| Mignosi[55](1995) |                          |     | looked   | at a related    | generalization, |         | namely |     |
|                   |                          |     |          | (cid:12)n       | n               | 1 (mod  | 2)     |     |
|                   |                          |     | T (n)=   | d e             | (cid:17)        |         |        |     |
|                   |                          |     | (cid:12) | 8               |                 |         |        |     |
|                   |                          |     |          | x               | n               | 0 (mod  | 2)     |     |
|                   |                          |     |          | < 2             | (cid:17)        |         |        |     |
for any (cid:12) > 1 and r lR. T:he case (cid:12) = 3=2 is equivalent to T. Mignosi
2
conjectures that for any (cid:12) >1, there are (cid:12)nitely many periodic orbits. This is
proven for (cid:12) =p2 and a hueristic argument is made that this conjecture holds
| for almost | all (cid:12) | (1;2). | Brocco[16](1995) |     | modi(cid:12)es |     | the map to |     |
| ---------- | ------------ | ------ | ---------------- | --- | -------------- | --- | ---------- | --- |
2
|     |     |     |      | (cid:11)n+r | n   | 1 (mod   | 2)  |     |
| --- | --- | --- | ---- | ----------- | --- | -------- | --- | --- |
|     |     | T   | (n)= | d           | e   | (cid:17) |     |     |
(cid:11);r
|     |     |     |     | 8 x | n   | 0 (mod | 2)  |     |
| --- | --- | --- | --- | --- | --- | ------ | --- | --- |
|     |     |     |     | < 2 |     |        |     |     |
(cid:17)
for1<(cid:11)<2. Heshowsforhi:smapthatthe Mignosi’sconjectureisfalse ifthe
interval ((r 1)=((cid:11) 1);r=((cid:11) 1)) contains an odd integer and (cid:11) is a Salem
|           | (cid:0) | (cid:0)   |     | (cid:0)        |     |           |                   |      |
| --------- | ------- | --------- | --- | -------------- | --- | --------- | ----------------- | ---- |
| number or | a PV    | number3   | .   |                |     |           |                   |      |
| Matthews  | and     | Watts[52, |     | 53](1984,1985) |     | deal with | multiple-branched | maps |
of the form
|     |     |     |        | m i x r | i    |          |     |     |
| --- | --- | --- | ------ | ------- | ---- | -------- | --- | --- |
|     |     |     | T(x):= | (cid:0) | ; if | x i mod  | d   |     |
|     |     |     |        | d       |      | (cid:17) |     |     |
whered 2isaninteger,m 0 ;m 1 ;:::;m d(cid:0)1 arenon-zerointegers,andr 0 ;r 1 ;r d(cid:0)1
| (cid:21) |     |     |     |     |     |     |     | 2   |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- |
ZZ such that r im mod d. They mirror their earlier results (seen in the
i i
(cid:17)
last section) by extending this map to the ring of d-adic integers and show it
is measure-preserving with respect to the Haar measure. Information about
divergent trajectories may be found in Leigh[49](1986) and Buttsworth and
Matthews[18](1990). Ergodic properties of these maps has been studied by
Venturini[80, 82, 83](1982,1992,1997). An encapsulating result of [83](1997)
of 2 in the multiplicative group (ZZ=qZZ). Wiefereich numbers have density one in the odd
numbers.
3ASalemnumberisarealalgebraicnumbergreaterthan1allofwhoseconjugateszsatisfy
jzj(cid:20)1,withatleastoneconjugate satisfyingjzj=1. APisot-Vijayaraghavan (PV) number
| isarealalgebraicnumbergreaterthan1allofwhoseconjugates |     |     |     |     |     |     | z satisfyjzj<1. |     |
| ------------------------------------------------------ | --- | --- | --- | --- | --- | --- | --------------- | --- |

25
essentially claims that the condition m m m < 1 gives \converging"
|     |     |     |     |     |     | 0 1                   | d(cid:0)1 |     |     |     |
| --- | --- | --- | --- | --- | --- | --------------------- | --------- | --- | --- | --- |
|     |     |     |     |     | j   | (cid:1)(cid:1)(cid:1) |           | j   |     |     |
behavior, while divergent orbits may occur if m m m > 1. A special
|     |     |     |     |     |     |     | j 0 1 | (cid:1)(cid:1)(cid:1) d(cid:0)1 | j   |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | ------------------------------- | --- | --- |
classofthesemaps{knownasHassefunctions,whichare\closer"tothe3x+1
map T { have been studied by Allouche[1](1979), Heppner[37](1978), Garcia
and Tal[33](1999) and Mo(cid:127)ller[56](1978), with similar results. A recent survey
of these generalized mappings { with many examples { has been written by
Matthews[54](2002).
| Seemingly |     | farther | removed | from | the | 3x + | 1 problem |     | are results due | to  |
| --------- | --- | ------- | ------- | ---- | --- | ---- | --------- | --- | --------------- | --- |
Stolarsky[74](1998) who completely solves a problem of \similar appearance."
First, recall Beatty’s Theorem which states that if (cid:11);(cid:12) > 1 are irrational and
| satisfy | 1=(cid:11)+1=(cid:12) | =1, | then      | the sets |       |     |              |     |     |     |
| ------- | --------------------- | --- | --------- | -------- | ----- | --- | ------------ | --- | --- | --- |
|         |                       | A=  | n(cid:11) | :n       | ZZ+ ; | B = | n(cid:12) :n | ZZ+ |     |     |
|         |                       |     | fb        | c 2      | g     | fb  | c            | 2   | g   |     |
ZZ+.
form a partition of If (cid:11)=(cid:30):=(1+p5)=2, we have (cid:12) =(cid:30)2 =(3+p5)=2.
| Stolarsky | considers |     | the map |     |     |     |     |     |     |     |
| --------- | --------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
m (cid:30)2
|     |     |     |       |     |              | +1; | m   | A   |     |     |
| --- | --- | --- | ----- | --- | ------------ | --- | --- | --- | --- | --- |
|     |     |     | f(m)= |     | dd(cid:30)2e | e   | 2   | :   |     |     |
|     |     |     |       | 8   | m            | ;   | m   | B   |     |     |
|     |     |     |       | <   | d(cid:30)2e  |     |     |     |     |     |
2
Heprovesthatf admitsauniqueperiodicorbit,namely 3;7 . De(cid:12)ningb(n)=
:
|     |     |     |     |     |     |     |     | f   | g   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ZZ+
n(cid:12) , the set b(k)(3) : k { which has density zero { characterizes the
| b c |     | f   |     | 2 g |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
eventually periodic points. All other positive integers have divergent orbits.
The symbolic dynamics are simple: any trajectory has an itinerary of either
| Bl(AB)1 |     | Bl(AB)kA1 |     |          |          |     |     |     |     |     |
| ------- | --- | --------- | --- | -------- | -------- | --- | --- | --- | --- | --- |
|         | or  |           |     | for some | integers | k;l | 0.  |     |     |     |
(cid:21)
8 Miscellaneous
Margensternand Matiyasevich[51](1999)haveencoded the 3x+1problem as a
logicalproblemusingoneuniversalquanti(cid:12)erandseveralexistentialquanti(cid:12)ers.
| Speci(cid:12)cally,theyshowedthatT(m)(2a)=bforsomem |     |     |     |     |     |     |     | ZZ+ |     |     |
| --------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ifandonlyifthere
2
| exist w;p;r;s |     | ZZ+ | such          | that a;b | w and    |     |     |     |         |     |
| ------------- | --- | --- | ------------- | -------- | -------- | --- | --- | --- | ------- | --- |
|               |     | 2   |               |          | (cid:20) |     |     |     |         |     |
|               |     |     | 4(w+1)(p+r)+1 |          |          | pw  |     | rw  |         |     |
|               |     | 0   |               |          | 10       |     | 10  | 1   | (cid:2) |     |
|               |     |     |               | p+r      |          | s   |     | t   |         |     |
|               |     | @   |               |          | A@       |     | A@  | A   |         |     |

26
|     | 2w+1 | 2s+2t+r+b((4w+3)(p+r)+1) |                    |     |     |     |           |
| --- | ---- | ------------------------ | ------------------ | --- | --- | --- | --------- |
| 0   | 10   |                          |                    |     |     |     | 1 (cid:2) |
|     | w    |                          | 3a+(4w+4)(3t+2r+s) |     |     |     |           |
| @   | A@   |                          |                    |     |     |     | A         |
|     | p+r  |                          | 3a+(4w+4)(3t+2r+s) |     |     |     |           |
1 mod 2:
| 0   | 10  |     |     |     |     |     | 1 (cid:17) |
| --- | --- | --- | --- | --- | --- | --- | ---------- |
p 2s+2t+r+b((4w+3)(p+r)+1)
| @     | A@                   |     |     |      |                 |         | A                  |
| ----- | -------------------- | --- | --- | ---- | --------------- | ------- | ------------------ |
| Gluck | and Taylor[34](2002) |     |     | have | studied another | \global | statistic" besides |
the total stopping time function (cid:27) (n). If (cid:27) (a ) = p under the map C, the
|         |                          |     |      | 1      | 1                         | 1     |     |
| ------- | ------------------------ | --- | ---- | ------ | ------------------------- | ----- | --- |
| authors | de(cid:12)ne a function4 |     | A as |        |                           |       |     |
|         |                          |     |      | a a    | +a a +                    | +a a  |     |
|         |                          | A(a | )=   | 1 2    | 2 3 (cid:1)(cid:1)(cid:1) | p 1 : |     |
|         |                          |     | 1    | a2+a2+ | +a2                       |       |     |
|         |                          |     |      | 1      | 2 (cid:1)(cid:1)(cid:1)   | p     |     |
where a ;a ;:::;a are the consecutive C-iterates of a . For any odd m > 3,
|           | 2 3          | p   |           |          |           | 1   |     |
| --------- | ------------ | --- | --------- | -------- | --------- | --- | --- |
| they show | that         |     |           |          |           |     |     |
|           |              |     |           | 9        | 5         |     |     |
|           |              |     |           | <A(m)<   | :         |     |     |
|           |              |     |           | 13       | 7         |     |     |
| Moreover, | these bounds |     | are sharp | since    |           |     |     |
|           |              |     |           |          | 4n 1      | 9   |     |
|           |              |     | lim       | A        | (cid:0) = |     |     |
|           |              |     | n!1       |          | 3         | 13  |     |
|           |              |     |           | (cid:18) | (cid:19)  |     |     |
and
2k(23k(cid:0)1
|     |     |     |       |     | +1) | 5   |     |
| --- | --- | --- | ----- | --- | --- | --- | --- |
|     |     |     | lim A |     |     | = : |     |
|     |     |     |       |     | 3k  | 7   |     |
|     |     |     | k!1   |     | !   |     |     |
Gluck and Taylor also produce a normalized histogramof A forvalues between
220and220+20001,anditsrandomizedcounterpart.
Thesetwohistogramsbear
aresemblance,hintingatthestochastic/probabilisticapproachtothisproblem.
Acknowledgement: The author is grateful to Je(cid:11) Lagarias and Ken Monks
for sharing some the most recent developments on this problem, and to Ken
| Monks | and Toni Guillamon |     | i Grabolosa |     | for many | helpful | suggestions. |
| ----- | ------------------ | --- | ----------- | --- | -------- | ------- | ------------ |
References
[1] J.-P.Allouche. Surlaconjecturede\Syracuse-Kakutani-Collatz". S(cid:19)eminairedeTh(cid:19)eorie
| desNombres,1978{1979, |     |     | Exp.No.9,15pp.,CNRS,Talence,1979. |     |     |     |     |
| --------------------- | --- | --- | --------------------------------- | --- | --- | --- | --- |
4GluckandTaylorused
|     |     | thesymbolC |     | fortheirnewfunction; |     | toavoidconfusionwiththe |     |
| --- | --- | ---------- | --- | -------------------- | --- | ----------------------- | --- |
CollatzfunctionC,IamusingthesymbolA.

27
[2] J.M. Amigo. Accelerated Collatz Dynamics. Centre de Recerca Matema(cid:18)tica preprint,
no.474,July2001.
[3] P.Andaloro. On total stopping times under 3x+1 iteration. Fibonacci Quarterly,38,
(2000),73{78.
[4] P. Andaloro. The 3x+1 problem and directed graphs. Fibonacci Quarterly, 40(1),
(2002),43{54.
[5] S.Andrei,M.KudlekandR.S.Niculescu. Some Results on the Collatz Problem. Acta
Informatica,37(2),(2000), 145{160.
[6] D. Applegate and J. Lagarias. Density Bounds for the 3x+1 Problem. I. Tree-search
method. MathematicsofComputation,64,(1995),411{426.
[7] D. Applegate and J. Lagarias. Density Bounds for the 3x+1 Problem. II. Krasikov-
Inequalities. MathematicsofComputation,64,(1995),427{438.
[8] D.ApplegateandJ.Lagarias. The Distributionof 3x+1Trees. ExperimentalMathe-
matics,4(3),(1995),193{209.
[9] D. Applegate and J. Lagarias. Lower Bounds for the Total Stopping Time of 3x+1
Iterates. MathematicsofComputation,72(242),(2002),1035{1049.
[10] E. Belaga and M. Mignotte. Embedding the 3x+1 Conjecture in a 3x+d Context.
ExperimentalMathematics,7(2),(1998),145{151.
[11] D.Bernstein. ANon-iterative2-adicStatementofthe3N+1Conjecture. Proceedings
oftheAmericanMathematicalSociety,121,(1994),405{408.
[12] D. Bernstein and J. Lagarias. The 3x+1 Conjugacy Map. Canadian Journal of
Mathematics,48,(1996),1154{169.
[13] R. Blecksmith, M. McCallum and J. Selfridge. 3-Smooth Representations of Integers.
AmericanMathematicalMonthly,105(6),(1998),529{543.
[14] C. Bo(cid:127)hm and G. Sontacchi. On the Existence of Cycles of given Length in Integer
Sequences like xn+1 = xn=2 if xn even, and xn+1 = 3xn +1 otherwise. Atti della
Accademia Nazionale dei Lincei. Rendiconti. Classe di Scienze Fisiche, Matematiche e
Naturali.SerieVIII,64,(1978),260{264.
[15] K. Borovkov and D. Pfeifer. Estimates for the Syracuse Problem via a Probabilistic
Model. TheoryProbab.Appl.,45,(2000),300{310.

28
[16] S. Brocco. A note on Mignosi’s generalization of the (3X+1)-problem. Journal of
NumberTheory,52(2),(1995),173{178.
[17] T.Brox. CollatzCycleswithFewDescents. ActaArithmetica,92(2),(2000),181{188.
[18] R.ButtsworthandK.Matthews. OnsomeMarkovmatricesarisingfromthegeneralized
Collatz mapping . ActaArithmetica,55(1),(1990),43{57.
[19] C. Cadogan. A Note on the 3x+1 Problem. Caribbean Journal of Mathematics, 3,
(1984),67{72.
[20] M. Chamberland. A Continuous Extension of the 3x+1 Problem to the Real Line.
DynamicsofContinuous,DiscreteandImpulsiveSystems,2,(1996),495{509.
[21] M. Chamberland. Announced at the \Roundatable Discussion", International Confer-
ence onthe CollatzProblemandRelated Topics,August 5-6,1999, Katholische Univer-
sita(cid:127)tEichsta(cid:127)tt,Germany.
[22] B. Chisala. Cycles in Collatz Sequences. Publicationes Mathematicae Debrecen, 45,
(1994),35{39.
[23] K.Conrow. http:==www(cid:0)personal:ksu:edu=~kconrow=gentrees:html.
[24] J. Conway. Unpredictable Iterations. Proceedings of the Number Theory Conference
(UniversityofColorado,Boulder),(1972),49{52.
[25] J.Conway. FRACTRAN: A Simple Universal Programming Language for Arithmetic.
OpenProblemsinCommunicationandComputation(Ed.T.M.CoverandB.Gopinath),
Springer,NewYork,(1987),4{26.
[26] R.E. Crandall. On the \3x+1" Problem. Mathematics of Computation, 32, (1978),
1281{1292.
[27] J. Davison. Some Comments on an Iteration Problem. Proceedings of the Sixth
Manitoba ConferenceonNumericalMathematics,(1976),155{159.
[28] J. Dumont and C. Reiter. Real Dynamics Of A 3-Power Extension Of The 3x+1
Function. DynamicsofContinuous,DiscreteandImpulsiveSystems,(2003),toappear.
[29] J.DumontandC.Reiter. VisualizingGeneralized3x+1FunctionDynamics. Computers
&Graphics,25(5),(2001),883{898.
[30] S. Eliahou. The 3x+1 Problem: New Lower Bounds on Nontrivial Cycle Lengths.
DiscreteMathematics,118,(1993), 45{56.

29
[31] C.J.Everett. IterationoftheNumber-TheoreticFunctionf(2n)=n; f(2n+1)=3n+2.
AdvancesinMathematics,25,(1977),42{45.
[32] Z. Franco and C. Pomerance. On a Conjecture of Crandall concerning the qx+1
Problem. MathematicsofComputation,64(211),(1995),1333{1336.
[33] M.Garcia andF.Tal. A Note on the Generalized 3n+1 Problem. Acta Arithmetica,
90(3),(1999),245{250.
[34] D.Gluck and B.Taylor. A New Statistic for the 3x+1 Problem. Proceedings ofthe
AmericanMathematicalSociety,130(5),(2002), 1293{1301.
[35] L.HalbeisenandN.Hungerbu(cid:127)hler. Optimal Bounds fortheLengthofRational Collatz
Cycles. Acta Arithmetica,78(3),(1997), 227{239.
[36] G. Hedlund. Endomorphisms and Automorphisms of the Shift Dynamical System.
Mathematical SystemsTheory,3,(1969), 320{375.
[37] E. Heppner. Eine Bemerkung zum Hasse-Syracuse Algorithmus. Archiv der Mathe-
matik,31(3),(1978),317{320.
[38] J.Joseph. A Chaotic Extension of the 3x+1 Function to Z2[i]. FibonacciQuarterly,
36(4),(1998),309{316.
[39] I. Korec. A Density Estimate for the 3x+1 Problem. Mathematica Slovaca, 44(1),
(1994),85{89.
[40] I.KorecandS(cid:20).Zna(cid:19)m. ANoteonthe3x+1Problem. AmericanMathematicalMonthly,
94,(1987),771{772.
[41] I.Krasikov. How many numbers satisfythe 3X+1 conjecture? InternationalJournal
ofMathematicsandMathematicalSciences,12,(1989),791{796.
[42] I.KrasikovandJ.Lagarias. Boundsforthe3x+1ProblemusingDi(cid:11)erenceInequalities.
arXiv:math.NT/0205002 v1,April30,2002.
[43] G.Kucinski. Cyclesofthe3x+1MapontheGaussian Integers. PreprintdatedMay,
2000.
[44] J. Kuttler. On the 3x+1 Problem. Advances in Applied Mathematics, 15, (1994),
183{185.
[45] J. Lagarias. The 3x+1 Problem and its Generalizations. American Mathematical
Monthly,92,(1985),1{23.Availableonlineatwww.cecm.sfu.ca/organics/papers.

30
[46] J.Lagarias. TheSetofRationalCyclesforthe3x+1Problem. ActaArithmetica,56,
(1990),33{53.
[47] J. Lagarias and A. Weiss. The 3x+1 Problem; Two Stochastic Models. Annals of
AppliedProbability,2,(1992), 229{261.
[48] J. Lagarias. 3x + 1 Problem Annotated Bibliography.
http://www.research.att.com/~jcl/doc/3x+1bib.ps, July26,1998.
[49] G.M. Leigh. A Markov process underlying the generalized Syracuse algorithm. Acta
Arithmetica,46(2),(1986),125{143.
[50] S. Letherman, D. Schleicher, and R. Wood. The 3n+1-Problem and Holomorphic
Dynamics. ExperimentalMathematics,8(3),(1999),241{251.
[51] M.MargensternandY.Matiyasevich. Abinomial representationofthe3x+1problem.
Acta Arithmetica,91(4),(1999),367{378.
[52] K.MatthewsandA.M.Watts. AGeneralization ofHasse’sGeneralization oftheSyra-
cuse Algorithm. Acta Arithmetica,43(2),(1984),167{175.
[53] K.Matthews and A.M.Watts. A Markov Approach to the generalized Syracuse Algo-
rithm. Acta Arithmetica,45(1),(1985),29{42.
[54] K.Matthews. http:==www:maths:uq:edu:au=~krm,August15,2002.
[55] F. Mignosi. On a generalization of the 3x+1 problem. Journal of Number Theory,
55(1),(1995),28{45.
[56] H.Mo(cid:127)ller. U(cid:127)berHassesVerallgemeinerungdesSyracuse-Algorithmus(KakutanisProb-
lem). Acta Arithmetica,34(3),(1978),219{226.
[57] K. Monks. 3x+1 Minus the +. Discrete Mathematics and Theoretical Computer
Science,5(1),(2002),47{54.
[58] K. Monks and J. Yazinski. The Autoconjugacy of the 3x+1 Function. Discrete
Mathematics,toappear.
[59] H. Mu(cid:127)ller. Das ‘3n+1’ Problem. Mitteilungen der Mathematischen Gesellschaft in
Hamburg,12,(1991),231{251.
[60] H.Mu(cid:127)ller.U(cid:127)bereineKlasse2-adischerFunktionenimZusammenhangmitdem‘3x+1’-
Problem. Abhandlungen aus dem Mathematischen Seminar der Universita(cid:127)t Hamburg ,
64,(1994),293{302.

31
[61] T.OliveiraeSilva. Maximumexcursionandstoppingtimerecord-holders forthe3x+1
| problem:               | computationalresults.               | MathematicsofComputation,68(225),(1999),371{384. |     |
| ---------------------- | ----------------------------------- | ------------------------------------------------ | --- |
| [62] T.OliveiraeSilva. | http:==www:ieeta:pt=~tos=3x+1:html. |                                                  |     |
[63] S. Puddu. The Syracuse Problem (spanish). Notas de la Sociedad de Matemtica de
Chile,5,(1986),199-200.
[64] D.Rawsthorne. ImitationofanIteration. MathematicsMagazine,58,(1985),172{176.
| [65] E.Roosendaal. | http:==personal:computrain:nl=eric=wondrous=. |     |     |
| ------------------ | --------------------------------------------- | --- | --- |
[66] O.Rozier. D(cid:19)emonstration de l’absense de cycles d’une certain forme pour le Probl(cid:18)eme
| de Syracuse.   | Singularit(cid:19)e,1,(1990),9{12. |     |                                    |
| -------------- | ---------------------------------- | --- | ---------------------------------- |
| [67] J.Sander. | On the(3N+1)-Conjecture.           |     | ActaArithmetica,55,(1990),241{248. |
[68] B. Seifert. On the Arithmetic of Cycles for the Collatz-Hasse (‘Syracuse’) Problem.
DiscreteMathematics,68,(1988),293{298.
| [69] D.Shanks. | Comments | on Problem 63-13. | SIAMReview,7,(1965),284{286. |
| -------------- | -------- | ----------------- | ---------------------------- |
[70] Y.Sinai. Statistical (3x+1) - Problem. CommunicationsonPureandAppliedMathe-
| matics,56(7),(2003), |     | 1016{1028. |     |
| -------------------- | --- | ---------- | --- |
[71] R.Steiner. ATheorem ontheSyracuseProblem. ProceedingsoftheSeventhManitoba
ConferenceonNumericalMathematicsandComputing,(1977),553{559.
[72] R. Steiner. On the \QX+1 problem", Q odd. Fibonacci Quarterly, 19(3), (1981),
285{288.
[73] R.Steiner. On the \QX+1 problem", Q odd. II. Fibonacci Quarterly, 19(4), (1981),
293{296.
[74] K. Stolarsky. A Prelude to the 3x+1 Problem. Journal of Di(cid:11)erence Equations and
Applications,4,(1998),451{461.
[75] J. Tempkin and S.Arteaga. Inequalities Involving the Period of a Nontrivial Cycle of
| the 3n+1 | Problem. DraftofCircaOctober |     | 3,1997. |
| -------- | ---------------------------- | --- | ------- |
[76] J.Tempkin. SomePropertiesofContinuousExtensionsoftheCollatzFunction. Draft
ofCircaOctober5,1993.
[77] R. Terras. A Stopping Time Problem on the Positive Integers. Acta Arithmetica, 30,
(1976),241{252.

32
| [78] R.Terras. | OntheExistence | ofa | Density. | Acta | Arithmetica,35,(1979),101{102. |     |     |     |
| -------------- | -------------- | --- | -------- | ---- | ------------------------------ | --- | --- | --- |
[79] T. Urvoy. Regularity of congruential graphs. Mathematical foundations of computer
| science                                                 | 2000 (Bratislava), | 680{689, | Lecture | Notes | in Computer | Science, | 1893, Springer, |     |
| ------------------------------------------------------- | ------------------ | -------- | ------- | ----- | ----------- | -------- | --------------- | --- |
| Berlin,(2000),seealsohttp:==www:irisa:fr=galion=turvoy= |                    |          |         |       |             | .        |                 |     |
[80] G. Venturini. Behavior of the iterations of some numerical functions. (Italian). Is-
| tituto | Lombardo. Accademia |     | di Scienze | e Lettere. | Rendiconti. | Scienze | Matematiche | e   |
| ------ | ------------------- | --- | ---------- | ---------- | ----------- | ------- | ----------- | --- |
Applicazioni.A,116,(1982),115{130.
[81] G.Venturini. Onthe3x+1problem. AdvancesinAppliedMathematics,10(3),(1989),
344{347.
[82] G. Venturini. Iterates of number-theoretic functions with periodic rational coe(cid:14)cients
| (generalization | of the | 3x+1 problem). |     | Studies | inAppliedMathematics, |     | 86(3), (1992), |     |
| --------------- | ------ | -------------- | --- | ------- | --------------------- | --- | -------------- | --- |
185{218.
[83] G.Venturini. On a generalization of the 3x+1 problem. AdvancesinAppliedMathe-
| matics,19(3),(1997), |             | 295{305. |              |     |                                  |     |     |     |
| -------------------- | ----------- | -------- | ------------ | --- | -------------------------------- | --- | --- | --- |
| [84] S.Wagon.        | The Collatz | Problem. | Mathematical |     | Intelligencer,7(1),(1985),72{76. |     |     |     |
[85] G.Wirsching. An Improved Estimate concerning 3n+1Predecessor Sets. ActaArith-
metica,63,(1993),205{210.
[86] G. Wirsching. A Markov Chain underlying the Backward Syracuse Algorithm. Revue
| RoumainedeMath(cid:19)ematiques |     |     | PuresetAppliqu(cid:19)ees,39,(1994),915{926. |     |     |     |     |     |
| ------------------------------- | --- | --- | -------------------------------------------- | --- | --- | --- | --- | --- |
[87] G. Wirsching. The Dynamical System Generated by the 3n+1 Function. Springer,
Heidelberg,(1998)
[88] Z.H.Yang.AnEquivalentSetforthe3x+1Conjecture. JournalofSouthChinaNormal
| University,NaturalScience |     | Edition,no.2,(1998),66{68. |     |     |     |     |     |     |
| ------------------------- | --- | -------------------------- | --- | --- | --- | --- | --- | --- |
[89] R.Zarnowski. Generalized InversesandtheTotalStoppingTimesofCollatzSequences.
LinearandMultilinearAlgebra,49(2),(2001),115{130.