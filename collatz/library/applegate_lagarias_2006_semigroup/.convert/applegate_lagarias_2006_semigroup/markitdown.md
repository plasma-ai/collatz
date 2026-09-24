|     |     |     |     | THE 3x+1 | SEMIGROUP |     |     |     |
| --- | --- | --- | --- | -------- | --------- | --- | --- | --- |
5002 yaM 4  ]TN.htam[  2v0411140/htam:viXra
DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS
|     | Abstract. |          | The 3x+1 | semigroup | is the multiplicative | semigroup     |      | S of posi- |
| --- | --------- | -------- | -------- | --------- | --------------------- | ------------- | ---- | ---------- |
|     | tive      | rational | numbers  | generated | by {2k+1 : k          | ≥ 0} together | with | {2}. This  |
3k+2
|     | semigroupencodes |         | backwardsiterationunderthe3x+1map,andthe3x+1 |             |                |          |                |     |
| --- | ---------------- | ------- | -------------------------------------------- | ----------- | -------------- | -------- | -------------- | --- |
|     | conjecture       | implies | that                                         | it contains | every positive | integer. | This semigroup | is  |
a inlowesttermswithb6≡0(mod
|     | provedtobethesetofpositiverationals |     |                      |     | b   |     |     | 3), |
| --- | ----------------------------------- | --- | -------------------- | --- | --- | --- | --- | --- |
|     | andsocontains                       |     | allpositiveintegers. |     |     |     |     |     |
Introduction
1.
The 3x+1problemconcernsthe behaviorunder iterationofthe 3x+1function
| T :Z→Z | given | by  |        |        |        |         |     |     |
| ------ | ----- | --- | ------ | ------ | ------ | ------- | --- | --- |
|        |       |     |        | n      | if n≡0 | (mod 2) |     |     |
| (1)    |       |     | T(n)= | 2      |        |         |     |     |
|        |       |     |        |  3n+1 | if n≡1 | (mod 2) |     |     |
2

The 3x + 1 Conjecture asserts that for each n ≥ 1, some iterate T(k)(n) = 1.
This is a notoriously hard problem, work on which is surveyed in Lagarias [2] and
2.8×1017
Wirsching [8]. It has been verified for all n < (see Oliveira e Silva [4]
| and | Roosendaal | [6]) | but remains | unsolved. |     |     |     |     |
| --- | ---------- | ---- | ----------- | --------- | --- | --- | --- | --- |
Recently H. Farkas[1] proposedaninterestingweakeningofthe 3x+1problem,
as follows. Let S denote the multiplicative semigroup of positive rational numbers
generatedby { n :n≥0}, i.e. by 2 and by {2k+1 :k ≥0}. We call S the 3x+1
|            |            | T(n)  |     |           |             | 3k+2  |     |     |
| ---------- | ---------- | ----- | --- | --------- | ----------- | ----- | --- | --- |
| semigroup, | and        | write |     |           |             |       |     |     |
|            |            |       |     |           | 1 3 5 7     |       |     |     |
|            |            |       |     | S :=<2,   | , , ,       | ···>. |     |     |
|            |            |       |     |           | 2 5 8 11    |       |     |     |
| H. Farkas  | formulated |       | the | following | conjecture. |       |     |     |
Date:April20,2005.
| 2000 | Mathematics |     | Subject | Classification. | Primary11B83;Secondary |     | 11Y16,58F13. |     |
| ---- | ----------- | --- | ------- | --------------- | ---------------------- | --- | ------------ | --- |
1

| 2   | DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS |     |     |     |     |
| --- | ---------------------------------- | --- | --- | --- | --- |
Weak 3x+1 Conjecture. The 3x+1semigroupS contains every positive integer.
The semigroup S encodes inverse iteration by the 3x+1 function. That is, the
semigroup S contains 1 = 2· 1, and has the property that if T(n) ∈ S, then also
2
n∈S, because each n is a generator of S. It follows that if the 3x+1 iteration
T(n)
eventually takes n to 1, then n belongs to S. Thus the 3x+1 conjecture implies
| the weak 3x+1 | conjecture. |     |     |     |     |
| ------------- | ----------- | --- | --- | --- | --- |
The weak3x+1conjectureappearsa potentiallyeasierquestiontoresolvethan
the 3x+1 conjecture, since the semigroupS permits some representations of inte-
gers as products of generators not corresponding to 3x+1 iteration. Indeed, the
object of this paper is to prove the following result characterizing all elements of
| the 3x+1 | semigroup, which | implies the | weak 3x+1 | conjecture. |     |
| -------- | ---------------- | ----------- | --------- | ----------- | --- |
Theorem 1.1. The 3x+1 semigroup S equals the set of all positive rationals a
b
in lowest terms having the property that b 6≡ 0 (mod 3). In particular, it contains
| every positive | integer. |     |     |     |     |
| -------------- | -------- | --- | --- | --- | --- |
In orderto provethis result, we shallneed to study the inversesemigroupW :=
| S −1 generated | by {T(n) :n≥1}, | i.e. by   | 1 and by | {3k+2 :n≥0}. | That is, |
| -------------- | --------------- | --------- | -------- | ------------ | -------- |
|                | n               |           | 2        | 2k+1         |          |
|                |                 | 1         | 2 5 8    |              |          |
|                | W               | :=S −1 =< | , , ,    | ,···>.       |          |
|                |                 | 2         | 1 3 5    |              |          |
We call this semigroupthe wild semigroup, following the terminologyused in a pa-
per[3]ofthe secondauthor,whichwasinspiredby the novel“TheWild Numbers”
| ([7]). The paper | [3] formulated | the following | conjecture. |     |     |
| ---------------- | -------------- | ------------- | ----------- | --- | --- |
Wild Numbers Conjecture. The integers in the wild semigroup W consist of all
integers m≥1 with m6≡0 (mod 3). Equivalently, the 3x+1 semigroup S contains
1
| all unit fractions | such that | m6≡0 (mod | 3). |     |     |
| ------------------ | --------- | --------- | --- | --- | --- |
m
Theorem1.1isequivalenttothetruthofboththeweak3x+1conjectureandthe
wild numbers conjecture. In [3] the two conjectures were shown to be equivalent,

THE 3x+1 SEMIGROUP 3
so to deduce Theorem 1.1 it would suffice to prove either one of them separately.
However in the approach taken here we consider them together, and prove them
simultaneously using an inductive method in which the truth of the conjectures to
givenbounds implies their truth to a largerbound. We use a see-saw method that
increases the bound first of one, then the other.
In§2weshowtherelevanceofthe3x+1iterationtotheweak3x+1conjecture.
This is the new ingredient introduced here relative to [3]. In §3 we then prove
properties of integers in W and in §4 we complete the argument for Theorem 1.1.
2. Modified 3X+1 iterations
To prove the weak 3x+1 conjecture by induction on the size of the integer m,
it wouldsuffice to provethat under forwarditerationof the 3x+1 map starting at
′
a given m ≥ 2, we eventually arrive at a smaller integer m, which would belong
to the semigroup S by the induction hypothesis. The sequence of reverse 3x+1
′
iterates going from m back to m are multiplications by elements of S, and this
would establish that m ∈ S. However, if this argument could be carried out, it
would prove more, namely the 3x+1 conjecture itself. Since this problem seems
out of reach, we considered a modification of this approach.
We take advantage of the fact that the 3x+1 iteration decreases “almost all”
integers, in the sense of [2, Theorem A]. We recall that forward iteration of the
3x+1 function T(·) for j steps is known to decrease the value of an integer n in
most congruence classes n (mod 2j). Recall that the first j steps of the 3x+1
iteration are uniquely determined by the class n (mod 2j) and that every symbol
pattern of even and odd integers of length j occurs in some trajectory of length
j, cf. Lagarias[2, Theorem B]. A residue class s (mod 2j) is said to have a strong
stoppingtimek ≤jifthesmallestintegers≥2intheresidueclassdecreasesafterk
stepsofiteration. Thispropertyistheninheritedbyallmembers≥2oftheresidue
class. As j increasesthe fractionofintegersnothavingastrongstoppingtimegoes
to zero, but there still remain exponentially many residue classes (mod 2j) not
having this decreasing property ([2, Theorems C and D ]).

4 DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS
The semigroup S permits the possibility of going “uphill” by taking an initial
value n to a value mn via some integer multiplier m, provided m ∈ S
−1
= W.
That is, if 1 ∈ S and if we know mn ∈ S then we may deduce n = 1 ·mn ∈ S.
m m
We pay a price in going “uphill” of increasing the initial size of the integer, but in
doing so we may move from a “bad” residue class s (mod 2j) to a “good” residue
classms (mod 2j)whichunder iterationresultsinsuchalargedecreaseinthe size
of the number that it overcomes the added multiplicative factor m and arrives at
aninteger smaller than n in ≤j steps. One can use this procedure only for j steps
ahead because the members of the residue class only possess the same symbolic
dynamicsfor j steps,andwe wish the property ofdecreaseto holdfor allmembers
of the residue class. If so, we can carry out the induction step for all integers in
this particular “bad” residue class s (mod 2j). Another variation of this idea is to
multiply by various m’s in the middle of the first j steps of the iteration; there is
no reasonwhy the multiplication must be done only at the first step, one may still
gain by switching the residue class in the middle of the iteration.
One can now ask: is there a finite j and a finite list {m ,m ,···m } of integer
1 2 r
elementsinW suchthatsuitablemultiplicationsbyelementsofthislistwilldecrease
elements in every residue class (mod 2j) in this fashion? If so, this would yield a
proof of the weak 3x+1 conjecture by induction on n.
Thisapproachcomesveryclosetosucceeding,butthereisanobstructionthatin
principle prevents it from succeeding. We found by computer search,for small val-
ues of j, multiplier lists that established decrease for every residue class (mod 2j)
except for the class −1 (mod 2j). These searches revealed that the class −1
(mod 2j) resisted elimination for 12 ≤ j ≤ 30. We then looked for and found the
followingproofthattheclass−1 (mod 2j)canneverbeeliminatedbythismethod.
Theiteratesofapositiveintegerninthecongruenceclass−1 (mod 2j)willbehave
exactlythe samewayas−1doesforthe firstj steps,allowingmultipliers. We may
writethej-thiterateof−1obtainedusingmultipliersas m1m2 ···mja(−1)+b,inwhich
2j
m isthe multiplier usedatthe k-thstep(weallowm =1), a isapowerof3,and
k k
b is a positive integer. For this multiplier sequence any n≡−1 (mod 2j) will map

|     |     |     |     | THE | 3x+1 | SEMIGROUP |     | 5   |
| --- | --- | --- | --- | --- | ---- | --------- | --- | --- |
m1m2 ···mjan+b
| to  |     | after | j steps. | However |     | we must | have |     |
| --- | --- | ----- | -------- | ------- | --- | ------- | ---- | --- |
2j
|     |     |     | (m  | m   | ···m | )a(−1)+b |     |     |
| --- | --- | --- | --- | --- | ---- | -------- | --- | --- |
|     |     |     |     | 1 2 | j    |          |     |     |
≤−1,
2j
because all iterates of −1, times multipliers, remain negative. Rearranging this
| inequality | gives |     |     |     |     |     |     |     |
| ---------- | ----- | --- | --- | --- | --- | --- | --- | --- |
)a≥2j
|     |     |     |     | (m 1 m | 2 ···m | j   | +b. |     |
| --- | --- | --- | --- | ------ | ------ | --- | --- | --- |
n
| Now, for | positive | n, multiplying |     | both | sides | by  | yields |     |
| -------- | -------- | -------------- | --- | ---- | ----- | --- | ------ | --- |
2j
|     |     | (m  | m   | ···m | )an+b |     | b(n+1) |     |
| --- | --- | --- | --- | ---- | ----- | --- | ------ | --- |
|     |     |     | 1 2 | j    |       |     |        |     |
|     |     |     |     |      |       | ≥n+ |        | >n. |
|     |     |     |     | 2j   |       |     | 2j     |     |
Itfollowsthatdecreasecannothaveoccurredafterj steps,andanargumentforno
| decrease | at any | intermediate |     | step | is similar. |     |     |     |
| -------- | ------ | ------------ | --- | ---- | ----------- | --- | --- | --- |
We conclude that to get an inductive proof of the weak 3x+1 conjecture along
theselines,anewmethodwillbeneededtohandleintegersinthe“bad”congruence
2j),anditwillbenecessarytoconsideraninfinite
| class−1 | (mod |     |     |     |     |     |     | setofmultipliers |
| ------- | ---- | --- | --- | --- | --- | --- | --- | ---------------- |
in W.
We now prove the decrease mentioned above for all residue classes (mod 4096)
except the class −1 (mod 4096), using a fixed finite set H of multipliers given
below; these are residue classes (mod 2j) for j = 12. In what follows it will be
importantthat the decreaseis by a constantfactor strictly smaller thanone. In §3
| we will | verify | the hypothesis |     | H ⊂W | made | in  | this lemma. |     |
| ------- | ------ | -------------- | --- | ---- | ---- | --- | ----------- | --- |
Lemma 2.1. If H = {5,7,11,13,23,29,43} ⊂ W, then for every integer x > 1
| with  |     |            | there | exists |     | such | that sx∈Z | and 76x. |
| ----- | --- | ---------- | ----- | ------ | --- | ---- | --------- | -------- |
| x6≡−1 |     | (mod 4096) |       |        | s∈W |      |           | sx≤      |
79
Proof. ThisisestablishedcasebycaseinTables1and2. Everypathshownconsists
of iterations of T(·) and multiplications by integers in H, and thus consists of
iterations of multiplications by elements of W. The iteration takes k steps, where
k is the given number of bits, and for integers n in the class s (mod 2k), one has
T(k)(n)=c(s)n+d(s),
with
|     |     |     |     |       | 3lm | m   | ···m |     |
| --- | --- | --- | --- | ----- | --- | --- | ---- | --- |
|     |     |     |     |       |     | 1 2 | k    |     |
|     |     |     |     | c(s)= |     |     | ,    |     |
2k

| 6          | DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS |            |      |     |
| ---------- | ---------------------------------- | ---------- | ---- | --- |
| class      | asymptotic                         | worst-case | path |     |
| class bits | ratio                              | ratio      |      |     |
∗
| 0 (mod 2) | 1/2    | 1/2    | 2→1 |     |
| --------- | ------ | ------ | --- | --- |
| 0         | 0.5000 | 0.5000 |     |     |
∗
| 1 (mod 4)    | 3/4     | 4/5    | 5→8→4                 |     |
| ------------ | ------- | ------ | --------------------- | --- |
| 10           | 0.7500  | 0.8000 |                       |     |
| 3 (mod 16)   | 9/16    | 2/3    | 3→5→8→4→2             |     |
| 1100         | 0.5625  | 0.6667 |                       |     |
| 11 (mod 32)  | 27/32   | 10/11  | 11→17→26→13→20→10     |     |
| 11010        | 0.8438  | 0.9091 |                       |     |
| 27 (mod 128) | 117/128 | 25/27  | 27→41∗13=533→800→400→ |     |
| 1101100      | 0.9141  | 0.9259 | →200→100→50→25        |     |
| 91 (mod 256) | 225/256 | 80/91  | 91∗25=2275→3413→5120→ |     |
| 11011010     | 0.8789  | 0.8791 | →2560→1280→640→320→   |     |
→160→80
| 219 (mod 256) | 243/256 | 209/219 | 219→329→494→247→371→ |     |
| ------------- | ------- | ------- | -------------------- | --- |
| 11011011      | 0.9492  | 0.9543  | →557→836→418→209     |     |
| 59 (mod 128)  | 81/128  | 38/59   | 59→89→134→67→101→    |     |
| 1101110       | 0.6328  | 0.6441  | →152→76→38           |     |
| 123 (mod 256) | 189/256 | 91/123  | 123∗7=861→1292→646→  |     |
| 11011110      | 0.7383  | 0.7398  | →323→485→728→364→    |     |
→182→91
| 251 (mod 256) | 207/256 | 203/251 | 251∗23=5773→8660→4330→ |     |
| ------------- | ------- | ------- | ---------------------- | --- |
| 11011111      | 0.8086  | 0.8088  | →2165→3248→1624→812→   |     |
→406→203
| 7 (mod 64)    | 45/64   | 5/7    | 7∗5=35→53→80→40→20→   |     |
| ------------- | ------- | ------ | --------------------- | --- |
| 111000        | 0.7031  | 0.7143 | →10→5                 |     |
| 39 (mod 128)  | 105/128 | 32/39  | 39∗35=1365→2048→1024→ |     |
| 1110010       | 0.8203  | 0.8205 | →512→256→128→64→32    |     |
| 103 (mod 512) | 351/512 | 71/103 | 103→155→233∗13=3029→  |     |
| 111001100     | 0.6855  | 0.6893 | →4544→2272→1136→568→  |     |
→284→142→71
| 359 (mod 512) | 315/512 | 221/359 | 359∗35=12565→18848→9424→ |     |
| ------------- | ------- | ------- | ------------------------ | --- |
| 111001101     | 0.6152  | 0.6156  | →4712→2356→1178→589→     |     |
→884→442→221
| 231 (mod 256) | 135/256 | 122/231 | 231∗5=1155→1733→2600→ |     |
| ------------- | ------- | ------- | --------------------- | --- |
| 11100111      | 0.5273  | 0.5281  | →1300→650→325→488→    |     |
→244→122
| 23 (mod 32) | 27/32         | 20/23     | 23→35→53→80→40→20 |            |
| ----------- | ------------- | --------- | ----------------- | ---------- |
| 11101       | 0.8438        | 0.8696    |                   |            |
| Table       | 1. Decreasing | weak 3x+1 | paths, for x6≡15  | (mod 16)). |

