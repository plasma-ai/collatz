1002
raM
8
]TN.htam[
1v4503010/htam:viXra
LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X+1
ITERATES
DAVID APPLEGATE AND JEFFREY C. LAGARIAS
Abstract. Thetotalstoppingtimeσ∞(n)ofapositiveintegernisthemin-
imal number of iterates of the 3x+1 function needed to reach the value
1, and is +∞ if no iterate of n reaches 1. It is shown that are infinitely
manypositiveintegersnhavingafinitetotalstoppingtimeσ∞(n),suchthat
σ∞(n)>6.14316logn.Theproofinvolvesasearchof3x+1treestodepth60,
A heuristic argument suggests that for any constant γ < γ BP ≈ 41.677647,
a search of all 3x+1 trees to sufficient depth could produce a proof that
there are infinitely many n such that σ∞(n) > γlogn. It would require a
verylargecomputationtosearch3x+1treestoasufficientdepthtoproduce
a proof that the expected behavior of a “random” 3x+1 iterate, which is
γ= 2 ≈6.95212, occursinfinitelyoften.
log4/3
AMS Subject Classification (2000): Primary 11B83, Secondary 11Y16,
58F13
1. Introduction
The 3x+1problemconcernsthe behaviorunder iterationofthe 3x+1function
T :Z7→Z given by
n if n≡0 (mod 2)
(1) T(n)= 2
 3n+1 if n≡1 (mod 2)
2

Thenotorious3x+1Conjectureassertsthatforeachn≥1,someiterateT(k)(n)=
1. It has been verified for all n<2.702×1016 by Oliveira e Silva [11], whose sub-
sequent computations have extended this bound to 1.000×1017. The dynamical
Date:March7,2001.
1

2 DAVID APPLEGATE AND JEFFREY C. LAGARIAS
behavior of the 3x+1 function has been extensively studied. It is a determinis-
tic process which nevertheless appears to exhibit a kind of pseudorandom behav-
ior. Surveys on the 3x+1 problem can be found in Lagarias [8], Mu¨ller [10] and
Wirsching [15].
To study the behavior of iterates of the 3x+1 function on the positive integers
quantitatively, we make the following definitions. For each n we call the minimal
k such that T(k)(n) = 1 the total stopping time of n and denote it σ (n), letting
∞
σ (n) = ∞ if it is otherwise undefined. A rescaled version of the total stopping
∞
time, which we call the stopping time ratio γ(n), defined by
σ (n)
(2) γ(n):= ∞ .
logn
A trajectory converges if it has a finite total stopping time, and we consider it to
consist of n and all its iterates up to the first iterate k with T(k)(n)=1. Its parity
sequence v(n) is the zero-one vector of length σ (n) giving the residue (mod 2)
∞
of n and its iterates up to T(k 1)(n). The ones-ratio ρ(v) of a zero-one vector
−
v is the ratio of the number of ones in the vector to its length. By extension
the ones ratio ρ(n) of a convergent trajectory is defined to be the fraction of odd
integers appearing in its parity sequence, i.e. the ones-ratio ρ(v(n)). For example,
the trajectory of n = 3 is (3,5,8,4,2,1), with total stopping time σ (3) = 5,
∞
parity sequence v(3) = (1,1,0,0,0) and ones-ratio ρ(3) = 2 = 0.4. In this case
5
γ(3)= 5 ≈4.5512.
log3
This paper is concerned with rigorous results concerning the behavior of the
stopping time ratio γ(n). It is well known that γ(n) ≥ 1 for all n, and that
log2
equality holds exactly for n = 2k for k ≥ 1. In this paper our object is to get
lower bounds for the stopping time ratio, of the form γ(n)≥ γ, for some constant
γ > 1 , that hold for infinitely many n. We note that study of the size of the
log2
stopping time ratiois essentiallythe same as studying the size ofthe ones-ratio,as
given by the following bounds. For any convergenttrajectory one has
1
(3) γ(n)≥ ,
log2−ρ(n)log3

LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X+1 ITERATES 3
while if ρ(n)≤.61 then, for any positive ǫ,
1
γ(n)≤ +ǫ,
log2−ρ(n)log3
holds provided n is sufficiently large, with n > n (ǫ). (It is believed that the
0
condition ρ(n)≤.61 should hold for all sufficiently large integers, see below, while
to get a uniform bound in terms of ǫ as above, one needs only assume ρ(n)≤c <
0
log2 ≈.63092.)Our actual analysis will be based on study of the ones-ratio.
log3
As background, we review the current conjectures about the size of the stop-
ping time ratio. These conjectures were suggestedby theoretical results provedfor
stochastic models; these models make predictions about the total stopping time
function which successfully match experimental evidence for iterates of the 3x+1
function. Simple models for average-case behavior of the stopping time function
appear in Crandall [7], Lagarias [8], Rawsthorne [12], Lagarias and Weiss [9] and
Borovkov and Pfeifer [6]. These models predict that the average value of γ(n)
should be
2
≈6.95212,
log4/3
which corresponds to a ones-ratio of 1, and that nearly all values of γ(n) should
2
be within O(( 1 )1+ǫ) of this value. This is well supported by experimental
√logn
evidence.
LagariasandWeiss[9]alsodevelopedstochasticmodelstodescribethemaximal
valuesattainedbythetotalstoppingtime. Thesemodelsareareanalyzedusingthe
theory of large deviations. They predict that the limit superior of γ(n) as n →∞
shouldbeacertainconstantγ ≈41.677647,whichcorrespondstoaones-ratioof
BP
about0.609091.(Thisconstantisthesolutiontoacertainfunctionalequationgiven
in[9].) Theoccurrenceofvaluesclosetotheextremaloneareextremelyrareevents
whoseprobabilitycanbeestimatedinthestochasticmodels,see[9,Section6]). For
example, the largest value to be expected for n < 1017 is about 32, and Oliveira
e Silva’s record number is n = 1,008,932,249,296,231 with σ (n) = 1142 and
∞
γ(n) ≈ 33.0558. Backwards search methods have uncovered some larger integers

