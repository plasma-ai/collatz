| Canadian |     | Journal | of Mathematics |            | 48 (1996), | 1154–1169. |          |     |     |
| -------- | --- | ------- | -------------- | ---------- | ---------- | ---------- | -------- | --- | --- |
|          |     |         | THE 3x+1       | CONJUGACY  |            |            | MAP      |     |     |
|          |     | Daniel  | J.             | Bernstein, | Jeffrey    | C.         | Lagarias |     |     |
19960215
Abstract.
|     |     | The3x+1mapT |     | andtheshiftmapSaredefinedbyT(x)=(3x+1)/2 |     |     |     |     |     |
| --- | --- | ----------- | --- | ---------------------------------------- | --- | --- | --- | --- | --- |
forxodd,T(x)=x/2forxeven,whileS(x)=(x−1)/2forxodd,S(x)=x/2for
|     | x even.         | The 3x+1 | conjugacy    | map Φ | on the 2-adic         | integers | Z2  | conjugates | S to T, |
| --- | --------------- | -------- | ------------ | ----- | --------------------- | -------- | --- | ---------- | ------- |
|     | i.e.,Φ◦S◦Φ−1=T. |          | ThemapΦmod2n |       |                       |          |     | onZ/2nZ.   |         |
|     |                 |          |              |       | inducesapermutationΦn |          |     |            | We      |
2n−4
|     | study the                    | cycle    | structure of | Φn. In                                 | particular | we show | that it     | has order | for       |
| --- | ---------------------------- | -------- | ------------ | -------------------------------------- | ---------- | ------- | ----------- | --------- | --------- |
|     | n≥6. Wealsocount1-cyclesofΦn |          |              | fornupto1000;theresultssuggestthatΦhas |            |         |             |           |           |
|     | exactlytwo                   | oddfixed | points.      | The resultsgeneralizeto                |            |         | theax+bmap, |           | whereabis |
odd.
|     |      |         |          | 1. Introduction |        |      |          |     |     |
| --- | ---- | ------- | -------- | --------------- | ------ | ---- | -------- | --- | --- |
| The | 3x+1 | problem | concerns | iteration       | of the | 3x+1 | function |     |     |
(cid:26)
|       |     |     |       | (3x+1)/2 | if  | x≡1(mod2) |     |     |     |
| ----- | --- | --- | ----- | -------- | --- | --------- | --- | --- | --- |
| (1.1) |     |     | T(x)= |          |     |           |     |     |     |
|       |     |     |       | x/2      | if  | x≡0(mod2) |     |     |     |
on the integers Z. The well-known 3x+1 Conjecture asserts that, for each posi-
tive integer n, some iterate Tk(n) equals 1, i.e., all orbits on the positive integers
| eventually | reach | the | cycle {1,2}. |     |     |     |     |     |     |
| ---------- | ----- | --- | ------------ | --- | --- | --- | --- | --- | --- |
The 3x+1 function (1.1) is defined on the larger domain Z of 2-adic integers.
2
It is a measure-preserving map on Z with respect to the 2-adic measure, and it
2
is strongly mixing, so it is ergodic; see [8]. More is true. Let S : Z → Z be the
|        |           |     |            |                  |               |     |     |     | 2 2 |
| ------ | --------- | --- | ---------- | ---------------- | ------------- | --- | --- | --- | --- |
| 2-adic | shift     | map | defined by |                  |               |     |     |     |     |
|        |           |     |            | (cid:26) (x−1)/2 | if x≡1(mod2)  |     |     |     |     |
| (1.2)  |           |     | S(x)=      |                  |               |     |     |     |     |
|        |           |     |            | x/2              | if x≡0(mod2); |     |     |     |     |
|        | (cid:80)∞ |     | (cid:80)∞  |                  |               |     |     |     |     |
i.e., S( b 2i) = b 2i, if each b is 0 or 1. Then T is topologically
|           | i=0 | i        | i=0                | i+1 | i   |     |      |     |     |
| --------- | --- | -------- | ------------------ | --- | --- | --- | ---- | --- | --- |
| conjugate | to  | S: there | is a homeomorphism |     | Φ:Z | →Z  | with |     |     |
|           |     |          |                    |     |     | 2   | 2    |     |     |
Φ◦S◦Φ−1
| (1.3) |     |     |     |     | =T. |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
In fact T is metrically conjugate to S: one map Φ satisfying (1.3) preserves the
| 2-adic | measure. | Thus | T is Bernoulli. |     |     |     |     |     |     |
| ------ | -------- | ---- | --------------- | --- | --- | --- | --- | --- | --- |
The map Φ is determined by (1.3) up to multiplication on the right by an au-
tomorphism of the shift S. It is known that the automorphism group of S is
| 1991Mathematics |     |     | Subject Classification. |     | Primary11B75. |     |     |     |     |
| --------------- | --- | --- | ----------------------- | --- | ------------- | --- | --- | --- | --- |
TypesetbyAMS-TEX
1

2 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS
isomorphictoZ/2Z, withnontrivialelementV(x)=−1−x. (See[6, Theorem6.9]
and the introduction to [3].) We obtain a unique function Φ by adding to (1.3) the
side condition Φ(0)=0. We call Φ the 3x+1 conjugacy map. This function has
been constructed several times, apparently first in [8], where Φ−1 is denoted Q ,
∞
and also in [1], [2].
An important property of Φ is that it is solenoidal. Here we say that a function
f on Z is solenoidal if, for every n, it induces a function mod 2n, i.e.,
2
x≡y (mod2n) =⇒ f(x)≡f(y)(mod2n).
This solenoidal property, together with Φ(0)=0, implies that
(1.4) Φ(x)≡x(mod2).
For completeness, we give a self-contained proof that Φ is unique. Let Φ and Φ(cid:48)
be two invertible functions satisfying (1.3) and (1.4). Write Q and Q(cid:48) for their
inverses. Then S◦Q=Q◦T and S◦Q(cid:48) =Q(cid:48)◦T, and (1.4) gives Q≡Q(cid:48) (mod2).
IfQ≡Q(cid:48) (mod2k)thenQ◦T =Q(cid:48)◦T (mod2k),soS◦Q≡S◦Q(cid:48) (mod2k). Now
S ◦Q and S ◦Q(cid:48) agree in the bottom k bits, and Q and Q(cid:48) agree in the bottom
bit, so Q and Q(cid:48) agree in the bottom k+1 bits. Hence Q ≡ Q(cid:48) (mod2k+1). By
induction Q≡Q(cid:48) (mod2k) for every k, so Q=Q(cid:48), so Φ=Φ(cid:48).
There is an explicit formula for Φ−1 ([8]). Let Tm denote the mth iterate of T.
Then
∞
(cid:88)
(1.5) Φ−1(x)= (Ti(x)mod2)2i.
i=0
This implies (1.3) and (1.4), and also shows that Φ−1 is solenoidal.
There is also an explicit formula for Φ ([2]). For x∈Z , expand x as
2
(cid:88)
x= 2dl,
l
in which {d } is a finite or infinite sequence with 0≤d <d <···. Then
l 1 2
(cid:88)
(1.6) Φ(x)=− 3−l2dl.
l
This also implies (1.3) and (1.4), and shows that Φ is solenoidal.
Various properties of the 3x+1 map under iteration can be formulated in terms
of properties of Φ. The 3x+1 Conjecture is reformulated as follows ([2], [8]). Here
Z+ denotes the positive integers.
3x+1 Conjecture. Z+ ⊆Φ(1Z).
3
Furthermore, it is known that Φ(Q∩Z )⊆Q∩Z . (This is easily proven from
2 2
(1.6); see [2].) The following conjecture is proposed in [8].