THE 3x+1 SEMIGROUP 7
| class    |           | asymptotic | worst-case | path                    |     |
| -------- | --------- | ---------- | ---------- | ----------------------- | --- |
| class    | bits      | ratio      | ratio      |                         |     |
| 15 (mod  | 128)      | 81/128     | 10/15      | 15→23→35→53→80→40→      |     |
| 1111000  |           | 0.6328     | 0.6667     | →20→10                  |     |
| 79 (mod  | 256)      | 243/256    | 76/79      | 79→119→179→269→404→     |     |
| 11110010 |           | 0.9492     | 0.9620     | →202→101→152→76         |     |
| 207      | (mod 256) | 225/256    | 182/207    | 207∗5=1035→1553∗5=7765→ |     |
| 11110011 |           | 0.8789     | 0.8792     | →11648→5824→2912→       |     |
→1456→728→364→182
| 47 (mod | 128)      | 117/128 | 43/47  | 47∗13=611→917→1376→   |     |
| ------- | --------- | ------- | ------ | --------------------- | --- |
| 1111010 |           | 0.9141  | 0.9149 | →688→344→172→86→43    |     |
| 111     | (mod 128) | 99/128  | 86/111 | 111∗11=1221→1832→916→ |     |
→458→229→344→172→86
| 1111011  |           | 0.7734  | 0.7748 |                        |     |
| -------- | --------- | ------- | ------ | ---------------------- | --- |
| 31 (mod  | 64)       | 33/64   | 16/31  | 31∗11=341→512→256→     |     |
| 111110   |           | 0.5156  | 0.5161 | →128→64→32→16          |     |
| 63 (mod  | 128)      | 99/128  | 49/63  | 63∗11=693→1040→520→    |     |
| 1111110  |           | 0.7734  | 0.7778 | →260→130→65→98→49      |     |
| 127      | (mod 256) | 129/256 | 64/127 | 127∗43=5461→8192→4096→ |     |
| 11111110 |           | 0.5039  | 0.5039 | →2048→1024→512→256→    |     |
→128→64
| 255       | (mod 512) | 387/512 | 193/255 | 255∗43=10965→16648→8224→ |     |
| --------- | --------- | ------- | ------- | ------------------------ | --- |
| 111111110 |           | 0.7559  | 0.7569  | →4112→2056→1028→         |     |
→514→257→386→193
| 511        | (mod 1024) | 783/1024 | 391/511 | 511→767∗29=22243→33365→ |     |
| ---------- | ---------- | -------- | ------- | ----------------------- | --- |
| 1111111110 |            | 0.7646   | 0.7652  | →50048→25024→12512→     |     |
→6256→3128→1564→
→782→391
| 1023        | (mod 2048) | 1089/2048 | 544/1023 | 1023∗11=11253→16880→ |     |
| ----------- | ---------- | --------- | -------- | -------------------- | --- |
| 11111111110 |            | 0.5317    | 0.5318   | →8440→4220→2110→     |     |
→1055∗11=11605→17408→
→8704→4352→2176→
→1088→544
2047∗11=22517→33776→
| 2047         | (mod 4096) | 3267/4096 | 1633/2047 |                   |     |
| ------------ | ---------- | --------- | --------- | ----------------- | --- |
| 111111111110 |            | 0.7976    | 0.7978    | →16888→8444→4222→ |     |
→2111∗11=23221→34832→
→17416→8708→4354→
→2177→3266→1633
|     | Table | 2. Decreasing | weak 3x+1 | paths, for x≡15 | (mod 16). |
| --- | ----- | ------------- | --------- | --------------- | --------- |