| 4   |     | DAVID | APPLEGATE | AND JEFFREY | C. LAGARIAS |     |
| --- | --- | ----- | --------- | ----------- | ----------- | --- |
which have larger values of γ(n). V. Vyssotsky [13] found that γ(n)≈35.2789 for
n=37,664,971,860,959,140,595,765,286,740,059,
which has σ (n)=2565. He also found the current recordvalue for γ(n) of about
∞
| 36.40,coming |     | from a | number around | 10110. |     |     |
| ------------ | --- | ------ | ------------- | ------ | --- | --- |
We now turn to the problem considered here, that of obtaining bounds α such
that there are provably infinitely many positive n having γ(n) ≥ γ. The current
best value of α is that associated to the family of numbers n = 2k −1. It is well
known that after k iterations one reaches T(k)(n) = 3k − 1. Since this number
cannot get to 1 any faster than a power of 2 (which in fact occurs for k = 2), one
| obtains | the rigorous |     | lower bound |     |     |     |
| ------- | ------------ | --- | ----------- | --- | --- | --- |
log2+log3
| (4) |     |     | γ(2k−1)≥ |     | ≈3.729. |     |
| --- | --- | --- | -------- | --- | ------- | --- |
(log2)2
Itisexpectedthatthenumbers3k−1
Thiscorrespondstoaonesratioabout0.387.
for most k have iterates behaving like a “random” integer, in which case the lower
bound(4) couldbe significantlyimprovedfor infinitely manyk. However,asfar as
| is currently | known, | it  | could be the | case that | for each ǫ>0 | the bound |
| ------------ | ------ | --- | ------------ | --------- | ------------ | --------- |
1
|     |     |     | (3k−1)<( | +ǫ)log(3k−1), |     |     |
| --- | --- | --- | -------- | ------------- | --- | --- |
σ
|     |     |     | ∞   | log2 |     |     |
| --- | --- | --- | --- | ---- | --- | --- |
holds for all sufficiently largek; if so then (4) couldnot be improvedupon, asymp-
| totically | as k →∞.. |         |             |              |              |             |
| --------- | --------- | ------- | ----------- | ------------ | ------------ | ----------- |
| The       | object    | of this | paper is to | improve this | lower bound, | as follows. |
Theorem 1.1. There exist infinitely many n ≥ 1 having a convergent trajectory
with a ones-ratio of at least 14 ≈ 0.4827. Thus there is an infinite set of positive
29
| integers | n such | that | γ(n) is finite | and |     |     |
| -------- | ------ | ---- | -------------- | --- | --- | --- |
29
| (5) |     |     | γ(n)≥ |     | ≈6.14316. |     |
| --- | --- | --- | ----- | --- | --------- | --- |
29log2−14log3
This result is proved by a study of all 3x+1 trees to depth 60, by extensive
computation, involving paths with up to 29 ones. In the rest of the paper we
describe 3x+1 trees, the form of proof certificates for lower bounds of the kind in
| Theorem | 1.1 and | the | computations. |     |     |     |
| ------- | ------- | --- | ------------- | --- | --- | --- |

|     | LOWER | BOUNDS | FOR | THE TOTAL | STOPPING  | TIME | OF  | 3X+1 ITERATES | 5   |
| --- | ----- | ------ | --- | --------- | --------- | ---- | --- | ------------- | --- |
|     |       |        |     | 2. 3X     | + 1 Trees |      |     |               |     |
The 3x+1 iteration when run backwards from any fixed integer a produces a
| tree | of preimages | of  | a.  |     |     |     |     |     |     |
| ---- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
A 3x+1 treeT (a) is a rooted,labelled tree ofdepth k, representingthe inverse
k
|          | j(a) |            |     |         |             | 1(n) |      |              |     |
| -------- | ---- | ---------- | --- | ------- | ----------- | ---- | ---- | ------------ | --- |
| iterates | T −  | for        | 0≤j | ≤k. The | inverse map | T −  | is   | multivalued: |     |
|          |      |            |     | {2n}    | if n≡0      | or   | 1    | (mod 3),     |     |
|          |      | T( 1)(n)= |     |         |             |      |      |              |     |
|          |      | −          |     |       |             |      |      |              |     |
|          |      |            |     | {2n,2n  | 1} if n≡2   |      | (mod | 3).          |     |
3−

The root node a is at depth 0, and a node labelled n at depth d of the tree is
connected by an edge to a node labelled T(n) at depth d−1 of the tree1. Thus
the depth of a node is the number of edges in a path from it to the root node. As
describedin[8],the nodeslabelledn≡0 (mod 3)giveriseonlytoalinearchainof
nodes labelled n ′ ≡0 (mod 3) at higher levels. It is convenient to remove all such
nodes and study a “pruned” tree T k∗ (n) consisting of nodes n 6≡ 0 (mod 3). That
is,we study the inversemaponthe setofpositive integersn6≡0 (mod 3)givenby
|     |     |           |     | {2n} | if n≡1,4,5 |     | or 7 | (mod 9), |     |
| --- | --- | --------- | --- | ---- | ---------- | --- | ---- | -------- | --- |
|     |     | ( 1)(n)= |     |      |            |     |      |          |     |
T ∗ −

|     |     |     |     | {2n,2n | 1}     |     |        |     |     |
| --- | --- | --- | --- | ------ | ------ | --- | ------ | --- | --- |
|     |     |     |     | 3−     | if n≡2 | or  | 8 (mod | 9). |     |

Figure 1 presents some examples of T (a) and T (a). (Nodes n ≡ 5 (mod 9) are
|     |     |     |     |     | k   | k∗  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
circled to indicate that they have some preimage T 1(n) ≡ 0 (mod 3), and nodes
−
| n≡0 | (mod | 3) are | indicated | with a | square.) |     |     |     |     |
| --- | ---- | ------ | --------- | ------ | -------- | --- | --- | --- | --- |
We assign to each edge of a 3x+1 tree between depth d and d−1 an edge label
0 or 1, which is the value n (mod 2) of the endpoint node at depth d. Traversing
a path from a leaf node labelled n in T (a) at depth d to the root node a, the
k∗
successiveedgelabelsencodetheinitialpartoftheparityvectorv(n)ofn,andthe
zero-one weight vector w(n;a) is the reversal of the vector v(n) to the root and
gives the sequence of edge labels from the root node to the node n. The weight w
ofsuchapathisthesumoftheedgelabelsonthepath,andwesometimessaythat
w(n)
the node n has weight w(n). Note that is the ones-ratio of this vector along
d
1We adopt a convention of “unrolling” any cycles under T, so that the same node label may
| appearatdifferentlevelsofthetreeifacycleispresent,cf. |     |     |     |     |     |     | Figure1. |     |     |
| ----------------------------------------------------- | --- | --- | --- | --- | --- | --- | -------- | --- | --- |

6 DAVID APPLEGATE AND JEFFREY C. LAGARIAS
the path. The max-weight w (a) of a tree T (a) is the largest weight among all
max k∗
paths from a leaf node to the root node. Thus wmax(a) is the maximal ones-ratio
k
among any path in the tree T (a) from a depth k node to the root.
k∗
The structure of a pruned 3x + 1 tree T (a) of depth k is its isomorphism
k∗
class as a rooted, edge-labelled tree. That is, we say that two pruned 3x + 1
trees T (a) and T (b) have the same structure if they are isomorphic as rooted
k∗ k∗
trees by an isomorphism that preserves edge labels. The structure of a “pruned”
3x+1 tree T (a) is completely determined by knowledge of a (mod 3l+2), where
k∗
l = w (a). To demonstrate this, we grow the tree from the root, labelling each
max
new node n (mod 3m), where m is determined recursively, as follows. The root
nodeis assignedm=w (a)+2.Foreachnoden (mod 3m)atleveld,we assert
max
m ≥ 2, and if n ≡ 1,4,5 or 7 (mod 9) there is a single edge labelled 0 to a node
at level d+1 labelled 2n (mod 3m). If n ≡ 2 or 8 (mod 9), there is one node
at depth d+1 as above plus a second edge labelled 1 to a node at depth d+1
labelled (2n−1)/3 (mod 3m 1). Since we started with m = w (a)+2 at the
− max
root node, and since no path has more than w (a) edge labels of 1, the value of
max
theexponentsm staysatleast2allthe wayto,andincluding,the leavesatlevelk.
We can improve on this bound, in one circumstance. We say that a tree T (a)
k∗
is critical at max-weight (or max-level) l if it has max-weight w (a) = l and if
max
16 t t 5 t 4 t 1 64 t 20 t t 6 64 t 20 t
(cid:0) (cid:0)
(cid:0) (cid:0)
(cid:0) (cid:0)
8 t(cid:0) t(cid:0)2 32 t 10 t t 3 32 t 10 t
(cid:0)
(cid:0)
(cid:0)
4 t ✟t 1 16 t
❦
(cid:0)t 16 t t
❦
✟ (cid:0) 5 (cid:0) 5
✟ (cid:0) (cid:0)
✟
✟ (cid:0) (cid:0)
✟
2 t✟ 8 t(cid:0) 8 (cid:0)t
1 t 4 t 4 t
(i) T (1) (ii) T (4) (iii) T (4)
5 5 5∗
Figure 1. 3x+1 trees T (a) and “pruned” 3x+1 tree T (a)
k k∗