|             |             | THE   | 3x+1 CONJUGACY |     | MAP |     | 3   |
| ----------- | ----------- | ----- | -------------- | --- | --- | --- | --- |
| Periodicity | Conjecture. | Φ(Q∩Z | 2 )=Q∩Z        |     | 2 . |     |     |
This would imply that the 3x+1 function T has no divergent trajectories on
|     |     | (cid:8) |     | (cid:9) |     |     |     |
| --- | --- | ------- | --- | ------- | --- | --- | --- |
Z. Recall that a trajectory Tk(n):k ≥1 is divergent if it contains an infinite
|           |                    |     | (cid:12) (cid:12)Tk(n)(cid:12)→∞ | (cid:12) |      |                 |     |
| --------- | ------------------ | --- | -------------------------------- | -------- | ---- | --------------- | --- |
| number of | distinct elements, | so  | that                             |          | as k | →∞. In fact, if |     |
(cid:26)
|     |     |      | (3x+k)/2 | if  | x≡1(mod2), |     |     |
| --- | --- | ---- | -------- | --- | ---------- | --- | --- |
|     | T   | (x)= |          |     |            |     |     |
3,k
|     |     |     | x/2 | if  | x≡0(mod2), |     |     |
| --- | --- | --- | --- | --- | ---------- | --- | --- |
then the Periodicity Conjecture is equivalent to the assertion that, for all k ≡
±1 (mod6), the 3x+k function has no divergent trajectories on Z. (This follows
| from [9, | Corollary 2.1b].) |     |     |     |     |     |     |
| -------- | ----------------- | --- | --- | --- | --- | --- | --- |
This paper studies the 3x+1 conjugacy map Φ for its own sake. The function
Z/2nZ.
Φ is a solenoidal bijection; it induces permutations Φ n of Our object is to
determine properties of the cycle structure of the permutations Φ . In effect, our
n
resultsgiveinformationabouttheiteratesΦk ofΦ. WeproveinparticularthatΦ
n
2n−4,
| contains | three “long” | cycles of | length | for | all n≥6. |     |     |
| -------- | ------------ | --------- | ------ | --- | -------- | --- | --- |
We remark that the results we prove are not related to the 3x+1 Conjecture
Tk
in any immediate way; indeed for the iterates the conjugacy (1.3) gives Φ◦
Sk ◦Φ−1 = Tk, a relation which does not involve Φk for any k ≥ 2. We do note
that the Periodicity Conjecture is equivalent, for any k ≥ 1, to the assertion that
Φk(Q∩Z )=Q∩Z . Consequently information about Φk may conceivably prove
2 2
| useful in | resolving the | Periodicity | Conjecture. |     |     |     |     |
| --------- | ------------- | ----------- | ----------- | --- | --- | --- | --- |
Thecontentsofthepaperareasfollows. In§2wegiveatableofthecyclelengths
of Φ for n ≤ 20. This table motivated our results. We also give data on 1-cycles
n
of Φ n for n≤1000. We conjecture that Φ has exactly two odd fixed points. In §3
we formulate results on the progressive stabilization of the “long” cycles of Φ . In
n
| §4 we generalize | these | results | to the conjugacy  |               | map for | the ax+b function |     |
| ---------------- | ----- | ------- | ----------------- | ------------- | ------- | ----------------- | --- |
|                  |       |         | (cid:26) (ax+b)/2 | if x≡1(mod2)  |         |                   |     |
|                  | T     | (x)=    |                   |               |         |                   |     |
|                  | a,b   |         | x/2               | if x≡0(mod2), |         |                   |     |
whereabisodd. Weprovealltheseresultsin§5. TheproofsarebasedonTheorem
5.1,whichkeepstrackofthehighest-ordersignificantbitintheorbitofxmod2n+2.
In §6 we reconsider “short” cycles of Φ , and present a heuristic argument that
n
relates their asymptotics to the number of global periodic points. This heuristic is
| consistent | with the data | on 1-cycles | presented | in  | §2. |     |     |
| ---------- | ------------- | ----------- | --------- | --- | --- | --- | --- |
Therearetwoappendicesonsolenoidalmaps. AppendixAshowstheequivalence
of“solenoidalbijection,”“solenoidalhomeomorphism,”and“2-adicisometry.” Ap-
pendix B shows that a wide class of functions U generalizing the 3x+1 map T are
| conjugate | to the 2-adic | shift S | by a solenoidal | conjugacy |     | map Φ . |     |
| --------- | ------------- | ------- | --------------- | --------- | --- | ------- | --- |
U
Finally, we note that, for odd k, the map Q(x) = kx conjugates the 3x + 1
function to the 3x+k function; i.e., Q◦T ◦Q−1 =T . Thus the cycle structure
3,k
of the permutations mod 2n of all the conjugacy maps Φ are identical. Other
3,k
properties of the 3x+1 conjugacy map appear in [2], [10], [11]. In particular, Φ
Φ−1
| and | are nowhere | differentiable | on Z | 2 ; see [10], | [2]. |     |     |
| --- | ----------- | -------------- | ---- | ------------- | ---- | --- | --- |
We thank Mike Boyle and Doug Lind for supplying references concerning the
automorphism group of the one-sided shift, and the referee for helpful comments.

4 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS
2. Empirical Data and Two Conjectures
By (1.4), Φ takes odd numbers to odd numbers. Let Φˆ : (Z/2nZ)∗ →
n n
(Z/2nZ)∗ denote its restriction. The properties of Φ are completely determined
n
by Φˆ . Indeed, Φ(2jx) = 2jΦ(x) by (1.6), so the action of Φˆ describes the
n n−j
action of Φ on odd numbers times 2j.
n
Each Φˆ consists of cycles of various lengths, all of which are powers of 2. (See
n
§3 for a proof.) The exact form of Φˆ for n≤6 appears in Table 2.1.
n
n Φˆ order(Φˆ )
n n
2 identity 1
3 {1,5} 2
4 {1,5}{9,13} 2
5 {1,21}{5,17}{7,23}{9,29,25,13} 4
6 {1,21}{3,35}{5,17,37,49}{7,23}{9,29,25,13}
{19,51}{27,59}{33,53}{39,55}{41,61,57,45} 4
Table 2.1. Cycle structure of Φˆ , n≤6. 1-cycles are omitted.
n
Table 2.2 below lists the number of cycles of various lengths in Φˆ for n ≤ 20.
n
Let X denote the set of cycles of Φˆ of period 2j, and let |X | be the number
n,j n n,j
of such cycles. From Table 2.2 we see, empirically, that
(2.1) order(Φˆ )=2n−4, n≥6.
n
We also see a progressive stabilization of the number of “long” cycles in Φˆ . In
n
§3–§5 we prove both these facts.
How does |X |, the number of cycles of Φˆ of size 2j, behave as n → ∞, for
n,j n
fixed j? We give data for the simplest case |X | of 1-cycles. Table 2.3 gives all
n,0
values of |X | for n ≤ 100, and Table 2.4 gives values of |X | at intervals of
n,0 n,0
10 for n ≤ 1000. We computed the values |X | recursively for increasing n by
n,0
tracking each 1-cycle individually.
(k,j) 0 1 2 3 4 5 6 7 8 9
1 12 32 52 80 116 106 152 124 110
2 2 16 38 54 82 122 112 144 124 108
3 2 26 36 56 96 124 110 120 130 108
4 4 22 38 54 106 124 112 108 128 92
5 6 18 36 54 116 114 106 114 128 96
6 6 20 36 54 90 128 92 132 136 96
7 8 18 50 68 82 118 106 140 124 102
8 14 12 60 68 92 94 116 144 118 108
9 14 16 62 84 102 92 122 144 104 88
10 10 26 50 92 108 100 132 144 98 90
Table 2.3. Number of 1-cycles in Φˆ .
10j+k