8 DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS
inwhichthem arethemultipliersateachstepandlisthenumberofoddelements
i
intheresultingtrajectory,andd(s)≥0. Thequantityc(s)isthe“asymptoticratio”
reported in the second column of the tables.
The“classbits”presentedinthesetablesarebinarystringscomprisingthebinary
expansion of the residue class written in reverse order. The set of these binary
strings together form a prefix code which by inspection certifies that every residue
class (mod 4096) is covered except −1 (mod 4096). The data on the far right in
the table gives the action on the smallest positive element in the congruence class
(resp. second smallest element for the class containing n = 1). In each case the
factorof decreaseonallelements ofthe progression(excluding the element n=1),
reportedasthe“worst-caseratio”inthetable,isthatgivenbythedecreaseonthis
particular element. (cid:3)
Todealwiththeresidueclass−1 (mod 2j),wenextshowthattherealwaysexists
a simple (but infinite) sequence of multipliers having the property that, starting
from n ≡ −1 (mod 2j), with n > 0 one arrives at a final integer n ′ that is only
slightly larger than the initial starting point n. We will later make use of this to
eliminate the congruence class −1+2j (mod 2j+1), in an induction on j.
Lemma 2.2. Let x, k, and j be positive integers such that x≡−1 (mod 2k), with
1 ≤ j ≤ k and j ≡ 1,5 (mod 6). Then the multiplier m = 2j+1 is an integer
3
satisfying m ≡ 1,5 (mod 6), with the property that the j-th iterate of mx satisfies
the bound
x+1 2j +2
Tj(mx)=x+ ≤ x,
2j 2j
and Tj(mx)≡−1 (mod 2k−j). If in addition x6≡−1 (mod 2k+1), then Tj(mx)6≡
−1 (mod
2k+1−j).
Proof. Since j ≡ 1,5 (mod 6), 2j ≡ 2,5 (mod 9), so m = 2j+1 is an odd integer
3
and m6≡0 (mod 3). Since mx≡−m (mod 2k), mx is odd, so
3mx+1 2jx+x+1
T(mx)= = .
2 2