|     | LOWER | BOUNDS | FOR | THE TOTAL | STOPPING | TIME OF 3X+1 ITERATES | 7   |
| --- | ----- | ------ | --- | --------- | -------- | --------------------- | --- |
allnodes at depth k−1 have weights w (a)−1 or less in their path to the root.
max
The structure of a critical tree is completely determined by a (mod 3l+1) where
3l+2).
l = w max (a), rather than a (mod The proof is the same as before, noting
thattheexponentm≥2oneverynodeuptoandincludingdepthk−1,butm=1
| may | occur | on some | leaf nodes, | on paths | of weight | exactly w (a). |     |
| --- | ----- | ------- | ----------- | -------- | --------- | -------------- | --- |
max
For trees of depth k one has l ≤ k, and the case l = k is necessarily critical,
so by the discussion above all pruned tree structures T (a) are determined by
k∗
a (mod 3k+1). Thus there are at most 2·3k distinct pruned tree structures T (a)
k∗
of depth k. The actual number R(k) of distinct tree structures is smaller but still
| grows | exponentially |     | in k. |     |     |     |     |
| ----- | ------------- | --- | ----- | --- | --- | --- | --- |
We now suppose givenasdata a congruenceclass a (mod 3l+1), andfromit we
may grow a “pruned” 3x+1 tree with root a to the (unique) depth k at which it
becomes critical with max-weight l. We represent a (mod 3l+1) as a ternary (or
| 3-adic) | vector | c=c(a)=(c |     | ,c ...,c) | of length l+1, | where |     |
| ------- | ------ | --------- | --- | --------- | -------------- | ----- | --- |
|         |        |           |     | 0 1       | l              |       |     |
l
|     |     |     |     | a=(c c | ...c ) = | c 3j, |     |
| --- | --- | --- | --- | ------ | -------- | ----- | --- |
|     |     |     |     | l l    | 1 0 3    | j     |     |
−
Xj=0
with c ∈ {0,1,2}. We label this tree T [l∗] (c). Using the procedure above, we can
j
constructnodelabelsforthistreeconsistingofsuch3-adicvectorsofvariablelength
mateachnode. Figure2illustratesthis, depictingthe “pruned”treeT (4), which
5∗
iscriticalwithmax-weight2,andthesametreeT (011)computedusingrootvalue
[2]
4 (mod 27).
|     | We define | the ones-ratio |     | ρ(c) for | a critical tree | T (c) to be |     |
| --- | --------- | -------------- | --- | -------- | --------------- | ----------- | --- |
[l∗]
l
|     |     |     |     |     | ρ(c):= , |     |     |
| --- | --- | --- | --- | --- | -------- | --- | --- |
k
| where | k is | the depth | of the | tree, and | l is its criticality | level. |     |
| ----- | ---- | --------- | ------ | --------- | -------------------- | ------ | --- |
|       |      |           | 3.     | Lower     | Bound Certificates   |        |     |
We describe afinite setofinformation(“certificates”)thataresufficienttoyield
proofthatthereareinfinitelymanyn≥1havingafinitetotalstoppingtimewhose

8 DAVID APPLEGATE AND JEFFREY C. LAGARIAS
depth
1
128 40 13 5 202 11
0
1
64 20 4 101 02
0
32 10 3 012 01
0
12
16 5 2 121
0
1
8 1 022
0
4 0 011
(i)
T∗
(4) (ii)
T∗
(011)
6 [3]
Figure 2. “Pruned” 3x+1 tree T (c) with c=110, for a=(011) .
[k∗] 3
ones-ratio satisfies the lower bound
(6) ρ(n)≥α .
Definition 3.1. A prefix code C for ternary sequences is a finite set of codewords
c=(c ,c ,... ,c)∈{0,1,2}l+1 of varying lengths l=l(c) having the properties:
0 1 l
(i) If c,c ∈C with c6=c, then c is not a prefix of c or vice-versa.
′ ′ ′
(ii) Any infinite sequence s = (s ,s ,s ,...) ∈ {0,1,2}N0 has an initial segment
1 2 3
(s ,s ,... ,s ) that is a codeword in C.
1 2 l+1
Definition 3.2. A (lower bound) certificate for ones-ratio α consists of:
(i) A finite list C of residue classes a (mod 3l+1) for various lengths, l = l(a),
whichareexhaustive,inthe sensethattheir associatedvectorsc(a), together
with the additional vector c =0, form a (ternary) prefix code.
0
(ii) With each a ∈ C with a (mod 3l+1) is given a critical path vector w(a) ∈
{0,1}k, where k satisfies
l/k≥α ,
suchthatw(a)hasweightatmostl,andifithasweightexactlyl,thenaone
occurs in its last coordinate, and w(a) = w(n;a) for some leaf node of this

|     | LOWER | BOUNDS | FOR   | THE TOTAL | STOPPING |                 | TIME OF | 3X+1 ITERATES | 9   |
| --- | ----- | ------ | ----- | --------- | -------- | --------------- | ------- | ------------- | --- |
|     |       |        | a(mod | 3l+1)     | l        | k critical      | path    |               |     |
|     |       |        |       | 01        | 1        | 2 01            |         |               |     |
|     |       |        |       | 11        | 1        | 2 01            |         |               |     |
|     |       |        |       | 021       | 2        | 6 000101        |         |               |     |
|     |       |        |       | 121       | 2        | 6 000101        |         |               |     |
|     |       |        |       | 0221      | 3        | 9 000001101     |         |               |     |
|     |       |        |       | 1221      | 3        | 9 000001101     |         |               |     |
|     |       |        |       | 02221     | 4        | 12 000100000111 |         |               |     |
|     |       |        |       | 12221     | 4        | 11 00010001011  |         |               |     |
|     |       |        |       | 22221     | 4        | 11 00010001011  |         |               |     |
|     |       |        |       | 02        | 1        | 1 1             |         |               |     |
|     |       |        |       | 12        | 1        | 3 001           |         |               |     |
|     |       |        |       | 22        | 1        | 1 1             |         |               |     |
1.
|     |     |     |     | Table 1. | Certificate | for | ρ=  |     |     |
| --- | --- | --- | --- | -------- | ----------- | --- | --- | --- | --- |
3
|     | 3x+1 | tree, i.e. | w(a) | is a labelled | path | in    | the (3x+1) | tree of a (mod | 3l+1), |
| --- | ---- | ---------- | ---- | ------------- | ---- | ----- | ---------- | -------------- | ------ |
|     | from | the root   | node | to some node  | at   | depth | k.         |                |        |
The certificate vector certifies that the associated critical tree T (c(a)) with max-
[l∗]
| level | l has | depth2 k | with | k ≤k and | has | ones-ratio | l/k | ≥α. |     |
| ----- | ----- | -------- | ---- | -------- | --- | ---------- | --- | --- | --- |
|       |       |          | ′    | ′        |     |            | ′   |     |     |
Asanexample,wepresentinTable1acertificateforlevelα=1/3. Inthistable
3l+1)
the numbers a (mod are represented in their ternary expansion, so form a
suffix code, rather than a prefix code. (The vectors c(a) reverse the order of the
digits.) This certificate has max-weight 4 and max-depth 12, and consists of 12
different trees.
Definition 3.3. Astronglowerboundcertificateforones-ratioαconsistsofafinite
| list | C as above | satisfying:   |     |     |     |     |     |     |     |
| ---- | ---------- | ------------- | --- | --- | --- | --- | --- | --- | --- |
| (i’) | Same       | as (i) above. |     |     |     |     |     |     |     |
3l+1)
(ii’) With each a (mod ∈ C are given two critical path vectors w j (a) ∈
{0,1}kj,
|     |        | with      | weights | l j ≤l,       | respectively, |     | such that | neither is a prefix | of the |
| --- | ------ | --------- | ------- | ------------- | ------------- | --- | --------- | ------------------- | ------ |
|     | other, | and where | k       | and l satisfy |               |     |           |                     |        |
j j
|     |     |     |     |     | l j /k j | ≥α , |     |     |     |
| --- | --- | --- | --- | --- | -------- | ---- | --- | --- | --- |
2A single path is a 3x+1 tree sometimes can be grown to a depth greater than k, from
knowledgeofa(mod 3l+1),aslongasithasweightatmostl,andifexactlyweightlthenithas
aoneinitslastcoordinate.

| 10     | DAVID        | APPLEGATE | AND    | JEFFREY | C. LAGARIAS |                  |          |
| ------ | ------------ | --------- | ------ | ------- | ----------- | ---------------- | -------- |
| and if | w has weight | exactly   | l then | it has  | a 1 in its  | last coordinate, | and each |
j
| w (a) | canbe foundas | a   | labeledpathof |     | lengthk | fromthe rootinthe | 3x+1 |
| ----- | ------------- | --- | ------------- | --- | ------- | ----------------- | ---- |
| j     |               |     |               |     | j       |                   |      |
3l+1).
| tree of | a (mod |     |     |     |     |     |     |
| ------- | ------ | --- | --- | --- | --- | --- | --- |
1
Asanexample,thereexistsastronglowerboundcertificateforα= whichhas
3
max-weight 4 and max-depth 12, the same as the lower bound certificate above,
| but which consists | of 42 | trees. | It appears | in Table | 2 below. |     |     |
| ------------------ | ----- | ------ | ---------- | -------- | -------- | --- | --- |
Theorem 3.1. (i) The existence of a lower bound certificate for ratio α implies:
Given any a≥1 with a6≡0 (mod 3), not in a cycle, there exist infinitely many n
having
| (7) |     |     | T(k)(n)=a |     | ,   |     |     |
| --- | --- | --- | --------- | --- | --- | --- | --- |
for some k ≥1, and such that the ones-ratio ρ(n;a):=ρ(w(n;a)) of the path from
n to a has
| (8) |     |     | ρ(n;a)=l/k≥α |     | ,   |     |     |
| --- | --- | --- | ------------ | --- | --- | --- | --- |
(ii)Theexistenceofastronglowerboundcertificateforones-ratioαimplies: Given
any a ≥ 1 with a 6≡ 0 (mod 3) the number of n ≤ x with T(k)(n) = a for some
| k ≥1 and with      |             |        |              |            |     |     |     |
| ------------------ | ----------- | ------ | ------------ | ---------- | --- | --- | --- |
| (9)                |             |        | ρ(n;a)=l/k≥α |            | ,   |     |     |
| is at least c(a)xδ | for certain | c(a)>0 | and          | δ =δ(a)>0. |     |     |     |
Proof. (i) Since a is not in a cycle, all the nodes in the (infinite) “pruned” 3x+1
| tree T (n) with | root node | a have | distinct | values. |     |     |     |
| --------------- | --------- | ------ | -------- | ------- | --- | --- | --- |
∗
{0,1}N0
We can find an infinite path s = (s 1 ,s 2 ,s 3 ,...) ∈ from the root node
a in T ∗ (a) which contains infinitely many nodes satisfying (8). View a as a 3-adic
| integer, encoded | as  |     |     |     |     |     |     |
| ---------------- | --- | --- | --- | --- | --- | --- | --- |
N0
|     | c(a)=(c |     | ,c ,c | ,c ,...)∈{0,1,2} |     | ;   |     |
| --- | ------- | --- | ----- | ---------------- | --- | --- | --- |
|     |         |     | 0 1 2 | 3                |     |     |     |
in whichc 6=0 and c =0 for allsufficiently largej. Then c(a) has a prefix in the
0 j
certificate C, of length l+1, say. By property (ii) of the certificate, there exists a

|     | LOWER | BOUNDS | FOR   | THE TOTAL           | STOPPING | TIME OF 3X+1       | ITERATES | 11  |
| --- | ----- | ------ | ----- | ------------------- | -------- | ------------------ | -------- | --- |
|     | a(mod |        | 3l+1) | l k critical        | path 1   | k critical path    | 2        |     |
|     |       |        |       | 1                   |          | 2                  |          |     |
|     |       |        | 001   | 2 4 0101            |          | 6 010001           |          |     |
|     |       |        | 101   | 2 4 0101            |          | 5 00011            |          |     |
|     |       |        | 201   | 2 5 00011           |          | 6 010001           |          |     |
|     |       |        | 0011  | 3 7 0100101         |          | 8 01000011         |          |     |
|     |       |        | 1011  | 3 7 0100101         |          | 9 010010001        |          |     |
|     |       |        | 2011  | 3 8 01000011        |          | 9 010010001        |          |     |
|     |       |        | 111   | 2 3 010             |          | 3 011              |          |     |
|     |       |        | 211   | 2 3 011             |          | 5 01001            |          |     |
|     |       |        | 0021  | 3 8 00010101        |          | 9 000100011        |          |     |
|     |       |        | 1021  | 3 6 000101          |          | 9 000100011        |          |     |
|     |       | 02021  |       | 4 10 0001010101     |          | 12 000101010001    |          |     |
|     |       | 12021  |       | 4 10 0001010101     |          | 11 00010100011     |          |     |
|     |       | 22021  |       | 4 11 00010100011    |          | 12 000101010001    |          |     |
|     |       |        | 0121  | 3 8 00000111        |          | 9 000101001        |          |     |
|     |       |        | 1121  | 3 7 0001011         |          | 8 00000111         |          |     |
|     |       |        | 2121  | 3 7 0001011         |          | 9 000101001        |          |     |
|     |       | 00221  |       | 4 11 00000100111    |          | 12 000001101001    |          |     |
|     |       | 10221  |       | 4 10 0000011011     |          | 12 000001101001    |          |     |
|     |       | 20221  |       | 4 10 0000011011     |          | 11 00000100111     |          |     |
|     |       | 01221  |       | 4 11 00000110101    |          | 12 000001100011    |          |     |
|     |       | 11221  |       | 4 11 00000110101    |          | 12 000100010101    |          |     |
|     |       | 21221  |       | 4 9 000001101       |          | 12 000100010101    |          |     |
|     |       | 002221 |       | 5 14 00010000011101 |          | 15 000100000110011 |          |     |
|     |       | 102221 |       | 5 12 000100000111   |          | 15 000100010100101 |          |     |
|     |       | 202221 |       | 5 14 00010000011101 |          | 15 000100010100101 |          |     |
|     |       | 12221  |       | 4 11 00010001011    |          | 12 000100000111    |          |     |
|     |       | 22221  |       | 4 11 00010001011    |          | 12 000001001101    |          |     |
|     |       |        | 02    | 1 1 1               |          | 3 001              |          |     |
|     |       |        | 012   | 2 5 00101           |          | 6 000011           |          |     |
|     |       |        | 0112  | 3 7 0010101         |          | 8 00100011         |          |     |
|     |       |        | 1112  | 3 7 0010101         |          | 9 001010001        |          |     |
|     |       |        | 2112  | 3 8 00100011        |          | 9 001010001        |          |     |
|     |       |        | 212   | 2 3 001             |          | 6 000011           |          |     |
|     |       |        | 022   | 2 4 1001            |          | 6 100001           |          |     |
|     |       |        | 122   | 2 2 11              |          | 4 1001             |          |     |
|     |       |        | 222   | 2 2 11              |          | 6 100001           |          |     |
1
|     |     |     | Table | 2. Strong | certificate | for ρ= |     |     |
| --- | --- | --- | ----- | --------- | ----------- | ------ | --- | --- |
3
| path | in the | associated | tree | T [l∗ (c(a)) | from leaf | node n to a with |     |     |
| ---- | ------ | ---------- | ---- | ------------ | --------- | ---------------- | --- | --- |
1]
|     |     |     |     | T(k1)(n | )=a |     |     |     |
| --- | --- | --- | --- | ------- | --- | --- | --- | --- |
1
and
l
| (10) |     |     |     | ρ(n;a)= | 1 ≥α | ,   |     |     |
| ---- | --- | --- | --- | ------- | ---- | --- | --- | --- |
k
1

| 12  |     | DAVID | APPLEGATE | AND | JEFFREY C. LAGARIAS |     |
| --- | --- | ----- | --------- | --- | ------------------- | --- |
where k is the depth of T (c(a)). Now n ∈ Z is not in a cycle and n 6≡ 0
|     | 1   |     | [l∗] |     | 1 0 | 1   |
| --- | --- | --- | ---- | --- | --- | --- |
≥
(mod 3),sowecanrepeatthesameconstruction;findingaprefixofc(n )oflength
1
l 2 +1, say,with tree T [l∗ (c(n 1 )) of depth k 2 having a path fromleaf node n 2 to n 1
2]
with
|     |     |     |     | T(k2)(n | )=n |     |
| --- | --- | --- | --- | ------- | --- | --- |
|     |     |     |     |         | 2 1 |     |
and
l
|     |     |     | ρ(n | ,n )= | 2 ≥α. |     |
| --- | --- | --- | --- | ----- | ----- | --- |
|     |     |     |     | 2 1   |       |     |
k
2
Thus
|     |     |     | T(k1+k2)(n |     | )=a |     |
| --- | --- | --- | ---------- | --- | --- | --- |
2
and
|      |     |     |               |     | l l                  |     |
| ---- | --- | --- | ------------- | --- | -------------------- | --- |
|      |     |     |               |     | 2 1                  |     |
| (11) |     |     | ρ(n 2 ,a)≥min |     | , ≥α .               |     |
|      |     |     |               |     | (cid:20)k k (cid:21) |     |
|      |     |     |               |     | 2 1                  |     |
Continuing inductively, we find an infinite chain a ← n ← n ← n ← ... for
1 2 3
| which | (7) and | (8) hold. |     |     |     |     |
| ----- | ------- | --------- | --- | --- | --- | --- |
(ii) We use a similar argument. Suppose first that a is not in a cycle. Then
at the first round we find two different paths in T (c(a)) with n → a, n → a
|     |     |     |     |     | [l∗ 1] 1 | ′1  |
| --- | --- | --- | --- | --- | -------- | --- |
2j
satisfying (8). At the j-th stage we produce distinct elements n j →a satisfying
(c)forc∈C
(8). Furthermore,ifthelargestdepthtreeT [l∗] isdthen,alltheelements
n are at depth at most jd from the root node a, hence eachsuch element satisifes
j
n ≤2jda. Let πα(x) count the number of elements ≤x which satisfy (7) and (8).
| j          |      | a                   |     |     |      |     |
| ---------- | ---- | ------------------- | --- | --- | ---- | --- |
| It follows | that | for 2jda≤x<2(j+i)da |     | we  | have |     |
1 x 1/d
|      |     |     | πα(x)≥2j |     | =c(a)x1/d |     |
| ---- | --- | --- | -------- | --- | --------- | --- |
| (12) |     |     |          | >   |           |     |
|      |     |     | a        | 2   | a         |     |
(cid:16) (cid:17)
| with | c(a)= 1a | 1/d. |     |     |     |     |
| ---- | -------- | ---- | --- | --- | --- | --- |
−
2
Now suppose thata is ina cycle,i.e. is periodic. Thenin the firsttreeT (c(a))
[l∗]
at least one of the two preimages n and n of a that satisfies (9) cannot be in the
|     |     |     |     | 1   | ′1  |     |
| --- | --- | --- | --- | --- | --- | --- |
periodic cycle containing a. Let it be n , and we may then apply the argument
1
| above | to the tree | with | root n for | which |     |     |
| ----- | ----------- | ---- | ---------- | ----- | --- | --- |
1
1
|     |     |     | πα      |     | 1/dx1/d |     |
| --- | --- | --- | ------- | --- | ------- | --- |
|     |     |     | n1 (x)≥ | (n  | 1 ) − . |     |
2

|     | LOWER | BOUNDS | FOR | THE | TOTAL | STOPPING | TIME | OF 3X+1 | ITERATES | 13  |
| --- | ----- | ------ | --- | --- | ----- | -------- | ---- | ------- | -------- | --- |
But any such element n → n → a by adjoining the path from n to a, and the
|            |     |            |                  | 1   |     |       |        |     | 1   |     |
| ---------- | --- | ---------- | ---------------- | --- | --- | ----- | ------ | --- | --- | --- |
| inequality |     | (11) gives |                  |     |     |       |        |     |     |     |
|            |     |            | ρ(n,a)≥min[ρ(n,n |     |     | ),ρ(n | ,a)]≥α | .   |     |     |
|            |     |            |                  |     |     | 1     | 1      |     |     |     |
Thus
|      |     |     |          |      | 1   |          |     | 1       |     |     |
| ---- | --- | --- | -------- | ---- | --- | -------- | --- | ------- | --- | --- |
|      |     |     | πα(x)≥πα |      |     | 1/dx1/d  |     | 1/dx1/d |     |     |
| (13) |     |     |          | (x)≥ |     | (n 1 ) − | ≥   | a −     | ,   |     |
|      |     |     | a        | n1   | 2   |          |     | 4       |     |     |
since n ≤2da.
1
Theorem 3.1 reduces the problem of finding lower bounds for ρ(n) for infinitely
many n to that of finding suitable certificates, resp. strong certificates. Such
certificatescanbe searchedforby computer,as wedescribe next. We note thatfor
anyfixedα> 1 thestochasticmodelsstudiedinLagariasandWeiss[9]predictthat
2
thenumberofn≤xthathaveρ(n)≥αisboundedabovebyxγ(α)+o(1)foracertain
exponent γ(α)<1. (The value γ(α) is effectively computable as the fixed point of
a certain functional equation.) It follows that strong lower bound certificates for
such α, if they could be found, would produce a lower bound qualitatively of the
correct form as what would be expected from the stochastic model predications,
| but | (presumably) |     | with a | much             | smaller | exponent | than    | γ(α). |     |     |
| --- | ------------ | --- | ------ | ---------------- | ------- | -------- | ------- | ----- | --- | --- |
|     |              |     |        | 4. Computational |         |          | Results |       |     |     |
We maysearchforlowerboundcertificates resp. stronglowerboundcertificates
| by          | a “greedy” | algorithm, |            | as follows. |     |     |     |     |     |     |
| ----------- | ---------- | ---------- | ---------- | ----------- | --- | --- | --- | --- | --- | --- |
| Certificate |            | Search     | Algorithm. |             |     |     |     |     |     |     |
| (0)         | Input      | Data:      | α with     | 0<α<1.      |     |     |     |     |     |     |
(1) Initialization: C ={c :i∈{1,2},j ∈{0,1,2}} with c =(i,j)∈{0,1,2}2.
|     |           |       |         | ij  |         |      |       | ij  |     |     |
| --- | --------- | ----- | ------- | --- | ------- | ---- | ----- | --- | --- | --- |
|     | Set level | l =1. | Declare | all | vectors | c ∈C | open. |     |     |     |
ij
(2) Tree Test Step: Select an open vector c ∈ C, and let l+1 be the length of
|     | c.                 |            | (c)     |                |       |             |               | d(l,c).                   |            |           |
| --- | ------------------ | ---------- | ------- | -------------- | ----- | ----------- | ------------- | ------------------------- | ---------- | --------- |
|     | Compute            |            | T l∗    | and determine  |       | its depth   | d             | =                         | If l/d ≥   | α declare |
|     | the vectorcclosed. |            |         | Otherwisesplit |       | cinto       | three         | vectorsoflengthl+2,(c,0), |            |           |
|     | (c,1)              | and (c,2), | at      | level l+1.     |       | Update      | C by deleting | c                         | and adding | the three |
|     | new                | vectors.   | Declare | the            | three | new vectors | open.         |                           |            |           |

14 DAVID APPLEGATE AND JEFFREY C. LAGARIAS
(3) Termination Test: If all c ∈ C are closed, halt. Otherwise, repeat the tree
test step.
In order to keep the set of open prefixes C as small as possible during this
algorithm, it is convenient to choose at each test step to examine an open prefix
vector that is one of those currently of greatest level.
This algorithm is not guaranteed to halt, but if it does, it produces a lower
bound certificate for ratio α. The correctness of the algorithm is based on the
observation that C is a prefix code at all times: the “splitting” step replacing c by
(c,0), (c,1)and(c,2) preservesthe prefix codeproperty. Itis alsoeasyto see that
the algorithm will find a certificate C if any certificate exists for ones-ratio α, and
it will be one of minimal depth.
The algorithm above is easily modified to give a Strong Certificate Search Algo-
rithm. Itis exactlythe same,exceptthatthe rule forclosinganode is modified: A
vector c∈C at level l is declared closed (only) if l/d≥α and at least two paths of
weight l exist from the root to a leaf of T (c). If the algorithm halts, it produces
l∗
a strong lower bound certificate for ones-ratio α.
We searched by computer for certificates and strong certificates, for different
values of α. The certificate and strong certificate for level α = 1/3 presented in
Table 1 and Table 2 were found in this way. The size of certificates grows rapidly
withincreasingα. Table 3 presentsdata givingthe maximalvalue of αfor whicha
certificateexistsinwhichalltreeshaveacriticalpathcontainingatmostlones,for
1≤l<29, as well as a (not necessarilymaximal) value of α for which a certificate
exists for l=29.
Theorem 4.1. A lower bound certificate C exists for ones-ratio α= 14 ≈0.4827.
29
Proof. The certificate was found by computer search, of size indicated in Table 3.
Thecomputersearchrequiredexaminingtreestodepth60,withsomepathshaving
29 ones, although the path with the largest ones ratio occured in a tree of depth
58, having 28 ones. It is an interesting feature of this certificate that the “worst”
tree is not one of maximal depth in the search.

| LOWER | BOUNDS       | FOR   | THE TOTAL | STOPPING       | TIME OF 3X+1 | ITERATES | 15  |
| ----- | ------------ | ----- | --------- | -------------- | ------------ | -------- | --- |
|       | ones-ratio   | α     | size      | |C| max-weight | l max-depth  | k        |     |
|       | 1/4=0.250    |       |           | 6              | 1            | 4        |     |
|       | 2/7≈0.286    |       |           | 8              | 2            | 7        |     |
|       | 3/10=0.300   |       |           | 10             | 3            | 10       |     |
|       | 1/3≈0.333    |       |           | 12             | 4            | 12       |     |
|       | 5/14≈0.357   |       |           | 34             | 5            | 14       |     |
|       | 5/14≈0.357   |       |           | 34             | 6            | 14       |     |
|       | 7/19≈0.368   |       |           | 68             | 7            | 19       |     |
|       | 8/21≈0.381   |       |           | 120            | 8            | 21       |     |
|       | 9/23≈0.391   |       |           | 268            | 9            | 23       |     |
|       | 2/5=0.400    |       |           | 276            | 10           | 25       |     |
|       | 11/27≈0.408  |       |           | 704            | 11           | 27       |     |
|       | 12/29≈0.414  |       |           | 1522           | 12           | 29       |     |
|       | 13/31≈0.419  |       |           | 2404           | 13           | 31       |     |
|       | 14/33≈0.424  |       |           | 4758           | 14           | 33       |     |
|       | 3/7≈0.429    |       |           | 4782           | 15           | 35       |     |
|       | 16/37≈0.432  |       |           | 10646          | 16           | 37       |     |
|       | 15/34≈0.441  |       |           | 42336          | 17           | 38       |     |
|       | 4/9≈0.444    |       |           | 48718          | 18           | 40       |     |
|       | 19/42≈0.452  |       | 282326    |                | 19           | 42       |     |
|       | 5/11≈0.455   |       | 285098    |                | 20           | 44       |     |
|       | 21/46≈0.457  |       | 519802    |                | 21           | 46       |     |
|       | 11/24≈0.458  |       | 829044    |                | 22           | 48       |     |
|       | 23/50=0.460  |       | 1413986   |                | 23           | 50       |     |
|       | 7/15≈0.467   |       | 4303530   |                | 24           | 51       |     |
|       | 8/17≈0.471   |       | 8035246   |                | 25           | 53       |     |
|       | 26/55≈0.473  |       | 16669294  |                | 26           | 55       |     |
|       | 9/19≈0.474   |       | 16671812  |                | 27           | 57       |     |
|       | 28/59≈0.475  |       | 26948336  |                | 28           | 59       |     |
|       | ≥14/29≈0.483 |       | 350688758 |                | 29           | 60       |     |
|       |              | Table | 3.        |                |              |          |     |
|       |              |       | Size      | and depth of   | certificates |          |     |
Proof of Theorem 1.1. Since a = 1 is in a cycle, we cannot apply Theorem 3.1(i)
55
directly. Insteadweconsidern=41andnote thatρ(n)> andγ(n)>20. Now
100
14
weapplyTheorem3.1(i)ton=41usingα= andthecertificateofTheorem4.1.
29
Then the elements n→41 produced in Theorem 3.1(i) have n→41→1 hence
14
|     |     | ρ(n)≥min[ρ(n;41),ρ(41)]≥ |     |     | ,   |     |     |
| --- | --- | ------------------------ | --- | --- | --- | --- | --- |
29
as required.
The corresponding results for strong certificates are given in Table 4, giving
the maximal value of α for which a strong certificate exists having trees with all
critical paths having at most l ones. This table is slightly less extensive because

| 16  | DAVID       | APPLEGATE | AND       | JEFFREY    | C. LAGARIAS  |     |
| --- | ----------- | --------- | --------- | ---------- | ------------ | --- |
|     | ones-ratio  | α         | size |C|  | max-weight | l max-depth  | k   |
|     | 1/6≈0.167   |           | 6         |            | 1            | 6   |
|     | 1/4=0.250   |           | 14        |            | 2            | 8   |
|     | 3/10=0.300  |           | 26        |            | 3            | 10  |
|     | 4/13≈0.308  |           | 34        |            | 4            | 13  |
|     | 1/3≈0.333   |           | 36        |            | 5            | 15  |
|     | 6/17≈0.353  |           | 98        |            | 6            | 17  |
|     | 7/19≈0.368  |           | 204       |            | 7            | 19  |
|     | 8/21≈0.381  |           | 390       |            | 8            | 21  |
|     | 9/23≈0.391  |           | 848       |            | 9            | 23  |
|     | 2/5=0.400   |           | 914       |            | 10           | 25  |
|     | 11/27≈0.407 |           | 2242      |            | 11           | 27  |
|     | 12/29≈0.414 |           | 4720      |            | 12           | 29  |
|     | 13/31≈0.419 |           | 8020      |            | 13           | 31  |
|     | 14/33≈0.424 |           | 16044     |            | 14           | 33  |
|     | 3/7≈0.429   |           | 16182     |            | 15           | 35  |
|     | 16/37≈0.432 |           | 34264     |            | 16           | 37  |
|     | 17/39≈0.436 |           | 64960     |            | 17           | 39  |
|     | 18/41≈0.439 |           | 91170     |            | 18           | 41  |
|     | 4/9≈0.444   |           | 158182    |            | 19           | 42  |
|     | 5/11≈0.455  |           | 838262    |            | 20           | 44  |
|     | 21/46≈0.457 |           | 1475962   |            | 21           | 46  |
|     | 11/24≈0.458 |           | 2374052   |            | 22           | 48  |
|     | 23/50=0.460 |           | 4114846   |            | 23           | 50  |
|     | 6/13≈0.462  |           | 4114922   |            | 24           | 52  |
|     | 23/49≈0.469 | 25328092  |           |            | 25           | 53  |
|     | 26/55≈0.473 | 47636512  |           |            | 26           | 55  |
|     | 9/19≈0.474  | 47658126  |           |            | 27           | 57  |
|     | 28/59≈0.475 | 72183824  |           |            | 28           | 59  |
|     | Table       | 4. Size   | and depth | of strong  | certificates |     |
larger searches were required. The breakpoint values of α are not the same as for
certificates. In many cases they do not involve a larger depth for the largest tree,
| but sometimes | do. |     |     |     |     |     |
| ------------- | --- | --- | --- | --- | --- | --- |
Letπ (x)countthenumberofnwith1<n≤xwhichhavefinitetotalstopping
α
| time and | ones-ratio ρ(n)≥α. |     |     |     |     |     |
| -------- | ------------------ | --- | --- | --- | --- | --- |
Theorem 4.2. A strong certificate C exists for ones-ratio α = 28 ≈ 0.4745. Fur-
59
| thermore | there is a positive | constant | c such | that |     |     |
| -------- | ------------------- | -------- | ------ | ---- | --- | --- |
(x)>cx1/59.
π α

LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X+1 ITERATES 17
Proof. The proof is similar to that for Theorem 4.1. The bound for the exponent
x1/59 comes from (13).
We remark on the size of the certificates versus the computation needed to find
them. Although the certificates are large, they can be verified without computing
the entire tree T (c); one simply backtracksalongthe giventest path(s). However
[l∗]
to find a minimal depth certificate, it appears necessary to calculate much of the
tree T (c). Thus a much larger computation seems needed to find the certificate
[l∗]
thentocheckitafterwards. Note thatLagariasandWeiss[9,Theorem3.1]showed
that the expected number of leaves in a “pruned” 3x+1 tree of depth d is 4 d .
3
(cid:0) (cid:1)
We now briefly describe the search method to find the maximal value of α for a
given level l, the largest number of ones allowed in a critical path in a certificate.
We initialize the search with α taken to be the maximal value at level l−1, and
with the given certificate. Given a current test value of α, a rational number, we
proceed with the algorithm above, looking for a certificate at level l. If one exists,
wedeterminethecriticalpathinthecertificatehavingthelargestones-ratio,which
gave a value α, which is our current champion. Then we take as a new test value
′
α = α + 1 and search it to level l for a certificate. If we get a new certificate
′ 10000
by level l, we continue. Otherwise, if some tree remains unclosed at level l, we
halt the computation, and the current value of α is maximal at level l. This
′
search procedure works because the maximal value α must be a rational number
with denominator no larger than the maximal depth k ≤ l, which in our search is
α
always less than 100. All such values fall inside the Farey sequence of order 100,
and the members of this Farey sequence differ by more than 1 .
10000
The straightforward method of computation to determine the critical path for
a given 3x+1 tree is to compute the entire tree. If the maximal level l to be
searched is known in advance (as it is in the incremental search algorithm above)
then we can get a speedup by pruning all branches of the tree at the point where
they cannot contribute any critical path, i.e. even if extended to the full allowed
depth k =⌊l⌋ with all edge labels 1 they never have ones-ratio exceeding α.
α

| 18  |     | DAVID | APPLEGATE | AND | JEFFREY | C. LAGARIAS |     |     |
| --- | --- | ----- | --------- | --- | ------- | ----------- | --- | --- |
To conclude the computational results, we give statistics on the structure of
the certificates found, as described by the number of open vectors remaining at a
given level l ′ ≤l of the certificate search; this value counts the number of prefixes
in the certificate having length at least l ′ . We present data on these values for
differentvalues ofα. This datais plottedona logarithmicscaleinFigure3. When
108
|     | 107 |     |     |     | en  | .50 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
sexfierp
106
105
nepo
|     | 104 |     |     |     |     |     | .47 | .48 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
fo
.46 | C      | 103 |     |     |     |     | .45 |     |     |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- |
| rebmun |     |     |     |     | .44 |     |     |     |
.43 102
.42 .41
101
α=.40
100
|     |        | 2 4 6     | 8 10    | 12      | 14 16 | 18 20       | 22 24 | 26 28   |
| --- | ------ | --------- | ------- | ------- | ----- | ----------- | ----- | ------- |
|     |        |           |         |         | level | l           |       |         |
|     | Figure | 3. Number | of open | vectors | in    | C by depth, | for   | various |
|     | values | of α      |         |         |       |             |       |         |
extrapolated, this data makes some indication of what depth of tree one is likely
to have to search to get a certificate for larger values of α than we obtained. The
rateofincreaseofαmustslowdownasl increases,soweviewthisextrapolationas
indicating a lower bound on the depth to which one will have to search. We note,
however, that the data in Figure 3 exhibits some irregular jumps the value of α,
| including | a strange | non-increase |     | in the value | of  | α from level | l=5 | to l=6. |
| --------- | --------- | ------------ | --- | ------------ | --- | ------------ | --- | ------- |
5. Discussion
| (1) | How large | a lower | bound can | the method |     | of this paper | produce? |     |
| --- | --------- | ------- | --------- | ---------- | --- | ------------- | -------- | --- |
The stochastic models for 3x+1 trees (branching randomwalk models) studied
in Lagarias and Weiss [9] predict that with probability one a random tree grown

LOWER BOUNDS FOR THE TOTAL STOPPING TIME OF 3X+1 ITERATES 19
to a large depth k → ∞ will contain a path P having γ(P) > γ −ǫ, for any
BP
fixed ǫ > 0. However the method of proof given above requires the lower bound
γ to be achieved for all trees at some given depth 3, and not just for “almost
0
all” trees of that depth. In terms of the stochastic models of [9] and [3], we are
sampling an exponential number of trees (namely independently drawing 3k trees
atdepthk)outofthedouble-exponentialnumberofpossibletreesinthebranching
random walk model at this depth, and demanding that they all have γ(P) ≥ γ .
0
In our deterministic situation, if this event ever occurs at some level k , it yields
a rigorous proof of the lower bound. In the analogous stochastic model, we should
expectthiscutoffeventtooccuratsomefinitelevelkwithprobabilityonewhenever
the set of “exceptional trees” with γ < γ has an exponentially small probability,
0
less than 3 k, for all sufficiently large k. In [9] a large deviations analysis based
−
on exactly this idea produced the constant γ . We conclude that the stochastic
BP
modelsupportstheheuristicthatthisproofmethodshouldbeexpectedtoworkfor
any γ < γ , provided that we can search trees to a sufficient depth, depending
0 BP
on γ .
0
To gain more confidence in this heuristic, it would be interesting to make the
stochasticmodelanalysisof[9]moreprecise,andtoobtainapredictionforeachγ ,
0
of what depth k one should expect to have to go to before an independently gen-
erated sample of 3k trees of that depth k for the branching random walk, contains
no maximal path with γ(P)<γ with probability at least 1.
0 2
(2) Can a lower bound on the ones-ratio of 1 be attained?
2
Itremainssurprising(tous)thatasearchtodepth60ofalltreeswasinsufficient
to produce a rigorous proof of the bound
2
γ ≥ ≈6.95212,
0
log4/3
a bound which is believed to apply to the vast majority of initial values n. The
statistical evidence provided by the cutoff values for increasing values of the ones
ratio from 0.41 through 0.48, when extrapolated, seem to indicate that a search to
3Weactuallyrequireonlythateachsuchtreecontainsomesubtreecontainingtherootvertex,
ofpossiblysmallerdepth,havingapathwhichachieves thegivenboundγ≥γ0

| 20  | DAVID | APPLEGATE | AND JEFFREY | C. LAGARIAS |     |
| --- | ----- | --------- | ----------- | ----------- | --- |
max-weightl ofat least38,which correspondsto trees ofdepth 76,will beneeded.
We experimented on growing a few trees starting from the certificate with ones-
ratio0.48toseehowdeeptheyhadtobecomebeforeapathwithonesratioof0.50
or greater appeared; these seemed to require depth around 68. If this represents
the “knee” of the curve for 0.50 in Figure 3, then perhaps the depth necessary for
a certificate might be smaller, say 72. In any case this would require a very large
computation.
With regardto extending the computations further, we note that the certificate
searchalgorithm of §4 is well suited to parallel and distributed computation, since
each open vector can be analyzed separately. Thus it should be possible to search
to considerably greater depth using a network of machines. We leave a rigorous
| proof of | the lower bound | 1 as a challenge | to  | future researchers. |     |
| -------- | --------------- | ---------------- | --- | ------------------- | --- |
2
References
[1] D.ApplegateandJ.C.Lagarias,Densityboundsforthe3x+1problemI.Tree-searchmethod,
| Math.Comp.64(1995), |     | 411–426. |     |     |     |
| ------------------- | --- | -------- | --- | --- | --- |
[2] , Density bounds for the 3x+1 problem II. Krasikov inequalities, Math. Comp. 64
| (1995),                              | 427–438.             |                                          |            |                               |          |
| ------------------------------------ | -------------------- | ---------------------------------------- | ---------- | ----------------------------- | -------- |
|                                      | ,On the distribution | of3x+1trees,ExperimentalMath.4(1995),    |            |                               |          |
| [3]                                  |                      |                                          |            |                               | 101–117. |
| [4] K.B.AthreiyaandP.E.Ney,Branching |                      |                                          | processes, | Springer-Verlag,NewYork,1972. |          |
| [5] P.Billingsley,Probability        |                      | and measure,JohnWiley&Sons,NewYork,1979. |            |                               |          |
[6] K. Borovkov and D. Pfeifer, Estimates for the Syracuse problem via a probabilistic model,
preprint,1993.
| [7] R.E.Crandall,Onthe |     | “3x+1” problem, | Math.Comp.32(1978), |     | 1281–1292. |
| ---------------------- | --- | --------------- | ------------------- | --- | ---------- |
J.C.Lagarias,The3x+1problemanditsgeneralizations,Amer.Math.Monthly92(1985),
[8]
3–21.
[9] J.C.LagariasandA.Weiss,The3x+1problem: Twostochasticmodels,Ann.AppliedProb.
| 2(1992), | 229–261. |     |     |     |     |
| -------- | -------- | --- | --- | --- | --- |
[10] H.Mu¨ller,Das‘3n+1’Problem,MitteilungenderMath.Ges.Hamburg12(1991),231–251.
[11] T. Oliveira e Silva, Maximum excursion and stopping time record-holders for the 3x+1
results,Math.Comp.68,No.1(1999),
| problem:                                | computational |                            |                              |                 | 371–384. |
| --------------------------------------- | ------------- | -------------------------- | ---------------------------- | --------------- | -------- |
| [12] D.W.Rawsthorne,Imitation           |               | of an                      | iteration,Math.Mag.58(1985), |                 | 172–176. |
| [13] V.Vyssotsky,personalcommunication, |               |                            | 1997.                        |                 |          |
| [14] S.Wagon,                           | The Collatz   | problem,Math.Intelligencer |                              | 7(1985), 72–76. |          |

| LOWER | BOUNDS FOR | THE TOTAL | STOPPING TIME | OF 3X+1 ITERATES | 21  |
| ----- | ---------- | --------- | ------------- | ---------------- | --- |
[15] G. J. Wirsching, The dynamical system on the natural numbers generated by the 3n+1
| function,LectureNotesinMath.No.1681, |               |                        | Springer-Verlag: | Berlin1998. |     |
| ------------------------------------ | ------------- | ---------------------- | ---------------- | ----------- | --- |
| AT&T Laboratories,                   | FlorhamPark,  |                        | NJ 07932-0971    |             |     |
| E-mail address,                      | D.Applegate:  | david@research.att.com |                  |             |     |
| E-mail address,                      | J.C.Lagarias: | jcl@research.att.com   |                  |             |     |