THE 3x+1 CONJUGACY MAP 5
(n,j) 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
2 2
3 2 1
4 4 2
5 6 3 1
6 6 7 3
7 8 10 3 3
8 14 17 8 0 3
9 14 21 18 4 0 3
10 10 35 24 14 2 0 3
11 12 40 37 18 12 2 0 3
12 16 48 70 23 16 10 2 0 3
13 26 53 79 60 24 11 10 2 0 3
14 22 63 111 98 50 14 11 10 2 0 3
15 18 81 129 153 84 40 11 11 10 2 0 3
16 20 96 179 186 137 78 31 11 11 10 2 0 3
17 18 91 242 236 207 131 61 29 11 11 10 2 0 3
18 12 104 305 308 312 192 105 56 29 11 11 10 2 0 3
19 16 86 375 401 432 307 152 99 54 29 11 11 10 2 0 3
20 26 95 424 573 564 445 281 133 91 54 29 11 11 10 2 0 3
Table 2.2. Number of cycles |X | of Φˆ of order 2j, 0≤j ≤n.
n,j n
(k,j) 0 1 2 3 4 5 6 7 8 9
1 10 96 380 700 844 1278 1078 1330 1944 2030
2 26 90 458 788 840 1176 1130 1142 2180 2162
3 50 116 452 916 1134 1000 1212 1170 2194 2230
4 92 156 544 780 942 914 1270 1240 2226 2128
5 108 240 574 678 874 998 1462 1346 2130 2206
6 100 278 588 908 910 1110 1476 1538 2294 2362
7 132 282 628 818 866 1172 1360 1562 2204 2354
8 144 320 634 784 932 1172 1358 1778 2184 2362
9 98 378 784 870 1060 1072 1190 1974 2114 2242
10 90 404 714 892 1150 1086 1208 1808 2056 2308
Table 2.4. Number of 1-cycles in Φˆ .
100j+10k
The tables show that |X | behaves irregularly, but has a general tendency to
n,0
increase. In §6 we present a heuristic model which suggests that
(2.2) |X |∼F n as n→∞,
n,0 0
where F is the number of odd fixed points of Φ. Comparison with Table 2.4
0
suggests the following conjecture.
Fixed Point Conjecture. The 3x+1 conjugacy map Φ has exactly two odd fixed
points.
We searched for odd rational fixed points, and immediately found two: x=−1
and x=1/3. The conjecture thus asserts that these are the only odd fixed points

6 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS
of Φ. We do not know of any approach to determine the existence or non-existence
of non-rational odd fixed points.
More generally we propose the following conjecture.
3x+1 Conjugacy Finiteness Conjecture. For each j ≥0, the 3x+1 conjugacy
map Φ has finitely many odd periodic points of period 2j.
We have no idea whether the 3x+1 conjugacy map Φ has finitely many odd
periodic points in total. There are examples of ax+b conjugacy maps that have
no odd periodic points; see §4.
3. Cycle structure of Φ : Inert Cycles and Stable Cycles
n
There is a simple relation between the cycles of Φ and those of Φ : For
n n+1
x ∈ Z , the cycle σ (x) that x belongs to in Φ has length |σ (x)| either
2 n+1 n+1 n+1
equal to or double the length of the cycle σ (x) that x belongs to in Φ .
n n
This follows from a more general fact. Call a function f : Z/mn+1Z →
n+1
Z/mn+1Zconsistent mod mn ifitinducesafunctionf fromZ/mnZtoZ/mnZ,
n
i.e., if
(3.1) x ≡x (modmn) =⇒ f (x )≡f (x )(modmn).
1 2 n+1 1 n+1 2
Lemma 3.1. Let f :Z/mn+1Z→Z/mn+1Z be a function which is consistent
n+1
mod mn. If x is a purely periodic point of f then x is a purely periodic point of
n+1
f and
n
|σ (x)|=k|σ (x)|
n+1 n
for some integer k with 1≤k ≤m.
Proof. The image of σ (x) under projection mod mn consists of k copies of a
n+1
purelyperiodicorbitσ (x), forsomek ≥1. Theboundk ≤mfollowsbecauseany
n
element of Z/mnZ has only m distinct preimages in Z/mn+1Z. (cid:3)
Lemma 3.1 applies to Φ , because Φ is solenoidal. Since m=2 we have
n+1
|σ (x)|=k|σ (x)| with k =1 or 2.
n+1 n
We call a cycle σ (x) split if |σ (x)| = |σ (x)|, because σ (x) lifts to two
n+1 n+1 n n
cycles mod 2n+1, namely σ (x) and σ (x)+2n. If |σ (x)| = 2|σ (x)| we
n+1 n+1 n+1 n
callσ (x)inert, becauseσ (x)hasliftedtoasinglecycle. Ifσ (x)isaninert
n+1 n n+1
cycle, and |σ (x)|=p, then |σ (x)|=2p and
n n+1
(3.2) Φp (x)≡x+2n (mod2n+1).
n+1
By induction on n, the length of any cycle |σ (x)| is a power of 2.
n
We call a cycle σ (x) stable if σ (x) is an inert cycle for all m≥n. If σ (x) is
n m n
a stable cycle, then
|σ (x)|=2m−n+1|σ (x)|, m≥n.
m n−1
For a stable cycle σ (x), Lemma 3.1 guarantees that the map Φ restricted to
n
{y ∈Z :y ≡x (mod2n) for some x ∈σ (x)}
2 i i n
has no periodic points.
Our main result concerning Φ is as follows.

|     |     |     | THE | 3x+1 | CONJUGACY |     | MAP |     |     | 7   |
| --- | --- | --- | --- | ---- | --------- | --- | --- | --- | --- | --- |
Theorem 3.1. For the 3x+1 conjugacy map Φ, suppose that |σ n (x)| ≥ 4 and
that σ (x) and σ (x) are both inert cycles. Then σ (x) is also an inert cycle.
| n            |     | n+1    |          |        |     |     | n+2 |     |     |     |
| ------------ | --- | ------ | -------- | ------ | --- | --- | --- | --- | --- | --- |
| Consequently | σ   | (x) is | a stable | cycle. |     |     |     |     |     |     |
n
| Theorem | 3.1 | follows | from | Corollary | 5.1 | at the | end of §5. |     |     |     |
| ------- | --- | ------- | ---- | --------- | --- | ------ | ---------- | --- | --- | --- |
The hypothesis |σ (x)| ≥ 4 is necessary in Theorem 3.1. For example, σ (3) =
|     |     | n   |     |     |     |     |     |     |     | 5   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
{3}, so both σ 6 (3) = {3,35} and σ 7 (3) = {3,99,67,35} are inert, but σ 8 (3) =
| {3,227,195,163} |     | is split. |     |     |     |     |     |     |     |     |
| --------------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
order(Φˆ
| Corollary | 3.1a.              |     | )=order(Φ |            | )=2n−4, |     | for n≥6. |     |     |     |
| --------- | ------------------ | --- | --------- | ---------- | ------- | --- | -------- | --- | --- | --- |
|           |                    |     | n         |            | n       |     |          |     |     |     |
| Proof.    | σ (5)={5,17,37,49} |     |           | is stable. | (cid:3) |     |          |     |     |     |
6
We next consider Table 2.2 in light of Theorem 3.1. Again let X denote the
n,j
| setofcyclesofΦˆ |     | ofperiod2j. |     |       |     |                                        |     |     |     |     |
| --------------- | --- | ----------- | --- | ----- | --- | -------------------------------------- | --- | --- | --- | --- |
|                 |     | n           |     | CallX | n,j | stabilizedifitconsistsentirelyofstable |     |     |     |     |
cycles.
Corollary 3.1b. Assume that all X are stabilized for 0≤j ≤k−1, and that
n,n−j
| |X     | | = |X    |       | | = |X |           | |.  | Then | X is  | stabilized | for | m ≥ n, |
| ------ | --------- | ----- | ------ | --------- | --- | ---- | ----- | ---------- | --- | ------ |
| n,n−k  | n+1,n+1−k |       |        | n+2,n+2−k |     |      | m,m−k |            |     |        |
| and |X | |=|X      |       | |.     |           |     |      |       |            |     |        |
|        | m,m−k     | n,n−k |        |           |     |      |       |            |     |        |
This criterion gives the stabilized region indicated in Table 2.2. For n=20 over
| 90% of   | all elements | in       | (Z/2nZ)∗ | are               | in stable | cycles.       |     |     |     |     |
| -------- | ------------ | -------- | -------- | ----------------- | --------- | ------------- | --- | --- | --- | --- |
|          |              |          | 4. The   |                   | Conjugacy |               | Map |     |     |     |
|          |              |          |          | ax                | + b       |               |     |     |     |     |
| Consider | now          | the ax+b | function |                   |           |               |     |     |     |     |
|          |              |          |          | (cid:26) (ax+b)/2 |           | if x≡1(mod2)  |     |     |     |     |
| (4.1)    |              | T        | (x)=     |                   |           |               |     |     |     |     |
|          |              | a,b      |          | x/2               |           | if x≡0(mod2), |     |     |     |     |
where ab is odd. See [4], [5], [7], and [12] for various properties of T under
a,b
| iteration | on Z. |     |     |     |     |     |     |     |     |     |
| --------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
The 2-adic shift map S is conjugate to the general ax+b function T a,b by the
(cid:80)
| ax+b     | conjugacy | map    | Φ           | :Z       | →Z ; i.e., | Φ        | ◦S◦Φ− 1      | =T   | . If x= | 2dl, |
| -------- | --------- | ------ | ----------- | -------- | ---------- | -------- | ------------ | ---- | ------- | ---- |
|          |           |        | a,b         | 2        | 2          | a,b      | a, b         | a,b  |         | l    |
| where {d | l } is a  | finite | or infinite | sequence |            | with 0≤d | 1 <d 2 <···, | then |         |      |
(cid:88)
a−l2dl;
| (4.2) |     |     |     | Φ a,b (x)=−b |     |     |     |     |     |     |
| ----- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- |
l
see [2]. Associated to Φ are the permutations Φ on Z/2nZ obtained by
|          |       |     | a,b           |     |        |             | a,b,n   |      |     |     |
| -------- | ----- | --- | ------------- | --- | ------ | ----------- | ------- | ---- | --- | --- |
| reducing | Φ mod | 2n. | The following |     | result | generalizes | Theorem | 3.1. |     |     |
a,b
Theorem 4.1. For the ax+b conjugacy map Φ , suppose that a cycle σ (x) of
|     |     |     |     |     |     |     | a,b |     |     | n   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Φ has |σ (x)| ≥ 4. (i) If a ≡ 1 (mod4), and σ (x) is an inert cycle, then
| a,b,n | n   |     |     |     |     |     | n   |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
σ n+1 (x) is an inert cycle. (ii) If a ≡ 3 (mod4), and σ n (x) and σ n+1 (x) are both
| inert cycles, | then | σ   | (x) is | an inert | cycle. |     |     |     |     |     |
| ------------- | ---- | --- | ------ | -------- | ------ | --- | --- | --- | --- | --- |
n+2
This theorem follows from Corollary 5.1 in §5. The proof actually shows that in
| case (i) | the weaker | hypothesis |     | |σ (x)|≥2 |     | suffices, | when b≡3(mod4). |     |     |     |
| -------- | ---------- | ---------- | --- | --------- | --- | --------- | --------------- | --- | --- | --- |
n
Thereareexamplesofax+bconjugacymapsΦ forwhichallcycleseventually
a,b
becomestable. Such Φ thenhavenoodd periodicpoints. UsingTheorem4.1we
a,b
easily check that the 25x−3 conjugacy map when taken mod 32 has an odd part
| consisting | of two | stable | cycles | of period | 8.  |     |     |     |     |     |
| ---------- | ------ | ------ | ------ | --------- | --- | --- | --- | --- | --- | --- |