|            |      | THE 3x+1  | SEMIGROUP |      | 9   |
| ---------- | ---- | --------- | --------- | ---- | --- |
|            | 2k)  | 2jx+x+1≡0 |           | 2j). |     |
| Since x≡−1 | (mod | and k ≥j, | (mod      | Thus |     |
|            |      | 2jx+x+1   | x+1       |      |     |
Tj(mx)=
|     |     |     | =x+ | .   |     |
| --- | --- | --- | --- | --- | --- |
|     |     | 2j  |     | 2j  |     |
x+1 ≡ 0 (mod 2k−j), so Tj(mx) ≡ −1 (mod 2k−j). If in addition x 6≡ −1
2j
(mod 2k+1), then x+1 6≡0 (mod 2k+1−j), so Tj(mx)6≡−1 (mod 2k+1−j). (cid:3)
2j
To makeuse ofLemma 2.2inaninductive proof,we needto establishthatafter
|     |     | ′ =T(j)(n) |     |     | ′   |
| --- | --- | ---------- | --- | --- | --- |
usingit onn to obtainn asingle 3x+1iterationappliedto n produces
′′
an integer n smaller than n. This is the aim of the following lemma, which gives
an inductive method of eliminating the class −1+2j (mod 2j+1) using a suitable
| integer multiplier | m , assuming | that m | is a wild integer. |     |     |
| ------------------ | ------------ | ------ | ------------------ | --- | --- |
Lemma 2.3. Suppose H ⊂ W. Let x ≡ −1 (mod 2k) and x 6≡ −1 (mod 2k+1),
for a fixed k ≥ 12. Now choose j so that j ≡ 1 (mod 6) and k−10 ≤ j ≤ k−5.
Then m = (2j +1)/3 is an integer, and if m ∈ W, then there exists s ∈ W such
sx∈Z
| that | and sx≤ 1235x. |     |     |     |     |
| ---- | -------------- | --- | --- | --- | --- |
1264
Proof. First, note that for all k ≥12, since j ≡1 (mod 6) and j ≥k−10≥2, we
FromLemma2.2,m∈ZandTj(mx)=x+x+1,sothereexistss
| havej ≥7. |     |      |     |        | ∈W  |
| --------- | --- | ---- | --- | ------ | --- |
|           |     |      |     | 2j     | 1   |
|           | Z,  | x+1, |     | 2k−j), |     |
such that s 1 mx ∈ s 1 mx = x+ s 1 mx ≡ −1 (mod and s 1 mx 6≡ −1
2j
(mod 2k+1−j). But k−j ≤ 10, so s mx 6≡ −1 (mod 211). Thus from Lemma 2.1,
1
there exists s ∈ W such that s (s mx) ∈ Z and s (s mx) ≤ 76/79(s mx). Now
|          | 2                  | 2 1       | 2   | 1   | 1   |
| -------- | ------------------ | --------- | --- | --- | --- |
| j ≥7 and | the bound of Lemma | 2.2 gives |     |     |     |
2j
|           |         | x+1    | +2 130   |     |         |
| --------- | ------- | ------ | -------- | --- | ------- |
|           |         | x+ ≤   | x≤       | x,  |         |
|           |         | 2j     | 2j 128   |     |         |
|           | 76130x= | 1235x. |          |     | (cid:3) |
| so that s | s mx≤   |        |          |     |         |
| 2         | 1 79128 | 1264   |          |     |         |
|           |         | Wild   | Integers |     |         |
3.
The wild integers are the integers in the wild semigroup W. The “multiplier”
approach begun in §2 required the use of multipliers that are wild integers, and
indicated that in taking this approach one would need to consider an infinite set
of multipliers. This in turn seems to require understanding the complete structure

| 10  |     | DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS |     |     |     |     |     |
| --- | --- | ---------------------------------- | --- | --- | --- | --- | --- |
of the integer elements in W, which leads to investigation of the wild numbers
conjecture.
In this section we establish properties of wild integers, giving criteria for estab-
lishingtheirexistence. WefirstshowthattheelementsinH in§2arewildintegers.
| Here we write | g(n)= | 3n+2. |     |     |     |     |     |
| ------------- | ----- | ----- | --- | --- | --- | --- | --- |
2n+1
Lemma 3.1. The set H = {5,7,11,13,23,29,43} is contained in the wild semi-
−1.
| group W | =S  |     |     |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- |
Proof. Table 3 below gives certificates showing that the elements in H belong to
W,representingthemintermsofthe generatorsofW. The tableusesthe notation
g(n)= 3n+2,forn≥1. Asidefromep=5,theseidentitieswerefoundbycomputer
2n+1
(cid:3)
| search by | Allan | Wilks, see | §2 of [3]. |     |     |     |     |
| --------- | ----- | ---------- | ---------- | --- | --- | --- | --- |
The following lemma uses the truth of the weak 3x+1 conjecture on an initial
| interval to | extend | the range | on which the | wild numbers conjecture |     | holds. |     |
| ----------- | ------ | --------- | ------------ | ----------------------- | --- | ------ | --- |
Lemma 3.2. Suppose that the weak conjecture holds for 1≤n≤2j−2 and
3x+1
that the wild numbers conjecture holds for 1 ≤ m ≤ 2j−1, with j ≥ 16. Then the
189
| wild numbers | conjecture |     | holds for 1≤m≤ | 2j+1−1. |     |     |     |
| ------------ | ---------- | --- | -------------- | ------- | --- | --- | --- |
189
2j−1 2j+1−1
Proof. It suffices to prove that every prime q with < q ≤ lies in
|     |     |     |     | 189 |     | 189 |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
W. Proceeding by induction on increasing q, we may assume every prime p with
3 < p < q lies in W. It now suffices to prove: There exists a positive integer
n ≤ 2j −2 with nq ∈ W. For if so, then the induction hypothesis implies that
n ∈ S so that q = 1 ·nq ∈ W. In establishing this we will consider only those
n
n such that nq ≡ −1 (mod 9). Then nq = 3l+2 for some positive integer l, and
nq =t·(2l+1) where t= 3l+2 ∈W. Thus it will suffice to show 2l+1∈W.
2l+1
Tocarrythisout,defineaasthe leastpositiveresiduewithaq ≡−1(mod9),so
that0<a<9. Forn inthe arithmeticprogressionn=9k+a,settingnq =3l+2,
we have
|         | nq−2 |      | 2                    |     |        | 2aq−1 |     |
| ------- | ---- | ---- | -------------------- | --- | ------ | ----- | --- |
| 2l+1=2( |      | )+1= | ((9k+a)q−2)+1=6qk+r, |     | with r | :=    | .   |
|         |      | 3    | 3                    |     |        |       | 3   |

|     |                                          |     |     | THE    | 3x+1    | SEMIGROUP |     |     | 11  |
| --- | ---------------------------------------- | --- | --- | ------ | ------- | --------- | --- | --- | --- |
| 5   | = (1)2·(11)2·                            |     | 17  | · 26 · | 83 · 98 | · 125     |     |     |     |
|     | 2                                        | 7   | 11  | 17     | 55 65   | 83        |     |     |     |
|     | = (1)2·g(3)2·g(5)·g(8)·g(27)·g(32)·g(41) |     |     |        |         |           |     |     |     |
2
| 7   | = (1)2·                                                 | 11  | · 26 · | 35 · 215 | · 299 | · 323 · 371 | · 398 |     |     |
| --- | ------------------------------------------------------- | --- | ------ | -------- | ----- | ----------- | ----- | --- | --- |
|     | 2                                                       | 7   | 17     | 23 143   | 199   | 215 247     | 265   |     |     |
|     | = (1)2·g(3)·g(8)·g(11)·g(71)·g(99)·g(107)·g(123)·g(132) |     |        |          |       |             |       |     |     |
2
|     | (1)2·(11)2· |     | 26  | 35  | 215 299 | 323 | 371 398 |     |     |
| --- | ----------- | --- | --- | --- | ------- | --- | ------- | --- | --- |
| 11  | =           |     |     | · · | ·       | ·   | · ·     |     |     |
|     | 2           | 7   | 17  | 23  | 143 199 | 215 | 247 265 |     |     |
(1)2·g(3)2·g(8)·g(11)·g(71)·g(99)·g(107)·g(123)·g(132)
=
2
| 13  | = (1)3·(11)2·(17)3·(26)2·                                       |     |     |     |     | 35 · 215 | · 299 · 323 · | 371 · 398 |     |
| --- | --------------------------------------------------------------- | --- | --- | --- | --- | -------- | ------------- | --------- | --- |
|     | 2                                                               | 7   |     | 11  | 17  | 23 143   | 199 215       | 247 265   |     |
|     | = (1)3·g(3)2·g(5)3·g(8)2·g(11)·g(71)·g(99)·g(107)·g(123)·g(132) |     |     |     |     |          |               |           |     |
2
| 23  | = (1)5· | 11      | · 26 · | 35 · 47 | · 137 · | 155 · 206 | · 215 ·(299)2· | 323 · 353 | · 371 · |
| --- | ------- | ------- | ------ | ------- | ------- | --------- | -------------- | --------- | ------- |
|     | 2       | 7       | 17     | 23 31   | 91      | 103 137   | 143 199        | 215 235   | 247     |
|     | ·       | (398)2· | 530    |         |         |           |                |           |         |
|     |         | 265     | 353    |         |         |           |                |           |         |
(1)5·g(3)·g(8)·g(11)·g(15)·g(45)·g(51)·g(68)·g(71)·g(99)2
|     | =   |     |     |     |     |     |     |     | ·   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
g(107)·g(117)·g(123)·g(132)2·g(176)
·
| 29  | = (1)5·(11)4·(17)2·(26)2·                                |     |     |     |     | 29 · 38 | ·(83)2·(98)2·(125)2 |     |     |
| --- | -------------------------------------------------------- | --- | --- | --- | --- | ------- | ------------------- | --- | --- |
|     | 2                                                        | 7   |     | 11  | 17  | 19 25   | 55 65               | 83  |     |
|     | = (1)5·g(3)4·g(5)2·g(8)2·g(9)·g(12)·g(27)2·g(32)2·g(41)2 |     |     |     |     |         |                     |     |     |
2
| 43  | = (1)11·(11)5·(17)2·(26)3· |           |       |       |         | 29 · 35   | · 38 ·(83)2·(98)2·(125)2· |       | 215 · |
| --- | -------------------------- | --------- | ----- | ----- | ------- | --------- | ------------------------- | ----- | ----- |
|     | 2                          |           | 7     | 11    | 17      | 19 23     | 25 55                     | 65 87 | 143   |
|     | ·                          | 299 · 305 | · 323 | · 344 | · 371 · | 398 · 458 |                           |       |       |
|     |                            | 199 203   | 215   | 229   | 247     | 265 305   |                           |       |       |
(1)11·g(3)5·g(5)2·g(8)3·g(9)·g(11)·g(12)·g(27)2·g(32)2·g(41)2
|     | =   |     |     |     |     |     |     |     | ·   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
2
· g(71)·g(99)·g(101)·g(107)·g(114)·g(123)·g(132)·g(152)
|     | Table |     | 3. Membership |     | certificates |     | in W for | members of | H.  |
| --- | ----- | --- | ------------- | --- | ------------ | --- | -------- | ---------- | --- |
The condition aq ≡−1 (mod 9) gives r ≡−1 (mod 6), and r (mod 6q) is invert-
ible (mod 6q). For the given prime q the values a and r are determined, and we
| need to                  | find | a suitable | value | of  | k. If | 0≤k<6q | then:  |             |     |
| ------------------------ | ---- | ---------- | ----- | --- | ----- | ------ | ------ | ----------- | --- |
|                          |      |            |       |     |       |        | 2j+1−1 | 2           |     |
| n=9k+a≤9(6q−1)+a<54q≤54( |      |            |       |     |       |        | )=     | (2j+1−1)≤2j | −2, |
|                          |      |            |       |     |       |        | 189    | 7           |     |
so n ∈ S by hypothesis. Therefore it suffices to prove: For each prime q with
| 2j−1 |     | 2j+1−1 |       |        |            |     |          |            |     |
| ---- | --- | ------ | ----- | ------ | ---------- | --- | -------- | ---------- | --- |
| <q   | ≤   |        | there | exists | an integer | 0≤k | <6q such | that 6qk+r | ∈W. |
| 189  |     | 189    |       |        |            |     |          |            |     |
Define a positive integer to be q-smooth if all its prime factors are smaller than
q. LetΣ denote the setofq-smoothintegerss with 0<s<6q andgcd(s,6q)=1.
q
Then every s ∈ Σ is a product of primes p with 5 ≤ p < q, and the induction
q

| 12         |        |         | DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS |      |        |     |     |     |     |
| ---------- | ------ | ------- | ---------------------------------- | ---- | ------ | --- | --- | --- | --- |
| hypothesis |        | implies | that                               | s∈W. |        |     |     |     |     |
|            | Claim. | If q    | ≥256 then                          | |Σ   | |>q−1. |     |     |     |     |
q
Assuming the claimis true, we canapplyit in oursituationbecause q > 2j−1 ≥
189
216−1
|     | >   | 346. The | claim | implies | that Σ | contains | more than half | of the | invertible |
| --- | --- | -------- | ----- | ------- | ------ | -------- | -------------- | ------ | ---------- |
| 189 |     |          |       |         |        | q        |                |        |            |
residueclasses(mod6q),sinceφ(q)=2(q−1). Thereforeinthe groupofinvertible
−1
residue classes (mod 6q), the sets Σ q and r·Σ must meet, since each contains
q
morethanhalfoftheclasses. Therefores ≡r·s −1 (mod6q),forsomes ,s ∈Σ .
|     |     |     |     |     |     | 1   | 2   |     | 1 2 q |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
Now s s ≡ r (mod 6q), and we may define k ≥ 0 by setting s s = 6qk + r.
|     | 1   | 2   |     |     |     |     |     | 1 2 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Since each s ∈ Σ ⊆ W we have 6qk+r ∈ W. Since s ,s < 6q we find that
|     |     | i   | q   |     |     |     | 1   | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
k <6q, as required. Thus the proof of Lemma 3.2 will be complete once the claim
is established.
To prove the claim, since φ(6q)=2q−2 we may reformulate it as the assertion:
there are at most q−2 invertible residue classes below 6q which are not q-smooth.
The non-q-smooth numbers below 6q relatively prime to q consist of the primes q ′
|     |     | ′   |     |     |     | ′   | ′   |     | ′   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
with q <q <6q together with the integers 5q where q is prime with q <q < 6q.
5
| Thus | we  | must | show that | for | q >256, |     |     |     |     |
| ---- | --- | ---- | --------- | --- | ------- | --- | --- | --- | --- |
6
| (2) |     |     |     | (π(6q)−π(q))+π( |     | q)−π(q)≤q−2. |     |     |     |
| --- | --- | --- | --- | --------------- | --- | ------------ | --- | --- | --- |
5
The left side of (2) is O( q ) by the prime number theorem, so (2) holds for
logq
all sufficiently large q; it remains to establish the specific bound. We use explicit
inequalitiesforprimecountingfunctionsduetoRosserandSchoenfeld[5,Theorems
| 1   | and 2], | which | state that | for | all x≥17, |       |     |     |     |
| --- | ------- | ----- | ---------- | --- | --------- | ----- | --- | --- | --- |
|     |         |       |            |     | x         |       | x   |     |     |
| (3) |         |       |            |     | <π(x)<    |       | ,   |     |     |
|     |         |       |            |     | logx      | logx− | 3   |     |     |
2
| and | also | that, | for all x≥114, |     |       |     |     |     |     |
| --- | ---- | ----- | -------------- | --- | ----- | --- | --- | --- | --- |
|     |      |       |                |     |       | 5 x |     |     |     |
|     |      |       |                |     | π(x)< |     | .   |     |     |
4logx
| The | first | of these | inequalities |        | gives    |     |        |     |     |
| --- | ----- | -------- | ------------ | ------ | -------- | --- | ------ | --- | --- |
|     |       |          |              |        |          | 6x  | 6x     |     |     |
|     |       |          |              | π(6x)≤ |          |     | ≤      |     |     |
|     |       |          |              |        | log(6x)− |     | 3 logx |     |     |
2

|     |     |     | THE | 3x+1 | SEMIGROUP |     |     | 13  |
| --- | --- | --- | --- | ---- | --------- | --- | --- | --- |
3.
| since log6≥ | The | second | gives, | for x≥256, |     |     |     |     |
| ----------- | --- | ------ | ------ | ---------- | --- | --- | --- | --- |
2
6x
|     |     | 6   |      | 5   |     |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- |
|     |     | π(  | x) < |     | 5   |     |     |     |
4(cid:18)log(6x)(cid:19)
5
5
|     |     |     |     | 3 x |     | logx |     |     |
| --- | --- | --- | --- | --- | --- | ---- | --- | --- |
<
2logx(cid:18)logx+log6(cid:19)
5
1
3 x
|     |     |     | <   |               | 1−  | 6     |           |     |
| --- | --- | --- | --- | ------------- | --- | ----- | --------- | --- |
|     |     |     |     | 2logx(cid:18) |     | logx+ | 1(cid:19) |     |
6
3 x
|     |     |     | <   |     | −2, |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
2logx
where we used log6 > 1, and x≥256 was used at the last step. Combining these
|               |                  | 5 6 |           |     |        |         |     |     |
| ------------- | ---------------- | --- | --------- | --- | ------ | ------- | --- | --- |
| bounds gives, | for x≥256>e11/2, |     |           |     |        |         |     |     |
|               |                  |     | 6         |     | 11     | x       |     |     |
|               | π(6x)+π(         |     | x)−2π(x)< |     |        | −2≤x−2, |     |     |
|               |                  |     | 5         |     | 2 logx |         |     |     |
(cid:3)
| which proves | the claim. |     |            |     |           |     |     |     |
| ------------ | ---------- | --- | ---------- | --- | --------- | --- | --- | --- |
|              |            |     | Completion |     | of Proofs |     |     |     |
4.
| Proof of | Theorem 1.1. |     |         |               |     |        |                   |      |
| -------- | ------------ | --- | ------- | ------------- | --- | ------ | ----------------- | ---- |
|          |              | The | theorem | is equivalent |     | to the | truth of the weak | 3x+1 |
conjecture and the wild numbers conjecture. Together these two conjectures imply
that the semigroupS contains allrationals a =a· 1 with b6≡0 (mod 3). However
|     |     |     |     |     | b   | b   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
S contains norational a in lowestterms with b≡0 (mod 3), because no generator
b
of S contains a multiple of 3 in its denominator. Conversely, if S contains all such
| rationals, | then both | conjectures |     | hold. |     |     |     |     |
| ---------- | --------- | ----------- | --- | ----- | --- | --- | --- | --- |
Weprovetheweak3x+1conjectureandwildnumbersconjecturesimultaneously
| by induction | on k ≥12, | using | the | following | three | inductive | hypotheses. |     |
| ------------ | --------- | ----- | --- | --------- | ----- | --------- | ----------- | --- |
(1) For each integer x > 1 with x 6≡ −1 (mod 2k) there is an element s ∈ W
| such that | sx is an | integer | and sx≤ | 1235x. |     |     |     |     |
| --------- | -------- | ------- | ------- | ------ | --- | --- | --- | --- |
1264
| (2) The | weak 3x+1 | conjecture |     | is true | for 1≤n≤2k−2. |     |     |     |
| ------- | --------- | ---------- | --- | ------- | ------------- | --- | --- | --- |
2k−1.
| (3) The | wild integers | conjecture |     | is true | for 1≤m≤ |     |     |     |
| ------- | ------------- | ---------- | --- | ------- | -------- | --- | --- | --- |
189
We treat the induction step first, and the base case afterwards. We suppose the
inductivehypothesesholdforsomek ≥12,andmustshowshowthey thenholdfor
k+1.

| 14  | DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS |     |     |     |     |
| --- | ---------------------------------- | --- | --- | --- | --- |
Hypotheses (2) and (3) for k permit Lemma 3.2 to apply, whence for k ≥ 16
we conclude that inductive hypothesis (3) holds for k+1. For the remaining cases
12 ≤ k ≤ 15 we verify inductive hypothesis (3) for k+1 directly by computation,
| which is included | in the base | case below. |     |     |     |
| ----------------- | ----------- | ----------- | --- | --- | --- |
Inductive hypothesis (1) for k gives that all elements smaller than 2k+1 − 1
except possibly 2k −1 can be decreased by multiplication by an element of W to
a smaller integer. We wish to apply Lemma 2.3 to show that all elements in the
congruence class −1+2k (mod 2k+1) can also be decreased by multiplication by
an element of W to an integer smaller by the multiplicative factor 1235. First,
1264
Lemma3.1 showsthat the elements ofH belong toW, establishingone hypothesis
2j+1
of Lemma 2.3. Second, the other multiplier m= in the hypothesis of Lemma
3
|                   |      |                       | 2(k+1)−6+1 | 2k+1−1, |        |
| ----------------- | ---- | --------------------- | ---------- | ------- | ------ |
| 2.3 has j =k−5−(k | (mod | 6)), and satisfies m≤ |            | ≤       | so m∈W |
|                   |      |                       | 3          | 189     |        |
byinductivehypothesis(3), whichisalreadyestablishedtoholdfork+1. Thusall
the hypotheses of Lemma 2.3 are satisfied, and its conclusionverifies the inductive
| hypothesis (1) | for k+1. |     |     |     |     |
| -------------- | -------- | --- | --- | --- | --- |
Next,inductivehypothesis(1)fork+1establishesthedecreasingpropertyforall
integers 1<n≤2k+1−2, hence the weak 3x+1 conjecture follows for all integers
in this range. This verifies inductive hypothesis (2) for k+1, and so completes the
| induction step. |     |     |     |     |     |
| --------------- | --- | --- | --- | --- | --- |
It remains to treat the base case, which is k = 12 for hypotheses (1) and (2),
and k = 16 for hypothesis (3). For k = 12 inductive hypothesis (1) is verified by
Lemma2.1. The inductive hypothesis (2)for k =12 is verifiedby the fact thatthe
| 3x+1 conjecture | has been | checked over the range | 1≤n≤212 | =4096. |     |
| --------------- | -------- | ---------------------- | ------- | ------ | --- |
Finally we must verify inductive hypothesis (3) for k = 16. This requires veri-
216−1 65535
fying the wild numbers conjecture for 1≤m ≤ = < 400. It suffices to
189 189
do this for all primes below 400, except p = 3. Representations in the generators
of W for all such primes below 50, are given in [3]. (Table 3 gives representations
for some of these primes.) For primes 50≤p≤400,one can check the criterionby
computer using the method of Lemma 3.2, finding by computer searcha q-smooth
number in the appropriate arithmetic progression,for eachprime q in the interval,

|     |     | THE 3x+1 | SEMIGROUP |     | 15  |
| --- | --- | -------- | --------- | --- | --- |
conjecturefor1<x<105.
| andusingthe | truthofthe | 3x+1 |     | Infact,this | q-smooth |
| ----------- | ---------- | ---- | --- | ----------- | -------- |
calculation can be carried out by computer for every q with 11 < q < 400, and
only the certificates for p = 5, p = 7, p = 11 in Table 3 are needed to begin the
2aq−1
induction. As an example, for q = 13 we have a = 2 and r = = 17, and the
3
| arithmetic | progression78k+17 | contains   | 875=53·7. |     | (cid:3) |
| ---------- | ----------------- | ---------- | --------- | --- | ------- |
|            |                   | Concluding | Remarks   |     |         |
5.
The proofs in this paper are computer-intensive. Computer experimentation
playedanimportantrolein the discoveryofthe patterns underlyingthe induction.
This included the efficacy of using multipliers to eliminate congruence classes
(mod 2k) in §2, and in uncovering the existence of the “intractable” residue class
−1 (mod 2k). If one had studied the problem without using the computer, the
2k)
“intractable” case −1 (mod could have been uncovered first, and this might
havediscouragedfurtherinvestigationofthisproofapproach. Itwasalsoimportant
to have the evidence detailed in [3], which provided a strong element of confidence
| in the truth | of the weak | 3x+1 conjecture | and wild numbers | conjecture. |     |
| ------------ | ----------- | --------------- | ---------------- | ----------- | --- |
Extensivecomputations wereneeded to find the data in the tables. Once found,
thisdatainthetablesprovides“succinctcertificates”forcheckingcorrectnessofthe
congruenceclassproperties,whichcanbe verifiedbyhand. Similarlytheinduction
| step is in | principle checkable | by hand. |     |     |     |
| ---------- | ------------------- | -------- | --- | --- | --- |
The proof methods developed in this paper should apply more generally in de-
termining the integers in various multiplicative semigroups of rationals having a
similar nature.
Acknowledgments. TheauthorsthankAllanWilksforhelpfulcomputationscon-
cerningthewildsemigroupinLemma3.1. Theythankthereviewerformanyuseful
comments,includingasuggestedrevisionoftheproofofLemma3.2incorporatedin
this version. The secondauthordid mostofhis workonthis paperwhile employed
| at AT&T | Labs. |     |     |     |     |
| ------- | ----- | --- | --- | --- | --- |

| 16  |     | DAVIDAPPLEGATEANDJEFFREYC.LAGARIAS |     |     |     |     |     |
| --- | --- | ---------------------------------- | --- | --- | --- | --- | --- |
References
[1] H. Farkas, Variants of the 3N +1 problem and multiplicative semigroups, in: Geometry,
SpectralTheory,GroupsandDynamics: ProceedingsinMemoryofRobertBrooks(M.Entov,
Y. Pinchover and M. Sageev, Eds.), Israel Mathematical Conference Proceedings, Amer.
Math.Soc.,Providence2005,toappear.
[2] J.C.Lagarias,The3x+1problemanditsgeneralizations,Amer.Math.Monthly92(1985),
3–21.
| J.C.Lagarias,Wild |     | and Wooley | numbers,Amer.Math.Monthly,toappear. |     |     |     |     |
| ----------------- | --- | ---------- | ----------------------------------- | --- | --- | --- | --- |
[3]
3x+1
| [4] T. Oliveira | e Silva,      | Maximum                          | excursion |     | and stopping | time record-holders | for the |
| --------------- | ------------- | -------------------------------- | --------- | --- | ------------ | ------------------- | ------- |
| problem:        | computational | results,Math.Comp.68,No.1(1999), |           |     |              | 371–384.            |         |
[5] J.B.RosserandL.Schoenfeld,Approximateformulasforsomefunctionsofprimenumbers,
| IllinoisJ.Math.6(1962), |             |     | 64–94. |     |     |          |               |
| ----------------------- | ----------- | --- | ------ | --- | --- | -------- | ------------- |
| [6] E.                  | Roosendaal, | On  | the    | 3x  | + 1 | problem, | web document: |
3x
http://personal.computrain.nl/eric/wondrous/. (Distributed computation for + 1
problemstatistics.)
| [7] P.Schogt, | The Wild | Numbers,FourWallsEightWindows: |     |     |     | NewYork1998. |     |
| ------------- | -------- | ------------------------------ | --- | --- | --- | ------------ | --- |
[8] G. J. Wirsching, The dynamical system on the natural numbers generated by the 3n+1
| function,LectureNotesinMath.No.1681, |               |              |     |     | Springer-Verlag: | Berlin1998. |     |
| ------------------------------------ | ------------- | ------------ | --- | --- | ---------------- | ----------- | --- |
| AT&T                                 | Laboratories, | FlorhamPark, |     | NJ  | 07932-0971       |             |     |
E-mail address:
david@research.att.com
| Departmentof | Mathematics,University      |     |     |     | ofMichigan,AnnArbor,MI |     | 48109-1109 |
| ------------ | --------------------------- | --- | --- | --- | ---------------------- | --- | ---------- |
| E-mail       | address: lagarias@umich.edu |     |     |     |                        |     |            |