8 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS
5. The Highest Order Bit
Throughout this section, Φ = Φ is a general ax+b conjugacy map, where a
a,b
and b are odd. We analyze the high bit of the iterates of Φ mod2n+2. All earlier
results follow from Theorem 5.1 below.
For x∈Z , expand x as
2
∞
(cid:88)
(5.1) x= bit (x)2k,
k
k=0
where bit (x) is either 0 or 1. Define the bit sums
k
k
(cid:88)
(5.2) pop (x):= bit (x).
k j
j=0
The ax+b conjugacy map is then given by
∞
(cid:88) −b
(5.3) Φ (x)= bit (x)2k,
a,b apop
k
(x) k
k=0
by (4.2).
Lemma 5.1. If y,z ∈Z with z ≡y (mod2n), then
2
Φ(z)−Φ(y)−(z−y)
(5.4) (cid:18) ab+1 b(a−1) (cid:19)
≡2n+1 + pop (y) (bit (y)+bit (z))(mod2n+2).
2 2 n−1 n n
Proof. ExpandΦ(z)−Φ(y)(mod2n+2)using(5.3). Wehavebit (z)=bit (y)and
k k
pop (z) = pop (y) for 0 ≤ k ≤ n−1, so the first n terms in Φ(z)−Φ(y) cancel.
k k
Thus
(cid:18)(cid:18) (cid:19) (cid:18) (cid:19) (cid:19)
−b −b
Φ(z)−Φ(y)≡2n bit (z)− bit (y)
apop
n
(z) n apop
n
(y) n
(cid:18)(cid:18) (cid:19) (cid:18) (cid:19) (cid:19)
−b −b
+2n+1 bit (z)− bit (y) .
apop
n+1
(z) n+1 apop
n+1
(y) n+1
Substitute a−1 ≡ a (mod4) in the coefficient of 2n, and b ≡ a−1 ≡ 1 (mod2) in
the coefficient of 2n+1:
Φ(z)−Φ(y)≡2n(bapop n (y)bit n (y)−bapop n (z)bit n (z))
(5.5)
+2n+1(bit (z)−bit (y))(mod2n+2).
n+1 n+1
On the other hand
(5.6) z−y ≡2n(bit (z)−bit (y))+2n+1(bit (z)−bit (y))(mod2n+2).
n n n+1 n+1
Subtract (5.6) from (5.5):
Φ(z)−Φ(y)−(z−y)≡2n((bapop
n
(y)+1)bit
n
(y)−(bapop
n
(z)+1)bit
n
(z))(mod2n+2).

|     |     |     |     | THE | 3x+1 | CONJUGACY |     | MAP |     | 9   |
| --- | --- | --- | --- | --- | ---- | --------- | --- | --- | --- | --- |
ak
Substitute ≡ 1+(a−1)k (mod4), pop (x)bit k (x) = (1+pop (x))bit k (x),
|     |      |     |         |     |      |     | k   |     | k−1 |     |
| --- | ---- | --- | ------- | --- | ---- | --- | --- | --- | --- | --- |
| and | then | pop | (z)=pop |     | (y): |     |     |     |     |     |
|     |      | n−1 |         | n−1 |      |     |     |     |     |     |
Φ(z)−Φ(y)−(z−y)
≡2n((b(1+(a−1)pop
|     |                     |                  |     |     | (y))+1)bit |         | (y)  |      |     |     |
| --- | ------------------- | ---------------- | --- | --- | ---------- | ------- | ---- | ---- | --- | --- |
|     |                     |                  |     |     | n          |         | n    |      |     |     |
|     |                     | −(b(1+(a−1)pop   |     |     | (z))+1)bit |         | (z)) |      |     |     |
|     |                     |                  |     |     | n          |         | n    |      |     |     |
|     | ≡2n((ab+1+b(a−1)pop |                  |     |     |            | (y))bit |      | (y)  |     |     |
|     |                     |                  |     |     |            | n−1     | n    |      |     |     |
|     |                     | −(ab+1+b(a−1)pop |     |     |            | (z))bit |      | (z)) |     |     |
|     |                     |                  |     |     |            | n−1     |      | n    |     |     |
≡2n((ab+1+b(a−1)pop
|     |       |     |          |        |     | n−1 (y))(bit | n        | (y)−bit      | n (z))         |     |
| --- | ----- | --- | -------- | ------ | --- | ------------ | -------- | ------------ | -------------- | --- |
|     |       |     | (cid:18) |        |     |              | (cid:19) |              |                |     |
|     |       |     | ab+1     | b(a−1) |     |              |          |              |                |     |
|     | ≡2n+1 |     |          | +      |     | pop          | (y)      | (bit (y)−bit | (z))(mod2n+2). |     |
|     |       |     | 2        |        | 2   | n−1          |          | n            | n              |     |
(cid:3)
| This | is equivalent |     | to (5.4). |     |     |     |     |     |     |     |
| ---- | ------------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
Now fix x∈Z , and fix n≥0. Set |σ (x)|=2j and assume from now on that
|       |     |     | 2   |     |       | n   |           |     |     |     |
| ----- | --- | --- | --- | --- | ----- | --- | --------- | --- | --- | --- |
| (5.7) |     |     |     |     | σ n+1 | (x) | is inert, |     |     |     |
so that |σ (x)| = 2j+1. We wish to determine whether or not σ (x) is inert.
|           |               | n+1      |             |            |            |      |                 |     | n+2     |     |
| --------- | ------------- | -------- | ----------- | ---------- | ---------- | ---- | --------------- | --- | ------- | --- |
| According |               | to (3.2) | this        | occurs     | if and     | only | if              |     |         |     |
| (5.8)     |               |          |             | Φ2j+1      | (x)≡x+2n+1 |      | (mod2n+2).      |     |         |     |
| We        | now introduce |          | the         | quantities |            |      |                 |     |         |     |
|           |               |          |             |            | e [i]:=bit |      | (Φi(x)).        |     |         |     |
|           |               |          |             |            | k          |      | k               |     |         |     |
| In terms  | of            | the      | e k [i], we | have       |            |      |                 |     |         |     |
| (5.9)     |               |          | σ           | (x)        | is inert   | ⇐⇒   | e [0](cid:54)=e |     | [2j+1], |     |
|           |               |          | n+2         |            |            |      | n+1             | n+1 |         |     |
by (5.8). We proceed to evaluate e [2j+1]−e [0] mod2. The main theorems
|         |       |      |          |         |        | n+1       |          | n+1      |             |     |
| ------- | ----- | ---- | -------- | ------- | ------ | --------- | -------- | -------- | ----------- | --- |
| of this | paper | are  | deduced  | from    | the    | following | formula. |          |             |     |
| Theorem |       | 5.1. | If |σ    | (x)|=2j | and    | σ         | (x) is   | an inert | cycle, then |     |
|         |       |      | n        |         |        | n+1       |          |          |             |     |
|         |       |      |          |         |        | ab+1      |          | b(a−1)   |             |     |
| (5.10)  |       | e    | [2j+1]−e |         | [0]≡1+ |           | 2j       | +        | N (mod2),   |     |
|         |       | n+1  |          | n+1     |        |           | 2        | 2        |             |     |
where
2j−1
(cid:88)
| (5.11) |     |     |     |     | N = | pop | (Φi(x)). |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- | -------- | --- | --- | --- |
n−1
i=0
Proof. First we define X = (Φi+1+2j(x)−Φi+1(x))−(Φi+2j(x)−Φi(x)). Since
i
Φi+2j(x)≡Φi(x)+2n
| σ   | (x) is | an inert | cycle, |     |     |     |     | (mod2n+1), | so, by Lemma | 5.1, |
| --- | ------ | -------- | ------ | --- | --- | --- | --- | ---------- | ------------ | ---- |
n+1
|     |     |         |     | (cid:18) |        |     |     |         | (cid:19)   |     |
| --- | --- | ------- | --- | -------- | ------ | --- | --- | ------- | ---------- | --- |
|     |     |         |     | ab+1     | b(a−1) |     |     |         |            |     |
|     |     | X ≡2n+1 |     |          | +      |     | pop | (Φi(x)) | (mod2n+2). |     |
|     |     | i       |     |          |        |     | n−1 |         |            |     |
|     |     |         |     | 2        |        | 2   |     |         |            |     |

10 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS
Adding up the X gives
i
2j−1 (cid:18) (cid:19)
(cid:88) ab+1 b(a−1)
(5.12) X ≡2n+1 2j + N (mod2n+2).
i 2 2
i=0
Next define Y = 2n((e [i+1+2j]−e [i+1])−(e [i+2j]−e [i])). The sum of
i n n n n
the Y telescopes:
i
2j−1
(cid:88)
Y =2n(e [2j+1]−e [2j]−e [2j]+e [0]).
i n n n n
i=0
Since σ (x) is an inert cycle, e [0]=e [2j+1](cid:54)=e [2j], so
n+1 n n n
2j−1
(cid:88)
(5.13) Y =2n(2e [0]−2e [2j])≡2n+1 (mod2n+2).
i n n
i=0
On the other hand,
X −Y ≡2n+1(e [i+1+2j]−e [i+1]−e [i+2j]+e [i])
i i n+1 n+1 n+1 n+1
≡2n+1(e [i+1+2j]+e [i+1]−e [i+2j]−e [i]).
n+1 n+1 n+1 n+1
In this form the sum of X −Y also telescopes:
i i
2j−1
(cid:88)
(X −Y )≡2n+1(e [2j+1]−e [0])(mod2n+2).
i i n+1 n+1
i=0
Comparing this sum with (5.12) and (5.13), we get
(cid:18) (cid:19)
ab+1 b(a−1)
2n+1(e [2j+1]−e [0])≡2n+1 2j + N −2n+1 (mod2n+2),
n+1 n+1 2 2
which implies (5.10). (cid:3)
Corollary 5.1. (i) If a≡1(mod4), then
(cid:26) 1(mod2) if b≡3(mod4) or j ≥1
e [2j+1]−e [0]≡
n+1 n+1
0(mod2) otherwise.
(ii) If a≡3(mod4), and σ (x) is inert, then
n
(cid:26) 1(mod2) if j ≥2,
e [2j+1]−e [0]≡
n+1 n+1
0(mod2) if j =1.
Notethat(i)provesTheorem4.1(i),and(ii)provesTheorem4.1(ii),using(5.9).
Theorem 3.1 then follows as a special case of Theorem 4.1(ii).
Proof. (i) Here a≡1(mod4), so the term involving N in (5.10) drops out.

|      |           |            |       | THE 3x+1 | CONJUGACY |         | MAP        |     | 11  |
| ---- | --------- | ---------- | ----- | -------- | --------- | ------- | ---------- | --- | --- |
| (ii) | Here      | a≡3(mod4), |       | and      | j ≥1, so  | (5.10)  | simplifies | to  |     |
|      |           |            | e     | [2j+1]−e |           | [0]≡1+N | (mod2).    |     |     |
|      |           |            |       | n+1      | n+1       |         |            |     |     |
| The  | inertness | of         | σ (x) | gives    |           |         |            |     |     |
n
|     |     |     | bit | (Φi+2j−1 | (x))=1−bit |     |     | (Φi(x)), |     |
| --- | --- | --- | --- | -------- | ---------- | --- | --- | -------- | --- |
|     |     |     |     | n−1      |            |     | n−1 |          |     |
so
|     |     |     |     | (Φi+2j−1 |          | (Φi(x))≡1(mod2). |     |     |     |
| --- | --- | --- | --- | -------- | -------- | ---------------- | --- | --- | --- |
|     |     | pop |     |          | (x))+pop |                  |     |     |     |
|     |     |     | n−1 |          |          | n−1              |     |     |     |
Thus
|     | 2j−1−1   |          |          |          |     |         |          | 2j−1−1           |     |
| --- | -------- | -------- | -------- | -------- | --- | ------- | -------- | ---------------- | --- |
|     | (cid:88) | (cid:16) | (Φi+2j−1 |          |     |         | (cid:17) | (cid:88)         |     |
| N   | =        | pop      |          | (x))+pop |     | (Φi(x)) |          | ≡ 1=2j−1 (mod2). |     |
|     |          |          | n−1      |          |     | n−1     |          |                  |     |
|     | i=0      |          |          |          |     |         |          | i=0              |     |
(cid:3)
Now (ii) follows.
|     |     |     | 6. Cycle | Structure |     | of Φˆ | : Short | Cycles |     |
| --- | --- | --- | -------- | --------- | --- | ----- | ------- | ------ | --- |
n
We consider the behavior of “short” cycles of the 3x+1 conjugacy map; i.e.,
the behavior of |X | as n → ∞ for fixed j. We describe a heuristic model which
n,j
relates the asymptotics of |X | to the number of global odd periodic points of Φ.
n,j
Per∗(Φ)
We first note that the odd periodic points of Φ determine the entire set
| Per(Φ)  | of   | periodic | points  | of Φ.   | The relation |           |           |           |     |
| ------- | ---- | -------- | ------- | ------- | ------------ | --------- | --------- | --------- | --- |
| (6.1)   |      |          |         |         | Φ(2x)=2Φ(x)  |           |           |           |     |
|         |      |          |         | 2j      |              |           |           | 2j.       |     |
| implies | that | x has    | period  | if and  | only         | if 2x has | period    | Thus      |     |
| (6.2)   |      |          | Per(Φ)= | (cid:8) | 2kx:k        | ≥0 and    | x∈Per∗(Φ) | (cid:9) . |     |
Let F be the number of orbits of Φ containing an odd periodic point of minimal
j
period2j.
|     |     | The3x+1ConjugacyFinitenessConjectureof§2assertsthatallF |     |     |     |     |     |     | j are |
| --- | --- | ------------------------------------------------------- | --- | --- | --- | --- | --- | --- | ----- |
finite.
We obtain a simple heuristic model for the 1-cycles X of Φˆ by classifying
n,1 n
them into two types: those arising by reduction mod 2n from an odd fixed point of
Φ, andalltherest. Callthese“immortal”and“mortal”1-cycles, respectively. Our
heuristic model is to assume that each “mortal” 1-cycle has equal probability of
splitting or remaining inert, independently of all other 1-cycles. When a “mortal”
1-cycle splits, both its progeny in X are “mortal.” An “immortal” 1-cycle in
n+1,1
X always splits, and gives rise to two 1-cycles in X , at least one of which is
| n,1 |     |     |     |     |     |     |     | n+1,1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
“immortal.” WealsoassumethatonlyF “immortal”1-cyclesappearintotal, i.e.,
0
for all large enough n each “immortal” 1-cycle splits into one “immortal” 1-cycle
| and | one “mortal” |     | 1-cycle. |     |     |     |     |     |     |
| --- | ------------ | --- | -------- | --- | --- | --- | --- | --- | --- |
This model is a branching process model with two types of individuals. The
| expected | number |     | of individuals |     | Z at | step n | is  |     |     |
| -------- | ------ | --- | -------------- | --- | ---- | ------ | --- | --- | --- |
n,1
| (6.3) |     |     |     | E[Z | n,1 ]=F | 0 n+c | 0 , |     |     |
| ----- | --- | --- | --- | --- | ------- | ----- | --- | --- | --- |

12 DANIEL J. BERNSTEIN, JEFFREY C. LAGARIAS
where c is a constant depending on the levels of the initial occurrences of the F
0 0
“immortal”1-cycles. TheempiricaldatainTables6.3and6.4seemconsistentwith
this model, with F = 2. We know that F ≥ 2 in any case. The two “immortal”
0 0
1-cycles that we know of both appear at n = 1, so that if F = 2, then c = 0 in
0 0
(6.3).
To obtain a heuristic modelfor |X | when j ≥1, we use a refined classification
n,j
of cycles of Φˆ . A step consists of passing from Φˆ to Φˆ . For 0 ≤ d ≤ j ≤ n
n n−1 n
let X denote the set of cycles of Φˆ of size 2j which have remained inert for
n,j,d n
exactly d steps. Let Y denote the subset of X that consists of cycles that
n,j,d n,j,d
split in going to Φˆ . Then we have
n+1
n
(cid:88)
|X |=2 |Y |
n+1,j,0 n,j,d
d=0
and
|X |=|X |−|Y |.
n+1,j+1,d+1 n,j,d n,j,d
We know the following facts about these quantities:
(1) Ifacycleoflengthatleast8hasbeeninertford≥2steps,itremainsinert.
Thus |Y |=0 if j ≥3 and d≥2.
n,j,d
(2) Any cycle of length 4 which has been inert for d = 2 steps must split; i.e.,
|X |=|Y |.
n,2,2 n,2,2
(3) Any odd periodic point x of Φ of period 2j gives rise to a cycle of period 2j
of Φˆ for all sufficiently large n. This cycle always splits. Such cycles are
n
in both X and Y .
n,j,0 n,j,0
The quantity we are interested in is
n
(cid:88)
|X |= |X |.
n,j n,j,d
d=0
The facts above imply that |X | is entirely determined by knowledge of |X |,
n,j m,j,0
|Y |, and |Y |, for all m≤n.
m,j,0 m,j,1
Our heuristic model is then to suppose the following:
(1) Each cycle in X has (independently) probability 1/2 of falling in Y .
n,j,1 n,j,1
(2) Each“mortal”cycleinX has(independently)probability1/2offalling
n,j,0
in Y , and if so its two progeny in X are “mortal.”
n,j,0 n+1,j,0
(3) Each “immortal” cycle in X lies in Y , and one of its progeny in
n,j,0 n,j,0
X is“immortal”andtheotheris“mortal,”withfinitelymanyexcep-
n+1,j,0
tions.
This is a multi-type branching process model. If Z denotes the total number of
n,j
individuals in such a process, then one may calculate that, for large n,
1 1 1
(6.4) E[Z ]= F n2+(F + F )n−F + F +c ,
n,1 4 0 1 4 0 1 2 0 1
in which c is a constant depending on the initial occurrence of “immortal” cycles.
1
(We assume that c = 0.) For j ≥ 2, where stable cycles may occur, the formula
0
for E[Z ] becomes quite complicated.
n,j
It might be interesting to further compare predictions of this model for j ≥ 1
withactualdataforΦ. WeknowofoneoddperiodiccycleofΦoflength2,namely
{1,−1/3}; i.e., Φ(1)=−1/3 and Φ(−1/3)=1. Thus F ≥1.
1

|       |       |      |          | THE 3x+1   | CONJUGACY     |                   | MAP    |     |     | 13  |
| ----- | ----- | ---- | -------- | ---------- | ------------- | ----------------- | ------ | --- | --- | --- |
|       |       |      | Appendix |            | A. Solenoidal |                   | Maps   |     |     |     |
| Call  | a map | F :Z | →Z       | solenoidal | if,           | for               | all n, |     |     |     |
|       |       |      | 2        | 2          |               |                   |        |     |     |     |
| (A.1) |       | x≡y  | (mod2n)  |            | =⇒            | F(x)≡F(y)(mod2n). |        |     |     |     |
An equivalent condition in terms of the 2-adic metric |·| is that F is nonexpand-
2
ing; i.e.,
| (A.2)      |     | |F(x)−F(y)|    |     |       | ≤|x−y|  | ,    | all x,y  | ∈Z . |     |     |
| ---------- | --- | -------------- | --- | ----- | ------- | ---- | -------- | ---- | --- | --- |
|            |     |                |     |       | 2       | 2    |          | 2    |     |     |
| If F 1 and | F 2 | are solenoidal |     | maps, | then so | is F | 1 ◦F 2 . |      |     |     |
Call a family of functions F : Z/2nZ → Z/2nZ compatible if F agrees with
|     |     |     |     | n   |     |     |     |     | n   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
F under projection π : Z/2nZ → Z/2n−1Z; i.e., if π ◦F = F ◦π . A
| n−1        |        |     | n       |            |             |       |           | n         | n n−1 | n   |
| ---------- | ------ | --- | ------- | ---------- | ----------- | ----- | --------- | --------- | ----- | --- |
| compatible | family | {F  | n } has | an inverse |             | limit | F :Z 2 →Z | 2 defined | by    |     |
| (A.3)      |        |     | F(x)≡F  |            | (x)(mod2n), |       | for       | all n.    |       |     |
n
| The term | “solenoidal” |     | is  | justified | by the | following | lemma. |     |     |     |
| -------- | ------------ | --- | --- | --------- | ------ | --------- | ------ | --- | --- | --- |
Lemma A.1. F is solenoidal if and only if F is the inverse limit of a compatible
| family | {F }. |     |     |     |     |     |     |     |     |     |
| ------ | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
n
|        |         |             |     |        | mod2n |         |            |     | :Z/2nZ→Z/2nZ, |     |
| ------ | ------- | ----------- | --- | ------ | ----- | ------- | ---------- | --- | ------------- | --- |
| Proof. | If F is | solenoidal, |     | then F |       | induces | a function | F   |               |     |
n
for each n; and {F } is a compatible family. The reverse implication follows from
n
(cid:3)
(A.3).
Lemma A.2. Let U be the inverse limit of a compatible family {U }. Then the
n
following are equivalent. (i) U is a bijection. (ii) For each n, U is a permutation.
n
| (iii) For | each       | n, if | U(x)≡U(y)(mod2n) |     |      | then           | x≡y | (mod2n). |     |     |
| --------- | ---------- | ----- | ---------------- | --- | ---- | -------------- | --- | -------- | --- | --- |
| Proof.    | (i)=⇒(ii). | U     | is surjective,   |     | so U | is surjective. |     |          |     |     |
n
(ii) =⇒ (i). Write V = U−1. Then {V } is a compatible family. Let V be its
|     |     |     | n   | n   |     | n   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
inverse limit. By construction U ◦V is the inverse limit of identity functions, so
| U ◦V is | the identity. |     | Similarly | V   | ◦U is | the identity. | Hence | U is | a bijection. |     |
| ------- | ------------- | --- | --------- | --- | ----- | ------------- | ----- | ---- | ------------ | --- |
(ii) =⇒ (iii). If U(x) ≡ U(y) (mod2n) then U (x mod2n) = U (y mod2n) so
|        |     |        |     |     |     |     | n   |     | n   |     |
| ------ | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
| xmod2n | =y  | mod2n. |     |     |     |     |     |     |     |     |
(iii) =⇒ (ii). Suppose that U (a) = U (b). Select x and y in Z such that
|     |     |     |     |     | n   | n   |     |     | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a = x mod2n, b = y mod2n. Then U (x mod2n) = U (y mod2n), so U(x) ≡
|              |     |        |          |     | n       |     |         | n   |     |     |
| ------------ | --- | ------ | -------- | --- | ------- | --- | ------- | --- | --- | --- |
| U(y)(mod2n), |     |        | (mod2n), |     |         |     | (cid:3) |     |     |     |
|              |     | so x≡y |          |     | so a=b. |     |         |     |     |     |
Corollary A.3. The following are equivalent. (i) U is a solenoidal bijection. (ii)
| U is a | solenoidal | homeomorphism. |     |                | (iii) | U is a | 2-adic | isometry. |     |     |
| ------ | ---------- | -------------- | --- | -------------- | ----- | ------ | ------ | --------- | --- | --- |
| U is   | a 2-adic   | isometry       |     | if |U(x)−U(y)| |       | =|x−y| |        | .         |     |     |
|        |            |                |     |                |       | 2      |        | 2         |     |     |
Proof. (i) =⇒ (iii). U is solenoidal so |U(x)−U(y)| ≤ |x−y| . On the other
|     |     |     |     |     |     |     |     | 2   | 2   |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
hand,byLemmaA.1,U isaninverselimit;andU isabijection,so|U(x)−U(y)| ≥
2
| |x−y| | by Lemma |     | A.2(i | =⇒ iii). |     |     |     |     |     |     |
| ----- | -------- | --- | ----- | -------- | --- | --- | --- | --- | --- | --- |
2
(iii) =⇒ (ii). Since |U(x)−U(y)| ≤ |x−y| , U is solenoidal. By Lemma
|     |     |     |     |     | 2   |     | 2   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
A.1, U is an inverse limit; by Lemma A.2(iii =⇒ i), U is a bijection. Since
,U−1issolenoidal.
| |U(x)−U(y)| |     | ≥|x−y|     |     |         |     | Finally,solenoidalimpliescontinuous. |     |     |     |     |
| ----------- | --- | ---------- | --- | ------- | --- | ------------------------------------ | --- | --- | --- | --- |
|             |     | 2          | 2   |         |     |                                      |     |     |     |     |
| (ii)=⇒(i).  |     | Immediate. |     | (cid:3) |     |                                      |     |     |     |     |

| 14       |     | DANIEL       | J. BERNSTEIN, |              | JEFFREY   |           | C. LAGARIAS |     |           |     |
| -------- | --- | ------------ | ------------- | ------------ | --------- | --------- | ----------- | --- | --------- | --- |
| Appendix |     | B. Functions |               | Solenoidally |           | Conjugate |             | to  | the Shift |     |
| For any  | two | solenoidal   | bijections    | V            | ,V define | U         | :Z          | →Z  | by        |     |
|          |     |              |               | 0            | 1         |           | V0,V1       | 2   | 2         |     |
(cid:26)
|     |     |       | V   | (x/2)     |     | if x≡0(mod2), |     |     |     |     |
| --- | --- | ----- | --- | --------- | --- | ------------- | --- | --- | --- | --- |
|     |     | U(x)= | 0   |           |     |               |     |     |     |     |
|     |     |       | V   | ((x−1)/2) |     | if x≡1(mod2). |     |     |     |     |
1
For example, take V 0 (x)=x and V 1 (x)=ax+(a+b)/2; then U V0,V1 is the ax+b
function.
Inthisappendixweshowthatamapissolenoidallyconjugatetothe2-adicshift
map S—i.e., conjugate to S by a solenoidal bijection—if and only if it is of the
| form U | .   |     |     |     |     |     |     |     |     |     |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
V0,V1
Lemma B.1. Let V be a solenoidal bijection. If z ≡ w (mod2m−1) then V(z) ≡
| V(w)+z−w  |      | (mod2m). |      |                   |     |     |     |     |     |     |
| --------- | ---- | -------- | ---- | ----------------- | --- | --- | --- | --- | --- | --- |
| Proof. If | z ≡w | (mod2m)  | then | V(z)≡V(w)(mod2m). |     |     |     |     |     |     |
If z ≡ w + 2m−1 (mod2m) then still V(z) ≡ V(w) (mod2m−1). By Corol-
|                |      |                     |         |         |          | (mod2m) |         |        | (mod2m),  |      |
| -------------- | ---- | ------------------- | ------- | ------- | -------- | ------- | ------- | ------ | --------- | ---- |
| lary A.3,      | V is | an isometry,        | so      | if V(z) | ≡ V(w)   |         |         | then z | ≡ w       |      |
| contradiction. |      | Thus V(z)≡V(w)+2m−1 |         |         | (mod2m). |         | (cid:3) |        |           |      |
|                |      |                     |         |         |          |         | x+2me   |        | (mod2m+1) |      |
| Lemma          | B.2. | Set U =             | U V0,V1 | . Fix   | m ≥ 1.   | If      | y ≡     |        |           | then |
U(y)≡U(x)+2m−1e(mod2m).
Proof. Put b = x mod2; then U(x) = V (S(x)). Also U(y) = V (S(y)), since y ≡
|     |     |     |     |     | b   |     |     | b   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
x (mod2). We have S(y) ≡ S(x)+2m−1e (mod2m); by Lemma B.1, V (S(y)) ≡
b
| (S(x))+2m−1e(mod2m). |     |     | (cid:3) |     |     |     |     |     |     |     |
| -------------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
V b
Lemma B.3. Set U = U . Fix m ≥ j ≥ 1. If y ≡ x+2me (mod2m+1) then
V0,V1
Uj(y)≡Uj(x)+2m−je(mod2m−j+1).
| Proof. Lemma |     | B.2 and induction |     | on j. | (cid:3) |     |     |     |     |     |
| ------------ | --- | ----------------- | --- | ----- | ------- | --- | --- | --- | --- | --- |
Lemma B.4. Set U = U . Fix m ≥ 1. If y ≡ x+2me (mod2m+1) then
V0,V1
Um(y)≡Um(x)+e(mod2).
| Proof. Lemma |     | B.3 with | j =m. | (cid:3) |     |     |     |     |     |     |
| ------------ | --- | -------- | ----- | ------- | --- | --- | --- | --- | --- | --- |
Lemma B.5. Set U = U V0,V1 . Fix b 0 ,b 1 ,b 2 ,... ∈ {0,1}. Define x 0 = 0 and
x = x +2m(b −Um(x )). Then y ≡ x (mod2m) if and only if Ui(y) ≡
| m+1      | m   | m      | m   |     |     | m   |     |     |     |     |
| -------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
| b (mod2) | for | 0≤i<m. |     |     |     |     |     |     |     |     |
i
| Proof. We | induct | on m.      | For m=0 | there | is nothing |       | to prove. |     |               |     |
| --------- | ------ | ---------- | ------- | ----- | ---------- | ----- | --------- | --- | ------------- | --- |
| Say y     | ≡ x    | (mod2m+1). |         | Then  | y ≡ x      | +2m(b | −Um(x     |     | )) (mod2m+1); |     |
|           | m+1    |            |         |       |            | m     | m         |     | m             |     |
by Lemma B.4, Um(y) ≡ Um(x ) + b − Um(x ) = b (mod2). Also y ≡
|     |     |     |     | m   | m   |     | m   | m   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
x (mod2m), so by the inductive hypothesis Ui(y)≡b (mod2) for 0≤i<m.
| m   |     |     |     |     |     |     | i   |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Ui(y)
Conversely, say ≡ b i (mod2) for 0 ≤ i ≤ m. By the inductive hypothesis
| y ≡x (mod2m). |      | Writey | =x       | +2me. | Thenb | ≡Um(y)≡Um(x |     |            | )+e(mod2) |         |
| ------------- | ---- | ------ | -------- | ----- | ----- | ----------- | --- | ---------- | --------- | ------- |
| m             |      |        | m        |       |       | m           |     |            | m         |         |
| by Lemma      | B.4. | Thus y | ≡x +2m(b |       | −Um(x | ))=x        |     | (mod2m+1). |           | (cid:3) |
|               |      |        | m        | m     |       | m           | m+1 |            |           |         |
(cid:80)∞
| Theorem           | B.1. | Set U =    | U     | . Define    | Q(x) | =   | (Um(x) |     | mod2)2m. | Then |
| ----------------- | ---- | ---------- | ----- | ----------- | ---- | --- | ------ | --- | -------- | ---- |
|                   |      |            | V0,V1 |             |      |     | m=0    |     |          |      |
| Q is a solenoidal |      | bijection, | and   | U =Q−1◦S◦Q. |      |     |        |     |          |      |
Thus any map of the form U is solenoidally conjugate to S. (See Theorem
V0,V1
Q−1
| B.2 below | for | the converse.) |     | generalizes |     | the ax+b | conjugacy |     | map. |     |
| --------- | --- | -------------- | --- | ----------- | --- | -------- | --------- | --- | ---- | --- |

|        |            |     | THE  | 3x+1 CONJUGACY |     | MAP   |       |       |       | 15  |
| ------ | ---------- | --- | ---- | -------------- | --- | ----- | ----- | ----- | ----- | --- |
|        |            |     |      |                |     |       | Um(x) |       | Um(y) |     |
| Proof. | Injective: | Say | Q(y) | = Q(x). Define |     | b m = |       | mod2; | then  | ≡   |
Um(x) ≡ b (mod2). Next define x = 0 and x = x +2m(b −Um(x )).
|     |     | m   |     | 0   |     | m+1 |     | m   | m   | m   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
By Lemma B.5, y ≡ x (mod2m) and x ≡ x (mod2m). Thus y ≡ x (mod2m)
|           |     |                | m   |     |     | m   |     |     |     |     |
| --------- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
| for every |     | m; i.e., y =x. |     |     |     |     |     |     |     |     |
Solenoidal: Say y ≡ x (mod2n). Define b = Um(x) mod2, x = 0, and
|       |     |       |      |            |     | m     |         |          | 0    |     |
| ----- | --- | ----- | ---- | ---------- | --- | ----- | ------- | -------- | ---- | --- |
|       |     | 2m(b  | Um(x |            |     |       | (mod2n) |          |      |     |
| x m+1 | = x | m + m | −    | m )). Then | x   | ≡ x n |         | by Lemma | B.5, | so  |
y ≡x (mod2n); by Lemma B.5 again, Um(y)≡b (mod2) for 0≤m<n. Thus
|     | n   |     |     |     |     | m   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Q(y)≡Q(x)(mod2n).
(cid:80)∞ 2i
Surjective: Givenb= b i withb i ∈{0,1},definex 0 =0andx m+1 =x m +
i=0
2m(b −Um(x )). Since x ≡x (mod2m) the sequence x ,x ,... converges
|     | m   | m   |     | m+1 m |     |     |     | 1   | 2   |     |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
to a 2-adic limit y, with y ≡ x (mod2m). By Lemma B.5, Um(y) ≡ b (mod2)
|          |     |                 |      | m              |     |      |          |       | m       |     |
| -------- | --- | --------------- | ---- | -------------- | --- | ---- | -------- | ----- | ------- | --- |
| for all  | m.  | Thus Q(y)=b.    |      |                |     |      |          |       |         |     |
| Finally, |     | it is immediate | from | the definition |     | of Q | that Q◦U | =S◦Q. | (cid:3) |     |
Q−1
Theorem B.2. Let Q be a solenoidal bijection. Define U = ◦S ◦Q. Then
| U =U   |         | for some solenoidal |      | bijections     | V ,V | .   |           |       |     |     |
| ------ | ------- | ------------------- | ---- | -------------- | ---- | --- | --------- | ----- | --- | --- |
|        | V0,V1   |                     |      |                | 0    | 1   |           |       |     |     |
| Proof. | If Q(0) | is even             | then | Q−1(x)≡x(mod2) |      | for | all x; so | write |     |     |
(cid:26)
|     |     |         |     | 2W (x/2)       |     | if  | x≡0(mod2), |     |     |     |
| --- | --- | ------- | --- | -------------- | --- | --- | ---------- | --- | --- | --- |
|     |     | Q−1(x)= |     | 0              |     |     |            |     |     |     |
|     |     |         |     | 1+2W ((x−1)/2) |     | if  | x≡1(mod2). |     |     |     |
1
| Then | W ,W | are solenoidal |     | bijections, | and U | =U    | where | V =Q◦W | .   |     |
| ---- | ---- | -------------- | --- | ----------- | ----- | ----- | ----- | ------ | --- | --- |
|      | 0    | 1              |     |             |       | V0,V1 |       | i      | i   |     |
Q−1(x)≡−1−x(mod2)
| Similarly, |     | if Q(0) is | odd then |                     |     |               |     | for all x; | so write |     |
| ---------- | --- | ---------- | -------- | ------------------- | --- | ------------- | --- | ---------- | -------- | --- |
|            |     |            |          | (cid:26) 1+2W (x/2) |     | if x≡0(mod2), |     |            |          |     |
|            |     | Q−1(x)=    |          | 0                   |     |               |     |            |          |     |
|            |     |            |          | 2W ((x−1)/2)        |     | if x≡1(mod2). |     |            |          |     |
1
Again W ,W are solenoidal bijections, and U =U where V =Q◦W . (cid:3)
|     | 0   | 1   |     |     |     | V0,V1 |     | i   | i   |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
References
| 1. E.Akin,Why |     | is the 3x+1 | problem | so hard?,toappear,Math.Magazine. |     |     |     |     |     |     |
| ------------- | --- | ----------- | ------- | -------------------------------- | --- | --- | --- | --- | --- | --- |
2. D.J.Bernstein,Anon-iterative2-adicstatementofthe3x+1conjecture,Proc.Amer.Math.
Soc.121(1994),405–408.
3. M.Boyle,J.Franks,B.Kitchens,Automorphismsofone-sidedsubshiftsoffinitetype,Ergod.
Th.Dyn.Sys.10(1990),421–449.
| 4. R.E.Crandall,On |     | the | ‘3x+1’ | problem,Math.Comp.32(1978),1281–1292. |     |     |     |     |     |     |
| ------------------ | --- | --- | ------ | ------------------------------------- | --- | --- | --- | --- | --- | --- |
5. Z. Franco, C. Pomerance, On a conjecture of Crandall concerning the QX+1 problem, to
appear,Math.Comp.49(1995).
6. G. Hedlund, Endomorphisms and automorphisms of the shift dynamical system, Math. Sys-
temsTheory3(1969),320–375.
7. E.Heppner,EineBemerkungzumHasse-SyracuseAlgorithmus,Arch.Math.31(1978),317–
320.
8. J.C.Lagarias,The3x+1problemanditsgeneralizations,Amer.Math.Monthly92(1985),
3–23.
9. J.C.Lagarias,Thesetofrationalcyclesforthe3x+1problem,ActaArithmetica56(1990),
33–53.
10. H.Mu¨ller,Das‘3n+1’Problem,MitteilungenderMath.Ges.Hamburg12(1991),231–251.
11. H. Mu¨ller, U¨ber eine Klasse 2-adischer Funktionen im Zussamenhang mit dem “3x+1”-
Problem,Abh.Math.Sem.Univ.Hamburg64(1994),293–302.
12. R.P.Steiner,Onthe “QX+1problem,” Q odd, I, II,FibonacciQuart.19(1981),285–288,
293–296.
| Department |     | of Mathematics, |     | University | of  | California, | Berkeley, |     | CA 94720 |     |
| ---------- | --- | --------------- | --- | ---------- | --- | ----------- | --------- | --- | -------- | --- |
Currentaddress: DepartmentofMathematics,Statistics,andComputerScience,TheUniver-
sityofIllinoisatChicago,Chicago,IL60607–7045

| 16              | DANIEL               | J. BERNSTEIN, | JEFFREY        | C. LAGARIAS |
| --------------- | -------------------- | ------------- | -------------- | ----------- |
| E-mail address: | djb@math.uic.edu     |               |                |             |
| AT&T Bell       | Laboratories,        | Murray        | Hill, NJ 07974 |             |
| E-mail address: | jcl@research.att.com |               |                |             |